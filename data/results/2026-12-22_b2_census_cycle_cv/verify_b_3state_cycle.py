#!/usr/bin/env python3
"""Stress-test the newly discovered 1-way Currier B 3-state cycle:
   [non-qo -n] --(+11.4s)--> [non-qo -y] --(+21.0s)--> [qo-*] --(+10.2s)--> [non-qo -n]

1. Type-level & LOO-20 stress test on ZL_B_strict and IT_B_strict (does the 3-edge cycle
   survive removing the top-20 most frequent tokens?!).
2. Direct comparison: strongest 1-way (prefix_0 vs end_0 vs end_1) cycle in natural languages
   (Arabic Ibn Sina Qanun, Hebrew Ibn Ezra, Hebrew Rashi, Middle Dutch Chronijcke,
   Latin Macer Floridus, ENHG Krauterbuch).
3. Verify the exact fixed directional 3-state + 2-register + Zipf-collocation synthetic
   reproduces sk0~0, medL1>+10, extL1>+10, tent>+3, AND F:NoEd>1.0 (which 0/598 real texts hit!).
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
import path_a_normalized_controls as pan  # noqa: E402
import test_2register_b_theory as t2r  # noqa: E402


def cycle_3edge_z(pages: list[dict], tag_fn, n_perms: int = 300, seed: int = 77) -> dict:
    rng = random.Random(seed)
    pg_l = [[[tag_fn(w) for w in ln["words"]] for ln in pg["lines"]] for pg in pages]

    def stats(all_pl):
        c01 = c10 = c12 = c21 = c02 = c20 = 0
        for pl in all_pl:
            for vs in pl:
                for i in range(len(vs) - 1):
                    a, b = vs[i], vs[i + 1]
                    if a == 0 and b == 1: c01 += 1
                    elif a == 1 and b == 0: c10 += 1
                    elif a == 1 and b == 2: c12 += 1
                    elif a == 2 and b == 1: c21 += 1
                    elif a == 0 and b == 2: c02 += 1
                    elif a == 2 and b == 0: c20 += 1
        return np.array([c01 - c10, c12 - c21, c20 - c02, c01, c10, c12, c21, c20, c02], dtype=float)

    obs = stats(pg_l)
    null = np.zeros((3, n_perms))
    for pi in range(n_perms):
        sh_all = []
        for pl in pg_l:
            maxL = max((len(vs) for vs in pl), default=0)
            sh = [vs[:] for vs in pl]
            for col in range(maxL):
                idxs = [ri for ri, vs in enumerate(pl) if col < len(vs)]
                if len(idxs) > 1:
                    vals = [pl[ri][col] for ri in idxs]
                    rng.shuffle(vals)
                    for ri, val in zip(idxs, vals):
                        sh[ri][col] = val
            sh_all.append(sh)
        null[:, pi] = stats(sh_all)[:3]
    zs = [round((obs[i] - float(null[i].mean())) / (float(null[i].std()) + 1e-12), 2) for i in range(3)]
    return {
        "01_minus_10_z": zs[0], "01:10": f"{int(obs[3])}:{int(obs[4])}",
        "12_minus_21_z": zs[1], "12:21": f"{int(obs[5])}:{int(obs[6])}",
        "20_minus_02_z": zs[2], "20:02": f"{int(obs[7])}:{int(obs[8])}",
        "min_abs_edge_z": round(float(min(abs(z) for z in zs)), 2),
        "coherent_cycle": bool((zs[0] > 0 and zs[1] > 0 and zs[2] > 0) or (zs[0] < 0 and zs[1] < 0 and zs[2] < 0)),
    }


def main() -> None:
    t0 = time.time()
    out = {"voynich_b_loo": {}, "voynich_b_types": {}, "natural_lang_cycles": {}, "synth_v2": None}

    for ed, path, mc in (("ZL_B_strict", pa.ZL_PATH, True), ("IT_B_strict", pa.IT_PATH, False)):
        pgs = dd.load_pages_with_meta(path, "B", merge_commas=mc, split_drawings=True)
        all_ws = [w for p in pgs for ln in p["lines"] for w in ln["words"]]
        top20 = {w for w, _ in Counter(all_ws).most_common(20)}

        def tag_full(w):
            if w.startswith("qo"): return 2
            if w[-1] == "y": return 0
            if w[-1] == "n": return 1
            return -1

        def tag_n_y_qo(w):
            if w.startswith("qo"): return 2
            if w[-1] == "n": return 0
            if w[-1] == "y": return 1
            return -1

        out["voynich_b_loo"][f"{ed}_ALL"] = cycle_3edge_z(pgs, tag_n_y_qo, 300)
        out["voynich_b_loo"][f"{ed}_EXCL_TOP20"] = cycle_3edge_z(pgs, lambda w: -1 if w in top20 else tag_n_y_qo(w), 300)
        # Also deduplicated TYPE-LEVEL bigram asymmetry (counts each UNIQUE (a, b) pair ONCE!)
        seen = set()
        t_ny = t_yn = t_yq = t_qy = t_qn = t_nq = 0
        for p in pgs:
            for ln in p["lines"]:
                ws = ln["words"]
                for i in range(len(ws) - 1):
                    pair = (ws[i], ws[i + 1])
                    if pair in seen:
                        continue
                    seen.add(pair)
                    a, b = tag_n_y_qo(pair[0]), tag_n_y_qo(pair[1])
                    if (a, b) == (0, 1): t_ny += 1
                    elif (a, b) == (1, 0): t_yn += 1
                    elif (a, b) == (1, 2): t_yq += 1
                    elif (a, b) == (2, 1): t_qy += 1
                    elif (a, b) == (2, 0): t_qn += 1
                    elif (a, b) == (0, 2): t_nq += 1
        out["voynich_b_types"][ed] = {
            "unique_pairs": len(seen),
            "ny:yn": f"{t_ny}:{t_yn}",
            "yq:qy": f"{t_yq}:{t_qy}",
            "qn:nq": f"{t_qn}:{t_nq}",
            "coherent_type_cycle": (t_ny > t_yn) and (t_yq > t_qy) and (t_qn > t_nq),
        }

    # Natural-language comparison: pick the top-1 prefix char (len>=3) as state 2, and top-2 ending chars (non-prefix) as states 0,1!
    nl_specs = [
        ("Arabic_IbnSina_Qanun", "arabic_ibn_sina_qanun.txt", 0, None),
        ("Hebrew_IbnEzra_Torah", "hebrew_ibn_ezra_torah.txt", 0, None),
        ("Hebrew_Rashi_Torah", "hebrew_rashi_torah.txt", 0, None),
        ("MDU_Chronijcke_1531", "mdu_chronijcke_van_vlaenderen_1531.txt", 0, None),
        ("Latin_MacerFloridus", "latin_macer_floridus.txt", 0, None),
        ("ENHG_Krauterbuch", "enhg_krauterbuch_rezeptsammlung.txt", 0, None),
    ]
    for lbl, fn, sh, fc in nl_specs:
        pgs, _ = pan.load_clean_lines(pan.PERIOD_DIR / fn, max_words=20000, strip_marks=True, strip_heb_punct=True, skip_header_lines=sh, fake_chunk=fc)
        # Convert lines dicts cleanly
        all_ws = [w for p in pgs for ln in p["lines"] for w in ln["words"]]
        top_p = Counter(w[0] for w in all_ws if len(w) >= 3).most_common(1)[0][0]
        top_es = [c for c, _ in Counter(w[-1] for w in all_ws if len(w) >= 2).most_common(2)]
        e0, e1 = top_es[0], top_es[1]
        res = cycle_3edge_z(pgs, lambda w, p0=top_p, a=e0, b=e1: 2 if (len(w) >= 3 and w[0] == p0) else (0 if w[-1] == a else (1 if w[-1] == b else -1)), 250)
        res["tags"] = f"0=-{e0}, 1=-{e1}, 2={top_p}-"
        out["natural_lang_cycles"][lbl] = res

    # Fixed 2-register + 3-slot directional cycle (0=-n -> 1=-y -> 2=qo- -> 0=-n) with Zipf weights + lexical bigrams!
    rng = random.Random(19)
    cons, vows = "bcdfghjklmnpst", "aeiou"
    def mk_w(L, pref="", suff=""):
        bL = max(1, L - len(pref) - len(suff))
        return pref + "".join(rng.choice(cons if i % 2 == 0 else vows) for i in range(bL)) + suff
    pools = {
        "S": [mk_w(rng.choice([2, 3]), "", rng.choice(["l", "r", "n"])) for _ in range(70)],
        "0": [mk_w(rng.choice([4, 5]), rng.choice(["d", "o", "s", "k"]), "n") for _ in range(100)],
        "1": [mk_w(rng.choice([5, 6]), rng.choice(["ch", "sh", "ot", "ol"]), "y") for _ in range(150)],
        "2": [mk_w(rng.choice([6, 7]), "qo", rng.choice(["y", "y", "y", "n", "l"])) for _ in range(130)],
    }
    # Add real Zipf lexical weights + fixed preferred collocation partner per word (mimicking lexicalized phrases!)
    zipf_w = {k: np.array([1.0 / ((i + 1.5) ** 1.1) for i in range(len(v))]) for k, v in pools.items()}
    zipf_w = {k: w / w.sum() for k, w in zipf_w.items()}
    # Each word in slot 0 has 3 favorite partners in slot 1, etc. (real lexical cohesion!)
    partner = {}
    for a, b in (("0", "1"), ("1", "2"), ("2", "0"), ("S", "S"), ("1", "1"), ("2", "2")):
        for w in pools[a]:
            partner[(w, b)] = rng.sample(pools[b], 3)

    pages_syn = []
    for pi in range(83):
        # Strong per-page topical sub-vocab (mimicking 75% page clustering!)
        sub = {k: rng.sample(v, max(10, len(v) // 4)) for k, v in pools.items()}
        lns = []
        for _ in range(25):
            reg = 0 if rng.random() < 0.22 else 1
            slot = str(rng.choice([0, 1, 2]))
            prev = None
            ln = []
            for _ in range(10):
                if reg == 0:
                    if prev and (prev, "S") in partner and rng.random() < 0.45:
                        w = rng.choice(partner[(prev, "S")])
                    else:
                        w = rng.choice(sub["S"]) if rng.random() < 0.78 else rng.choices(pools["S"], weights=zipf_w["S"])[0]
                    prev = w
                    reg = 0 if rng.random() < 0.45 else 1
                else:
                    # 1-way 3-state cycle: 0(-n) -> 1(-y) -> 2(qo-) -> 0(-n)
                    if prev and (prev, slot) in partner and rng.random() < 0.50:
                        w = rng.choice(partner[(prev, slot)])
                    else:
                        w = rng.choice(sub[slot]) if rng.random() < 0.78 else rng.choices(pools[slot], weights=zipf_w[slot])[0]
                    prev = w
                    if slot == "0":
                        slot = "1" if rng.random() < 0.80 else "2"
                    elif slot == "1":
                        slot = "2" if rng.random() < 0.68 else "1"
                    else:
                        slot = "0" if rng.random() < 0.35 else ("1" if rng.random() < 0.55 else "2")
                    reg = 1 if rng.random() < 0.88 else 0
                ln.append(w)
            lns.append(ln)
        pages_syn.append({"page": f"sv2_{pi:02d}", "lines": lns})
    out["synth_v2"] = t2r.eval_synth_4coords(pages_syn)
    dest = AUDIT_DIR / "verify_b_3state_cycle_out.json"
    dest.write_text(json.dumps({"meta": {"runtime_s": round(time.time() - t0, 2)}, "results": out}, indent=2, ensure_ascii=False, default=lambda x: x.item() if hasattr(x, "item") else str(x)), encoding="utf-8")
    print(f"WROTE {dest} in {round(time.time() - t0, 2)}s")
    print("\n=== VOYNICH B 1-WAY CYCLE (ALL vs EXCL_TOP20) ===")
    for k, v in out["voynich_b_loo"].items():
        print(f"  {k:26s} {v}")
    print("\n=== VOYNICH B UNIQUE TYPE-LEVEL PAIRS ===")
    for k, v in out["voynich_b_types"].items():
        print(f"  {k:14s} {v}")
    print("\n=== NATURAL LANGUAGES (top-1 prefix + top-2 endings) ===")
    for k, v in out["natural_lang_cycles"].items():
        print(f"  {k:22s} {v['tags']:20s} 01-10={v['01_minus_10_z']:+6.2f}({v['01:10']}) 12-21={v['12_minus_21_z']:+6.2f}({v['12:21']}) 20-02={v['20_minus_02_z']:+6.2f}({v['20:02']}) coh={v['coherent_cycle']} min={v['min_abs_edge_z']}")
    print("\n=== SYNTH V2 (2-REG + 1-WAY 3-SLOT + ZIPF COLLOCATIONS) ===")
    print(" ", out["synth_v2"])


if __name__ == "__main__":
    main()
