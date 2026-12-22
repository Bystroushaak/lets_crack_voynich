#!/usr/bin/env python3
"""Dissect the shocking excl_qo y/n flip (L1: +1.9 -> -9.9/-10.6, L2: +5.2/+6.3)!
Tests whether it is:
  (a) Real non-qo -y <-> -n alternation (check BOTH masked-in-place AND compacted stream!)
  (b) Driven by specific word pairs (e.g., chedy/shedy <-> daiin/ain/aiin) vs productive types
  (c) Uniform across Sections B, S, H, T (and check excl_top20 AND excl_daiin!)
  (d) Also prints exact top-15 (short, short) and (long, long) word bigrams + length-vs-pos in non-top20!
"""
from __future__ import annotations

import json
import random
import sys
import time
from collections import Counter
from pathlib import Path

import numpy as np

AUDIT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(AUDIT_DIR))
import deep_dissect_b_mechanisms as dd  # noqa: E402
import path_a_local_audit as pa  # noqa: E402


def eval_stream_yn(pages, mask_fn, compact: bool, n_perms: int = 300, seed: int = 7) -> dict:
    # Build masked or compacted lines
    lines_yn = []
    for pg in pages:
        pl = []
        for ln in pg["lines"]:
            ws = [w for w in ln["words"] if not (compact and mask_fn(w))]
            if compact:
                vs = [0 if w[-1] == "y" else (1 if w[-1] == "n" else -1) for w in ws]
            else:
                vs = [-1 if mask_fn(w) else (0 if w[-1] == "y" else (1 if w[-1] == "n" else -1)) for w in ws]
            if len(vs) >= 2:
                pl.append(vs)
        if pl:
            lines_yn.append(pl)

    # Observed counts for lag 1: yy, yn, ny, nn
    c1 = Counter()
    obs = [0, 0, 0]
    tots = [0, 0, 0]
    for pl in lines_yn:
        for vs in pl:
            L = len(vs)
            for i in range(L - 1):
                if vs[i] != -1 and vs[i + 1] != -1:
                    c1[(vs[i], vs[i + 1])] += 1
            for lag in (1, 2, 3):
                for i in range(L - lag):
                    if vs[i] != -1 and vs[i + lag] != -1:
                        tots[lag - 1] += 1
                        if vs[i] == vs[i + lag]:
                            obs[lag - 1] += 1
    if tots[0] < 100:
        return {"skipped": True, "n_l1": tots[0]}
    rng = random.Random(seed)
    null = np.zeros((3, n_perms))
    for pi in range(n_perms):
        cc = [0, 0, 0]
        for pl in lines_yn:
            flat = [x for vs in pl for x in vs]
            rng.shuffle(flat)
            idx = 0
            for vs in pl:
                L = len(vs)
                seg = flat[idx : idx + L]
                idx += L
                for lag in (1, 2, 3):
                    for i in range(L - lag):
                        if seg[i] != -1 and seg[i + lag] != -1 and seg[i] == seg[i + lag]:
                            cc[lag - 1] += 1
        null[0, pi], null[1, pi], null[2, pi] = cc[0], cc[1], cc[2]
    zs = [round((obs[i] - float(null[i].mean())) / (float(null[i].std()) + 1e-12), 2) for i in range(3)]
    return {
        "L1": zs[0], "L2": zs[1], "L3": zs[2], "n_l1": tots[0],
        "yy": c1[(0, 0)], "yn": c1[(0, 1)], "ny": c1[(1, 0)], "nn": c1[(1, 1)],
        "p_y_after_y": round(c1[(0, 0)] / max(1, c1[(0, 0)] + c1[(0, 1)]), 3),
        "p_y_after_n": round(c1[(1, 0)] / max(1, c1[(1, 0)] + c1[(1, 1)]), 3),
    }


