"""Require the two continuations on f108v.38 and .40 without either of the later fragments."""

import numpy as np
from near import bind
from near import Local
from common import write
from common import output
from near import witnesses
from near_tail import plant
from near_tail import details
from collections import Counter
from patterns import references

CAPS = (121, 242, 484)


def literal(data, length, arcs, queries):
    """Trace explicit units until the first deviation, with independent equality and difference checks."""
    word = "qokeedy" if length == 7 else "qokEdy"
    known = {}
    banned = set()
    for pos, first, text in queries:
        w = first
        rest = word[length + 1 - w :]
        if not text.startswith(word[: length + 1 - w]):
            return False
        tail = text[length + 1 - w :]
        k = 0
        while tail:
            if pos >= len(data):
                return False
            if rest:
                step = rest[0]
                rest = rest[1:]
                after = w
            else:
                after = arcs[w]
                step = word[: length + 1 - after]
                rest = word[len(step) :]
            p = (w, k)
            if not tail.startswith(step):
                if tail[0] == step[0]:
                    return False
                banned.add((p, data[pos]))
                break
            c = data[pos]
            if known.setdefault(p, c) != c:
                return False
            pos += 1
            tail = tail[len(step) :]
            k = k + 1 if k < w - 1 else 0
            w = after
        else:
            return False
    initial = [v for (k, i), v in known.items() if not i]
    return len(set(initial)) == len(initial) and all(known.get(p) != c for p, c in banned)


def texts(length):
    w = "qokeedy" if length == 7 else "qokEdy"
    c = "qokeey" if length == 7 else "qokEy"
    return w + w + "c", w * 3 + "qot", w + "qokedy", c


def direct(data, length, arcs, first, head, x, t, a, b, c):
    one, two, three, four = texts(length)
    return literal(data, length, arcs, [(x, first, one), (t, head, two), (*a, three), (*b, four), (*c, four)])


def steps_after(text, state, ends, gaps, ext, i, arcs):
    for start in range(ends[i] + 2, ends[i] + gaps[i] + 2):
        for k, pat in zip(arcs, ext[i]):
            piece = bind(text, start, pat, *state)
            if piece:
                yield (start, k), start + pat[1], piece


def test(site, length, distinct, mode, name):
    text = site.text
    counts = Counter()
    records = []
    for x, t, first, path, arcs in witnesses(site, length, CAPS[-1], distinct):
        _, tests, gaps, ext = details(length, tuple(arcs.values()))
        p, r = tests[0][first], tests[1][path[0]]
        hits = bind(text, t, r, {}, ())
        state = bind(text, x, p, *hits)
        assert state
        diff = t - x
        adjusted = diff + 14 - p[1] - 1
        left = False
        kept = False
        two_ends = (x + p[1], t + r[1])
        for a, u, part in steps_after(text, state, two_ends, gaps, ext, 0, arcs):
            left = True
            for b, j, candidate in steps_after(text, part, two_ends, gaps, ext, 1, arcs):
                for last, pat in zip(arcs, ext[1]):
                    final = bind(text, j + 2, pat, *candidate)
                    if final:
                        c = (j + 2, last)
                        assert direct(text, length, arcs, first, path[0], x, t, a, b, c)
                        records.append(
                            {
                                "book": name,
                                "mode": mode,
                                "length": length,
                                "distinct": distinct,
                                "x": x,
                                "t": t,
                                "delta": diff,
                                "adjusted": adjusted,
                                "first": first,
                                "head": path[0],
                                "arcs": "".join(map(str, arcs.values())),
                                "a": a[0],
                                "i": a[1],
                                "b": b[0],
                                "j": b[1],
                                "c": c[0],
                                "k": c[1],
                            }
                        )
                        kept = True
                        break
                if kept:
                    break
            if kept:
                break
        for d in CAPS:
            if diff <= d:
                counts[d, "leftpair"] += 1
                counts[d, "left"] += int(left)
                counts[d, "both"] += int(kept)
                counts[d, "tight"] += int(kept and adjusted <= d)
    rows = [
        dict(
            book=name,
            mode=mode,
            length=length,
            distinct=distinct,
            limit=d,
            **{k: counts[d, k] for k in ("leftpair", "left", "both", "tight")},
        )
        for d in CAPS
    ]
    return rows, records


def checks():
    for length in (7, 6):
        data = plant(length)
        rows, records = test(Local(data), length, 3, "planted", "toy")
        assert rows[0]["tight"] and records
        for record in records:
            arcs = dict(zip(range(length, length - 3, -1), map(int, record["arcs"])))
            q = direct(
                data,
                length,
                arcs,
                record["first"],
                record["head"],
                record["x"],
                record["t"],
                *((record[i], record[j]) for i, j in zip("abc", "ijk")),
            )
            assert q
    print("both planted bridges passed the literal reader", flush=True)


def run(directory):
    checks()
    rng = np.random.default_rng(108384052)
    records, panels = [], []
    for i, (name, seq) in enumerate(references(), 1):
        perm = rng.permutation(np.frombuffer(seq, dtype=np.uint8)).tobytes()
        for mode, raw in (("source", seq), ("shuffled", perm)):
            site = Local(raw)
            for length in (7, 6):
                for n in (3, 2, 1):
                    rows, hits = test(site, length, n, mode, name)
                    panels.extend(rows)
                    records.extend(hits)
        if i % 5 == 0:
            print("books", i, "hits", len(records), flush=True)
    write(directory / "duet.tsv", panels)
    if records:
        write(directory / "duet_examples.tsv", records)


if __name__ == "__main__":
    run(output(__doc__))
