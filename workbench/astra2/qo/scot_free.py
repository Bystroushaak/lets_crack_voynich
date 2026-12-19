"""
Read f108v.40 with one anchored q and a fresh choice of cut on every stroke.
"""

import ctypes
import random
import tempfile
import subprocess
import numpy as np
from scot_line import Q
from common import steps
from common import write
from pathlib import Path
from common import output
from scot_line import HOME
from scot_line import LEFT
from scot_line import LINE
from scot_line import SPAN
from grid_audit import grid
from scot_line import TARGET
from scot_line import as_key
from scot_line import splits
from scot_line import LETTERS
from scot_line import contacts
from collections import Counter
from functools import lru_cache
from scot_line import reference

FORWARD = "".join(LINE[2:])
BACK = "".join(LEFT) + "q"
WIDTH = 70
SIZE = 2 * WIDTH + 22
BUDGET = 500_000_000
SEED = 1084012
FIXED = (3, 7, 10)
REMAIN = tuple(sum({1 << len(cuts) for cuts in splits(LINE[2][j:])}) for j in range(7))


@lru_cache(None)
def kernel():
    with tempfile.TemporaryDirectory(prefix="astra2-line-") as work:
        source = Path(__file__).with_suffix(".cpp")
        so = Path(work) / "scot.so"
        subprocess.run(
            ["g++", "-std=c++17", "-O3", "-Wall", "-Wextra", "-Werror", "-fPIC", "-shared", str(source), "-o", str(so)],
            check=True,
        )
        module = ctypes.CDLL(str(so))
    integer = ctypes.c_int
    array = ctypes.c_void_p
    module.scot.argtypes = [
        array,
        array,
        integer,
        integer,
        integer,
        integer,
        integer,
        integer,
        array,
        array,
        ctypes.c_uint64,
        array,
    ]
    module.scot.restype = integer
    return module


@lru_cache(None)
def matrix(h):
    """
    Enumerate contacts directly on the 68 places, recording lengths in either direction.
    """
    cells = grid()
    assert [i for i, c in enumerate(FORWARD) if c == "q"] == [0, 7, 14, 21, 26, 32, 43]
    assert [FORWARD[:n] for n in range(1, 8) if FORWARD[:n] in cells] == ["q", "qo", "qok"]
    assert len(BACK) < len(FORWARD) < SPAN
    a = np.zeros((len(BACK) + len(FORWARD), 17, 20), dtype=np.uint32)
    go = steps(h - 1, 0)[0]
    for w in {FORWARD[i:j] for i in range(len(FORWARD)) for j in range(i + 1, len(FORWARD) + 1)}.union(
        BACK[i:j] for i in range(len(BACK)) for j in range(i + 1, len(BACK) + 1)
    ):
        if w not in cells:
            continue
        dgrid = np.zeros((17, 17), dtype=np.uint32)
        back = np.zeros_like(dgrid)
        for pos in range(1, 18):
            for p in range(1, 69):
                after = go[pos - 1][p - 1] + 1
                if any((r, i - 1) in cells[w] for r, i in ((1, after), (3, p), (4, p))):
                    d = (after - pos) % 17
                    assert d == (p - h) % 17
                    dgrid[pos % 17, d] = 1 << len(w)
                    back[after % 17, d] = 1 << len(w)
        for i in range(len(FORWARD)):
            if FORWARD.startswith(w, i):
                a[i, :, :17] |= dgrid
        for i in range(len(BACK)):
            if BACK.endswith(w, 0, len(BACK) - i):
                a[len(FORWARD) + i, :, :17] |= back
    a[:, :, 17] = np.sum((a[:, :, :17] != 0) * (1 << np.arange(17, dtype=np.uint32)), axis=2, dtype=np.uint32)
    return a


def split_marks(text, sizes):
    result = []
    at = 0
    for v in sizes:
        assert 0 < v < 15
        result.append(text[at : at + v])
        at += v
    assert at == len(text)
    return tuple(result)


def extract(h, text, v, target=FIXED):
    level, pos, forward, back, fixed = map(int, v[:5])
    key = {c: int(d) for c, d in zip(LETTERS, v[5:22], strict=True) if d >= 0}
    left = tuple(reversed(v[22 + WIDTH : 22 + WIDTH + back]))
    right = tuple(v[22 : 22 + forward])
    lead = "".join(LEFT[2 - level :])
    back_marks = split_marks(lead + "q", left)[:-1] if level else ()
    marks = back_marks + split_marks(FORWARD, right)
    source = text[SPAN - len(back_marks) : SPAN + forward]
    if not level:
        d = key.get(text[SPAN], next((x for x in range(17) if x not in key.values()), None))
        key[text[SPAN]] = d
        pos = (Q - d) % 17
    trace = list(contacts(h, key, pos, source, marks))
    assert "".join(marks) == lead + FORWARD
    qs = [i for i, w in enumerate(marks[len(back_marks) :]) if w[0] == "q"]
    assert fixed == int(tuple(qs[1:4]) == target)
    return {
        "level": level,
        "home": h,
        "key": as_key(key),
        "first": pos,
        "fixed": fixed,
        "source": source,
        "q_positions": " ".join(map(str, qs)),
        "cuts": "|".join(marks),
    }, trace