def main() -> None:
    t0 = time.time()
    out = {}
    for ed, path, mc in (("ZL_B_strict", pa.ZL_PATH, True), ("IT_B_strict", pa.IT_PATH, False)):
        pages = dd.load_pages_with_meta(path, "B", merge_commas=mc, split_drawings=True)
        # Count qo- endings!
        qo_ws = [w for pg in pages for ln in pg["lines"] for w in ln["words"] if w.startswith("qo")]
        nonqo_ws = [w for pg in pages for ln in pg["lines"] for w in ln["words"] if not w.startswith("qo")]
        qo_end = Counter(w[-1] for w in qo_ws).most_common(6)
        nonqo_end = Counter(w[-1] for w in nonqo_ws).most_common(6)

        # Check top-15 adjacent non-qo (y, n) and (n, y) and (y, y) bigrams
        bg_yn, bg_ny, bg_yy = Counter(), Counter(), Counter()
        bg_ss, bg_ll = Counter(), Counter()
        # Check exact (w[i], w[i+1]) length pairs
        for pg in pages:
            for ln in pg["lines"]:
                ws = ln["words"]
                for i in range(len(ws) - 1):
                    a, b = ws[i], ws[i + 1]
                    if len(a) <= 3 and len(b) <= 3:
                        bg_ss[(a, b)] += 1
                    elif len(a) >= 6 and len(b) >= 6:
                        bg_ll[(a, b)] += 1
                    if not a.startswith("qo") and not b.startswith("qo"):
                        if a[-1] == "y" and b[-1] == "n":
                            bg_yn[(a, b)] += 1
                        elif a[-1] == "n" and b[-1] == "y":
                            bg_ny[(a, b)] += 1
                        elif a[-1] == "y" and b[-1] == "y":
                            bg_yy[(a, b)] += 1

        # Stratified excl_qo by section
        sec_noqo = {}
        for sec in ("B", "S", "H", "T"):
            sub = [pg for pg in pages if pg["section"] == sec]
            sec_noqo[sec] = {
                "masked": eval_stream_yn(sub, lambda w: w.startswith("qo"), False, 250),
                "compact": eval_stream_yn(sub, lambda w: w.startswith("qo"), True, 250),
            }

        # Check also excluding top-5 -n words (daiin, aiin, okain, qokain, ain, etc.) AND excluding qo-+daiin!
        no_daiin = eval_stream_yn(pages, lambda w: w in ("daiin", "aiin", "dain", "ain", "saiin", "sain"), False, 250)
        no_qo_and_daiin = eval_stream_yn(pages, lambda w: w.startswith("qo") or w in ("daiin", "aiin", "dain", "ain", "saiin", "sain"), False, 250)

        out[ed] = {
            "qo_count": len(qo_ws),
            "qo_top_endings": qo_end,
            "nonqo_count": len(nonqo_ws),
            "nonqo_top_endings": nonqo_end,
            "all_yn_masked_none": eval_stream_yn(pages, lambda w: False, False, 300),
            "excl_qo_masked": eval_stream_yn(pages, lambda w: w.startswith("qo"), False, 300),
            "excl_qo_compact": eval_stream_yn(pages, lambda w: w.startswith("qo"), True, 300),
            "excl_daiin_family_masked": no_daiin,
            "excl_qo_and_daiin_masked": no_qo_and_daiin,
            "excl_qo_by_section": sec_noqo,
            "top10_nonqo_y_to_n": [[f"{a} {b}", c] for (a, b), c in bg_yn.most_common(10)],
            "top10_nonqo_n_to_y": [[f"{a} {b}", c] for (a, b), c in bg_ny.most_common(10)],
            "top10_nonqo_y_to_y": [[f"{a} {b}", c] for (a, b), c in bg_yy.most_common(10)],
            "top10_short_short_le3": [[f"{a} {b}", c] for (a, b), c in bg_ss.most_common(10)],
            "top10_long_long_ge6": [[f"{a} {b}", c] for (a, b), c in bg_ll.most_common(10)],
        }

    dest = AUDIT_DIR / "non_qo_alternation_out.json"
    dest.write_text(json.dumps({"meta": {"runtime_s": round(time.time() - t0, 2)}, "results": out}, indent=2), encoding="utf-8")
    print(f"WROTE {dest} in {round(time.time() - t0, 2)}s")
    for ed, r in out.items():
        print(f"\n=== {ed} ===")
        print("qo_top_endings:", r["qo_top_endings"])
        for k in ("all_yn_masked_none", "excl_qo_masked", "excl_qo_compact", "excl_daiin_family_masked", "excl_qo_and_daiin_masked"):
            print(f"  {k:26s}: {r[k]}")
        for s, sv in r["excl_qo_by_section"].items():
            print(f"  SEC {s} masked={sv['masked']} | compact={sv['compact']}")
        print("  top nonqo y->n:", r["top10_nonqo_y_to_n"][:8])
        print("  top nonqo n->y:", r["top10_nonqo_n_to_y"][:8])
        print("  top nonqo y->y:", r["top10_nonqo_y_to_y"][:8])
        print("  top short-short:", r["top10_short_short_le3"][:8])
        print("  top long-long:", r["top10_long_long_ge6"][:8])


if __name__ == "__main__":
    main()
