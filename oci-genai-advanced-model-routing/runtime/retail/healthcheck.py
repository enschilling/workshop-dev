#!/usr/bin/env python
"""Single executable probe, compatible with older podman-compose quoting."""
import json,os,urllib.request

def main():
    port=int(os.getenv('RETAIL_APP_PORT') or os.getenv('RETAIL_GATEWAY_PORT','0'))
    if not 1<=port<=65535:raise SystemExit('Missing service port')
    with urllib.request.urlopen(f'http://127.0.0.1:{port}/health/live',timeout=3) as response:
        if response.status!=200 or json.load(response).get('status')!='alive':raise SystemExit(1)

if __name__=='__main__':main()
