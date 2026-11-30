import asyncio,json,sys
from pathlib import Path
import pytest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from retail.store import Store
from retail.tools import Tools
from retail.runner import grade
from retail.routing import Policy
from litellm.types.router import RoutingContext

DATA=Path(__file__).resolve().parents[2]/'files/scenario'

def test_unknown_usage_is_not_free_and_replay_is_idempotent(tmp_path):
    s=Store(tmp_path/'data.sqlite');rid=s.create('a','bridge','switchyard')
    s.attempt(rid,{'id':'a1','model':'m','status':'failed','cost':None})
    assert s.economics(rid)['total_model_cost_usd'] is None
    s.event(rid,'run_started',{},event_id='e1');s.event(rid,'run_started',{},event_id='e1')
    assert len(s.events(rid))==1
    s.attempt(rid,{'id':'a1','model':'m','status':'completed','cost':.01})
    assert s.economics(rid)['total_model_cost_usd']==.01
    assert s.economics(rid)['attempts']==1

def test_sessions_and_cross_scope(tmp_path):
    s=Store(tmp_path/'data.sqlite');token=s.session('a');rid=s.create('a','bridge','baseline')
    assert s.participant(token)=='a';assert s.get(rid,'b') is None
    s.logout(token);assert s.participant(token) is None

def test_tools_and_arithmetic():
    t=Tools(DATA);out=t.execute('evaluate_bridge_options',{'scenario_id':'SH-204'},'a')
    assert out['east_gap_units']==60 and out['best_option']['option_id']=='DC-EAST-60'
    with pytest.raises(ValueError):t.execute('get_inventory',{'sku':'OTHER'},'a')
    with pytest.raises(ValueError):t.execute('get_inventory',{'sku':'TRAIL-750','participant':'b'},'a')
    assert t.execute('search_policy',{'query':'freight cap'},'a')['backend']=='fixture-lexical'

def test_correct_route_does_not_establish_quality():
    assert grade('bridge','confident but wrong',set())['passed'] is False
    assert grade('routine','plausible answer',set())['passed'] is None

@pytest.mark.asyncio
async def test_real_switchyard_normal_and_error_evidence():
    p=Policy('switchyard');messages=[{'role':'user','content':'Check shipment'}]
    ctx=RoutingContext(raw_messages=messages,structured_messages=messages,candidate_models=['openai/capable','openai/efficient'])
    out=await p.run(ctx)
    assert out.candidate_models==['openai/efficient']
    assert out.signals['retail_decision']['engine']=='NVIDIA NeMo Switchyard'
    assert out.signals['retail_decision']['evidence'] is not None
    messages += [{'role':'assistant','content':None,'tool_calls':[{'id':'call1','type':'function','function':{'name':'get_inventory','arguments':'{"sku":"TRAIL-750"}'}}]},
      {'role':'tool','tool_call_id':'call1','content':json.dumps({'error':{'type':'ConnectionRefusedError','message':'Controlled read failure'},'retryable':True})}]
    ctx=RoutingContext(raw_messages=messages,structured_messages=messages,candidate_models=['openai/capable','openai/efficient'])
    out=await p.run(ctx);decision=out.signals['retail_decision']
    assert decision['engine']=='NVIDIA NeMo Switchyard'
    assert decision['evidence'] is not None
    # The algorithm, not the test, decides whether one error merits escalation.
    assert out.candidate_models==['openai/capable']
    assert decision['evidence']['source']=='dimensions'
