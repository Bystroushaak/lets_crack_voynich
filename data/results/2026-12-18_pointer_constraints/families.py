"""Remove target families, including possible compounds. Keep every path."""
from pathlib import Path
from constraints import HERE, argparse, sample, outside, save, fmt
from verify_contacts import direct


def run(out):
    data=[]
    for src in ('zl','it'):
        for loc,ws in sample(src).items():
            if not outside(loc):
                continue
            for i,w in enumerate(ws[1:],1):
                if any(t.startswith(('daiin','dy')) for t in (ws[i-1],w)):
                    continue
                paths=direct(w,ws[i+1][:1] if i+1<len(ws) else '')
                for path in paths.split('|') if paths else ():
                    p,slots=path.split('/')
                    xs=tuple(map(int,slots.split()))
                    if xs[:3]==(10,12,9) or xs==(10,16):
                        data.append(dict(src=src,loc=loc,pos=i+1,word=w,arm=p,inputs=fmt(xs),
                                         paths=paths.count('|')+1))
    save(out/'families.tsv',data)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,default=HERE)
    run(parser.parse_args().out)
