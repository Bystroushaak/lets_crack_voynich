"""Minimum escape costs for each hidden run, marginalizing other runs by minimum."""
from collections import defaultdict, Counter
from functools import lru_cache
from train import (HERE,Path,corpus,refits,mask,menu,lookup,SPLIT,save,TARGET,argparse)

INF=10000


def lattice(words):
    # A branch ends the i run after sign one, two or three. Mark exactly
    # one edge of every branch with its run number and length.
    edges=[]
    spaces=set()
    count=0
    for word in words:
        spaces.add(len(edges))
        for sign in SPLIT.findall(word):
            i=len(edges)
            if sign=='?':
                edges.append([('i',i+3,(count,0)),('i',i+1,None)])
                edges.append([('i',i+3,(count,1)),('i',i+2,None)])
                edges.append([('i',i+3,(count,2))])
                count+=1
            else:
                edges.append([(sign,i+1,None)])
    return edges,spaces,count


def transitions(words,table,d):
    edges,spaces,n=lattice(words)
    arcs=[[] for _ in edges]
    for i,options in enumerate(edges):
        for x,j,tag in options:
            arcs[i].append((j,None,None,tag))
        states=[((),i,None)]
        for size in range(3):
            new=[]
            for piece,j,tag in states:
                if j==len(edges):
                    continue
                for x,k,t in edges[j]:
                    assert tag is None or t is None
                    w=piece+(x,)
                    for p in table.get(w,()):
                        arcs[i].append((k,p,(p+d)%4,tag or t))
                    new.append((w,k,tag or t))
            states=new
    return arcs,spaces,n


def scores(words,table,d):
    arcs,spaces,n=transitions(words,table,d)
    f=[[INF]*4 for _ in arcs]+[[INF]*4]
    f[0]=[0]*4
    for i,row in enumerate(arcs):
        low=min(f[i])
        if i in spaces:
            f[i]=[low]*4
        for j,p,q,t in row:
            if p is None:
                f[j]=[min(v,low+1) for v in f[j]]
            else:
                f[j][q]=min(f[j][q],f[i][p])
    b=[[INF]*4 for _ in arcs]+[[0]*4]
    result=[[INF]*3 for _ in range(n)]
    for i in range(len(arcs)-1,-1,-1):
        for j,p,q,t in arcs[i]:
            if p is None:
                v=min(b[j])+1
                b[i]=[min(x,v) for x in b[i]]
                total=min(f[i])+v
            else:
                b[i][p]=min(b[i][p],b[j][q])
                total=f[i][p]+b[j][q]
            if t is not None:
                ix,k=t
                result[ix][k]=min(result[ix][k],total)
        if i in spaces:
            b[i]=[min(b[i])]*4
    assert min(f[-1])==min(b[0]) and all(min(row)==min(f[-1]) for row in result)
    return result


@lru_cache(None)
def options(key,kind):
    table=defaultdict(list)
    for p,row in enumerate(menu(key,kind)):
        for w in row:
            table[w].append(p)
    return table


@lru_cache(None)
def isolated(w,key,kind):
    return scores([w],options(key,kind),key[3])[0]


@lru_cache(None)
def literal(w):
    answers=[]
    for k in (1,2,3):
        txt=w.replace('?','i'*k)
        if any(list(lookup(txt,p)) for p in range(1,5)):
            answers.append(str(k))
    return ''.join(answers) or '-'


def targets(words):
    for i,word in enumerate(words):
        found=TARGET.findall(word)
        if found:
            assert len(found)==1 and len(found[0]) in (1,2,3)
            yield i,len(found[0])


def pick(row):
    return ''.join(str(i+1) for i,x in enumerate(row) if x==min(row))


def run(out):
    rows=[]
    fits={(f,kind):key for f,kind,key in refits(out)}
    for src in ('zl','it'):
        for loc,fold,words in corpus(src):
            sites=list(targets(words))
            if not sites:
                continue
            hidden=list(map(mask,words))
            models={'short':(fits[1-fold,'short'],'short'),'relax':(fits[1-fold,'relax'],'relax'),
                    'old':(('pair','follow',2,-1,175),'relax')}
            line={m:scores(hidden,options(key,kind),key[3]) for m,(key,kind) in models.items()}
            for j,(i,k) in enumerate(sites):
                w=hidden[i]
                row=dict(src=src,fold=fold,loc=loc,pos=i+1,word=w,k=k,look=literal(w))
                for m,(key,kind) in models.items():
                    a=isolated(w,key,kind)
                    b=line[m][j]
                    row.update({m+'_word':pick(a),m+'_line':pick(b),
                                m+'_cost':'/'.join(map(str,b)),m+'_isolated':'/'.join(map(str,a))})
                rows.append(row)
        print(src,sum(r['src']==src for r in rows),flush=True)
    save(out/'sites.tsv',rows)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=HERE)
    run(p.parse_args().out)
