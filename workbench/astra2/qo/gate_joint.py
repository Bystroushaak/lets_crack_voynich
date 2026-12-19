"""
Find a common read length at every top position, including line turns.
Supply the allowed initial positions after a leading run of ordinary words.
"""

import ctypes
import random
import argparse
import tempfile
import subprocess
import numpy as np
from common import write
from pathlib import Path
from gate_break import ALL
from gate_copy import Lift
from gate_copy import SEED
from gate_seam import Pair
from zero_words import ABC
from common import capacity
from gate_break import Test
from gate_break import shift
from gate_break import terms
from gate_chain import groups
from itertools import product
from read_gate import SPECIAL
from gate_refit import offsets
from zero_test import mappings
from collections import Counter
from gate_break import extended
from gate_extend import Setting
from anchor_spokes import PIECES
from bodies_next import read_tsv
from zero_words import consensus

FULL = (1 << 17) - 1
ANY = np.arange(68, dtype=np.uint8)[None, :]


def binary(root):
    lib = Path(root) / "joint.so"
    source = Path(__file__).with_suffix(".cpp")
    subprocess.run(
        [
            "g++",
            "-std=c++17",
            "-Wall",
            "-Wextra",
            "-Werror",
            "-O3",
            "-march=native",
            "-shared",
            "-fPIC",
            str(source),
            "-o",
            str(lib),
        ],
        check=True,
    )
    func = ctypes.CDLL(str(lib)).gate_joint
    i = ctypes.c_int

    def ptr(t):
        return np.ctypeslib.ndpointer(dtype=t, flags="C_CONTIGUOUS")

    func.argtypes = [i, i, ptr(np.int32), ptr(np.int8), ptr(np.int32), i, ptr(np.uint8), ptr(np.uint8)]
    func.restype = i
    return func


def query(f, idx, routes, allow, maps=ANY):
    out = np.empty(68, dtype=np.uint8)
    assert routes.shape == (idx[-1], 4) and len(allow) + 1 == len(idx)
    assert maps.shape == (len(maps), 68)
    i = f(len(allow), len(routes), idx, routes, allow, len(maps), maps, out)
    assert -1 <= i < len(maps)
    if i < 0:
        return i, ()
    assert max(out) < 4
    return i, tuple(map(int, out))


def accepts(path, allowed, v):
    seen = {v[j] for j in range(len(v)) if (allowed >> (j % 17)) & 1}
    for r in path:
        seen = {v[r[x]] for x in seen if r[x] >= 0}
        if not seen:
            return False
    return True


def controls(f):
    rng = random.Random(SEED + 774)
    count = Counter()
    for n in range(1, 6):
        for k in range(80):
            pattern = tuple(range(n)) + tuple(rng.randrange(n) for _ in range(68 - n))
            values = tuple(rng.randrange(4) for _ in range(n))
            key = tuple(values[p] for p in pattern)
            ps = []
            for _ in range(6):
                s = rng.randrange(68)
                m = 1 << (s % 17) if k % 4 == 0 else FULL if k % 4 == 2 else rng.randrange(1 << 17)
                if k % 3 == 0:
                    m |= 1 << (s % 17)
                r = []
                for _ in range(rng.randint(1, 6)):
                    t = [rng.randrange(-28, 68) for _ in range(4)]
                    if k % 3 == 0:
                        t[key[s]] = rng.randrange(68)
                        s = t[key[s]]
                    r.append(tuple(t))
                ps.append((tuple(r), m))
            if k % 3 == 0:
                assert all(accepts(r, m, key) for r, m in ps)
            candidates = [pattern, (0,) * 68, tuple(j % 2 for j in range(68))]
            rng.shuffle(candidates)
            expect = -1
            for i, pat in enumerate(candidates):
                all_keys = (tuple(v[q] for q in pat) for v in product(range(4), repeat=max(pat) + 1))
                if any(all(accepts(r, m, a) for r, m in ps) for a in all_keys):
                    expect = i
                    break
            got, w = query(
                f,
                offsets(len(r) for r, m in ps),
                np.array([t for r, m in ps for t in r], np.int8),
                np.array([m for r, m in ps], np.int32),
                np.array(candidates, np.uint8),
            )
            assert expect == got
            if got >= 0:
                assert all(accepts(r, m, w) for r, m in ps)
                assert len(set(zip(candidates[got], w, strict=True))) == len(set(candidates[got]))
            count[got >= 0] += 1
    assert min(count.values()) > 40
    print("Small", count, flush=True)


