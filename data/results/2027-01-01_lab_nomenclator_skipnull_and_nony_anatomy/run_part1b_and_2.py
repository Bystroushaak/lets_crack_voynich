#!/usr/bin/env python3
"""
Fast completion of the remaining 6 candidate null classes of Part 1B (with diff-body R3 & SEAM R3)
and ALL of Part 2 (2x2 forensic anatomy of adjacent `non-y -> non-y` pairs + ablation ladder + top-15 PMI).
"""

from __future__ import annotations

import collections
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
LAB = HERE.parents[2]
for p in (str(LAB), str(HERE)):
    if p not in sys.path:
        sys.path.insert(0, p)

import machine as M

SEED = 20270101 + 50


def main() -> None:
    b_zl, hands_zl = M.load_b_lines_and_hands("zl")
    b_it, hands_it = M.load_b_lines_and_hands("it")
    seam = M.build_seam_only(b_zl, M.SEED + 1)

    wh = json.loads((LAB / "data" / "f57v_wheel.json").read_text(encoding="utf-8"))
    f57v_words = frozenset(
        it["text"] for items in wh["rings"].values() for it in items
        if not it["text"].startswith("@") and it["text"] not in ("v", "x", "vs", "vo")
    )
    f57v_bodies = frozenset(M.body_key(w) for w in f57v_words if len(w) >= 2)
    zl_all = [w for lns in b_zl.values() for ln in lns for w in ln]

    classes_rest = [
        ("end -l/-r", lambda w: w.endswith(("l", "r"))),
        ("front qo-", lambda w: w.startswith("qo")),
        ("front ch-/sh-", lambda w: w.startswith(("ch", "sh"))),
        ("front o- (non-qo)", lambda w: w.startswith("o")),
        ("literal f57v words", lambda w: w in f57v_words),
        ("literal f57v bodies", lambda w: M.body_key(w) in f57v_bodies),
    ]
    for cname, pred in classes_rest:
        rz = M.eval_adj_vs_bridged(b_zl, pred, n_perm=25, seed=SEED + 20)
        ri = M.eval_adj_vs_bridged(b_it, pred, n_perm=25, seed=SEED + 20)
        rs = M.eval_adj_vs_bridged(seam, pred, n_perm=15, seed=SEED + 20)
        print(
            f"  {cname:<20} | {rz['skip_pct']:4.1f}% {rz['br_d1']:+5.1f} (z={rz['br_z']:+4.1f} p={rz['br_p']:2d}/25) R3={rz['br_r3']:+5.2f} | "
            f"{ri['skip_pct']:4.1f}% {ri['br_d1']:+5.1f} (z={ri['br_z']:+4.1f} p={ri['br_p']:2d}/25) R3={ri['br_r3']:+5.2f} | "
            f"{rs['br_d1']:+5.1f} (z={rs['br_z']:+4.1f} R3={rs['br_r3']:+5.2f})"
        )

    print("\n=== PART 2: FORENSIC 2x2 ANATOMY OF DIRECTLY-ADJACENT (`gap=0`) `d1|fe` IN CURRIER B ===")
    top10_nony = frozenset(w for w, _ in collections.Counter(w for w in zl_all if not w.endswith("y")).most_common(10))
    print(f"  Top-10 non-y words in ZL: {sorted(top10_nony)}")
    for reading_name, flns, hands in (("ZL", b_zl, hands_zl), ("IT", b_it, hands_it)):
        print(f"\n  --- Currier B ({reading_name}) ---")
        bg_ny = collections.Counter(
            (w1, w2) for lns in flns.values() for ln in lns for w1, w2 in zip(ln, ln[1:])
            if not w1.endswith("y") and not w2.endswith("y") and M.body_key(w1) != M.body_key(w2)
        )
        top20_bg = frozenset(p for p, _ in bg_ny.most_common(20))

        M.eval_pair_subset(flns, lambda a, b: True, f"{reading_name} ALL adjacent pairs", n_perm=25)
        M.eval_pair_subset(flns, lambda a, b: a.endswith("y") and b.endswith("y"), f"{reading_name} Q1: (-y -> -y)", n_perm=25)
        M.eval_pair_subset(flns, lambda a, b: a.endswith("y") and not b.endswith("y"), f"{reading_name} Q2: (-y -> non-y)", n_perm=25)
        M.eval_pair_subset(flns, lambda a, b: not a.endswith("y") and b.endswith("y"), f"{reading_name} Q3: (non-y -> -y)", n_perm=25)
        M.eval_pair_subset(flns, lambda a, b: not a.endswith("y") and not b.endswith("y"), f"{reading_name} Q4: (non-y -> non-y) FULL", n_perm=25)
        M.eval_pair_subset(flns, lambda a, b: not a.endswith("y") and not b.endswith("y") and len(a) >= 4 and len(b) >= 4, f"{reading_name} Q4 drop len<=3", n_perm=25)
        M.eval_pair_subset(flns, lambda a, b: not a.endswith("y") and not b.endswith("y") and a not in top10_nony and b not in top10_nony, f"{reading_name} Q4 drop top-10 non-y", n_perm=25)
        M.eval_pair_subset(flns, lambda a, b: not a.endswith("y") and not b.endswith("y") and (a, b) not in top20_bg, f"{reading_name} Q4 drop top-20 bigrams", n_perm=25)
        M.eval_pair_subset(flns, lambda a, b: not a.endswith("y") and not b.endswith("y") and len(a) >= 5 and len(b) >= 5, f"{reading_name} Q4 BOTH len>=5", n_perm=25)
        h2_flns = {f: lns for f, lns in flns.items() if hands.get(f) == 2}
        h3_flns = {f: lns for f, lns in flns.items() if hands.get(f) == 3}
        M.eval_pair_subset(h2_flns, lambda a, b: not a.endswith("y") and not b.endswith("y"), f"{reading_name} Q4 Hand 2 only", n_perm=25)
        M.eval_pair_subset(h3_flns, lambda a, b: not a.endswith("y") and not b.endswith("y"), f"{reading_name} Q4 Hand 3 only", n_perm=25)

    M.print_top_nony_drivers(b_zl, "CURRIER_B_ZL")
    M.print_top_nony_drivers(b_it, "CURRIER_B_IT")


if __name__ == "__main__":
    main()
