#!/usr/bin/env python3
"""
M72: Turing Sync-Run Forensics, M59 0-PT Calibration, and Breaking M68_B_CONT.

Follows up M70's breakthrough K3 detector (SYNC_RATIO = BgFol / K4_Same):
  1. Calibrates K3 directly on 0-plaintext M59 (with authentic Section/Hand + Bifolio
     weather, 100% RT, ODD-trained) alongside M68_NULL_2GRAM_SHUF, M68_A, M68_B_CONT,
     and M70_SLOW_PARA (all 100% RT).
  2. Tests 3 sharper Turing sync probes specifically designed to separate continuous
     two-speed autokey M68_B_CONT from 0-plaintext weather:
       - K3_ALL:  BgFol% / K4_Same% (all 2-word hits on folio)
       - K3_RARE: BgFol_rare% / K4_Same_rare% (excluding pairs where BOTH words are in top-25!)
       - K3_DIST: Near-window (|j-i| <= 40 words) vs Far-window (|j-i| > 80 words) sync ratio
       - K3_STEP4: 4th-word continuation P(w_{i+3}==w_{j+3} | 3-word hit on folio)
  3. Forensically inspects EVERY matched 3-word folio run in CURRIER_B_ZL and CURRIER_B_IT
     (classifying top-25 boilerplate vs rare-word runs vs lag+2/AA repetitions).
"""

from __future__ import annotations

import importlib.util
import os
import random
import sys
from collections import Counter, defaultdict

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "2026-12-24_astrolab_lab"))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
import harness

harness.attach_voynich_box()


def load_mod(name: str, rel_path: str):
    p = rel_path
    spec = importlib.util.spec_from_file_location(name, p)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


m68_mod = load_mod("m68_mod", os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "2026-12-24_lab_m68_zipf_two_speed_detector", "machine.py"))
m59_mod = load_mod("m59_mod", os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "2026-12-24_lab_m59_unified_codex_pme_closure", "machine.py"))


class M70SlowParaWheel(m68_mod.M68ZipfTwoSpeedSliceWheel):
    def _step_state(self, s_fast: int, s_slow: int, unit) -> tuple[int, int]:
        c1, c2 = unit
        s_fast = (s_fast + c2 + 1) % 17
        return s_fast, s_slow


def m59_to_folios(pages_meta: list[dict], syn_paras: list[dict]) -> list[dict]:
    by_f = defaultdict(list)
    for par in syn_paras:
        by_f[par["folio"]].append(par["lines"])
    out = []
    for idx, m in enumerate(pages_meta):
        f = m["folio"]
        if f in by_f:
            out.append({"folio": f, "idx": idx, "paras": by_f[f]})
    return out


# ---------------------------------------------------------------------------
# Turing Sync-Run Probe Battery (ALL, RARE, NEAR vs FAR, 4th-word, Forensics)
# ---------------------------------------------------------------------------

