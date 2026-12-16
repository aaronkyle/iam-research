#!/usr/bin/env python3
"""Validate the Markdown reading edition with Python's standard library."""
from pathlib import Path
from urllib.parse import unquote, urlsplit
import hashlib
import json
import re
import subprocess
import sys
import unicodedata
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
errors = []
checks = 0

def require(condition, message):
    global checks
    checks += 1
    if not condition:
        errors.append(message)

def slug(text):
    text = re.sub(r'!?\[([^\]]+)\]\([^)]*\)', r'\1', text)
    text = re.sub(r'<[^>]+>', '', text).lower().strip()
    text = ''.join(c for c in text if c in ' -_' or unicodedata.category(c)[0] in 'LN')
    return text.replace(' ', '-')

def headings(path):
    seen = {}
    result = set()
    for text in re.findall(r'^#{1,6}\s+(.+?)\s*#*\s*$', path.read_text(), re.M):
        anchor = slug(text)
        count = seen.get(anchor, 0)
        seen[anchor] = count + 1
        result.add(anchor + (f'-{count}' if count else ''))
    return result

active = sorted(p for p in ROOT.rglob('*.md') if '.git' not in p.parts and not ('history' in p.relative_to(ROOT).parts and p.parent != ROOT / 'history'))
links = 0
for path in active:
    text = path.read_text()
    require(not re.search(r'\[[^\]]*\]\(\s*\)', text), f'Empty target: {path.relative_to(ROOT)}')
    for match in re.finditer(r'!?\[[^\]\n]*\]\(([^)\n]*)\)', text):
        target = match[1].strip().strip('<>')
        parts = urlsplit(target)
        if parts.scheme or parts.netloc:
            continue
        dest = (path.parent / unquote(parts.path)).resolve() if parts.path else path
        require(dest == ROOT or ROOT in dest.parents, f'Link leaves repository: {path.relative_to(ROOT)} -> {target}')
        require(dest.exists(), f'Missing target: {path.relative_to(ROOT)} -> {target}')
        if parts.fragment and dest.is_file() and dest.suffix == '.md':
            require(unquote(parts.fragment) in headings(dest), f'Missing heading: {path.relative_to(ROOT)} -> {target}')
        links += 1

coverage = json.loads((ROOT / 'methods/coverage.json').read_text())['guides']
require(len(coverage) == 22, 'Expected 22 institutional guides')
for field in ['content_id', 'path', 'web_url']:
    require(len({g[field] for g in coverage}) == len(coverage), f'Duplicate guide {field}')
for guide in coverage:
    path = ROOT / guide['path']
    require(path.is_file(), f'Missing guide: {path}')
    if path.is_file():
        require(guide['web_url'] in path.read_text(), f'Missing counterpart: {path}')
        require(len(path.read_text().split()) >= 200, f'Guide is a placeholder: {path}')
    require(guide['lifetime_case_coverage_verified'] is False, 'Unestablished lifetime coverage claim')

sources = json.loads((ROOT / 'sources/records.json').read_text())['sources']
require(len({s['source_id'] for s in sources}) == len(sources), 'Duplicate source ID')
statuses = {'checked_available', 'redirected_verified', 'historical_unavailable', 'access_blocked', 'unchecked', 'identity_mismatch', 'withdrawn_or_replaced'}
fields = {'source_id', 'title', 'publisher', 'document_date', 'reporting_period', 'policy_edition', 'language', 'landing_url', 'direct_file_url', 'original_url', 'archive_url', 'availability', 'availability_checked_at', 'identity_checked', 'locator', 'supports', 'notes'}
for source in sources:
    require(fields <= set(source), f'Incomplete source fields: {source.get("source_id")}')
    require(source['availability'] in statuses, f'Invalid availability: {source["source_id"]}')
    if source['availability'] == 'checked_available':
        require(bool(source['availability_checked_at']), f'Missing access date: {source["source_id"]}')
    for target in source['supports']:
        require((ROOT / target).is_file(), f'Invalid source support target: {target}')

manifest = json.loads((ROOT / 'history/manifest.json').read_text())
require(len(manifest['files']) == 40, 'Expected 40 original text files')
for item in manifest['files']:
    data = (ROOT / item['snapshot_path']).read_bytes()
    require(len(data) == item['bytes'], f'Snapshot byte count: {item["path"]}')
    require(hashlib.sha256(data).hexdigest() == item['sha256'], f'Snapshot digest: {item["path"]}')
    original = subprocess.check_output(['git', 'show', manifest['commit'] + ':' + item['path']], cwd=ROOT)
    require(data == original, f'Snapshot differs from base commit: {item["path"]}')

base_paths = subprocess.check_output(['git', 'ls-tree', '-r', '--name-only', manifest['commit']], cwd=ROOT, text=True).splitlines()
assets = [p for p in base_paths if not p.endswith('.md') and p != 'comparison/IAM-comparison_structure']
for name in assets:
    original = subprocess.check_output(['git', 'show', manifest['commit'] + ':' + name], cwd=ROOT)
    require((ROOT / name).read_bytes() == original, f'Historical artifact changed: {name}')

captures = json.loads((ROOT / 'wbg_ifc-miga_cao/site/captures.json').read_text())['captures']
require(len(captures) == 7, 'Expected seven CAO captures')
for item in captures:
    data = (ROOT / 'wbg_ifc-miga_cao/site' / item['path']).read_bytes()
    require(hashlib.sha256(data).hexdigest() == item['sha256'], f'Capture digest: {item["path"]}')
    require(bool(item['embedded_archived_at_label']), f'Missing embedded capture metadata: {item["path"]}')

for path in (ROOT / 'figures').glob('*.svg'):
    svg = ET.fromstring(path.read_text())
    ns = {'s': 'http://www.w3.org/2000/svg'}
    require(svg.find('s:title', ns) is not None, f'SVG lacks title: {path}')
    require(svg.find('s:desc', ns) is not None, f'SVG lacks description: {path}')
    require(not svg.findall('.//s:script', ns), f'SVG has script: {path}')

adb = (ROOT / 'adb_am/adb-am_complaints-registry.md').read_text()
require(adb.count('| 2017/1 |') == 2, 'Native duplicate ADB labels must remain visible')
require(len([line for line in adb.splitlines() if ' — `' in line]) == 14, 'Expected all 14 historical ADB rows')
if errors:
    print('\n'.join(errors), file=sys.stderr)
    print(f'FAILED: {len(errors)} errors across {checks} checks', file=sys.stderr)
    sys.exit(1)
print(f'PASS: {checks} checks; {len(active)} current Markdown pages, {links} local links, {len(coverage)} institutional guides, {len(sources)} source records, 40 preserved text notes, {len(assets)} unchanged historical assets.')
