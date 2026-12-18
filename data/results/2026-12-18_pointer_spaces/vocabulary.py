"""Use only words on odd folios to screen the one-sign shifts on even folios."""
from space import HERE, Path, Counter, csv, re, argparse, save
from box import sources


def number(page):
    return int(re.match(r'f(\d+)', page)[1])


def run(out):
    with (out / 'triples.tsv').open() as f:
        sites = [r for r in csv.DictReader(f, delimiter='\t') if r['given'] == 'words']
    with (out / 'collisions.tsv').open() as f:
        shifts = list(csv.DictReader(f, delimiter='\t'))
    rows = []
    for src in ('zl', 'it'):
        vocab = Counter(w.written for line in sources.lines(src, kind='P')
                        if line and line[0].page not in ('f57v', 'fRos') and number(line[0].page) % 2 for w in line)
        def support(text):
            return min(vocab[w] for w in text.split())
        for r in sites:
            if r['src'] == src:
                assert number(r['loc']) % 2 == 0
        for r in shifts:
            if r['src'] == src:
                rows.append(dict(src=src, loc=r['loc'], pos=r['pos'], old=r['old'], new=r['new'],
                                 old_min=support(r['old']), new_min=support(r['new'])))
        for threshold in (1, 5, 10):
            base = [r for r in sites if r['src'] == src and support(r['text']) >= threshold]
            keep = [r for r in rows if r['src'] == src and min(r['old_min'], r['new_min']) >= threshold]
            print(src, 'minimum', threshold, 'eligible', len(base), 'ambiguous',
                  len({(r['loc'], r['pos']) for r in keep}), 'lines', len({r['loc'] for r in keep}))
    save(out / 'vocabulary.tsv', rows)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, default=HERE)
    run(parser.parse_args().out)
