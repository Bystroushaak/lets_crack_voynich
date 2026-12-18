"""Cross-check free paths against a separate sign reader and inspect first gaps."""
from pathlib import Path
from constraints import HERE, csv, save, sample, fmt, argparse, defaultdict
from opposite import TABLE, read
from functools import lru_cache


@lru_cache(None)
def direct(w,nxt=''):
    """Read any single word with a free initial pointer and a known next character."""
    def walk(rest,p):
        if not rest:
            yield ()
            return
        for x,raw in enumerate(TABLE[p-1],1):
            for token in (('q','qo','qok') if (p,x)==(3,1) else (raw,)):
                if not rest.startswith(token):
                    continue
                suffix=rest[len(token):]
                if (p,x)==(3,1) and token!={'o':'q','k':'qo'}.get((suffix or nxt)[:1],'qok'):
                    continue
                for tail in walk(suffix,(p-2)%4+1):
                    yield (x,)+tail
    return '|'.join(f'{p}/{fmt(xs)}' for p in range(1,5) for xs in sorted(walk(w,p)))


def run(out):
    docs={s:sample(s) for s in ('zl','it')}
    groups=defaultdict(list)
    n=diff=0
    with (out/'sites.tsv').open() as f:
        for r in csv.DictReader(f,delimiter='\t'):
            loc,i,s=r['loc'],int(r['pos']),r['src']
            w,v=r['before'],r['word']
            seq=docs[s][loc]
            assert seq[i-1:i+1]==(w,v)
            assert direct(w,v[0])==r['left'] and direct(v)==r['right'],r
            right=direct(v,seq[i+1][:1] if i+1<len(seq) else '')
            diff+=right!=r['right']
            n+=1
            if s=='zl' and i==1 and r['single']==r['agree']=='1':
                groups[r['left']].append(r)
    print('independently verified',n,'right path sets changed in line context',diff)
    examples=[]
    for left,rows in groups.items():
        if len({r['free'] for r in rows})==1:
            continue
        for r in rows:
            loc=r['loc']
            w,v=r['before'],r['word']
            for s in docs:
                words=docs[s][loc]
                nxt=words[2][:1] if len(words)>2 else ''
                assert direct(v,nxt)==r['right']
                assert direct(w+v,nxt)==direct(w+v)
            paths,trace=read((w,v),narrow=True)
            if paths:
                assert paths==1 and str(trace[1][0][0])==r['free']
            examples.append(dict(loc=loc,first=w,second=v,left=left,right=r['right'],
                                 narrow=paths,joined=direct(w+v) or '-'))
    save(out/'witnesses.tsv',examples)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,default=HERE)
    run(parser.parse_args().out)
