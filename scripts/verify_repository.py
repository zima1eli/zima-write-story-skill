"""Check source-skill packaging; this does not prove literary or client quality.

Run with Python 3.11+: python -X utf8 scripts/verify_repository.py --self-test
"""
import argparse
import ast
import json
import re
import subprocess
import sys
import tomllib
from pathlib import Path
from urllib.parse import unquote, urlsplit

SKILLS = {
    'zima-scroll-rod-and-chapter-outline': 'zima-scroll-rod-and-chapter-outline',
    'zima-write-web-story': 'zima-write-web-story',
}
ROLES = ('content-writer', 'polisher', 'outline-checker')
SHARED_SECTIONS = ('正式单章字数', '审查档位', '关键章判定')
MAINTENANCE_SCRIPTS = ('verify_repository.py', 'build-templates.py', 'sync-package-lifecycle.py')
LEGACY_ENTRY = 'zima-write-web story/SKILL.md'


def frontmatter(text):
    match = re.match(r'\A---\r?\n(.*?)\r?\n---(?:\r?\n|$)', text, re.S)
    if not match:
        raise ValueError('missing frontmatter')
    values = {}
    for line in match[1].splitlines():
        if not line.strip() or line.lstrip().startswith('#'):
            continue
        if ':' not in line:
            raise ValueError('unsupported frontmatter line: ' + line)
        key, value = line.split(':', 1)
        if key in values:
            raise ValueError('duplicate frontmatter key: ' + key)
        values[key] = value.strip().strip('"').strip("'")
    return values


def check_evals(data, directory):
    errors = []
    ids = set()
    cases = data.get('evals', [])
    if not isinstance(cases, list) or not cases:
        return ['evals must be a nonempty list']
    for case in cases:
        number = case.get('id')
        if not isinstance(number, int) or number in ids:
            errors.append('missing or duplicate integer eval id')
        ids.add(number)
        for key in ('prompt', 'expected_output'):
            if not isinstance(case.get(key), str) or not case[key].strip():
                errors.append(f'eval {number}: missing {key}')
        assertions = case.get('assertions')
        if not isinstance(assertions, list) or not assertions or not all(isinstance(x, str) and x.strip() for x in assertions):
            errors.append(f'eval {number}: assertions must be nonempty strings')
        files = case.get('files')
        if not isinstance(files, list):
            errors.append(f'eval {number}: files must be a list')
        else:
            for filename in files:
                if not isinstance(filename, str) or not (directory / filename).is_file():
                    errors.append(f'eval {number}: missing fixture {filename}')
    return errors


def check_links(path, text):
    errors = []
    count = 0
    for match in re.finditer(r'\[[^\]\n]*\]\(([^)\n]+)\)', text):
        target = match[1].strip()
        if target.startswith('<') and target.endswith('>'):
            target = target[1:-1]
        parts = urlsplit(target)
        if parts.scheme or target.startswith('#'):
            continue
        file_part = unquote(parts.path)
        if file_part:
            count += 1
            if not (path.parent / file_part).is_file():
                errors.append(f'{path.name}: broken local link {target}')
    return errors, count


def check_shared_sections(skill):
    references = skill / 'references'
    policy = references / 'package-lifecycle.md'
    text = policy.read_text(encoding='utf-8-sig')
    headings = re.findall(r'^## (.+)$', text, re.M)
    errors = [f'{policy}: expected exactly one heading {name}' for name in SHARED_SECTIONS
              if headings.count(name) != 1]
    sources = [skill / 'SKILL.md', *references.glob('*.md'), *(skill / 'templates/source').glob('*.md')]
    for doc in sources:
        if doc == policy:
            continue
        body = doc.read_text(encoding='utf-8-sig')
        for fragment in re.findall(r'package-lifecycle\.md#([^\s)`]+)', body):
            if unquote(fragment) not in headings:
                errors.append(f'{doc}: unknown lifecycle section {fragment}')
        if re.search(r'(?:3[,，]?000|三千)\s*(?:个字符|个字|字)', body):
            errors.append(f'{doc}: reference the shared chapter length rule')
    return errors


