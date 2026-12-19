"""Independently measure the f108v order and the three most frequent letters per window."""

import csv
import numpy as np
from kq import A
from kq import keys
from kq import NAMES
from common import write
from kq import positives
from common import output
from common import sources
from itertools import groupby
from collections import Counter
from patterns import references

EDGE = 123
SIZES = (122, 123)
BOUND = 34


def masks():
    lines = {}
    for reading in ("zl", "it"):
        src = sources.page("f108v", reading=reading)
        rows = [(int(w.locus.split(".")[1]), w.written) for w in src.words() if "q" in w.written]
        assert len(rows) == 122 and all(w.count("q") == 1 and w.startswith("q") for _, w in rows)
        lines[reading] = rows
    common = []
    for i, ((n, u), (m, v)) in enumerate(zip(lines["zl"], lines["it"], strict=True)):
        assert n == m
        common.append((i, n, u if u == v else ""))
    out = {}
    for name, lo in (("full", 1), ("last_zl", 30), ("last_both", BOUND)):
        for mode in ("exact", "wide"):
            hit = [
                i
                for i, n, w in common
                if n >= lo and (w == "qokeedy" if mode == "exact" else w.startswith(("qokee", "qoked")))
            ]
            out[name + "_" + mode] = np.array(hit)
            if lo == 1:
                out["extra_" + mode] = np.array([i + int(i >= 47) for i in hit])
    return common, out


def group_letters(raw, key):
    """Sort all arrivals stably by their cumulative 0-based phase, omitting the last letter."""
    v = np.array([(key[c] - 6) % 17 for c in NAMES], dtype=np.int32)
    phase = (np.add.accumulate(v[raw[:-1]], dtype=np.int32) % 17).astype(np.uint8)
    ids = np.argsort(phase, kind="stable")
    return phase[ids], raw[ids + 1], ids


def count_distinct(phases, letters, masks):
    powers = 1 << letters.astype(np.uint32)
    for name, where in masks.items():
        w = int(where[-1] - where[0]) + 1
        size = len(letters) - w + 1
        combined = np.zeros(size, dtype=np.uint32)
        for t in where - where[0]:
            combined |= powers[t : t + size]
        counts = np.bitwise_count(combined)
        counts[phases[:size] != phases[w - 1 :]] = 99
        arg = int(np.argmin(counts))
        yield name, int(counts[arg]), arg


def top(phases, letters, w):
    n = len(letters) - w + 1
    # Insertion of each new count into a sorted vector of three column maxima.
    high = np.zeros(n, dtype=np.uint8)
    mid = high.copy()
    low = high.copy()
    sums = np.zeros(len(letters) + 1, dtype=np.int32)
    for symbol in np.unique(letters):
        np.cumsum(letters == symbol, out=sums[1:])
        v = (sums[w:] - sums[:-w]).astype(np.uint8)
        low = np.maximum(low, np.minimum(mid, v))
        mid = np.maximum(mid, np.minimum(high, v))
        high = np.maximum(high, v)
    score = high + mid + low
    score[phases[w - 1 :] != phases[:n]] = 0
    return int(np.max(score)), int(np.argmax(score))


def checks():
    rng = np.random.default_rng(10834)
    for _ in range(25):
        arr = rng.integers(10, size=128, dtype=np.uint8)
        phases = np.arange(len(arr)) // 29
        w = int(rng.integers(1, 24))
        windows = [i for i in range(len(arr) - w + 1) if phases[i] == phases[i + w - 1]]
        actual = top(phases, arr, w)
        expected = max(sum(n for c, n in Counter(arr[i : i + w]).most_common(3)) for i in windows)
        assert actual[0] == expected
        offsets = sorted({0, *rng.choice(w, size=8), w - 1})
        expected = min(len({arr[i + t] for t in offsets}) for i in windows)
        got = next(count_distinct(phases, arr, {"tiny": np.array(offsets)}))
        assert got[1] == expected
    print("small literal tests passed", flush=True)


