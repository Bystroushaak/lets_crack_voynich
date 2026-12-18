"""Whole-line order controls including the opportunity to pick any two triggers."""
from fractions import Fraction
from bench_search import (options, save, sample, outside, folio, readings, count, number,
                          BENCH, PAIR, screen, pr, Counter)
from guarded import guarded
from narrow import minimal
from handoff import paths

FILTER = sum(1<<int(i) for i in PAIR)


def orders(ws):
    initials = tuple(pr.split(w)[0] for w in ws)
    buckets = [pr.bucket(w) for w in initials[1:]]+['$']
    groups = {c:Counter(w for w,h in zip(ws,initials) if h==c) for c in set(initials)}
    choices = [[w for w in groups[c] if paths(w,buckets[i])] for i,c in enumerate(initials)]
    if not all(choices):
        return
    if any(len({w for w in items})!=len(items) for items in choices):
        raise AssertionError('duplicate choice')
    def visit(i,prefix):
        if i==len(ws):
            yield prefix
            return
        pool = groups[initials[i]]
        for w in choices[i]:
            if pool[w]:
                pool[w]-=1
                yield from visit(i+1,prefix+(w,))
                pool[w]+=1
    yield from visit(0,())


def total_orders(ws):
    from math import factorial,prod
    return prod(factorial(n) for n in Counter(pr.split(w)[0] for w in ws).values())//prod(
        factorial(n) for n in Counter(ws).values())


def run(out):
    records = []
    for src in ('zl','it'):
        docs = sample(src)
        for label in ('even','outside'):
            miss = [Fraction(1)]*5
            total = 0
            found = []
            for loc,ws in docs.items():
                if not outside(loc) or (label=='even' and folio(loc)%2) or len(ws)<8:
                    continue
                total += 1
                actual = count(ws)==1
                if actual:
                    found.append(loc)
                c = Counter()
                for seq in orders(ws):
                    raw = screen(seq)
                    c['base']+=number(seq)==1
                    c['bench']+=count(seq)==1
                    c['guard']+=guarded(seq)==1
                    c['narrow']+=minimal(seq)==1
                    c['any_two']+=bool(raw&FILTER)
                    c['viable']+=1
                    assert bool(raw>>BENCH&1)==(count(seq)==1)
                if c['viable']:
                    denominator = total_orders(ws)
                    assert 0<c['viable']<=denominator and (not actual or c['bench'])
                    for j,key in enumerate(('base','bench','guard','narrow','any_two')):
                        miss[j]*=1-Fraction(c[key],denominator)
                    records.append(dict(src=src,group=label,loc=loc,length=len(ws),orders=denominator,
                                        actual=int(actual),**c))
            print(src,label,total,found,'at least one full line, base bench guard narrow any_two',
                  [float(1-m) for m in miss],flush=True)
    save(out/'whole.tsv',records)


if __name__=='__main__':
    run(options())
