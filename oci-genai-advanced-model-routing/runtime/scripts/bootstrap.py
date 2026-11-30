"""Create protected local credentials; never print passwords or tokens."""
import argparse,hashlib,json,os,secrets
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('--directory',type=Path,default=Path('private'));p.add_argument('--test',action='store_true');p.add_argument('--participant',action='append',help='Repeat for each initial participant; default workshop');a=p.parse_args()
a.directory.mkdir(parents=True,exist_ok=True)
try:a.directory.chmod(0o700)
except OSError:pass
if (a.directory/'users.json').exists():raise SystemExit('Refusing to overwrite existing credentials.')
users=[];keys=[];access=[]
names=['demo','other'] if a.test else (a.participant or ['workshop'])
if len(names)!=len(set(names)) or any(not name or len(name)>80 for name in names):raise SystemExit('Participant names must be unique and 1–80 characters.')
for name in names:
    password='workshop-test-only' if a.test else secrets.token_urlsafe(22);salt=secrets.token_hex(16)
    users.append({'participant':name,'salt':salt,'password_hash':hashlib.pbkdf2_hmac('sha256',password.encode(),bytes.fromhex(salt),200000).hex()})
    keys.append({'participant':name,'token':secrets.token_urlsafe(36),'models':['retail-baseline','retail-auto','retail-stage']})
    access.append({'participant':name,'password':password})
for filename,data in [('users.json',users),('gateway-keys.json',keys),('access.json',access)]:
    path=a.directory/filename
    fd=os.open(path,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
    with os.fdopen(fd,'w',encoding='utf-8') as f:json.dump(data,f,indent=2)
print('Credentials created in protected files. Use approved private distribution; no values printed.')
