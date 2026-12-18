"""Find equal-pointer breaks before examining any following word."""
from pathlib import Path
from functools import lru_cache
import sys
import argparse
import csv
import re
from collections import Counter, defaultdict

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'2026-12-18_pointer_follower'))
from follower import prepare, split, save, demo
from home import routes
from direct_reader import decode
from gate import corpus, readings

MODES = {5:'second',3:'home'}


def options():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=HERE)
    return p.parse_args().out


def load(file):
    with file.open() as f:
        yield from csv.DictReader(f,delimiter='\t')


def sample(src):
    return {loc:tuple(ws) for loc,fold,ws in corpus(src)}


def reserve(loc):
    return int(re.match(r'f(\d+)',loc)[1]) in (40,80)


def safe(word):
    return not word.endswith(('q','qo','qok'))


def moves(words):
    t,g = prepare(words)
    for delta in (-1,1):
        j = g[0]+delta
        if 0<j<len(t):
            yield delta,tuple(split(t,(j,)))


@lru_cache(maxsize=60000)
def path(ws,k):
    it = routes(ws,MODES[k])
    a = next(it,None)
    if a is None or next(it,None) is not None:
        return None
    return (a[0][0],(a[-1][0]-len(a[-1][1]))%4+1,
            sum((xs for p,xs,v in a),()),a[-1][2])


def compatible(a,b):
    return (a and b and a[:2]==b[:2] and len(a[2])==len(b[2])
            and a[2]!=b[2] and a[3]!=b[3])


def examine(old,new,suffix,k,initial=0):
    both = 0
    for j,w in enumerate(suffix,1):
        if not safe(w):
            continue
        a,b = [decode(s+suffix[:j],k,initial) for s in (old,new)]
        if not (a and b):
            result = 'recorded' if a else 'shifted' if b else 'neither'
            return result,j,both,a,b
        both = j
    return 'open',len(suffix),both,-1,-1


def allocations(ws,other):
    # Exact word alignment even if transcription indices differ elsewhere.
    n = len(ws)
    return any(ws==other[j:j+n] for j in range(len(other)-n+1))


def run(out):
    docs = {src:sample(src) for src in ('zl','it')}
    ledger = []
    summary = []
    for src,lines in docs.items():
        alt = docs['it' if src=='zl' else 'zl']
        counts = Counter()
        for loc,words in lines.items():
            for i in range(len(words)-2):
                counts['pairs'] += 1
                pair = words[i:i+2]
                if not safe(pair[-1]):
                    continue
                counts['safe_pairs'] += 1
                if not all(readings(pair)):
                    continue
                for delta,changed in moves(pair):
                    if not all(readings(changed)):
                        continue
                    for start in range(i,-1,-1):
                        old = words[start:i+2]
                        new = words[start:i]+changed
                        if not all(readings(old)):
                            break
                        for k in MODES:
                            a,b = path(old,k),path(new,k)
                            if not compatible(a,b):
                                continue
                            assert decode(old,k)==decode(new,k)==1
                            suffix = words[i+2:]
                            result,j,common,n,m = examine(old,new,suffix,k)
                            seq = old+suffix[:j]
                            same = allocations(seq,alt.get(loc,()))
                            exact = words==alt.get(loc,())
                            ledger.append(dict(src=src,rule=k,loc=loc,pair=i+1,delta=delta,start=start+1,
                                reserved=int(reserve(loc)),old=' '.join(old),new=' '.join(new),
                                suffix=' '.join(suffix[:j]),arm=a[1],old_disc=a[3],new_disc=b[3],
                                result=result,seen=j,shared=common,old_count=n,new_count=m,
                                agreed=int(same),full_line_agreed=int(exact)))
        print(src,dict(counts))
        for k in MODES:
            d = [r for r in ledger if r['src']==src and r['rule']==k and not r['reserved']]
            for title,filt in [('pair',lambda r:r['start']==r['pair']),
                               ('previous',lambda r:r['start']==r['pair']-1),
                               ('line',lambda r:r['start']==1),('all',lambda r:True)]:
                cases = [r for r in d if filt(r)]
                results = Counter(r['result'] for r in cases)
                decided = [r for r in cases if r['result'] in ('recorded','shifted')]
                late = [r for r in decided if r['shared']]
                key = lambda r:(r['loc'],r['pair'],r['delta'])
                rec = dict(src=src,rule=k,policy=title,tests=len(cases),shifts=len(set(map(key,cases))),
                    **{a:results[a] for a in ('recorded','shifted','open','neither')},
                    late_recorded=sum(r['result']=='recorded' for r in late),
                    late_shifted=sum(r['result']=='shifted' for r in late),
                    late_agreed=sum(r['agreed'] for r in late),
                    conflicts=len({key(r) for r in decided if r['result']=='recorded'} &
                                  {key(r) for r in decided if r['result']=='shifted'}))
                summary.append(rec)
                print(*rec.values())
    save(out/'sites.tsv',ledger)
    save(out/'summary.tsv',summary)


if __name__ == '__main__':
    run(options())
