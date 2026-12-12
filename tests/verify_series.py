#!/usr/bin/env python3
"""Check checksums, reports, and patch application against the recorded base."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile
import os
import re

review = Path(__file__).resolve().parents[1]
default_source = review.parent/'stellarium'
if not default_source.exists():
    default_source = review.parent/'stellarium-bugfix'
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--source', type=Path, default=Path(os.environ.get('STELLARIUM_SOURCE_DIR', default_source)))
parser.add_argument('--compare-working-tree', action='store_true', help='Compare all patched files with the supplied source checkout.')
args = parser.parse_args()
source = args.source.resolve()
manifest = json.loads((review/'manifest.json').read_text())
base = (review/'BASE_REVISION').read_text().strip()
assert base == manifest['base_revision']
assert (review/'series').read_text().splitlines() == [p['patch'] for p in manifest['patches']]
files = set()
for item in manifest['patches']:
    patch = review/item['patch']
    assert hashlib.sha256(patch.read_bytes()).hexdigest() == item['sha256'], patch
    assert (review/item['report']).is_file(), item['report']
    patch_text = patch.read_text()
    actual_files = set(re.findall(r'^diff --git a/(.*?) b/', patch_text, re.MULTILINE))
    actual_files.update(re.findall(r'^--- a/(.*?)\s*$', patch_text, re.MULTILINE))
    actual_files.update(re.findall(r'^\+\+\+ b/(.*?)\s*$', patch_text, re.MULTILINE))
    expected_files = set(item['files'])
    assert actual_files == expected_files, (
        f"{item['id']} patch file list mismatch: "
        f"missing={sorted(expected_files - actual_files)}, "
        f"unlisted={sorted(actual_files - expected_files)}"
    )
    files.update(item['files'])
with tempfile.TemporaryDirectory(prefix='stellarium-series-', dir=review) as directory:
    root = Path(directory)
    subprocess.run(['git', 'init', '-q', str(root)], check=True)
    for name in sorted(files):
        target = root/name
        target.parent.mkdir(parents=True, exist_ok=True)
        original = subprocess.run(['git', 'show', base+':'+name], cwd=source, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        if original.returncode == 0:
            target.write_bytes(original.stdout)
    for item in manifest['patches']:
        patch = str(review/item['patch'])
        subprocess.run(['git', 'apply', '--check', patch], cwd=root, check=True)
        subprocess.run(['git', 'apply', patch], cwd=root, check=True)
    if args.compare_working_tree:
        for name in sorted(files):
            assert (root/name).read_bytes() == (source/name).read_bytes(), 'Working-tree mismatch: '+name
print(f"PASS: {len(manifest['patches'])} patch checksums, reports, and ordered application.")
if args.compare_working_tree:
    print(f'PASS: {len(files)} patched files match the source checkout.')
