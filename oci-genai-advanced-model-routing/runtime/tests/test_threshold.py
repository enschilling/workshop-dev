import json
from pathlib import Path
from fastapi.testclient import TestClient
from retail.app import create_app
from retail.settings import Settings

def test_replay_and_live_experiment_boundaries(tmp_path, monkeypatch):
    config = tmp_path / 'models.json'
    config.write_text(json.dumps({'models': {k:{'litellm_params':{'model':v}} for k,v in
                                             [('capable','oci/openai.gpt-oss-120b'),('efficient','oci/openai.gpt-oss-20b')]}}))
    monkeypatch.setenv('RETAIL_MODEL_CONFIG',str(config))
    users = tmp_path/'users.json'
    users.write_text('[]')
    app=create_app(Settings(Path(__file__).resolve().parents[2]/'files/scenario',tmp_path/'db',users,'http://test',users,False,'test'))
    store=app.state.store
    async def finish(self,rid,*args):
        store.status(rid,'completed','answer',{'passed':True})
    monkeypatch.setattr('retail.runner.Runner.run', finish)
    with TestClient(app) as client:
        assert client.get('/api/threshold-replay').status_code==401
        client.cookies.set('retail_session',store.session('learner'))
        client.headers['X-Retail-Request']='1'
        before=client.get('/api/comparisons/bridge-recovery').json()
        decisions=client.get('/api/threshold-replay').json()['decisions']
        assert [(d['threshold'],d['selected_model'].split('-')[-1]) for d in decisions]==[(0.3,'120b'),(0.5,'20b')]
        assert not store.list('learner')
        body={'case_id':'bridge-threshold','threshold':0.5,'policy':'switchyard'}
        for change in [{'threshold':0.4},{'threshold':None},{'case_id':'bridge-recovery'},{'policy':'baseline'},{'use_tools':False}]:
            assert client.post('/api/runs',json={**body,**change}).status_code==400
        res=client.post('/api/runs',json=body)
        assert res.status_code==202
        saved=client.get('/api/runs/'+res.json()['id']).json()
        assert saved['threshold']==0.5 and saved['case_id']=='bridge-threshold'
        assert before==client.get('/api/comparisons/bridge-recovery').json()
