"""Generate one private Iceberg v2 table offline. No object-store credentials required."""
from pathlib import Path
import argparse, csv, hashlib, re
import pyarrow as pa
from pyiceberg.catalog.memory import InMemoryCatalog
from pyiceberg.io.pyarrow import PyArrowFileIO, PyArrowFile
from pyarrow.fs import LocalFileSystem

CSV = Path(__file__).with_name('fuel_pump_telemetry.csv')
CSV_SHA256 = '2d0d37ec4a25357413da602d8f941f797b7c540373b6a7702cd4df6caea689d3'

def event_rows():
    if hashlib.sha256(CSV.read_bytes()).hexdigest() != CSV_SHA256:
        raise ValueError('Unexpected Asterion event CSV revision')
    with CSV.open(encoding='utf8', newline='') as stream:
        rows = list(csv.DictReader(stream))
    for row in rows:
        for key in ('lap_no', 'pump_temp_c', 'limit_c', 'flow_lph'):
            row[key] = int(row[key])
        row['pressure_bar'] = float(row['pressure_bar'])
    return rows

class StageIO(PyArrowFileIO):
    def new_output(self, location):
        if not location.startswith(self.base + '/'):
            raise ValueError("Unexpected URI")
        p = (self.folder / location[len(self.base)+1:]).resolve()
        p.relative_to(self.folder)
        p.parent.mkdir(parents=True,exist_ok=True)
        return PyArrowFile(fs=LocalFileSystem(),location=location,path=str(p),buffer_size=1048576)

    new_input = new_output

def build(folder, namespace, bucket):
    if not re.fullmatch('[a-z0-9]{5,32}',namespace) or not re.fullmatch('aiel-fdn-[a-z0-9-]{6,48}',bucket):
        raise ValueError('Unexpected namespace or seat bucket')
    StageIO.folder = Path(folder).resolve()
    if StageIO.folder.exists() and any(StageIO.folder.iterdir()):
        raise ValueError('Choose a new staging folder')
    StageIO.base = f'oci://{bucket}@{namespace}'
    location = StageIO.base + '/bronze/fuel_pump_telemetry'
    arrow = pa.schema([('case_id',pa.string()),('car_id',pa.string()),('lap_no',pa.int32()),
                       ('pump_temp_c',pa.int32()),('limit_c',pa.int32()),('pressure_bar',pa.float64()),
                       ('flow_lph',pa.int32()),('evidence_origin',pa.string())])
    source = pa.Table.from_pylist(event_rows(), schema=arrow)
    catalog = InMemoryCatalog('local',**{'py-io-impl':StageIO.__module__+'.StageIO'})
    catalog.create_namespace('bronze')
    key='bronze.fuel_pump_telemetry'
    table=catalog.create_table(key,arrow,location=location,properties={'format-version':'2','write.parquet.compression-codec':'uncompressed'})
    table.append(source)
    saved=catalog.load_table(key)
    if saved.scan().to_arrow().to_pylist() != source.to_pylist():
        raise ValueError('Iceberg round trip failed')
    snapshot=saved.current_snapshot()
    manifests=snapshot.manifests(saved.io)
    files=[saved.metadata_location,snapshot.manifest_list]+[m.manifest_path for m in manifests]
    files.extend(task.file.file_path for task in saved.scan().plan_files())
    if len(files)!=4 or not all(u.startswith(location+'/') and len(saved.io.new_input(u))>0 for u in files):
        raise ValueError('Snapshot path or object mismatch')
    return saved.metadata_location

if __name__=='__main__':
    cli=argparse.ArgumentParser()
    cli.add_argument('folder')
    cli.add_argument('namespace')
    cli.add_argument('bucket')
    args=cli.parse_args()
    build(args.folder,args.namespace,args.bucket)
    print('Verified nine records and four snapshot references. Include the prior metadata file as well.')