def analyze_turing_sync(label: str, folios: list[dict], dump_forensics: bool = False) -> dict:
    # Flatten each folio into within-line word sequences, tracking folio-level word index
    all_w = [w for fol in folios for par in fol["paras"] for ln in par for w in ln]
    wc = Counter(all_w)
    top25 = set(w for w, _ in wc.most_common(25))

    # K4: Same-folio 1-word follow rate (ALL and RARE where w_i not in top25)
    k4_all_h, k4_all_t = 0, 0
    k4_rare_h, k4_rare_t = 0, 0

    # K3: 2-word hit on same folio -> 3rd word match (ALL, RARE, NEAR<=40, FAR>80)
    k3_all_h, k3_all_t = 0, 0
    k3_rare_h, k3_rare_t = 0, 0
    k3_near_h, k3_near_t = 0, 0
    k3_far_h, k3_far_t = 0, 0

    # K3_STEP4: 3-word hit on same folio -> 4th word match
    k4step_h, k4step_t = 0, 0

    # Cross-folio global 2-word baseline (sampled pairs across different folios)
    glob_bg_map = defaultdict(list)

    matched_3runs = []

    for fol in folios:
        fname = fol["folio"]
        # Collect (global_pos_in_folio, w_i, w_{i+1}, w_{i+2}, w_{i+3}) within lines
        pos = 0
        unigrams = defaultdict(list)   # w -> [(pos, next_w)]
        bigrams = defaultdict(list)    # (w1, w2) -> [(pos, next_w, next2_w)]
        trigrams = defaultdict(list)   # (w1, w2, w3) -> [(pos, next_w)]

        for par in fol["paras"]:
            for ln in par:
                L = len(ln)
                for i in range(L):
                    if i + 1 < L:
                        unigrams[ln[i]].append((pos + i, ln[i + 1]))
                    if i + 2 < L:
                        w3 = ln[i + 2]
                        w4 = ln[i + 3] if i + 3 < L else None
                        bigrams[(ln[i], ln[i + 1])].append((pos + i, w3, w4))
                        glob_bg_map[(ln[i], ln[i + 1])].append((fname, w3))
                    if i + 3 < L:
                        trigrams[(ln[i], ln[i + 1], ln[i + 2])].append((pos + i, ln[i + 3]))
                pos += L

        # Evaluate K4 (same-folio 1-word follow, non-overlapping |p2-p1| >= 2)
        for w, occs in unigrams.items():
            m = len(occs)
            if m < 2:
                continue
            is_rare = w not in top25
            for a in range(m):
                pa, na = occs[a]
                for b in range(a + 1, m):
                    pb, nb = occs[b]
                    if pb - pa < 2:
                        continue
                    k4_all_t += 1
                    hit = int(na == nb)
                    k4_all_h += hit
                    if is_rare:
                        k4_rare_t += 1
                        k4_rare_h += hit

        # Evaluate K3 (same-folio 2-word hit -> 3rd word, non-overlapping |p2-p1| >= 3)
        for (w1, w2), occs in bigrams.items():
            m = len(occs)
            if m < 2:
                continue
            is_rare = (w1 not in top25) or (w2 not in top25)
            for a in range(m):
                pa, na, _ = occs[a]
                for b in range(a + 1, m):
                    pb, nb, _ = occs[b]
                    dist = pb - pa
                    if dist < 3:
                        continue
                    hit = int(na == nb)
                    k3_all_t += 1
                    k3_all_h += hit
                    if is_rare:
                        k3_rare_t += 1
                        k3_rare_h += hit
                    if dist <= 40:
                        k3_near_t += 1
                        k3_near_h += hit
                    elif dist > 80:
                        k3_far_t += 1
                        k3_far_h += hit
                    if hit:
                        matched_3runs.append((fname, dist, w1, w2, na, w1 in top25, w2 in top25, na in top25))

        # Evaluate K3_STEP4 (same-folio 3-word hit -> 4th word, |p2-p1| >= 4)
        for tri, occs in trigrams.items():
            m = len(occs)
            if m < 2:
                continue
            for a in range(m):
                pa, na = occs[a]
                for b in range(a + 1, m):
                    pb, nb = occs[b]
                    if pb - pa < 4:
                        continue
                    k4step_t += 1
                    k4step_h += int(na == nb)

    # Global cross-folio 2-word baseline (different folios)
    rng = random.Random(7201)
    g_h, g_t = 0, 0
    for bg, occs in glob_bg_map.items():
        if len(occs) < 2:
            continue
        # Sample up to 40 pairs per bigram to keep fast
        n_o = len(occs)
        if n_o <= 10:
            for a in range(n_o):
                for b in range(a + 1, n_o):
                    if occs[a][0] != occs[b][0]:
                        g_t += 1
                        g_h += int(occs[a][1] == occs[b][1])
        else:
            for _ in range(40):
                a, b = rng.sample(range(n_o), 2)
                if occs[a][0] != occs[b][0]:
                    g_t += 1
                    g_h += int(occs[a][1] == occs[b][1])

    k4_all = 100.0 * k4_all_h / max(1, k4_all_t)
    k4_rare = 100.0 * k4_rare_h / max(1, k4_rare_t)
    k3_all = 100.0 * k3_all_h / max(1, k3_all_t)
    k3_rare = 100.0 * k3_rare_h / max(1, k3_rare_t)
    k3_near = 100.0 * k3_near_h / max(1, k3_near_t)
    k3_far = 100.0 * k3_far_h / max(1, k3_far_t)
    k3_glob = 100.0 * g_h / max(1, g_t)
    k4step = 100.0 * k4step_h / max(1, k4step_t)

    sync_all = k3_all / max(1e-6, k4_all)
    sync_rare = k3_rare / max(1e-6, k4_rare)
    sync_near_far = k3_near / max(1e-6, k3_far) if k3_far > 0 else float("nan")

    res = {
        "label": label,
        "k4_all": k4_all, "k4_rare": k4_rare,
        "k3_all": k3_all, "k3_all_n": k3_all_t, "k3_all_h": k3_all_h,
        "k3_rare": k3_rare, "k3_rare_n": k3_rare_t, "k3_rare_h": k3_rare_h,
        "k3_near": k3_near, "k3_near_n": k3_near_t,
        "k3_far": k3_far, "k3_far_n": k3_far_t,
        "k3_glob": k3_glob,
        "sync_all": sync_all, "sync_rare": sync_rare,
        "k4step": k4step, "k4step_n": k4step_t, "k4step_h": k4step_h,
        "runs": matched_3runs,
    }

    if dump_forensics:
        n_r = len(matched_3runs)
        all_top25 = sum(1 for r in matched_3runs if r[5] and r[6] and r[7])
        has_aa_aba = sum(1 for r in matched_3runs if r[2] == r[3] or r[3] == r[4] or r[2] == r[4])
        truly_rare = [r for r in matched_3runs if (not r[5] and not r[6]) or (not r[6] and not r[7])]
        print(f"\n  [FORENSICS {label}] total 3-word folio matches = {n_r}:")
        print(f"    all-in-top25 boilerplate = {all_top25}/{n_r} ({100*all_top25/max(1,n_r):.1f}%)")
        print(f"    contains AA or ABA repeat = {has_aa_aba}/{n_r} ({100*has_aa_aba/max(1,n_r):.1f}%)")
        print(f"    contains >=2 non-top25 words = {len(truly_rare)}/{n_r}")
        for r in matched_3runs[:20]:
            tflags = "".join("T" if x else "R" for x in r[5:8])
            print(f"      {r[0]:6s} d={r[1]:3d} [{tflags}] {r[2]} {r[3]} {r[4]}")

    return res


