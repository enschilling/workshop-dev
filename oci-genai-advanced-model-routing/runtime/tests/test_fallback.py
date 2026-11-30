import asyncio
import socket
import pytest
import uvicorn
from retail.store import Store
from retail.gateway import Engine
from retail import mock_provider


def test_allowance_retains_unknown_reservations(tmp_path):
    store = Store(tmp_path / 'ledger.sqlite')
    store.reserve('unknown', .75, 1)
    store.settle('unknown', None)
    with pytest.raises(RuntimeError):
        store.reserve('blocked', .3, 1)
    store.settle('unknown', .2)
    store.reserve('permitted', .3, 1)


@pytest.mark.asyncio
async def test_real_litellm_fallback_keeps_unknown_failed_cost(tmp_path, monkeypatch):
    monkeypatch.setenv('MOCK_FAIL_CAPABLE', '1')
    mock_provider.failed = False
    sock = socket.socket()
    sock.bind(('127.0.0.1', 0))
    port = sock.getsockname()[1]
    server = uvicorn.Server(uvicorn.Config(mock_provider.app, log_level='error', access_log=False))
    task = asyncio.create_task(server.serve(sockets=[sock]))
    while not server.started:
        await asyncio.sleep(.01)
    store = Store(tmp_path / 'ledger.sqlite')
    rid = store.create('a', 'routine', 'baseline')
    config = {'evidence_origin': 'synthetic', 'models': {role: {
        'litellm_params': {'model': 'openai/retail-' + role,
                           'api_base': f'http://127.0.0.1:{port}/v1', 'api_key': 'synthetic'},
        'price_per_million': {'input': 1, 'output': 1}}
        for role in ('capable', 'efficient')}}
    engine = Engine(config, store)
    try:
        result = await engine.complete({'model': 'retail-baseline',
            'messages': [{'role': 'user', 'content': 'Check supplier policy'}],
            'metadata': {'run_id': rid}}, 'a')
        assert result['routing']['fallbacks'] == 1
        attempts = store.attempts(rid)
        assert [a['status'] for a in attempts] == ['failed', 'completed']
        assert attempts[0]['cost'] is None
        assert attempts[1]['model'] == 'openai/retail-efficient'
        assert store.economics(rid)['total_model_cost_usd'] is None
        assert store.economics(rid)['known_subtotal_usd'] > 0
        assert any(e['type'] == 'fallback_started' for e in store.events(rid))
    finally:
        engine.close()
        server.should_exit = True
        await task
