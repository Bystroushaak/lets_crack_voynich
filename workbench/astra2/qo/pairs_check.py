"""How often can a single plaintext ending recur across the variable q marker?"""

import re
import numpy as np
from common import write
from common import output
from common import latin17
from common import samples
from common import capacity
from patterns import blocks
from itertools import product
from collections import Counter
from patterns import references

KNOWN = {"f66r", "f75r", "f77r", "f108v"}
PANELS = {
    "double": r"(?=eedyqo([kt])eedy)",
    "mixed": r"(?=edyqo([kt])e{1,2}dy)",
}
MAX_GAPS = (1, 2, 3, 4, 8, 12)


def witnesses():
    for name, book in samples():
        for group in capacity.runs(book):
            text = "".join(t["word"] for t in group)
            for panel, pattern in PANELS.items():
                for match in re.finditer(pattern, text):
                    i = match.start()
                    for t in group:
                        if i < len(t["word"]):
                            break
                        i -= len(t["word"])

                    yield {
                        "sample": name,
                        "panel": panel,
                        "line": t["locus"],
                        "slot": t["position"],
                        "character": i + 1,
                        "middle": "qo" + match[1],
                        "held": int(t["fold"] == 0),
                        "known": int(t["page"] in KNOWN),
                    }


def book_counts(rows):
    for sample, panel in product(("zl", "agreement", "it"), PANELS):
        subset = [r for r in rows if r["sample"] == sample and r["panel"] == panel]
        subsets = {
            "all": subset,
            "other_sides": [r for r in subset if not r["known"]],
            "held": [r for r in subset if r["held"]],
            "held_other": [r for r in subset if r["held"] and not r["known"]],
        }
        for label, obs in subsets.items():
            yield {
                "sample": sample,
                "pattern": panel,
                "subset": label,
                "n": len(obs),
                "qok": sum(r["middle"] == "qok" for r in obs),
                "lines": len({r["line"] for r in obs}),
                "sides": len({r["line"].split(".")[0] for r in obs}),
            }


def signatures(data, width):
    n = len(data) - width + 1
    seq = np.frombuffer(data, dtype=np.uint8)
    ok = np.ones(n, dtype=bool)
    index = np.zeros(n, dtype=np.int32)
    if width == 4:
        ok &= seq[:n] == seq[1 : n + 1]

    for i in range(int(width == 4), width):
        left = seq[i : i + n]
        for j in range(int(width == 4), i):
            ok &= left != seq[j : j + n]
        index = 17 * index + left
    return ok, index


def spell(code, size):
    chars = ""
    for _ in range(min(3, size)):
        code, x = divmod(int(code), 17)
        chars = latin17.LETTERS17[x] + chars
    return chars[0] + chars if size == 4 else chars


def supplies(data, width):
    ok, signature = signatures(data, width)
    words = blocks(data, width)
    counted = np.zeros(len(words), dtype=bool)
    for gap in range(1, max(MAX_GAPS) + 1):
        d = width + gap
        counted[:-d] |= words[:-d] == words[d:]
        if gap not in MAX_GAPS:
            continue
        indices = signature[ok & counted]
        counts = np.bincount(indices, minlength=1)
        best = int(counts.argmax())
        yield {
            "width": width,
            "gap": gap,
            "free": len(indices),
            "fixed": int(counts[best]),
            "winner": spell(best, width) if len(indices) else "-",
            "types": int(np.count_nonzero(counts)),
        }


def slow(data, width, gap):
    groups = Counter()
    for i in range(len(data) - width + 1):
        word = data[i : i + width]
        valid = len(set(word)) == width if width < 4 else len(set(word)) == 3 and word[0] == word[1]
        if valid and any(data.startswith(word, i + width + d) for d in range(1, gap + 1)):
            groups[word] += 1
    return groups


def check():
    rng = np.random.default_rng(41357)
    for i, width in product(range(20), range(1, 5)):
        text = rng.integers(0, 1 + i % 6, 64, dtype=np.uint8).tobytes()
        for row in supplies(text, width):
            counts = slow(text, width, row["gap"])
            assert counts.total() == row["free"] and max(counts.values(), default=0) == row["fixed"]
            assert len(counts) == row["types"]
    plant = bytes(latin17.fold("iicgaiicgbeiicgcatiicg"))
    assert [row["fixed"] for row in supplies(plant, 4)][:3] == [1, 2, 3]
    print("480 literal scans and planted distances 1, 2, 3 passed", flush=True)


def run(directory):
    check()
    demand = list(witnesses())
    write(directory / "pair_locations.tsv", demand)
    write(directory / "pair_demand.tsv", book_counts(demand))
    rng = np.random.default_rng(77538)
    table = []
    for name, data in references():
        perm = rng.permutation(np.frombuffer(data, dtype=np.uint8)).tobytes()
        for mode, seq in (("source", data), ("shuffled", perm)):
            for width in range(1, 5):
                table.extend(dict(book=name, mode=mode, **r) for r in supplies(seq, width))

    write(directory / "pair_supply.tsv", table)
    best = []
    for mode, width, gap in product(("source", "shuffled"), (4, 3, 2, 1), MAX_GAPS):
        subset = [r for r in table if (r["mode"], r["width"], r["gap"]) == (mode, width, gap)]
        assert len(subset) == 43
        winner = max(subset, key=lambda r: r["fixed"])
        best.append(
            {
                "mode": mode,
                "width": width,
                "gap": gap,
                "fixed": winner["fixed"],
                "winner": winner["winner"],
                "book": winner["book"],
                "free": max(r["free"] for r in subset),
                "total": sum(r["free"] for r in subset),
            }
        )
    write(directory / "pair_best.tsv", best)


if __name__ == "__main__":
    run(output(__doc__))
