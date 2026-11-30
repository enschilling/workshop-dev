"""Exercise HTTP auth -> app -> real LiteLLM/Switchyard -> provider -> tools -> ledger.

Synthetic-provider mode is the default allowed target. Live OCI requires explicit opt-in.
"""
import argparse,json,time
from pathlib import Path
import httpx

p=argparse.ArgumentParser();p.add_argument('--base-url',default='http://127.0.0.1:8781');p.add_argument('--access-file',type=Path,required=True);p.add_argument('--out',type=Path,required=True);p.add_argument('--allow-live-oci',action='store_true');p.add_argument('--repetitions',type=int,default=1);a=p.parse_args()
if not 1<=a.repetitions<=3:raise SystemExit('Use 1â€“3 bounded repetitions')
access=json.loads(a.access_file.read_text());primary=access[-1]
headers={'X-Retail-Request':'1'};records=[];checks={}
with httpx.Client(base_url=a.base_url,headers=headers,timeout=160,trust_env=False) as c:
    checks['unauthenticated_denied']=c.get('/api/runs').status_code==401
    r=c.post('/api/login',json=primary);r.raise_for_status()
    env=c.get('/api/environment').json()
    if env['evidence_origin']!='synthetic' and not a.allow_live_oci:raise SystemExit('Live inference requires --allow-live-oci')
    checks['unknown_properties_denied']=c.post('/api/runs',json={'case_id':'bridge','policy':'baseline','participant':'other'}).status_code==400
    checks['arbitrary_model_denied']=c.post('/api/runs',json={'case_id':'bridge','policy':'provider/random'}).status_code==400
    for repeat in range(a.repetitions):
        for case in ['bridge','bridge-recovery']:
            for policy in ['baseline','trained','switchyard']:
                
                if env['evidence_origin']!='synthetic':time.sleep(16)  # Keep test traffic below the real 30 RPM limit.
                response=c.post('/api/runs',json={'case_id':case,'policy':policy});response.raise_for_status();rid=response.json()['id']
                deadline=time.monotonic()+150
                while time.monotonic()<deadline:
                    run=c.get('/api/runs/'+rid).json()
                    if run['status'] in ('completed','failed','cancelled'):break
                    time.sleep(.2)
                assert run['status']=='completed',f'{case}/{policy}: {run["status"]}'
                assert run['verdict']['passed'],f'{case}/{policy}: rubric failed'
                stream=c.get('/api/runs/'+rid+'/events');stream.raise_for_status()
                events=[json.loads(line[6:]) for line in stream.text.splitlines() if line.startswith('data: ')]
                assert len({e['event_id'] for e in events})==len(events)
                assert all(e['evidence_origin']==env['evidence_origin'] for e in events)
                routed=[e for e in events if e['type']=='routing_decided']
                if policy=='switchyard':assert any(e.get('engine')=='NVIDIA NeMo Switchyard' for e in routed)
                if policy=='trained':assert any(e.get('engine')=='outcome-label logistic classifier' for e in routed)
                assert any(e['type']=='retrieval_completed' for e in events)
                assert all(x['status']=='completed' and x.get('input_tokens') is not None for x in run['attempts'])
                assert run['economics']['coverage']=='complete'
                last=events[-1]['sequence'];assert 'data: ' not in c.get('/api/runs/'+rid+'/events',headers={'Last-Event-ID':str(last)}).text
                export=c.get('/api/runs/'+rid+'/export');assert 'Authorization' not in export.text and 'password_hash' not in export.text
                records.append({'case_id':case,'policy':policy,'run_id':rid,'passed':True,'economics':run['economics'],
                    'selected_models':[e.get('selected_model') for e in routed],
                    'routing_evidence':[e.get('evidence') for e in routed if e.get('engine')=='NVIDIA NeMo Switchyard']})
                print(f'PASS {case}/{policy}: {len(run["attempts"])} calls; {run["economics"]["coverage"]} usage',flush=True)
    response=c.post('/api/access-check',json={});response.raise_for_status();check=response.json()
    checks['registered_disallowed_group_denied']=check['expected_denial'] and check['inference_attempts']==0
    if len(access)>1:
        with httpx.Client(base_url=a.base_url,headers=headers,timeout=10,trust_env=False) as other:
            other.post('/api/login',json=access[0]).raise_for_status()
            checks['cross_participant_run_denied']=other.get('/api/runs/'+records[-1]['run_id']).status_code==404
            checks['cross_participant_export_denied']=other.get('/api/runs/'+records[-1]['run_id']+'/export').status_code==404
    comparison=c.get('/api/comparisons/bridge').json()
    assert all(checks.values()),checks
    result={'scope':'actual HTTP app + real LiteLLM Router + real Switchyard; provider origin labeled below',
      'evidence_origin':env['evidence_origin'],'retrieval_backend':env['retrieval_backend'],'identity_type':env['identity_type'],
      'checks':checks,'checks_not_run':[] if len(access)>1 else ['cross-participant run/export isolation: only one target participant configured'],'runs':records,'comparison':comparison,
      'limitations':['Synthetic provider does not validate OCI or answer quality from a real LLM.' if env['evidence_origin']=='synthetic' else 'Critical-constraint grading; prose still requires review.','Gateway scopes are application enforcement, not LiteLLM Proxy virtual keys.']}
    a.out.parent.mkdir(parents=True,exist_ok=True);a.out.write_text(json.dumps(result,indent=2)+'\n')
print('E2E checks passed; sanitized evidence written.')
