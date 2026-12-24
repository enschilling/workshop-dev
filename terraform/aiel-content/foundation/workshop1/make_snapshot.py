"""Prepare a private, per-seat ORM payload. No cloud mutations."""
from pathlib import Path
import re, sys, zipfile, tempfile, hashlib
from iceberg import build, CSV

def package(namespace,bucket,path):
    if not re.fullmatch('aiel-fdn-[a-f0-9]{12}-ice',bucket):raise ValueError('Expected private seat bucket')
    with tempfile.TemporaryDirectory() as tmp:
        folder=Path(tmp)
        build(folder,namespace,bucket)
        files=sorted(p for p in folder.rglob('*') if p.is_file())
        if len(files)!=5:raise ValueError('Unexpected Iceberg file count')
        with zipfile.ZipFile(path,'x',zipfile.ZIP_DEFLATED) as out:
            for name in ('main.tf','provider.tf','.terraform.lock.hcl'):
                out.write(Path(__file__).parent/'orm'/name,name)
            out.write(CSV, CSV.name)
            for p in files:out.write(p,'ice/'+p.relative_to(folder).as_posix())
    print('Snapshot archive SHA-256',hashlib.sha256(Path(path).read_bytes()).hexdigest())
if __name__=='__main__':
    package(*sys.argv[1:])
