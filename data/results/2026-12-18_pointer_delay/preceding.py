"""Why do the successful delayed readings disappear one word earlier?"""
from delay import options, sample, load, save, Counter
from three_marks import read


def run(out):
    docs = {src:sample(src) for src in ('zl','it')}
    data = []
    for r in load(out/'stress.tsv'):
        if r['result']!='recorded' or int(r['shared'])==0:
            continue
        i = int(r['pair'])-1
        assert i>0
        src,loc = r['src'],r['loc']
        word = docs[src][loc][i-1]
        a,b = [tuple([word]+r[key].split()) for key in ('old','new')]
        isolated = read([word])[0]
        if word.endswith(('q','qo','qok')):
            raise ValueError('q at the right edge requires a contextual isolation check')
        keep = [v for v in range(17) if read(a,v)[0]]
        block = [v for v in keep if not read(b,v)[0]]
        x = dict(src=src,loc=loc,pair=i+1,recorded=r['old'],alternate=r['new'],before=word,
                 isolated=isolated,admits=' '.join(map(str,keep)) or '-',decides=' '.join(map(str,block)) or '-')
        data.append(x)
        print(*x.values())
    save(out/'preceding.tsv',data)


if __name__=='__main__':
    run(options())
