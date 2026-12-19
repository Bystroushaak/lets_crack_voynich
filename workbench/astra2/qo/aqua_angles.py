"""
Recover each joint three-family e hold available under the 52 geometries that admit all three changes.
"""

import csv
import sys
import argparse
from common import write
from pathlib import Path
from common import PROJECT
from look_angles import scan
from itertools import product
from look_angles import ANGLES
from look_angles import DOUBLE
from look_angles import choices
from look_angles import shifted
from look_angles import describe
from look_angles import conflicts
from look_angles import common_change


def extract(folder: Path, src: Path) -> None:
    root = src / "data" / "results" / ANGLES
    sys.path.insert(0, str(root))
    import cost

    assert cost.HERE == root
    with (folder / "look_geometries.tsv").open() as handle:
        selected = [r for r in csv.DictReader(handle, delimiter="\t") if r["same_e"] == "1"]
    assert len(selected) == 52
    rows = []
    for r in selected:
        d = int(r["direction"])
        domain = cost.domain(r["start"], r["schedule"], int(r["offset"]), int(r["tenths"]))
        probe = scan(choices(domain), d)
        opts = [common_change(probe(a), probe(b)) for a, b in DOUBLE]
        for k in sorted(set.intersection(*(set(g) for g in opts))):
            for jumps in product(*(s[k] for s in opts)):
                whole = sum((a + b for a, b in jumps), ())
                changes = conflicts(whole) - {k[:2]}
                if len(changes) > 1 or any(w not in ("q", "qo", "qok") for p, x, w in whole if (p, x) in changes):
                    continue
                if any(w not in ("e", "ee") for p, x, w in whole if (p, x) == k[:2]):
                    continue
                row = {f: r[f] for f in cost.FIELDS}
                row["extra_q"] = int(bool(changes))
                row["contact"] = f"{k[0]+1}.{k[1]+1}"
                row["options"] = " ".join("".join(w) for w in domain[k[0]][k[1]])
                for label, (left, right) in zip(("k", "t", "ch"), jumps, strict=True):
                    (i,) = [i for i, (l, r0) in enumerate(zip(left, right, strict=True)) if l != r0]
                    assert left[i] == k
                    assert shifted(left) == shifted(right)
                    row[label] = shifted(left)
                    row[label + "_index"] = i
                    row[label + "_trace"] = describe(left)
                    row[label + "_first"] = left[0][2]
                rows.append(row)
    write(folder / "aqua_paths.tsv", rows)
    print(
        "Geometries",
        len({tuple(r[f] for f in cost.FIELDS) for r in rows}),
        "joint choices",
        len(rows),
        "traces",
        len({(r["k"], r["t"], r["ch"]) for r in rows}),
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--source", type=Path, default=PROJECT)
    args = parser.parse_args()
    extract(args.out, args.source.resolve())
