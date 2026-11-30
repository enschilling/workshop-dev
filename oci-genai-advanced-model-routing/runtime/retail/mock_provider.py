"""Synthetic provider ONLY for tests. Routing still executes real library code."""
import asyncio, json, os, time
from fastapi import FastAPI,Request
from fastapi.responses import JSONResponse
app=FastAPI();calls=[];failed=False
@app.post('/v1/chat/completions')
async def complete(req:Request):
    global failed
    b=await req.json();calls.append({'model':b['model'],'tools':bool(b.get('tools'))});await asyncio.sleep(.3)
    if os.getenv('MOCK_FAIL_CAPABLE')=='1' and 'capable' in b['model'] and not failed:
        failed=True;return JSONResponse({'error':{'message':'Controlled test outage','type':'server_error'}},status_code=503)
    results=[m for m in b['messages'] if m['role']=='tool'];message={'role':'assistant','content':None}
    if b.get('tools') and not results:
        values={'get_shipment':{'shipment_id':'SH-204'},'get_inventory':{'sku':'TRAIL-750'},'get_demand':{'sku':'TRAIL-750'},'search_policy':{'query':'SH-204 disruption freight cap transfer policy'},'evaluate_bridge_options':{'scenario_id':'SH-204'}}
        message['tool_calls']=[{'id':'call_'+name,'type':'function','function':{'name':name,'arguments':json.dumps(values[name])}} for name in values]
        finish='tool_calls'
    elif results and any('"error"' in m['content'] for m in results) and len([m for m in results if m['tool_call_id'].startswith('call_get_inventory')])<2:
        message['tool_calls']=[{'id':'call_get_inventory_retry','type':'function','function':{'name':'get_inventory','arguments':'{"sku":"TRAIL-750"}'}}];finish='tool_calls'
    elif results:
        message['content']=json.dumps({'recommendation':'Recommend a 60-unit distribution-center transfer to East.','sku':'TRAIL-750','east_gap_units':60,'transfer_units':60,'source':'DC','arrival_start_day':2,'freight_usd':60,'policy_id':'HR-SUP-01','policy_version':'2026-11-29','executed':False,'assumptions':['Demand stays 20/day','No other DC commitments','Approved compatible lots']});finish='stop'
    else:
        text=b['messages'][-1].get('content','')
        message['content']='El envío SH-204 llegará al inicio del día 6.' if 'español' in text else 'Confirm stock, demand, arrival timing and supplier policy. Compare eligible transfers and incremental freight before expediting.';finish='stop'
    return {'id':'synthetic-completion','object':'chat.completion','created':int(time.time()),'model':b['model'],'choices':[{'index':0,'message':message,'finish_reason':finish}],'usage':{'prompt_tokens':max(50,len(json.dumps(b['messages']))//4),'completion_tokens':100,'total_tokens':max(50,len(json.dumps(b['messages']))//4)+100}}
@app.get('/calls')
def get_calls():return calls
