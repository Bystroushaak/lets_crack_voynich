"""Necessary source counts for two arbitrary, fixed readings of eedy and edy."""

import re
import numpy as np
from common import write
from common import output
from common import latin17
from common import samples
from common import capacity
from itertools import product
from pairs_check import KNOWN
from collections import Counter
from patterns import references

PATTERN = re.compile(r"(?<!e)e{1,2}dy(?:qo[kt]e{1,2}dy)+")
SIZES = (1, 2, 3, 4)


def chain_rows(book, conservative):
    seen = set()
    for group in capacity.runs(book):
        if conservative and group[0]["page"] in KNOWN:
            continue
        line = group[0]["locus"]
        text = "".join(t["word"] for t in group)
        for hit in PATTERN.finditer(text):
            word = "".join("A" if len(k) == 2 else "B" for k in re.findall("e+", hit.group()))
            for i in range(len(word)):
                for j in range(i + 2, len(word) + 1):
                    pattern = word[i:j]
                    if conservative and (i + hit.start() == 0 or (line, pattern) in seen):
                        continue
                    seen.add((line, pattern))
                    yield {
                        "line": line,
                        "run": group[0]["position"],
                        "offset": hit.start() + 1,
                        "chain": word,
                        "start": i + 1,
                        "part": pattern,
                    }


def compressed(raw):
    return {"A" * k: sum(n for w, n in raw.items() if len(w) == k) for k in range(2, max(map(len, raw)) + 1)}


def sequence(w, k):
    result = ""
    for _ in range(w):
        k, v = divmod(int(k), 17)
        result = latin17.LETTERS17[v] + result
    return result


def pack(v):
    return int.from_bytes(np.packbits(v, bitorder="little"), "little")


class Store:
    def __init__(self, data):
        self.data = data
        self.length = len(data)
        self.index = {}
        self.diagonal = {}
        self.positions = {}
        seq = np.frombuffer(data, dtype=np.uint8)
        code = np.zeros(len(data), dtype=np.int32)
        for w in SIZES:
            code = 17 * code[: len(data) + 1 - w] + seq[w - 1 :]
            self.index[w] = code

    def repeats(self, w, gap):
        if (w, gap) in self.diagonal:
            return self.diagonal[w, gap]
        codes = self.index[w]
        ok = np.zeros(len(codes), dtype=bool)
        for j in range(1, gap + 1):
            d = w + j
            ok[:-d] |= codes[d:] == codes[:-d]
        counts = np.bincount(codes[ok], minlength=17**w)
        self.diagonal[w, gap] = counts
        return counts

    def candidates(self, w, gap, need):
        counts = self.repeats(w, gap)
        return sorted(map(int, np.flatnonzero(counts >= need)), key=lambda x: (-counts[x], x))

    def bits(self, w, code):
        if (w, code) not in self.positions:
            self.positions[w, code] = pack(self.index[w] == code)
        return self.positions[w, code]


def prior(first, after, width, gap):
    shifted = after >> (width + 1)
    result = shifted
    for _ in range(1, gap):
        shifted >>= 1
        result |= shifted
    return result & first


def count_blocks(a, b, one, two, needs, gap):
    have = {"A": one, "B": two}
    for pattern, n in needs:
        key = pattern[0]
        have[pattern] = prior(have[key], have[pattern[1:]], a if key == "A" else b, gap)
        if have[pattern].bit_count() < n:
            return len(pattern) - 1
    return len(needs[-1][0])


def search(store, a, b, demand, gap, collapse):
    if collapse:
        demand = compressed(demand)
    order = sorted(demand.items(), key=lambda z: (len(z[0]), -z[1], z[0]))
    xkeys = store.candidates(a, gap, demand["AA"])
    ykeys = store.candidates(b, gap, demand.get("BB", demand["AA"]))
    maximum = 0
    xcode = ycode = "-"
    for x in xkeys:
        for y in ([x] if collapse else ykeys):
            if a == b and x == y and not collapse:
                continue
            one = store.bits(a, x)
            two = store.bits(b, y)
            result = count_blocks(a, b, one, two, order, gap)
            if result > maximum:
                maximum = result
                xcode, ycode = sequence(a, x), sequence(b, y)
            if maximum == len(order[-1][0]):
                break
        if maximum == len(order[-1][0]):
            break

    return {
        "a": a,
        "b": b,
        "same": int(collapse),
        "possible_a": len(xkeys),
        "possible_b": len(ykeys),
        "stage": maximum,
        "x": xcode,
        "y": ycode,
        "complete": int(maximum == len(order[-1][0])),
    }


