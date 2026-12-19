"""
Try one extra movement at spaces or one constant different start after q.
"""

import ctypes
import random
import tempfile
import subprocess
import numpy as np
from common import write
from pathlib import Path
from common import output
from eight import LETTERS
from itertools import product
from bodies_next import read_tsv
from itertools import permutations

SEED = 844116


def make(build):
    dll = Path(build) / "angle.so"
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
    func = ctypes.CDLL(str(dll)).change_home
    func.argtypes = [ctypes.c_int] * 5 + [ctypes.c_void_p] * 3 + [ctypes.c_int, ctypes.c_void_p]
    func.restype = None
    return func


def arms(phrase):
    assert phrase.startswith("qo") and not phrase.startswith("qo k")
    text = phrase.replace("ch", "C")
    assert set(text[1:]) <= set(LETTERS + " ")
    return tuple(
        tuple(17 if c == " " else LETTERS.index(c) for c in text[len(q) :])
        for q in ("q", "qo", "qok")
        if text.startswith(q)
    )


def compile_rows(strings, n=8, decoder=arms):
    levels = [set() for _ in range(n)]
    for phrase in strings:
        full = decoder(phrase)
        for k in range(n):
            trimmed = []
            for trail in full:
                end = next((i for i, j in enumerate(trail) if j != 17 and j > k), len(trail))
                path = trail[:end]
                if not any(j != 17 for j in path):
                    break
                trimmed.append(path)
            else:
                if any(k in t for t in trimmed):
                    levels[k].add(tuple(trimmed))
    raw = []
    for k, jobs in enumerate(levels):
        for test in sorted(jobs, key=lambda p: (len(p), -sum(map(len, p)), p)):
            raw.extend((k, len(test)))
            for path in test:
                raw.extend((len(path), *path))
    return len(levels), sum(map(len, levels)), np.array(raw, dtype=np.int32)


def solve(func, prepared, start, gap, fixed=-1, all_keys=None):
    depth, n, data = prepared
    detail = np.empty((0 if all_keys is None else 4096, depth), dtype=np.int32)
    saved = np.full((depth, depth), -1, dtype=np.int32)
    result = np.zeros(depth, dtype=np.uint64)
    func(
        n,
        depth,
        start,
        gap,
        fixed,
        data.ctypes.data,
        result.ctypes.data,
        saved.ctypes.data,
        len(detail),
        detail.ctypes.data,
    )
    if all_keys is not None:
        assert result[-1] <= len(detail)
        all_keys.extend(tuple(map(int, row)) for row in detail[: int(result[-1])])
    return list(map(int, result)), tuple(map(int, saved[-1, :depth]))


def read(key, phrase, start, gap):
    for trail in arms(phrase):
        angle = start
        for c in trail:
            angle = (angle + (gap if c == 17 else key[c])) % 17
            if c != 17 and angle == 0:
                break
        else:
            return True
    return False


def control(func):
    rng = random.Random(SEED)
    for k in range(1, 5):
        cases = []
        for _ in range(14):
            first = "qo" + "".join(rng.choices(LETTERS[:k], k=5))
            second = "".join(rng.choices(LETTERS[:k], k=6))
            cases.append(first + " " + second)
        compiled = compile_rows(cases, k)
        for s, g in ((1, 0), (0, 1), (3, 7)):
            count, first = solve(func, compiled, s, g)
            brute = [v for v in permutations(range(17), k) if all(read(v, w, s, g) for w in cases)]
            assert count[-1] == len(brute) and (not brute or brute[0] == first)
    for s, g in product((0, 1, 7), (0, 1, 15)):
        key = tuple(rng.sample(range(17), 4))
        planted = []
        while len(planted) < 18:
            first = "qo" + "".join(rng.choices(LETTERS[:4], k=5))
            other = "".join(rng.choices(LETTERS[:4], k=8))
            text = first + " " + other
            if read(key, text, s, g):
                planted.append(text)
        assert solve(func, compile_rows(planted, 4), s, g)[0][-1] > 0
    print("12 exhaustive checks and nine feasible sets passed", flush=True)


def run(folder):
    with tempfile.TemporaryDirectory() as temp:
        f = make(temp)
        control(f)
        rows = []
        for tag in ("sites", "front"):
            strings = sorted({r["words"] for r in read_tsv(folder / f"eight_{tag}.tsv")})
            matrix = compile_rows(strings)
            for name, start, gap, fixed in (("normal", 0, 0, 1), ("space", 0, 1, -1), ("after", 1, 0, -1)):
                values, key = solve(f, matrix, start, gap, fixed)
                if values[-1]:
                    assert all(read(key, w, start, gap) for w in strings)
                row = {
                    "sample": tag,
                    "rule": name,
                    "start": start,
                    "gap": gap,
                    "patterns": len(strings),
                    "passes": values[-1],
                    "levels": " ".join(map(str, values)),
                    "first": " ".join(map(str, key)) if values[-1] else "",
                }
                rows.append(row)
                print(row, flush=True)
        write(folder / "eight_motion.tsv", rows)


if __name__ == "__main__":
    run(output(__doc__))
