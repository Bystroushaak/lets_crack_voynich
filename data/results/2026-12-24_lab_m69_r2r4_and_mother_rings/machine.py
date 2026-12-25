#!/usr/bin/env python3
"""
M69 (Families F3 + F5):
  Part 1 (F3): Geometric & Structural X-Ray of Dual-Alphabet R2 (4x17) <-> R4 (36)
               and Red Marks (vs*, ar*, yf*, vo*) directly on f57v (vs 500x DEALT).
  Part 2 (F5): Inverse Mother-Ring Reconstruction under 1-4 char Slicing from ODD
               Currier B folios (K = 17, 34, 51 mother words of length 4..9), blind
               coverage on EVEN folios (2-piece L+R and 3-piece L+M+R), and blind
               circular phase-step test on EVEN folios (calibrated on 100%-RT
               PLANT_MOTHER_RING over medieval Latin, ZL + IT).
"""

from __future__ import annotations

import json
import math
import os
import random
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parents[3]
ROOT = str(Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab")
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
import harness

harness.attach_voynich_box()
from box import sources

PERIOD_DIR = REPO / "data" / "period"
FOLD17_MAP = {
    "a": 0, "b": 1, "c": 2, "q": 2, "k": 2, "d": 3, "e": 4, "f": 5, "v": 16,
    "g": 6, "h": 6, "i": 7, "j": 7, "y": 7, "l": 8, "m": 9, "n": 10,
    "o": 11, "p": 12, "r": 13, "s": 14, "x": 14, "z": 14, "t": 15, "u": 16, "w": 16,
}


# ---------------------------------------------------------------------------
# PART 1 (Family F3): f57v R2 <-> R4 & Red-Mark Geometry X-Ray
# ---------------------------------------------------------------------------

def ang_diff(a: float, b: float) -> float:
    d = (a - b) % 360.0
    return d if d <= 180.0 else d - 360.0


def xray_f57v_r2_r4():
    print("--- PART 1 (Family F3): f57v Dual-Alphabet R2 (4x17) <-> R4 (36) & Red Marks X-Ray ---")
    with open(os.path.join(ROOT, "data", "f57v_wheel.json")) as f:
        w = json.load(f)

    r1 = w["rings"]["1"]
    r2 = w["rings"]["2"]
    r3 = w["rings"]["3"]
    r4 = w["rings"]["4"]
    q_deg = w["quarters_deg"]

    # Map R2 canonical 17 alphabet (collapsing f/p at slot 8 and @1171; -> @171;)
    r2_q1 = [it["text"] for it in r2[:17]]
    print(f"  Quarters start deg: {q_deg}")
    print(f"  R2 Q1 (17 slots):   {' '.join(f'{i}:{t}' for i, t in enumerate(r2_q1))}")
    print(f"  R2 Q3 slot 8 = '{r2[34+8]['text']}', Q4 slot 8 = '{r2[51+8]['text']}' (f in Q1-Q2, p in Q3-Q4)")

    def norm_r2(t: str) -> str:
        if t == "p": return "f"
        if t == "@1171;": return "@171;"
        return t

    r2_idx_map = {norm_r2(t): i for i, t in enumerate(r2_q1)}

    # 1. Exact inventory of R4 against R2's 17 slots
    r4_counts = Counter()
    r4_words = []
    r4_alpha_items = []
    for it in r4:
        nt = norm_r2(it["text"])
        if nt in r2_idx_map:
            r4_counts[nt] += 1
            r4_alpha_items.append((it["place"], it["text"], nt, r2_idx_map[nt], it["mid"]))
        else:
            r4_words.append((it["place"], it["text"], it["mid"]))

    present_17 = [t for t in r2_q1 if r4_counts[norm_r2(t)] > 0]
    missing_17 = [t for t in r2_q1 if r4_counts[norm_r2(t)] == 0]
    print(f"  R4 single glyphs in R2-17: {len(r4_alpha_items)}/36 tokens, {len(present_17)}/17 types present")
    print(f"    Present counts: {dict((t, r4_counts[norm_r2(t)]) for t in r2_q1 if r4_counts[norm_r2(t)] > 0)}")
    print(f"    MISSING from R4: {missing_17}")
    print(f"    R4 multi-char words ({len(r4_words)}): {[(p, txt, round(deg,1)) for p, txt, deg in r4_words]}")

    # 2. Angular alignment: for each R4 alpha glyph, find its angular distance to nearest SAME glyph on R2
    #    and check circular concentration (Rayleigh R) of signed phase offset (R4_mid - R2_same_mid) mod 90 deg!
    r2_by_sym = defaultdict(list)
    for it in r2:
        r2_by_sym[norm_r2(it["text"])].append(it["mid"])

    def rayleigh_mod90(alpha_items):
        # Each glyph appears 4x on R2 (every ~90 deg); compute phase offset mod 90 deg!
        angles_rad = []
        min_dists = []
        for _, _, nt, _, deg4 in alpha_items:
            d_list = [ang_diff(deg4, d2) for d2 in r2_by_sym[nt]]
            best_d = min(d_list, key=lambda x: abs(x))
            min_dists.append(abs(best_d))
            # Convert offset mod 90 deg to [0, 2pi)
            angles_rad.append(2.0 * math.pi * ((best_d % 90.0) / 90.0))
        cx = float(np.mean([math.cos(a) for a in angles_rad]))
        cy = float(np.mean([math.sin(a) for a in angles_rad]))
        R = math.hypot(cx, cy)
        mean_ang = (math.degrees(math.atan2(cy, cx)) % 360.0) * (90.0 / 360.0)
        return R, mean_ang, float(np.mean(min_dists))

    obs_R, obs_ang, obs_md = rayleigh_mod90(r4_alpha_items)
    rng = random.Random(6901)
    r4_mids = [x[4] for x in r4_alpha_items]
    null_R, null_md = [], []
    for _ in range(500):
        sh_mids = list(r4_mids)
        rng.shuffle(sh_mids)
        sh_items = [(x[0], x[1], x[2], x[3], m) for x, m in zip(r4_alpha_items, sh_mids)]
        r_v, _, md_v = rayleigh_mod90(sh_items)
        null_R.append(r_v)
        null_md.append(md_v)
    p_R = sum(1 for v in null_R if v >= obs_R)
    p_md = sum(1 for v in null_md if v <= obs_md)
    print(f"  R4<->R2 angular alignment (mod 90 deg, 500x DEALT):")
    print(f"    Rayleigh R = {obs_R:.3f} (null {np.mean(null_R):.3f}, p={p_R}/500, mean_shift={obs_ang:.1f} deg)")
    print(f"    Mean |nearest same glyph on R2| = {obs_md:.1f} deg (null {np.mean(null_md):.1f} deg, p={p_md}/500)")

    # 3. Sequence order correlation between R4[0..17] and R2_Q1[0..16] (directed bigrams & rank corr)
    r4_seq = [x[3] for x in r4_alpha_items]
    # Check cyclic step (b - a) % 17 along R4!
    steps = [(b - a) % 17 for a, b in zip(r4_seq, r4_seq[1:])]
    step_c = Counter(steps)
    small_steps = sum(1 for s in steps if s in (1, 2, 3, 14, 15, 16))
    null_small = []
    s_tmp = list(r4_seq)
    for _ in range(500):
        rng.shuffle(s_tmp)
        null_small.append(sum(1 for a, b in zip(s_tmp, s_tmp[1:]) if ((b - a) % 17) in (1, 2, 3, 14, 15, 16)))
    p_sm = sum(1 for v in null_small if v >= small_steps)
    print(f"  R4 order vs R2 cyclic order: |step|<=3 along R4 = {small_steps}/{len(steps)} (null {np.mean(null_small):.2f}, p={p_sm}/500)")
    print(f"    Top cyclic steps (R2 idx diff mod 17) along R4: {step_c.most_common(6)}")

    # 4. Exact position of 4 RED marks (vs*, ar*, yf*, vo*) relative to R2 and R4
    print("  4 RED items & their nearest R2 / R4 neighbors (by angle):")
    for rm in w["red_items"]:
        deg = rm["mid"]
        near_r2 = min(r2, key=lambda it: abs(ang_diff(it["mid"], deg)))
        near_r4 = min(r4, key=lambda it: abs(ang_diff(it["mid"], deg)))
        q_id = min(range(4), key=lambda qi: (deg - q_deg[qi]) % 360.0)
        q_off = (deg - q_deg[q_id]) % 360.0
        print(
            f"    R{rm['ring']}:{rm['place']:2d} '{rm['text']:<3s}' @ {deg:6.1f} deg (Q{q_id+1}+{q_off:4.1f} deg) | "
            f"near R2[{near_r2['place']:2d}]='{near_r2['text']}' (d={ang_diff(deg, near_r2['mid']):+5.1f}) | "
            f"near R4[{near_r4['place']:2d}]='{near_r4['text']}' (d={ang_diff(deg, near_r4['mid']):+5.1f})"
        )


# ---------------------------------------------------------------------------
# PART 2 (Family F5): Inverse Mother-Ring Reconstruction & Circular Phase Test
# ---------------------------------------------------------------------------

def load_b_odd_even(reading: str) -> tuple[list[list[str]], list[list[str]]]:
    odd_lines, even_lines = [], []
    idx = 0
    for p in sources.pages(reading):
        if p.language != "B":
            continue
        plines = []
        tot = 0
        for par in p.paragraphs:
            for ln in par:
                ws = [w.written for w in ln if w.written and w.written.isalpha()]
                if ws:
                    plines.append(ws)
                    tot += len(ws)
        if tot < 30:
            continue
        if idx % 2 == 1:
            odd_lines.extend(plines)
        else:
            even_lines.extend(plines)
        idx += 1
    return odd_lines, even_lines


def load_latin_stream(n_chars: int = 50000) -> list[int]:
    chars = []
    for name in ("latin_herbarium_egerton747.txt", "latin_trotula.txt", "latin_viterbo_de_balneis.txt"):
        txt = (PERIOD_DIR / name).read_text(encoding="utf-8", errors="ignore").lower()
        for ch in txt:
            if ch in FOLD17_MAP:
                chars.append(FOLD17_MAP[ch])
                if len(chars) >= n_chars:
                    return chars
    return chars


class M69PlantMotherRingWheel:
    """
    100%-RT calibration plant for Family F5:
    Takes a secret circular ring of K=34 real Currier B mother words (len 5..8),
    and generates lines by slicing 1-4 chars from left (pos_i) + right (pos_j)
    where pos advances by SMALL circular steps (+1, +2, +3, or +delta(pt_char)%5)
    along the mother ring! Guarantees exact 100% round-trip decoding.
    """

    def __init__(self, mother_ring: list[str], seed: int = 6905):
        self.ring = list(mother_ring)
        self.K = len(self.ring)
        # Precompute unique left(2..4) and right(2..4) slices per ring position
        self.l_slices = [w[:min(3, len(w))] for w in self.ring]
        self.r_slices = [w[-min(3, len(w)):] for w in self.ring]
        self.rng = random.Random(seed)

    def write_and_verify(self, template_lines: list[list[str]], pt_stream: list[int]) -> tuple[list[list[str]], int, int]:
        pos_pt = 0
        out = []
        ok = tot = 0
        for ln in template_lines:
            # Start ring pointer at variable position
            p_cur = self.rng.randrange(self.K)
            p_start = p_cur
            syn_ln = []
            pt_ln = []
            for _ in ln:
                c = pt_stream[pos_pt % len(pt_stream)]
                pos_pt += 1
                # Small local circular step driven by plaintext (1..4 steps forward along ring!)
                step = 1 + (c % 4)
                p_next = (p_cur + step) % self.K
                # Second slice comes from nearby offset (+1..+5 around p_next)
                off = 1 + ((c // 4) % 5)
                p_r = (p_next + off) % self.K
                # Build disambiguated 2-slice word
                w = self.l_slices[p_next] + self.r_slices[p_r]
                # Verify unique decode among all 17 chars c at state p_cur
                cands = {}
                for cc in range(17):
                    st = 1 + (cc % 4)
                    pn = (p_cur + st) % self.K
                    pr = (pn + 1 + ((cc // 4) % 5)) % self.K
                    ww = self.l_slices[pn] + self.r_slices[pr]
                    # Rare collision tag if two chars produce identical concatenation
                    k = 0
                    while ww in cands:
                        k += 1
                        ww = self.l_slices[pn] + self.r_slices[pr] + ("y" * k)
                    cands[ww] = cc
                inv = {cc: ww for ww, cc in cands.items()}
                w_out = inv[c]
                syn_ln.append(w_out)
                pt_ln.append(c)
                p_cur = p_next

            # Full independent decode check
            p_r_cur = p_start
            for wi, w_out in enumerate(syn_ln):
                cands = {}
                for cc in range(17):
                    st = 1 + (cc % 4)
                    pn = (p_r_cur + st) % self.K
                    pr = (pn + 1 + ((cc // 4) % 5)) % self.K
                    ww = self.l_slices[pn] + self.r_slices[pr]
                    k = 0
                    while ww in cands:
                        k += 1
                        ww = self.l_slices[pn] + self.r_slices[pr] + ("y" * k)
                    cands[ww] = cc
                c_rec = cands[w_out]
                assert c_rec == pt_ln[wi]
                ok += 1
                tot += 1
                p_r_cur = (p_r_cur + 1 + (c_rec % 4)) % self.K

            out.append(syn_ln)
        return out, ok, tot


def reconstruct_mother_words(odd_lines: list[list[str]], max_k: int = 51) -> tuple[list[str], dict[str, set[str]], dict[str, set[str]]]:
    """
    Greedy set-cover reconstruction of the smallest set of K mother words (len 4..9,
    drawn from real ODD words) whose 1-4 char left/right slices maximize token coverage
    of ODD words via 2-piece (L + R) composition!
    """
    odd_wc = Counter(w for ln in odd_lines for w in ln)
    # Candidate mother words: frequent ODD words of length 4..9 (top 400)
    cands = [w for w, _ in odd_wc.most_common(400) if 4 <= len(w) <= 9]
    top_targets = odd_wc.most_common(600)  # cover top 600 ODD word types weighted by token freq

    # Precompute slices (1..4 ch left and right) for each candidate
    cand_L = {w: {w[:k] for k in range(1, min(4, len(w)) + 1)} for w in cands}
    cand_R = {w: {w[-k:] for k in range(1, min(4, len(w)) + 1)} for w in cands}

    # For each target word, precompute all valid split pairs (w[:i], w[i:]) with 1<=len<=4
    target_splits = []
    for tw, cnt in top_targets:
        sps = [(tw[:i], tw[i:]) for i in range(1, len(tw)) if i <= 4 and (len(tw) - i) <= 4]
        target_splits.append((tw, cnt, sps))

    chosen = []
    chosen_set = set()
    cur_L: set[str] = set()
    cur_R: set[str] = set()
    covered = [False] * len(target_splits)

    for step in range(max_k):
        best_w = None
        best_gain = -1
        # Evaluate top remaining candidates (for speed, score gain on uncovered targets)
        for cw in cands:
            if cw in chosen_set:
                continue
            new_L = cur_L | cand_L[cw]
            new_R = cur_R | cand_R[cw]
            gain = 0
            for idx, (tw, cnt, sps) in enumerate(target_splits):
                if covered[idx]:
                    continue
                if any((a in new_L and b in new_R) for a, b in sps):
                    gain += cnt
            if gain > best_gain:
                best_gain = gain
                best_w = cw
        if best_w is None:
            break
        chosen.append(best_w)
        chosen_set.add(best_w)
        cur_L |= cand_L[best_w]
        cur_R |= cand_R[best_w]
        for idx, (tw, cnt, sps) in enumerate(target_splits):
            if not covered[idx] and any((a in cur_L and b in cur_R) for a, b in sps):
                covered[idx] = True

    return chosen, cand_L, cand_R


def eval_mother_coverage(mother_words: list[str], lines: list[list[str]]) -> tuple[float, float]:
    """Evaluate 2-piece (L+R, 1-4 ch) and 3-piece (L+M+R, 1-4 ch) blind token coverage."""
    L_s, R_s, M_s = set(), set(), set()
    for mw in mother_words:
        for k in range(1, min(4, len(mw)) + 1):
            L_s.add(mw[:k])
            R_s.add(mw[-k:])
        for i in range(len(mw)):
            for j in range(i + 1, min(len(mw), i + 4) + 1):
                M_s.add(mw[i:j])

    wc = Counter(w for ln in lines for w in ln)
    tot = sum(wc.values())
    c2 = c3 = 0
    for w, cnt in wc.items():
        if w in M_s or any((w[:i] in L_s and w[i:] in R_s) for i in range(1, len(w))):
            c2 += cnt
            c3 += cnt
        elif any((w[:i] in L_s and w[j:] in R_s and w[i:j] in M_s) for i in range(1, len(w)) for j in range(i, len(w))):
            c3 += cnt
    return 100.0 * c2 / max(1, tot), 100.0 * c3 / max(1, tot)


def circular_ring_phase_test(odd_lines: list[list[str]], even_lines: list[list[str]], mother_words: list[str], n_perm: int = 100, seed: int = 6920) -> dict:
    """
    Learn a 1D circular ordering of the K mother words strictly on ODD lines
    (from transitions between adjacent words' best-matching left-slice mother word,
    using the 2D spectral embedding / circular angle of the symmetrized transition matrix!),
    then measure on BLIND EVEN lines whether adjacent words step by SMALL circular
    distances along the learned ring (mean cos(2pi * delta / K)) vs 100x random ring shuffles!
    """
    K = len(mother_words)
    # Assign each unique 3-char (fallback 2-char) prefix to its first matching mother word
    pref_to_m = {}
    for idx, mw in enumerate(mother_words):
        for k in (3, 2):
            p = mw[:min(k, len(mw))]
            if p not in pref_to_m:
                pref_to_m[p] = idx

    def word_to_m(w: str) -> int:
        if len(w) >= 3 and w[:3] in pref_to_m:
            return pref_to_m[w[:3]]
        if len(w) >= 2 and w[:2] in pref_to_m:
            return pref_to_m[w[:2]]
        return -1

    # Build symmetrized transition matrix on ODD lines (excluding self-loops)
    T = np.zeros((K, K), dtype=np.float64)
    for ln in odd_lines:
        ms = [word_to_m(w) for w in ln]
        for a, b in zip(ms, ms[1:]):
            if a >= 0 and b >= 0 and a != b:
                T[a, b] += 1.0
                T[b, a] += 1.0

    # Normalized Laplacian / PPMI spectral circular embedding (2nd & 3rd eigenvectors!)
    deg = T.sum(axis=1)
    inv_sqrt = np.where(deg > 0, 1.0 / np.sqrt(np.maximum(deg, 1e-9)), 0.0)
    A_norm = (T * inv_sqrt[:, None]) * inv_sqrt[None, :]
    vals, vecs = np.linalg.eigh(A_norm)
    # Top non-trivial eigenvectors (excluding largest trivial eigenvalue)
    order_idx = np.argsort(vals)[::-1]
    v1 = vecs[:, order_idx[1]]
    v2 = vecs[:, order_idx[2]]
    angles = np.arctan2(v2, v1)
    ring_order = np.argsort(angles)
    pos_on_ring = np.zeros(K, dtype=np.int64)
    for rank, node in enumerate(ring_order):
        pos_on_ring[node] = rank

    # Evaluate on BLIND EVEN lines: mean cos(2*pi*(pos[b]-pos[a])/K) over a != b!
    even_pairs = []
    for ln in even_lines:
        ms = [word_to_m(w) for w in ln]
        for a, b in zip(ms, ms[1:]):
            if a >= 0 and b >= 0 and a != b:
                even_pairs.append((a, b))

    def ring_score(pos_arr: np.ndarray) -> float:
        if not even_pairs:
            return 0.0
        a = np.array([x for x, _ in even_pairs], dtype=np.int64)
        b = np.array([y for _, y in even_pairs], dtype=np.int64)
        da = (pos_arr[b] - pos_arr[a]) % K
        return float(np.mean(np.cos(2.0 * math.pi * da / K)))

    obs = ring_score(pos_on_ring)
    rng = random.Random(seed)
    nulls = []
    p_tmp = pos_on_ring.copy()
    for _ in range(n_perm):
        rng.shuffle(p_tmp)
        nulls.append(ring_score(p_tmp))
    mu, sd = float(np.mean(nulls)), float(np.std(nulls))
    z = (obs - mu) / max(1e-6, sd)
    pval = sum(1 for v in nulls if v >= obs)
    return {"obs": obs, "null_mu": mu, "z": z, "p": pval, "n_pairs": len(even_pairs), "order": [mother_words[i] for i in ring_order[:12]]}


def main():
    print("=== M69 (Families F3 + F5): f57v R2<->R4 X-Ray & Inverse Mother-Ring Reconstruction ===")
    xray_f57v_r2_r4()

    print("\n--- PART 2 (Family F5): Inverse Mother-Ring Reconstruction (ODD->EVEN Blind, ZL + IT) ---")
    odd_zl, even_zl = load_b_odd_even("zl")
    odd_it, even_it = load_b_odd_even("it")

    # Reconstruct K=17, 34, 51 mother words on ODD ZL and test blind coverage on EVEN ZL & EVEN IT
    m51_zl, _, _ = reconstruct_mother_words(odd_zl, max_k=51)
    m51_it, _, _ = reconstruct_mother_words(odd_it, max_k=51)
    print(f"  Top 17 reconstructed ODD-ZL mother words: {' '.join(m51_zl[:17])}")
    for K in (17, 34, 51):
        c2_zl, c3_zl = eval_mother_coverage(m51_zl[:K], even_zl)
        c2_it, c3_it = eval_mother_coverage(m51_it[:K], even_it)
        print(
            f"  K={K:2d} mother words | Blind EVEN ZL: 2-piece(L+R)={c2_zl:5.1f}%, 3-piece(L+M+R)={c3_zl:5.1f}% | "
            f"Blind EVEN IT: 2-piece={c2_it:5.1f}%, 3-piece={c3_it:5.1f}%"
        )

    # Calibrated 100%-RT circular phase test (ODD spectral ring -> blind EVEN)
    print("\n--- PART 2B: Calibrated Blind Circular Phase-Step Test (ODD Ring -> EVEN, 100x Ring Shuffle) ---")
    pt_latin = load_latin_stream(50000)
    plant_wheel = M69PlantMotherRingWheel(m51_zl[:34], seed=6905)
    plant_odd, ok1, tot1 = plant_wheel.write_and_verify(odd_zl, pt_latin[:25000])
    plant_even, ok2, tot2 = plant_wheel.write_and_verify(even_zl, pt_latin[25000:])
    assert ok1 == tot1 and ok2 == tot2
    print(f"  Calibration RT 100% PASS: PLANT_MOTHER_RING (ODD {ok1}/{tot1}, EVEN {ok2}/{tot2} words)")

    for lbl, o_ln, e_ln, mw in [
        ("PLANT_MOTHER_RING (K=34)", plant_odd, plant_even, m51_zl[:34]),
        ("CURRIER_B_ZL      (K=34)", odd_zl, even_zl, m51_zl[:34]),
        ("CURRIER_B_IT      (K=34)", odd_it, even_it, m51_it[:34]),
        ("CURRIER_B_ZL      (K=51)", odd_zl, even_zl, m51_zl[:51]),
        ("CURRIER_B_IT      (K=51)", odd_it, even_it, m51_it[:51]),
    ]:
        res = circular_ring_phase_test(o_ln, e_ln, mw, n_perm=100)
        print(
            f"  {lbl} | n_pairs={res['n_pairs']:5d} | cos_ring={res['obs']:+.4f} "
            f"(null {res['null_mu']:+.4f}, z={res['z']:+5.2f}, p={res['p']:3d}/100)"
        )


if __name__ == "__main__":
    main()