def main() -> None:
    print("=== M72: Turing Sync-Run Forensics, M59 0-PT Calibration & M68_B_CONT Multi-Seed Audit ===")
    b_zl = m68_mod.load_b_structure("zl")
    b_it = m68_mod.load_b_structure("it")
    odd_zl = [fol for fol in b_zl if fol["idx"] % 2 == 1]

    pt_latin = m68_mod.load_latin_stream(90000)
    latin_digrams = [(pt_latin[i], pt_latin[i + 1]) for i in range(0, len(pt_latin) - 1, 2)]
    rng_sh = random.Random(7099)
    shuf_dg = list(latin_digrams)
    rng_sh.shuffle(shuf_dg)
    pt_shuf_2gram = [x for pair in shuf_dg for x in pair]

    dg_cnt = Counter(latin_digrams)
    all_pairs = [(a, b) for a in range(17) for b in range(17)]
    all_pairs.sort(key=lambda p: (-dg_cnt[p], p))
    ranks = {p: i for i, p in enumerate(all_pairs)}
    seam_ranked, e_cls_fn = m68_mod.build_zipf_odd_tables(odd_zl)

    # 1. M68 models (all 100% RT)
    w_null = m68_mod.M68ZipfTwoSpeedSliceWheel(seam_ranked, e_cls_fn, ranks, "2CH_VAR_START", seed=6801)
    f_null, ok0, t0 = w_null.write_and_verify_codex(b_zl, pt_shuf_2gram)

    w_a = m68_mod.M68ZipfTwoSpeedSliceWheel(seam_ranked, e_cls_fn, ranks, "2CH_VAR_START", seed=6801)
    f_a, ok1, t1 = w_a.write_and_verify_codex(b_zl, pt_latin)

    w_sp = M70SlowParaWheel(seam_ranked, e_cls_fn, ranks, "2CH_VAR_START", seed=6801)
    f_sp, ok3, t3 = w_sp.write_and_verify_codex(b_zl, pt_latin)

    # Pool 5 independent seeds of M68_B_CONT (and 5 seeds of NULL) for high-power test on M68_B_CONT!
    b_cont_folios_5x = []
    null_cont_folios_5x = []
    for sd in range(5):
        wb = m68_mod.M68ZipfTwoSpeedSliceWheel(seam_ranked, e_cls_fn, ranks, "2CH_NO_LINE_RESET", seed=6810 + sd)
        fb, okb, tb = wb.write_and_verify_codex(b_zl, pt_latin[sd * 1000 : sd * 1000 + 60000])
        assert okb == tb
        for fol in fb:
            b_cont_folios_5x.append({"folio": f"{fol['folio']}_s{sd}", "idx": fol["idx"], "paras": fol["paras"]})

        wn = m68_mod.M68ZipfTwoSpeedSliceWheel(seam_ranked, e_cls_fn, ranks, "2CH_NO_LINE_RESET", seed=6820 + sd)
        fn, okn, tn = wn.write_and_verify_codex(b_zl, pt_shuf_2gram[sd * 1000 : sd * 1000 + 60000])
        assert okn == tn
        for fol in fn:
            null_cont_folios_5x.append({"folio": f"{fol['folio']}_s{sd}", "idx": fol["idx"], "paras": fol["paras"]})

    # 2. M59 0-plaintext codex with authentic bifolio weather (100% RT, ODD-trained)
    codex_meta = m59_mod.load_codex_meta()
    pm_zl, _, par_zl = m59_mod.load_b_data("zl", codex_meta)
    w_m59 = m59_mod.M59FullCodexPMEWheel(seed=5901)
    w_m59.fit_odd(pm_zl, par_zl)
    _, syn_par_m59, rt_m59 = w_m59.generate_codex(pm_zl, par_zl, seed=5902)
    f_m59 = m59_to_folios(pm_zl, syn_par_m59)

    assert ok0 == t0 and ok1 == t1 and ok3 == t3 and rt_m59 == 100.0
    print(f"RT 100% PASS: NULL({ok0}), M68_A({ok1}), M70_SLOW_PARA({ok3}), M68_B_CONT(5x), M59_0PT({rt_m59:.1f}%)\n")

    print(
        f"{'Corpus':<22s} | {'K4_all/rare':<11s} | {'K3_all% (h/n)':<15s} | {'SYNC_ALL':>8s} | "
        f"{'K3_rare% (h/n)':<15s} | {'SYNC_RARE':>9s} | {'NEAR<=40 vs FAR>80':<18s} | {'STEP4 (h/n)'}"
    )
    print("-" * 128)
    for name, fols, dump in [
        ("M68_NULL_2GRAM_SHUF", f_null, False),
        ("M68_NULL_CONT_5x", null_cont_folios_5x, False),
        ("M68_B_CONT_5x (Latin)", b_cont_folios_5x, False),
        ("M68_A_2SPD (Latin)", f_a, False),
        ("M70_SLOW_PARA (Latin)", f_sp, False),
        ("M59_0PT_CODEX (ODD)", f_m59, False),
        ("CURRIER_B_ZL", b_zl, True),
        ("CURRIER_B_IT", b_it, True),
    ]:
        r = analyze_turing_sync(name, fols, dump_forensics=dump)
        print(
            f"{name:<22s} | {r['k4_all']:4.2f}/{r['k4_rare']:4.2f}% | "
            f"{r['k3_all']:5.2f}% ({r['k3_all_h']:2d}/{r['k3_all_n']:4d}) | {r['sync_all']:7.2f}x | "
            f"{r['k3_rare']:5.2f}% ({r['k3_rare_h']:2d}/{r['k3_rare_n']:4d}) | {r['sync_rare']:8.2f}x | "
            f"{r['k3_near']:5.2f}% vs {r['k3_far']:5.2f}% | "
            f"{r['k4step']:5.1f}% ({r['k4step_h']}/{r['k4step_n']})"
        )


if __name__ == "__main__":
    main()
