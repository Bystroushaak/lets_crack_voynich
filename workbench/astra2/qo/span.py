"""How far apart must the required occurrences be in the surviving reference texts?"""

import csv
import numpy as np
from common import write
from common import output
from common import latin17
from common import sources
from itertools import product
from fixed_blocks import Store
from fixed_blocks import prior
from fixed_blocks import sequence
from fixed_blocks import references


def best_span(data, counts):
    left = np.unique(np.concatenate(list(data.values())))
    right = left.copy()
    for key, positions in data.items():
        required = np.searchsorted(positions, left) + counts[key] - 1
        limit = int(np.searchsorted(required, len(positions)))
        left = left[:limit]
        right = np.maximum(right[:limit], positions[required[:limit]])

    span = right - left + 1
    best = span.argmin()
    return int(span[best]), int(left[best]), int(right[best])


def direct(data, counts):
    n = 1 + max(max(s) for s in data.values())
    return min(
        b - a + 1
        for a in range(n)
        for b in range(a, n)
        if all(sum(a <= p <= b for p in v) >= counts[k] for k, v in data.items())
    )


def check():
    rng = np.random.default_rng(10838)
    for _ in range(100):
        data = {k: np.flatnonzero(rng.random(19) < 0.6) for k in range(5)}
        counts = {k: rng.integers(1, len(v) + 1) for k, v in data.items()}
        assert best_span(data, counts)[0] == direct(data, counts)
    print("100 exhaustive short span checks passed", flush=True)


def positions(bitset, n):
    raw = bitset.to_bytes((n + 7) // 8, "little")
    return np.flatnonzero(np.unpackbits(np.frombuffer(raw, dtype=np.uint8), bitorder="little"))


def eligible(cache, x, y, needs):
    by_letter = {"A": cache.bits(2, x), "B": cache.bits(2, y)}
    for pat, n in needs:
        result = prior(by_letter[pat[0]], by_letter[pat[1:]], 2, 3)
        if result.bit_count() < n:
            return None
        by_letter[pat] = result
    return {pat: positions(by_letter[pat], cache.length) for pat, _ in needs}


def candidates(cache, counts):
    choices = (cache.candidates(2, 3, counts[m]) for m in ("AA", "BB"))
    needs = sorted(counts.items(), key=lambda p: (len(p[0]), -p[1], p[0]))
    for x, y in product(*choices):
        if x == y:
            continue
        data = eligible(cache, x, y, needs)
        if data is not None:
            yield sequence(2, x), sequence(2, y), data


def explain(cache, x, y, pattern, start):
    current = start
    chars = {"A": bytes(latin17.fold(x)), "B": bytes(latin17.fold(y))}
    gaps = []
    for steps in product(range(1, 4), repeat=len(pattern) - 1):
        p = current
        for letter, d in zip(pattern, (*steps, 0)):
            if not cache.data.startswith(chars[letter], p):
                break
            p += 2 + d
        if p == current + 2 * len(pattern) + sum(steps):
            gaps = list(steps)
            break

    assert gaps
    result = []
    p = start
    for letter, gap in zip(pattern, (*gaps, 0)):
        word = chars[letter]
        assert cache.data.startswith(word, p)
        result.append("".join(latin17.LETTERS17[j] for j in word))
        p += 2
        if gap:
            result.append("".join(latin17.LETTERS17[j].upper() for j in cache.data[p : p + gap]))
            p += gap
    return " ".join(result)


def detail(cache, counts, mode, book):
    for x, y, data in candidates(cache, counts):
        length, start, end = best_span(data, counts)
        diffs = [(int(f - s), int(s), int(f)) for s, f in product(data["BBB"], data["AABBA"])]
        diff, top, bottom = min(diffs, key=lambda item: abs(item[0]))
        ordered = min((d for d, s, f in diffs if d > 0), default="-")
        yield {
            "mode": mode,
            "book": book,
            "size": cache.length,
            "x": x,
            "y": y,
            "min_span": length,
            "start": start,
            "end": end,
            "distance": abs(diff),
            "ordered": ordered,
            "top": top,
            "bottom": bottom,
            "first": explain(cache, x, y, "BBB", top),
            "second": explain(cache, x, y, "AABBA", bottom),
        }


def run(directory):
    check()
    with (directory / "blocks_counts.tsv").open() as handle:
        counts = {
            r["pattern"]: int(r["n"])
            for r in csv.DictReader(handle, delimiter="\t")
            if r["sample"] == "agreement" and r["panel"] == "all"
        }
    with (directory / "blocks_details.tsv").open() as handle:
        selected = {
            (r["mode"], r["book"])
            for r in csv.DictReader(handle, delimiter="\t")
            if r["panel"] == "all"
            and r["gap"] == "3"
            and r["a"] == r["b"] == "2"
            and r["same"] == "0"
            and r["complete"] == "1"
        }

    rng = np.random.default_rng(77538)
    table = []
    for book, data in references():
        perm = rng.permutation(np.frombuffer(data, dtype=np.uint8)).tobytes()
        for mode, seq in (("source", data), ("shuffled", perm)):
            if (mode, book) in selected:
                table.extend(detail(Store(seq), counts, mode, book))
    assert {(r["mode"], r["book"]) for r in table} == selected
    write(directory / "spans.tsv", table)
    for mode in ("source", "shuffled"):
        values = [r for r in table if r["mode"] == mode]
        print(mode, len(values), min(v["min_span"] for v in values), min(v["distance"] for v in values), flush=True)

    for name in ("zl", "it"):
        text = sources.pages(name)
        side = sources.page("f75r", reading=name)
        all_text = sum(len(w.written) for w in text.words())
        page = sum(len(w.written) for line in side.lines() for w in line)
        between = sum(
            len(w.written) for line in side.lines() if 13 <= int(line[0].locus.split(".")[-1]) <= 38 for w in line
        )
        print(name, all_text, page, between)


if __name__ == "__main__":
    run(output(__doc__))
