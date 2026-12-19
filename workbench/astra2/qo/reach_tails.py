"""
Whole next-sign sets at the two boundary failures. Recheck by extending the visible excerpt by a single glyph.
"""

import csv
import sys
import argparse
from common import write
from pathlib import Path
from common import PROJECT
from reach_pair import PAIR
from reach_pair import join
from look_angles import ANGLES
from look_angles import choices
from reach_reverse import split
from look_angles import describe


def end_parts(t, d, w, merge):
    target = split(w, merge)
    leaves = set()
    alphabet = set()
    completed = False

    def visit(i, p):
        nonlocal completed
        for word in t[p]:
            raw = split(word, merge)
            for cut in range(1 if i else len(raw)):
                left = raw[cut:]
                j = i + len(left)
                if left[: len(target) - i] != target[i:j]:
                    continue
                if j >= len(target):
                    leaves.add((p + 1, word))
                    if j == len(target):
                        completed = True
                    else:
                        alphabet.add(left[len(target) - i])
                else:
                    visit(j, (p + d) % 4)

    for p in range(4):
        visit(0, p)
    return completed, leaves, alphabet


def read(folder, name):
    with (folder / (name + ".tsv")).open() as f:
        return list(csv.DictReader(f, delimiter="\t"))


def run(folder, root):
    directory = root / "data" / "results" / ANGLES
    sys.path.insert(0, str(directory))
    import cost
    import pointer

    assert cost.HERE == directory
    first = [r for r in read(folder, "reach_settings") if r["kind"] == "fixed" and r["qopchypcho_part"] == "1"]
    second = [r for r in read(folder, "reach_pair") if r["merged_both"] == "1"]
    assert len(first) == 3 and len(second) == 2
    assert end_parts([{"rq": 1}, {"oa": 2}, {"b": 4}, {"z": 1}], 1, "qo", False) == (False, {(2, "oa")}, {"a"})
    failed = []
    for group, word, merge in ((first, PAIR[0], False), (second, "shor", True)):
        for record in group:
            k, g = record["rule"], record["kind"]
            o, d, h = (int(record[x]) for x in ("offset", "d", "tenths"))
            t = choices(cost.domain(k, g, o, h))
            complete, pieces, tails = end_parts(t, d, word, merge)
            assert not complete
            signs = {s for s in set(pointer.SIGNS) if join(t, d, (word, s), merge)}
            if merge:
                signs = {s.replace("f", "p") for s in signs}
            assert signs == tails and ("d" if merge else "q") not in signs
            trace = join(t, d, (word,), merge)
            failed.append(
                {
                    "rule": k,
                    "kind": g,
                    "offset": o,
                    "d": d,
                    "tenths": h,
                    "left": word,
                    "last": " ".join(f"{p}={x}" for p, x in sorted(pieces)),
                    "next": " ".join(sorted(signs)),
                    "trace": describe(tuple(z[:3] for z in trace)),
                }
            )
    assert all(r["last"].startswith("2=") for r in failed)
    write(folder / "reach_tails.tsv", failed)
    print([(r["left"], r["tenths"], r["next"]) for r in failed])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--source", type=Path, default=PROJECT)
    a = parser.parse_args()
    run(a.out, a.source.resolve())
