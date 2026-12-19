"""
Exclude a compulsory q at an ordinary stroke using every physical slot assignment.
"""

import random
import numpy as np
from common import write
from common import output
from zero_words import ABC
from zero_words import CORE
from zero_words import split
from inner54 import map_sites
from zero_words import options
from collections import Counter
from bodies_next import read_tsv

FULL = (1 << 17) - 1
SEED = 535317


def mappings(names):
    result = np.array([[row[c] for c in names] for row in map_sites(names)], dtype=np.uint16)
    assert np.all(np.diff(np.sort(result.astype(np.int16), axis=1), axis=1) > 0)
    return result


def lookup(n):
    """Bit h-1 is set if sum of p minus n times h vanishes modulo 17."""
    lut = np.zeros((17, n * 17 + 1), dtype=np.uint32)
    for k in range(17):
        for h in range(1, 18):
            lut[k, (k * h) % 17 :: 17] |= 1 << (h - 1)
    return lut


def mask_one(table, moves, lut):
    running = np.zeros(len(table), dtype=np.uint16)
    blocked = np.zeros(len(table), dtype=np.uint32)
    for k, w in enumerate(moves, 1):
        running += table[:, ABC.index(w)]
        blocked |= lut[k % 17, running]
    return blocked


def mask(table, raw, lut, mode="free"):
    bad = np.full(len(table), FULL, dtype=np.uint32)
    for q, moves in options(raw):
        if mode == "free" or q == mode:
            bad &= mask_one(table, moves, lut)
    return bad


def shuffled(word, rng):
    original = list(options(word))
    q, tail = original[-1]
    hard = None
    for _ in range(100):
        body = list(tail)
        rng.shuffle(body)
        candidate = q + "".join(body)
        if [x for x, _ in original] == [x for x, _ in options(candidate)]:
            hard = candidate
            break
    return word if hard is None else hard


def physical(table, home, q, body):
    """Put the chosen home at the line. Turn the actual circle until home reaches the finger."""
    top = home
    circle = list(range(1, 18))
    assert q.startswith("q")
    circle = circle[home - 1 :] + circle[: home - 1]
    for w in body:
        s = table[w]
        if s == top:
            return False
        finger = circle.index(s)
        while circle[finger] != home:
            circle = circle[1:] + circle[:1]
        top = circle[0]
    return True


def controls(data, table):
    rng = random.Random(SEED)
    words = sorted(data)
    lut = lookup(140)
    mini = table[rng.sample(range(len(table)), 10)]
    count = 0
    for text in rng.sample(words, 45):
        masks = mask(mini, text, lut)
        for k, row in enumerate(mini):
            cells = dict(zip(ABC, row, strict=False))
            for h in range(1, 18):
                accepted = any(physical(cells, h, q, body) for q, body in options(text))
                assert accepted == (not bool(int(masks[k]) & (1 << (h - 1))))
                count += 1
    plants = 0
    for k, row in enumerate(mini):
        for h in range(1, 18):
            top = h
            encoded = []
            for _ in range(35):
                choices = [c for c, p in zip(ABC, row, strict=False) if p != top]
                w = rng.choice(choices)
                encoded.append(w)
                top = 1 + (top + h - int(row[ABC.index(w)]) - 1) % 17
            for q in ("q", "qo", "qok", "qokar"):
                raw = q + "".join(encoded)
                assert not (int(mask(mini, raw, lut)[k]) & (1 << (h - 1)))
                plants += 1
    assert np.all(mask_one(table, ("e",) * 17, lut) == FULL)
    assert not mask_one(table, (), lut).any()
    print("Physical checks", count, "positive plants", plants, flush=True)


def eliminate(miss, active=None):
    if active is None:
        active = range(len(miss))
    left = np.full(miss.shape[1], FULL, dtype=np.uint32)
    for i in active:
        left &= ~miss[i]
    return int(np.bitwise_count(left).sum())


