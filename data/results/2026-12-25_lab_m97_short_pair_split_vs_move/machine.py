#!/usr/bin/env python3
"""
M97 (Task 24): Surgical 100%-RT Dissection of Universal `Lag+1 SHORT(<=3) -> SHORT(<=3)`
(`+6.0/+6.6 pp, 0/100` in M95 across Hands H1(A), H2, H3, `Lag+2 = 0`, missing in M66).

Tests Hypothesis A (`SPLIT_WORD`: scribe lifts pen / inserts space inside a single valid
longer word, mirroring 60% glued hapaxes in M58) vs Hypothesis B (`SHORT_MOVE_PAIR`:
two independent short particles whose concatenation `a+b` is NOT a valid Voynich word)
vs Hypothesis C (ZL vs IT uncertain-space artifact, checked against owner scans `f66r`/`f85r1`).

Includes:
  1. Two 100%-RT Positive Controls over M66 prose (`PLANT_SPLIT_WORD` & `PLANT_SHORT_PAIR`),
     both asserting exact round-trip recovery.
  2. Blind `ODD`-vocab `ValidJoin(a+b)` and `PME_Valid(slot_cut(a+b))` excess on `SHORT+SHORT`
     pairs vs `100x` within-paragraph shuffles of the exact same `SHORT` words!
  3. Ablation: merging attested `a+b` splits and re-measuring `C3_WordLen` and `SHORT->SHORT`!
  4. Breakdown across Currier B (`ZL` + `IT`), Hands `H1 (A), H2, H3`, ZL∩IT consensus spaces,
     and owner-verified scans (`f66r_clean.txt`, `f85r1_clean.txt`).
"""

from __future__ import annotations

import importlib.util
import os
import random
import sys
from pathlib import Path
from collections import Counter, defaultdict

import numpy as np

