"""Read-only structural checks; not a substitute for human model review."""
from pathlib import Path
import re
import xml.etree.ElementTree as ET

root = Path(__file__).resolve().parents[1]
errors = []
sources = [root/'model/library-er.mmd']
sources += sorted(root.glob('task*/model/*.mmd'))
for source in sources:
    svg = source.with_suffix('.svg')
    if not svg.exists():
        errors.append(f'Missing render: {svg.relative_to(root)}')
        continue
    try:
        doc = ET.parse(svg)
        if not doc.getroot().tag.endswith('svg'):
            errors.append(f'Not SVG: {svg.name}')
    except ET.ParseError as exc:
        errors.append(f'{svg.name}: {exc}')
    if source.parent.parent.name == 'task3':
        text = source.read_text(encoding='utf-8')
        participants = re.findall(r'^\s*participant\s+(\w+)', text, re.M)
        for participant in participants:
            opens = len(re.findall(r'^\s*activate '+participant+r'\s*$',text,re.M))
            closes = len(re.findall(r'^\s*deactivate '+participant+r'\s*$',text,re.M))
            if opens != closes:
                errors.append(f'{source.name}: unbalanced {participant}')
        if not re.search(r'^\s*(alt|opt|loop|break|critical) ',text,re.M):
            errors.append(f'{source.name}: missing conditional/loop')
        if re.search(r'\b(copyId|copy101|inventoryNumber)\b', text):
            errors.append(f'{source.name}: identifier differs from ER inventory_number')
        for ui in [p for p in participants if p in ('UI', 'UA', 'UB')]:
            if not re.search(r'^\s*activate '+ui+r'\s*$', text, re.M):
                errors.append(f'{source.name}: missing UI activation')

scenario_ids = set(re.findall(r'@(S\d+)',(root/'task2/scenarios.feature').read_text(encoding='utf-8')))
diagram_ids = {p.stem for p in (root/'task3/model').glob('S*.mmd')}
if scenario_ids != diagram_ids:
    errors.append(f'Scenario mismatch: {scenario_ids ^ diagram_ids}')
for folder in ['task2','task3','task4','task5']:
    for file in (root/folder).rglob('*.md'):
        for link in re.findall(r'\]\(([^)]+)\)',file.read_text(encoding='utf-8')):
            if '://' not in link and not link.startswith('#'):
                if not (file.parent/link.split('#')[0]).exists():
                    errors.append(f'{file.relative_to(root)}: missing {link}')
print(f'Checked {len(sources)} source/render pairs and {len(scenario_ids)} scenarios.')
if errors:
    print('\n'.join(errors))
    raise SystemExit(1)
print('Structural checks passed. Human audit, semantics and visual review remain separate.')
