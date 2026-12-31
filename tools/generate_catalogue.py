#!/usr/bin/env python3
"""Regenerate the README patch catalogue from validated, versioned metadata."""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import sys
from urllib.parse import quote

BEGIN = '<!-- BEGIN GENERATED PATCH CATALOGUE -->'
END = '<!-- END GENERATED PATCH CATALOGUE -->'
SEVERITIES = ('high', 'medium', 'low')


def relative_path(value):
    if not isinstance(value, str) or not value or any(c in value for c in '\n\r`|'):
        raise ValueError('Paths must be nonempty, single-line Markdown-safe strings')
    path = PurePosixPath(value)
    if path.is_absolute() or '..' in path.parts or str(path) != value:
        raise ValueError(f'Expected a repository-relative path: {value!r}')
    return value


def load_entries(root):
    manifest = json.loads((root / 'manifest.json').read_text(encoding='utf-8'))
    if manifest['base_revision'] != (root / 'BASE_REVISION').read_text().strip():
        raise ValueError('Manifest and BASE_REVISION disagree')
    entries = manifest['patches']
    if not isinstance(entries, list):
        raise ValueError('Manifest patches must be a list')
    seen = set()
    for entry in entries:
        identifier = entry['id']
        if not isinstance(identifier, str) or not re.fullmatch(r'[0-9]{4}', identifier):
            raise ValueError('Patch IDs must be four digits')
        if identifier in seen:
            raise ValueError(f'Duplicate patch ID: {identifier}')
        seen.add(identifier)
        if entry['severity'] not in SEVERITIES:
            raise ValueError(f'{identifier}: unknown severity')
        title = entry['title']
        if not isinstance(title, str) or not title.strip() or '\n' in title or '\r' in title:
            raise ValueError(f'{identifier}: title must be a nonempty single line')
        patch = root / relative_path(entry['patch'])
        report = root / relative_path(entry['report'])
        if not report.is_file():
            raise ValueError(f'{identifier}: report is missing')
        content = patch.read_bytes()
        if hashlib.sha256(content).hexdigest() != entry['sha256']:
            raise ValueError(f'{identifier}: patch checksum mismatch')
        files = entry['files']
        if not isinstance(files, list) or not files:
            raise ValueError(f'{identifier}: files must be a nonempty list')
        expected = [relative_path(name) for name in files]
        if len(set(expected)) != len(expected):
            raise ValueError(f'{identifier}: duplicate impacted file')
        text = content.decode('utf-8')
        actual = set(re.findall(r'^diff --git a/(.*?) b/', text, re.MULTILINE))
        actual.update(re.findall(r'^--- a/(.*?)\s*$', text, re.MULTILINE))
        actual.update(re.findall(r'^\+\+\+ b/(.*?)\s*$', text, re.MULTILINE))
        if actual != set(expected):
            raise ValueError(f'{identifier}: impacted files disagree with patch headers')
    if (root / 'series').read_text().splitlines() != [entry['patch'] for entry in entries]:
        raise ValueError('Manifest order and series disagree')
    return entries


def link(label, target):
    label = label.replace('\\', '\\\\').replace('|', '\\|').replace('[', '\\[').replace(']', '\\]')
    return f'[{label}]({quote(target, safe="/")})'


def render(entries):
    lines = [BEGIN, '']
    for severity in SEVERITIES:
        group = sorted((entry for entry in entries if entry['severity'] == severity),
                       key=lambda entry: entry['id'])
        lines.extend([f'### {severity.title()} ({len(group)})', '',
                      '| ID | Report | Patch | Impacts |', '| --- | --- | --- | --- |'])
        for entry in group:
            files = '<br>'.join(f'`{name}`' for name in entry['files'])
            lines.append(f"| {entry['id']} | {link(entry['title'], entry['report'])} | "
                         f"{link('patch', entry['patch'])} | {files} |")
        lines.append('')
    lines.append(END)
    return '\n'.join(lines)


def update_readme(text, catalogue):
    if text.count(BEGIN) != 1 or text.count(END) != 1:
        raise ValueError('README must contain exactly one catalogue marker pair')
    first = text.index(BEGIN)
    last = text.index(END)
    if last < first:
        raise ValueError('README catalogue markers are reversed')
    return text[:first] + catalogue + text[last + len(END):]


def main(argv=None, root=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='Fail if README differs; never write files')
    args = parser.parse_args(argv)
    root = Path(root) if root is not None else Path(__file__).resolve().parents[1]
    try:
        entries = load_entries(root)
        readme = root / 'README.md'
        current = readme.read_text(encoding='utf-8')
        generated = update_readme(current, render(entries))
        if args.check and current != generated:
            print('README catalogue is out of date; run python3 tools/generate_catalogue.py',
                  file=sys.stderr)
            return 1
        if not args.check and current != generated:
            readme.write_text(generated, encoding='utf-8')
        print(f"{'Checked' if args.check else 'Generated'} catalogue: {len(entries)} patches")
        return 0
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f'Catalogue error: {error}', file=sys.stderr)
        return 2


if __name__ == '__main__':
    raise SystemExit(main())
