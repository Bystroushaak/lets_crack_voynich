"""Small writer for the three observed contacts. Use beside I588 hold_last.py."""
from pathlib import Path
import sys
import argparse

sys.path.append(str(Path(__file__).resolve().parents[1]/'2026-12-18_pointer_handoff'))
from hold_last import TABLE

CONTACTS={(2,16,12),(4,8,15),(4,8,1)}
DEMO=((16,7,11,12),(12,9,8),(15,10,14,16),(10,16),
      (15,2,1,8,16),(6,2,1,4,16),(13,1,8,12,9,8),(11,14,10,16))


def write(start,groups,phase,mask,contacts=CONTACTS):
    if len(mask)!=len(groups)-1 or set(mask)-{'A','C'}:
        raise ValueError('Specify A or C for each gap.')
    cells=[]
    p=start
    for i,word in enumerate(groups):
        for j,x in enumerate(word):
            if j or (i and mask[i-1]=='C'):
                p=4 if p==1 else p-1
                phase=(phase+x-previous)%17
            elif i:
                if x==10:
                    p=3 if tuple(word[:3])==(10,12,9) or tuple(word)==(10,16) else 1
                elif x==13:
                    p=1
                elif (p,previous,x) in contacts or (previous,x) in contacts:
                    p={1:3,2:4,3:1,4:2}[p]
                elif phase==9:
                    p=4
                elif phase==12:
                    p=1 if p==4 else p+1
                elif phase==14:
                    p=4 if p==1 else p-1
            cells.append([i,p,x,phase,TABLE[p-1][x-1]])
            previous=x
    for c,n in zip(cells,cells[1:]):
        if c[1:3]==[3,1]:
            c[4]={'o':'q','k':'qo'}.get(n[4][0],'qok')
    return [[c[1:] for c in cells if c[0]==i] for i in range(len(groups))]


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--phase',type=int,default=7,choices=range(17))
    parser.add_argument('--mask',default='CAAAAAA')
    args=parser.parse_args()
    trace=write(2,DEMO,args.phase,args.mask)
    for row in trace:
        p,x,v,t=zip(*row)
        print(''.join(t),'inputs',*x,'pointers',*p,'pieces',*t,'disc',v[-1])
