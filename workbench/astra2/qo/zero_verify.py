"""
Read the manuscript again and reproduce the nine shifts by an independent vector enumeration.
"""

import numpy as np
from common import folio
from common import write
from common import output
from common import samples
from common import capacity
from itertools import product
from collections import Counter
from bodies_next import read_tsv

ALPHABET = ("o", "k", "e", "y", "d", "t", "ch", "l", "sh", "a", "r", "aiin", "s", "m")
DEMO = (
    ("f108v", 16, 7, 10, "qotal sholkeedy chedy"),
    ("f79r", 16, 3, 7, "qoly kshedy otal sheey"),
    ("f58v", 27, 7, 9, "qoekaly odaiin"),
    ("f51r", 9, 4, 6, "qchodal dal"),
)
EXCLUDE = {p for p, *_ in DEMO}


def parse(text):
    """Read the plain sequence of ordinary units after q, from its far end."""
    out = []
    while text:
        for unit in ALPHABET:
            if text.endswith(unit):
                out.append(unit)
                text = text[: -len(unit)]
                break
        else:
            return None
    return tuple(reversed(out))


def fresh():
    book = next(data for name, data in samples() if name == "agreement")
    for line in capacity.runs(book):
        text = "".join(row["word"] for row in line)
        span = [(row["position"], n) for row in line for n in range(len(row["word"]))]
        index = 0
        while True:
            start = text.find("q", index)
            if start == -1:
                break
            finish = text.find("q", start + 1)
            if finish == -1:
                break
            index = finish
            ink = text[start:finish]
            body = parse(ink[1:])
            if body is not None:
                yield (line[0]["locus"], *span[start], *span[finish], ink)


def variants(text):
    body = parse(text[1:])
    assert body is not None
    out = []
    for cut in ("q", "qo", "qok", "qokar"):
        if text.startswith(cut):
            seq = body[len(cut) - 1 :]
            assert cut + "".join(seq) == text
            out.append((cut, seq))
    return out


def panels(folder):
    fresh_rows = list(fresh())
    saved = [
        (r["line"], int(r["start"]), int(r["offset"]), int(r["stop"]), int(r["end_offset"]), r["raw"])
        for r in read_tsv(folder / "zero_intervals.tsv")
        if r["core"] == "1"
    ]
    assert fresh_rows == saved
    for page, i, start, stop, words in DEMO:
        row = f"{page}.{i}"
        assert (row, start, 0, stop, 0, words.replace(" ", "")) in saved
        for reading in ("remotefox", "zl", "it"):
            words_here = folio(page, reading)[row][start - 1 : stop]
            assert all(not w.uncertain and len(w.variants) == 1 for w in words_here)
            assert [w.written for w in words_here[:-1]] == words.split()
            assert words_here[-1].written.startswith("q")
    return sorted({v[-1] for v in fresh_rows if v[0].split(".")[0] not in EXCLUDE})


def project(text, known):
    segments = []
    for _, path in variants(text):
        n = next((j for j, c in enumerate(path) if c not in known), len(path))
        if n == 0:
            return ()
        segments.append(tuple(known.index(c) for c in path[:n]))
    return tuple(segments)


def enumerate_columns(words):
    assert "qooeeeodyoteey" in words
    frontier = np.array([[1]], dtype=np.int16)
    levels = []
    for depth in range(1, 11):
        alphabet = ALPHABET[:depth]
        if depth != 1:
            selectors = np.arange(17, dtype=np.int16)
            parent, child = np.where(~(frontier[:, :, None] == selectors).any(axis=1))
            frontier = np.column_stack((frontier[parent], selectors[child]))
        tested = len(frontier)
        checks = {project(x, alphabet) for x in words} - {()}
        for group in sorted(checks, key=lambda t: (len(t), -sum(map(len, t)), t)):
            viable = np.zeros(len(frontier), dtype=bool)
            for path in group:
                sums = np.cumsum(frontier[:, path], axis=1, dtype=np.int16)
                viable |= np.all((sums % 17) != 0, axis=1)
            frontier = frontier[viable]
            if not len(frontier):
                break
        best = " ".join(map(str, frontier[0])) if len(frontier) else ""
        levels.append(
            {
                "unit": alphabet[-1],
                "depth": depth,
                "forms": len(words),
                "tested": tested,
                "passed": len(frontier),
                "first": best,
            }
        )
        print(alphabet[-1], tested, len(frontier), best, flush=True)
    return levels


def physical(path, rule):
    """A second check using clockwise rotations and a stationary fingertip."""
    wheel = list(range(17))
    for j, c in enumerate(path):
        step = rule[c]
        finger = wheel.index(step)
        if finger == 0:
            return j + 1
        while wheel[finger]:
            wheel = wheel[1:] + wheel[:1]
    return None


def counterexample(rule):
    rows = []
    for i, (page, n, start, stop, phrase) in enumerate(DEMO):
        banned = set()
        for a in range(17):
            if a in rule.values():
                continue
            table = {**rule, "a": a}
            record = []
            for q, sequence in variants(phrase.replace(" ", "")):
                known = next((j for j, w in enumerate(sequence) if w not in table), len(sequence))
                seq = sequence[:known]
                sums = []
                count = 0
                for c in seq:
                    count += table[c]
                    sums.append(count)
                    if count % 17 == 0:
                        break
                fail = physical(seq, table)
                assert fail == (len(sums) if sums and sums[-1] % 17 == 0 else None)
                if fail is None:
                    break
                record.append(
                    {
                        "page": page,
                        "line": n,
                        "start": start,
                        "stop": stop,
                        "words": phrase,
                        "a": a,
                        "q": q,
                        "path": " ".join(seq[:fail]),
                        "last": seq[fail - 1],
                        "sums": " ".join(map(str, sums)),
                        "total": sums[-1],
                    }
                )
            else:
                banned.add(a)
                rows.extend(record)
        print(page, n, sorted(banned), flush=True)
        assert banned == ({2, 3, 5, 8}, {2, 9, 11, 15}, {16}, {2, 3})[i]
    assert set(rule.values()) | {r["a"] for r in rows if r["page"] != "f51r"} == set(range(17))
    return rows


def fit(rule):
    from common import WHEEL

    by_sign = {}
    for i in range(68):
        for r in (3, 4):
            spot = WHEEL.on_spoke(i)[r]
            if spot is not None:
                prefix = ""
                for g in spot.signs[spot.under :]:
                    prefix += g
                    by_sign.setdefault(prefix, set()).add(i % 17 + 1)
    results = []
    for h, k in product(range(1, 18), range(1, 17)):
        p = {c: 1 + (v * k + h - 1) % 17 for c, v in rule.items()}
        fail = [c for c, j in p.items() if j not in by_sign[c]]
        results.append(
            {
                "home": h,
                "scale": k,
                "hits": len(rule) - len(fail),
                "missing": " ".join(fail),
                "mapped": " ".join(c + str(j) for c, j in p.items()),
            }
        )
    print("Physical placements", Counter(r["hits"] for r in results), flush=True)
    return results


def run(folder):
    words = panels(folder)
    assert len(words) == 635
    values = enumerate_columns(words)
    assert [r["passed"] for r in values[:9]] == [1, 14, 85, 516, 1842, 3034, 1611, 38, 1]
    chosen = dict(zip(ALPHABET[:9], map(int, values[8]["first"].split()), strict=True))
    write(folder / "zero_nine.tsv", values)
    write(folder / "zero_last.tsv", counterexample(chosen))
    write(folder / "zero_shape.tsv", fit(chosen))


if __name__ == "__main__":
    run(output(__doc__))
