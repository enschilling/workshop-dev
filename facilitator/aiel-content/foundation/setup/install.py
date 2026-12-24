"""Initialize a new Foundation schema. Run as the assigned schema, never ADMIN."""
import csv, hashlib, json, re, pathlib
HERE=pathlib.Path(__file__).resolve().parent

def script(cur,name):
    for sql in (HERE/name).read_text(encoding='utf8').split(';'):
        if sql.strip():
            cur.execute(sql.strip())

CSV = HERE.parents[3] / 'terraform/aiel-content/foundation/workshop1/fuel_pump_telemetry.csv'

def expected_rows():
    if hashlib.sha256(CSV.read_bytes()).hexdigest() != '2d0d37ec4a25357413da602d8f941f797b7c540373b6a7702cd4df6caea689d3':
        raise RuntimeError('Unexpected Foundation CSV revision')
    with CSV.open(encoding='utf8', newline='') as stream:
        return [(r['case_id'], r['car_id'], int(r['lap_no']), int(r['pump_temp_c']),
                 int(r['limit_c']), float(r['pressure_bar']), int(r['flow_lph']),
                 r['evidence_origin']) for r in csv.DictReader(stream)]

def verify_telemetry(cur):
    expected = expected_rows()
    sample = cur.execute('''select case_id, car_id, lap_no, pump_temp_c, limit_c,
                            pressure_bar, flow_lph, evidence_origin
                            from bronze_fuel_pump_iceberg order by lap_no''').fetchall()
    if len(sample) != len(expected):
        raise RuntimeError('Expected exactly nine Iceberg laps')
    for row, wanted in zip(sample, expected):
        if tuple(row) != wanted:
            raise RuntimeError(f'Iceberg evidence mismatch at lap {wanted[2]}')
    print('Verified all nine event laps and measurements', flush=True)

def source(db,metadata):
    cur=db.cursor()
    owner=cur.execute("select user from dual").fetchone()[0]
    if not re.fullmatch('FDN_SRC_[A-Z0-9]{8,12}',owner):
        raise ValueError("Dedicated ingestion owner required")
    if not re.fullmatch(r'https://objectstorage\.us-phoenix-1\.oraclecloud\.com/n/[a-z0-9]+/b/aiel-fdn-[a-f0-9]{12}-ice/o/bronze/fuel_pump_telemetry/metadata/00001-[a-f0-9-]+\.metadata\.json',metadata):
        raise ValueError('Wrong metadata path')
    if cur.execute("select count(*) from user_objects where object_name like 'AIEL%' or object_name='BRONZE_FUEL_PUMP_ICEBERG'").fetchone()[0]:
        raise RuntimeError('Use a new schema. Existing work detected.')
    cur.execute("""begin dbms_cloud.create_external_table(
      table_name=>'BRONZE_FUEL_PUMP_ICEBERG',credential_name=>'OCI$RESOURCE_PRINCIPAL',
      file_uri_list=>:uri, format=>:options); end;""",uri=metadata,options=json.dumps({'access_protocol':{'protocol_type':'iceberg'},'logdir':owner+'_LOG'}))
    verify_telemetry(cur)

