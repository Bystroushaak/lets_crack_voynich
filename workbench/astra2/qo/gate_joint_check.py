"""
Check the 4,096 failures using direct moves for each sign, then independent Python constraints.
After any q the ordinary tail determines the entire route to the next q.
"""

import numpy as np
from common import write
from common import output
from zero_words import ABC
from gate_copy import model
from gate_whole import exact
from zero_words import split
from read_gate import SPECIAL
from itertools import pairwise
from collections import Counter
from bodies_next import read_tsv
from gate_joint import sequences
from gate_min import reduce_paths


def break_up(seq):
    groups = []
    for i, words in enumerate(seq):
        for j, w in enumerate(words):
            if w.startswith("q"):
                groups.append([])
            if groups:
                groups[-1].append((w, i < len(seq) - 1 and j == len(words) - 1))
    return tuple(tuple(r) for r in groups)


def direct(seq, rim, h, b, g, extra):
    dest = np.full((len(rim), 4), -1, dtype=np.int8)
    for i, mark in enumerate(SPECIAL):
        if not seq[0][0].startswith(mark):
            continue
        p = b - 1
        for n, (w, edge) in enumerate(seq):
            signs = split(w if n else w[len(mark) :])
            assert signs is not None
            if n:
                q = rim[:, ABC.index(signs[0])] - 1
                bad = (p - q) % 17 == 0
                if bad.any():
                    assert bad.all()
                    break
            for sign in signs:
                finger = (rim[:, ABC.index(sign)] - 1 - p) % 68
                p = (h - 1 - finger) % 68
            p = (p - g + extra * edge) % 68
        else:
            dest[:, i] = p
    assert (dest >= 0).any(axis=1).all()
    return dest


def prepare(group, samples):
    rim = np.array([list(map(int, r["rim"].split())) for r in group], np.int16)
    h, b, g, d = (np.array([int(r[q]) for r in group], np.int16) for q in ("home", "after", "gap", "step"))
    segments = {}
    lines = []
    for seq in samples:
        path = tuple(segments.setdefault(m, len(segments)) for m in break_up(seq))
        if path:
            lines.append(path)
    values = np.stack([direct(seg, rim, h, b, g, d) for seg in segments], axis=1)
    masks = np.sum((values[0] >= 0) * np.array([1, 2, 4, 8]), axis=1).tolist()
    assert min(masks) > 0
    return tuple(segments), lines, values, masks


def incompatible(lines, masks):
    out = {}
    for i, path in enumerate(lines):
        for j, (a, b) in enumerate(pairwise(path)):
            m = masks[b]
            if m != 15:
                out.setdefault((a, m), (i, j))
    return out


def describe(segments, path, at):
    pieces = []
    for s in path[at : at + 2]:
        pieces.append(" ".join(w + (" /" if p else "") for w, p in segments[s]))
    return " | ".join(pieces)


def test(folder):
    samples = sequences(folder, True)
    prior = list(read_tsv(folder / "gate_joint_full.tsv"))
    answer = []
    hits = []
    for base in ("199", "300"):
        rows = [r for r in prior if r["row"] == base]
        seg, paths, values, masks = prepare(rows, samples)
        adj = incompatible(paths, masks)
        first = sorted({x for x, _ in adj})
        loc = {v: i for i, v in enumerate(first)}
        grouped = [(loc[a], m, k) for k, (a, m) in enumerate(adj)]
        clauses = [(x, m) for x, m in adj]
        chosen = values[:, first, :].tolist()
        unique = Counter()
        counts = Counter()
        for i, deals in enumerate(chosen):
            only = {}
            conflict = None
            pos = [tuple(sorted({q for q in menu if q >= 0})) for menu in deals]
            for j, m, k in grouped:
                if len(pos[j]) != 1:
                    continue
                q = pos[j][0]
                for v, a in only.get(q, ()):
                    if not v & m:
                        conflict = (a, k, q)
                        break
                if conflict is not None:
                    break
                only.setdefault(q, []).append((m, k))
            if conflict:
                a, k, q = conflict
                unique[(a, k)] += 1
                stage = "two"
            else:
                q = -1
                rules = tuple(sorted({sum(m << (4 * v) for v in pos[j]) for j, m, _ in grouped}, key=int.bit_count))
                if not model(rules, 68):
                    stage = "pairs"
                else:
                    chart = list(map(tuple, values[i].tolist()))
                    routes = [tuple(chart[j] for j in path) for path in paths]
                    code = exact(reduce_paths(routes), 68)[0]
                    assert not code
                    stage = "whole"
            counts[stage] += 1
            r = rows[i]
            answer.append(
                {
                    "base": base,
                    "index": i,
                    "home": r["home"],
                    "gap": r["gap"],
                    "step": r["step"],
                    "stage": stage,
                    "top": q + 1,
                }
            )
            if i % 512 == 511:
                print(base, i + 1, counts, flush=True)
        for (c1, c2), n in unique.most_common():
            i, j = adj[clauses[c1]]
            r, s = adj[clauses[c2]]
            assert not clauses[c1][1] & clauses[c2][1]
            hits.append(
                {
                    "base": base,
                    "covered": n,
                    "first": describe(seg, paths[i], j),
                    "mask1": clauses[c1][1],
                    "second": describe(seg, paths[r], s),
                    "mask2": clauses[c2][1],
                }
            )
        print(base, "total", counts, flush=True)
    write(folder / "gate_joint_check.tsv", answer)
    write(folder / "gate_joint_pairs.tsv", hits)


if __name__ == "__main__":
    test(output(__doc__))
