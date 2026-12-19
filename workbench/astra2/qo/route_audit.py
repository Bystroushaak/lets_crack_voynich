"""Check complete sets of four-route placements against a left-to-right enumeration."""

import random
import argparse
import numpy as np
from common import write
from pathlib import Path
from exit_states import ANY
from exit_states import EXITS
from exit_states import FLAGS
from exit_states import JOINS
from four_routes import plant
from exit_states import locate
from exit_states import verify
from collections import Counter
from four_routes import examples
from four_routes import collected
from four_routes import signature

SEED = 1085217


def canonical(path):
    rename = {}
    return tuple((p, n, rename.setdefault(k, len(rename))) for p, n, k in path)


def literal(text, limits):
    low, high, flags = limits
    need = np.cumsum([3 + g for g in reversed(low)])[::-1].tolist()
    max_end = len(text)
    answer = set()
    seen = [[] for _ in range(4)]
    path = []
    edges = {}

    def visit(i, p, used):
        free = max_end - p - need[i]
        if free < 0:
            return
        prev = path[-1][2] if i > 0 and i - 1 in JOINS else None
        for k in range(min(used + 1, 4)):
            if prev in edges and k != edges[prev]:
                continue
            earlier = seen[k]
            if earlier:
                place, n, _ = earlier[0]
                if n > 2 + free or text[place : place + n] != text[p : p + n]:
                    continue
                choices = (n,)
            else:
                choices = range(2, min(6, 2 + free) + 1)
            for n in choices:
                c = text[p + n]
                if any(
                    (EXITS[i][0] != EXITS[j][0] and c == text[a + s])
                    or ((flags[i] and flags[j] or EXITS[i] == EXITS[j]) and c != text[a + s])
                    for a, s, j in earlier
                ):
                    continue
                new_edge = prev is not None and prev not in edges
                if new_edge:
                    edges[prev] = k
                path.append((p, n, k))
                earlier.append((p, n, i))
                if i == 16:
                    key = tuple(path)
                    assert key not in answer
                    answer.add(key)
                else:
                    for delay in range(low[i], high[i] + 1):
                        visit(i + 1, p + n + 1 + delay, max(k + 1, used))
                earlier.pop()
                path.pop()
                if new_edge:
                    del edges[prev]

    for p in range(1, len(text) - need[0] + 1):
        visit(0, p, 0)
    return answer


def trials():
    rng = np.random.default_rng(SEED)
    gen = random.Random(SEED)
    for mode in ("plain", "same_head", "same_body", "at_bounds", "corrupt", "random"):
        for i, example in enumerate(examples()):
            gaps = [0 if j in JOINS else gen.randint(1, 3) for j in range(16)] + [0]
            grow = [
                g + int(bool(g) and (mode in ("at_bounds", "corrupt", "random") and j == i % 16))
                for j, g in enumerate(gaps)
            ]
            limits = (gaps, grow, FLAGS)
            sizes = [2, 2, 2, 2]
            if mode == "at_bounds":
                sizes[i % 4] = 3 + i % 4
            data, trail = plant(rng, example, limits, i % 2, sizes)
            raw = bytearray(data)
            if mode == "same_head":
                for p, n, k in trail:
                    raw[p] = 0
            elif mode == "same_body":
                for p, n, k in trail:
                    if k in (0, 1):
                        raw[p : p + n] = bytes([0, 5])
            elif mode == "corrupt":
                raw[trail[(3 * i) % 17][0]] = 16
            elif mode == "random":
                raw = bytearray(gen.choices(range(6), k=len(raw) + 1))
            if mode in ("plain", "same_head", "same_body", "at_bounds"):
                verify(bytes(raw), trail, limits, ANY, False, 4, 3)
            yield mode, i, bytes(raw), limits


def run(folder):
    totals = []
    for mode, i, text, limits in trials():
        expected = literal(text, limits)
        paths, _ = locate(text, limits, ANY, cap=4, capacity=60000)
        actual = set()
        records = Counter()
        for row in paths:
            path = tuple(map(tuple, row.tolist()))
            verify(text, path, limits, ANY, False, 4, 3)
            key = canonical(path)
            assert key not in actual, (mode, i, key)
            actual.add(key)
            records[signature(text, path)] += 1
        assert expected == actual, (mode, i, len(expected), len(actual), next(iter(expected ^ actual)))
        if expected:
            # This also checks the grouping code against all uncompressed paths.
            compressed = collected(text, limits)
            assert records == {k: v[0] for k, v in compressed.items()}
        totals.append({"mode": mode, "trial": i, "distinct": len(actual), "groups": len(records)})
        if i == 21:
            print(mode, sum(r["distinct"] for r in totals if r["mode"] == mode), flush=True)
    assert len(totals) == 132
    assert min(r["distinct"] for r in totals) == 0 and max(r["distinct"] for r in totals) > 1
    write(folder / "route_audit.tsv", totals)
    print("All", len(totals), "sets agree,", sum(r["distinct"] for r in totals), "distinct placements")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    opts = parser.parse_args()
    opts.out.mkdir(exist_ok=True, parents=True)
    run(opts.out)