def install(db, source_owner, compartment, model):
    cur=db.cursor()
    owner=cur.execute("select user from dual").fetchone()[0]
    if owner in ('ADMIN','SYS','SYSTEM') or not re.fullmatch('FDN_SRC_[A-Z0-9]{8,12}',source_owner):
        raise ValueError('Assigned learner and dedicated ingestion owner required')
    if cur.execute("select count(*) from user_objects where object_name like 'AIEL%' or object_name='BRONZE_FUEL_PUMP_ICEBERG'").fetchone()[0]:
        raise ValueError("Use a new schema")
    cur.execute(f"""create view bronze_fuel_pump_iceberg as
        select jt.* from json_table({source_owner}.read_telemetry(),'$[*]' error on error columns (
        case_id varchar2(40) path '$.CASE_ID',car_id varchar2(8) path '$.CAR_ID',lap_no number path '$.LAP_NO',
        pump_temp_c number path '$.PUMP_TEMP_C',limit_c number path '$.LIMIT_C',pressure_bar number path '$.PRESSURE_BAR',
        flow_lph number path '$.FLOW_LPH', evidence_origin varchar2(30) path '$.EVIDENCE_ORIGIN')) jt""")
    verify_telemetry(cur)
    script(cur,'seed.sql')
    db.commit()
    profile={'provider':'oci','credential_name':'OCI$RESOURCE_PRINCIPAL','region':'us-phoenix-1',
             'oci_compartment_id':compartment,'model':model,'object_list':[{'owner':owner,'name':'AIEL_SIMS'}]}
    cur.execute("""begin dbms_cloud_ai.create_profile(profile_name=>'AIEL_PROFILE',attributes=>:attrs); end;""",attrs=json.dumps(profile))
    profile['object_list']=[{'owner':owner,'name':'AIEL_PUMP_SOURCE'}]
    cur.execute("""begin dbms_cloud_ai.create_profile(profile_name=>'AIEL_PUMP_PROFILE',attributes=>:attrs); end;""",attrs=json.dumps(profile))
    cur.execute("""create function aiel_requirement_rows(p_design in varchar2)
       return varchar2 authid definer as result varchar2(1000);
       begin
         select listagg(part_id||' | '||check_name||' | '||plan_id, chr(10)) within group (order by check_name)
         into result from aiel_requirements where design=upper(trim(p_design));
         return nvl(result,'No matching design');
       end;""")
    items=[
        ('tool','AIEL_FOUNDATION_REQUIREMENTS',dict(function='AIEL_REQUIREMENT_ROWS',instruction='Look up part, checks and plan for one design. Pass a single uppercase design letter as p_design.')),
        ('agent','AIEL_ENGINEER',dict(profile_name='AIEL_PROFILE',role='Read the required checks from the registered tool. Never certify completion.')),
        ('task','AIEL_INSPECT',dict(instruction='Answer {query} using AIEL_FOUNDATION_REQUIREMENTS with p_design B for Design B. Quote the part, both checks and the plan ID.',tools=['AIEL_FOUNDATION_REQUIREMENTS'])),
        ('team','AIEL_FOUNDATION_TEAM',dict(agents=[dict(name='AIEL_ENGINEER',task='AIEL_INSPECT')],process='sequential'))]
    for kind,name,attrs in items:
        cur.execute(f"begin dbms_cloud_ai_agent.create_{kind}({kind}_name=>:n,attributes=>:a); end;",n=name,a=json.dumps(attrs))
    db.commit()
    print('Created simulation profile, read-only requirement tool and agent team',flush=True)

def prepare(admin, params, user, password, metadata, compartment, model):
    import oracledb,secrets
    if not re.fullmatch('FDN_W1_[A-Z0-9]{8,12}',user):
        raise ValueError("Unexpected schema")
    if not re.fullmatch('Aa9#[a-f0-9]{22}',password):
        raise ValueError("Expected generated credential")
    src=user.replace('FDN_W1_','FDN_SRC_')
    pwd='Aa9#'+secrets.token_hex(11)
    cur=admin.cursor()
    created=[]
    try:
        for name,p in [(src,pwd),(user,password)]:
            cur.execute(f'create user {name} identified by "{p}" quota 32M on data')
            created.append(name)
            cur.execute(f'grant create session, create table to {name}')
            cur.execute("begin dbms_cloud_admin.enable_resource_principal(username=>:u); end;",u=name)
        cur.execute(f"create directory {src}_LOG as 'aiel/{src}'")
        created.append(src+'_LOG')
        cur.execute(f"grant read, write on directory {src}_LOG to {src}")
        cur.execute(f"grant read on directory DATA_PUMP_DIR to {src}")
        cur.execute(f"grant execute on dbms_cloud to {src}")
        cur.execute(f"grant create procedure to {src}")
        with oracledb.connect(user=src,password=pwd,**params) as db:
            source(db,metadata)
            db.cursor().execute("""create function read_telemetry return clob authid definer as
                payload clob;
                begin
                    select json_arrayagg(json_object(t.* returning clob) returning clob)
                      into payload from bronze_fuel_pump_iceberg t;
                    return payload;
                end;""")
        cur.execute(f"alter user {src} account lock")
        cur.execute(f"revoke create session from {src}")
        cur.execute(f"grant execute on {src}.read_telemetry to {user}")
        cur.execute(f"grant create view,create procedure to {user}")
        for pkg in ['DBMS_CLOUD_AI','DBMS_CLOUD_AI_AGENT']:
            cur.execute(f'grant execute on {pkg} to {user}')
        with oracledb.connect(user=user,password=password,**params) as db:
            install(db,src,compartment,model)
        return created
    except BaseException:
        cleanup(admin,created)
        raise

def cleanup(admin,created):
    cur=admin.cursor()
    for name in sorted(created,key=lambda n: (n.endswith('_LOG'),n.startswith('FDN_SRC_'))):
        if re.fullmatch('FDN_SRC_[A-Z0-9]{8,12}_LOG',name):
            cur.execute(f'drop directory {name}')
        elif re.fullmatch('FDN_(SRC|W1)_[A-Z0-9]{8,12}',name):
            cur.execute(f'drop user {name} cascade')
        else:
            raise ValueError('Unexpected cleanup object')
