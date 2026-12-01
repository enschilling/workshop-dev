import asyncio, hashlib, hmac, json, os, secrets, time
from collections import Counter, defaultdict
from pathlib import Path
from contextlib import asynccontextmanager
import httpx
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import FileResponse,JSONResponse,StreamingResponse
from fastapi.staticfiles import StaticFiles
from . import experiment, inventory_summary
from .settings import Settings
from .store import Store
from .tools import Tools
from .runner import Runner,MODES,TERMINAL

GUIDED_CASES = {'routine', 'spanish', 'bridge', 'bridge-recovery'}


def password_hash(password,salt):return hashlib.pbkdf2_hmac('sha256',password.encode(),bytes.fromhex(salt),200000).hex()

def create_app(settings=None, session_cookie='retail_session'):
    settings=settings or Settings.env();store=Store(settings.database);tools=Tools(settings.data_dir,settings.retrieval)
    users=json.loads(settings.auth_file.read_text());runner=Runner(settings,store,tools);tasks=set();failures=defaultdict(list)
    @asynccontextmanager
    async def lifespan(app):
        yield
        for task in tasks:task.cancel()
        await asyncio.gather(*tasks,return_exceptions=True)
    app=FastAPI(lifespan=lifespan);app.state.store=store;app.state.settings=settings
    static=Path(__file__).parent/'static';app.mount('/static',StaticFiles(directory=static),name='static')
    @app.middleware('http')
    async def boundary(request,call_next):
        if request.method not in ('GET','HEAD','OPTIONS'):
            origin=request.headers.get('origin')
            if origin and origin.rstrip('/')!=str(request.base_url).rstrip('/'):return JSONResponse({'detail':'Origin rejected'},status_code=403)
            if request.headers.get('x-retail-request')!='1':return JSONResponse({'detail':'Request header required'},status_code=403)
        response=await call_next(request)
        response.headers['X-Content-Type-Options']='nosniff';response.headers['Cache-Control']='no-store'
        response.headers['Content-Security-Policy']="default-src 'self'; style-src 'self'; script-src 'self'; connect-src 'self'; img-src 'self' data:; frame-ancestors 'none'; base-uri 'none'; form-action 'self'"
        return response
    def identity(req):
        p=store.participant(req.cookies.get(session_cookie,''))
        if not p:raise HTTPException(401,'Sign in required')
        return p
    summary_config = inventory_summary.configuration(settings)
    inventory_summary.install(app, identity, store, tools, summary_config, tasks)
    portfolio_enabled = bool(summary_config and (os.getenv("RETAIL_FOUR_MODEL") == "1" or summary_config.get("four_model_portfolio") is True))
    if portfolio_enabled:
        from .portfolio import install as install_portfolio
        install_portfolio(app, identity, tools, summary_config, store, tasks)
    def owned(req,rid):
        p=identity(req);r=store.get(rid,p)
        if not r:raise HTTPException(404,'Run not found')
        return p,r
    def detail(r):
        rid=r['id'];value={k:v for k,v in r.items() if k!='participant'}
        value['verdict']=json.loads(r['verdict']) if r.get('verdict') else None
        value['economics']=store.economics(rid);value['attempts']=store.attempts(rid)
        if r['finished_at']:
            from datetime import datetime
            value['elapsed_ms']=round((datetime.fromisoformat(r['finished_at'])-datetime.fromisoformat(r['created_at'])).total_seconds()*1000)
        return value
    @app.get('/')
    def index():return FileResponse(static/'index.html')
    @app.get('/health/live')
    def health():return {'status':'alive'}
    @app.post('/api/login')
    async def login(req:Request):
        body=await req.json();name=body.get('participant','');password=body.get('password','')
        if not isinstance(name,str) or not isinstance(password,str) or len(name)>80 or len(password)>200:raise HTTPException(400,'Invalid input')
        client=req.client.host if req.client else 'unknown';now=time.monotonic();bucket=failures[client];bucket[:]=[t for t in bucket if t>now-60]
        if len(bucket)>=10:raise HTTPException(429,'Too many login attempts')
        user=next((u for u in users if u['participant']==name),None)
        valid=user and hmac.compare_digest(user['password_hash'],password_hash(password,user['salt']))
        if not valid:bucket.append(now);raise HTTPException(401,'Invalid participant/password')
        response=JSONResponse({'participant':name});response.set_cookie(session_cookie,store.session(name),httponly=True,secure=settings.session_secure,samesite='strict',max_age=28800)
        return response
    @app.post('/api/logout')
    def logout(req:Request):
        store.logout(req.cookies.get(session_cookie,''));r=JSONResponse({'status':'signed out'});r.delete_cookie(session_cookie);return r
    @app.get('/api/environment')
    def environment(req:Request):
        p=identity(req)
        return {'participant':p,'four_model_portfolio':portfolio_enabled,'inventory_summary':bool(summary_config),'mode':settings.mode,'evidence_origin':'synthetic' if settings.mode=='test' else 'live',
            'retrieval_backend':settings.retrieval,'identity_type':os.getenv('RETAIL_IDENTITY','unverified-local'),
             'source_revision':os.getenv('RETAIL_REVISION','working-copy'),'policies':list(MODES),
            'versions':{k:__import__('importlib.metadata',fromlist=['version']).version(k) for k in ['litellm','nemo-switchyard','switchyard-litellm']},
            'switchyard_parameters':{'confidence_threshold':.3,'recent_window':8,'picker':'efficient_first'},
            'caveats':['Identity label is configuration, not proof of IAM signing.','Trained classifier uses historical portfolio outcomes; retail-pair calibration pending.','Gateway uses embedded LiteLLM; auth/allowlists are application-enforced.']}
    @app.get('/api/threshold-replay')
    async def threshold_replay(req: Request):
        identity(req)
        from .routing import stage_decision
        config = json.loads(Path(os.environ['RETAIL_MODEL_CONFIG']).read_text())
        candidates = [config['models'][role]['litellm_params']['model'] for role in ('capable', 'efficient')]
        messages = experiment.replay_messages()
        return {'tool': 'get_inventory', 'error': experiment.inventory_failure()['error']['type'],
                'decisions': [await stage_decision(messages, candidates, value) for value in experiment.THRESHOLDS]}

    @app.get('/api/runs')
    def runs(req:Request):return [detail(r) for r in store.list(identity(req))]
    @app.post('/api/runs',status_code=202)
    async def submit(req:Request):
        p=identity(req);body=await req.json()
        if not isinstance(body, dict) or set(body)-{'case_id','policy','use_tools','question','threshold'}:raise HTTPException(400,'Unknown request properties')
        case=body.get('case_id');policy=body.get('policy');use=body.get('use_tools',True)
        if not isinstance(case, str) or case not in GUIDED_CASES | {'custom', experiment.CASE} or not isinstance(policy, str) or policy not in MODES or not isinstance(use,bool):raise HTTPException(400,'Invalid case/policy')
        threshold = body.get('threshold')
        if case == experiment.CASE:
            if threshold not in experiment.THRESHOLDS or policy != 'switchyard' or not use:
                raise HTTPException(400, 'Select a Lab 4 threshold with Switchyard and retail tools enabled')
        elif 'threshold' in body:
            raise HTTPException(400, 'Threshold selection is available only in the Lab 4 experiment')
        question = body.get('question')
        if case == 'custom':
            if not isinstance(question, str) or not question.strip() or len(question) > 1000:
                raise HTTPException(400, 'Enter a question of 1 to 1,000 characters')
            question = question.strip()
        elif 'question' in body:
            raise HTTPException(400, 'Choose Ask your own question to submit a question')
        if any(r['status'] not in TERMINAL for r in store.list(p)):raise HTTPException(409,'A participant run is already active')
        rid=store.create(p,case,policy,question,threshold)
        task=asyncio.create_task(runner.run(rid,p,case,policy,use));tasks.add(task);task.add_done_callback(tasks.discard)
        return {'id':rid}
    @app.get('/api/runs/{rid}')
    def get_run(rid:str,req:Request):p,r=owned(req,rid);return detail(r)
    @app.post('/api/runs/{rid}/cancel')
    def cancel(rid:str,req:Request):
        owned(req,rid);store.cancel(rid);return {'status':'cancellation requested; current paid call may finish'}
    @app.get('/api/runs/{rid}/events')
    async def events(rid:str,req:Request,after:int=0):
        owned(req,rid)
        try:cursor=max(after,int(req.headers.get('last-event-id','0')))
        except ValueError:raise HTTPException(400,'Invalid cursor')
        async def stream():
            nonlocal cursor
            while True:
                if await req.is_disconnected():return
                rows=store.events(rid,cursor)
                for event in rows:
                    cursor=event['sequence'];yield f'id: {cursor}\ndata: {json.dumps(event)}\n\n'
                if store.get(rid)['status'] in TERMINAL:return
                yield ': keepalive\n\n';await asyncio.sleep(.3)
        return StreamingResponse(stream(),media_type='text/event-stream',headers={'X-Accel-Buffering':'no'})
    @app.get('/api/runs/{rid}/export')
    def export(rid:str,req:Request):
        p,r=owned(req,rid);return JSONResponse({'run':detail(r),'events':store.events(rid)},headers={'Content-Disposition':'attachment; filename=retail-run.json'})
    @app.get('/api/comparisons/{case_id}')
    def compare(case_id:str,req:Request,monthly_tasks:int=1000):
        if case_id not in GUIDED_CASES or not 0<=monthly_tasks<=10000000:raise HTTPException(400,'Invalid comparison')
        rows=[detail(r) for r in store.comparison_runs(identity(req), case_id)]
        # Compare only the latest recorded configuration/data cohort. Failed runs in
        # that cohort remain included; older incompatible runs stay in run history.
        all_count=len(rows)
        def signature(r):
            first=next((e for e in store.events(r['id']) if e['type']=='run_started'),{})
            return (first.get('configuration_fingerprint','unrecorded'),first.get('data_fingerprint','unrecorded'))
        latest_signature=signature(rows[0]) if rows else None
        rows=[r for r in rows if signature(r)==latest_signature]
        output=[]
        for policy in MODES:
            rs=[r for r in rows if r['policy']==policy];costs=[r['economics']['total_model_cost_usd'] for r in rs]
            complete=bool(rs) and all(c is not None for c in costs)
            successes=sum(r['verdict'] is not None and r['verdict'].get('passed') is True for r in rs)
            total=sum(costs) if complete else None
            attempts = [attempt for run in rs for attempt in run['attempts']]
            model_calls = Counter(attempt.get('model') or 'unknown' for attempt in attempts)
            def token_total(field):
                values = [attempt.get(field) for attempt in attempts]
                return sum(values) if values and None not in values else None
            output.append({'policy':policy,'runs':len(rs),'successes':successes,'quality_assessment':'deterministic constraints only; human review required',
              'model_calls':dict(model_calls),'input_tokens':token_total('input_tokens'),'output_tokens':token_total('output_tokens'),
              'total_model_cost_usd':total,'cost_per_success_usd':total/successes if total is not None and successes else None,
              'mean_latency_ms':sum(r.get('elapsed_ms',0) for r in rs)/len(rs) if rs else None,
              'projected_monthly_model_usd':total/len(rs)*monthly_tasks if total is not None and rs else None,'coverage':'complete' if complete else 'partial-or-no-runs'})
        baseline=next(x for x in output if x['policy']=='baseline')
        signatures=set()
        for r in rows:
            first=next((e for e in store.events(r['id']) if e['type']=='run_started'),{})
            signatures.add((first.get('configuration_fingerprint','unrecorded'),first.get('data_fingerprint','unrecorded')))
        matched=len(signatures)==1 and all('unrecorded' not in signature for signature in signatures)
        for row in output:
            comparable=matched and row['runs']>0 and row['runs']==baseline['runs'] and row['total_model_cost_usd'] is not None and baseline['total_model_cost_usd'] is not None
            row['matched_configuration']=comparable
            row['equal_critical_quality']=comparable and row['successes']==row['runs'] and baseline['successes']==baseline['runs']
            row['model_cost_difference_usd']=baseline['total_model_cost_usd']-row['total_model_cost_usd'] if comparable else None
            row['difference_percent']=100*row['model_cost_difference_usd']/baseline['total_model_cost_usd'] if comparable and baseline['total_model_cost_usd'] else None
            row['projected_monthly_difference_usd']=row['model_cost_difference_usd']/row['runs']*monthly_tasks if comparable else None
        return {'case_id':case_id,'cohort':latest_signature,'excluded_incompatible_runs':all_count-len(rows),'monthly_tasks_assumed' :monthly_tasks,'evidence_origin':'synthetic' if settings.mode=='test' else 'live','policies':output,
          'limitations':['Same configured case; review source/config/version consistency before claiming matched results.','Projections exclude hosting, database, network and freight.','Routine/Spanish require human grading and have no automatic success claims.']}
    @app.post('/api/access-check')
    async def access_check(req:Request):
        p=identity(req);rid=store.create(p,'access-check','authorization')
        keys=json.loads(settings.gateway_tokens_file.read_text());key=next(x['token'] for x in keys if x['participant']==p)
        async with httpx.AsyncClient(timeout=10,trust_env=False) as c:
            response=await c.post(settings.gateway_url+'/v1/chat/completions',headers={'Authorization':'Bearer '+key},json={'model':'retail-admin-test','messages':[{'role':'user','content':'Access check'}],'metadata':{'run_id':rid}})
        store.status(rid,'completed',verdict={'passed':response.status_code==403,'assessment':'gateway application allowlist; not native LiteLLM Proxy key enforcement'})
        return {'http_status':response.status_code,'expected_denial':response.status_code==403,'inference_attempts':len(store.attempts(rid)),'enforcement':'gateway application allowlist'}
    return app

def main():
    import uvicorn
    uvicorn.run(create_app(),host=os.getenv('RETAIL_BIND','127.0.0.1'),port=int(os.getenv('RETAIL_APP_PORT','8080')),access_log=False)
if __name__=='__main__':main()
