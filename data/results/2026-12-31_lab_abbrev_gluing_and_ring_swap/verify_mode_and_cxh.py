#!/usr/bin/env python3
"""
Focused calibration & confound check for `2026-12-31_abbrev_gluing_and_ring_swap`:
  1. Deconfound `cXh = +4.9 ZL / +5.3 IT` pre-vs-post `cXh` M17 shift:
     - Check on INTERIOR words (`ln[1:-1]`, removing `w0` and `w_last` margins)
     - Compare `cXh` split points against EXACT position-matched non-`cXh` split points on other lines
       (controlling for the known left-to-right `gal_ee` / `sh->ch` line gradient!).
     - Calibrate on planted `B4_SWAP_WORD_CXH` (where the switch IS real after position matching!).
  2. Calibrate `HMM2` (held-out ODD->EVEN 2-state sticky HMM excess above within-folio shuffle)
     on genuine ring-role swaps where Mode 0 (`R2->R4`) and Mode 1 (`R4->R2`) have distinct ring
     morphological profiles (`100/0` disjoint M17 rings AND soft `70/30` overlapping M17 rings,
     toggled on `f57v` unwritten `R2` marks `{v, @169;v, @170;, @171;, @172;}` with 200/200 RT!).

Run:
  timeout --foreground -s KILL 90 python3 -u data/results/2026-12-31_lab_abbrev_gluing_and_ring_swap/verify_mode_and_cxh.py
"""

from __future__ import annotations

import collections
import random
import statistics
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
LAB = HERE.parents[2]
for p in (str(LAB), str(HERE)):
    if p not in sys.path:
        sys.path.insert(0, p)

import machine as M

SEED = 20261231 + 999


def l1_dist(a: list[int], b: list[int]) -> float:
    sa = sum(a) or 1
    sb = sum(b) or 1
    return 0.5 * sum(abs(x / sa - y / sb) for x, y in zip(a, b))


def cxh_deconfounded_check(by_fol: dict[str, list[list[list[str]]]], label: str, n_draws: int = 200) -> None:
    """
    Compare pre-`cXh` vs post-`cXh` M17 distribution on INTERIOR words (`ln[1:-1]`) against:
      (a) within-line side-shuffle (ignores line gradient), AND
      (b) EXACT `(line_len, split_pos)`-matched non-`cXh` lines (cancels ALL left-to-right line gradients!).
    """
    rng = random.Random(SEED + (hash(label) & 0xFFFF))
    m17_map = M.build_m17_map(by_fol)

    cxh_events: list[tuple[int, int, list[int], list[int]]] = []
    # Pool of all non-cXh lines grouped by length for exact `(L, h)` position matching!
    non_cxh_by_len: dict[int, list[list[int]]] = collections.defaultdict(list)
    for ps in by_fol.values():
        for p in ps:
            for ln in p:
                L = len(ln)
                if L < 5:
                    continue
                ms = [M.word_m17(w, m17_map) for w in ln]
                hits = [i for i, w in enumerate(ln) if M.CXH_RE.search(w)]
                if len(hits) == 1 and 2 <= hits[0] <= L - 3:
                    h = hits[0]
                    # Strictly interior: drop w0 (index 0) and w_last (index L-1)
                    cxh_events.append((L, h, ms[1:h], ms[h + 1:L - 1]))
                elif len(hits) == 0:
                    non_cxh_by_len[L].append(ms)

    pre = [0] * 17
    post = [0] * 17
    for _, _, lf, rt in cxh_events:
        for x in lf:
            pre[x] += 1
        for x in rt:
            post[x] += 1
    obs_l1 = l1_dist(pre, post)

    # Null A: within-line shuffle (no gradient control)
    sh_l1 = []
    for _ in range(n_draws):
        pa, pb = [0] * 17, [0] * 17
        for _, _, lf, rt in cxh_events:
            both = lf + rt
            rng.shuffle(both)
            k = len(lf)
            for x in both[:k]:
                pa[x] += 1
            for x in both[k:]:
                pb[x] += 1
        sh_l1.append(l1_dist(pa, pb))

    # Null B: exact `(L, h)`-matched non-`cXh` lines (controls 100% of left-to-right line gradient!)
    pm_l1 = []
    for _ in range(n_draws):
        pa, pb = [0] * 17, [0] * 17
        for L, h, _, _ in cxh_events:
            pool = non_cxh_by_len.get(L)
            if not pool:
                continue
            ms = pool[rng.randrange(len(pool))]
            for x in ms[1:h]:
                pa[x] += 1
            for x in ms[h + 1:L - 1]:
                pb[x] += 1
        pm_l1.append(l1_dist(pa, pb))

    sh_mu, sh_sd = statistics.fmean(sh_l1), statistics.stdev(sh_l1)
    sh_z = (obs_l1 - sh_mu) / sh_sd if sh_sd > 0 else 0.0
    pm_mu, pm_sd = statistics.fmean(pm_l1), statistics.stdev(pm_l1)
    pm_z = (obs_l1 - pm_mu) / pm_sd if pm_sd > 0 else 0.0
    pm_p = sum(1 for v in pm_l1 if v >= obs_l1)

    print(
        f"  {label:<24} (n={len(cxh_events):3d} interior) | obs_L1={obs_l1:.4f} | "
        f"vs line-shuf: {sh_mu:.4f} (z={sh_z:+5.1f}) | "
        f"vs (L,h)-matched non-cXh: {pm_mu:.4f} (z={pm_z:+5.1f}, p={pm_p}/{n_draws})"
    )


