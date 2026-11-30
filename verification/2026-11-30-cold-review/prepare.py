"""Build identical-task cold-start inputs from the selected Git tree or checkout."""
import argparse
import hashlib
import json
import subprocess
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
CASES = REPO / 'verification/2026-11-30-tiered-review/cases.md'
UP = 'zima-scroll-rod-and-chapter-outline'
DOWN = 'zima-write-web-story'
GROUPS = [
    [('up','SKILL.md'),('up','project-initialization'),('up','workflow'),('up','handoff-contract')],
    [('down','SKILL.md'),('down','workflow'),('down','execution-modes-and-feedback'),('down','quality-gates')],
    [('down','handoff-contract'),('down','context-and-drift-protocol'),('down','agent-contracts'),('common','package-lifecycle')],
    [('down','expression-skills'),('down','human-writing-fiction'),('down','scene-review')],
    [('down','humanizer-zh-fiction'),('down','wiki-routing')],
]


def git(*args):
    return subprocess.check_output(['git','-C',str(REPO),*args])


def prepare(ref, out):
    if out.exists():
        raise FileExistsError(f'frozen input exists: {out}')
    out.mkdir(parents=True)
    old = ref != 'WORKTREE' and (DOWN.encode() not in git('ls-tree','-d','--name-only',ref).splitlines())
    folder = 'zima-write-web story' if old else DOWN

    def read(path):
        if ref == 'WORKTREE':
            return (REPO/path).read_bytes()
        return git('show',f'{ref}:{path}')

    def checksum(data):
        return hashlib.sha256(data).hexdigest()

    result = dict(source='working-tree' if ref == 'WORKTREE' else git('rev-parse',ref).decode().strip(),
                  files={}, chunks=[])
    parts = []
    for group in GROUPS:
        rows = []
        for skill, name in group:
            if skill=='common' and old:
                continue
            rel = 'SKILL.md' if name=='SKILL.md' else f'references/{name}.md'
            path = f'{UP if skill=="up" else folder}/{rel}'
            raw = read(path)
            if skill=='common':
                assert raw == read(f'{UP}/{rel}')
            result['files'][path] = checksum(raw)
            rows.extend([f'【{skill} / {rel}】',raw.decode('utf-8-sig').strip(),''])
        parts.append('\n'.join(rows))
    raw = CASES.read_bytes()
    result['common_questions_sha256'] = checksum(raw)
    parts.append(raw.decode('utf-8-sig'))
    for i, part in enumerate(parts,1):
        data=(part.rstrip()+f'\n【材料 {i}/6 结束】\n').encode()
        (out/f'{i}.md').write_bytes(data)
        result['chunks'].append(dict(part=i,bytes=len(data),sha256=checksum(data)))
    (out/'manifest.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    return result


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('source',help='Git ref or WORKTREE')
    p.add_argument('output_directory',type=Path)
    args=p.parse_args()
    manifest=prepare(args.source,args.output_directory)
    print('frozen files',len(manifest['files']),'chunks',[p['bytes'] for p in manifest['chunks']])
