"""Check the two-address spelling rule against other spacings and permuted inner contacts."""

import csv
import itertools
import numpy as np
from two import Two
from common import folio
from common import write
from two import machines
from common import output
from two import EXTENSION
from length_fit import Paths
from length_fit import pairs
from length_fit import shuffled
from return_reader import decks
from return_reader import series

PREVIOUS = {"q": ("q", "qo"), "qo": ("length", "short")}


def trials(paths, block, delta, extra):
    """Use only the two legal homes, independently for each deal."""
    sums = paths.accumulate(block)
    roles = np.asarray([w.startswith(extra) for w in paths.bodies], dtype=int)
    keep = np.asarray([k % 2 == roles[k // 2] for k in paths.ids])
    offsets = roles[np.array(paths.ids) // 2] * delta
    position = paths.deck.symbols.index(extra)
    u = block[:, position]
    homes = (u[:, None] - delta * np.arange(2)) % 17
    homes = np.sort(homes + 17 * (homes % 2), axis=1)
    for h in homes.T:
        shift = (sums - h[:, None] * paths.ranks + offsets[paths.owner]) % 17
        ok = ~np.logical_or.reduceat((shift == 0) | (shift == delta % 17), paths.starts, axis=1)
        ok[:, paths.empty] = True
        legal = np.zeros((len(block), len(paths.bodies)), dtype=bool)
        legal[:, np.array(paths.ids)[keep] // 2] = ok[:, keep]
        accepted = legal[:, paths.left] & legal[:, paths.right]
        yield h, accepted


def choose(mark, rows, deals, distance):
    winners = np.full((5, len(deals)), -1, dtype=int)
    records = []
    for deck in decks().values():
        paths = Paths(deck, rows, extra=EXTENSION[mark])
        for delta in (distance, -distance):
            for start in range(0, len(deals), 80):
                block = deals[start : start + 80]
                for h, accepted in trials(paths, block, delta, EXTENSION[mark]):
                    train = accepted[:, paths.train].sum(axis=1)
                    held = accepted[:, ~paths.train].sum(axis=1)
                    part = winners[:, start : start + len(block)]
                    take = train > part[0]
                    part[0, take], part[1, take] = train[take], held[take]
                    part[2, take], part[3, take], part[4, take] = deck.number, h[take] + 1, delta
                    if start == 0:
                        records.append(
                            {
                                "mark": mark,
                                "delta": delta,
                                "key": deck.number,
                                "home": h[0] + 1,
                                "train": train[0],
                                "held": held[0],
                            }
                        )
    return winners, records


def permitted(machine, seq):
    text = machine.mark + machine.mark.join(seq) + machine.mark
    result = machine.decode(52, text)
    if result:
        last, plain = result
        assert machine.encode(52, plain) == (last, text)
    return bool(result)


def verify(candidates, chains, winner):
    actual = {(m.number, m.home + 1, m.other - m.start): m for m in machines(winner.mark) if m.allowed()}
    panels = {}
    for source in ("zl", "agreement", "it"):
        for split in (False, True):
            seqs = [a.bodies for a in chains if a.reading == source and a.held == split and len(a.bodies) >= 2]
            triples = [pair for seq in seqs for pair in itertools.pairwise(seq)]
            for tag, group in (("triples", triples), ("full", seqs)):
                panels[source, ("held" if split else "train"), tag] = group

    assert len(candidates) == len(actual) == 24
    for row in candidates:
        machine = actual.pop((row["key"], row["home"], row["delta"]))
        for (src, part, tag), seqs in panels.items():
            n = sum(permitted(machine, seq) for seq in seqs)
            if src == "zl" and tag == "triples":
                assert row[part] == n
            yield dict(
                **machine.info(),
                sample=src,
                part=part,
                panel=tag,
                ok=n,
                total=len(seqs),
                selected=int(machine == winner),
            )


def benchmarks(mark):
    a = folio("f66r", "remotefox")
    b = folio("f75r", "zl")
    runs = []
    for reading in ("zl", "it"):
        row = folio("f108v", reading)["f108v.40"][2:6]
        assert [w.written for w in row] == ["qokeedy"] * 3 + ["qotey"]
        assert all(w.before == " " and not w.uncertain for w in row)
        runs.append("".join(w.written for w in row))
    assert runs[0] == runs[1]
    examples = {
        "f66r.54": "".join(w.written for w in a["f66r.54"]),
        "f66r.54.1-4": "".join(w.written for w in a["f66r.54"][:4]),
        "f75r.13.4-7": "".join(w.written for w in b["f75r.13"][3:7]),
        "f75r.38.1-5": "".join(w.written for w in b["f75r.38"][:5]),
        "f108v.40.3-6": runs[0],
    }
    for m in machines(mark):
        if m.allowed():
            for locus, text in examples.items():
                assert text.startswith("qo")
                yield dict(**m.info(), site=locus, text=text, ok=int(m.decode(52, text) is not None))


def read_baseline(directory, mark):
    name, scan = PREVIOUS[mark]
    with (directory / f"{name}_draws.tsv").open() as handle:
        rows = [r for r in csv.DictReader(handle, delimiter="\t") if r["rule"] == scan]
    assert [int(r["draw"]) for r in rows] == list(range(1000))
    return np.array([int(r["held"]) for r in rows])


def run(directory):
    deals = shuffled()
    keys, reports, tests, draws, summary, demos = [], [], [], [], [], []
    for mark in EXTENSION:
        earlier = read_baseline(directory, mark)
        chains = list(series(mark))
        rows = [p for p in pairs(chains) if p.source == "zl"]
        demos.extend(benchmarks(mark))
        for d in (2, 1, 3, 4, 5, 6, 7, 8):
            winners, records = choose(mark, rows, deals if d == 2 else deals[:1], d)
            keys.extend(records)
            train, held, k, h, z = winners[:, 0]
            print(mark, z, k, h, train, held, flush=True)
            reports.append({"mark": mark, "distance": d, "delta": z, "key": k, "home": h, "train": train, "held": held})
            if d != 2:
                continue
            ends = (52, 54) if z == 2 else (54, 52)
            best = Two(int(k), int(h) - 1, *ends, mark)
            tests.extend(verify(records, chains, best))
            for j, (a, b, c, e, f) in enumerate(winners.T):
                draws.append(
                    {
                        "mark": mark,
                        "draw": j,
                        "train": a,
                        "held": b,
                        "key": c,
                        "home": e,
                        "delta": f,
                        "one_address": earlier[j],
                    }
                )
            for ref, v in (("absolute", winners[1]), ("always_qo", winners[1] - earlier)):
                summary.append(
                    dict(
                        **best.info(),
                        train=train,
                        held=held,
                        control=ref,
                        change=v[0],
                        median=np.median(v[1:]),
                        ge=(v[1:] >= v[0]).sum(),
                        deals=len(v) - 1,
                    )
                )
    write(directory / "two_candidates.tsv", keys)
    write(directory / "two_spacing.tsv", reports)
    write(directory / "two_examples.tsv", demos)
    write(directory / "two_checks.tsv", tests)
    write(directory / "two_draws.tsv", draws)
    write(directory / "two_summary.tsv", summary)


if __name__ == "__main__":
    run(output(__doc__))
