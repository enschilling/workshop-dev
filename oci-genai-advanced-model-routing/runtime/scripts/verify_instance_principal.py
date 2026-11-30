"""Run inside the gateway container on the dedicated OCI VM; never exports tokens.

Makes two small native OCI calls. Forces the old SDK token-validity predicate
false before the second call to exercise the real automatic refresh path.
This is a forced-refresh integration test, not an hour-long expiry soak.
"""
import asyncio,hashlib,json,os,urllib.request
from pathlib import Path
import oci
from retail.gateway import create_app

async def main():
    cfg=json.loads(Path(os.environ['RETAIL_MODEL_CONFIG']).read_text())
    if cfg.get('oci_auth')!='instance_principal':raise SystemExit('Instance-principal config required')
    if cfg.get('operator_sdk_config'):raise SystemExit('Operator authentication is forbidden for this proof')
    req=urllib.request.Request('http://169.254.169.254/opc/v2/instance/id',headers={'Authorization':'Bearer Oracle'})
    with urllib.request.urlopen(req,timeout=10) as response:instance_id=response.read().decode().strip().strip('"')
    if instance_id!=os.environ['EXPECTED_INSTANCE_ID']:raise SystemExit('Unexpected VM metadata identity')
    gateway=create_app();engine=gateway.state.engine
    participant=json.loads(Path(os.environ['RETAIL_GATEWAY_KEYS']).read_text())[0]['participant']
    rid=engine.store.create(participant,'identity-refresh-proof','baseline')
    engine.store.status(rid,'running')
    body={'model':'retail-baseline','metadata':{'run_id':rid},'messages':[{'role':'user','content':'Reply with the single word Ready.'}],'max_tokens':256}
    try:
        first=await engine.complete(body,participant)
        signer=engine.sender.signer.signer
        if not isinstance(signer,oci.auth.signers.InstancePrincipalsSecurityTokenSigner):raise RuntimeError('Wrong signer class')
        federation=signer.federation_client
        initial_hash=hashlib.sha256(federation.security_token.security_token.encode()).hexdigest()
        refreshed=[];original=federation._refresh_security_token_inner
        def count_refresh():
            result=original();refreshed.append(True);return result
        federation._refresh_security_token_inner=count_refresh
        federation.security_token.valid_with_jitter=lambda:False
        second=await engine.complete(body,participant)
        final_hash=hashlib.sha256(federation.security_token.security_token.encode()).hexdigest()
        if not refreshed:raise RuntimeError('Real SDK refresh was not observed')
        if initial_hash==final_hash:raise RuntimeError('Security token did not change after actual refresh')
        attempts=engine.store.attempts(rid)
        if len(attempts)!=2 or any(a['status']!='completed' for a in attempts):raise RuntimeError('Both live attempts must complete')
        engine.store.status(rid,'completed',verdict={'passed':True,'assessment':'native instance-principal signing and forced automatic refresh'})
        print(json.dumps({'passed':True,'identity':'OCI instance principal','metadata_matches_expected_vm':True,
            'signer_class':type(signer).__name__,'actual_sdk_refreshes':len(refreshed),'token_changed':True,
            'provider_calls':2,'usage_coverage':engine.store.economics(rid)['coverage'],
            'computed_model_cost_usd':engine.store.economics(rid)['total_model_cost_usd'],
            'run_id':rid,'limitations':['Forced token-invalidity integration test; natural-expiry soak not performed.','No security tokens, certificates or private keys are exported.']},indent=2))
    except Exception:
        engine.store.status(rid,'failed')
        raise
    finally:engine.close()

if __name__=='__main__':asyncio.run(main())
