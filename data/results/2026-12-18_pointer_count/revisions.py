"""Sensitivity to the individually reviewed replacements in the 18 December snapshot."""
import csv
from collections import Counter
from train import HERE,Path,corpus,mask,save,argparse,lookup
from masked import targets,options,scores,pick,literal
import sys
sys.path.insert(0,str(HERE.parent/"2026-12-17_pointer_cost"))
from check import reverse
from train import prepare,menu

MARK=('pair','follow',2,-1,175)


def measure(words):
    hidden=list(map(mask,words))
    stats=Counter()
    for i,k in targets(words):
        w=hidden[i]
        a=literal(w)
        stats['sites']+=1
        stats['pair']+=w=='qoka?n'
        if a in ('1','2','3'):
            stats['called']+=1
            stats['correct']+=int(a)==k
            stats['two']+=k==2
        for model,h in [('short',173),('relax',174)]:
            if model not in stats:
                key=MARK[:-1]+(h,)
                values=scores(hidden,options(key,model),-1)
                stats[model]=sum(len(pick(v))==1 for v in values)
                stats[model+'_correct']=sum(pick(v)==str(x) for (_,x),v in zip(targets(words),values))
    stats['readable']=sum(any(list(lookup(w,p)) for p in (1,2,3,4)) for w in words)
    # No hidden counts for the I586 whole-line cost.
    t,e=prepare(words)
    stats['n']=len(t)
    stats['escapes']=reverse(t,e,list(map(set,menu(MARK,'relax'))),-1,'word')[0]
    return stats


def run(out):
    by_loc={l:(f,w) for l,f,w in corpus('zl')}
    path=HERE.parents[1]/'remotefox_word_readings.tsv'
    with path.open() as f:
        readings=csv.DictReader((s for s in f if not s.startswith('#')),delimiter='\t')
        records=[r for r in readings if r['certainty'] in ('certain','nearly certain')]
    ledger=[]
    seen=set()
    columns='sites pair called correct two short short_correct relax relax_correct readable n escapes'.split()
    for r in records:
        loc=r['locus']
        if loc not in by_loc:
            print('Excluded line',loc)
            continue
        fold,before=by_loc[loc]
        assert loc not in seen and before.count(r['zl'])==1
        seen.add(loc)
        i=before.index(r['zl'])
        after=before.copy()
        after[i]=r['remotefox']
        a=measure(before)
        b=measure(after)
        ledger.append(dict(fold=fold,loc=loc,pos=i+1,source=before[i],reviewed=after[i],
                           certainty=r['certainty'],**{k:b[k]-a[k] for k in columns}))
    for fold in (0,1):
        print('fold',fold,{k:sum(r[k] for r in ledger if r['fold']==fold) for k in columns})
    save(out/'revisions.tsv',ledger)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=HERE)
    run(p.parse_args().out)