def sequences(folder, old):
    pairs = []
    whole = set()
    for r in read_tsv(folder / "gate_break_sites.tsv"):
        if r["strict"] != "1":
            continue
        pairs.append(Pair(r["page"], r["first"], r["last"], tuple(r["left"].split()), tuple(r["right"].split())))
        if int(r["link"]):
            whole.add(r["last"])
    combined = []
    for group in extended(pairs, whole):
        seq = (group[0].left, *(p.right for p in group))
        combined.append(seq)
    assert len(pairs) == 662 and len(combined) == 609
    if old:
        connected = {(s["locus"], s["position"]) for g in capacity.runs(consensus()) for s in g[1:]}
        pieces = [(tuple(w for s in g for w in s.words),) for g in groups(folder, "full", connected)]
        assert len(pieces) == 2539
    else:
        pieces = [(tuple(r["words"].split()),) for r in read_tsv(folder / "gate_clean_runs.tsv") if int(r["add"]) == 0]
    return tuple(pieces + combined)


def cases(folder, old):
    base = mappings(ABC)
    for r in read_tsv(folder / "gate_clean_turns.tsv"):
        if r["panel"] != "equal" or not r["works"]:
            continue
        k = Setting(*(int(r[q]) for q in Setting._fields))
        row = tuple(map(int, base[k.row]))
        for s in r["works"].split():
            if old and (k.row, int(s)) not in ((199, 15), (300, 13)):
                continue
            yield k, row, int(s)


def family(k, row, d):
    possible = [
        sorted({j + 1 for r, j in PIECES[t] if r != 1 and j % 17 + 1 == q}) for t, q in zip(ABC, row, strict=True)
    ]
    assert all(possible)
    for rim in product(*possible):
        for h, g, l in product(range(4), repeat=3):
            yield Lift(rim, k.home + 17 * h, k.after, k.gap + 17 * g), d + 17 * l


def rule(test, step, segment):
    first = segment[0][0]
    assert first.startswith("q")
    cuts = []
    for t in terms(first):
        p = test.k.after
        total = [0] * len(ABC)
        for j, (w, e) in enumerate(segment):
            moves = terms(w)[0] if j else t
            if j and p == test.rim[moves[0]]:
                cuts.append(None)
                break
            for a in moves:
                total[a] -= 1
                p = shift(p, test.k.home - test.rim[a])
            p = shift(p, -test.k.gap + e * step)
        else:
            expr = (*total, -sum(total), 1, -len(segment), sum(e for w, e in segment))
            setup = (*test.rim, test.k.home, test.k.after - 1, test.k.gap, step)
            assert sum(a * b for a, b in zip(expr, setup, strict=True)) % 17 == p - 1
            cuts.append(expr)
    assert any(v is not None for v in cuts)
    return tuple(cuts + [None] * (4 - len(cuts)))


def steps(seq):
    return [
        (w, int(i + 1 < len(seq) and j + 1 == len(group))) for i, group in enumerate(seq) for j, w in enumerate(group)
    ]


def compile_one(test, step, seq):
    flow = steps(seq)
    taps = [i for i, (w, _) in enumerate(flow) if w.startswith("q")]
    now = ALL
    for w, e in flow[: taps[0] if taps else len(flow)]:
        now = test.through((w,), now)
        if e:
            now = {shift(p, step) for p in now}
    assert now
    if not taps:
        return None
    raw = tuple(rule(test, step, flow[i:j]) for i, j in zip(taps, taps[1:] + [len(flow)], strict=True))
    return raw, sum(1 << (p - 1) for p in now)


def compile_all(test, step, samples):
    chains = list(dict.fromkeys(r for s in samples if (r := compile_one(test, step, s))))
    idx = offsets(len(x) for x, t in chains)
    allowed = np.array([t for x, t in chains], np.int32)
    available = np.array([c is not None for x, _ in chains for menu in x for c in menu], np.bool_)
    expressions = np.array([c or (0,) * 21 for x, _ in chains for menu in x for c in menu], np.int32)
    return idx, allowed, available, expressions


