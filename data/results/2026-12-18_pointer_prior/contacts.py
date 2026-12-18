"""Last visible sign and final input on each pointer, among the same paired sites."""
from collections import Counter
from endings import HERE, Path, read, pr, save, argparse


def run(out):
    data=[]
    for src,rows in read(out).items():
        contacts=Counter((pr.split(r['before'])[-1],r['last'],int(r['previous'].split()[-1]),
                          r['need']) for r in rows)
        for sign,p,x in sorted({k[:3] for k in contacts}):
            dest=[contacts[sign,p,x,q] for q in range(1,5)]
            data.append(dict(src=src,sign=sign,last=p,slot=x,n=sum(dest),
                             **{f'next{q+1}':v for q,v in enumerate(dest)}))
    save(out/'contacts.tsv',data)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,default=HERE)
    run(parser.parse_args().out)
