"""Count the two chapters in a plain manuscript. Python len counts Unicode code points."""
import argparse
import hashlib
import json
import re
from pathlib import Path


def inspect(path):
    data=path.read_bytes()
    text=data.decode('utf-8-sig')
    titles=list(re.finditer(r'^## (第[一二]章)[ \t]+([^\r\n]+)$',text.replace('\r\n','\n'),re.M))
    text=text.replace('\r\n','\n')
    if [m[1] for m in titles]!=['第一章','第二章'] or text[:titles[0].start()].strip():
        raise ValueError(f'{path}: expected exactly two chapter titles and no preface')
    if len(re.findall(r'^#{1,6}\s',text,re.M))!=2:
        raise ValueError(f'{path}: extra headings or material')
    ends=[titles[1].start(),len(text)]
    sizes=[sum(not ch.isspace() for ch in text[m.end():end]) for m,end in zip(titles,ends)]
    return dict(sha256=hashlib.sha256(data).hexdigest(),titles=[m[2] for m in titles],
                body_non_whitespace_codepoints=sizes,both_at_least_3000=all(n>=3000 for n in sizes))


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('files',nargs='+',type=Path)
    args=p.parse_args()
    result={f.name:inspect(f) for f in args.files}
    print(json.dumps(result,ensure_ascii=False,indent=2))
    raise SystemExit(0 if all(r['both_at_least_3000'] for r in result.values()) else 1)
