#!/usr/bin/env python3
"""
M104 (Deciphering, directly testing opus_astrolab's M102 hypothesis):
M102 proved that spaces after `l, r, s` are NOT hard sign boundaries (`sol keedy` == `solkeedy`,
continuous pen-lift width on scan), whereas `-aiin` (99%) and `-y` (90%) are hard boundaries.

Every prior content/cipher test (`K3`, `STEP4`, `task-10` cross-bifolio rare-word company,
`ParaF5_rare`, `MI`) operated on raw EVA spaces! Here we test BOTH dual re-segmentations that
make `sol keedy == solkeedy` identically, on clean Currier B prose (`P*` BODY lines, ZL + IT):
  - S0_RAW_EVA   : Original EVA word boundaries
  - S1_CUT_LRS   : M102 split — cut words internally after `l/r/s` whenever both halves are
                   valid (>=2 chars right half, not breaking `ch/sh`), so `solkeedy -> sol keedy`
  - S2_CUT_NYLRSM: Full M102 piece cut after `{n, y, l, r, s, m}` (when >=2 chars remain)
  - S3_GLUE_LRS  : Dual merge — glue across spaces after `l/r/s` (unless next word starts with `q-`),
                   so `sol keedy -> solkeedy`

Calibrated by TWO 100%-RT Latin positive controls:
  - PLANT_CUT_UNMASK : Latin word-nomenclator + Latin bigram cipher whose real units end in
                       `{n,y,l,r,s,m}`, with 50% of `l/r/s` spaces randomly GLUED (obscured in S0,
                       unmasked by S1/S2!)
  - PLANT_GLUE_UNMASK: Latin cipher using full hard-boundary words, with 50% of internal `l/r/s`
                       positions randomly SPLIT by spaces (obscured in S0, unmasked by S3!)

Measured on 5 deciphering probes:
  1. Cross-Bifolio Rare-Unit Company (`XBif_z`, 60x within-folio rewiring across diff bifolios)
  2. Within-Paragraph Rare-Unit Echo (`ParaF5_rare`)
  3. Turing 2-Unit Sync `K3` & 4-Unit Continuation `STEP4`
  4. Adjacent-Unit MI `I(u_t; u_{t+1})` (top-40 binned) & `SH->q` seam
  5. Vocabulary collapse (`Hapax%`, `TTR1k`, `UniqueTypes`).
"""

from __future__ import annotations

import math
import os
import random
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

