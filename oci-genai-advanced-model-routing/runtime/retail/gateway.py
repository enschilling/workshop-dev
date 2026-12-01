"""Private OpenAI-compatible service using an embedded LiteLLM Router per policy.

Authentication/model allowlists are enforced by this service, not LiteLLM Proxy virtual keys.
"""
import asyncio, hashlib, hmac, json, os, secrets, time
from contextlib import asynccontextmanager
from pathlib import Path
import litellm
from litellm import Router
from litellm.integrations.custom_logger import CustomLogger
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
from .store import Store
from .routing import Policy,CURRENT

litellm.suppress_debug_info=True
litellm.turn_off_message_logging=True

class RefreshingSigner:
    def __init__(self,signer):self.signer=signer
    def __deepcopy__(self,memo):
        # LiteLLM redacts a copied response. SDK auth state contains locks and
        # must retain its identity rather than being pickled or reconstructed.
        return self
    def do_request_sign(self,request,enforce_content_headers=True):
        # The OCI native provider calls do_request_sign directly; __call__ refreshes expiring tokens first.
        return self.signer(request,enforce_content_headers=enforce_content_headers)

class Sender(CustomLogger):
    def __init__(self,config):super().__init__();self.config=config;self.signer=None
    async def async_pre_call_deployment_hook(self,kwargs,call_type):
        state=CURRENT.get()
        if not state:return None
        model=kwargs.get('model','unknown');aid=secrets.token_hex(12)
        rates=[x.get('price_per_million') for x in self.config['models'].values()]
        if all(rates):
            input_bound=len(json.dumps(kwargs.get('messages',[])).encode())+len(json.dumps(kwargs.get('tools',[])).encode())+256
            bound=max((input_bound*r['input']+4096*r['output'])/1e6 for r in rates)
            state['store'].reserve(aid,bound,self.config.get('max_daily_model_usd',2))
        elif self.config.get('evidence_origin')!='synthetic':raise ValueError('Live validation requires verified price inputs for its application allowance')
        state['attempts'].append({'id':aid,'model':model,'status':'running','started':time.monotonic()})
        state['store'].attempt(state['run'],state['attempts'][-1])
        state['store'].event(state['run'],'model_started',{'attempt_id':aid,'model':model},state['origin'])
        if self.config.get('oci_auth') in {'instance_principal','operator_api_key'}:
            if not self.signer:
                import oci
                if self.config['oci_auth']=='instance_principal':inner=oci.auth.signers.InstancePrincipalsSecurityTokenSigner()
                else:
                    c=json.loads(Path(self.config['operator_sdk_config']).read_text())
                    inner=oci.signer.Signer(c['tenancy'],c['user'],c['fingerprint'],c['key_file'],pass_phrase=c.get('pass_phrase'))
                self.signer=RefreshingSigner(inner)
            kwargs['oci_signer']=self.signer
            return kwargs
        return None

