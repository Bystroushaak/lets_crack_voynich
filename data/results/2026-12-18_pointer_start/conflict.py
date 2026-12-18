"""Find the exact constraint on the 3/10 entry. Try a phase-specific override."""
from priority import (ALL, MASK, FIXED, target, save, options, product, np, TABLE,
                      BASE, LOCAL, MAPS, CASES, readings, outside, sample, folio, paths)
from baseline import load, Counter
from direct_reader import pr, alternatives


def masks(ws,initial=0):
    once = multiple = 0
    for route in product(*readings(ws)):
        live,v = ALL,initial
        for (_,xs,q),(p,ys,_) in zip(route,route[1:]):
            v = (v+xs[-1]-xs[0])%17
            arm = target((q+1)%4+1,v,FIXED)
            if ys[0] in (10,13):
                live &= MASK[arm-1 if ys[0]==10 else arm+3,p+1]
            elif arm!=p+1:
                live = 0
                break
        multiple |= once & live
        once |= live
    return once,once&~multiple


def phased(words,initial=0):
    # A set bit means the corresponding phase is the only one at which
    # input 10 can keep pointer 3. No change anywhere else.
    seen = multiple = 0
    for route in product(*readings(words)):
        live,v = (1<<17)-1,initial
        for (_,xs,q),(p,ys,_) in zip(route,route[1:]):
            v = (v+xs[-1]-xs[0])%17
            arm = target((q+1)%4+1,v,FIXED)
            if arm==3 and ys[0]==10:
                live &= (1<<v) if p==2 else ~(1<<v) if p==0 else 0
            elif p+1!=(1 if ys[0] in (10,13) else arm):
                live = 0
                break
        multiple |= seen & live
        seen |= live
    return seen,seen&~multiple


def positions(bits):
    return ' '.join(str(i) for i in range(17) if bits>>i&1) or '-'


def run(out):
    fixed = ALL
    changes = (1<<17)-1
    data = []
    for loc,old,new in CASES:
        good = masks(tuple(old.split()))[1] & ~masks(tuple(new.split()))[0]
        specific = phased(tuple(old.split()))[1] & ~phased(tuple(new.split()))[0]
        fixed &= good
        changes &= specific
        rec = dict(loc=loc,passing=good.bit_count(),cumulative=fixed.bit_count(),
                   permits3to3=(good&MASK[2,3]).bit_count(),single_phases=positions(specific))
        data.append(rec)
        print(rec)
    print('joint outcomes of pointer 3 with slot 10',[(i,(fixed&MASK[2,i]).bit_count()) for i in range(1,5)])
    save(out/'constraints.tsv',data)
    ledger = []
    for r in load(out/'windows.tsv'):
        if r['src']!='zl' or r['kind']!='target' or r['blocked']!='1':
            continue
        ws = (r['before'],)+tuple(r['text'].split())
        for v in range(17):
            mask = masks(ws,v)[0]
            specific = phased(ws,v)[0]
            ledger.append(dict(loc=r['loc'],initial=v,any_map=mask.bit_count(),
                with_examples=(mask&fixed).bit_count(),local=(mask>>MAPS.index(LOCAL))&1,
                phases=positions(specific&changes)))
            if mask or specific:
                print(ledger[-1])
    save(out/'bridges.tsv',ledger)
    print('single changes retaining four examples',positions(changes))


if __name__=='__main__':
    run(options())
