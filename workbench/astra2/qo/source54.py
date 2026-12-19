"""
Find the repeated letters of every fixed inner spelling of f66r.54 in the 43 books.
"""

import numpy as np
from short54 import A
from short54 import B
from short54 import C
from short54 import D
from short54 import E
from short54 import F
from common import write
from inner54 import cuts
from short54 import LINE
from short54 import SEED
from common import output
from bodies_next import show
from short54 import validate
from inner54 import collision
from inner54 import footprint
from inner54 import restricted
from functools import lru_cache
from patterns import references
from collections import defaultdict


@lru_cache(None)
def grammars(words):
    """
    Enumerate independent choices at each word, retaining the non-q union.
    """
    order = sorted(range(len(words)), key=lambda i: (E, F, D, C, A, B).index(words[i]))
    tab = {frozenset(): [()]}
    for i in order:
        more = defaultdict(list)
        for old, patterns in tab.items():
            for a in cuts(words[i]):
                terms = old | footprint(a)
                if restricted(terms):
                    continue
                clash = collision(terms)
                if clash and sum(map(len, clash)) <= 8:
                    continue
                assert not clash, terms
                more[terms].extend(u + (a,) for u in patterns)
        tab = more
    found = []
    rank = [order.index(i) for i in range(len(words))]
    for terms, pattern in tab.items():
        for perm in pattern:
            seq = tuple(perm[i] for i in rank)
            assert all("".join(v) == u for v, u in zip(seq, words, strict=True))
            assert footprint(sum(seq, ())) == terms
            found.append(seq)
    assert len(set(found)) == len(found)
    return tuple(sorted(found))


def canon(seq):
    seen = {}
    return tuple(0 if w.startswith("q") else seen.setdefault(w, len(seen) + 1) for w in reversed(sum(seq, ())))


@lru_cache(None)
def trie(words):
    paths = grammars(words)
    tree = {}
    for i, seq in enumerate(paths):
        cur = tree
        for char in canon(seq):
            cur = cur.setdefault(char, {})
        cur.setdefault(None, []).append(i)
    return tree


def match(text, words, *, provided=None):
    """
    Keep a vector of possible right endpoints. First occurrence labels are numbered from the end.
    """
    seq = np.frombuffer(text, dtype=np.uint8)

    def visit(cur, ends, depth, old):
        if None in cur:
            yield ends - depth, cur[None]
        if len(cur) == int(None in cur):
            return
        ends = ends[np.searchsorted(ends, depth + 1) :]
        if not len(ends):
            return
        for x, sub in cur.items():
            if x is None:
                continue
            if x == 0:
                yield from visit(sub, ends, depth + 1, old)
            elif x <= len(old):
                use = ends[seq[ends - depth - 1] == seq[ends - old[x - 1]]]
                if len(use):
                    yield from visit(sub, use, depth + 1, old)
            else:
                assert x == len(old) + 1
                use = ends
                for back in old:
                    use = use[seq[use - depth - 1] != seq[use - back]]
                    if not len(use):
                        break
                if len(use):
                    yield from visit(sub, use, depth + 1, old + (depth + 1,))

    yield from visit(trie(words) if provided is None else provided, np.arange(1, len(seq) + 1, dtype=np.int32), 0, ())


def direct(text, pattern):
    tokens = sum(pattern, ())
    for i in range(len(text) - len(tokens) + 1):
        mapping = {}
        for w, c in zip(tokens, text[i:], strict=False):
            if w.startswith("q"):
                continue
            if mapping.setdefault(w, c) != c:
                break
        else:
            if len(set(mapping.values())) == len(mapping):
                yield i


def control():
    rng = np.random.default_rng(SEED + 2)
    full = grammars(LINE)
    assert len(full) == 6480 and len({footprint(sum(row, ())) for row in full}) == 51
    pool = grammars((A, E, F))
    trials = 0
    for v in pool:
        if len(v[0]) > 5:
            continue
        tape = rng.integers(0, 17, 40, dtype=np.uint8)
        labels = rng.permutation(17)
        sample = bytes(int(labels[k - 1] if k else rng.integers(17)) for k in canon(v)[::-1])
        tape = tape.tobytes()[:15] + sample + tape.tobytes()[15:]
        found = {(int(s), i) for starts, ids in match(tape, (A, E, F)) for s in starts for i in ids}
        expected = {(p, i) for i, u in enumerate(pool) for p in direct(tape, u)}
        assert found == expected and (15, pool.index(v)) in found
        trials += 1
    assert trials
    many = bytearray()
    anchors = []
    for i, v in enumerate(full):
        labels = rng.permutation(17)
        anchors.append((len(many), i))
        many.extend(int(labels[k - 1] if k else rng.integers(17)) for k in canon(v)[::-1])
    hits = {(int(p), i) for starts, ids in match(bytes(many), LINE) for p in starts for i in ids}
    assert set(anchors) <= hits and not list(match(bytes(300), LINE))
    print("All", len(full), "plants and", trials * len(pool), "short comparisons passed", flush=True)


def run(folder):
    validate()
    control()
    tables = []
    tests = []
    # Distinct last words are first checked independently of the rest.
    panels = (("last3", (A, E, F)), ("first3", (A, B, B)), ("six", LINE[:6]), ("full", LINE))
    for label, words in panels:
        shapes = grammars(words)
        print(label, len(shapes), len({canon(x) for x in shapes}), flush=True)
        for i, v in enumerate(shapes):
            tests.append(
                {
                    "panel": label,
                    "pattern": i,
                    "length": sum(map(len, v)),
                    "template": " ".join("|".join(z) for z in v),
                    "letters": "".join(chr(96 + j) if j else "-" for j in canon(v)[::-1]),
                }
            )
    write(folder / "source54_grammar.tsv", tests)
    rng = np.random.default_rng(SEED + 1)
    results = []
    for name, text in references():
        mixed = rng.permutation(np.frombuffer(text, dtype=np.uint8)).tobytes()
        for source, b in (("ordered", text), ("shuffled", mixed)):
            counts = {"book": name, "sample": source, "n": len(text)}
            for label, words in panels:
                positions = set()
                n = 0
                for starts, ids in match(b, words):
                    positions.update(map(int, starts))
                    n += len(starts) * len(ids)
                    if label == "full":
                        for j in ids:
                            for p in starts:
                                pattern = grammars(LINE)[j]
                                k = len(sum(pattern, ()))
                                assert list(direct(b[p : p + k], pattern)) == [0]
                                results.append(
                                    {
                                        "book": name,
                                        "sample": source,
                                        "at": int(p),
                                        "pattern": j,
                                        "source_text": show(b[p : p + k]),
                                    }
                                )
                counts[label] = len(positions)
                counts[label + "_ways"] = n
            tables.append(counts)
        print(name, tables[-2]["last3"], tables[-2]["first3"], tables[-2]["six"], tables[-2]["full"], flush=True)
    write(folder / "source54_books.tsv", tables)
    if results:
        write(folder / "source54_possible.tsv", results)
    for sample in ("ordered", "shuffled"):
        print(
            sample,
            {k: sum(r[k] for r in tables if r["sample"] == sample) for k in counts if k not in ("book", "sample")},
        )


if __name__ == "__main__":
    run(output(__doc__))
