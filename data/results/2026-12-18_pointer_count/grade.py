"""Score exact calls, abstentions, and paired comparisons on the same tokens."""
from collections import Counter,defaultdict
import csv
from train import HERE,Path,save,argparse

MODELS=['look','short_word','short_line','relax_word','relax_line','old_word','old_line']


def sites(out):
    with (out/'sites.tsv').open() as f:
        return list(csv.DictReader(f,delimiter='\t'))


def run(out):
    rows=sites(out)
    ref={(r['loc'],r['pos'],r['word']):r['k'] for r in rows if r['src']=='it'}
    for r in rows:
        k=ref.get((r['loc'],r['pos'],r['word']))
        r['compare']='missing' if k is None else 'agree' if k==r['k'] else 'differ'
        r['pair']=r['word']=='qoka?n'
    result=[]
    contexts=[]
    held=[]
    for src in ('zl','it'):
        for fold in ('0','1'):
            training=[r for r in rows if r['src']==src and r['fold']!=fold]
            test=[r for r in rows if r['src']==src and r['fold']==fold]
            base=Counter(r['k'] for r in training)
            dist=defaultdict(Counter)
            for r in training:
                dist[r['word']][r['k']]+=1
            for r in test:
                c=dist[r['word']]
                r['baseline']=max('123',key=lambda k:(c[k],base[k]))
                r['seen']=bool(c)
                held.append({k:r[k] for k in ('src','fold','loc','pos','word','k','compare','baseline','seen')})
            scopes={'all':test,'pair':[r for r in test if r['pair']],
                    'others':[r for r in test if not r['pair']],
                    'unseen':[r for r in test if not r['seen']]}
            if src=='zl':
                scopes['agree']=[r for r in test if r['compare']=='agree']
            for name,group in scopes.items():
                for model in MODELS:
                    called=[r for r in group if r[model] in ('1','2','3')]
                    changed=[r for r in called if r[model]!=r['baseline']]
                    isolated=model.replace('_line','_word')
                    resolved=[r for r in called if len(r[isolated])>1]
                    rec=dict(src=src,test=fold,scope=name,model=model,n=len(group),
                        all_two=sum(r['k']=='2' for r in group),
                        all_base=sum(r['k']==r['baseline'] for r in group),
                        failed=sum(r[model]=='-' for r in group),
                        ties=sum(len(r[model])>1 for r in group),called=len(called),
                        correct=sum(r[model]==r['k'] for r in called),
                        twos=sum(r['k']=='2' for r in called),
                        baseline=sum(r['baseline']==r['k'] for r in called),
                        changed=len(changed),wins=sum(r[model]==r['k'] for r in changed),
                        losses=sum(r['baseline']==r['k'] for r in changed),
                        resolved=len(resolved),right=sum(r[model]==r['k'] for r in resolved))
                    assert rec['failed']+rec['ties']+rec['called']==rec['n']
                    result.append(rec)
                    if name=='all' and fold=='0':
                        print(*rec.values())
            for w,n in Counter(r['word'] for r in test).most_common():
                group=[r for r in test if r['word']==w]
                counts=Counter(r['k'] for r in group)
                item=dict(src=src,test=fold,word=w,n=n,one=counts['1'],two=counts['2'],three=counts['3'],
                          baseline=group[0]['baseline'])
                for model in MODELS:
                    calls=Counter(r[model] for r in group)
                    item[model]=' '.join(f'{a}x{b}' for a,b in sorted(calls.items()))
                contexts.append(item)
    calls=[]
    for src in ('zl','it'):
        for answer in ('1','2','3','12','-'):
            c=Counter(r['k'] for r in rows if r['src']==src and r['look']==answer)
            calls.append(dict(src=src,prediction=answer,total=c.total(),one=c['1'],two=c['2'],three=c['3']))
        assert sum(r['total'] for r in calls if r['src']==src)==sum(r['src']==src for r in rows)
    save(out/'calls.tsv',calls)
    save(out/'grades.tsv',result)
    save(out/'contexts.tsv',contexts)
    save(out/'baseline.tsv',held)
    print('ZL vs IT',Counter(r['compare'] for r in rows if r['src']=='zl'))


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=HERE)
    run(p.parse_args().out)
