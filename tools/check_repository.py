#!/usr/bin/env python3
"""Validate the repository structure, local documentation links and Bash syntax."""
from pathlib import Path
from html import unescape
from urllib.parse import unquote, urlsplit
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
errors = []
docs = sorted(ROOT.rglob('*.md'))
local_links = 0
expected = 31
labs = sorted(p for p in ROOT.glob('[0-9][0-9]-*/*') if p.is_dir())
modules = sorted(p for p in ROOT.glob('[0-9][0-9]-*') if p.is_dir())

if len(modules) != 9:
    errors.append(f'Expected 9 module directories, found {len(modules)}.')
if len(labs) != expected:
    errors.append(f'Expected {expected} lab directories, found {len(labs)}.')
for lab in labs:
    for name in ('README.md', 'procedure.md'):
        if not (lab / name).is_file():
            errors.append(f'Missing {lab.relative_to(ROOT) / name}')

fence = re.compile(r'^\s*```', re.M)
blocks = re.compile(r'^```[^\n]*\n.*?^```\s*$', re.M | re.S)
md_links = re.compile(r'!?\[[^\]\n]+\]\(([^\s)]+)\)')
html_links = re.compile(r'''(?:href|src)\s*=\s*["']([^"']+)["']''', re.I)
video_pattern = re.compile(r'https://www\.youtube\.com/watch\?v=([A-Za-z0-9_-]{11})')
thumb_pattern = re.compile(r'https://i\.ytimg\.com/vi/([A-Za-z0-9_-]{11})/hqdefault\.jpg')
for doc in docs:
    contents = doc.read_text(encoding='utf-8')
    if len(fence.findall(contents)) % 2:
        errors.append(f'Unclosed code fence: {doc.relative_to(ROOT)}')
    prose = blocks.sub('', contents)
    for link in md_links.findall(prose) + html_links.findall(prose):
        link = unescape(link)
        parsed = urlsplit(link)
        if parsed.scheme or parsed.netloc or not parsed.path:
            continue
        local_links += 1
        target = (doc.parent / unquote(parsed.path)).resolve()
        try:
            target.relative_to(ROOT)
        except ValueError:
            errors.append(f'Path escapes repository: {doc.relative_to(ROOT)} -> {link}')
            continue
        if not target.exists():
            errors.append(f'Broken link: {doc.relative_to(ROOT)} -> {link}')

idx = (ROOT / 'docs/video-index.md').read_text(encoding='utf-8')
videos = set(video_pattern.findall(idx))
thumbs = set(thumb_pattern.findall(idx))
if len(videos) != 30 or videos != thumbs:
    errors.append('Video catalog: expected 30 matching video IDs and thumbnail IDs.')
for lab in labs:
    text = (lab / 'README.md').read_text(encoding='utf-8')
    v = set(video_pattern.findall(text))
    t = set(thumb_pattern.findall(text))
    if v != t or not v.issubset(videos) or len(v) > 1:
        errors.append(f'Video and thumbnail mismatch: {lab.relative_to(ROOT)}')

# Each scene must point to the lab's video at the time encoded in its image.
catalog = {}
for row in idx.splitlines():
    key = re.search(r'alt="Video (\d+\.\d+):', row)
    if key:
        lab_id = key[1]
        ids = set(video_pattern.findall(row))
        if len(ids) != 1 or ids != set(thumb_pattern.findall(row)) or lab_id in catalog:
            errors.append(f'Invalid catalog row: {lab_id}')
            continue
        catalog[lab_id] = (ids.pop(), row)

frames = set()
featured = set()
seen = set()
for lab in labs:
    number = lab.name.split('-')[0]
    module_text = (lab.parent / 'README.md').read_text(encoding='utf-8')
    section = re.search(r'^### ' + re.escape(number) + r' · .*?(?=^## |^### |\Z)',
                        module_text, re.M | re.S)
    lab_text = (lab / 'README.md').read_text(encoding='utf-8')
    if not section:
        errors.append(f'Missing module section: {number}')
        continue
    row_id, row = catalog.get(number, ('', ''))
    expected_ids = {row_id} if row_id else set()
    if not row_id and number != '6.4':
        errors.append(f'Missing catalog entry: {number}')
    if row_id and (row_id in seen or str(lab.relative_to(ROOT).as_posix()) + '/README.md' not in row):
        errors.append(f'Incorrect lab reference or duplicate video: {number}')
    if row_id:
        seen.add(row_id)
    for block in (lab_text, section[0]):
        if set(video_pattern.findall(block)) != expected_ids:
            errors.append(f'Wrong video for lab {number}')
    names = re.findall(r'assets/frames/([\d.]+-\d+\.jpg)', lab_text)
    if names:
        featured.add(number)
    if len(set(names)) != len(names) or names != re.findall(r'assets/frames/([\d.]+-\d+\.jpg)', section[0]):
        errors.append(f'Inconsistent scene list: {number}')
    for name in names:
        frames.add(name)
        prefix, seconds = Path(name).stem.split('-')
        minute, second = divmod(int(seconds), 60)
        stamp = f'{minute:02d}:{second:02d}'
        link = f'https://www.youtube.com/watch?v={row_id}&t={seconds}s'
        if prefix != number or f'[{stamp} ' not in row or f']({link})' not in row:
            errors.append(f'Incorrect chapter in catalog: {name}')
        for block in (lab_text, section[0]):
            line = next((s for s in block.splitlines() if 'assets/frames/' + name in s), '')
            if f'href="{link}"' not in unescape(line) or f']({link})' not in line or f'[{stamp} · ' not in line:
                errors.append(f'Incorrect time or destination: {name}')
if seen != videos or len(catalog) != len(videos):
    errors.append('Video coverage differs from the catalog.')
if frames != {p.name for p in (ROOT / 'assets/frames').glob('*.jpg')}:
    errors.append('Scene files missing or unreferenced.')
if len(frames) != 24 or len(featured) != 12 or len({n.split('.')[0] for n in featured}) != 9:
    errors.append('Expected 24 scenes from 12 labs across all 9 modules.')

for sh in sorted(ROOT.rglob('*.sh')):
    result = subprocess.run(['bash', '-n', str(sh)], capture_output=True, text=True)
    if result.returncode:
        errors.append(f'Bash syntax error: {sh.relative_to(ROOT)}: {result.stderr.strip()}')

if errors:
    print('\n'.join(errors), file=sys.stderr)
    sys.exit(1)
print(f'OK · {len(modules)} modules · {len(labs)} labs · {len(docs)} Markdown files · {local_links} local links · {len(videos)} videos · {len(frames)} scenes')
