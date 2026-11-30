import copy,json,os,subprocess,sys,threading
from pathlib import Path
from http.server import BaseHTTPRequestHandler,HTTPServer
from threading import Lock
import pytest
from litellm import ModelResponse
from retail.gateway import RefreshingSigner

def test_litellm_response_copy_preserves_opaque_sdk_auth_state():
    class Auth:
        def __init__(self):self.lock=Lock()
    signer=RefreshingSigner(Auth())
    response=ModelResponse()
    response._hidden_params['oci_signer']=signer
    redaction_copy=copy.deepcopy(response)
    assert redaction_copy._hidden_params['oci_signer'] is signer

@pytest.mark.parametrize('status,expected',[(200,0),(503,1)])
def test_executable_probe_requires_a_healthy_http_response(status,expected):
    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            self.send_response(status);self.end_headers();self.wfile.write(b'{"status":"alive"}')
        def log_message(self,*args):pass
    server=HTTPServer(('127.0.0.1',0),Handler)
    thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start()
    try:
        probe=Path(__file__).resolve().parents[1]/'retail/healthcheck.py'
        result=subprocess.run([sys.executable,str(probe)],env={**os.environ,'RETAIL_APP_PORT':str(server.server_port)},capture_output=True)
        assert (result.returncode==0)==(expected==0)
    finally:server.shutdown();thread.join();server.server_close()
