"""Re-run release-specific packaging and installation checks in disposable directories."""
import hashlib
import argparse
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
UP = 'zima-scroll-rod-and-chapter-outline'
DOWN = 'zima-write-web-story'


def files(directory):
    return {p.relative_to(directory).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in directory.rglob('*') if p.is_file()}


def run(*args, expected=0):
    p = subprocess.run(args, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    if p.returncode != expected:
        raise RuntimeError(f'{args[0]} returned {p.returncode}, expected {expected}: {p.stdout!r}')


def probe(root):
    for skill in (UP, DOWN):
        shutil.copytree(REPO / skill, root / skill)
    template = root / DOWN / 'templates/cursor/rules/zima-outline-checker.mdc'
    original = template.read_bytes()
    changed = original.replace(b'alwaysApply: false', b'alwaysApply: true')
    assert original != changed
    template.write_bytes(changed)
    build = [sys.executable, '-X', 'utf8', str(REPO / 'scripts/build-templates.py'), '--root', str(root)]
    run(*build, '--check', expected=1)
    assert template.read_bytes() == changed
    run(*build)
    assert template.read_bytes() == original
    run(*build, '--check')
    lifecycle = root / DOWN / 'references/package-lifecycle.md'
    original = lifecycle.read_bytes()
    lifecycle.write_bytes(original + b'\n')
    sync = [sys.executable, '-X', 'utf8', str(REPO / 'scripts/sync-package-lifecycle.py'), '--root', str(root)]
    run(*sync, '--check', expected=1)
    assert lifecycle.read_bytes() != original
    run(*sync)
    assert lifecycle.read_bytes() == original
    run(*sync, '--check')
    result = dict(template_drift_rejected=True, check_read_only=True, generated_bytes_restored=True,
                  lifecycle_byte_drift_rejected=True, lifecycle_bytes_restored=True, installs=[])
    for shell in ('pwsh', 'powershell'):
        executable = shutil.which(shell)
        if not executable:
            continue
        project = root / ('disposable project ' + shell)
        project.mkdir()
        script = root / UP / 'scripts/install-three-terminal-skills.ps1'
        for skill in (UP, DOWN):
            install = [executable, '-NoProfile', '-NonInteractive', '-File', str(script),
                       '-ProjectRoot', str(project), '-SkillName', skill]
            run(*install)
            expected = files(root / skill)
            dests = [project / client / 'skills' / skill for client in ('.agents', '.claude', '.cursor')]
            assert all(files(dest) == expected for dest in dests)
            customized = dests[0] / 'SKILL.md'
            custom = dests[0] / 'local-only.md'
            customized.write_bytes(b'local edition')
            custom.write_bytes(b'private note')
            run(*install)
            assert customized.read_bytes() == b'local edition'
            run(*install, '-Force')
            assert custom.read_bytes() == b'private note' and customized.read_bytes() == (root / skill / 'SKILL.md').read_bytes()
            result['installs'].append(dict(shell=shell,skill=skill,clients=3,matching_files_each=len(expected),
                                          default_preserved_edit=True,force_preserved_extra=True))
        legacy_project = root / ('legacy ' + shell)
        stale = legacy_project / '.cursor/skills/zima-write-web story/SKILL.md'
        stale.parent.mkdir(parents=True)
        stale.write_bytes(b'local legacy copy')
        args = [executable, '-NoProfile', '-NonInteractive', '-File', str(script),
                '-ProjectRoot',str(legacy_project),'-SkillName',DOWN]
        original_tree = files(legacy_project)
        for extra in ([],['-Force']):
            run(*args,*extra,expected=1)
            assert files(legacy_project) == original_tree
        result.setdefault('legacy_collision_no_partial_install',[]).append(shell)
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--work-dir', type=Path, help='New directory for retaining probe outputs')
    args = parser.parse_args()
    if args.work_dir:
        root = args.work_dir.resolve()
        root.mkdir()
        result = probe(root)
    else:
        with tempfile.TemporaryDirectory() as temporary:
            result = probe(Path(temporary))
    print(json.dumps(result,ensure_ascii=False,indent=2))
