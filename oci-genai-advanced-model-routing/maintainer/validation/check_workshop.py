"""Check this workshop's local content/assets and frozen teaching arithmetic only."""
import ast
import csv
import json
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit
from xml.etree import ElementTree
from cost_example import summarize

ROOT = Path(__file__).resolve().parents[2]


def load(name):
    return json.loads((ROOT / name).read_text(encoding='utf-8-sig'))


def main():
    errors = []
    manifest_path = ROOT / 'workshops/sandbox/manifest.json'
    manifest = load('workshops/sandbox/manifest.json')
    schedule = load('workshops/sandbox/schedule.json')
    if schedule['introduction'] + schedule['reserve'] + sum(l['minutes'] for l in schedule['labs']) != 90:
        errors.append('Schedule does not total 90 minutes')
    if len(schedule['labs']) != 6:
        errors.append('Expected six core labs')
    expected_files = {'../../0-introduction/introduction.md', '../../worksheet/worksheet.md'} | {lab['filename'] for lab in schedule['labs']}
    actual_files = [item['filename'] for item in manifest['tutorials']]
    if len(actual_files) != 8 or set(actual_files) != expected_files:
        errors.append('Attendee navigation must contain only introduction, six labs and learner worksheet')
    attendee_paths = [ROOT / 'README.md'] + [(manifest_path.parent / name).resolve() for name in actual_files]
    for path in attendee_paths:
        text = path.read_text(encoding='utf-8-sig')
        if re.search(r'\bAIEL\b|AI\s+Experience\s+(?:Live|Lab)', text, re.I):
            errors.append(f'{path.name}: event-specific branding in attendee content')
        for target in re.findall(r'!?\[[^\]]*\]\(([^\s)]+)\)', text):
            parsed = urlsplit(target)
            if not parsed.scheme and parsed.path:
                resolved = (path.parent / unquote(parsed.path)).resolve()
                if resolved.is_relative_to(ROOT / 'maintainer'):
                    errors.append(f'{path.name}: attendee link exposes maintainer content')
    for item in manifest['tutorials']:
        if not (manifest_path.parent / item['filename']).resolve().is_file():
            errors.append('Missing tutorial: ' + item['filename'])
    for lab in schedule['labs']:
        path = (manifest_path.parent / lab['filename']).resolve()
        text = path.read_text(encoding='utf-8-sig')
        for section in ('## Introduction', '### Objectives', '### Prerequisites', '## Task 1:', '## Troubleshooting', '## Completion checkpoint'):
            if section not in text:
                errors.append(f'{path.name}: missing {section}')
        if f"**Estimated Time:** {lab['minutes']} minutes" not in text:
            errors.append(f'{path.name}: time mismatch')
    markdown = list(ROOT.rglob('*.md'))
    link_count = 0
    for path in markdown:
        text = path.read_text(encoding='utf-8-sig')
        if len(re.findall(r'^```', text, re.M)) % 2:
            errors.append(f'{path.name}: unbalanced fences')
        if text.count('<copy>') != text.count('</copy>'):
            errors.append(f'{path.name}: unbalanced copy tags')
        without_code = re.sub(r'```.*?```', '', text, flags=re.S)
        for target in re.findall(r'!?\[[^\]]*\]\(([^\s)]+)\)', without_code):
            parsed = urlsplit(target)
            if parsed.scheme or not parsed.path:
                continue
            link_count += 1
            resolved = (path.parent / unquote(parsed.path)).resolve()
            if not resolved.exists():
                errors.append(f'{path.relative_to(ROOT)}: broken local target {target}')
    for path in ROOT.rglob('*.json'):
        try:
            json.loads(path.read_text(encoding='utf-8-sig'))
        except ValueError as exc:
            errors.append(f'{path.name}: {exc}')
    for path in ROOT.rglob('*.py'):
        ast.parse(path.read_text(encoding='utf-8-sig'), filename=str(path))
    svg = ElementTree.parse(ROOT / '0-introduction/images/architecture.svg').getroot()
    if int(svg.attrib['width']) > 1180 or int(svg.attrib['height']) > 1180:
        errors.append('Architecture diagram exceeds image limits')
    with (ROOT / 'files/scenario/inventory.csv').open(encoding='utf-8') as f:
        inventory = {r['location']: int(r['on_hand_units']) - int(r['committed_units']) for r in csv.DictReader(f)}
    if 6 * 20 - inventory['EAST'] != 60 or inventory['WEST'] - 6 * 20 != 60:
        errors.append('Stockout worksheet arithmetic mismatch')
    with (ROOT / 'files/scenario/bridge-options.csv').open(encoding='utf-8') as f:
        options = list(csv.DictReader(f))
    valid = [r for r in options if int(r['units']) >= 60 and int(r['arrival_start_day']) * 20 <= inventory['EAST'] and int(r['freight_usd']) <= 100]
    if not valid or min(valid, key=lambda r: int(r['freight_usd']))['option_id'] != 'DC-EAST-60':
        errors.append('Expected feasible lowest-freight option differs')
    summary = summarize(load('files/scenario/cost-example.json'))
    if float(summary['difference_percent']) != 40 or float(summary['routed_usd']) != .018:
        errors.append('Synthetic cost arithmetic mismatch')
    if errors:
        print('\n'.join(errors))
        return 1
    print(f'PASS: {len(markdown)} Markdown files; {len(manifest["tutorials"])} manifest entries; six labs; 90 minutes; {link_count} local links/images; JSON/Python/SVG; retail and synthetic cost arithmetic.')
    print('Not checked: application implementation, shell/cloud execution, external URLs, Markdown fragment anchors, full JSON Schema semantics or attendee timing.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
