"""Cross-check a sign reader against known input and the word-level search."""
from random import Random
from itertools import product
from bench_search import count, options, save, Counter, demo
from opposite import write, read


def text(trace):
    return tuple(''.join(cell[3] for cell in row) for row in trace)


def run(out):
    rng = Random(594)
    c = Counter()
    for arm,phase,x in product(range(1,5),range(17),range(18)):
        tail = [10,x] if x else [10]
        groups = [[1],tail]
        trace = write(arm,groups,phase)
        assert trace[1][0][0]==(3 if x in (12,16) else 1)
        n,path = read(text(trace),phase)
        assert n and (n>1 or path==trace)
        c['targeted']+=1
    for _ in range(1000):
        arm,phase = rng.randint(1,4),rng.randrange(17)
        groups = [[rng.randint(1,17) for _ in range(rng.randint(1,5))] for _ in range(rng.randint(2,7))]
        if rng.randrange(2):
            groups[1] = [10,rng.choice([12,16])]+groups[1][2:]
        trace = write(arm,groups,phase)
        ws = text(trace)
        n,path = read(ws,phase)
        assert n and (n>1 or path==trace)
        assert read(ws,0)[0]==count(ws)
        c['random']+=1
        c['unique']+=n==1
    print(dict(c))
    for xs in ([10,12,9,8],[10,16],[10,10],[10,6,16],[10],[10,12],[10,16,15]):
        old = demo.text(demo.write(3,[[1],xs]))
        new = ' '.join(text(write(3,[[1],xs])))
        print(xs,old,new)


if __name__=='__main__':
    run(options())
