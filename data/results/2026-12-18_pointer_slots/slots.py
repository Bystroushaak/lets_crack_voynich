"""Cross-folio predictions from inferred input prefixes under relative row rotations."""
import argparse
from collections import Counter, defaultdict
from pathlib import Path
import sys
import numpy as np

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'2026-12-18_pointer_constraints'))
from constraints import sample, save, fmt, outside, folio, readings
from verify_contacts import direct
from bench_search import pr


def extract(src):
    obs=defaultdict(set)
    locations=defaultdict(list)
    totals=Counter()
    for loc,words in sample(src).items():
        if not outside(loc):
            continue
        for i,paths in enumerate(readings(words)):
            if not i:
                continue
            w=words[i]
            totals['words']+=1
            right=words[i+1][:1] if i+1<len(words) else ''
            raw='|'.join(f'{p+1}/{fmt(xs)}' for p,xs,q in sorted(paths))
            assert direct(w,right)==raw,(loc,w,raw)
            obs[w].add(tuple(sorted(paths)))
            if len(paths)==1:
                totals['unique']+=1
                locations[w].append((folio(loc)%2,loc,i+1))
    records=[]
    for w in sorted(locations):
        if len(obs[w])!=1:
            totals['excluded_types']+=1
            continue
        (p,xs,_),=next(iter(obs[w]))
        sites=locations[w]
        records.append(dict(src=src,word=w,visible=''.join(pr.split(w)[:2]),pointer=p+1,
                            inputs=fmt(xs),odd=sum(j for j,_,_ in sites),even=sum(1-j for j,_,_ in sites),
                            example=sites[0][1]+'.'+str(sites[0][2])))
    print(src,dict(totals),'types',len(records),flush=True)
    return records


class Prediction:
    def __init__(self,rows):
        self.rows=rows
        self.train=np.array([i for i,r in enumerate(rows) if r['odd']])
        self.test=np.array([i for i,r in enumerate(rows) if r['even']])
        self.p=np.array([r['pointer']-1 for r in rows])
        self.truth=self.p[self.test]
        self.inputs=np.array([(list(map(int,r['inputs'].split()))+[0]*3)[:3] for r in rows])
        self.arms=(self.p[:,None]-np.arange(3))%4
        self.exclusions=[]
        for field in ('word','visible'):
            groups=defaultdict(list)
            for i in self.train:
                groups[rows[i][field]].append(i)
            pairs=[(j,i) for j,t in enumerate(self.test) for i in groups[rows[t][field]]]
            self.exclusions.append(np.array(pairs,dtype=int).reshape(-1,2).T)

    def evaluate(self,shifts,detail=False):
        a=(self.inputs-1+np.asarray(shifts)[self.arms])%17+1
        a[self.inputs==0]=0
        key=np.zeros(len(a),dtype=int)
        scores=np.zeros((2,3),dtype=int)
        last=[None,None]
        for j in range(3):
            key=18*key+a[:,j]
            raw=np.bincount((key*4+self.p)[self.train],minlength=4*18**(j+1)).reshape(-1,4)
            base=raw[key[self.test]]
            for m,(test,train) in enumerate(self.exclusions):
                counts=base.copy()
                keep=key[self.test[test]]==key[train]
                np.add.at(counts,(test[keep],self.p[train[keep]]),-1)
                if last[m] is not None:
                    empty=counts.sum(axis=1)==0
                    counts[empty]=last[m][empty]
                last[m]=counts
                wins=counts==counts.max(axis=1)[:,None]
                # Score in twelfths for exact ties between any number of pointers.
                credit=12*wins[np.arange(len(wins)),self.truth]//wins.sum(axis=1)
                scores[m,j]=credit.sum()
                if detail:
                    for k,i in enumerate(self.test):
                        row=self.rows[i]
                        row[f'votes{m}_{j+1}']=fmt(counts[k])
                        row[f'credit{m}_{j+1}']=int(credit[k])
        return scores


def report(src,model,rotations,out):
    base=model.evaluate([0]*4,True)
    assert np.array_equal(base,model.evaluate([7]*4))
    shuffled=np.array([model.evaluate(r) for r in rotations])
    trials=[dict(draw=i,shifts=fmt(r),**{f'c{m}_{j+1}':int(s[m,j]) for m in range(2) for j in range(3)})
            for i,(r,s) in enumerate(zip(rotations,shuffled),1)]
    save(out/f'rotations_{src}.tsv',trials)
    results,slots=[],[]
    for m,exclude in enumerate(('word','visible')):
        for j in range(3):
            actual=base[m,j]
            null=shuffled[:,m,j]
            gains=null-shuffled[:,m,0]
            gain=actual-base[m,0]
            results.append(dict(src=src,exclude=exclude,width=j+1,train=len(model.train),test=len(model.test),
                correct=round(actual/12,3),median=round(np.median(null)/12,3),beat=int(sum(null>=actual)),
                gain=round(gain/12,3),gain_median=round(np.median(gains)/12,3),gain_beat=int(sum(gains>=gain))))
            for x in range(18):
                c=Counter()
                for i in model.test:
                    if x and model.inputs[i,0]!=x:
                        continue
                    r=model.rows[i]
                    c['test']+=1
                    c[r['pointer']]+=1
                    votes=list(map(int,r[f'votes{m}_{j+1}'].split()))
                    c['credit']+=r[f'credit{m}_{j+1}']
                    if sum(votes)>=2 and max(votes)==sum(votes):
                        c['strong']+=1
                        c['right']+=votes[r['pointer']-1]>0
                slots.append(dict(src=src,exclude=exclude,width=j+1,slot=x,n=c['test'],
                                  **{f'P{p}':c[p] for p in range(1,5)},correct=round(c['credit']/12,3),
                                  unanimous=c['strong'],confirmed=c['right']))
    return results,slots


def run(out):
    rng=np.random.default_rng(596)
    codes=rng.choice(np.arange(1,17**3),999,replace=False)
    rotations=[(0,int(n%17),int(n//17%17),int(n//289)) for n in codes]
    results,slots=[],[]
    for src in ('zl','it'):
        rows=extract(src)
        model=Prediction(rows)
        rs,ss=report(src,model,rotations,out)
        results.extend(rs)
        slots.extend(ss)
        save(out/f'types_{src}.tsv',[rows[i] for i in model.test])
        save(out/f'training_{src}.tsv',[{k:v for k,v in rows[i].items() if not k.startswith(('votes','credit'))}
                                        for i in model.train])
    save(out/'scores.tsv',results)
    save(out/'slots.tsv',slots)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,default=HERE)
    run(parser.parse_args().out)