def search(h, text, locked=False, mandatory=False, all_stages=False, capacity=0, budget=BUDGET, target=FIXED):
    assert len(text) == 2 * SPAN
    assert len(target) == 3 and all(3 <= b - a <= 7 for a, b in zip((0,) + target, target))
    guard = np.array(target + REMAIN, dtype=np.int32)
    coded = np.array([LETTERS.index(c) for c in text], dtype=np.int32)
    out = np.full((capacity, SIZE), -1, dtype=np.int32)
    totals = np.zeros(7, dtype=np.uint64)
    first = len(LEFT[1]) + 1
    board = matrix(h)
    saved = kernel().scot(
        board.ctypes.data,
        coded[SPAN:].ctypes.data,
        len(FORWARD),
        len(BACK),
        first,
        capacity,
        int(locked) + 2 * int(all_stages),
        int(mandatory),
        out.ctypes.data,
        totals.ctypes.data,
        budget,
        guard.ctypes.data,
    )
    if saved < 0:
        raise RuntimeError((saved, h, totals.tolist()))
    if capacity:
        count = int(totals[1:4].sum() if all_stages else totals[3])
        assert saved == count, (saved, count)
    return tuple(map(int, totals)), out[:saved]


def data(before, after):
    return before[-SPAN:] + (TARGET + after)[:SPAN]


def plant(h):
    """
    Manufacture a complete test from explicit marked spokes and an independent permutation.
    """
    rng = random.Random(SEED + h)
    key = dict(zip(LETTERS, rng.sample(range(17), 17), strict=True))
    name = {d: c for c, d in key.items()}
    at = rng.randrange(68)
    moves = steps(h - 1, 0)[0]
    texts = []
    cuts = []
    cells = grid()

    @lru_cache(None)
    def choices(tail):
        return tuple(
            tail[:j] for j in range(1, len(tail) + 1) if tail[:j] in cells and (j == len(tail) or choices(tail[j:]))
        )

    for word in LINE:
        message = ""
        t = 0
        while t < len(word):
            u = rng.choice(choices(word[t:]))
            r, j = rng.choice(sorted(cells[u]))
            p = (j - at + h - 1) % 68 if r == 1 else j
            at = moves[at][p]
            if r == 1:
                assert at == j
            message += name[(p + 1 - h) % 17]
            cuts.append(u)
            t += len(u)
        texts.append(message)
    prefix = "".join(texts[:2])
    rest = "".join(texts[2:])
    return prefix.rjust(SPAN, "a") + rest.ljust(SPAN, "b"), prefix + rest, "|".join(cuts)


def checks():
    for h in HOME:
        fake, msg, cuts = plant(h)
        counts, proof = search(h, fake, capacity=35000)
        assert counts[3] > 0
        found = False
        for line in proof:
            row, _ = extract(h, fake, line)
            if row["source"] == msg and row["cuts"] == cuts:
                found = True
                break
        assert found
        assert search(h, "a" * (2 * SPAN))[0][1:] == (0,) * 6
    print("All 17 planted whole lines recovered with their exact cuts. Constant-letter controls rejected.", flush=True)


def scot(folder, text):
    rows = []
    proofs = []
    trails = []
    for h in HOME:
        fixed, _ = search(h, text, locked=True)
        counts, paths = search(h, text, all_stages=True, capacity=50000)
        assert fixed[1:4] == counts[4:]
        mandatory, _ = search(h, text, mandatory=True)
        rows.append(
            {
                "home": h,
                "nodes": counts[0],
                "eight": counts[1],
                "nine": counts[2],
                "ten": counts[3],
                "fixed": counts[4],
                "q_eight": mandatory[1],
                "q_nine": mandatory[2],
                "q_ten": mandatory[3],
            }
        )
        for line in paths:
            record, path = extract(h, text, line)
            case = len(proofs) + 1
            proofs.append(dict(case=case, **record))
            trails.extend(dict(case=case, **v) for v in path)
        print(h, counts, mandatory[1:4], flush=True)
    fixed = [r for r in proofs if r["fixed"]]
    assert len(fixed) == 2 and all(r["level"] == 0 and r["home"] == 1 for r in fixed)
    assert len({q["key"] for q in fixed}) == 1
    assert {q["source"] for q in fixed} == {"mcuedamhabentcorriumcumfilloute"}
    for record in fixed:
        steps_ = [r for r in trails if r["case"] == record["case"]]
        conflict = [(r["before"], r["p"], r["input"], r["mark"]) for r in (steps_[3], steps_[10])]
        assert conflict == [(46, 8, "e", "qo"), (46, 8, "e", "q")]
    write(folder / "scot_free.tsv", rows)
    write(folder / "scot_paths.tsv", proofs)
    write(folder / "scot_trails.tsv", trails)
    print("All stages", Counter(r["level"] for r in proofs), flush=True)


def run(folder):
    before, after = reference(folder)
    checks()
    scot(folder, data(before, after))


if __name__ == "__main__":
    run(output(__doc__))
