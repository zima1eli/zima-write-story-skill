"""从三份纯正文生成九份客户端角色模板。--check 只比较，不写文件。"""

import argparse
import json
import sys
from pathlib import Path


DESCRIPTIONS = {
    'content-writer': '按已验收执行包写章节初稿，按本书档位交付章卡材料或深审证据。',
    'polisher': '润色指定版本，保护事实、人物声音、有意重复与揭晓次序。',
    'outline-checker': '独立核对本章最终稿的硬点、事实、连续性与红线，按版本给出原句证据。',
}


def render(role, body):
    description = DESCRIPTIONS[role]
    # TOML 多行基本字符串按行转义，保留路径、引号、字面反斜杠和末尾换行。
    escaped = '\n'.join(json.dumps(line, ensure_ascii=False)[1:-1] for line in body.split('\n'))
    return {
        f'claude/agents/{role}.md': f'---\nname: {role}\ndescription: {description}\n---\n\n{body}',
        f'codex/agents/{role}.toml': (
            f'name = "{role}"\ndescription = "{description}"\n'
            f'developer_instructions = """\n{escaped}"""\n'
        ),
        f'cursor/rules/zima-{role}.mdc': f'---\ndescription: {description}\nalwaysApply: false\n---\n\n{body}',
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    base = args.root / 'zima-write-web-story/templates'
    expected = {}
    for role in DESCRIPTIONS:
        path = base / 'source' / f'{role}.md'
        body = path.read_text(encoding='utf-8')
        if not body.strip() or body.startswith(('---', '\ufeff')):
            raise ValueError(f'角色源须为 UTF-8 纯正文：{path}')
        expected.update(render(role, body))
    extras = sorted(p.name for p in (base / 'source').glob('*.md') if p.stem not in DESCRIPTIONS)
    if extras:
        raise ValueError('未登记的角色源：' + ', '.join(extras))
    for directory, suffix in (('claude/agents', '*.md'), ('codex/agents', '*.toml'), ('cursor/rules', '*.mdc')):
        for artifact in (base / directory).glob(suffix):
            if artifact.relative_to(base).as_posix() not in expected:
                raise ValueError(f'多余的生成物：{artifact}')
    changed = []
    for relative, content in expected.items():
        path = base / relative
        # 文本比较允许检出时转成 CRLF；生成新文件一律用 UTF-8、LF。
        if path.is_file() and path.read_text(encoding='utf-8') == content:
            continue
        changed.append(relative)
        if not args.check:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(content.encode('utf-8'))
    if args.check and changed:
        print('以下文件与角色源不一致，请运行 scripts/build-templates.py：', *changed, sep='\n', file=sys.stderr)
        return 1
    print(f'{len(DESCRIPTIONS)} 份角色源，{len(expected)} 份客户端模板，更新 {len(changed)} 份。')
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, ValueError) as exc:
        sys.exit(str(exc))