def build_calibrated_ring_swap(
    b_by_fol: dict[str, list[list[list[str]]]],
    lat_stream: list[int],
    unwritten_r2: frozenset[int],
    bias: float,
    seed: int,
) -> tuple[dict[str, list[list[list[str]]]], int]:
    """
    Build a 100% reversible (`read(write(x)) == x`) 2-ring swap machine where:
      - Mode 0 (`R2->R4`) prefers even M17 bins with weight `bias` (`1.0` = disjoint rings, `0.75` = soft overlap)
      - Mode 1 (`R4->R2`) prefers odd M17 bins with weight `bias`
      - Landing on an unwritten `f57v` R2 mark (`{v, @169;v, @170;, @171;, @172;}`) toggles `mode ^= 1`
        for the rest of the line (reset at line start).
    Returns `(corpus, rt_ok_of_200)`.
    """
    rng = random.Random(seed)
    m17_map = M.build_m17_map(b_by_fol)
    all_b = [w for ps in b_by_fol.values() for p in ps for ln in p for w in ln]
    wc = collections.Counter(all_b)
    types = [w for w, _ in wc.most_common()]

    even_m = [w for w in types if M.word_m17(w, m17_map) % 2 == 0]
    odd_m = [w for w in types if M.word_m17(w, m17_map) % 2 == 1]

    lat_bg = collections.Counter(
        (lat_stream[i], lat_stream[i + 1]) for i in range(0, len(lat_stream) - 1, 2)
    )
    pairs = [p for p, _ in lat_bg.most_common()]
    for a in range(17):
        for b in range(17):
            if (a, b) not in lat_bg:
                pairs.append((a, b))

    # Build two reversible mode tables `m0_pack`, `m1_pack` with distinct M17 biases
    def make_table(primary: list[str], secondary: list[str], w_bias: float):
        # Assign each word uniquely to one `(a, b)` pair for exact 200/200 RT!
        buckets: dict[tuple[int, int], list[tuple[str, int]]] = {p: [] for p in pairs}
        inv: dict[str, tuple[int, int]] = {}
        # Mix primary and secondary according to `w_bias`
        n_sec = int(round(len(primary) * (1.0 - w_bias) / max(0.05, w_bias))) if w_bias < 0.999 else 0
        pool = list(primary) + list(secondary[:n_sec])
        pool = list(dict.fromkeys(pool))  # unique preserving rank order
        u = 0
        for p in pairs:
            w = pool[u] if u < len(pool) else f"qok{u}y"
            wt = wc.get(w, 1) * (4 if M.word_m17(w, m17_map) == M.word_m17(primary[0], m17_map) % 2 else 1)
            buckets[p].append((w, max(1, wt)))
            inv[w] = p
            u += 1
        tot_bg = sum(lat_bg.values()) or 1
        slots = []
        for p in pairs:
            copies = max(1, int(round((lat_bg.get(p, 1) / tot_bg) * max(1, len(pool) - u))))
            slots.extend([p] * copies)
        for ti, w in enumerate(pool[u:]):
            p = slots[ti % len(slots)]
            is_prim = (M.word_m17(w, m17_map) % 2) == (M.word_m17(primary[0], m17_map) % 2)
            wt = int(round(wc[w] * (w_bias * 10 if is_prim else (1.0 - w_bias) * 10)))
            buckets[p].append((w, max(1, wt)))
            inv[w] = p
        packed = {p: M.DualBranchWheelLab._pack({w: c for w, c in items}) for p, items in buckets.items()}
        return packed, inv

    m0_pack, m0_inv = make_table(even_m, odd_m, bias)
    m1_pack, m1_inv = make_table(odd_m, even_m, bias)

    # Verify 200/200 RT strictly from ciphertext + line start mode=0
    rt_ok = 0
    pos = 0
    for _ in range(200):
        ps_seq = [(lat_stream[pos + 2 * i], lat_stream[pos + 2 * i + 1]) for i in range(8)]
        pos += 16
        st = 0
        ct = []
        for a, b in ps_seq:
            w = M.DualBranchWheelLab.sample_cw(m1_pack[(a, b)] if st == 1 else m0_pack[(a, b)], rng)
            ct.append(w)
            if a in unwritten_r2:
                st ^= 1
        st_r = 0
        dec = []
        for w in ct:
            a, b = m1_inv[w] if st_r == 1 else m0_inv[w]
            dec.append((a, b))
            if a in unwritten_r2:
                st_r ^= 1
        assert dec == ps_seq
        rt_ok += 1

    # Generate full corpus matching Currier B shapes
    spos = 0
    n_ls = len(lat_stream) - 4
    out: dict[str, list[list[list[str]]]] = {}
    for fol, paras in b_by_fol.items():
        f_paras = []
        for para in paras:
            p_lines = []
            for ln in para:
                st = 0
                row = []
                for _ in ln:
                    if spos >= n_ls:
                        spos = 0
                    a, b = lat_stream[spos], lat_stream[spos + 1]
                    spos += 2
                    w = M.DualBranchWheelLab.sample_cw(m1_pack[(a, b)] if st == 1 else m0_pack[(a, b)], rng)
                    if a in unwritten_r2:
                        st ^= 1
                    row.append(w)
                p_lines.append(row)
            f_paras.append(p_lines)
        out[fol] = f_paras
    return out, rt_ok


