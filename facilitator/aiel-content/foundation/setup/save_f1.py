"""Save the preassigned Workshop 1 view in this private workspace."""
import json
from pathlib import Path
import re
import handoff


def save_f1(folder):
    assignment = json.loads((folder / 'assignment.json').read_text(encoding='utf8'))
    learner = assignment['learner_id']
    schema = assignment['schema']
    if not isinstance(learner, str) or not learner.strip():
        raise ValueError('Missing learner assignment')
    if not re.fullmatch(r'FDN_W1_[A-F0-9]{12}', schema):
        raise ValueError('Check the assigned Workshop 1 schema')
    return handoff.save(folder / 'checkpoint.json', learner, 'F1',
                        {'schema': schema, 'view': 'AIEL_PUMP_LAPS'})


if __name__ == '__main__':
    try:
        save_f1(Path(__file__).resolve().parent)
    except (OSError, KeyError, TypeError, ValueError) as error:
        raise SystemExit('Check the private assignment and checkpoint with the facilitator.') from error
    print('Saved F1 to checkpoint.json')
