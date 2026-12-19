"""
Upper bounds after permuting every unused letter on the ad uno card.
"""

import ctypes
import tempfile
import subprocess
import numpy as np
from read54 import ABC
from common import write
from pathlib import Path
from read54 import SHORT
from read54 import cycle
from common import output
from check54 import CHOSEN
from check54 import TARGET
from same_book import SEED
from local54 import ITALIAN
from bodies_next import show
from same_book import SELECT
from patterns import references
from itertools import permutations

TAGS = ("q", "ag", "o", "either", "two", "three")


def build(tmp):
    file = Path(tmp) / "limit.so"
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
            str(file),
        ],
        check=True,
    )
    lib = ctypes.CDLL(str(file))
    func = lib.upper
    func.argtypes = [
        ctypes.c_char_p,
        ctypes.c_int,
        ctypes.c_void_p,
        ctypes.c_int,
        ctypes.c_int,
        ctypes.c_int,
        ctypes.c_int,
        ctypes.c_void_p,
    ]
    func.restype = None

    def score(data, keys):
        result = np.empty((len(keys), 17, 6), dtype=np.int32)
        func(data, len(data), keys.ctypes.data, len(keys), *(ABC.index(c) for c in "ago"), result.ctypes.data)
        return result

    return score


def names():
    free = sorted(set(ABC) - set(TARGET))
    assert len(free) == 8
    for new in permutations(free):
        yield CHOSEN.translate(str.maketrans("".join(free), "".join(new)))


def control(score, labels, keys, book):
    assert show(bytes(range(17))) == ABC and SHORT.home == 1
    assert {i for i, (_, _, u) in enumerate(SHORT.marks) if u.startswith("k")} == {0, 11, 15}
    assert CHOSEN[11] + CHOSEN[15] + CHOSEN[8] == "gao"
    size = 0
    for j in (0, 129, 302, -1, labels.index(CHOSEN)):
        raw = book[:420] + book[110257:110272] + book[-115:]
        text = show(raw)
        marks = score(raw, keys[[j]])[0]
        for s in range(1, 69):
            state = s, 1
            r = (53 - s) % 17
            hits = []
            events = SHORT.walk(text, False, state, labels[j])
            for i, (before, c, p, ring, u, state) in enumerate(events):
                if ring != 1:
                    continue
                hits.append(i)
                under = cycle(53 + before[1] - before[0])
                assert p == under and (u != "qokar" or c == "o")
                if i + 1 < len(text) and u == "qo":
                    following = SHORT.turn(state, text[i + 1], labels[j])[2]
                    assert following.startswith("k") == (text[i + 1] in "ag")
            assert marks[r, 0] == len(hits)
            assert marks[r, 1] == sum(i + 1 < len(text) and text[i + 1] in "ag" for i in hits)
            assert marks[r, 2] == sum(text[i] == "o" for i in hits)
            assert marks[r, 3] == sum(text[i] == "o" or (i + 1 < len(text) and text[i + 1] in "ag") for i in hits)
            size += 1
    print(size, "physical paths match", flush=True)


def run(folder):
    labels = list(names())
    assert len(labels) == len(set(labels)) == 40320
    keys = np.array([[names_.index(c) for c in ABC] for names_ in labels], dtype=np.uint8)
    book = next(t for b, t in references() if b == ITALIAN)
    _, lo, hi = SELECT["ad"]
    rng = np.random.default_rng(SEED + 2)
    rows = []
    with tempfile.TemporaryDirectory() as tmp:
        score = build(tmp)
        control(score, labels, keys, book)
        for part, b in (("before", book[: lo - 1000]), ("after", book[hi + 1000 :])):
            for sample, text in (
                ("real", b),
                ("shuffled", rng.permutation(np.frombuffer(b, dtype=np.uint8)).tobytes()),
            ):
                stats = score(text, keys)
                assert np.all(stats[:, :, 0].sum(axis=1) == len(text)) and np.all(stats[:, :, 0] > 4)
                for i, tag in enumerate(TAGS[1:], 1):
                    upper = stats[:, :, i] / (stats[:, :, 0] - 4)
                    j, r = map(int, np.unravel_index(upper.argmax(), upper.shape))
                    rows.append(
                        {
                            "part": part,
                            "sample": sample,
                            "n": len(text),
                            "test": tag,
                            "cases": upper.size,
                            "median": f"{np.median(upper):.8f}",
                            "maximum": f"{upper[j,r]:.8f}",
                            "names": labels[j],
                            "residue": r,
                            "hits": int(stats[j, r, i]),
                            "visits": int(stats[j, r, 0]),
                        }
                    )
                print(part, sample, [r["maximum"] for r in rows[-5:]], flush=True)
    write(folder / "same_letters.tsv", rows)


if __name__ == "__main__":
    run(output(__doc__))
