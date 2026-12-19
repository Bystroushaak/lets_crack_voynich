"""
Scan full folded books, with and without the original boundaries. Keep the sequence of pointer contacts fixed.
"""

import numpy as np
from common import write
from pathlib import Path
from common import output
from common import latin17
from common import sources
from common import readings
from word_forms import SEED
from itertools import product
from typing import NamedTuple
from look_check import options
from look_min import signature
from collections import Counter
from functools import lru_cache
from look_source import LETTERS
from look_source import LANGUAGES
from itertools import combinations
from collections.abc import Iterator

WORDS = {"Y": "ykedy", "S": "qokedy", "L": "qokeedy", "N": "qokain"}
SITES = {
    "YS": "f39v.4",
    "SS": "f75v.14",
    "LL": "f75r.38",
    "SL": "f75r.38",
    "LS": "f75r.38",
    "LY": "f84v.18",
    "SSS": "f79v.19",
    "LLL": "f108v.40",
    "LLSSL": "f75r.38",
    "SSSN": "f75r.13",
}
MODES = ("normal", "drop_first", "drop_q")
ASSIGN = ("arm", "offset", "shared")
Point = tuple[int, int]
Trace = tuple[Point, ...]


class Job(NamedTuple):
    name: str
    mode: str
    path: Trace
    sizes: tuple[int, ...]


def contact(letter: str, mode: str) -> Trace:
    w = WORDS[letter]
    ink = w.removeprefix("q") if mode == "drop_q" else w
    paths = options(ink, "free")
    if len(paths) != 1:
        return ()
    ((p, x),) = paths
    assert options(ink, "two") == paths
    start = int(mode == "drop_first")
    return tuple(((p - i - 1) % 4, v - 1) for i, v in enumerate(x) if i >= start)


def jobs() -> Iterator[Job]:
    for text, where in SITES.items():
        page = where.split(".")[0]
        for src in readings(page):
            line = next(row for row in sources.page(page, reading=src).lines() if row[0].locus == where)
            assert " " + " ".join(WORDS[c] for c in text) + " " in " " + " ".join(t.written for t in line) + " "
        for mode in MODES:
            blocks = [contact(c, mode) for c in text]
            if not all(blocks):
                continue
            yield Job(text, mode, sum(blocks, ()), tuple(map(len, blocks)))


@lru_cache(None)
def settings(trace: Trace) -> set[tuple[int, ...]]:
    """One additive shift modulo 17 per pointer. Absorb the first shift into the unknown alphabet."""
    return {
        signature((x + delta[p]) % 17 for p, x in trace)
        for abc in product(range(17), repeat=3)
        for delta in [(0, *abc)]
    }


def same_arm_candidates(a: np.ndarray, trace: Trace) -> np.ndarray:
    n = len(a) - len(trace) + 1
    if n <= 0:
        return np.empty(0, dtype=np.int32)
    pairs = [(i, j) for i, j in combinations(range(len(trace)), 2) if trace[i][0] == trace[j][0]]
    first = {}
    tests = []
    for i, point in enumerate(trace):
        if point in first:
            tests.append((first[point], i))
        else:
            first[point] = i
    assert tests
    i, j = tests[0]
    v = np.flatnonzero(a[i : i + n] == a[j : j + n]).astype(np.int32)
    for i, j in tests[1:]:
        v = v[a[v + i] == a[v + j]]
        if not len(v):
            return v
    for i, j in pairs:
        if trace[i] != trace[j]:
            v = v[a[v + i] != a[v + j]]
            if not len(v):
                return v
    return v


