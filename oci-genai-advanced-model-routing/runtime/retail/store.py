import hashlib, json, secrets, sqlite3, threading
from datetime import datetime, timezone
from pathlib import Path

def now(): return datetime.now(timezone.utc).isoformat()

class Store:
    def __init__(self,path):
        Path(path).parent.mkdir(parents=True,exist_ok=True)
        self.path=str(path);self.lock=threading.RLock()
        with self.connect() as db:
            db.executescript("""
            PRAGMA journal_mode=WAL;
            CREATE TABLE IF NOT EXISTS sessions(token TEXT PRIMARY KEY, participant TEXT NOT NULL, expires INTEGER NOT NULL);
            CREATE TABLE IF NOT EXISTS runs(id TEXT PRIMARY KEY, participant TEXT NOT NULL, case_id TEXT NOT NULL,
              policy TEXT NOT NULL, status TEXT NOT NULL, answer TEXT, verdict TEXT, created_at TEXT NOT NULL,
              cancelled INTEGER NOT NULL DEFAULT 0, finished_at TEXT);
            CREATE TABLE IF NOT EXISTS events(id INTEGER PRIMARY KEY AUTOINCREMENT, run_id TEXT NOT NULL,
              event_id TEXT NOT NULL UNIQUE, type TEXT NOT NULL, data TEXT NOT NULL, occurred_at TEXT NOT NULL);
            CREATE TABLE IF NOT EXISTS budget_reservations(id TEXT PRIMARY KEY, day TEXT NOT NULL, amount REAL NOT NULL);
            CREATE TABLE IF NOT EXISTS attempts(id TEXT PRIMARY KEY, run_id TEXT NOT NULL, model TEXT,
              status TEXT NOT NULL, cost REAL, input_tokens INTEGER, output_tokens INTEGER, usage_source TEXT,
              elapsed_ms INTEGER, detail TEXT NOT NULL);
            """)
            db.execute('BEGIN IMMEDIATE')
            columns = {column['name'] for column in db.execute('PRAGMA table_info(runs)')}
            if 'threshold' not in columns:
                db.execute('ALTER TABLE runs ADD COLUMN threshold REAL')
            if 'question' not in columns:
                db.execute('ALTER TABLE runs ADD COLUMN question TEXT')
    def connect(self):
        db=sqlite3.connect(self.path,timeout=15);db.row_factory=sqlite3.Row;return db
    def session(self,participant):
        import time
        token=secrets.token_urlsafe(32)
        with self.connect() as db:db.execute('INSERT INTO sessions VALUES(?,?,?)',(hashlib.sha256(token.encode()).hexdigest(),participant,int(time.time())+28800))
        return token
    def participant(self,token):
        import time
        with self.connect() as db:r=db.execute('SELECT participant FROM sessions WHERE token=? AND expires>?',(hashlib.sha256(token.encode()).hexdigest(),int(time.time()))).fetchone()
        return r['participant'] if r else None
    def logout(self,token):
        with self.connect() as db:db.execute('DELETE FROM sessions WHERE token=?',(hashlib.sha256(token.encode()).hexdigest(),))
    def create(self,participant,case_id,policy,question=None,threshold=None):
        rid=secrets.token_hex(12)
        with self.connect() as db:db.execute('INSERT INTO runs(id,participant,case_id,policy,status,created_at,question,threshold) VALUES(?,?,?,?,?,?,?,?)',(rid,participant,case_id,policy,'queued',now(),question,threshold))
        return rid
    def get(self,rid,participant=None):
        with self.connect() as db:r=db.execute('SELECT * FROM runs WHERE id=?',(rid,)).fetchone()
        if not r or (participant is not None and r['participant']!=participant):return None
        return dict(r)
    def list(self,participant):
        with self.connect() as db:return [dict(r) for r in db.execute('SELECT * FROM runs WHERE participant=? ORDER BY created_at DESC LIMIT 100',(participant,))]
    def comparison_runs(self, participant, case_id):
        with self.connect() as db:
            rows = db.execute(
                "SELECT * FROM runs WHERE participant=? AND case_id=? AND status IN ('completed','failed','cancelled') ORDER BY created_at DESC LIMIT 100",
                (participant, case_id),
            )
            return [dict(row) for row in rows]
    def event(self,rid,kind,detail,origin='live',event_id=None):
        eid=event_id or secrets.token_hex(12);stamp=now()
        with self.connect() as db:
            db.execute('INSERT OR IGNORE INTO events(run_id,event_id,type,data,occurred_at) VALUES(?,?,?,?,?)',(rid,eid,kind,json.dumps({'evidence_origin':origin,**detail}),stamp))
        return eid
    def events(self,rid,after=0):
        with self.connect() as db:rows=db.execute('SELECT * FROM events WHERE run_id=? AND id>? ORDER BY id',(rid,after)).fetchall()
        return [{'sequence':r['id'],'event_id':r['event_id'],'run_id':r['run_id'],'type':r['type'],'occurred_at':r['occurred_at'],**json.loads(r['data'])} for r in rows]
    def status(self,rid,status,answer=None,verdict=None):
        with self.connect() as db:db.execute('UPDATE runs SET status=?,answer=?,verdict=?,finished_at=? WHERE id=?',(status,answer,json.dumps(verdict) if verdict is not None else None,now() if status in ('completed','failed','cancelled') else None,rid))
    def cancel(self,rid):
        with self.connect() as db:db.execute('UPDATE runs SET cancelled=1 WHERE id=?',(rid,))
    def attempt(self,rid,attempt):
        with self.connect() as db:db.execute('INSERT INTO attempts VALUES(?,?,?,?,?,?,?,?,?,?) ON CONFLICT(id) DO UPDATE SET status=excluded.status,cost=excluded.cost,input_tokens=excluded.input_tokens,output_tokens=excluded.output_tokens,usage_source=excluded.usage_source,elapsed_ms=excluded.elapsed_ms,detail=excluded.detail',
          (attempt['id'],rid,attempt.get('model'),attempt['status'],attempt.get('cost'),attempt.get('input_tokens'),attempt.get('output_tokens'),attempt.get('usage_source','unknown'),attempt.get('elapsed_ms'),json.dumps(attempt)))
    def attempts(self,rid):
        with self.connect() as db:return [json.loads(r['detail']) for r in db.execute('SELECT detail FROM attempts WHERE run_id=? ORDER BY rowid',(rid,))]
    def economics(self,rid):
        rows=self.attempts(rid);known=[a for a in rows if a.get('cost') is not None]
        complete=bool(rows) and len(rows)==len(known) and all(a['status']=='completed' for a in rows)
        return {'attempts':len(rows),'known_cost_attempts':len(known),'unknown_cost_attempts':len(rows)-len(known),
          'known_subtotal_usd':sum(a['cost'] for a in known),'total_model_cost_usd':sum(a['cost'] for a in known) if complete else None,
          'coverage':'complete' if complete else 'partial' if known else 'unknown',
          'latency_ms':sum(a.get('elapsed_ms') or 0 for a in rows)}

    def reserve(self,aid,amount,limit):
        day=now()[:10]
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            used=db.execute('SELECT COALESCE(SUM(amount),0) FROM budget_reservations WHERE day=?',(day,)).fetchone()[0]
            if used+amount>limit:raise RuntimeError('Application daily inference allowance reached')
            db.execute('INSERT INTO budget_reservations VALUES(?,?,?)',(aid,day,amount))
    def settle(self,aid,actual):
        if actual is not None:
            with self.connect() as db:db.execute('UPDATE budget_reservations SET amount=? WHERE id=?',(actual,aid))
