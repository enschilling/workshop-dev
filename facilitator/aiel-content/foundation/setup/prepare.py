"""Operator entry point for a new, dedicated WMS Foundation database. No passwords on the CLI."""
from pathlib import Path
from getpass import getpass
import json,sys,os,zipfile,secrets,re
import oracledb
import install

def discover(archive, namespace, bucket):
    install.expected_rows()
    with zipfile.ZipFile(archive) as z:
        if z.read(install.CSV.name) != install.CSV.read_bytes():
            raise ValueError('Snapshot CSV differs from the workshop release')
        name,=[n for n in z.namelist() if '/00001-' in n and n.endswith('.metadata.json')]
        if not name.startswith('ice/bronze/fuel_pump_telemetry/metadata/'):
            raise ValueError('Wrong snapshot')
        metadata=json.loads(z.read(name))
        if metadata['location']!=f'oci://{bucket}@{namespace}/bronze/fuel_pump_telemetry':
            raise ValueError('Snapshot belongs to another bucket')
        return f'https://objectstorage.us-phoenix-1.oraclecloud.com/n/{namespace}/b/{bucket}/o/'+name[4:]

def main():
    if len(sys.argv)!=2:raise SystemExit('Pass the private seat parameter file')
    config=json.loads(Path(sys.argv[1]).read_text())
    bucket=config['bucket']
    if not re.fullmatch('aiel-fdn-[a-f0-9]{12}-ice',bucket):raise ValueError('Unexpected seat')
    suffix=bucket[9:21]
    dsn=config['service'].lower()
    if dsn!='f'+suffix+'_low':raise ValueError('Unexpected service')
    metadata=discover(config['archive'],config['namespace'],bucket)
    wallet=config['wallet']
    params=dict(dsn=dsn,config_dir=wallet,wallet_location=wallet,wallet_password=getpass('Private wallet password '),retry_count=0)
    name='FDN_W1_'+suffix.upper()
    password=getpass('Learner password from the reservation secret store ')
    with oracledb.connect(user='ADMIN',password=getpass('Dedicated seat administrator password '),**params) as admin:
        cur=admin.cursor()
        if not cur.execute("select count(*) from dba_credentials where credential_name='OCI$RESOURCE_PRINCIPAL' and owner='ADMIN'").fetchone()[0]:
            cur.execute("begin dbms_cloud_admin.enable_resource_principal(); end;")
        install.prepare(admin,params,name,password,metadata,config['compartment'],'google.gemini-2.5-flash')
        print('Prepared',name,'on its reserved service. No password stored by installer.')

if __name__=='__main__':main()
