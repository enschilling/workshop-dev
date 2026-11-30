"""Start the real app and engines against a clearly synthetic local provider."""
import asyncio, json, os, sys
from pathlib import Path
import uvicorn
root=Path(__file__).resolve().parents[1];sys.path.insert(0,str(root))
private=root/'private-test'
if not (private/'users.json').exists():raise SystemExit('Run scripts/bootstrap.py --test --directory private-test first.')
models={}
for role in ['capable','efficient']:
    models[role]={'litellm_params':{'model':'openai/retail-'+role,'api_base':'http://127.0.0.1:8783/v1','api_key':'synthetic-test-key'},'price_per_million':{'input':2 if role=='capable' else .2,'output':6 if role=='capable' else .6},'price_source':'synthetic teaching rates; not provider prices'}
config=private/'models.json';config.write_text(json.dumps({'evidence_origin':'synthetic','models':models}))
os.environ.update(RETAIL_MODEL_CONFIG=str(config),RETAIL_DB=str(private/'retail.sqlite'),RETAIL_GATEWAY_KEYS=str(private/'gateway-keys.json'),RETAIL_AUTH_FILE=str(private/'users.json'),RETAIL_GATEWAY_URL='http://127.0.0.1:8782',RETAIL_SECURE_COOKIE='0',RETAIL_MODE='test',RETAIL_IDENTITY='no OCI identity; synthetic provider')
from retail.app import create_app
from retail.gateway import create_app as gateway
from retail.mock_provider import app as provider
async def main():
    servers=[uvicorn.Server(uvicorn.Config(app,host='127.0.0.1',port=port,access_log=False,log_level='warning')) for app,port in [(provider,8783),(gateway(config),8782),(create_app(),8781)]]
    print('Synthetic-provider validation workspace: http://127.0.0.1:8781',flush=True)
    await asyncio.gather(*(s.serve() for s in servers))
if __name__=='__main__':asyncio.run(main())
