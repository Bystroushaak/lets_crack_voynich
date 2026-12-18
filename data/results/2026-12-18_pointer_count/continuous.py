"""Enumerate all open nearest-centre intervals using integer angular units."""
from collections import defaultdict, Counter
from train import HERE,Path,corpus,prepare,TARGET,costs,save,argparse,np
from box.wheel import angle_rings as angle
from gaps import NEAR,SIGNS,details
from scan import vocab,FAM
from masked import scores,targets,mask,pick


def centres(r):
    s=[v for item in angle.geo.wheel_items()[r] for v in item.signs]
    x=np.array([angle.middle(v) for v in s])
    assert np.max(abs(x*40-np.rint(x*40)))<1e-8
    return np.rint(x*40).astype(int)*2


UNIT=80
TURN=360*UNIT
S=centres(1)
B=centres(2).reshape(4,17)
assert len(S)==len(SIGNS)
assert sum((np.roll(S,-1)-S)%TURN)==TURN
# Clockwise boundary following each sign.
END=(S+((np.roll(S,-1)-S)%TURN)//2)%TURN
ORDER=END.argsort()


def shift(g,o):
    return B[:,4,None]-B[[(o+(p if g=='follow' else 0))%4 for p in range(4)]]


def rays(g,o,h):
    delta=shift(g,o)
    cell=(np.asarray(h)[:,None,None]+delta)%TURN
    return ORDER[np.searchsorted(END[ORDER],cell)%len(ORDER)]


def intervals(g,o):
    delta=shift(g,o)
    cuts=np.unique((END[:,None,None]-delta)%TURN)
    right=np.append(cuts[1:],cuts[0]+TURN)
    mid=(cuts+right)/2
    table=rays(g,o,mid)
    # Check one representative by measuring each distance directly.
    r=(mid[len(mid)//2]+delta)%TURN
    nearest=np.argmin(abs((r[:,:,None]-S+TURN//2)%TURN-TURN//2),axis=-1)
    assert np.array_equal(nearest,table[len(mid)//2])
    ids,_=vocab()
    good=(np.diff(np.sort(ids[table,2],axis=2),axis=2)>0).all(axis=(1,2))
    return len(cuts),list(zip(cuts[good],right[good],table[good]))


def limits(out):
    rows=[]
    for h in (173,174,175):
        delta=shift('follow',2)
        for p in range(4):
            for x,i in enumerate(NEAR[details(h,'follow',2,p)]):
                mid=(S[i]-delta[p,x])%TURN
                mid=h*8+(mid-h*8+TURN//2)%TURN-TURN//2
                left=mid-(S[i]-END[i-1])%TURN
                right=mid+(END[i]-S[i])%TURN
                rows.append(dict(h=h,p=p+1,x=x+1,index=i,sign=SIGNS[i],
                                 left=left/UNIT,right=right/UNIT))
        block=rows[-68:]
        print('contacts',h,max(r['left'] for r in block),min(r['right'] for r in block))
    save(out/'limits.tsv',rows)


def table_for(idx,kind):
    ids,words=vocab()
    table=defaultdict(list)
    for p,row in enumerate(ids[idx]):
        c=Counter(row.ravel())
        for choices in row:
            for j in choices:
                if c[j]==1:
                    table[words[j]].append(p)
                    if kind=='short':
                        break
    return table


def run(out):
    limits(out)
    systems=[]
    for g,o in FAM:
        n,good=intervals(g,o)
        print(g,o,n,len(good),flush=True)
        systems.extend((g,o,d,a,b,t) for a,b,t in good for d in (1,-1))
    records=[]
    rows=[]
    for loc,f,words in corpus('zl'):
        text,e=prepare(words)
        rows.append((loc,f,text,set(e)))
    has=np.array([any(TARGET.search(w) for w in words) for _,_,words in corpus('zl')])
    odd=np.array([f for l,f,t,e in rows])
    print('settings',len(systems))
    for kind in ('short','relax'):
        labels=defaultdict(lambda:np.full((4,len(systems)),255,dtype=np.uint8))
        for j,(g,o,d,a,b,idx) in enumerate(systems):
            for w,arms in table_for(idx,kind).items():
                for p in arms:
                    labels[w][p*d%4,j]=0
        values=costs(rows,labels,'word')
        for f in (1,0):
            for excluded in (True,False):
                kept=(odd==f)&(~has if excluded else True)
                totals=values[kept].sum(axis=0)
                for j in np.flatnonzero(totals==totals.min()):
                    g,o,d,a,b,idx=systems[j]
                    result=dict(kind=kind,train=f,excluded=int(excluded),g=g,offset=o,d=d,
                                left=a/UNIT,right=b/UNIT,escapes=int(totals[j]))
                    if excluded:
                        tab=table_for(idx,kind)
                        n=ok=two=0
                        for loc,fold,words in corpus('zl'):
                            if f==fold: continue
                            sites=list(targets(words))
                            if not sites: continue
                            val=scores(list(map(mask,words)),tab,d)
                            for (_,k),v in zip(sites,val):
                                call=pick(v)
                                if len(call)==1:
                                    n+=1
                                    ok+=int(call)==k
                                    two+=k==2
                        result.update(called=n,correct=ok,two=two)
                    else:
                        result.update(called='-',correct='-',two='-')
                    records.append(result)
                    print(*result.values(),flush=True)
    save(out/'continuous.tsv',records)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=HERE)
    run(p.parse_args().out)