def template_body(client, role, content):
    if client == 'codex':
        data = tomllib.loads(content)
        body = data.get('developer_instructions')
    else:
        data = frontmatter(content)
        body = content.split('\n---\n', 1)[-1].removeprefix('\n')
    if not isinstance(data.get('description'), str) or not data['description'].strip():
        raise ValueError('missing template description')
    if client == 'cursor':
        if data.get('alwaysApply') != 'false':
            raise ValueError('Cursor template must declare alwaysApply: false')
    elif data.get('name') != role:
        raise ValueError(f'expected template name {role}')
    if not isinstance(body, str) or not body.strip():
        raise ValueError('missing role body')
    return body


def check_generated(script, root):
    # --root selects candidate data. Only run generators shipped with this verifier.
    trusted_script = Path(__file__).resolve().with_name(script)
    command = [sys.executable, '-I', '-X', 'utf8', str(trusted_script), '--root', str(root), '--check']
    result = subprocess.run(command, capture_output=True, encoding='utf-8')
    return [] if result.returncode == 0 else [result.stderr.strip() or result.stdout.strip() or script]


def check_repository_layout(root):
    errors = []
    for name in MAINTENANCE_SCRIPTS:
        relative = f'scripts/{name}'
        path = root / relative
        if not path.is_file():
            errors.append(f'missing maintenance script: {relative}')
            continue
        try:
            source = path.read_text(encoding='utf-8-sig')
            if not ast.parse(source, filename=relative).body:
                errors.append(f'empty maintenance script: {relative}')
        except (OSError, ValueError, SyntaxError) as exc:
            errors.append(f'{relative}: {exc}')
    legacy = root / LEGACY_ENTRY
    if legacy.is_file():
        try:
            if frontmatter(legacy.read_text(encoding='utf-8-sig')).get('name') == 'zima-write-web-story':
                errors.append(f'duplicate zima-write-web-story entry: {LEGACY_ENTRY}')
        except (OSError, ValueError) as exc:
            errors.append(f'{LEGACY_ENTRY}: {exc}')
    return errors


def self_test(root):
    from io import BytesIO
    from unittest.mock import patch
    from zipfile import Path as ZipPath, ZipFile

    valid = {'evals': [dict(id=1, prompt='p', expected_output='e', assertions=['a'], files=[])]}
    assert not check_evals(valid, root)
    duplicate = {'evals': valid['evals'] * 2}
    assert check_evals(duplicate, root)
    missing_fixture = {'evals': [dict(valid['evals'][0], files=['missing-fixture-for-negative-check.md'])]}
    assert check_evals(missing_fixture, root)
    assert check_links(root / 'probe.md', '[broken](missing-link-for-negative-check.md)')[0]
    assert not check_links(root / 'probe.md', '[remote](https://example.com)')[0]
    for parser, source in ((json.loads, '{'), (tomllib.loads, 'x = ['), (frontmatter, 'missing')):
        try:
            parser(source)
        except ValueError:
            pass
        else:
            raise AssertionError('invalid input accepted')
    invalid_metadata = (
        ('codex', 'name = "other"\ndescription = "d"\ndeveloper_instructions = "body"'),
        ('codex', 'name = "r"\ndescription = "d"'),
        ('claude', '---\nname: r\ndescription:\n---\n\nbody'),
        ('cursor', '---\ndescription: d\nalwaysApply: true\n---\n\nbody'),
    )
    for client, source in invalid_metadata:
        try:
            template_body(client, 'r', source)
        except ValueError:
            pass
        else:
            raise AssertionError(f'{client}: invalid metadata accepted')
    # An in-memory candidate keeps --self-test read-only, including on external roots.
    with ZipFile(BytesIO(), 'w') as fixture:
        candidate = ZipPath(fixture)
        missing = check_repository_layout(candidate)
        assert len(missing) == len(MAINTENANCE_SCRIPTS)
        for name in MAINTENANCE_SCRIPTS:
            assert f'missing maintenance script: scripts/{name}' in missing
            fixture.writestr(f'scripts/{name}', 'raise AssertionError("candidate code was executed")')
        assert not check_repository_layout(candidate)
        fixture.writestr(LEGACY_ENTRY, '---\nname: zima-write-web-story\n---\n')
        assert f'duplicate zima-write-web-story entry: {LEGACY_ENTRY}' in check_repository_layout(candidate)
    other_root = root / 'external-candidate-for-self-test'
    with patch.object(subprocess, 'run') as run:
        run.return_value.returncode = 0
        for name in ('build-templates.py', 'sync-package-lifecycle.py'):
            assert not check_generated(name, other_root)
            command = run.call_args.args[0]
            assert '-I' in command
            assert command[-4:] == [str(Path(__file__).resolve().with_name(name)), '--root', str(other_root), '--check']
    return 8 + len(invalid_metadata) + 4


