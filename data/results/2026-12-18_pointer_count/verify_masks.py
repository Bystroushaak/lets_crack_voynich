"""Compare the lattice to exhaustively completing all hidden counts."""
from itertools import product
import random
import sys
from train import HERE,Path,corpus,refits,mask,menu,prepare,argparse,Counter
from masked import targets,options,scores
sys.path.insert(0,str(HERE.parent/"2026-12-17_pointer_cost"))
from check import reverse


def brute(words,key,kind):
    table=list(map(set,menu(key,kind)))
    n=sum(w.count('?') for w in words)
    best=[[10000]*3 for _ in range(n)]
    for counts in product(range(3),repeat=n):
        it=iter(counts)
        clear=[w.replace('?','i'*(next(it)+1)) if '?' in w else w for w in words]
        text,edges=prepare(clear)
        cost=reverse(text,edges,table,key[3],'word')[0]
        for j,k in enumerate(counts):
            best[j][k]=min(best[j][k],cost)
    return best


def run(out):
    rng=random.Random(587)
    examples=[]
    for src in ('zl','it'):
        for n in (1,2,3,4):
            choices=[list(map(mask,words)) for loc,f,words in corpus(src)
                     if len(list(targets(words)))==n]
            examples.extend(rng.sample(choices,20 if n<3 else 3))
    examples.extend([['qoka?n','da?n','a?n'],['da?n'],['a?n'],['ka?n','qa?n']])
    for key,kind in sorted({(key,kind) for f,kind,key in refits(out)}|
                           {(('pair','follow',2,-1,175),'relax'),(('clip','follow',3,1,1079),'short')}):
        for words in examples:
            got=scores(words,options(key,kind),key[3])
            assert got==brute(words,key,kind),words
        print(key,kind,len(examples),'exhaustive comparisons')
    # A toy reader with one slot per arm. Correct completion must be unique.
    for i in [1,2,3]:
        table={('a',):[0],('i',)*i:[1],('n',):[2]}
        got=scores(['a?n','a?n'],table,1)
        assert all(row[i-1]==0 and row.count(0)==1 for row in got)
    print('All three planted lengths recovered on both occurrences.')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=HERE)
    run(p.parse_args().out)