def planted(tests: list[Job]) -> None:
    rng = np.random.default_rng(SEED + 2)
    for job in tests:
        path = job.path
        for _ in range(5):
            rotations = rng.integers(0, 17, 4)
            names = rng.permutation(17)
            shifted = np.array([names[(x + rotations[p]) % 17] for p, x in path])
            assert signature(shifted) in settings(path) and list(same_arm_candidates(shifted, path)) == [0]
            uniform = np.array([names[x] for _, x in path])
            assert signature(uniform) == signature(x for p, x in path) and signature(uniform) in settings(path)
            broken = uniform.copy()
            pair = next((i, j) for i, j in combinations(range(len(path)), 2) if path[i] == path[j])
            broken[pair[0]] = (broken[pair[1]] + 1) % 17
            assert not len(same_arm_candidates(broken, path))
            perm = rng.permutation(17)
            free = np.array([perm[(p * 3 + x * 5) % 17] for p, x in path])
            assert list(same_arm_candidates(free, path)) == [0]
    print("All contact traces independently replayed and damaged.", len(tests), flush=True)


def complete(lang: str, name: str, rng: np.random.Generator):
    tokens = [w for row in sources.corpora.words(lang, tokenizer="model", only=name) for w in row]
    save = {w: bytes(latin17.fold(w)) for w in set(tokens)}
    encoded = [save[w] for w in tokens if save[w]]
    data = b"".join(encoded)
    lengths = np.array(list(map(len, encoded)), dtype=np.int32)
    sizes = np.zeros(len(data) + 1, dtype=np.int32)
    sizes[np.cumsum(lengths) - lengths] = lengths
    a = np.frombuffer(data, dtype=np.uint8)
    yield "ordered", a, sizes
    yield "shuffled", rng.permutation(a), sizes


def score(a: np.ndarray, sizes: np.ndarray, job: Job) -> tuple[Counter, dict[str, int]]:
    n = len(job.path)
    pos = same_arm_candidates(a, job.path)
    matched = np.ones(len(pos), dtype=bool)
    off = 0
    for size in job.sizes:
        matched &= sizes[pos + off] == size
        off += size
    totals = Counter()
    example = {}
    normal = signature(x for p, x in job.path)
    shifts = settings(job.path)
    for i, bounded in zip(pos, matched, strict=True):
        offset = int(i)
        sig = signature(a[offset : offset + n])
        for kind in ASSIGN:
            if kind == "offset" and sig not in shifts:
                break
            if kind == "shared" and sig != normal:
                break
            totals[kind] += 1
            example.setdefault(kind, offset)
            if bounded:
                totals[kind + "_words"] += 1
                example.setdefault(kind + "_words", offset)
    return totals, example


def run(folder: Path) -> None:
    tests = list(jobs())
    planted(tests)
    rng = np.random.default_rng(SEED)
    by = {}
    sites = []
    size = Counter()
    for lang in LANGUAGES:
        for book in sources.corpora.texts(lang):
            for condition, a, lengths in complete(lang, book.name, rng):
                size[condition] += len(a)
                for job in tests:
                    total, examples = score(a, lengths, job)
                    total["windows"] += max(0, len(a) - len(job.path) + 1)
                    by.setdefault((job, condition), Counter()).update(total)
                    for kind, i in examples.items():
                        sites.append(
                            {
                                "book": book.name,
                                "sample": condition,
                                "trace": job.name,
                                "mode": job.mode,
                                "policy": kind,
                                "index": i,
                                "input": "".join(LETTERS[x] for x in a[i : i + len(job.path)]),
                                "context": "".join(LETTERS[x] for x in a[max(0, i - 8) : i + len(job.path) + 8]),
                            }
                        )
        print("Done", lang, size["ordered"], flush=True)
    assert size["ordered"] == size["shuffled"] == 9757203
    rows = []
    for (job, group), stats in by.items():
        info = {
            "site": SITES[job.name],
            "trace": job.name,
            "mode": job.mode,
            "sample": group,
            "sizes": " ".join(map(str, job.sizes)),
            "windows": stats["windows"],
            **{k + s: stats[k + s] for k in ASSIGN for s in ("", "_words")},
        }
        if job.name == "YS" or group == "ordered" and job.mode == "normal":
            print(*info.values(), flush=True)
        rows.append(info)
    write(folder / "look_stream.tsv", rows)
    write(folder / "look_stream_sites.tsv", sites)


if __name__ == "__main__":
    run(output(__doc__))
