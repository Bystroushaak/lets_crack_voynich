"""
Read every adjacent input word pair matching any of the physical YS traces of I586.
"""

import numpy as np
from common import write
from pathlib import Path
from common import output
from common import sources
from look_stream import SEED
from collections import Counter
from look_stream import LETTERS
from bodies_next import read_tsv
from look_stream import complete
from look_stream import LANGUAGES
from itertools import combinations
from collections import defaultdict

FIELDS = ("start", "schedule", "offset", "direction", "tenths")
Lengths = tuple[int, int]
Sig = tuple[str, str]
Source = tuple[str, int, str, str]


def key(row: dict) -> tuple[str, ...]:
    return tuple(row[k] for k in FIELDS)


def masks(t: Sig) -> tuple[int, int, int]:
    cells = t[0] + t[1]
    matches = known = 0
    for bit, (i, j) in enumerate(combinations(range(0, len(cells), 2), 2)):
        if cells[i] == cells[j]:
            known |= 1 << bit
        if cells[i + 1] == cells[j + 1]:
            matches |= 1 << bit
    assert len(cells) <= 22
    return matches, known, len(cells) // 2


def check(t: Sig, word: str, arm: bool) -> bool:
    trace = t[0] + t[1]
    direct = {}
    inverse = {}
    for i, c in zip(range(0, len(trace), 2), word, strict=True):
        p, x = trace[i : i + 2]
        place = p if arm else "-"
        if direct.setdefault((place, x), c) != c or inverse.setdefault((place, c), x) != x:
            return False
    return True


def codes(a: np.ndarray, pos: np.ndarray, n: int) -> np.ndarray:
    code = np.zeros(len(pos), dtype=np.uint64)
    for bit, (i, j) in enumerate(combinations(range(n), 2)):
        code |= (a[pos + i] == a[pos + j]).astype(np.uint64) << bit
    return code


def tests(traces: list[Sig]) -> None:
    rng = np.random.default_rng(SEED + 87)
    for t in traces:
        value, allowed, n = masks(t)
        path = t[0] + t[1]
        for local in (False, True):
            perm = [rng.permutation(17) for _ in range(5)]
            a = np.array(
                [perm[int(path[i]) if local else 0][ord(path[i + 1]) - 97] for i in range(0, len(path), 2)],
                dtype=np.uint8,
            )
            for vec in (a, rng.permutation(a)):
                observed = int(codes(vec, np.array([0]), n)[0])
                form = "".join(LETTERS[x] for x in vec)
                assert check(t, form, False) == (observed == value)
                assert check(t, form, True) == (observed & allowed == value & allowed)
            assert check(t, "".join(LETTERS[x] for x in a), local)
    print("All protected and remapped label patterns agree", len(traces), flush=True)


def collect(lengths: list[Lengths]) -> dict:
    rng = np.random.default_rng(SEED)
    by = defaultdict(Counter)
    examples = defaultdict(dict)
    for lang in LANGUAGES:
        for book in sources.corpora.texts(lang):
            for name, a, sizes in complete(lang, book.name, rng):
                begins = np.flatnonzero(sizes).astype(np.int32)
                words = sizes[begins]
                for left, right in lengths:
                    t = name, left, right
                    pos = begins[:-1][(words[:-1] == left) & (words[1:] == right)]
                    selected, first, counts = np.unique(
                        codes(a, pos, left + right), return_index=True, return_counts=True
                    )
                    for k, i, n in zip(selected, first, counts, strict=True):
                        v = int(k)
                        by[t][v] += int(n)
                        if v not in examples[t]:
                            j = int(pos[i])
                            s = "".join(LETTERS[x] for x in a[j : j + left + right])
                            examples[t][v] = (book.name, j, s[:left], s[left:])
        print("Checked", lang, flush=True)
    return {
        t: (np.array(list(counts), dtype=np.uint64), np.array(list(counts.values()), dtype=np.int64), examples[t])
        for t, counts in by.items()
    }


def evaluate(traces: list[Sig], data: dict) -> tuple[dict, list[dict]]:
    results = {}
    narrative = []
    for t in traces:
        v, mask, n = masks(t)
        for group in ("ordered", "shuffled"):
            code, cnt, examples = data[group, len(t[0]) // 2, len(t[1]) // 2]
            for arm, label in ((True, "arm"), (False, "shared")):
                passed = (code & mask) == (v & mask) if arm else code == v
                amount = int(cnt[passed].sum())
                results[group, label, t] = amount
                ex = ("", "", "", "")
                if amount:
                    choice = int(code[passed][0])
                    ex = examples[choice]
                    assert check(t, ex[2] + ex[3], arm)
                narrative.append(
                    {
                        "first": t[0],
                        "second": t[1],
                        "group": group,
                        "names": label,
                        "slots": n,
                        "windows": int(cnt.sum()),
                        "n": amount,
                        "book": ex[0],
                        "index": ex[1],
                        "before": ex[2],
                        "after": ex[3],
                    }
                )
    return results, narrative


def run(folder: Path) -> None:
    menu = list(read_tsv(folder / "look_angle_map.tsv"))
    traces = sorted({(r["first"], r["second"]) for r in menu})
    tests(traces)
    sizes = sorted({(len(s) // 2, len(t) // 2) for s, t in traces})
    data = collect(sizes)
    results, examples = evaluate(traces, data)
    write(folder / "look_angle_words.tsv", examples)
    info = {key(t): t for t in read_tsv(folder / "look_geometries.tsv")}
    totals = []
    for mode in ("any", "fixed", "targets", "carry", "fixed_targets", "same_e", "joined_e"):
        selected = [t for t in menu if mode == "any" or t[mode] == "1"]
        all_settings = {key(t) for t in selected}
        for source in ("ordered", "shuffled"):
            for names in ("shared", "arm"):
                actual = [t for t in selected if results[source, names, (t["first"], t["second"])]]
                good = {key(t) for t in actual}
                best = min(good, key=lambda k: (int(info[k]["even"]), k), default=None)
                summary = {
                    "mode": mode,
                    "source": source,
                    "names": names,
                    "tested": len(all_settings),
                    "admit": len(good),
                    "min_even": int(info[best]["even"]) if best else "-",
                    "best": " ".join(best) if best else "-",
                }
                totals.append(summary)
                if source == "ordered":
                    print(*summary.values())
    write(folder / "look_angle_totals.tsv", totals)
    best = ("pair", "follow", "2", "-1", "175")
    for t in menu:
        if key(t) == best:
            assert all(not results["ordered", label, (t["first"], t["second"])] for label in ("arm", "shared"))


if __name__ == "__main__":
    run(output(__doc__))
