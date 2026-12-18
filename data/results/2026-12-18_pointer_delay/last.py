"""Refit the minimum program with the shared ten-word prefix of f40r.5."""
from marks import CASES, constraints, solve, show, options, save
from brute import np, count, combinations, product
from three_marks import read


def run(out):
    loc,a,b = CASES[0]
    for s in (a,b):
        print(' '.join(s.split()[6:]),[read(s.split()[:i])[0] for i in range(7,12)],
              [x for x in 'degklmr' if read((s[:-1]+x).split())[0]])
    sample = ((loc,' '.join(a.split()[:-1]),' '.join(b.split()[:-1])),)+CASES[1:]
    poly,paths = solve(constraints(sample),tuple(range(8)),True)
    minimum = next(i for i,v in enumerate(poly) if v)
    print('shared prefix minimum',minimum,'count',len(paths),'examples',[show(p) for p in paths[:5]])
    for k in range(4):
        positions = np.array(list(combinations(range(17),k)),dtype=np.int32)
        actions = np.array(list(product(range(1,8),repeat=k)),dtype=np.int8)
        table = np.zeros((len(positions)*len(actions),17),dtype=np.int8)
        if k:
            table[np.arange(len(table))[:,None],np.repeat(positions,len(actions),axis=0)] = np.tile(actions,(len(positions),1))
        keep = np.ones(len(table),dtype=bool)
        for loc,old,new in sample:
            keep &= (count(table,tuple(old.split()))==1)&(count(table,tuple(new.split()))==0)
        assert keep.sum()==poly[k]
    save(out/'prefix_programs.tsv',[dict(program=show(p)) for p in paths])


if __name__=='__main__':
    run(options())