def make(key, step, valid, matrix):
    weights = np.array([*key.row, key.home, key.after - 1, key.gap, step], np.int32)
    records = ((matrix @ weights) % 68).astype(np.int8)
    records[~valid] = -1
    return records.reshape((-1, 4))


def physical(key, step, cmd, seq, top):
    out = []
    for group in seq:
        text = []
        for w in group:
            places = []
            if w.startswith("q"):
                mark = cmd[top - 1]
                if not w.startswith(mark):
                    return None
                places.append((top - 1) % 17 + 1)
                top = key.after
                w = w[len(mark) :]
            if w:
                for slot in terms(w)[0]:
                    p = key.row[slot]
                    if not places and (p - top) % 17 == 0:
                        return None
                    places.append((p - 1) % 17 + 1)
                    circle = list(range(top, 69)) + list(range(1, top))
                    nail = circle.index(p)
                    top = circle[(circle.index(key.home) - nail) % 68]
            top = (top - 1 - key.gap) % 68 + 1
            text.append(tuple(places))
        out.append(tuple(text))
        top = (top - 1 + step) % 68 + 1
    return tuple(out)


def write_back(key, step, cmd, sequence, top):
    plain = []
    for block in sequence:
        words = []
        for slots in block:
            marks = []
            for j, a in enumerate(slots):
                if not j and (top - 1) % 17 + 1 == a:
                    marks.append(cmd[top - 1])
                    top = key.after
                else:
                    z = next(i for i, v in enumerate(key.row) if (v - 1) % 17 + 1 == a)
                    marks.append(ABC[z])
                    top = (top - 1 + key.home - key.row[z]) % 68 + 1
            top = (top - 1 - key.gap) % 68 + 1
            words.append("".join(marks))
        plain.append(tuple(words))
        top = (top - 1 + step) % 68 + 1
    return tuple(plain)


def certificate(key, step, v, samples):
    cmd = tuple(SPECIAL[a] for a in v)
    total = 0
    for seq in samples:
        for i in range(1, 69):
            slots = physical(key, step, cmd, seq, i)
            if slots is not None:
                assert write_back(key, step, cmd, slots, i) == seq
                total += 1
                break
        else:
            raise AssertionError((key, step, seq))
    return total


def run(args):
    with tempfile.TemporaryDirectory() as root:
        f = binary(root)
        controls(f)
        groups = list(cases(args.out, args.old))
        if args.row:
            groups = [r for r in groups if r[0].row == args.row]
        samples = sequences(args.out, args.old)
        results = []
        for k, rim, d in groups:
            test = Test(k, rim)
            idx, allowed, valid, matrix = compile_all(test, d, samples)
            unlimited = np.full_like(allowed, FULL)
            found = 0
            free = 0
            n = 0
            for key, step in family(k, rim, d):
                routes = make(key, step, valid, matrix)
                hit, v = query(f, idx, routes, allowed)
                cert = 0
                if hit >= 0:
                    if not found or args.verify_all:
                        cert = certificate(key, step, v, samples)
                    found += 1
                looser = hit >= 0 or query(f, idx, routes, unlimited)[0] >= 0
                free += looser
                n += 1
                results.append(
                    {
                        "row": k.row,
                        "base": d,
                        "home": key.home,
                        "after": key.after,
                        "gap": key.gap,
                        "step": step,
                        "rim": " ".join(map(str, key.row)),
                        "cases": len(samples),
                        "distinct": len(allowed),
                        "free": int(looser),
                        "passes": int(hit >= 0),
                        "checked": cert,
                        "actions": " ".join(SPECIAL[a] for a in v),
                    }
                )
            print(k.row, d, "settings", n, "free", free, "actual", found, "distinct", len(allowed), flush=True)
        if not args.row:
            assert len(results) == (4096 if args.old else 11648)
        print("All", len(results), sum(r["passes"] for r in results), sum(r["free"] for r in results))
        name = "gate_joint" + ("_full" if args.old else "") + ("_" + str(args.row) if args.row else "")
        write(args.out / (name + ".tsv"), results)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--row", type=int)
    parser.add_argument("--old", action="store_true")
    parser.add_argument("--verify-all", action="store_true")
    run(parser.parse_args())
