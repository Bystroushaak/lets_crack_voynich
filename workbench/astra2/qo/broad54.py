"""
Read f66r.54 backwards with freely assigned ordinary marks and unconstrained q.
"""

import ctypes
import tempfile
import subprocess
import numpy as np
from short54 import A
from short54 import B
from short54 import C
from short54 import D
from short54 import E
from short54 import F
from common import write
from pathlib import Path
from short54 import LINE
from short54 import SEED
from common import output
from grid_audit import grid
from bodies_next import show
from inner54 import collision
from inner54 import footprint
from itertools import product
from inner54 import restricted
from itertools import pairwise
from collections import Counter
from functools import lru_cache
from patterns import references


@lru_cache(None)
def kernel():
    with tempfile.TemporaryDirectory(prefix="astra2-broad54-") as work:
        source = Path(__file__).with_suffix(".cpp")
        so = Path(work) / "broad54.so"
        subprocess.run(
            ["g++", "-std=c++17", "-O3", "-Wall", "-Wextra", "-Werror", "-fPIC", "-shared", str(source), "-o", str(so)],
            check=True,
        )
        module = ctypes.CDLL(str(so))
    n = ctypes.c_int
    a = ctypes.c_void_p
    module.backward.argtypes = [a, n, a, n, n, n, n, n, a, a, n, a]
    module.backward.restype = n
    return module


@lru_cache(None)
def choices(words):
    cells = grid()
    labels = {}
    items = []
    all_cuts = set()
    offset = 0
    for word in words:

        def recurse(j, marks, word=word):
            if j == len(word):
                all_cuts.add((word, marks))
                return
            for i in range(len(word), j, -1):
                if word[j:i] in cells:
                    recurse(i, marks + (word[j:i],))

        recurse(0, ())
        for end in range(1, len(word) + 1):
            for start in range(end):
                w = word[start:end]
                if w not in cells:
                    continue
                q = w.startswith("q")
                label = -1 if q else labels.setdefault(w, len(labels))
                outer = int(not q and all(r == 1 for r, p in cells[w]))
                items.append([offset + end, end - start, label, outer])
        offset += len(word)
    assert offset <= 63 and len(labels) <= 64
    return np.array(items, dtype=np.int32), sorted(all_cuts)


def call(data, words=LINE, injective=True, outer=False, all_paths=False, capacity=32):
    table, _ = choices(words)
    seq = np.frombuffer(data, dtype=np.uint8)
    status = np.zeros(len(seq), dtype=np.uint8)
    stats = np.zeros(2, dtype=np.uint64)
    hits = np.empty((capacity, 3), dtype=np.uint64)
    n = kernel().backward(
        seq.ctypes.data,
        len(seq),
        table.ctypes.data,
        len(table),
        sum(map(len, words)),
        outer,
        injective,
        all_paths,
        status.ctypes.data,
        stats.ctypes.data,
        capacity,
        hits.ctypes.data,
    )
    assert 0 <= n <= capacity and stats[1] == status.sum()
    return tuple(map(int, stats)), hits[:n].copy(), status


def unpack(row, words=LINE):
    end, start, path = map(int, row)
    text = "".join(words)
    where = [i for i in range(len(text)) if path & (1 << i)] + [len(text)]
    marks = tuple(text[i:j] for i, j in pairwise(where))
    assert len(marks) == end + 1 - start and "".join(marks) == text
    return start, end + 1, marks


def check(data, hits, words=LINE, injective=True, outer=False):
    cells = grid()
    for rec in hits:
        i, j, marks = unpack(rec, words)
        named = {}
        for w, c in zip(marks, data[i:j], strict=True):
            assert w in cells
            if w.startswith("q"):
                continue
            assert outer or any(r != 1 for r, p in cells[w])
            assert named.setdefault(w, c) == c
        assert not injective or len(named) == len(set(named.values()))


def all_possible(data, words, injective, outer):
    menus = [tuple(q for w, q in choices(words)[1] if w == word) for word in words]
    cells = grid()
    found = set()
    for trial in product(*menus):
        marks = sum(trial, ())
        if not outer and any(not u.startswith("q") and not any(r != 1 for r, p in cells[u]) for u in marks):
            continue
        for start in range(len(data) - len(marks) + 1):
            pairs = [(u, c) for u, c in zip(marks, data[start:]) if not u.startswith("q")]
            if len(set(pairs)) > len(dict(pairs)):
                continue
            if injective and len(set(pairs)) > len({c for u, c in pairs}):
                continue
            found.add((start, start + len(marks), marks))
    return found


