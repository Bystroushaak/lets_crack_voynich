"""I592 reader and writer. Run beside hold_last.py or inside the repository."""
import sys
import argparse
from pathlib import Path
from functools import lru_cache

sys.path.append(str(Path(__file__).resolve().parents[1]/'2026-12-18_pointer_handoff'))
from hold_last import TABLE

SAMPLE = 'qokal shedar dal chedy daror'


def start_word(last,phase,x):
    if x in (10,13):
        return 1
    if phase==9:
        return 4
    if phase==12:
        return last%4+1
    if phase==14:
        return (last-2)%4+1
    return last


def write(start,groups,phase=0):
    output = []
    for i,word in enumerate(groups):
        row = []
        p = start_word(last,phase,word[0]) if i else start
        for j,x in enumerate(word):
            if j:
                phase = (phase+x-word[j-1])%17
                p = (last-2)%4+1
            row.append([p,x,phase,TABLE[p-1][x-1]])
            last = p
        output.append(row)
    cells = sum(output,[])
    for c,n in zip(cells,cells[1:]):
        if c[:2]==[3,1]:
            c[3] = {'o':'q','k':'qo'}.get(n[3][0],'qok')
    return output


def read(ws,initial=0):
    @lru_cache(None)
    def visit(i,j,p,u,v):
        if i==len(ws):
            return 1,()
        total,chosen = 0,None
        for x in range(1,18):
            if j:
                arms = [(p-2)%4+1]
            elif i:
                arms = [start_word(p,v,x)]
            else:
                arms = range(1,5)
            phase = (v+x-u)%17 if j else v
            for arm in arms:
                pieces = ('q','qo','qok') if (arm,x)==(3,1) else (TABLE[arm-1][x-1],)
                for piece in pieces:
                    if not ws[i].startswith(piece,j):
                        continue
                    a,b = i,j+len(piece)
                    if b==len(ws[i]):
                        a,b = i+1,0
                    if (arm,x)==(3,1):
                        nxt = ws[a][b] if a<len(ws) else None
                        if piece!={'o':'q','k':'qo'}.get(nxt,'qok'):
                            continue
                    n,tail = visit(a,b,arm,x,phase)
                    if n and chosen is None:
                        chosen = ((i,arm,x),)+tail
                    total += n
        return total,chosen
    n,path = visit(0,0,0,0,initial)
    if n:
        groups = [[x for j,p,x in path if i==j] for i in range(len(ws))]
        trace = write(path[0][1],groups,initial)
        assert tuple(''.join(c[3] for c in r) for r in trace)==tuple(ws)
        return n,trace
    return 0,None


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('text',nargs='?',default=SAMPLE)
    parser.add_argument('--phase',type=int,choices=range(17),default=0)
    args = parser.parse_args()
    words = args.text.split()
    if not words:
        parser.error('Supply at least one word.')
    count,trace = read(words,args.phase)
    print('Paths',count)
    if count==1:
        for word,cells in zip(words,trace):
            print(word,'pointers',*(c[0] for c in cells),'inputs',*(c[1] for c in cells),
                  'copy',*(c[3] for c in cells),'disc',cells[-1][2])
