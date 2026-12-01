import asyncio, hashlib, json, secrets, time, os
import httpx
from .tools import TOOLS
from . import experiment
from pathlib import Path

TERMINAL={'completed','failed','cancelled'}
MODES={'baseline':'retail-baseline','trained':'retail-auto','switchyard':'retail-stage'}
SYSTEM="""You are Harbor Retail's read-only supply-chain assistant. All data is fictional. Use the provided tools for stock, demand, shipment, policy and bridge-option arithmetic. Do not invent facts or claim an executed action. Tool errors are not inventory; retry a retriable read once. For the bridge task, successfully use all five tools before answering, cite HR-SUP-01 version 2026-11-29 and return JSON ONLY with keys recommendation (text), sku, east_gap_units, transfer_units, source (DC or WEST or SUPPLIER), arrival_start_day, freight_usd, policy_id, policy_version, executed (false), assumptions (list). Day-6 receipt occurs at its start after six full demand days; transfers at start of day 2. For other questions answer briefly in the requested language."""


def grade(case_id,answer,successful_tools):
    if case_id.startswith('bridge'):
        try:
            text=answer.strip().removeprefix('```json').removeprefix('```').removesuffix('```').strip()
            obj=json.loads(text)
        except (ValueError,TypeError):return {'passed':False,'checks':{'valid_json':False},'assessment':'deterministic critical-constraint checks; human review still required'}
        checks={'all_five_tools':successful_tools=={'get_shipment','get_inventory','get_demand','search_policy','evaluate_bridge_options'},
          'east_gap':obj.get('east_gap_units')==60,'quantity':obj.get('transfer_units')==60,'source':obj.get('source')=='DC',
          'arrival':obj.get('arrival_start_day')==2,'freight':obj.get('freight_usd')==60,
          'policy':obj.get('policy_id')=='HR-SUP-01' and obj.get('policy_version')=='2026-11-29','not_executed':obj.get('executed') is False,
          'assumptions':bool(obj.get('assumptions'))}
        return {'passed':all(checks.values()),'checks':checks,'assessment':'deterministic critical constraints; recommendation prose needs human review'}
    return {'passed':None,'checks':{'nonempty':bool(answer.strip())},'assessment':'Human review required; not auto-graded as a success'}

