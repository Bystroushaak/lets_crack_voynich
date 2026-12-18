"""Cross-check every two-space placement with the original I588 reader."""
from itertools import combinations
from space import HERE, Path, Counter, prepare, split, paths, demo, csv, argparse


def run(out):
    n = legal = checked = 0
    with (out / 'triples.tsv').open() as f:
        for row in csv.DictReader(f, delimiter='\t'):
            if row['given'] != 'words':
                continue
            n += 1
            text, _ = prepare(row['text'].split())
            found = Counter(b for _, _, b in paths(text, 2) if len(b) == 2)
            assert len(found) == int(row['layouts'])
            assert found.total() == int(row['paths'])
            for b in combinations(range(1, len(text)), 2):
                count, _ = demo.read(split(text, b))
                assert count == found[b], (row, b, count, found[b])
                checked += 1
                legal += bool(count)
    assert n == 832
    print(n, 'triples,', checked, 'two-space placements,', legal, 'readable. All path counts agree.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, default=HERE)
    run(parser.parse_args().out)
