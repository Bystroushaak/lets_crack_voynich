"""
Check the two-letter rule on every local continuation and on the complete-line sample of I586.
"""

import re
import random
import argparse
from common import write
from pathlib import Path
from look_two import read
from common import PROJECT
from common import sources
from look_two import NAMES
from look_two import SLOTS
from look_two import TABLE
from look_two import pieces
from look_two import take_q
from look_two import convert
from itertools import product
from itertools import pairwise
from collections import Counter
from functools import lru_cache
from bodies_next import read_tsv
from look_two import next_pointer
from itertools import permutations
from collections.abc import Iterator

POINTERS = range(1, 5)
POSITIONS = range(1, 18)
SEED = 586217
EXCLUDE = {"f57v", "f66r", "f108v", "fRos"}
Q = ("q", "qo", "qok")
CASES = (
    "qokain",
    "qokaiin",
    "qokeedy",
    "qokalar",
    "qokeear",
    "qokaikar",
    "qokai",
    "qoky",
    "qotal",
    "qokedy",
    "dy",
    "daiin",
    "aiin",
    "chedy",
    "shedy",
)
PathKey = tuple[int, SLOTS]


def old(slots: SLOTS, start: int) -> tuple[str, ...]:
    raw = [TABLE[(start - i - 1) % 4][x - 1] for i, x in enumerate(slots)]
    for i, x in enumerate(slots[:-1]):
        if (start - i - 1) % 4 == 2 and x == 1:
            raw[i] = {"o": "q", "k": "qo"}.get(raw[i + 1][0], "qok")
    return tuple(raw)


@lru_cache(None)
def free(text: str, start: int) -> tuple[SLOTS, ...]:
    """Independently allow all lengths at the adjustable contact."""
    if not text:
        return ((),)
    paths = []
    for i, mark in enumerate(TABLE[start - 1], 1):
        possible = Q if start == 3 and i == 1 else (mark,)
        for w in possible:
            if text.startswith(w):
                paths.extend((i, *t) for t in free(text[len(w) :], 4 if start == 1 else start - 1))
    return tuple(paths)


@lru_cache(None)
def options(word: str, mode: str) -> tuple[PathKey, ...]:
    if mode == "two":
        return tuple((p, x) for p in POINTERS if (x := read(word, p)) is not None)
    all_paths = tuple((p, x) for p in POINTERS for x in free(word, p))
    if mode == "free":
        return all_paths
    forward = old if mode == "one" else pieces
    return tuple((p, x) for p, x in all_paths if "".join(forward(x, p)) == word)


def local(folder: Path) -> None:
    assert len(TABLE) == 4 and all(len(row) == 17 for row in TABLE)
    for row in TABLE:
        assert all(not x.startswith(y) for x, y in permutations(row, 2))
    assert {w for w in TABLE[2] if w.startswith("q")} == {"qok"}
    assert {w for w in TABLE[1] if w.endswith("i")} == {"ai"}
    assert {w for w in TABLE[0] if w.startswith("i")} == {"i"}
    assert not any(w.startswith("i") for w in TABLE[3])
    assert "y" not in TABLE[0] and "k" not in TABLE[1]
    assert sorted(NAMES) == sorted("abcdefghilmnorstu")
    assert convert("dare dire", False) == ("qokain qokaiin", 3)
    assert convert("qokain qokaiin", True) == ("dare dire", 3)
    assert convert("dt", False) == ("qoky", 1)
    assert convert("d", False) == ("q", 2)
    assert convert("dt d", False) == ("qoky dar", 4)

    records = []
    for more in range(4):
        stats = Counter()
        for rest in product(POSITIONS, repeat=more):
            path = (1, *rest)
            stamps = pieces(path, 3)
            ink = "".join(stamps)
            assert take_q(ink, 0) == stamps[0] and read(ink, 3) == path
            if more == 3:
                # The only possible outstanding predicates are these finite strings.
                assert not any(s.startswith(ink) and len(ink) < len(s) for s in ("qokaii", "qokai", "qoky"))
                assert ink != "qoky"
            stats[stamps[0]] += 1
        records.append({"following": more, "tried": 17**more, **{u: stats[u] for u in Q}})
    assert sum(r["tried"] for r in records) == 5220
    write(folder / "look_local.tsv", records)
    print("All 5220 finite contexts agree. Every further continuation leaves the first stroke unchanged.", flush=True)
    rng = random.Random(SEED)
    for p in POINTERS:
        for _ in range(30):
            names = "".join(rng.sample(NAMES, len(NAMES)))
            text = " ".join("".join(rng.choices(names, k=rng.randint(1, 21))) for _ in range(100))
            ink, end = convert(text, False, p, names)
            assert convert(ink, True, p, names) == (text, end)
        path = (1, 6, 2, 1, 1, 12, 9, 8) * 100
        assert read("".join(pieces(path, p)), p) == path
    assert options("qokain", "free") == ((3, (1, 10, 9, 8)),)
    assert options("qokaiin", "free") == ((3, (1, 12, 9, 8)),)
    first, second = (1, 10, 9, 6, 3), (1, 12, 16, 11, 12)
    assert "".join(old(first, 3)) == "".join(old(second, 3)) == "qokaikar"
    assert next_pointer(3, len(first)) == next_pointer(3, len(second)) == 2
    assert "".join(pieces(first, 3)) != "".join(pieces(second, 3))
    for w in ("qokalar", "qokeear"):
        assert [sum(p == 3 for p, _ in options(w, t)) for t in ("one", "two")] == [2, 1]
    assert {p for p, _ in options("qokeear", "two")} == {2, 3}
    print("Planted words, long runs, a forced equal-end collision, and its repair agree.", flush=True)