def verify(root):
    errors = check_repository_layout(root)
    counts = dict(skills=0, evals=0, fixtures=0, template_sources=0, templates=0, matching_role_bodies=0,
                  matching_lifecycle_copies=0, local_references=0, utf8_files=0)
    paths = [p for name in SKILLS for p in (root / name).rglob('*') if p.is_file()]
    paths.extend([root / 'README.md', *list((root / 'docs').glob('*.md'))])
    for path in paths:
        if path.suffix in ('.md', '.mdc', '.json', '.toml', '.py', '.ps1') or path.name == 'LICENSE':
            try:
                text = path.read_text(encoding='utf-8-sig')
                counts['utf8_files'] += 1
                if '\ufffd' in text:
                    errors.append(f'{path}: Unicode replacement character found')
                if path.suffix in ('.md', '.mdc'):
                    found, count = check_links(path, text)
                    errors.extend(found)
                    counts['local_references'] += count
            except (UnicodeError, ValueError) as exc:
                errors.append(f'{path}: {exc}')
    for folder, name in SKILLS.items():
        skill = root / folder
        try:
            errors.extend(check_shared_sections(skill))
            entry = (skill / 'SKILL.md').read_text(encoding='utf-8-sig')
            fm = frontmatter(entry)
            if fm.get('name') != name or not fm.get('description'):
                errors.append(f'{folder}: name/description invalid')
            counts['skills'] += 1
            for doc in [skill / 'SKILL.md', *(skill / 'references').glob('*.md'), *(skill / 'templates/source').glob('*.md')]:
                for target in re.findall(r'`((?:references|templates|scripts|evals)/[^`\n]+\.(?:md|mdc|toml|json|py|ps1))`', doc.read_text(encoding='utf-8-sig')):
                    counts['local_references'] += 1
                    if not (skill / target).is_file():
                        errors.append(f'{doc.name}: missing skill resource {target}')
            evaluation = json.loads((skill / 'evals/evals.json').read_text(encoding='utf-8-sig'))
            if evaluation.get('skill_name') != name:
                errors.append(f'{folder}: eval skill name mismatch')
            errors.extend(check_evals(evaluation, skill / 'evals'))
            counts['evals'] += len(evaluation['evals'])
            counts['fixtures'] += len(list((skill / 'evals/fixtures').glob('*')))
        except (OSError, ValueError, KeyError) as exc:
            errors.append(f'{folder}: {exc}')
    base = root / 'zima-write-web-story/templates'
    errors.extend(check_generated('build-templates.py', root))
    lifecycle_errors = check_generated('sync-package-lifecycle.py', root)
    errors.extend(lifecycle_errors)
    counts['matching_lifecycle_copies'] = int(not lifecycle_errors)
    for role in ROLES:
        source_path = base / 'source' / f'{role}.md'
        try:
            source = source_path.read_text(encoding='utf-8')
            counts['template_sources'] += 1
        except (OSError, ValueError) as exc:
            errors.append(f'{source_path}: {exc}')
            continue
        bodies = []
        for client, directory, extension in (('codex', 'agents', 'toml'), ('claude', 'agents', 'md'), ('cursor', 'rules', 'mdc')):
            filename = f'zima-{role}' if client == 'cursor' else role
            path = base / client / directory / f'{filename}.{extension}'
            try:
                content = path.read_text(encoding='utf-8')
                bodies.append(template_body(client, role, content))
                counts['templates'] += 1
            except (OSError, ValueError) as exc:
                errors.append(f'{path}: {exc}')
        if len(bodies) == 3 and all(body == source for body in bodies):
            counts['matching_role_bodies'] += 1
        else:
            errors.append(f'{role}: client role bodies must match the entire source')
    return dict(status='pass' if not errors else 'fail', counts=counts, errors=errors,
                scope='Source packaging only. Behavioral cases and actual client loading require separate evidence.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--self-test', action='store_true')
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    result = verify(args.root.resolve())
    if args.self_test:
        result['validator_self_tests'] = self_test(args.root.resolve())
    encoded = json.dumps(result, ensure_ascii=False, indent=2) + '\n'
    if args.output:
        args.output.write_text(encoded, encoding='utf-8')
    print(encoded, end='')
    return 0 if result['status'] == 'pass' else 1


if __name__ == '__main__':
    sys.exit(main())
