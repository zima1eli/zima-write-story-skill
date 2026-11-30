"""Recalculate the published comparisons after unblinding the saved grades."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def load(path):
    return json.loads(path.read_text(encoding='utf-8-sig'))


def sections(path):
    items = re.split(r'^##\s+(C\d\d)\b[^\n]*\n',path.read_text(encoding='utf-8-sig'),flags=re.M)
    return {key: body.strip() for key, body in zip(items[1::2],items[2::2])}


def record_size(body):
    return len(re.sub(r'\s','',body))


def calculate():
    old_answers = sections(ROOT / 'round-1/baseline.md')
    answers, grades = {'baseline':old_answers, 'candidate':{}}, {'baseline':{}, 'candidate':{}}
    summary = {}
    for directory in sorted(ROOT.glob('round-*')):
        candidate = sections(directory / 'candidate.md')
        key, blind = load(directory / 'order.json'), load(directory / 'grades.json')
        assert set(candidate) == set(key) == set(blind)
        answers['candidate'].update(candidate)
        for case, mapping in key.items():
            assert set(mapping.values()) == {'baseline','candidate'}
            for letter, version in mapping.items():
                grades[version][case] = blind[case][letter]
        current = {}
        for version, cases in grades.items():
            prose = [cases[f'C{i:02}']['scores'] for i in range(1,6)]
            assert all(len(row)==5 and all(isinstance(n,int) and 1 <= n <= 5 for n in row) for row in prose)
            sizes = {c:record_size(answers[version][c]) for c in ('C09','C15')}
            current[version] = dict(prose_by_dimension=[sum(col) for col in zip(*prose)],
                                    prose_total=sum(map(sum,prose)), continuity_hits=sum(cases[c]['hit'] for c in ('C06','C07')),
                                    false_positives=sum(cases[c]['false_positive'] for c in ('C06','C07')),
                                    record_characters=sizes, record_total=sum(sizes.values()),
                                    failed_assertion_groups=[c for c,g in cases.items() if not g['pass']])
        base, new = current['baseline'], current['candidate']
        reduction = 1 - new['record_total']/base['record_total']
        current['record_reduction_percent'] = round(100*reduction,2)
        current['gates_pass'] = (new['prose_total']>=base['prose_total'] and new['continuity_hits']>=base['continuity_hits']
                                 and new['false_positives']<=base['false_positives'] and reduction>=0.20
                                 and not new['failed_assertion_groups'])
        summary[directory.name] = current
    return summary


if __name__ == '__main__':
    print(json.dumps(calculate(),ensure_ascii=False,indent=2))