def direct(data, x, y, pattern, gap):
    words = {"A": x, "B": y}
    starts = []
    for i in range(len(data)):
        pos = {i}
        for c in pattern:
            k = words[c]
            pos = {v + len(k) + d for v in pos if data.startswith(k, v) for d in range(1, gap + 1)}
            if not pos:
                break
        if pos:
            starts.append(i)
    return sum(1 << p for p in starts)


def checks():
    rng = np.random.default_rng(535754)
    for i in range(70):
        a, b, gap = 1 + i % 4, 1 + (i // 3) % 4, 1 + (i // 2) % 3
        data = rng.integers(0, 1 + i % 4, 90, dtype=np.uint8).tobytes()
        words = {"A": data[:a], "B": data[-b:]}
        cache = Store(data)

        def code(w):
            z = 0
            for c in w:
                z = 17 * z + c
            return z

        positions = {c: cache.bits(len(w), code(w)) for c, w in words.items()}
        for p in ("AA", "BB", "AB", "BA", "BBA", "ABB", "ABBA", "AABBA"):
            c = p[0]
            positions[p] = prior(positions[c], positions[p[1:]], len(words[c]), gap)
            assert positions[p] == direct(data, words["A"], words["B"], p, gap)
        assert cache.repeats(a, gap)[code(words["A"])] == positions["AA"].bit_count()

    plant = "AABBA"
    gap = 2
    chars = {"A": b"\x00\x01\x02", "B": b"\x03\x04"}
    data = b"\x07\x08".join(chars[c] for c in plant)
    needs = Counter(plant[i:j] for i in range(len(plant)) for j in range(i + 2, len(plant) + 1))
    found = search(Store(data), 3, 2, needs, gap, False)
    assert found["complete"] == 1
    assert search(Store(data), 3, 2, needs, 1, False)["complete"] == 0
    print("560 literal patterns and a known variable-width plant passed", flush=True)


def run(directory):
    checks()
    locations, counts, records = [], [], []
    targets = {}
    for name, book in samples():
        for conservative in (False, True):
            panel = "other" if conservative else "all"
            rows = list(chain_rows(book, conservative))
            need = Counter(r["part"] for r in rows)
            locations.extend(dict(sample=name, panel=panel, **r) for r in rows)
            counts.extend({"sample": name, "panel": panel, "pattern": p, "n": v} for p, v in sorted(need.items()))
            if name == "agreement":
                targets[panel] = need

    write(directory / "blocks_sites.tsv", locations)
    write(directory / "blocks_counts.tsv", counts)
    rng = np.random.default_rng(77538)
    for j, (book, data) in enumerate(references(), 1):
        perm = rng.permutation(np.frombuffer(data, dtype=np.uint8)).tobytes()
        for mode, seq in (("source", data), ("shuffled", perm)):
            store = Store(seq)
            for gap, (panel, demand), a, b in product((2, 3), targets.items(), SIZES, SIZES):
                for same in ((False, True) if a == b else (False,)):
                    result = search(store, a, b, demand, gap, same)
                    records.append(dict(book=book, panel=panel, mode=mode, gap=gap, **result))
        if j % 10 == 0:
            print("books", j, flush=True)

    write(directory / "blocks_details.tsv", records)
    summary = []
    for mode, panel, gap, a, b in product(("source", "shuffled"), targets, (2, 3), SIZES, SIZES):
        for same in ((0, 1) if a == b else (0,)):
            subset = [
                r
                for r in records
                if (r["mode"], r["panel"], r["gap"], r["a"], r["b"], r["same"]) == (mode, panel, gap, a, b, same)
            ]
            assert len(subset) == 43
            first = max(subset, key=lambda r: r["stage"])
            summary.append(
                dict(
                    mode=mode,
                    panel=panel,
                    gap=gap,
                    a=a,
                    b=b,
                    same=same,
                    **{f"stage{k}": sum(r["stage"] >= k for r in subset) for k in range(1, 6)},
                    complete=sum(r["complete"] for r in subset),
                    book=first["book"] if first["stage"] else "-",
                    x=first["x"],
                    y=first["y"],
                )
            )

    write(directory / "blocks.tsv", summary)


if __name__ == "__main__":
    run(output(__doc__))
