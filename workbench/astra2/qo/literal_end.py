"""
Protect both edges of three EEDY blocks and check the neighbouring sheeal on f108v.
"""

import numpy as np
from common import folio
from common import write
from inner54 import cuts
from common import output
from readwolf import LINE
from common import samples
from common import capacity
from patterns import blocks
from bodies_next import show
from local54 import spelling
from qor_words import forced
from inner54 import collision
from inner54 import footprint
from itertools import product
from qor_words import permits
from itertools import pairwise
from collections import Counter
from patterns import references
from anchor_spokes import PIECES
from pairs_check import signatures
from qor_words import vocabularies

SEED = 1084091
X = "qokeedy"
Y = "qoteedy"
NEAR = ((40, 2, "sheeal", "e"), (40, 7, "qokeey", "y"), (41, 1, "dshedy", "d"), (41, 9, "kar", "k"))
LENGTHS = range(1, 4)
NEEDED = frozenset("kedy")


def protect(left, right):
    for w, cells in PIECES.items():
        if not (w.startswith("q") or any(r != 1 for r, j in cells)):
            continue
        for n in range(1, len(w)):
            assert not (left.endswith(w[:n]) and right.startswith(w[n:])), (left, w, n, right)


def inventory(folder):
    lines = []
    for label in ("zl", "it"):
        data = folio("f108v", label)
        seq = {j: tuple(row.written for row in data["f108v." + str(j)]) for j in (40, 41)}
        assert " ".join(seq[40]) == LINE and seq[40][2:5] == (X,) * 3
        assert seq[41][7] in ("chy", "chl")
        for idx, i, word, need in NEAR:
            assert seq[idx][i - 1] == word
            item = data["f108v." + str(idx)][i - 1]
            assert len(item.variants) == 1 and not item.uncertain
            assert all(need in p for p in cuts(word))
            before = "".join(seq[idx][: i - 1]) or "".join(seq[40])
            after = "".join(seq[idx][i:])
            protect(before, word + after)
            protect(before + word, after)
            for path in cuts(word):
                lines.append(
                    {
                        "reading": label,
                        "line": idx,
                        "position": i,
                        "word": word,
                        "required": need,
                        "cut": "|".join(path),
                    }
                )
    assert not any(w[0] == "y" and len(w) > 1 and r != 1 for w in PIECES for r, _ in PIECES[w])
    assert not any("q" in w[1:] for w in PIECES)
    assert {w[:3] for w in PIECES if w.startswith("q")} == {"q", "qo", "qok"}
    assert forced(vocabularies(tuple(r[2] for r in NEAR))) == NEEDED
    assert forced(vocabularies(("dsheey", "kar"))) == NEEDED
    write(folder / "literal_words.tsv", lines)
    rows = []
    for word in (X, Y):
        terms = NEEDED if word == X else NEEDED | {"t"}
        assert all("t" in p for p in cuts("qotaiin"))
        options = []
        for path in cuts(word):
            t = terms | footprint(path)
            clash = collision(t)
            if permits(t):
                assert path[-4:] == tuple("eedy")
                options.append(path)
            else:
                assert clash and sum(map(len, clash)) <= 8
            rows.append(
                {
                    "word": word,
                    "cuts": "|".join(path),
                    "allowed": int(not clash),
                    "left": "|".join(clash[0]) if clash else "",
                    "right": "|".join(clash[1]) if clash else "",
                }
            )
        assert len(options) == (3 if word == X else 2)
    write(folder / "literal_paths.tsv", rows)
    distances = {n + len(v) - max(j for j, w in enumerate(v) if w == "e") for n in LENGTHS for v in cuts("sheeal")}
    assert distances == {3, 4, 5, 6}
    return distances


def triples(data):
    ok, _ = signatures(data, 4)
    indices = np.flatnonzero(ok)
    raw = blocks(data, 4)
    for a, b in product(LENGTHS, repeat=2):
        j = indices[indices + 8 + a + b < len(raw)]
        j = j[raw[j] == raw[j + 4 + a]]
        j = j[raw[j] == raw[j + 8 + a + b]]
        for k in j:
            yield int(k), a, b


