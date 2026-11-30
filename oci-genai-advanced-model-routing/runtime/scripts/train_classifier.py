"""Train small pass-probability heads from the reference's recorded outcome labels."""
import argparse, hashlib, json
from pathlib import Path
import joblib, numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

p=argparse.ArgumentParser();p.add_argument('source',type=Path);p.add_argument('--out',type=Path,required=True);a=p.parse_args()
raw=(a.source/'classifier/data/labels.jsonl').read_bytes()
split=json.loads((a.source/'classifier/data/split.json').read_text())
held=set(split['held_out'])
rows=[r for line in raw.decode().splitlines() if (r:=json.loads(line)).get('label_source')=='outcome' and 'reasoning' in r and r['id'] not in held]
v=TfidfVectorizer(analyzer='char_wb',ngram_range=(3,5),max_features=14000,min_df=2)
x=v.fit_transform([r['prompt'] for r in rows]);heads={}
for name in ['efficient','capable']:
    target=np.array([next(t for t in r['tiers'] if t['tier']=='SIMPLE').get('pass_rate',float(next(t for t in r['tiers'] if t['tier']=='SIMPLE')['passed'])) if name=='efficient' else float(r['reasoning']['passed']) for r in rows])
    from scipy.sparse import vstack
    head=LogisticRegression(max_iter=500,C=2,random_state=7)
    head.fit(vstack([x,x]),[1]*len(rows)+[0]*len(rows),sample_weight=np.concatenate([target,1-target]))
    heads[name]=head
meta={'source_commit':'99d6d0ab5d40b8a268ebd201ac1d41350799cdaa','labels_sha256':hashlib.sha256(raw).hexdigest(),'training_rows':len(rows),
      'excluded_held_out_ids':len(held),'features':'char_wb TF-IDF; logistic pass-probability heads','source_routes':{'efficient':'SIMPLE','capable':'REASONING'},
      'limitation':'Historical model portfolio; not calibrated to the selected retail pair. No paid labeling performed.'}
a.out.mkdir(parents=True,exist_ok=True);joblib.dump({'vectorizer':v,'heads':heads},a.out/'classifier.joblib')
(a.out/'classifier-metadata.json').write_text(json.dumps(meta,indent=2)+'\n')
print(json.dumps(meta,indent=2))
