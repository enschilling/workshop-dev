import json
from pathlib import Path
from types import SimpleNamespace

import httpx
from fastapi.testclient import TestClient
from retail import runner
from retail.app import create_app
from retail.settings import Settings


def test_custom_question_uses_the_runner_and_preserves_guided_totals(tmp_path, monkeypatch):
    keys = tmp_path / 'keys.json'
    keys.write_text(json.dumps([{'participant': 'learner', 'token': 'test-token'}]))
    users = tmp_path / 'users.json'
    users.write_text('[]')
    data = Path(__file__).resolve().parents[2] / 'files/scenario'
    app = create_app(Settings(data, tmp_path / 'test.db', users, 'http://test', keys, False, 'test'))
    store = app.state.store
    guided = store.create('learner', 'bridge', 'baseline')
    store.status(guided, 'completed', 'saved answer', {'passed': True})
    prompt = 'How much TRAIL-750 inventory is available at West?'
    requests = []

    def respond(request):
        body = json.loads(request.content)
        requests.append(body)
        message = {'role': 'assistant', 'content': 'See the West inventory record.'}
        if len(requests) == 1:
            message['tool_calls'] = [{'id':'inventory','type':'function','function':{
                'name':'get_inventory','arguments':json.dumps({'sku':'TRAIL-750'})}}]
        return httpx.Response(200, json={'choices':[{'message':message}]})

    def gateway_client(**kwargs):
        return httpx.AsyncClient(transport=httpx.MockTransport(respond), **kwargs)

    monkeypatch.setattr(runner, 'httpx', SimpleNamespace(AsyncClient=gateway_client))
    with TestClient(app) as client:
        client.cookies.set('retail_session', store.session('learner'))
        client.headers['X-Retail-Request'] = '1'
        before = client.get('/api/comparisons/bridge').json()
        body = {'case_id':'custom', 'policy':'switchyard'}
        for invalid in ({}, {'question':'   '}, {'question':'a'*1001}, {'question':123},
                        {'case_id':'bridge','question':prompt}):
            assert client.post('/api/runs', json={**body, **invalid}).status_code == 400
        response = client.post('/api/runs', json={**body, 'question':prompt})
        assert response.status_code == 202
        rid = response.json()['id']
        with client.stream('GET', f'/api/runs/{rid}/events') as events:
            assert 'run_completed' in events.read().decode()
        export = client.get(f'/api/runs/{rid}/export').json()
        assert requests[0]['messages'][1]['content'] == export['run']['question'] == prompt
        assert requests[0]['tools'] and requests[1]['messages'][-1]['role'] == 'tool'
        assert any(e['type']=='tool_completed' and e['ok'] for e in export['events'])
        assert export['run']['verdict']['passed'] is None
        # Extra custom runs must not evict the guided sample from its 100-run window.
        for _ in range(100):
            store.create('learner','custom','baseline','Another question')
        assert before == client.get('/api/comparisons/bridge').json()
        assert client.get('/api/comparisons/custom').status_code == 400
        client.cookies.set('retail_session',store.session('other'))
        assert client.get(f'/api/runs/{rid}/export').status_code == 404