def cover(miss):
    """Select a short sufficient list of intervals. Remove each redundant choice."""
    left = np.full(miss.shape[1], FULL, dtype=np.uint32)
    result = []
    while left.any():
        subset = left > 0
        live = left[subset]
        shrink = miss[:, subset]
        gain = np.bitwise_count(shrink & live).sum(axis=1)
        if not gain.any():
            return []
        best = int(gain.argmax())
        left &= ~miss[best]
        result.append(best)
    for i in result[::-1]:
        trial = [j for j in result if j != i]
        if not eliminate(miss, trial):
            result = trial
    assert not eliminate(miss, result)
    return result


def inspect(group, mode, table, rows, names, memo):
    counts = Counter(r["raw"] for r in rows)
    words = sorted(counts, key=lambda w: (-len(w), w))
    rng = random.Random(SEED + len(names))
    trials = [w if mode != "deal" else shuffled(w, rng) for w in words]
    commands = "free" if mode == "deal" else mode
    lut = lookup(max(len(x) for x in trials))
    miss = np.empty((len(words), len(table)), dtype=np.uint32)
    for i, w in enumerate(trials):
        key = (commands, w)
        if key not in memo:
            memo[key] = mask(table, w, lut, commands)
        miss[i] = memo[key]
    weights = np.array([counts[w] for w in words], dtype=np.int16)
    best = len(rows) + 1
    value = []
    for h in range(17):
        scores = ((miss >> (h)) & 1).astype(np.int16).T @ weights
        minimum = scores.min()
        if minimum < best:
            value = []
            best = int(minimum)
        if minimum == best:
            value.extend((h, int(i)) for i in np.flatnonzero(scores == best))
    h, j = value[0]
    failed = [w for w, b in zip(words, miss[:, j], strict=True) if b & (1 << h)]
    assert sum(counts[w] for w in failed) == best
    passed = eliminate(miss)
    assert (len(value) if best == 0 else 0) == passed
    subset = cover(miss) if not passed and mode == "free" else []
    story = []
    if subset:
        short = miss[subset]
        locations = {r["raw"]: [] for r in rows}
        for r in rows:
            locations[r["raw"]].append(r["line"] + "." + r["start"] + "-" + r["stop"])
        for i, k in enumerate(subset):
            left = eliminate(short, range(i + 1))
            alone = eliminate(short, [j for j in range(len(short)) if j != i])
            assert alone > 0
            w = words[k]
            story.append(
                {
                    "sample": group,
                    "index": i + 1,
                    "text": w,
                    "sites": " ".join(locations[w]),
                    "letters": len(split(w[1:])),
                    "after": left,
                    "without": alone,
                }
            )
    settings = " ".join(f"{u}{p}" for u, p in zip(names, table[j], strict=True))
    record = {
        "sample": group,
        "mode": mode,
        "sites": len(rows),
        "forms": len(words),
        "ordinary": len(names),
        "assignments": len(table),
        "keys": len(table) * 17,
        "passes": passed,
        "min_miss": best,
        "ties": len(value),
        "home": h + 1,
        "example": settings,
        "miss": " ".join(failed),
        "cover": len(story),
    }
    print(
        *(record[k] for k in ("sample", "mode", "sites", "forms", "keys", "passes", "min_miss", "ties", "cover")),
        flush=True,
    )
    return record, story


def run(folder):
    data = list(read_tsv(folder / "zero_intervals.tsv"))
    core = [r for r in data if r["core"] == "1"]
    page = [r for r in core if r["page"] == "f108v"]
    chapter = [r for r in page if r["chapter"] == "1"]
    chosen = [r for r in core if 103 <= int(r["page"].strip("fvr").split("r")[0].split("v")[0]) <= 116]
    result = []
    proofs = []
    for names, panels in (
        (CORE, (("chapter", chapter), ("page", page), ("103_116", chosen), ("core", core))),
        (ABC[:16], (("whole", data),)),
    ):
        table = mappings(names)
        if len(names) == 14:
            controls({r["raw"] for r in core}, table)
        assert not any("v" in r["raw"] for r in data)
        memo = {}
        for label, rows in panels:
            for mode in ("free", "qo", "deal"):
                info, story = inspect(label, mode, table, rows, names, memo)
                result.append(info)
                proofs.extend(story)
    write(folder / "zero_summary.tsv", result)
    if proofs:
        write(folder / "zero_proof.tsv", proofs)


if __name__ == "__main__":
    run(output(__doc__))
