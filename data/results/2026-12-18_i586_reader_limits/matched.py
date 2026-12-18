"""I586: frozen 17.5° readout on per-line reset-annotated trigram controls."""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from pathlib import Path
from random import Random
from statistics import median
from time import perf_counter, process_time
import csv
import json
import re
import sys


def annotated(t, e):
    # Resets live at offsets between signs. Two flags fully specify
    # reset pattern for any 1..3-sign candidate piece, including both ends.
    return tuple((x, (i in e) | ((i + 1 in e) << 1)) for i, x in enumerate(t))


def counts(s, n):
    return Counter(zip(*(s[k:] for k in range(n))))


def walk_trigrams(s, rng):
    if len(s) < 3:
        return s
    out = defaultdict(list)
    for a, b, c in zip(s, s[1:], s[2:]):
        out[a, b].append((b, c))
    for row in out.values():
        rng.shuffle(row)
    path = [(s[0], s[1])]
    rev = []
    while path:
        row = out[path[-1]]
        if row:
            path.append(row.pop())
        else:
            rev.append(path.pop())
    expanded = (rev[-1][0],) + tuple(b for _, b in reversed(rev))
    assert len(expanded) == len(s)
    assert expanded[:2] == s[:2] and expanded[-2:] == s[-2:]
    assert all(counts(expanded, n) == counts(s, n) for n in (1, 2, 3))
    return expanded


def unpack(s):
    t = tuple(x for x, _ in s)
    e = {i for i, (_, edge) in enumerate(s) if edge & 1} | {len(t)}
    assert annotated(t, e) == s
    return t, e


def write_tsv(path, rows):
    with path.open('w') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), delimiter='\t',
                           lineterminator='\n')
        w.writeheader()
        w.writerows(rows)


def main():
    p = ArgumentParser(description=__doc__)
    p.add_argument('repo', type=Path, help='pinned upstream checkout')
    p.add_argument('--out', type=Path, required=True, help='output directory for replay tables')
    args = p.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    exp = args.repo.resolve() / 'data/results/2026-12-17_pointer_cost'
    sys.path[:0] = [str(exp), str(args.repo.resolve() / 'scripts')]
    from nulls import lines, menu, setting, score, shuffled, summary
    from cost import arrays, costs
    start_wall, start_cpu = perf_counter(), process_time()
    rows = [r for r in lines('zl') if not r[1]]
    ns = sum(len(t) for _, _, t, _ in rows)
    assert len(rows) == 1915 and ns == 73722
    key = ('pair', 'follow', 2, -1, 175)
    left = [r for r in summary(exp) if r['mode'] == 'word']
    assert {setting(r) for r in left} == {key}
    tables = {}
    for kind in ('relax', 'short'):
        tables[kind] = defaultdict(list)
        for arm, cell in enumerate(menu(key, kind)):
            for piece in cell:
                tables[kind][piece].append(arm)

    real = [(score(t, e, tables['relax']), score(t, e, tables['short']))
            for _, _, t, e in rows]
    for j, kind in enumerate(tables):
        assert [a[j] for a in real] == costs(rows, arrays([key], kind), 'word')[:, 0].tolist()
    totals = tuple(map(sum, zip(*real)))
    assert totals == (7489, 10106)
    print('actual', totals, flush=True)

    notes = []
    def record(mode, repeat, sampled):
        audit = Counter()
        for idx, ((_, _, t, e), (a, b)) in enumerate(zip(rows, sampled, strict=True)):
            x, y = tuple(score(a, b, tables[k]) for k in ('relax', 'short'))
            oldx, oldy = real[idx]
            audit.update({'relax': x, 'short': y, 'changed': int(a != t or b != e),
                          'changed_text': int(a != t), 'changed_offsets': int(b != e),
                          'hamming_signs': sum(c != d for c, d in zip(a, t, strict=True)),
                          'changed_reset_sites': len(b ^ e),
                          'changed_relax': int(x != oldx), 'changed_short': int(y != oldy)})
        notes.append(dict(mode=mode, repeat=repeat, **audit))

    old_rng = Random(586)
    for mode in ('fixed', 'space'):
        for repeat in range(19):
            record(mode, repeat, (shuffled(t, e, mode, old_rng) for _, _, t, e in rows))
    with (exp / 'nulls.tsv').open() as f:
        old = [r for r in csv.DictReader(f, delimiter='\t') if r['mode'] != 'actual']
    for r, now in zip(old, notes, strict=True):
        assert {k: str(now[k]) for k in r} == r
    print('published 38 rows exactly reproduced', flush=True)
    new_rng = Random(586031)
    seqs = [annotated(t, e) for _, _, t, e in rows]
    for repeat in range(39):
        record('annotated-trigrams', repeat, (unpack(walk_trigrams(s, new_rng)) for s in seqs))
        if (repeat + 1) % 10 == 0:
            print('annotated-trigrams draws', repeat + 1, flush=True)
    write_tsv(args.out / 'draws.tsv', notes)
    result = dict(lines=len(rows), signs=ns, pages=len({r[0].split('.')[0] for r in rows}),
                  words=sum(len(r[3])-1 for r in rows), real=dict(zip(tables, totals)))
    for mode in ('fixed', 'space', 'annotated-trigrams'):
        take = [r for r in notes if r['mode'] == mode]
        grouped = dict(draws=len(take))
        for k in [k for k in take[0] if k not in ('mode', 'repeat')]:
            v = [r[k] for r in take]
            grouped[k] = (min(v), median(v), max(v))
            if k in tables:
                grouped[k + '_at_or_below_real'] = sum(x <= result['real'][k] for x in v)
                grouped[k + '_median_minus_real'] = median(v) - result['real'][k]
        result[mode] = grouped
    result['wall_s'] = round(perf_counter()-start_wall, 3)
    result['cpu_s'] = round(process_time()-start_cpu, 3)
    (args.out / 'summary.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
