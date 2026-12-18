"""Exact collisions in the input sequences of individually readable words."""
import csv
from itertools import product
from slots import HERE, save, sample, outside, readings, fmt, np, defaultdict, argparse, Path


def load(out,src):
    byword={}
    for prefix in ('training','types'):
        with (out/f'{prefix}_{src}.tsv').open() as f:
            for r in csv.DictReader(f,delimiter='\t'):
                byword[r['word']]=(int(r['pointer']),tuple(map(int,r['inputs'].split())))
    return byword


def audit(rows,docs,alt):
    arms=defaultdict(set)
    for p,xs in rows.values():
        arms[xs].add(p)
    hits=[]
    lefts=defaultdict(set)
    for loc,ws in docs.items():
        if not outside(loc):
            continue
        paths=readings(ws)
        for i,w in enumerate(ws[1:],1):
            if w not in rows:
                continue
            p,xs=rows[w]
            if len(arms[xs])<2:
                continue
            assert len(paths[i])==1 and paths[i][0][:2]==(p-1,xs)
            prev=paths[i-1]
            left=f'{prev[0][0]+1}/{fmt(prev[0][1])}' if len(prev)==1 else '-'
            if left!='-':
                lefts[left,xs].add(p)
            hits.append(dict(loc=loc,pos=i+1,word=w,inputs=fmt(xs),pointer=p,
                       before=ws[i-1],first=int(i==1),left=left,
                       agree_word=int(alt.get(loc,())[i:i+1]==(w,)),
                       agree_pair=int(alt.get(loc,())[i-1:i+1]==ws[i-1:i+1])))
    for r in hits:
        r['mixed_left']=int(len(lefts[r['left'],tuple(map(int,r['inputs'].split()))])>1)
    return hits


def rotate(rows):
    # With one spelling per pointer and input sequence, n minus distinct
    # codes is exactly the minimum number of excluded spellings.
    assert len(set(rows.values()))==len(rows)
    width=max(len(xs) for p,xs in rows.values())
    assert 18**width<2**63
    slots=np.zeros((len(rows),width),dtype=int)
    arms=slots.copy()
    for i,(p,xs) in enumerate(rows.values()):
        slots[i,:len(xs)]=xs
        arms[i]=(p-1-np.arange(width))%4
    powers=18**np.arange(width)
    long=slots[:,2]>0
    data=[]
    for a,b,c in product(range(17),repeat=3):
        rot=np.array([0,a,b,c])
        codes=np.where(slots,1+(slots-1+rot[arms])%17,0)@powers
        unique,n=np.unique(codes,return_counts=True)
        data.append(dict(shifts=fmt(rot),groups=int((n>1).sum()),miss=len(rows)-len(unique),
                         long_miss=int(long.sum())-len(np.unique(codes[long]))))
    return data


def run(out):
    docs={s:sample(s) for s in ('zl','it')}
    for s,t in [('zl','it'),('it','zl')]:
        rows=load(out,s)
        hits=audit(rows,docs[s],docs[t])
        save(out/f'hits_{s}.tsv',hits)
        data=rotate(rows)
        save(out/f'align_{s}.tsv',data)
        for field in ('groups','miss','long_miss'):
            values=[r[field] for r in data]
            print(s,field,'observed',values[0],'median',np.median(values),'min',min(values),
                  'as low or lower',sum(v<=values[0] for v in values))
        print(s,'repeated left',sum(r['mixed_left'] for r in hits))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,default=HERE)
    run(parser.parse_args().out)
