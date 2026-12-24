"""Prepare a new private folder. Use the learner ID and the seat bucket."""
import argparse
import json
from pathlib import Path
import re
import shutil

HERE = Path(__file__).resolve().parent


def stage(folder, learner_id, bucket):
    match = re.fullmatch(r'aiel-fdn-([a-f0-9]{12})-ice', bucket)
    if not match or not learner_id.strip():
        raise ValueError('Expected an assigned learner ID and seat bucket')
    assignment = {'learner_id': learner_id, 'schema': 'FDN_W1_' + match[1].upper()}
    folder.mkdir(mode=0o700, exist_ok=False)
    for name in ('handoff.py', 'save_f1.py'):
        shutil.copyfile(HERE / name, folder / name)
    (folder / 'assignment.json').write_text(json.dumps(assignment, indent=2), encoding='utf8')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folder', type=Path)
    parser.add_argument('learner_id')
    parser.add_argument('bucket')
    args = parser.parse_args()
    stage(args.folder, args.learner_id, args.bucket)