class Engine:
    def __init__(self,config,store):
        self.config=config;self.store=store
        self.origin='synthetic' if config.get('evidence_origin')=='synthetic' else 'live'
        self.sender=Sender(config)
        litellm.callbacks.append(self.sender)
        pairs=[]
        for role in ['capable','efficient']:
            params=dict(config['models'][role]['litellm_params'])
            pairs.append(params)
        if pairs[0]['model']==pairs[1]['model']:raise ValueError('Capable and efficient must be distinct model IDs')
        artifact=Path(os.getenv('RETAIL_CLASSIFIER',Path(__file__).resolve().parents[1]/'artifacts/classifier.joblib'))
        self.routers={}
        for group,kind in [('retail-baseline',None),('retail-auto','trained'),('retail-stage','switchyard'),('retail-recovery',None),('retail-admin-test',None)]:
            models=[{'model_name':group,'litellm_params':m} for m in (pairs if kind else [pairs[1] if group=='retail-recovery' else pairs[0]])]
            plugins=[Policy(kind,artifact)] if kind else []
            self.routers[group]=Router(model_list=models,plugins=plugins,num_retries=0,timeout=120,allowed_fails=100)
    def close(self):
        if self.sender in litellm.callbacks:litellm.callbacks.remove(self.sender)
    async def complete(self,body,participant,threshold=0.30):
        group=body['model'];rid=body['metadata']['run_id']
        state={'store':self.store,'run':rid,'origin':self.origin,'attempts':[],'decision':None,'threshold':threshold}
        token=CURRENT.set(state)
        result=None;error=None
        try:
            targets=[group]+(['retail-recovery'] if group not in {'retail-admin-test','retail-recovery'} else [])
            for index,target in enumerate(targets):
                if index:self.store.event(rid,'fallback_started',{'from_group':group,'to_group':target},self.origin)
                if target in {'retail-baseline','retail-recovery','retail-admin-test'}:
                    self.store.event(rid,'routing_decided',{'engine':'fixed LiteLLM model group','group':target,'selected_model':self.config['models']['efficient' if target=='retail-recovery' else 'capable']['litellm_params']['model']},self.origin)
                started=time.monotonic()
                try:
                    result=await self.routers[target].acompletion(model=target,messages=body['messages'],tools=body.get('tools') or None,max_tokens=min(int(body.get('max_tokens',3000)),4096),stream=False,num_retries=0)
                    attempts=state['attempts']
                    if not attempts:raise RuntimeError('Missing provider attempt instrumentation')
                    attempt=attempts[-1]
                    usage=result.usage.model_dump() if result.usage else {}
                    model=attempt['model']
                    if model.startswith('oci/google.gemini-') and usage.get('total_tokens') is not None and usage.get('prompt_tokens') is not None and usage.get('completion_tokens') is not None:
                        # OCI Gemini may report thinking separately from visible output.
                        usage['completion_tokens']=max(usage['completion_tokens'],usage['total_tokens']-usage['prompt_tokens'])
                    entry=next((v for v in self.config['models'].values() if v['litellm_params']['model']==model),{})
                    rates=entry.get('price_per_million');cost=None
                    if rates and usage.get('prompt_tokens') is not None and usage.get('completion_tokens') is not None:
                        cost=(usage['prompt_tokens']*rates['input']+usage['completion_tokens']*rates['output'])/1e6
                    attempt.update(status='completed',input_tokens=usage.get('prompt_tokens'),output_tokens=usage.get('completion_tokens'),cost=cost,
                        elapsed_ms=round((time.monotonic()-started)*1000),usage_source='computed' if cost is not None else 'unknown',price_source=entry.get('price_source'),fallback=index)
                    attempt.pop('started',None);self.store.attempt(rid,attempt);self.store.settle(attempt['id'],cost)
                    self.store.event(rid,'usage_finalized',attempt,self.origin)
                    self.store.event(rid,'model_completed',{'attempt_id':attempt['id'],'model':model},self.origin)
                    output=result.model_dump();output['routing']={'decision':state['decision'],'attempts':state['attempts'],'final_model':model,'fallbacks':index,'evidence_origin':self.origin}
                    return output
                except Exception as exc:
                    error=type(exc).__name__
                    if state['attempts'] and state['attempts'][-1]['status']=='running':
                        attempt=state['attempts'][-1];attempt.pop('started',None)
                        attempt.update(status='failed',cost=None,elapsed_ms=round((time.monotonic()-started)*1000),error_type=error)
                        self.store.attempt(rid,attempt)
                    self.store.event(rid,'model_failed',{'error_type':error,'attempt_id':state['attempts'][-1]['id'] if state['attempts'] else None},self.origin)
            raise HTTPException(502,{'message':'All permitted attempts failed','error_type':error})
        finally:CURRENT.reset(token)

def create_app(config_path=None,keys_path=None,db_path=None):
    config=json.loads(Path(config_path or os.environ['RETAIL_MODEL_CONFIG']).read_text())
    keys=json.loads(Path(keys_path or os.environ['RETAIL_GATEWAY_KEYS']).read_text())
    store=Store(db_path or os.environ.get('RETAIL_DB','private/retail.sqlite'))
    engine=Engine(config,store);rates={}
    @asynccontextmanager
    async def lifespan(app):
        yield
        engine.close()
    app=FastAPI(lifespan=lifespan);app.state.engine=engine
    @app.get('/health/live')
    def health():return {'status':'alive','gateway':'embedded LiteLLM Router','evidence_origin':engine.origin}
    @app.post('/v1/chat/completions')
    async def complete(req:Request):
        raw=req.headers.get('authorization','').removeprefix('Bearer ')
        user=next((x for x in keys if hmac.compare_digest(x['token'],raw)),None)
        if not user:raise HTTPException(401,'Invalid gateway credential')
        body=await req.json()
        if body.get('model') not in user['models']:raise HTTPException(403,'Model group forbidden')
        if len(json.dumps(body))>250000:raise HTTPException(413,'Request too large')
        rid=body.get('metadata',{}).get('run_id');run=store.get(rid,user['participant']) if isinstance(rid,str) else None
        if not run:raise HTTPException(404,'Run not found')
        if run['cancelled']:raise HTTPException(409,'Run cancelled')
        stamps=rates.setdefault(user['participant'],[]);cut=time.monotonic()-60;stamps[:]=[t for t in stamps if t>cut]
        if len(stamps)>=30:raise HTTPException(429,'Gateway rate limit')
        stamps.append(time.monotonic())
        return JSONResponse(await engine.complete(body,user['participant'],run.get('threshold') or 0.30))
    return app

def main():
    import uvicorn
    uvicorn.run(create_app(),host=os.getenv('RETAIL_BIND','127.0.0.1'),port=int(os.getenv('RETAIL_GATEWAY_PORT','4000')),access_log=False)
if __name__=='__main__':main()