def line_choices(common, phases, letters, ids):
    """Forget source continuity at each line. Keep one key and one three-letter set."""
    starts = [i for i, c in enumerate(NAMES) if c in "iuh"]
    groups = [list(rows) for _, rows in groupby(common, key=lambda v: v[1])]
    for group in groups:
        offsets = [i for i, (_, n, w) in enumerate(group) if w.startswith(("qoked", "qokee"))]
        if not offsets:
            continue
        w = len(group)
        n = len(letters) - w + 1
        ok = phases[:n] == phases[w - 1 :]
        for t in offsets:
            ok &= np.isin(letters[t : t + n], starts)
        options = np.flatnonzero(ok)
        if len(options):
            j = options[0]
            text = "".join(NAMES[letters[j + t]] for t in offsets)
            a = ids[j]
            s = (2 - int(phases[j])) % 17 or 17
        else:
            text = s = a = ""
        yield {
            "line": group[0][1],
            "q": w,
            "wanted": len(offsets),
            "allowed": "iuh",
            "placements": len(options),
            "first": a,
            "phase": s,
            "letters": text,
        }


def run(directory):
    checks()
    common, offsets = masks()
    raw = np.frombuffer(next(b for n, b in references() if n == A), dtype=np.uint8)
    table = list(keys(positives(directory)[1]))
    groups = []
    for i, key in enumerate(table, 1):
        phases, letters, ids = group_letters(raw, key)
        assert np.min(np.bincount(phases)) >= EDGE
        if i == 1:
            write(directory / "followers_lines.tsv", line_choices(common, phases, letters, ids))
        for mode, best, j in count_distinct(phases, letters, offsets):
            where = offsets[mode]
            u = letters[j + where - where[0]]
            assert len(set(u)) == best
            groups.append(
                {
                    "id": i,
                    "mode": mode,
                    "sites": len(where),
                    "value": best,
                    "first": ids[j],
                    "phase": (2 - int(phases[j])) % 17 or 17,
                    "trace": "".join(NAMES[c] for c in u),
                }
            )
        value, j = top(phases, letters, EDGE)
        group = letters[j : j + EDGE]
        assert sum(n for _, n in Counter(group).most_common(3)) == value
        groups.append(
            {
                "id": i,
                "mode": "score_123",
                "sites": 123,
                "value": value,
                "first": ids[j],
                "phase": (2 - int(phases[j])) % 17 or 17,
                "trace": "".join(NAMES[c] for c in group),
            }
        )
        if i % 150 == 0:
            print("keys", i, flush=True)
    write(directory / "followers_verify.tsv", groups)
    with (directory / "followers.tsv").open() as handle:
        compare = {r["name"]: int(r["value"]) for r in csv.DictReader(handle, delimiter="\t")}
    for tag in (*offsets, "score_123"):
        row = (min if tag != "score_123" else max)((v for v in groups if v["mode"] == tag), key=lambda v: v["value"])
        print(row, flush=True)
        for group, initial in (("full", "common"), ("extra", "common_plus"), ("score", "tally")):
            if tag.startswith(group):
                assert row["value"] == compare[tag.replace(group, initial)]
    # Every width-122 interval extends to 123 within its phase. Verify the advertised lower bound directly.
    with (directory / "followers.tsv").open() as handle:
        selected = next(r for r in csv.DictReader(handle, delimiter="\t") if r["name"] == "tally_122")
    phase, letters, ids = group_letters(raw, table[int(selected["id"]) - 1])
    j = int(np.flatnonzero(ids == int(selected["at"]))[0])
    assert (
        phase[j] == phase[j + 121]
        and sum(n for _, n in Counter(letters[j : j + 122]).most_common(3)) == compare["tally_123"]
    )


if __name__ == "__main__":
    run(output(__doc__))
