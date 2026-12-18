"""Compare all eligible starts at fixed horizons with other blocks on the same line."""
from delay import load,sample,options,save,examine,Counter,safe


def run(out):
    docs = {src:sample(src) for src in ('zl','it')}
    counts = {}
    for r in load(out/'sites.tsv'):
        if r['reserved']=='1':
            continue
        src,k,loc = r['src'],int(r['rule']),r['loc']
        words = docs[src][loc]
        first,i = int(r['start'])-1,int(r['pair'])-1
        a,b = tuple(r['old'].split()),tuple(r['new'].split())
        for size in (1,2,3):
            end=i+2+size
            if end>len(words) or not all(map(safe,words[i+2:end])):
                continue
            blocks = [words[j:j+size] for j in range(len(words)-size+1)
                      if (j+size<=first or j>=i+2) and all(map(safe,words[j:j+size]))]
            def score(ws):
                result,n,shared,_,_ = examine(a,b,ws,k)
                return result if n==size else 'earlier'
            observed = score(words[i+2:end])
            dist = Counter(map(score,blocks))
            for mode in ('all','pair') if i==first else ('all',):
                rec = counts.setdefault((src,k,mode,size),Counter())
                rec['cases'] += 1
                rec['variable'] += len(dist)>1
                for target in ('recorded','shifted'):
                    rec[target] += observed==target
                    rec['mean_'+target] += dist[target]/len(blocks)
    data = []
    for (src,k,policy,size),d in sorted(counts.items()):
        rec = dict(src=src,rule=k,policy=policy,horizon=size,**{a:round(b,4) for a,b in d.items()})
        data.append(rec)
        print(*rec.values())
    save(out/'matched.tsv',data)


if __name__ == '__main__':
    run(options())
