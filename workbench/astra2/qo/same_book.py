"""
Keep all three fitted keys. Compare every starting state off the selected reference pages.
"""

import ctypes
import tempfile
import subprocess
import numpy as np
from read54 import ABC
from line40 import KEYS
from read54 import slot
from common import write
from pathlib import Path
from read54 import SHORT
from common import output
from check54 import CHOSEN
from common import samples
from common import capacity
from line40 import ALPHABET
from local54 import ITALIAN
from bodies_next import show
from half_visible import OMIT
from itertools import product
from patterns import references

SCOT = "latin_michael_scot_liber_introductorius"
SELECT = {"ad": (ITALIAN, 110257, 110272), "item": (SCOT, 334999, 335032), "habent": (SCOT, 335018, 335054)}
COLUMNS = ("short", "middle", "long", "eligible", "qo", "qok", "qot", "qokar")
N = 1024
SEED = 665440


def make(build):
    dll = Path(build) / "actions.so"
    subprocess.run(
        [
            "g++",
            "-std=c++17",
            "-O3",
            "-shared",
            "-Wall",
            "-Wextra",
            "-Werror",
            "-fPIC",
            str(Path(__file__).with_suffix(".cpp")),
            "-o",
            str(dll),
        ],
        check=True,
    )
    func = ctypes.CDLL(str(dll)).summarize
    func.argtypes = [ctypes.c_char_p, ctypes.c_int, ctypes.c_void_p, ctypes.c_void_p]
    func.restype = None
    return func


def observed(raw):
    return [sum(raw.startswith(u, i) for i in range(len(raw) - 4)) for u in ("q", "qo", "qok", "qot", "qokar")]


def written(name, state, letters):
    if name == "ad":
        return SHORT.walk(letters, False, state, CHOSEN)
    return KEYS[name].walk(state, letters, False)


def table(name, func):
    assert show(bytes(range(17))) == ABC == ALPHABET
    home = SHORT.home if name == "ad" else KEYS[name].home
    states = tuple(product(range(1, 69), range(slot(home), 69, 17)))
    move = np.zeros((17, 272, 4), dtype=np.uint32)
    for i, c in enumerate(ABC):
        for j, state in enumerate(states):
            _, _, _, _, word, end = next(written(name, state, c))
            token = sum(("qoktar".find(z) + 1 if z in "qoktar" else 7) << (3 * n) for n, z in enumerate(word[:5]))
            code = {"q": 1, "qo": 2, "qokar": 3}.get(word, 0)
            assert ("q" in word) == bool(code)
            move[i, j] = (states.index(end), token, min(15, 3 * len(word)), code)

    def score(data):
        result = np.zeros((272, len(COLUMNS)), dtype=np.int32)
        func(data, len(data), move.ctypes.data, result.ctypes.data)
        return result

    return score, states


def verify(name, score, states, sample):
    rng = np.random.default_rng(SEED)
    for text in (sample, rng.integers(17, size=187, dtype=np.uint8).tobytes(), bytes(range(17)), b""):
        out = score(text)
        for state, row in zip(states, out, strict=True):
            pieces = [u for _, _, _, _, u, _ in written(name, state, show(text))]
            assert list(row) == [pieces.count(w) for w in ("q", "qo", "qokar")] + observed("".join(pieces)), (
                name,
                state,
                row,
                pieces,
            )
    assert score(sample)[:, 7].max() >= int(name == "ad")
    print(name, "1088 direct comparisons passed", flush=True)


def manuscript():
    for label, book in samples():
        raw = [observed("".join(w["word"] for w in row)) for row in capacity.runs(book) if row[0]["page"] not in OMIT]
        totals = np.sum(raw, axis=0)
        yield dict(sample=label, **dict(zip(COLUMNS[3:], totals, strict=True)))


def scan(name, book, func, found, details):
    _, lo, hi = SELECT[name]
    score, starts = table(name, func)
    verify(name, score, starts, book[lo:hi])
    rng = np.random.default_rng(SEED + 2)
    for section, base, b in (("before", 0, book[: lo - 1000]), ("after", hi + 1000, book[hi + 1000 :])):
        for kind, text in (("real", b), ("shuffled", rng.permutation(np.frombuffer(b, dtype=np.uint8)).tobytes())):
            for size in (len(text), N):
                scores = []
                for start in range(0, len(text) - size + 1, size):
                    vals = score(text[start : start + size])
                    if size != N:
                        for (s, h), counts in zip(starts, vals, strict=True):
                            details.append(
                                dict(
                                    key=name,
                                    section=section,
                                    sample=kind,
                                    outer=s,
                                    inner=h,
                                    **dict(zip(COLUMNS, counts, strict=True)),
                                )
                            )
                    scores.append(vals)
                counts = np.concatenate(scores, axis=0)
                den = counts[:, 3]
                assert den.min() > 0
                for idx, tag in enumerate(COLUMNS):
                    if tag == "eligible":
                        continue
                    denominator = den if idx >= 4 else counts[:, :3].sum(axis=1)
                    x = counts[:, idx] / denominator
                    j = int(x.argmax())
                    found.append(
                        {
                            "key": name,
                            "section": section,
                            "sample": kind,
                            "n": size,
                            "blocks": len(scores),
                            "field": tag,
                            "low": f"{x.min():.7f}",
                            "median": f"{np.median(x):.7f}",
                            "high": f"{x[j]:.7f}",
                            "max_at": base + (j // 272) * size,
                            "outer": starts[j % 272][0],
                            "inner": starts[j % 272][1],
                            "numerator": int(counts[j, idx]),
                            "denominator": int(denominator[j]),
                        }
                    )
        print(name, section, len(b), "real and shuffled", flush=True)


def run(folder):
    panel = list(manuscript())
    print(panel, flush=True)
    write(folder / "same_book_manuscript.tsv", panel)
    books = {k: v for k, v in references() if k in (ITALIAN, SCOT)}
    rows = []
    details = []
    with tempfile.TemporaryDirectory() as tmp:
        func = make(tmp)
        for name, (book, _, _) in SELECT.items():
            scan(name, books[book], func, rows, details)
    write(folder / "same_book.tsv", rows)
    write(folder / "same_book_starts.tsv", details)
    for row in rows:
        if row["field"] == "qok" and row["sample"] == "real":
            print(row, flush=True)


if __name__ == "__main__":
    run(output(__doc__))
