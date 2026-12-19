"""
Keep only the word forms on f108v.40 itself and allow every decodable fixed inner vocabulary.
"""

import numpy as np
from common import write
from common import output
from readwolf import LINE
from source54 import canon
from source54 import match
from source54 import direct
from bodies_next import show
from qor_words import forced
from inner54 import collision
from itertools import product
from qor_words import choices
from functools import lru_cache
from literal_end import protect
from patterns import references
from qor_words import vocabularies

SEED = 1084054
W = tuple(LINE.split())
TESTS = (("calls", 2, 5), ("left", 1, 5), ("both", 1, 6), ("middle", 1, 8), ("nine", 0, 9), ("full", 0, 10))


@lru_cache(None)
def options():
    data = vocabularies(W)
    assert len(data) == 24
    assert all(not collision(t) for t in data)
    assert forced(data) == {"aiin", "e", "o", "t", "y"}
    for i in range(1, len(W)):
        protect("".join(W[:i]), "".join(W[i:]))
    return sorted(data, key=lambda k: sorted(k))


@lru_cache(None)
def trial(begin, end):
    codes = {}
    for i, terms in enumerate(options()):
        for seq in product(*(choices(terms, w) for w in W[begin:end])):
            signature = canon(seq)
            info = codes.setdefault(signature, {"seq": seq, "sets": set()})
            info["sets"].add(i)
    tree = {}
    examples = []
    for i, (signature, info) in enumerate(codes.items()):
        node = tree
        for c in signature:
            node = node.setdefault(c, {})
        node[None] = [i]
        examples.append((info["seq"], info["sets"]))
    return tree, examples


def lookup(text, begin, end):
    tree, examples = trial(begin, end)
    for indices, ids in match(text, (), provided=tree):
        assert len(ids) == 1
        yield indices, ids[0], examples[ids[0]]


def control():
    rng = np.random.default_rng(SEED)
    for name, i, j in TESTS:
        _, examples = trial(i, j)
        data = bytearray()
        expected = []
        for k, (seq, _) in enumerate(examples):
            alphabet = rng.permutation(17)
            expected.append((len(data), k))
            data.extend(int(alphabet[u - 1] if u else rng.integers(17)) for u in canon(seq)[::-1])
        actual = {(int(p), k) for starts, k, _ in lookup(bytes(data), i, j) for p in starts}
        assert set(expected) <= actual
        short = bytes(data[:75])
        check = {(int(p), k) for starts, k, _ in lookup(short, i, j) for p in starts}
        literal = {(p, k) for k, (seq, _) in enumerate(examples) for p in direct(short, seq)}
        assert check == literal
        print(name, len(examples), "all plants and short source checks passed", flush=True)


def run(folder):
    control()
    tables = []
    for i, terms in enumerate(options()):
        tables.append(
            {
                "table": i,
                "terms": " ".join(sorted(terms)),
                "d": int("d" in terms),
                "k": int("k" in terms),
                "forms": " ".join("|".join(p) for p in choices(terms, W[2])),
            }
        )
    write(folder / "wolf_tables.tsv", tables)
    rng = np.random.default_rng(SEED + 1)
    records = []
    survivors = []
    for name, b in references():
        for label, text in (("ordered", b), ("shuffled", rng.permutation(np.frombuffer(b, dtype=np.uint8)).tobytes())):
            for tag, begin, end in TESTS:
                hit = np.zeros((4, len(text)), dtype=bool)
                for starts, k, (seq, sets) in lookup(text, begin, end):
                    hit[0, starts] = True
                    for i, needed in enumerate(({"k"}, {"d"}, {"k", "d"}), 1):
                        if any(needed <= options()[j] for j in sets):
                            hit[i, starts] = True
                    if tag in ("middle", "nine", "full"):
                        n = len(sum(seq, ()))
                        for pos in starts:
                            body = text[pos : pos + n]
                            assert list(direct(body, seq)) == [0]
                            survivors.append(
                                {
                                    "book": name,
                                    "sample": label,
                                    "test": tag,
                                    "at": pos,
                                    "code": k,
                                    "source": show(body),
                                    "cuts": " ".join("|".join(v) for v in seq),
                                }
                            )
                total, konly, donly, both = hit.sum(axis=1)
                records.append(
                    {"book": name, "sample": label, "test": tag, "free": total, "k": konly, "d": donly, "both": both}
                )
        if (len(records) // (2 * len(TESTS))) % 10 == 0:
            print("through", name, flush=True)
    write(folder / "wolf_books.tsv", records)
    if survivors:
        write(folder / "wolf_possible.tsv", survivors)
    for name in ("ordered", "shuffled"):
        for tag, i, j in TESTS:
            summary = {"sample": name, "test": tag, "forms": len(trial(i, j)[1])}
            for test in ("free", "k", "d", "both"):
                summary[test] = sum(int(r[test]) for r in records if r["sample"] == name and r["test"] == tag)
            print(summary, flush=True)


if __name__ == "__main__":
    run(output(__doc__))
