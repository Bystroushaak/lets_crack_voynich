"""Check the outside decisions from the signs. Vary start, phase and right edge."""
from delay import options, sample, load, save, prepare, demo, Counter
from transfer import number
from marks import CASES
from three_marks import read


def run(out):
    docs = {src:sample(src) for src in ('zl','it')}
    for loc,a,b in CASES:
        assert [read(s.split())[0] for s in (a,b)]==[1,0]
    ledger = []
    for r in load(out/'decisions.tsv'):
        src,loc = r['src'],r['loc']
        words = docs[src][loc]
        i = int(r['pair'])-1
        tail = tuple(r['tail'].split())
        a,b = (tuple(r[k].split())+tail for k in ('old','new'))
        assert a==words[i:i+len(a)]
        for t in (a,b):
            for j in range(2,len(t)+1):
                assert read(t[:j])[0]==number(t[:j])
        def result(x,y,v=0):
            left,right = read(x,v)[0],read(y,v)[0]
            return 'both' if left and right else 'recorded' if left else 'shifted' if right else 'neither'
        assert result(a,b)==r['result']
        phases = [result(a,b,v) for v in range(17)]
        sign = prepare(a[-1:])[0]
        joined = result(a[:-2]+(a[-2]+a[-1],),b[:-2]+(b[-2]+b[-1],))
        def mask(t):
            return sum(read(t[:-1]+(''.join(sign[:-1])+w,))[0]>0 for w in inventory)
        inventory = sorted({s for arm in demo.TABLE for w in arm for s in prepare((w,))[0]})
        rec = dict(src=src,loc=loc,pair=i+1,old=' '.join(a),new=' '.join(b),shared=r['common'],
                   result=r['result'],agreed=r['agreed'],joined=joined,
                   earlier=result(words[i-1:i]+a,words[i-1:i]+b) if i else '-',
                   from_start=result(words[:i]+a,words[:i]+b),
                   letters_old=mask(a),letters_new=mask(b),
                   **{k:' '.join(str(v) for v,e in enumerate(phases) if e==k) or '-'
                      for k in ('recorded','shifted','both','neither')})
        ledger.append(rec)
        if int(r['common']) and src=='zl':
            print(loc,rec['old'],r['result'],rec['earlier'],rec['joined'],rec['recorded'],rec['shifted'])
    save(out/'stress.tsv',ledger)
    for src in docs:
        cases = [r for r in ledger if int(r['shared']) and r['src']==src]
        for k in ('recorded','shifted'):
            d = [r for r in cases if r['result']==k]
            print(src,k,len(d),'lines',len(set(r['loc'] for r in d)),
                  'agreed',sum(int(r['agreed']) for r in d),'from start',Counter(r['from_start'] for r in d))


if __name__=='__main__':
    run(options())