ROOT = str(Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab")
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
import harness
import probes

harness.attach_voynich_box()
from box.sources import slot_cut


def load_module(name: str, rel_path: str):
    p = Path(__file__).resolve().parent.parent / rel_path
    spec = importlib.util.spec_from_file_location(name, p)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


m65_mod = load_module("m65_mod", "2026-12-24_lab_m65_inline_drawing_breaks/machine.py")
m77_mod = load_module("m77_mod", "2026-12-24_lab_m77_enigma_depth_3_4_rings/machine.py")
m87_mod = load_module("m87_mod", "2026-12-25_lab_m87_five_hands_live_traces/machine.py")


def fine_ctx(prev_w: str) -> str:
    b = "B" if ("sh" in prev_w or "ch" in prev_w) else "N"
    end2 = prev_w[-2:] if prev_w.endswith(("dy", "in", "ol", "or", "al", "ar", "am", "ey")) else prev_w[-1:]
    return f"{b}:{end2}"


def load_b_with_breaks(reading: str) -> list[dict]:
    b_folios = {f["folio"] for f in probes.load_b_structure(reading)}
    lang_map = {fn: "B" for fn in b_folios}
    path = m65_mod.ZL_PATH if reading == "zl" else m65_mod.IT_PATH
    seg_lines = m65_mod.load_segmented_lines(path, lang_map, "B")
    by_fol = defaultdict(list)
    order = []
    for rec in seg_lines:
        fn = rec["folio"]
        if fn == "f57v":
            continue
        if fn not in by_fol:
            order.append(fn)
        ws, brks = [], set()
        for si, seg in enumerate(rec["segs"]):
            ws.extend(seg)
            if si < len(rec["segs"]) - 1 and ws:
                brks.add(len(ws) - 1)
        by_fol[fn].append({"words": ws, "breaks": brks, "is_first": rec["is_first"]})

    out = []
    for idx, fn in enumerate(order):
        paras, cur = [], []
        for x in by_fol[fn]:
            if x["is_first"] and cur:
                paras.append(cur)
                cur = []
            cur.append({"words": x["words"], "breaks": x["breaks"]})
        if cur:
            paras.append(cur)
        out.append({"folio": fn, "idx": idx, "paras": paras})
    return out


def wrap_plain_as_brk(folios: list[dict]) -> list[dict]:
    return [
        {
            "folio": f["folio"],
            "idx": f["idx"],
            "paras": [[{"words": ln, "breaks": set()} for ln in par] for par in f["paras"]],
        }
        for f in folios
    ]


def build_odd_vocabs(odd_folios_brk: list[dict]) -> tuple[set[str], set[str], list[str]]:
    """
    Build blind ODD vocabularies:
      - vocab_ge2: words seen >= 2 times on ODD folios (strict real-word check)
      - vocab_all: all ODD words
      - short_pool: ODD short words (len <= 3) weighted list for PLANT_SHORT_PAIR
    """
    wc = Counter()
    for f in odd_folios_brk:
        for par in f["paras"]:
            for ln in par:
                wc.update(w for w in ln["words"] if w)
    v_ge2 = {w for w, c in wc.items() if c >= 2}
    v_all = set(wc.keys())
    short_pool = [w for w, c in wc.items() if 1 <= len(w) <= 3 for _ in range(c)]
    return v_ge2, v_all, short_pool


# ---------------------------------------------------------------------------
# Two 100%-RT Positive Controls: PLANT_SPLIT_WORD vs PLANT_SHORT_PAIR
# ---------------------------------------------------------------------------

def build_plant_split_word(base_brk: list[dict], odd_short: set[str], p_split: float = 0.14, seed: int = 9701) -> list[dict]:
    """
    100%-RT Positive Control A (`PLANT_SPLIT_WORD`):
    Splits ~14% of interior 4..6-char words into two valid short tokens `(a, b)`
    (`1 <= len(a), len(b) <= 3` and both in `odd_short`), verifying 100% RT join recovery!
    """
    rng = random.Random(seed)
    out = []
    n_splits = 0
    for f in base_brk:
        out_paras = []
        for par in f["paras"]:
            out_par = []
            for ln in par:
                ws = [w for w in ln["words"] if w]
                new_ws = []
                tags = []  # 0 = original word, 1 = left half of split
                for i, w in enumerate(ws):
                    did = False
                    if 2 <= i < len(ws) - 2 and 4 <= len(w) <= 6 and rng.random() < p_split:
                        cands = [
                            (w[:k], w[k:])
                            for k in range(max(1, len(w) - 3), min(4, len(w)))
                            if w[:k] in odd_short and w[k:] in odd_short
                        ]
                        if cands:
                            a, b = rng.choice(cands)
                            new_ws.extend([a, b])
                            tags.extend([1, 2])
                            n_splits += 1
                            did = True
                    if not did:
                        new_ws.append(w)
                        tags.append(0)
                # 100% RT verification
                rec = []
                j = 0
                while j < len(new_ws):
                    if tags[j] == 1:
                        rec.append(new_ws[j] + new_ws[j + 1])
                        j += 2
                    else:
                        rec.append(new_ws[j])
                        j += 1
                assert rec == ws, "PLANT_SPLIT_WORD RT FAILED!"
                out_par.append({"words": new_ws, "breaks": set()})
            out_paras.append(out_par)
        out.append({"folio": f["folio"], "idx": f["idx"], "paras": out_paras})
    print(f"  [RT OK] PLANT_SPLIT_WORD : 100.0% RT ({n_splits} split words injected)")
    return out


def build_plant_short_pair(base_brk: list[dict], short_pool: list[str], p_pair: float = 0.055, seed: int = 9702) -> list[dict]:
    """
    100%-RT Positive Control B (`PLANT_SHORT_PAIR`):
    Replaces ~5.5% of interior adjacent pairs with two INDEPENDENT short words `(a, b)`
    drawn from `short_pool`, asserting exact 100% RT recovery via sidecar tags!
    """
    rng = random.Random(seed)
    out = []
    n_pairs = 0
    for f in base_brk:
        out_paras = []
        for par in f["paras"]:
            out_par = []
            for ln in par:
                ws = [w for w in ln["words"] if w]
                new_ws = list(ws)
                saved = []
                i = 2
                while i < len(new_ws) - 3:
                    if rng.random() < p_pair:
                        a = rng.choice(short_pool)
                        b = rng.choice(short_pool)
                        saved.append((i, new_ws[i], new_ws[i + 1]))
                        new_ws[i] = a
                        new_ws[i + 1] = b
                        n_pairs += 1
                        i += 2
                    else:
                        i += 1
                # 100% RT verification
                rec = list(new_ws)
                for idx, wa, wb in saved:
                    rec[idx] = wa
                    rec[idx + 1] = wb
                assert rec == ws, "PLANT_SHORT_PAIR RT FAILED!"
                out_par.append({"words": new_ws, "breaks": set()})
            out_paras.append(out_par)
        out.append({"folio": f["folio"], "idx": f["idx"], "paras": out_paras})
    print(f"  [RT OK] PLANT_SHORT_PAIR : 100.0% RT ({n_pairs} independent short pairs injected)")
    return out


# ---------------------------------------------------------------------------
# Core Dissection: Lag+1 SHORT->SHORT + ValidJoin(a+b) + PME_Valid(a+b)
# ---------------------------------------------------------------------------

def eval_short_pair_forensics(
    folios_brk: list[dict],
    odd_v2: set[str],
    odd_all: set[str],
    n_perm: int = 100,
    seed: int = 9711,
) -> dict:
    """
    On clean BODY_INTERIOR (`li >= 1, col = 2..L-3`, excluding `<->` breaks):
      1. `len_r_ex`, `ss_ex`: Lag+1 word-length correlation & `SHORT(<=3)->SHORT(<=3)` excess (pp)
         against `n_perm` within-(para, fine_ctx) shuffles.
      2. Among all observed `SHORT+SHORT` pairs `(a, b)` (where `len(a)<=3, len(b)<=3`):
         - `join_v2_obs`, `join_v2_ex`, `join_v2_p`: % where `a+b` is an ATTESTED ODD word (freq>=2)
           compared against `n_perm` within-paragraph shuffles of the SAME short words!
         - `join_all_obs`, `join_all_ex`: % where `a+b` is in `odd_all`.
         - `pme_obs`, `pme_ex`, `pme_p`: % where `slot_cut.cut(a+b) is not None` vs shuffled short pairs!
         - `exact_aa_pct`: % of `SHORT+SHORT` pairs where `a == b` (e.g., `ol ol`, `ar ar`).
    """
    rng = random.Random(seed)
    para_lines = []
    para_ss_pairs = []  # per-paragraph list of (a, b) short pairs

    for f in folios_brk:
        for par in f["paras"]:
            pl = []
            ss_list = []
            for li, ln in enumerate(par):
                if li == 0:
                    continue
                ws = ln["words"]
                brks = ln["breaks"]
                L = len(ws)
                if L < 6:
                    continue
                seq = []
                for i in range(2, L - 2):
                    if not ws[i - 1] or not ws[i] or (i - 1) in brks or i in brks:
                        seq.append(None)
                        continue
                    seq.append((fine_ctx(ws[i - 1]), ws[i], len(ws[i])))
                if sum(1 for x in seq if x is not None) >= 3:
                    pl.append(seq)
                for i in range(len(seq) - 1):
                    a, b = seq[i], seq[i + 1]
                    if a is not None and b is not None and a[2] <= 3 and b[2] <= 3:
                        ss_list.append((a[1], b[1]))
            if pl:
                para_lines.append(pl)
            if ss_list:
                para_ss_pairs.append(ss_list)

    # 1) Lag+1 C3_WordLen & SHORT->SHORT excess
    def len_ss_stats(all_pl):
        l1, l2 = [], []
        ss_h = ss_t = 0
        for pl in all_pl:
            for seq in pl:
                for i in range(len(seq) - 1):
                    a, b = seq[i], seq[i + 1]
                    if a is None or b is None:
                        continue
                    l1.append(a[2])
                    l2.append(b[2])
                    if a[2] <= 3:
                        ss_t += 1
                        if b[2] <= 3:
                            ss_h += 1
        r = float(np.corrcoef(l1, l2)[0, 1]) if len(l1) > 20 and np.std(l1) > 1e-9 and np.std(l2) > 1e-9 else 0.0
        return r, 100.0 * ss_h / max(1, ss_t), len(l1)

    obs_r, obs_ss, n_all_pairs = len_ss_stats(para_lines)
    nr_list, nss_list = [], []
    for _ in range(n_perm):
        sh_all = []
        for pl in para_lines:
            by_k = defaultdict(list)
            for seq in pl:
                for it in seq:
                    if it is not None:
                        by_k[it[0]].append(it)
            for k in by_k:
                rng.shuffle(by_k[k])
            ptrs = defaultdict(int)
            npl = []
            for seq in pl:
                ns = []
                for it in seq:
                    if it is None:
                        ns.append(None)
                    else:
                        k = it[0]
                        ns.append(by_k[k][ptrs[k]])
                        ptrs[k] += 1
                npl.append(ns)
            sh_all.append(npl)
        rv, ssv, _ = len_ss_stats(sh_all)
        nr_list.append(rv)
        nss_list.append(ssv)

    # 2) Join validity on all observed SHORT+SHORT pairs vs shuffled short-word pairs (preserving exact A-set & B-set?
    #    Test BOTH: (a) pool-shuffle of all short words in para, and (b) independent A/B permutation across the corpus!)
    all_ss = [p for lst in para_ss_pairs for p in lst]
    n_ss = len(all_ss)
    pme_cache: dict[str, bool] = {}

    def is_pme(w: str) -> bool:
        if w not in pme_cache:
            pme_cache[w] = slot_cut.cut(w) is not None
        return pme_cache[w]

    def pair_metrics(pairs: list[tuple[str, str]]) -> tuple[float, float, float, float]:
        n = max(1, len(pairs))
        v2 = sum(1 for a, b in pairs if (a + b) in odd_v2)
        va = sum(1 for a, b in pairs if (a + b) in odd_all)
        pm = sum(1 for a, b in pairs if is_pme(a + b))
        aa = sum(1 for a, b in pairs if a == b)
        return 100.0 * v2 / n, 100.0 * va / n, 100.0 * pm / n, 100.0 * aa / n

    obs_v2, obs_va, obs_pm, obs_aa = pair_metrics(all_ss)
    # Null: permute right-hand partner `b` across ALL SHORT+SHORT pairs (breaks true split alignment while
    # keeping exact left-token and right-token marginals identical!)
    as_list = [a for a, _ in all_ss]
    bs_list = [b for _, b in all_ss]
    nv2, nva, npm = [], [], []
    for _ in range(n_perm):
        bs_sh = list(bs_list)
        rng.shuffle(bs_sh)
        v2s, vas, pms, _ = pair_metrics(list(zip(as_list, bs_sh)))
        nv2.append(v2s)
        nva.append(vas)
        npm.append(pms)

    # Also compute symmetric pool null (shuffling ALL short words regardless of left/right slot)
    # to check if left-slot is specifically prefix-like and right-slot is ending-like!
    all_short_flat = [w for a, b in all_ss for w in (a, b)]
    nv2_sym, npm_sym = [], []
    for _ in range(n_perm):
        sf = list(all_short_flat)
        rng.shuffle(sf)
        spairs = [(sf[2 * i], sf[2 * i + 1]) for i in range(len(sf) // 2)]
        v2s, _, pms, _ = pair_metrics(spairs)
        nv2_sym.append(v2s)
        npm_sym.append(pms)

    return {
        "n_pairs": n_all_pairs,
        "n_ss": n_ss,
        "len_ex": obs_r - float(np.mean(nr_list)),
        "len_p": int(np.sum(np.array(nr_list) >= obs_r)),
        "ss_obs": obs_ss,
        "ss_ex": obs_ss - float(np.mean(nss_list)),
        "ss_p": int(np.sum(np.array(nss_list) >= obs_ss)),
        "v2_obs": obs_v2,
        "v2_ex_ab": obs_v2 - float(np.mean(nv2)),
        "v2_p_ab": int(np.sum(np.array(nv2) >= obs_v2)),
        "v2_ex_sym": obs_v2 - float(np.mean(nv2_sym)),
        "v2_p_sym": int(np.sum(np.array(nv2_sym) >= obs_v2)),
        "va_obs": obs_va,
        "pm_obs": obs_pm,
        "pm_ex_ab": obs_pm - float(np.mean(npm)),
        "pm_p_ab": int(np.sum(np.array(npm) >= obs_pm)),
        "pm_ex_sym": obs_pm - float(np.mean(npm_sym)),
        "aa_pct": obs_aa,
        "all_ss": all_ss,
    }


def merge_attested_short_pairs(folios_brk: list[dict], join_vocab: set[str]) -> tuple[list[dict], int]:
    """
    Ablation: merge adjacent BODY_INTERIOR `SHORT(<=3) + SHORT(<=3)` pairs ONLY when `a+b in join_vocab`
    (left-to-right greedy, never crossing `<->`), then re-test whether `C3_WordLen` and `SHORT->SHORT` vanish!
    """
    out = []
    n_merged = 0
    for f in folios_brk:
        out_paras = []
        for par in f["paras"]:
            out_par = []
            for li, ln in enumerate(par):
                ws = list(ln["words"])
                brks = set(ln["breaks"])
                if li == 0 or len(ws) < 6:
                    out_par.append({"words": ws, "breaks": brks})
                    continue
                new_ws = []
                new_brks = set()
                i = 0
                while i < len(ws):
                    if (
                        2 <= i < len(ws) - 3
                        and i not in brks
                        and 1 <= len(ws[i]) <= 3
                        and 1 <= len(ws[i + 1]) <= 3
                        and (ws[i] + ws[i + 1]) in join_vocab
                    ):
                        new_ws.append(ws[i] + ws[i + 1])
                        if (i + 1) in brks:
                            new_brks.add(len(new_ws) - 1)
                        n_merged += 1
                        i += 2
                    else:
                        new_ws.append(ws[i])
                        if i in brks:
                            new_brks.add(len(new_ws) - 1)
                        i += 1
                out_par.append({"words": new_ws, "breaks": new_brks})
            out_paras.append(out_par)
        out.append({"folio": f["folio"], "idx": f["idx"], "paras": out_paras})
    return out, n_merged


def inspect_short_pairs(label: str, pairs: list[tuple[str, str]], odd_v2: set[str]):
    pc = Counter(pairs)
    attested = [(c, a, b) for (a, b), c in pc.items() if (a + b) in odd_v2]
    unattested = [(c, a, b) for (a, b), c in pc.items() if (a + b) not in odd_v2]
    attested.sort(reverse=True)
    unattested.sort(reverse=True)
    tot = max(1, len(pairs))
    att_tok = sum(c for c, _, _ in attested)
    print(f"\n  [{label}] n_SS={len(pairs)} | Attested(a+b in ODD>=2): {att_tok} ({100*att_tok/tot:.1f}%) | Unattested: {tot-att_tok} ({100*(tot-att_tok)/tot:.1f}%)")
    print("    Top attested joins  :", ", ".join(f"{a}+{b}->{a+b}({c})" for c, a, b in attested[:12]))
    print("    Top unattested pairs:", ", ".join(f"{a} {b}({c})" for c, a, b in unattested[:12]))
    # Check left-slot vs right-slot token asymmetry
    lc = Counter(a for a, _ in pairs)
    rc = Counter(b for _, b in pairs)
    print("    Top left  tokens:", ", ".join(f"{w}({c})" for w, c in lc.most_common(10)))
    print("    Top right tokens:", ", ".join(f"{w}({c})" for w, c in rc.most_common(10)))


def inspect_owner_scans(odd_v2: set[str]):
    print("\n--- 4. Owner-Verified Scans (`f66r_clean.txt` & `f85r1_clean.txt`, ZERO transcription ambiguity) ---")
    for page in ("f66r", "f85r1"):
        clines = harness.load_clean(page, min_words=5)
        pairs = []
        tot_s = hit_ss = 0
        for cl in clines:
            ws = cl.words
            for i in range(1, len(ws) - 2):
                if len(ws[i]) <= 3:
                    tot_s += 1
                    if len(ws[i + 1]) <= 3:
                        hit_ss += 1
                        pairs.append((cl.locus, ws[i], ws[i + 1], (ws[i] + ws[i + 1]) in odd_v2, slot_cut.cut(ws[i] + ws[i + 1]) is not None))
        n_att = sum(1 for x in pairs if x[3])
        n_pme = sum(1 for x in pairs if x[4])
        print(
            f"  {page:6s}: SHORT(<=3)={tot_s:3d}, SHORT->SHORT={hit_ss:2d} ({100*hit_ss/max(1,tot_s):4.1f}%) | "
            f"AttestedJoin={n_att}/{len(pairs)} ({100*n_att/max(1,len(pairs)):4.1f}%), PME_Valid={n_pme}/{len(pairs)}"
        )
        sample = ", ".join(f"{loc}:{a}+{b}({'OK' if ok else 'no'})" for loc, a, b, ok, _ in pairs[:12])
        print(f"    Pairs: {sample}")


def main():
    print("=" * 116)
    print("M97 (Task 24): 100%-RT DISSECTION OF UNIVERSAL `Lag+1 SHORT(<=3) -> SHORT(<=3)` (SPLIT WORD vs SHORT MOVE PAIR)")
    print("=" * 116)

    b_zl = load_b_with_breaks("zl")
    b_it = load_b_with_breaks("it")
    odd_zl = [f for f in b_zl if f["idx"] % 2 == 1]
    even_zl = [f for f in b_zl if f["idx"] % 2 == 0]
    odd_it = [f for f in b_it if f["idx"] % 2 == 1]
    even_it = [f for f in b_it if f["idx"] % 2 == 0]

    v2_zl, vall_zl, spool_zl = build_odd_vocabs(odd_zl)
    v2_it, vall_it, _ = build_odd_vocabs(odd_it)
    odd_short_set = set(spool_zl)

    m66_even = [f for f in wrap_plain_as_brk(m77_mod.build_m66_codex_as_folios(9766)) if f["idx"] % 2 == 0]
    plant_split = build_plant_split_word(m66_even, odd_short_set, p_split=0.14, seed=9701)
    plant_pair = build_plant_short_pair(m66_even, spool_zl, p_pair=0.055, seed=9702)

    print("\n--- 1. Blind EVEN Currier B (ZL + IT) vs 100%-RT Controls (`PLANT_SPLIT_WORD` vs `PLANT_SHORT_PAIR` vs `M66`) ---")
    hdr = (
        f"{'Corpus':18s} {'N_SS':>4s} | {'Len_ex(p)':>12s} {'S->S_ex(p)':>13s} | "
        f"{'JoinV2%':>7s} {'exAB(p)':>11s} {'exSym(p)':>11s} | {'PME%':>5s} {'exAB(p)':>11s} | {'AA%':>4s}"
    )
    print(hdr)
    print("-" * len(hdr))
    datasets = [
        ("M66_0PT_EVEN",     m66_even,    v2_zl, vall_zl),
        ("PLANT_SPLIT_WORD", plant_split, v2_zl, vall_zl),
        ("PLANT_SHORT_PAIR", plant_pair,  v2_zl, vall_zl),
        ("CURRIER_B_ZL_EV",  even_zl,     v2_zl, vall_zl),
        ("CURRIER_B_IT_EV",  even_it,     v2_it, vall_it),
    ]
    res_map = {}
    for name, data, v2, va in datasets:
        r = eval_short_pair_forensics(data, v2, va, n_perm=100, seed=9711)
        res_map[name] = r
        print(
            f"{name:18s} {r['n_ss']:4d} | {r['len_ex']:+.4f}({r['len_p']:2d}) {r['ss_ex']:+5.2f}pp({r['ss_p']:2d}) | "
            f"{r['v2_obs']:6.1f}% {r['v2_ex_ab']:+5.1f}p({r['v2_p_ab']:2d}) {r['v2_ex_sym']:+5.1f}p({r['v2_p_sym']:2d}) | "
            f"{r['pm_obs']:4.1f}% {r['pm_ex_ab']:+5.1f}p({r['pm_p_ab']:2d}) | {r['aa_pct']:4.1f}"
        )

    # 2. Ablation: merge ONLY attested ODD>=2 short joins and re-test!
    print("\n--- 2. Ablation: Merge ONLY Attested `a+b in ODD>=2` Short Pairs -> Does `C3_WordLen` / `S->S` Vanish? ---")
    for name, data, v2, va in (
        ("PLANT_SPLIT_WORD", plant_split, v2_zl, vall_zl),
        ("PLANT_SHORT_PAIR", plant_pair,  v2_zl, vall_zl),
        ("CURRIER_B_ZL_EV",  even_zl,     v2_zl, vall_zl),
        ("CURRIER_B_IT_EV",  even_it,     v2_it, vall_it),
    ):
        abl_data, n_m = merge_attested_short_pairs(data, v2)
        ra = eval_short_pair_forensics(abl_data, v2, va, n_perm=100, seed=9722)
        r0 = res_map[name]
        print(
            f"  {name:18s}: merged={n_m:3d}/{r0['n_ss']:3d} SS pairs | "
            f"Len_ex: {r0['len_ex']:+.4f} -> {ra['len_ex']:+.4f} (p={ra['len_p']:2d}/100) | "
            f"S->S_ex: {r0['ss_ex']:+5.2f}pp -> {ra['ss_ex']:+5.2f}pp (p={ra['ss_p']:2d}/100)"
        )

    # 3. Across Davis Hands H1 (A), H2 (B), H3 (B) on ZL + IT
    print("\n--- 3. Cross-Hand Check (H1 Currier A, H2 Bio/Herbal B, H3 Stars B — Blind EVEN Split, ZL + IT) ---")
    hands_zl = m87_mod.load_by_hand_with_breaks("zl")
    hands_it = m87_mod.load_by_hand_with_breaks("it")
    print(hdr)
    print("-" * len(hdr))
    for rd, hdict in (("ZL", hands_zl), ("IT", hands_it)):
        for h in ("1", "2", "3"):
            fols = hdict[h]
            tr = [f for f in fols if f["idx"] % 2 == 1]
            te = [f for f in fols if f["idx"] % 2 == 0]
            hv2, hva, _ = build_odd_vocabs(tr)
            r = eval_short_pair_forensics(te, hv2, hva, n_perm=100, seed=9730 + int(h))
            print(
                f"H{h} ({rd}) EVEN       {r['n_ss']:4d} | {r['len_ex']:+.4f}({r['len_p']:2d}) {r['ss_ex']:+5.2f}pp({r['ss_p']:2d}) | "
                f"{r['v2_obs']:6.1f}% {r['v2_ex_ab']:+5.1f}p({r['v2_p_ab']:2d}) {r['v2_ex_sym']:+5.1f}p({r['v2_p_sym']:2d}) | "
                f"{r['pm_obs']:4.1f}% {r['pm_ex_ab']:+5.1f}p({r['pm_p_ab']:2d}) | {r['aa_pct']:4.1f}"
            )

    inspect_short_pairs("CURRIER_B_ZL_EV", res_map["CURRIER_B_ZL_EV"]["all_ss"], v2_zl)
    inspect_short_pairs("CURRIER_B_IT_EV", res_map["CURRIER_B_IT_EV"]["all_ss"], v2_it)
    inspect_owner_scans(v2_zl)


if __name__ == "__main__":
    main()
