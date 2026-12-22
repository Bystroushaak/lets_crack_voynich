#!/usr/bin/env python3
"""Decisive local control test:
1. Arabic_IbnSina_Qanun (and IbnJazla): does its 1-way (-l -> -y -> a-) cycle survive
   EXCL_TOP20 & unique-type deduplication, or is it just 'فصل في ال-' ("chapter on the")?
   Plus inspect raw sample lines and run raw-word Skip-PPMI (G/F/F:NoEd/l8-16/drop%).
2. Exact empirical 5-state transition matrix for Currier B (ZL & IT):
   [n], [y_dyey], [y_oth], [qo], [other(l,r,etc.)] + Sec B vs Sec S vs Sec H.
3. synth_v3: minimal edit-1-morphological 2-register + 3-state (y<->qo bounce + qo->n)
   + page-topic generator tested on ALL 4 census coords + excl_qo_compact + raw Skip-PPMI!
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
import tracks_123_local as t123  # noqa: E402
import verify_b_3state_cycle as vc  # noqa: E402


def tag_5(w: str) -> str:
    if w.startswith("qo"):
        return "qo"
    if w.endswith("n"):
        return "n"
    if w.endswith("dy") or w.endswith("ey") or w.endswith("eey"):
        return "y_dyey"
    if w.endswith("y"):
        return "y_oth"
    return "oth"


def transition_matrix_5(pages: list[dict]) -> dict:
    states = ["n", "y_dyey", "y_oth", "qo", "oth"]
    mat = {a: Counter() for a in states}
    tot = Counter()
    for p in pages:
        for ln in p["lines"]:
            ts = [tag_5(w) for w in ln["words"]]
            for i in range(len(ts) - 1):
                mat[ts[i]][ts[i + 1]] += 1
                tot[ts[i]] += 1
    out = {}
    for a in states:
        row_sum = max(tot[a], 1)
        out[a] = {
            "n_src": tot[a],
            "pct": {b: round(100 * mat[a][b] / row_sum, 1) for b in states},
            "cnt": {b: mat[a][b] for b in states},
        }
    return out


def check_arabic(fn: str, label: str, max_w: int = 20000) -> dict:
    pgs, _ = pan.load_clean_lines(pan.PERIOD_DIR / fn, max_words=max_w, strip_marks=True, strip_heb_punct=True)
    all_ws = [w for p in pgs for ln in p["lines"] for w in ln["words"]]
    top20 = {w for w, _ in Counter(all_ws).most_common(20)}
    top_p = Counter(w[0] for w in all_ws if len(w) >= 3).most_common(1)[0][0]
    top_es = [c for c, _ in Counter(w[-1] for w in all_ws if len(w) >= 2).most_common(2)]
    e0, e1 = top_es[0], top_es[1]

    def tg(w):
        if len(w) >= 3 and w[0] == top_p:
            return 2
        if w[-1] == e0:
            return 0
        if w[-1] == e1:
            return 1
        return -1

    res_all = vc.cycle_3edge_z(pgs, tg, 250)
    res_loo = vc.cycle_3edge_z(pgs, lambda w: -1 if w in top20 else tg(w), 250)
    seen = set()
    c = Counter()
    for p in pgs:
        for ln in p["lines"]:
            ws = ln["words"]
            for i in range(len(ws) - 1):
                pair = (ws[i], ws[i + 1])
                if pair in seen:
                    continue
                seen.add(pair)
                c[(tg(pair[0]), tg(pair[1]))] += 1

    # Also Skip-PPMI on the same chunk (grouped into 83 pseudo-pages of ~240 words or real lines)
    sp_pages = []
    cur = []
    cw = 0
    for p in pgs:
        for ln in p["lines"]:
            cur.append(ln["words"])
            cw += len(ln["words"])
            if cw >= 240:
                sp_pages.append({"lines": cur})
                cur = []
                cw = 0
    if cur:
        sp_pages.append({"lines": cur})
    # Keep first ~13,000 tokens to match Voynich B raw size in Tracks 1-3
    sp_cut = []
    acc = 0
    for sp in sp_pages:
        sp_cut.append(sp)
        acc += sum(len(x) for x in sp["lines"])
        if acc >= 12900:
            break
    l1_4 = ((1, 0.35), (2, 0.30), (3, 0.20), (4, 0.15))
    l8_16 = tuple((d, 1.0 / 9.0) for d in range(8, 17))
    sp_pgs = [{"page": f"p{i}", "lines": sp["lines"]} for i, sp in enumerate(sp_cut)]
    rg = t123.eval_raw_word_skip_ppmi(sp_pgs, l1_4, False, False, False, n_shuf=100, seed=174)
    rf = t123.eval_raw_word_skip_ppmi(sp_pgs, l1_4, True, False, False, n_shuf=100, seed=174)
    rne = t123.eval_raw_word_skip_ppmi(sp_pgs, l1_4, True, True, False, n_shuf=100, seed=174)
    rm = t123.eval_raw_word_skip_ppmi(sp_pgs, l8_16, True, False, True, n_shuf=100, seed=174)
    drop = round(100.0 * (1.0 - rf["excess_sv_mass"] / max(1e-9, rg["excess_sv_mass"])), 1)

    sample = [" ".join(ln["words"][:12]) for p in pgs[:1] for ln in p["lines"][:5]]
    return {
        "label": label,
        "tags": f"0=-{e0}, 1=-{e1}, 2={top_p}-",
        "top12_words": Counter(all_ws).most_common(12),
        "all": res_all,
        "excl_top20": res_loo,
        "type_level": {
            "unique_pairs": len(seen),
            "01:10": f"{c[(0,1)]}:{c[(1,0)]}",
            "12:21": f"{c[(1,2)]}:{c[(2,1)]}",
            "20:02": f"{c[(2,0)]}:{c[(0,2)]}",
        },
        "skip_ppmi_13k": {
            "n_tok": acc,
            "G": round(rg["excess_sv_mass"], 2),
            "F": round(rf["excess_sv_mass"], 2),
            "F_NoEd": round(rne["excess_sv_mass"], 2),
            "F_l8_16": round(rm["excess_sv_mass"], 2),
            "drop_pct": drop,
        },
        "sample_lines": sample,
    }


def make_synth_v3(seed: int = 23) -> list[dict]:
    """Minimal generative hypothesis matching Currier B empirically:
    - Two sticky length registers (Short <=3 linkers + Long 5-7 cores)
    - Inside Long cores, 3 morphological states with Voynich-B-like Markov-1 rates:
        n  (-aiin/-ain families)   -> y (62%), oth (26%), qo (7%), n (5%)
        y  (-edy/-ey/-dy families) -> qo (34%), y (38%), oth (18%), n (10%)
        qo (qok-/qot- + -edy/-ain) -> y (52%), oth (25%), n (12%), qo (11%)
      (Notice y<->qo bounce produces the Lag-2 y/n tent peak AND vanishes under excl_qo_compact!)
    - Real edit-1 morphological variation (shared stems with suffix/prefix substitutions,
      like qokedy/qokeedy/qokeey & chedy/shedy/chey) + strong per-page topical sub-vocab
      (75% page clustering) + NO brittle 3-partner exact lookup table!
    """
    rng = random.Random(seed)
    s_toks = ["ol", "ar", "or", "al", "dar", "dal", "ok", "ot", "am", "om", "an", "in",
              "air", "oir", "sal", "sar", "ral", "lor", "dol", "kor", "tor", "sor"]
    n_stems = ["d", "ok", "ot", "al", "ar", "r", "k", "t", "s", "l", "ch", "sh", "p", "f", "ol", "or"]
    y_pref = ["ch", "sh", "ot", "ok", "d", "l", "r", "ol", "or", "s", "cth", "k", "t", "ckh", "pch", "tsh"]
    y_suff = ["edy", "eedy", "ey", "eey", "dy", "y"]
    qo_pref = ["qok", "qot", "qol", "qod", "qop"]
    qo_mid = ["e", "ee", "a", "o", ""]
    qo_suff = ["edy", "ey", "aiin", "ain", "al", "ar", "y"]
    oth_pref = ["ch", "sh", "ot", "ok", "ol", "or", "d", "s", "al", "ar", "k"]
    oth_suff = ["al", "ar", "ol", "or", "el", "er", "am", "om", "s"]

    # Build pools with explicit morphological families so edit-1 neighbors exist naturally!
    pool_S = s_toks[:]
    pool_n = [p + sf for p in n_stems for sf in ("aiin", "ain", "in")]
    pool_y = [p + sf for p in y_pref for sf in y_suff]
    pool_qo = [p + m + sf for p in qo_pref for m in qo_mid for sf in qo_suff][:180]
    pool_oth = [p + sf for p in oth_pref for sf in oth_suff]

    # Precompute word-family groups (e.g. same stem -> realistic per-page topic choice!)
    def sample_weighted(pool):
        # Zipf-ish draw without mutating pool
        k = len(pool)
        i = min(k - 1, int((rng.random() ** 1.9) * k))
        return pool[i]

    rng.shuffle(pool_n); rng.shuffle(pool_y); rng.shuffle(pool_qo); rng.shuffle(pool_oth)

    pages = []
    for pi in range(83):
        # Each page picks a topical subset of stems/words (~22% of pool -> strong page clustering)
        sub_S = rng.sample(pool_S, 10)
        sub_n = rng.sample(pool_n, max(8, len(pool_n) // 5))
        sub_y = rng.sample(pool_y, max(12, len(pool_y) // 5))
        sub_qo = rng.sample(pool_qo, max(12, len(pool_qo) // 5))
        sub_oth = rng.sample(pool_oth, max(10, len(pool_oth) // 5))
        lns = []
        for _ in range(31):
            ln = []
            reg = "S" if rng.random() < 0.09 else "L"
            state = rng.choices(["n", "y", "qo", "oth"], weights=[24, 34, 14, 28])[0]
            L_len = rng.randint(6, 11)
            for pos in range(L_len):
                if pos == L_len - 1 and rng.random() < 0.14:
                    reg = "S"
                if reg == "S":
                    w = rng.choice(sub_S) if rng.random() < 0.72 else sample_weighted(pool_S)
                    ln.append(w)
                    reg = "S" if rng.random() < 0.28 else "L"
                    if reg == "L":
                        state = rng.choices(["n", "y", "qo", "oth"], weights=[16, 42, 20, 22])[0]
                else:
                    pool_map = {"n": (sub_n, pool_n), "y": (sub_y, pool_y), "qo": (sub_qo, pool_qo), "oth": (sub_oth, pool_oth)}
                    sp, fp = pool_map[state]
                    w = rng.choice(sp) if rng.random() < 0.75 else sample_weighted(fp)
                    ln.append(w)
                    if state == "n":
                        state = rng.choices(["y", "oth", "qo", "n"], weights=[55, 29, 7, 9])[0]
                    elif state == "y":
                        state = rng.choices(["qo", "y", "oth", "n"], weights=[34, 34, 20, 12])[0]
                    elif state == "qo":
                        state = rng.choices(["y", "oth", "n", "qo"], weights=[50, 26, 14, 10])[0]
                    else:
                        state = rng.choices(["y", "oth", "qo", "n"], weights=[35, 30, 18, 17])[0]
                    reg = "S" if rng.random() < 0.11 else "L"
            lns.append(ln)
        pages.append({"page": f"sv3_{pi:02d}", "lines": lns})
    return pages


def eval_compact_yn(pages: list[dict]) -> dict:
    # Check excl_qo_compact y/n L1/L2/L3 inside synth_v3!
    pgs_c = []
    for p in pages:
        lns = [[w for w in ln if not w.startswith("qo")] for ln in p["lines"]]
        lns = [x for x in lns if len(x) >= 2]
        if lns:
            pgs_c.append({"page": p["page"], "lines": lns})
    def yn_z(pgs):
        rng = random.Random(5)
        pl_all = [[[1 if w[-1] == "y" else (0 if w[-1] == "n" else -1) for w in ln] for ln in p["lines"]] for p in pgs]
        def rate(all_pl, lag):
            s = t = 0
            for pl in all_pl:
                for v in pl:
                    for i in range(len(v) - lag):
                        a, b = v[i], v[i + lag]
                        if a >= 0 and b >= 0:
                            t += 1
                            if a == b: s += 1
            return s / max(t, 1)
        obs = [rate(pl_all, L) for L in (1, 2, 3)]
        nulls = [[] for _ in range(3)]
        for _ in range(150):
            sh = []
            for pl in pl_all:
                bag = [x for v in pl for x in v]
                rng.shuffle(bag)
                idx = 0; sp = []
                for v in pl:
                    sp.append(bag[idx:idx + len(v)]); idx += len(v)
                sh.append(sp)
            for L in range(3):
                nulls[L].append(rate(sh, L + 1))
        return [round((obs[L] - float(np.mean(nulls[L]))) / (float(np.std(nulls[L])) + 1e-12), 2) for L in range(3)]
    return {"all_yn_L123": yn_z(pages), "excl_qo_compact_L123": yn_z(pgs_c)}


def main() -> None:
    t0 = time.time()
    out = {}
    out["arabic_qanun"] = check_arabic("arabic_ibn_sina_qanun.txt", "Arabic_IbnSina_Qanun")
    out["arabic_ibn_jazla"] = check_arabic("arabic_ibn_jazla_taqwim_abdan.txt", "Arabic_IbnJazla_Taqwim")

    zl_b = dd.load_pages_with_meta(pa.ZL_PATH, "B", merge_commas=True, split_drawings=True)
    it_b = dd.load_pages_with_meta(pa.IT_PATH, "B", merge_commas=False, split_drawings=True)
    out["voynich_ZL_B_5state"] = transition_matrix_5(zl_b)
    out["voynich_IT_B_5state"] = transition_matrix_5(it_b)
    out["voynich_ZL_B_secB_5state"] = transition_matrix_5([p for p in zl_b if p.get("section") == "B"])
    out["voynich_ZL_B_secS_5state"] = transition_matrix_5([p for p in zl_b if p.get("section") == "S"])

    sv3 = make_synth_v3(23)
    out["synth_v3_4coords_skip"] = t2r.eval_synth_4coords(sv3)
    out["synth_v3_compact_yn"] = eval_compact_yn(sv3)
    out["synth_v3_cycle"] = vc.cycle_3edge_z(
        [{"page": p["page"], "lines": [{"words": ln} for ln in p["lines"]]} for p in sv3],
        lambda w: 2 if w.startswith("qo") else (0 if w[-1] == "n" else (1 if w[-1] == "y" else -1)),
        200,
    )

    dest = AUDIT_DIR / "arabic_qanun_and_synth_v3_out.json"
    dest.write_text(json.dumps({"meta": {"runtime_s": round(time.time() - t0, 2)}, "results": out}, indent=2, ensure_ascii=False, default=lambda x: x.item() if hasattr(x, "item") else str(x)), encoding="utf-8")
    print(f"WROTE {dest} in {round(time.time() - t0, 2)}s")

    for k in ("arabic_qanun", "arabic_ibn_jazla"):
        a = out[k]
        print(f"\n=== {a['label']} ({a['tags']}) ===")
        print("  top12:", a["top12_words"][:8])
        print("  ALL:       ", a["all"])
        print("  EXCL_TOP20:", a["excl_top20"])
        print("  TYPE_LEVEL:", a["type_level"])
        print("  SKIP_PPMI: ", a["skip_ppmi_13k"])
        print("  SAMPLE[0]: ", a["sample_lines"][0][:100])

    print("\n=== VOYNICH ZL_B 5-STATE TRANSITION % (row -> col) ===")
    for s, rv in out["voynich_ZL_B_5state"].items():
        print(f"  {s:7s} (n={rv['n_src']:5d}): {rv['pct']}")
    print("=== VOYNICH ZL_B SEC B (Q13) 5-STATE % ===")
    for s, rv in out["voynich_ZL_B_secB_5state"].items():
        print(f"  {s:7s} (n={rv['n_src']:5d}): {rv['pct']}")

    print("\n=== SYNTH V3 ===")
    print("  4coords+skip:", out["synth_v3_4coords_skip"])
    print("  compact_yn:  ", out["synth_v3_compact_yn"])
    print("  cycle:       ", out["synth_v3_cycle"])


if __name__ == "__main__":
    main()