def controls():
    rng = np.random.default_rng(SEED + 80)
    cases = 0
    for words in ((A, E), (E, F), (B, B), (C, D), (A,)):
        menus = [tuple(q for w, q in choices(words)[1] if w == word) for word in words]
        for j in range(4):
            x = sum((m[int(rng.integers(len(m)))] for m in menus), ())
            symbols = dict(zip(dict.fromkeys(x), rng.permutation(17)))
            seq = bytes(int(symbols[v]) for v in x)
            data = rng.integers(0, 17, 5, dtype=np.uint8).tobytes() + seq + seq[::-1]
            for unique, outer in product((False, True), repeat=2):
                wanted = all_possible(data, words, unique, outer)
                scores, rows, flags = call(data, words, unique, outer, unique, capacity=5000)
                check(data, rows, words, unique, outer)
                assert {i + 1 for i in np.flatnonzero(flags)} == {b for a, b, q in wanted}
                if unique:
                    assert scores[0] == len(wanted)
                    assert {unpack(t, words) for t in rows} == wanted
                cases += 1

    from read54 import ROW
    from read54 import ABC
    from read54 import CARDS

    for card in CARDS.values():
        letters, _ = card.decode(ROW)
        fake = bytes(ABC.index(c) for c in letters)
        count, hits, _ = call(fake, all_paths=True, capacity=50000)
        assert count[0] == len(hits)
        assert any(
            i == 0 and j == len(fake) and not collision(footprint(u)) and not restricted(footprint(u))
            for i, j, u in (unpack(row) for row in hits)
        )
    print(cases, "differential checks and both complete plants passed", flush=True)


def run(folder):
    controls()
    cells = grid()
    rng = np.random.default_rng(SEED + 1)
    results = []
    samples = []
    for name, text in references():
        mixed = rng.permutation(np.frombuffer(text, dtype=np.uint8)).tobytes()
        for source, b in (("ordered", text), ("shuffled", mixed)):
            record = {"book": name, "sample": source, "n": len(b)}
            for outer, tag in ((False, "inner"), (True, "any")):
                loose, examples, f = call(b, injective=False, outer=outer)
                check(b, examples, injective=False, outer=outer)
                counts, hits, g = call(b, outer=outer, all_paths=True, capacity=100000)
                assert counts[0] == len(hits) and np.all(f >= g)
                check(b, hits, outer=outer)
                q = Counter()
                starts = set()
                for r in hits:
                    i, j, marks = unpack(r)
                    starts.add(i)
                    terms = footprint(marks)
                    required = restricted(terms)
                    clash = collision(terms)
                    if clash:
                        assert sum(map(len, clash)) <= 8
                    q["independent"] += int(not clash)
                    q["distinct_slots"] += int(not required)
                    q["both"] += int(not (clash or required))
                    if outer and not any(all(ring == 1 for ring, p in cells[w]) for w in terms):
                        continue
                    samples.append(
                        {
                            "book": name,
                            "sample": source,
                            "mode": tag,
                            "start": i,
                            "stop": j,
                            "source_text": show(b[i:j]),
                            "cuts": "|".join(marks),
                            "slots": " ".join(required) if required else "",
                            "clash": " = ".join("|".join(z) for z in clash) if clash else "",
                        }
                    )
                record.update(
                    {
                        tag + "_" + k: v
                        for k, v in {
                            "weak_end": loose[1],
                            "unique_end": counts[1],
                            "unique_start": len(starts),
                            "paths": counts[0],
                            "slot_paths": q["distinct_slots"],
                            "clear_paths": q["independent"],
                            "both": q["both"],
                        }.items()
                    }
                )
            results.append(record)
        print(name, results[-2]["inner_weak_end"], results[-2]["inner_paths"], results[-2]["any_paths"], flush=True)
    write(folder / "broad54_books.tsv", results)
    if samples:
        write(folder / "broad54_cases.tsv", samples)
    for source in ("ordered", "shuffled"):
        print(
            source,
            {k: sum(r[k] for r in results if r["sample"] == source) for k in record if k not in ("book", "sample")},
        )


if __name__ == "__main__":
    run(output(__doc__))