def sample(src: str) -> Iterator[tuple[str, int, tuple[str, ...]]]:
    for row in sources.lines(src, kind="P"):
        if row[0].page in EXCLUDE or any("?" in word.written for word in row):
            continue
        fold = int(re.match(r"f(\d+)", row[0].page)[1]) % 2
        yield row[0].locus, fold, tuple(t.written for t in row)


def verify_table(root: Path) -> None:
    data = [t for t in read_tsv(root / "contacts.tsv") if t["model"] == "one"]
    assert len(data) == 68 and [t["contact"] for t in data if t["exception"] == "1"] == ["3.1"]
    for row in data:
        p, i = map(int, row["contact"].split("."))
        assert row["copy"] == TABLE[p - 1][i - 1]


def examples(folder: Path) -> None:
    records = []
    for w in CASES:
        for mode, action in (("one", old), ("two", pieces)):
            for p, path in options(w, mode):
                records.append(
                    {
                        "word": w,
                        "mode": mode,
                        "start": p,
                        "next": next_pointer(p, len(path)),
                        "slots": " ".join(map(str, path)),
                        "pieces": " ".join(action(path, p)),
                        "labels": "".join(NAMES[i - 1] for i in path),
                    }
                )
    write(folder / "look_examples.tsv", records)


def score(counts: Counter[str], mode: str) -> dict:
    result = Counter()
    for w, n in counts.items():
        choices = options(w, mode)
        if not choices:
            continue
        result["ok"] += n
        result["q"] += n * w.startswith("q")
        result["unknown"] += n * (len(choices) > 1)
        result["same_start"] += n * (len({p for p, _ in choices}) < len(choices))
        result["same_ends"] += n * (len({(p, len(x) % 4) for p, x in choices}) < len(choices))
    return {"tokens": counts.total(), **{k: result[k] for k in ("ok", "q", "unknown", "same_start", "same_ends")}}


def carry(lines: list[tuple[str, tuple[str, ...]]], mode: str) -> dict:
    count = Counter()
    for _loc, words in lines:
        current = [options(w, mode) for w in words]
        live = set(POINTERS)
        for paths in current:
            live = {next_pointer(p, len(x)) for p, x in paths if p in live}
        count["lines"] += 1
        count["multi_lines"] += len(words) > 1
        if live:
            count["whole"] += 1
            if len(words) > 1:
                count["multi"] += 1
                count["longest"] = max(count["longest"], len(words))
        for index, (left, right) in enumerate(pairwise(current)):
            if not left:
                continue
            ends = {next_pointer(p, len(x)) for p, x in left}
            starts = {p for p, _ in right}
            good = bool(ends & starts)
            count["left"] += 1
            count["both"] += bool(right)
            count["join"] += good
            if words[index] in ("qokain", "qokaiin"):
                count["dare"] += 1
                count["dare_join"] += good
    return {
        k: count[k]
        for k in ("lines", "multi_lines", "whole", "multi", "longest", "left", "both", "join", "dare", "dare_join")
    }


def run(folder: Path, root: Path) -> None:
    folder.mkdir(exist_ok=True, parents=True)
    verify_table(root)
    local(folder)
    examples(folder)
    saved = [r for r in read_tsv(root / "trim.tsv")]
    flexible = [r for r in read_tsv(root / "words.tsv") if r["model"] == "one"]
    records = []
    differences = []
    for src in ("zl", "it"):
        data = list(sample(src))
        for n, fold in enumerate(("even", "odd")):
            lines = [(loc, words) for loc, f, words in data if f == n]
            counts = Counter(w for _, words in lines for w in words)
            assert all(options(w, "two") == options(w, "enumerated") for w in counts)
            results = {mode: score(counts, mode) for mode in ("one", "two", "free")}
            ref = next(r for r in saved if r["src"] == src and r["fold"] == fold)
            ref_free = next(r for r in flexible if r["src"] == src and r["fold"] == fold)
            assert results["one"] == {k: int(ref[k]) for k in results["one"]}
            assert all(results["free"][k] == int(ref_free[k]) for k in ("ok", "q"))
            assert results["two"]["same_start"] == results["two"]["same_ends"] == 0
            for mode, summary in results.items():
                stat = {"src": src, "fold": fold, "mode": mode, **summary, **carry(lines, mode)}
                records.append(stat)
                print(*stat.values(), flush=True)
            for w, freq in counts.most_common():
                a, b = options(w, "one"), options(w, "two")
                if a != b:
                    differences.append(
                        {
                            "src": src,
                            "fold": fold,
                            "word": w,
                            "count": freq,
                            "before": len(a),
                            "after": len(b),
                            "gain": freq * (bool(b) - bool(a)),
                        }
                    )
    write(folder / "look_counts.tsv", records)
    write(folder / "look_changes.tsv", differences)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--source", type=Path, default=PROJECT)
    args = parser.parse_args()
    run(args.out, args.source / "data" / "results" / "2026-12-17_pointer_cost")
