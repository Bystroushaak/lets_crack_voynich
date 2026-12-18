"""Recover initial contacts without choosing an entry rule for 10."""
from collections import Counter, defaultdict
from pathlib import Path
import argparse
import csv
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'2026-12-18_pointer_bench_entry'))
from bench_search import sample, outside, folio, readings, FIXED, target

TARGETS = {'daiin','dy'}


def save(path,rows):
    with path.open('w') as f:
        writer=csv.DictWriter(f,fieldnames=rows[0],delimiter='\t',lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)


def fmt(seq):
    return ' '.join(map(str,seq))


def sites(docs,other):
    for loc,ws in docs.items():
        if not outside(loc):
            continue
        for i in range(len(ws)-1):
            pair=ws[i:i+2]
            left,right=readings(pair)
            if not left or not right:
                continue
            both=other.get(loc,())[i:i+2]==pair
            free={(p+1,xs[0]) for p,xs,_ in right}
            if not any(x==10 for p,x in free):
                continue
            enabled={target((q+1)%4+1,(xs[-1]-xs[0])%17,FIXED) for _,xs,q in left}
            cond={(p,x) for p,x in free if (p in (1,3) if x==10 else p==1 if x==13 else p in enabled)}
            def forced(rows):
                return next(iter(rows))[0] if len(rows)==1 and next(iter(rows))[1]==10 else 0
            left_trace='|'.join(f'{p+1}/{fmt(xs)}' for p,xs,q in sorted(left))
            right_trace='|'.join(f'{p+1}/{fmt(xs)}' for p,xs,q in sorted(right))
            for w,paths in zip(pair,(left,right)):
                for p,xs,q in paths:
                    assert (p-len(xs))%4==q
            yield dict(loc=loc,pos=i+1,odd=folio(loc)%2,agree=int(both),before=pair[0],word=pair[1],
                       free=forced(free),conditional=forced(cond),left=left_trace,right=right_trace,
                       single=int(len(left)==len(right)==1))


def cases(rows):
    for r in rows:
        if not r['single'] or not r['free']:
            continue
        ptr,slots=r['right'].split('/')
        xs=tuple(map(int,slots.split()))
        assert xs[0]==10 and int(ptr)==r['free']
        yield r,xs


def conflicts(src,rows):
    for subset in ('pairs','agreed','first','first_agreed','first_agreed_no_targets'):
        group=[(r,xs) for r,xs in cases(rows) if ('first' not in subset or r['pos']==1)
               and ('agreed' not in subset or r['agree'])
               and ('no_targets' not in subset or not {r['before'],r['word']}&TARGETS)]
        for width in (1,2,3,99):
            bins=defaultdict(Counter)
            for r,xs in group:
                bins[r['left'],(xs+(0,))[:width]][r['free']]+=1
            mixed=[v for v in bins.values() if len(v)>1]
            yield dict(src=src,subset=subset,width=width,n=len(group),keys=len(bins),mixed=len(mixed),
                       minimum_misses=sum(sum(v.values())-max(v.values()) for v in mixed))


def infer(src,rows):
    for split in ('odd','even','all'):
        training=[(r,xs) for r,xs in cases(rows) if not {r['before'],r['word']}&TARGETS
                  and (split=='all' or int(split=='odd')==r['odd'])]
        for w,seq in [('daiin',(10,12,9,8)),('dy',(10,16))]:
            for width in (1,2,3,4,5):
                key=(seq+(0,))[:width]
                examples=[r for r,xs in training if (xs+(0,))[:width]==key]
                c=Counter(r['free'] for r in examples)
                yield dict(src=src,split=split,target=w,width=width,prefix=fmt(key),
                           **{f'P{p}':c[p] for p in range(1,5)},
                           types=len({r['word'] for r in examples}),
                           words=' '.join(sorted({r['word'] for r in examples})) or '-')


def run(out):
    docs={s:sample(s) for s in ('zl','it')}
    summary,allrows,loss,predict,witness=[],[],[],[],[]
    for s,t in [('zl','it'),('it','zl')]:
        rows=list(sites(docs[s],docs[t]))
        allrows.extend(dict(src=s,**r) for r in rows)
        for col in ('free','conditional'):
            for subset in ('all','single','single_agreed'):
                f=[r for r in rows if ('single' not in subset or r['single'])
                   and ('agreed' not in subset or r['agree'])]
                c=Counter(r[col] for r in f)
                summary.append(dict(src=s,model=col,subset=subset,total=len(f),unforced=c[0],
                                    **{f'P{p}':c[p] for p in range(1,5)}))
        loss.extend(conflicts(s,rows))
        predict.extend(infer(s,rows))
        for r,xs in cases(rows):
            if r['pos']==1:
                witness.append(dict(src=s,**r))
    for k,data in [('sites',allrows),('counts',summary),('conflicts',loss),('predict',predict),('first',witness)]:
        save(out/(k+'.tsv'),data)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out",type=Path,default=HERE)
    run(parser.parse_args().out)
