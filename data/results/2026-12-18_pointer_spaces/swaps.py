"""Move one input across a space and change only that input. Check every next slot."""
from space import HERE, Path, Counter, demo, save, argparse

SLOTS = range(1, 18)


def run(out):
    rows = []
    for p in range(1, 5):
        for x in SLOTS:
            for y in SLOTS:
                if x == y:
                    continue
                valid = []
                for z in SLOTS:
                    # Slot 2 supplies a common prefix ending on p. It never uses q.
                    a = demo.write(p, [[2, x], [z]])
                    b = demo.write(p, [[2], [y, z]])
                    if a[0][1][2] == b[1][0][2] and a[1][0] == b[1][1]:
                        assert demo.text(a).replace(' ', '') == demo.text(b).replace(' ', '')
                        valid.append(z)
                        piece = a[0][1][2]
                        assert [3, 1] not in [a[0][1][:2], b[1][0][:2]]
                if valid:
                    rows.append(dict(previous=p, piece=piece, before_slot=x, after_slot=y,
                                     next_slots=' '.join(map(str, valid))))
    save(out / 'swaps.tsv', rows)
    print('Swaps by number of possible next slots',
          dict(sorted(Counter(len(r['next_slots'].split()) for r in rows).items())))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, default=HERE)
    run(parser.parse_args().out)
