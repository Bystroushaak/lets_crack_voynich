"""Audit the selected f40r.5 example and count all distinct orders by dynamic programming."""
from functools import lru_cache
from collections import Counter
import math
from replay import HERE,Path,argparse,save,pr,corpus,picks,RULES,name,routes,replay,next_arm
from handoff import paths,result
from box import sources


def orders(ws,rule,mode):
    assert not any(w.endswith(('q','qo')) for w in ws)
    types=sorted(set(ws))
    inventory=tuple(ws.count(w) for w in types)
    @lru_cache(None)
    def visit(left,state):
        i=len(ws)-sum(left)
        if i==len(ws):
            return (int(not any(state)),int(sum(state)==1),int(sum(state)>1))
        totals=[0,0,0]
        for j,w in enumerate(types):
            if not left[j]:
                continue
            if mode=='heads' and pr.split(w)[0]!=pr.split(ws[i])[0]:
                continue
            dest=[0]*4
            for p,xs,q in paths(w):
                count=1 if i==0 else sum(n for k,n in enumerate(state) if next_arm(rule,k,xs[0])==p)
                dest[q]=min(2,dest[q]+count)
            sub=visit(left[:j]+(left[j]-1,)+left[j+1:],tuple(dest))
            for k,v in enumerate(sub):
                totals[k]+=v
        return tuple(totals)
    answer=visit(inventory,(0,0,0,0))
    counts=Counter(pr.split(w)[0] if mode=='heads' else '*' for w in ws)
    assert sum(answer)==math.prod(math.factorial(n) for n in counts.values())//math.prod(math.factorial(n) for n in inventory)
    return answer


def run(out):
    def line(src):
        return tuple(next(w for loc,f,w in corpus(src) if loc=='f40r.5'))
    ws=line('it')
    zl=line('zl')
    reviewed=next(l for l in sources.lines('remotefox',kind='P') if l[0].locus=='f40r.5')
    print('ZL',*zl)
    print('IT',*ws)
    print('REVA',*(w.canonical() for w in reviewed))
    assert tuple(w.canonical() for w in reviewed)==ws
    assert ws[:-1]==zl[:-1] and ws[-1]=='dam' and zl[-1]=='dag'
    rid=picks(out)[-1]
    rule=RULES[rid]
    assert not list(routes(zl,rule))
    route,=routes(ws,rule)
    assert replay(route,rule)==ws
    print('slots',sum(len(xs) for p,xs,q in route))
    trace=[]
    for i,(p,xs,q) in enumerate(route):
        carry=(route[i-1][2]+rule[0])%4 if i else p
        item=dict(word=ws[i],start=p+1,slots=' '.join(map(str,xs)),pieces=' '.join(pr.UP.write(p+1,xs)),
                  final=(q+1)%4+1,changed=int(carry!=p))
        trace.append(item)
        print(*item.values())
    save(out/'trace.tsv',trace)
    rows=[]
    for n in (10,11):
        yes,single=result(ws[:n])
        print(n,'accepting and unique rules',yes.bit_count(),single.bit_count())
        for part in ((),rule[1][:1],rule[1][1:],rule[1]):
            r=(rule[0],part)
            print(n,name(r),'paths',len(list(routes(ws[:n],r))))
        for mode in ('all','heads'):
            no,one,many=orders(ws[:n],rule,mode)
            row=dict(words=n,mode=mode,orders=no+one+many,unique=one,multiple=many)
            print(*row.values())
            rows.append(row)
    save(out/'orders.tsv',rows)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,default=HERE)
    run(parser.parse_args().out)