def eval_hmm2_only(by_fol: dict[str, list[list[list[str]]]], label: str) -> None:
    rng = random.Random(SEED + (hash(label) & 0xFFFF))
    m17_map = M.build_m17_map(by_fol)
    enc = {
        fol: [[M.word_m17(w, m17_map) for w in ln] for p in ps for ln in p]
        for fol, ps in by_fol.items()
    }
    fols = sorted(enc)
    odd_lns = [ln for fi, f in enumerate(fols) if fi % 2 == 0 for ln in enc[f]]
    evn_lns = [ln for fi, f in enumerate(fols) if fi % 2 == 1 for ln in enc[f]]
    obs = M.hmm2_heldout_gain_mbit(odd_lns, evn_lns, seed=SEED + 101)
    sh_gains = []
    for k in range(10):
        sh_o, sh_e = [], []
        for fi, f in enumerate(fols):
            fw = [x for ln in enc[f] for x in ln]
            rng.shuffle(fw)
            idx = 0
            tgt = sh_o if fi % 2 == 0 else sh_e
            for ln in enc[f]:
                tgt.append(fw[idx:idx + len(ln)])
                idx += len(ln)
        sh_gains.append(M.hmm2_heldout_gain_mbit(sh_o, sh_e, seed=SEED + 101))
    mu = statistics.fmean(sh_gains)
    sd = statistics.stdev(sh_gains)
    exc = obs - mu
    z = exc / sd if sd > 0 else 0.0
    print(f"  {label:<26} | HMM2 obs={obs:+6.1f} vs wfol_shuf={mu:+6.1f}+-{sd:4.1f} | excess={exc:+6.1f} mbit (z={z:+6.1f})")


def main() -> None:
    _, unwritten_r2 = M.load_f57v_unwritten_r2()
    lat_words, lat_stream = M.load_latin_words_and_stream(45000)
    b_zl = M.load_b_paras_by_folio("zl")
    b_it = M.load_b_paras_by_folio("it")
    lab = M.DualBranchWheelLab(b_zl, lat_words, lat_stream, unwritten_r2)

    print("=== 1. DECONFOUNDED INTERIOR `cXh` BOUNDARY CHECK (POSITION-MATCHED NON-cXh NULL) ===")
    cxh_deconfounded_check(b_zl, "REAL_CURRIER_B_ZL")
    cxh_deconfounded_check(b_it, "REAL_CURRIER_B_IT")
    cxh_deconfounded_check(lab.generate(b_zl, lat_words, lat_stream, "SEAM_ONLY", SEED + 1), "SEAM_ONLY")
    cxh_deconfounded_check(lab.generate(b_zl, lat_words, lat_stream, "B4_SWAP_WORD_CXH", SEED + 1), "PLANT_B4_SWAP_CXH")

    print("\n=== 2. CALIBRATED `HMM2` ON REAL RING-BIAS `R2<->R4` SWAPS (f57v UNWRITTEN R2 TRIGGERS) ===")
    eval_hmm2_only(b_zl, "REAL_CURRIER_B_ZL")
    eval_hmm2_only(b_it, "REAL_CURRIER_B_IT")
    eval_hmm2_only(lab.generate(b_zl, lat_words, lat_stream, "SEAM_ONLY", SEED + 2), "SEAM_ONLY")
    for bias, name in ((1.0, "PLANT_R2R4_DISJOINT_100"), (0.80, "PLANT_R2R4_SOFT_80_20"), (0.70, "PLANT_R2R4_SOFT_70_30")):
        syn, rt_ok = build_calibrated_ring_swap(b_zl, lat_stream, unwritten_r2, bias=bias, seed=SEED + int(bias * 100))
        print(f"  [{name} RT = {rt_ok}/200]")
        eval_hmm2_only(syn, name)


if __name__ == "__main__":
    main()