def direct(data):
    for i in range(len(data) - 3):
        part = data[i : i + 4]
        if part[0] != part[1] or len(set(part)) != 3:
            continue
        for a, b in product(LENGTHS, repeat=2):
            if data.startswith(part, i + 4 + a) and data.startswith(part, i + 8 + a + b):
                yield i, a, b


def controls():
    rng = np.random.default_rng(SEED)
    for a, b in product(LENGTHS, repeat=2):
        for size in (3, 4, 6, 17):
            for _ in range(6):
                text = rng.integers(size, size=93, dtype=np.uint8)
                for j in (15, 19 + a, 23 + a + b):
                    text[j : j + 4] = [0, 0, 1, 2]
                text = text.tobytes()
                got = set(triples(text))
                assert (15, a, b) in got and got == set(direct(text))
    assert not list(triples(bytes(80)))
    print("216 planted strings including overlaps checked against a literal scan", flush=True)


def pairs(folder):
    groups = []
    for label, book in samples():
        for group in capacity.runs(book):
            for i, (l, r) in enumerate(pairwise(group)):
                if {l["word"], r["word"]} <= {X, Y}:
                    groups.append(
                        {
                            "sample": label,
                            "line": l["locus"],
                            "pos": l["position"],
                            "first": l["word"],
                            "second": r["word"],
                            "outside": int(l["page"] not in ("f66r", "f75r", "f77r", "f108v")),
                        }
                    )
    write(folder / "literal_pairs.tsv", groups)
    for label in ("agreement", "zl", "it"):
        a = [r for r in groups if r["sample"] == label]
        print(label, len(a), sum(r["outside"] for r in a), Counter((r["first"], r["second"]) for r in a), flush=True)


def run(folder):
    gaps = inventory(folder)
    controls()
    pairs(folder)
    rng = np.random.default_rng(SEED + 1)
    results = []
    counts = []
    words = []
    for name, b in references():
        for label, t in (("ordered", b), ("shuffled", rng.permutation(np.frombuffer(b, dtype=np.uint8)).tobytes())):
            hits = list(triples(t))
            n = 0
            for i, u, v in hits:
                w = t[i : i + 4]
                assert w == t[i + 4 + u : i + 8 + u] == t[i + 8 + u + v : i + 12 + u + v]
                left = [x for x in sorted(gaps) if i >= x and t[i - x] == t[i]]
                n += int(bool(left))
                if label == "ordered":
                    nearby = list(spelling(name, i))
                    words.extend(nearby)
                    raw = {r["at"] + j: c for r in nearby for j, c in enumerate(r["letters"])}
                    assert "".join(raw[z] for z in range(i - 6, i + 13 + u + v)) == show(t[i - 6 : i + 13 + u + v])
                results.append(
                    {
                        "book": name,
                        "sample": label,
                        "at": i,
                        "first": u,
                        "second": v,
                        "ending": show(w),
                        "before": show(t[i - 6 : i]),
                        "body": show(t[i : i + 12 + u + v]),
                        "after": show(t[i + 12 + u + v : i + 20 + u + v]),
                        "possible": " ".join(map(str, left)),
                    }
                )
            counts.append({"sample": label, "book": name, "letters": len(b), "triples": len(hits), "with_left": n})
    assert sum(x["letters"] for x in counts if x["sample"] == "ordered") == 8909036
    write(folder / "literal_hits.tsv", results)
    write(folder / "literal_books.tsv", counts)
    write(folder / "literal_sources.tsv", words)
    print(results, flush=True)
    assert len([r for r in results if r["sample"] == "ordered"]) == 2 and all(
        not r["possible"] for r in results if r["sample"] == "ordered"
    )


if __name__ == "__main__":
    run(output(__doc__))
