"""
Export the I585 physical contact menus for the three-change envelope.
Use --source with a checkout containing 1fe5f792 or a later compatible snapshot.
"""

import csv
import sys
import argparse
from common import write
from pathlib import Path
from common import PROJECT
from word_start import ROW
from word_start import TABLE
from collections import Counter


def extract(folder, source):
    root = source / "data" / "results" / "2026-12-17_pointer_reset"
    if not (root / "hits.tsv").exists():
        raise FileNotFoundError("Pass --source pointing at a checkout containing I585.")
    sys.path.insert(0, str(root))
    import line
    import screen

    assert screen.ROOT == root.resolve()
    assert line.TEXT == ROW and tuple(map(tuple, line.TABLE)) == TABLE
    text, _bounds = screen.prepare(ROW.split())
    with (root / "hits.tsv").open() as f:
        hits = list(csv.DictReader(f, delimiter="\t"))
    assert Counter(r["mode"] for r in hits) == Counter(any=1104, word=2, q=1)
    profiles = {}
    for r in hits:
        key = (r["start"], r["g"], int(r["o"]), int(r["d"]), int(r["h"]))
        profiles.setdefault(key, set()).add(r["mode"])
    assert len(profiles) == 1104
    records = []
    menus = []
    for (rule, g, o, d, h), modes in profiles.items():
        dom = screen.domain(rule, g, o, h)
        n = len(text)
        dp = [[n + 1] * 4 for _ in range(n + 1)]
        dp[0] = [0] * 4
        for i in range(n):
            change = min(dp[i]) + 1
            if change > 4:
                continue
            for p, slots in enumerate(dom):
                cost = min(dp[i][p], change)
                if cost > 3:
                    continue
                for pool in slots:
                    for part in pool:
                        if text[i : i + len(part)] == part:
                            end = dp[i + len(part)]
                            end[(p + d) % 4] = min(end[(p + d) % 4], cost)
        free = min(4, min(dp[-1]))
        common = {"rule": rule, "g": g, "o": o, "d": d, "h": h, "word": int("word" in modes), "relaxed": free}
        records.append(common)
        if free > 3 and "word" not in modes:
            continue
        for p, row in enumerate(dom, 1):
            for x, group in enumerate(row, 1):
                menus.append(dict(**common, pointer=p, slot=x, possible=" ".join("".join(w) for w in group)))
    print("Relaxed lower bound up to three", Counter(r["relaxed"] for r in records))
    print("Menu profiles", len(menus) // 68)
    assert Counter(r["relaxed"] for r in records) == Counter({2: 1, 3: 2, 4: 1101})
    for r in menus:
        if r["h"] == 1079 and r["word"]:
            assert TABLE[r["pointer"] - 1][r["slot"] - 1] in r["possible"].split()
    folder.mkdir(exist_ok=True, parents=True)
    write(folder / "pointer_relaxed.tsv", records)
    write(folder / "pointer_domains.tsv", menus)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--source", type=Path, default=PROJECT)
    args = parser.parse_args()
    extract(args.out, args.source.resolve())
