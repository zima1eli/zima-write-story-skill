"""把上游生命周期契约逐字节同步到可单独安装的下游 skill。"""

import argparse
import sys
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--check', action='store_true', help='只比较，不写文件')
    args = parser.parse_args()
    relative = Path('references/package-lifecycle.md')
    source = args.root / 'zima-scroll-rod-and-chapter-outline' / relative
    target = args.root / 'zima-write-web-story' / relative
    data = source.read_bytes()
    if not data.strip():
        raise ValueError(f'生命周期源为空：{source}')
    if target.is_file() and target.read_bytes() == data:
        print('上下游生命周期契约字节一致。')
        return 0
    if args.check:
        sys.exit('生命周期副本缺失或不同，请运行 scripts/sync-package-lifecycle.py。')
    target.write_bytes(data)
    print(f'已从上游同步 {len(data)} 字节到 {target}。')
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, ValueError) as exc:
        sys.exit(str(exc))
