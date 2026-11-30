"""Loopback-only live inference validation with existing operator auth. Not VM identity proof."""
import argparse,asyncio,json,os,sys
from pathlib import Path
import uvicorn
p=argparse.ArgumentParser();p.add_argument('--config',type=Path,required=True);p.add_argument('--private-directory',type=Path,required=True);p.add_argument('--operator-validation',action='store_true');a=p.parse_args()
if not a.operator_validation:raise SystemExit('Explicit operator-validation opt-in required')
root=Path(__file__).resolve().parents[1];sys.path.insert(0,str(root));private=a.private_directory.resolve();config=a.config.resolve()
if json.loads(config.read_text())['oci_auth']!='operator_api_key':raise SystemExit('This launcher is only for operator-auth validation')
os.environ.update(RETAIL_DB=str(private/'retail.sqlite'),RETAIL_AUTH_FILE=str(private/'users.json'),RETAIL_GATEWAY_KEYS=str(private/'gateway-keys.json'),RETAIL_MODEL_CONFIG=str(config),RETAIL_GATEWAY_URL='http://127.0.0.1:8785',RETAIL_MODE='live',RETAIL_SECURE_COOKIE='0',RETAIL_IDENTITY='operator-api-key validation; VM principal not verified')
from retail.app import create_app
from retail.gateway import create_app as gateway
async def main():
    servers=[uvicorn.Server(uvicorn.Config(app,host='127.0.0.1',port=port,access_log=False,log_level='warning')) for app,port in [(gateway(config),8785),(create_app(),8784)]]
    print('Loopback live-OCI validation: http://127.0.0.1:8784 ; operator identity, not VM identity',flush=True)
    await asyncio.gather(*(s.serve() for s in servers))
if __name__=='__main__':asyncio.run(main())
