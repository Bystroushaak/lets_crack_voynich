"""Standalone I588 demonstration. The slash marks a word space."""
import argparse
from functools import lru_cache

TABLE=[row.split() for row in (
    'dar e rok vro yv rod l dal i o a ya ch t s k yd',
    'qo m ra dar e ok rok v od ka dal ai rop ar ch y ot',
    'qok m ar e ok vro yv od k d pa r yar pch ot al yd',
    'e oke vro yv ody k da n p r a ch ypch l dk sh yd',
)]

SAMPLE='lokar qokar okar okol ol chedy qokchd ar ar or dam'


def advance(last,x):
    return 1 if x in (10,13) else last


def write(start,words):
    if start not in range(1,5):
        raise ValueError('Choose an initial pointer from 1 to 4.')
    trace=[]
    for i,slots in enumerate(words):
        if not slots or any(x not in range(1,18) for x in slots):
            raise ValueError('Use nonempty groups of slots 1 to 17.')
        p=advance(last,slots[0]) if i else start
        row=[]
        trace.append(row)
        for x in slots:
            row.append([p,x,TABLE[p-1][x-1]])
            last=p
            p=(p-2)%4+1
    flat=[cell for row in trace for cell in row]
    for cell,nxt in zip(flat,flat[1:]):
        if cell[:2]==[3,1]:
            cell[2]={'o':'q','k':'qo'}.get(nxt[2][0],'qok')
    return trace


def text(trace):
    return ' '.join(''.join(cell[2] for cell in row) for row in trace)


def read(words):
    @lru_cache(None)
    def visit(i,j,last):
        if i==len(words):
            return 1,()
        count=0
        path=None
        word=words[i]
        for x in range(1,18):
            if j:
                arms=[(last-2)%4+1]
            elif i:
                arms=[advance(last,x)]
            else:
                arms=range(1,5)
            for p in arms:
                default=TABLE[p-1][x-1]
                for piece in (('q','qo','qok') if (p,x)==(3,1) else (default,)):
                    if not word.startswith(piece,j):
                        continue
                    a=i
                    b=j+len(piece)
                    if b==len(word):
                        a,b=i+1,0
                    if (p,x)==(3,1):
                        nxt=words[a][b] if a<len(words) else None
                        if piece!={'o':'q','k':'qo'}.get(nxt,'qok'):
                            continue
                    n,tail=visit(a,b,p)
                    if n and path is None:
                        path=((i,p,x),)+tail
                    count+=n
        return count,path
    return visit(0,0,0)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--start',type=int,choices=(1,2,3,4),default=4,help='initial pointer for writing')
    action=parser.add_mutually_exclusive_group()
    action.add_argument('--write',nargs='+',help='input slots separated by spaces and / between words')
    action.add_argument('--read',default=SAMPLE,help='quoted text, trying every initial pointer')
    args=parser.parse_args()
    if args.write:
        try:
            groups=[tuple(map(int,g.split())) for g in ' '.join(args.write).split('/')]
            print(text(write(args.start,groups)))
        except ValueError as exc:
            parser.error(str(exc))
        return
    words=args.read.split()
    if not words:
        parser.error('Supply one or more words.')
    n,path=read(words)
    print('Paths',n)
    if n!=1:
        return
    groups=[[] for w in words]
    for i,p,x in path:
        groups[i].append(x)
    trace=write(path[0][1],groups)
    assert text(trace)==' '.join(words)
    for w,row in zip(words,trace):
        print(f'{w:10s}', 'arms',*(p for p,x,b in row),' slots',*(x for p,x,b in row),
              ' copy',' · '.join(b for p,x,b in row))
    print('python3 hold_last.py --write',' / '.join(' '.join(map(str,g)) for g in groups),
          '--start',path[0][1])


if __name__=='__main__':
    main()