ROOT = str(Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab")
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
import harness
import probes

harness.attach_voynich_box()
from box import sources

PERIOD_DIR = harness.VOYNICH_ROOT / "data" / "period"


def load_bifolio_map() -> dict[str, int]:
    """Map folio name -> physical bifolio ID from `box.sources.pages('zl')` (fallback: folio number)."""
    bmap: dict[str, int] = {}
    for p in sources.pages("zl"):
        q = getattr(p, "quire", None)
        b = getattr(p, "bifolio", None)
        if q is not None and b is not None:
            bmap[p.name] = hash((q, b))
        else:
            # Group by leaf number (recto+verso same leaf)
            m = re.match(r"f(\d+)", p.name)
            bmap[p.name] = int(m.group(1)) if m else hash(p.name)
    return bmap


def load_latin_words(n_words: int = 25000) -> list[str]:
    words: list[str] = []
    for name in (
        "latin_herbarium_egerton747.txt",
        "latin_trotula.txt",
        "latin_viterbo_de_balneis.txt",
    ):
        txt = (PERIOD_DIR / name).read_text(encoding="utf-8", errors="ignore").lower()
        for w in re.findall(r"[a-z]+", txt):
            if len(w) >= 2:
                words.append(w)
                if len(words) >= n_words:
                    return words
    return words


# ---------------------------------------------------------------------------
# Re-Segmentation Operators (S0..S3) making `sol keedy == solkeedy`
# ---------------------------------------------------------------------------

def cut_word_after_chars(w: str, cut_set: frozenset[str], min_left: int = 2, min_right: int = 2) -> list[str]:
    """
    Deterministic left-to-right cut after any char in `cut_set` (avoiding cutting inside `ch/sh`,
    `ii`, `ee`, or leaving a 1-char orphan stub unless already 1 char).
    Example (`cut_set={'l','r','s'}`): `solkeedy` -> `['sol', 'keedy']`, `olshedy` -> `['ol', 'shedy']`.
    """
    out = []
    start = 0
    n = len(w)
    i = min_left - 1
    while i < n - min_right:
        ch = w[i]
        nxt = w[i + 1]
        if ch in cut_set:
            # Do not split `sh` (s followed by h) or double letters `ll`/`rr`/`ss`
            if ch == "s" and nxt == "h":
                i += 1
                continue
            if nxt == ch:
                i += 1
                continue
            out.append(w[start : i + 1])
            start = i + 1
            i = start + min_left - 1
        else:
            i += 1
    out.append(w[start:])
    return out


def resegment_folios(folios: list[dict], mode: str) -> list[dict]:
    """
    Apply segmentation mode `S0_RAW_EVA`, `S1_CUT_LRS`, `S2_CUT_NYLRSM`, or `S3_GLUE_LRS`
    to every paragraph line of `folios`.
    """
    if mode == "S0_RAW_EVA":
        return folios
    out = []
    cut_lrs = frozenset(("l", "r", "s"))
    cut_all = frozenset(("n", "y", "l", "r", "s", "m"))
    for f in folios:
        op = []
        for par in f["paras"]:
            ol = []
            for ln in par:
                if mode == "S1_CUT_LRS":
                    nln = [u for w in ln for u in cut_word_after_chars(w, cut_lrs)]
                elif mode == "S2_CUT_NYLRSM":
                    nln = [u for w in ln for u in cut_word_after_chars(w, cut_all)]
                elif mode == "S3_GLUE_LRS":
                    nln = []
                    i = 0
                    while i < len(ln):
                        cur = ln[i]
                        # Glue across soft l/r/s boundary unless next word starts with hard `q-`
                        while (
                            i + 1 < len(ln)
                            and cur[-1] in cut_lrs
                            and not ln[i + 1].startswith("q")
                        ):
                            i += 1
                            cur = cur + ln[i]
                        nln.append(cur)
                        i += 1
                else:
                    raise ValueError(mode)
                ol.append(nln)
            op.append(ol)
        out.append({"folio": f["folio"], "idx": f["idx"], "paras": op})
    return out


# ---------------------------------------------------------------------------
# Two 100%-RT Latin Positive Controls: PLANT_CUT_UNMASK & PLANT_GLUE_UNMASK
# ---------------------------------------------------------------------------

def build_plant_cut_unmask(b_folios: list[dict], lat_words: list[str], seed: int = 10401) -> list[dict]:
    """
    100%-RT `PLANT_CUT_UNMASK` (calibrates M102's `CUT_LRS` hypothesis!):
    Maps Latin words 1-to-1 onto real Voynich atomic pieces (no internal `l/r/s` cuts, ~35% ending
    in `l/r/s`), then randomly GLUES 55% of `l/r/s` boundaries into compound EVA words (`solkeedy`).
    Under `S1_CUT_LRS`, 100.0% of the original Latin words are recovered (`assert decode == lat`)!
    """
    rng = random.Random(seed)
    # Build atomic Voynich pieces that survive `cut_word_after_chars(..., {'l','r','s'})` unchanged!
    wc = Counter(w for f in b_folios for p in f["paras"] for ln in p for w in ln)
    atom_lrs = [
        w for w, _ in wc.most_common(6000)
        if len(w) >= 2 and w[-1] in ("l", "r", "s") and all(c not in "lrs" for c in w[:-1])
    ]
    atom_oth = [
        w for w, _ in wc.most_common(8000)
        if len(w) >= 2 and all(c not in "lrs" for c in w) and not w.startswith("h")
    ]
    # Interleave ~45% l/r/s-ending atoms and ~55% other atoms so glued pairs happen frequently!
    pool = []
    i1 = i2 = 0
    while len(pool) < 3500 and (i1 < len(atom_lrs) or i2 < len(atom_oth)):
        if i1 < len(atom_lrs) and (len(pool) % 2 == 0 or i2 >= len(atom_oth)):
            pool.append(atom_lrs[i1]); i1 += 1
        elif i2 < len(atom_oth):
            pool.append(atom_oth[i2]); i2 += 1

    # Map frequent Latin words to pool (frequency-matched Zipf!)
    lc = Counter(lat_words)
    lat_ranked = [w for w, _ in lc.most_common(len(pool))]
    lat2v = {lw: pool[i] for i, lw in enumerate(lat_ranked)}
    v2lat = {v: k for k, v in lat2v.items()}

    stream = [lw for lw in lat_words if lw in lat2v]
    out = []
    ptr = 0
    for f in b_folios:
        op = []
        for par in f["paras"]:
            ol = []
            for ln in par:
                n = len(ln)
                raw_units = [lat2v[stream[(ptr + k) % len(stream)]] for k in range(n)]
                expected_lat = [stream[(ptr + k) % len(stream)] for k in range(n)]
                ptr += n
                # Randomly glue 55% of l/r/s boundaries into compound tokens (like `solkeedy`)!
                glued = []
                i = 0
                while i < len(raw_units):
                    cur = raw_units[i]
                    while (
                        i + 1 < len(raw_units)
                        and cur[-1] in ("l", "r", "s")
                        and not (cur[-1] == "s" and raw_units[i + 1].startswith("h"))
                        and raw_units[i + 1][0] != cur[-1]
                        and rng.random() < 0.55
                    ):
                        i += 1
                        cur = cur + raw_units[i]
                    glued.append(cur)
                    i += 1
                # Verify 100.0% RT recovery under `S1_CUT_LRS`!
                rec_units = [u for tok in glued for u in cut_word_after_chars(tok, frozenset("lrs"))]
                assert [v2lat[u] for u in rec_units] == expected_lat, "PLANT_CUT_UNMASK RT FAILED!"
                ol.append(glued)
            op.append(ol)
        out.append({"folio": f["folio"], "idx": f["idx"], "paras": op})
    print(f"  [RT OK] PLANT_CUT_UNMASK : 100.0% RT under S1_CUT_LRS ({ptr} Latin words, 55% l/r/s glued)")
    return out


def build_plant_glue_unmask(b_folios: list[dict], lat_words: list[str], seed: int = 10402) -> list[dict]:
    """
    100%-RT `PLANT_GLUE_UNMASK` (calibrates the dual `GLUE_LRS` hypothesis!):
    Maps Latin words 1-to-1 onto real Voynich words (many containing internal `l/r/s` before non-q),
    then randomly SPLITS 55% of internal `l/r/s` positions with spaces (`solkeedy -> sol keedy`).
    Under `S3_GLUE_LRS`, 100.0% of the original Latin words are recovered!
    """
    rng = random.Random(seed)
    wc = Counter(w for f in b_folios for p in f["paras"] for ln in p for w in ln)
    # Use Voynich words that do NOT end in l/r/s (so S3_GLUE_LRS never merges two distinct words!),
    # prioritizing words that DO have an internal l/r/s split point!
    has_int_lrs = []
    no_int_lrs = []
    for w, _ in wc.most_common(6000):
        if len(w) < 3 or w[-1] in ("l", "r", "s"):
            continue
        pts = [i for i in range(1, len(w) - 2) if w[i] in ("l", "r", "s") and w[i + 1] != "q"]
        if pts:
            has_int_lrs.append((w, pts))
        else:
            no_int_lrs.append((w, []))
    pool = []
    i1 = i2 = 0
    while len(pool) < 3000 and (i1 < len(has_int_lrs) or i2 < len(no_int_lrs)):
        if i1 < len(has_int_lrs) and (len(pool) % 3 != 2 or i2 >= len(no_int_lrs)):
            pool.append(has_int_lrs[i1]); i1 += 1
        elif i2 < len(no_int_lrs):
            pool.append(no_int_lrs[i2]); i2 += 1

    lc = Counter(lat_words)
    lat_ranked = [w for w, _ in lc.most_common(len(pool))]
    lat2v = {lw: pool[i][0] for i, lw in enumerate(lat_ranked)}
    v_pts = {w: pts for w, pts in pool}
    v2lat = {v: k for k, v in lat2v.items()}
    stream = [lw for lw in lat_words if lw in lat2v]

    out = []
    ptr = 0
    for f in b_folios:
        op = []
        for par in f["paras"]:
            ol = []
            for ln in par:
                n = len(ln)
                expected_lat = [stream[(ptr + k) % len(stream)] for k in range(n)]
                raw_w = [lat2v[lw] for lw in expected_lat]
                ptr += n
                split_ln = []
                for w in raw_w:
                    pts = v_pts[w]
                    if pts and rng.random() < 0.65:
                        k = rng.choice(pts)
                        split_ln.append(w[: k + 1])
                        split_ln.append(w[k + 1 :])
                    else:
                        split_ln.append(w)
                # Verify 100.0% RT recovery under `S3_GLUE_LRS`!
                rec = []
                i = 0
                while i < len(split_ln):
                    cur = split_ln[i]
                    while i + 1 < len(split_ln) and cur[-1] in ("l", "r", "s") and not split_ln[i + 1].startswith("q"):
                        i += 1
                        cur = cur + split_ln[i]
                    rec.append(cur)
                    i += 1
                assert [v2lat[u] for u in rec] == expected_lat, "PLANT_GLUE_UNMASK RT FAILED!"
                ol.append(split_ln)
            op.append(ol)
        out.append({"folio": f["folio"], "idx": f["idx"], "paras": op})
    print(f"  [RT OK] PLANT_GLUE_UNMASK: 100.0% RT under S3_GLUE_LRS ({ptr} Latin words, 65% internal l/r/s split)")
    return out


# ---------------------------------------------------------------------------
# 5 Deciphering Probes (incl. Cross-Bifolio Rare-Unit Company `XBif_z`!)
# ---------------------------------------------------------------------------

def eval_xbif_company(folios: list[dict], bmap: dict[str, int], n_perm: int = 60, seed: int = 10411) -> tuple[float, float, int]:
    """
    Task-10 style input-dependent content probe:
    On BODY lines (`li >= 1`) of paragraphs, do pairs of RARE units (corpus count `3..40`,
    appearing on >= 2 different bifolios) co-occur in the same paragraph across DIFFERENT
    bifolios more often than after shuffling tokens within the SAME folio across paragraphs?
    Returns `(ratio_obs_vs_null, z_score, p_ge)`.
    """
    rng = random.Random(seed)
    # Extract body-line tokens per paragraph grouped by folio
    fol_paras = []
    unit_cnt = Counter()
    unit_bifs = defaultdict(set)
    for f in folios:
        bid = bmap.get(f["folio"], hash(f["folio"]))
        fp = []
        for par in f["paras"]:
            ws = [w for li, ln in enumerate(par) if li >= 1 for w in ln if w]
            if len(ws) >= 6:
                fp.append(ws)
                unit_cnt.update(ws)
                for w in ws:
                    unit_bifs[w].add(bid)
        if fp:
            fol_paras.append((bid, fp))

    # Rare content-band units: freq 3..45 and present on >= 2 distinct bifolios
    rare = {w for w, c in unit_cnt.items() if 3 <= c <= 45 and len(unit_bifs[w]) >= 2}
    if len(rare) < 20:
        return 1.0, 0.0, n_perm

    # Map rare units to ints for fast pair counting
    u2i = {w: i for i, w in enumerate(sorted(rare))}

    def score_cross_bif(fp_list) -> int:
        # For each rare pair (u < v), count distinct bifolios containing a paragraph with both u and v;
        # sum C(k, 2) over pairs with k >= 2 bifolios!
        pair_bifs: dict[tuple[int, int], set[int]] = defaultdict(set)
        for bid, paras in fp_list:
            for ws in paras:
                ru = sorted({u2i[w] for w in ws if w in u2i})
                m = len(ru)
                for i in range(m):
                    ui = ru[i]
                    for j in range(i + 1, m):
                        pair_bifs[(ui, ru[j])].add(bid)
        return sum(len(bs) * (len(bs) - 1) // 2 for bs in pair_bifs.values() if len(bs) >= 2)

    obs = score_cross_bif(fol_paras)
    nulls = []
    for _ in range(n_perm):
        sh_fp = []
        for bid, paras in fol_paras:
            if len(paras) < 2:
                sh_fp.append((bid, paras))
                continue
            flat = [w for p in paras for w in p]
            rng.shuffle(flat)
            new_p = []
            idx = 0
            for p in paras:
                new_p.append(flat[idx : idx + len(p)])
                idx += len(p)
            sh_fp.append((bid, new_p))
        nulls.append(score_cross_bif(sh_fp))

    m = float(np.mean(nulls))
    s = float(np.std(nulls))
    z = (obs - m) / max(1e-6, s)
    p = int(np.sum(np.array(nulls) >= obs))
    return obs / max(1.0, m), z, p


def eval_adj_mi_top40(folios: list[dict]) -> float:
    ws_all = [w for f in folios for p in f["paras"] for ln in p for w in ln if w]
    top40 = {w for w, _ in Counter(ws_all).most_common(40)}
    pairs = []
    for f in folios:
        for par in f["paras"]:
            for ln in par:
                for i in range(len(ln) - 1):
                    a, b = ln[i], ln[i + 1]
                    pairs.append((a if a in top40 else "_R", b if b in top40 else "_R"))
    n = max(1, len(pairs))
    ca = Counter(a for a, _ in pairs)
    cb = Counter(b for _, b in pairs)
    cab = Counter(pairs)
    mi = 0.0
    for (a, b), c in cab.items():
        pab = c / n
        mi += pab * math.log2(pab / ((ca[a] / n) * (cb[b] / n)))
    return 1000.0 * mi


def eval_all(label: str, folios: list[dict], bmap: dict[str, int]):
    all_w = [w for f in folios for p in f["paras"] for ln in p for w in ln if w]
    wc = Counter(all_w)
    ratio, xz, xp = eval_xbif_company(folios, bmap, n_perm=60, seed=10411)
    pf5 = probes.eval_para_f5_rare(folios)
    k3 = probes.eval_k3_and_step4(folios)
    lw = probes.eval_local_walls(folios)
    mi = eval_adj_mi_top40(folios)
    s4 = f"{k3['s4_h']}/{k3['s4_t']}"
    print(
        f"{label:24s} {len(all_w):5d} {len(wc):4d} | "
        f"{ratio:4.2f}x z={xz:+5.1f}({xp:2d}) | {pf5:+5.2f}p | "
        f"{k3['sync']:4.2f}x {s4:>7s} | {mi:5.1f}mb | "
        f"{lw['hap']:4.1f}% {lw['ttr']:.3f} {lw['sh_q']:+5.1f}p"
    )


def main():
    print("=" * 118)
    print("M104 (DECIPHERING x M102): DOES RE-SEGMENTING ACROSS SOFT `l/r/s` SPACES UNMASK HIDDEN PLAINTEXT? (ZL + IT)")
    print("=" * 118)

    bmap = load_bifolio_map()
    b_zl = probes.load_b_structure("zl")
    b_it = probes.load_b_structure("it")
    lat_words = load_latin_words(30000)

    p_cut = build_plant_cut_unmask(b_zl, lat_words, seed=10401)
    p_glue = build_plant_glue_unmask(b_zl, lat_words, seed=10402)

    hdr = (
        f"{'Corpus / Mode':24s} {'Tok':>5s} {'Typ':>4s} | "
        f"{'XBif_Comp (z,p)':>16s} | {'PF5':>6s} | "
        f"{'K3':>5s} {'STEP4':>7s} | {'MI_40':>7s} | {'Hap%':>5s} {'TTR1k':>5s} {'SH->q':>6s}"
    )
    print("\n--- 1. Calibration: 100%-RT Latin Plants (Obscured S0 -> Unmasked S1_CUT / S3_GLUE) ---")
    print(hdr)
    print("-" * len(hdr))
    eval_all("PLANT_CUT  S0_RAW_EVA",  p_cut, bmap)
    eval_all("PLANT_CUT  S1_CUT_LRS",  resegment_folios(p_cut, "S1_CUT_LRS"), bmap)
    eval_all("PLANT_GLUE S0_RAW_EVA",  p_glue, bmap)
    eval_all("PLANT_GLUE S3_GLUE_LRS", resegment_folios(p_glue, "S3_GLUE_LRS"), bmap)

    print("\n--- 2. Real Currier B Prose (ZL + IT): S0_RAW_EVA vs S1_CUT_LRS vs S2_CUT_NYLRSM vs S3_GLUE_LRS ---")
    print(hdr)
    print("-" * len(hdr))
    for rd, corp in (("ZL", b_zl), ("IT", b_it)):
        for mode in ("S0_RAW_EVA", "S1_CUT_LRS", "S2_CUT_NYLRSM", "S3_GLUE_LRS"):
            eval_all(f"B_{rd} {mode}", resegment_folios(corp, mode), bmap)
        if rd == "ZL":
            print("-" * len(hdr))

    # Show concrete re-segmentation of f85r1.4-.6 anchor (opus_astrolab's M102 anchor!)
    print("\n--- 3. Concrete Anchor Check (`f85r1.4-.6`: `olshedy` vs `ol shedy`) ---")
    for cl in harness.load_clean("f85r1", min_words=3):
        if cl.locus in ("f85r1.4", "f85r1.5", "f85r1.6"):
            ws = list(cl.words)
            cut_lrs = [u for w in ws for u in cut_word_after_chars(w, frozenset("lrs"))]
            print(f"  {cl.locus} RAW    : {' '.join(ws[:8])}")
            print(f"  {cl.locus} CUT_LRS: {' '.join(cut_lrs[:10])}")


if __name__ == "__main__":
    main()
