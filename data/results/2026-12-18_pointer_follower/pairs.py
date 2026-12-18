"""Compare the specified I590 shifts and all 20 families in one-step contexts."""
from follower import demo, options, rows, read, save, Counter, info
from itertools import product


def numbers(row):
    return ' '.join(map(str, row))


def compare(a, b):
    assert a.start == b.start and len(a.slots) == len(b.slots) and a.slots != b.slots
    assert a.ends[-1] == b.ends[-1]
    return {k:int(v != b.features()[k]) for k, v in a.features().items() if k != 'none'}


def run(out):
    data = []
    example = demo.SAMPLE
    for r in [dict(src='line', loc='f40r.5', pos=1, old=example,
                   new=example.replace('qokchd ar', 'qokch dar')), *rows('collisions.tsv')]:
        a, b = [read(r[k].split()) for k in ('old', 'new')]
        data.append(dict(src=r['src'], loc=r['loc'], pos=r['pos'], old=r['old'], new=r['new'],
                         old_ends=numbers(a.ends), new_ends=numbers(b.ends),
                         old_phase=a.phase, new_phase=b.phase, **compare(a,b)))
        if r['loc'] in ('f40r.5', 'f80v.22') and r['src'] != 'it':
            print(r['old'], a)
            print(r['new'], b)
    save(out/'pairs.tsv', data)
    for src in ('line', 'zl', 'it'):
        group = [r for r in data if r['src'] == src]
        print(src, len(group), {k:sum(r[k] for r in group) for k in compare(a,b)})
    ledger = []
    for r in rows('swaps.tsv'):
        p, x, y = [int(r[k]) for k in ('previous', 'before_slot', 'after_slot')]
        record = Counter()
        for u, z in product(range(1,18), map(int, r['next_slots'].split())):
            left, right = ((u,x),(z,)), ((u,),(y,z))
            w1, w2 = [demo.text(demo.write(p,g)).split() for g in (left,right)]
            assert ''.join(w1) == ''.join(w2)
            a, b = info(w1,p,left), info(w2,p,right)
            assert (a.phase == b.phase) == ((x-u-z+y) % 17 == 0)
            record.update(compare(a,b))
            record['cases'] += 1
        ledger.append(dict(previous=p, piece=r['piece'], x=x, y=y, **record))
    save(out/'contexts.tsv', ledger)
    print('contexts', {k:sum(r[k] for r in ledger) for k in record})


if __name__ == '__main__':
    run(options())