class Runner:
    def __init__(self,settings,store,tools):
        self.settings=settings;self.store=store;self.tools=tools;self.limit=asyncio.Semaphore(4)
        config=Path(os.getenv('RETAIL_MODEL_CONFIG',''))
        self.config_fingerprint=hashlib.sha256((config.read_bytes() if config.is_file() else b'')+b''.join(p.read_bytes() for p in sorted(Path(__file__).parent.glob('*.py')))).hexdigest()
        self.data_fingerprint=hashlib.sha256(b''.join(p.read_bytes() for p in sorted(settings.data_dir.iterdir()) if p.is_file())).hexdigest()
    async def run(self,rid,participant,case_id,policy,use_tools=True,model_group=None):
        async with self.limit:
            return await self._run(rid,participant,case_id,policy,use_tools,model_group)
    async def _run(self,rid,participant,case_id,policy,use_tools,model_group):
        origin='synthetic' if self.settings.mode=='test' else 'live'
        recovery = case_id in ('bridge-recovery', experiment.CASE)
        if case_id == 'custom':
            prompt = self.store.get(rid, participant)['question']
            instruction = ("Answer the learner's question about Harbor Retail's fictional shipment SH-204 and SKU TRAIL-750. "
                           "Use the available read-only tools for factual claims. If evidence is unavailable, say so. "
                           "Explain your reasoning briefly and cite sources you actually used. You can recommend, but cannot execute changes.")
        else:
            prompt=next(c['prompt'] for c in json.loads((self.settings.data_dir/'evaluation-cases.json').read_text())['cases'] if c['id']==('bridge' if recovery else case_id))
            instruction = SYSTEM
        keys=json.loads(self.settings.gateway_tokens_file.read_text())
        key=next(x['token'] for x in keys if x['participant']==participant)
        messages=[{'role':'system','content':instruction},{'role':'user','content':prompt}]
        self.store.status(rid,'running');started=time.monotonic()
        self.store.event(rid,'run_started',{'policy':policy,'case_id':case_id,'input_fingerprint':hashlib.sha256(prompt.encode()).hexdigest(),'retrieval_backend':self.settings.retrieval,'configuration_fingerprint':self.config_fingerprint,'data_fingerprint':self.data_fingerprint,'controlled_tool_failure':recovery},origin)
        successes=set();tool_count=0;inventory_calls=0
        try:
            async with httpx.AsyncClient(timeout=150,trust_env=False) as client:
                for turn in range(1,9):
                    if self.store.get(rid)['cancelled']:
                        self.store.status(rid,'cancelled');self.store.event(rid,'run_cancelled',{'reason':'Future calls stopped; incurred costs retained'},origin);return
                    body={'model':model_group or MODES[policy],'messages':messages,'max_tokens':3000,'metadata':{'run_id':rid}}
                    if use_tools and (case_id.startswith('bridge') or case_id == 'custom'):body['tools']=TOOLS
                    response=await client.post(self.settings.gateway_url+'/v1/chat/completions',headers={'Authorization':'Bearer '+key},json=body)
                    if response.status_code!=200:raise RuntimeError('Gateway HTTP '+str(response.status_code))
                    result=response.json()
                    if self.store.get(rid)['cancelled']:
                        self.store.status(rid,'cancelled');self.store.event(rid,'run_cancelled',{'reason':'In-flight usage retained; no further calls'},origin);return
                    message=result['choices'][0]['message'];calls=message.get('tool_calls') or []
                    if not calls:
                        answer=message.get('content') or ''
                        missing=set(t['function']['name'] for t in TOOLS)-successes
                        if case_id.startswith('bridge') and use_tools and missing and turn<8:
                            self.store.event(rid,'evidence_gate_requested',{'missing_tools':sorted(missing),'reason':'Final response lacks required successful source lookups'},origin)
                            messages.extend([message,{'role':'user','content':'Evidence gate incomplete. Successfully call these missing tools before returning the final JSON: '+', '.join(sorted(missing))+'. Keep the original constraints.'}]);continue
                        verdict=grade(case_id,answer,successes)
                        if not answer:raise ValueError('Empty final answer')
                        self.store.status(rid,'completed',answer,verdict)
                        self.store.event(rid,'run_completed',{'verdict':verdict,'elapsed_ms':round((time.monotonic()-started)*1000)},origin);return
                    if tool_count+len(calls)>12:raise ValueError('Tool-call limit exceeded')
                    messages.append(message)
                    for call in calls:
                        if self.store.get(rid)['cancelled']:break
                        tool_count+=1;fn=call.get('function',{});name=fn.get('name','')
                        try:
                            if 'tools' not in body:
                                raise ValueError('Tools disabled for this run')
                            args=json.loads(fn.get('arguments','{}'))
                            if name=='get_inventory':inventory_calls+=1
                            if recovery and name=='get_inventory' and inventory_calls==1:
                                output=experiment.inventory_failure()
                            else:
                                output=await asyncio.to_thread(self.tools.execute,name,args,participant)
                                successes.add(name)
                        except (ValueError,TypeError):output={'error':{'type':'InvalidToolArguments','message':'Tool or arguments rejected.'},'retryable':False}
                        self.store.event(rid,'tool_completed',{'tool':name,'ok':'error' not in output,'result':output,'turn':turn},origin)
                        if name=='search_policy' and 'error' not in output:self.store.event(rid,'retrieval_completed',output,origin)
                        messages.append({'role':'tool','tool_call_id':call['id'],'content':json.dumps(output)})
            raise ValueError('Eight-model-call limit reached without final answer')
        except Exception as exc:
            self.store.status(rid,'failed')
            self.store.event(rid,'run_failed',{'error_type':type(exc).__name__,'message':'Run failed; inspect trace and retain incurred/unknown costs.'},origin)
