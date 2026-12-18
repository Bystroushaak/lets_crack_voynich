"""Odd to even transfer of the prior ending with spelling exclusions."""
from collections import Counter, defaultdict
from math import log2
from endings import HERE, Path, read, pr, save, argparse


def forecast(rows,width,language,exclude):
    def group(r):
        return r['last'],tuple(r['inputs'].split()[:width]),r['lang'] if language else '*'
    def skip(r):
        return r['before'],r['word'] if exclude=='pair' else '*'
    pool=defaultdict(Counter)
    for r in rows:
        if r['odd']:
            for sign in ('*',pr.split(r['before'])[-1]):
                for omit in (None,skip(r)):
                    pool[group(r),sign,omit][r['need']]+=1
    n=evidence=0
    base_loss=repeat_loss=end_loss=base_hits=end_hits=0.
    for r in rows:
        if r['odd']:
            continue
        def counts(sign):
            d=pool[group(r),sign,None]-pool[group(r),sign,skip(r)]
            return [d[p] for p in range(1,5)]
        n+=1
        raw=[x+1 for x in counts('*')]
        end=counts(pr.split(r['before'])[-1])
        evidence+=sum(end)>0
        # Integer weights keep ties exact.
        refined=[x*sum(raw)+4*y for x,y in zip(end,raw)]
        i=r['need']-1
        # Give the control the same extra mass, distributed over the
        # whole eligible pool in its original proportions.
        extra=sum(end)
        total=sum(raw)-4
        repeat=[extra*(x-1)*sum(raw)+4*x*total for x in raw] if total else raw
        repeat_loss-=log2(repeat[i]/sum(repeat))
        base_loss-=log2(raw[i]/sum(raw))
        end_loss-=log2(refined[i]/sum(refined))
        base_hits+=(raw[i]==max(raw))/raw.count(max(raw))
        end_hits+=(refined[i]==max(refined))/refined.count(max(refined))
    return dict(n=n,evidence=evidence,base_hits=round(base_hits,3),end_hits=round(end_hits,3),
                base_bits=round(base_loss/n,5),end_bits=round(end_loss/n,5),
                saved=round((base_loss-end_loss)/n,5),
                repeat_bits=round(repeat_loss/n,5),vs_repeat=round((repeat_loss-end_loss)/n,5))


def run(out):
    data=[]
    for src,rows in read(out).items():
        for width in (1,2):
            for language in (0,1):
                for exclude in ('pair','previous'):
                    data.append(dict(src=src,width=width,language=language,exclude=exclude,
                                     **forecast(rows,width,language,exclude)))
    save(out/'other.tsv',data)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,default=HERE)
    run(parser.parse_args().out)
