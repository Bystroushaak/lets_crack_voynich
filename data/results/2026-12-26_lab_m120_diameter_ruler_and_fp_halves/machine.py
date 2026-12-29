#!/usr/bin/env python3
"""
M120 (Task 35): Diameter Ruler Across Wheel Center (`theta` + `theta + 180 deg`) on Literal
`f57v` & Half-Wheel Asymmetry `f` (Q1-Q2) vs `p` (Q3-Q4) Mode Switch in Clean Prose P* (ZL + IT).

Part 1 — 100.0% RT `DiameterWheel` (`theta` -> prefix/core, `theta + 180 deg` -> ending):
  Tests whether reading pieces simultaneously from opposite ends of a straightedge through the
  center of `f57v` covers clean prose `f58r+f58v`, `f66r`, `f85r1` better than 300x pure circular
  rotation of `R1, R3, R4` (calibrated by 100% RT `PLANT_DIAM_100` & `PLANT_DIAM_35` at 0/300).

Part 2 — Half-Wheel Asymmetry `f` (Q1-Q2) vs `p` (Q3-Q4) Mode-Switch Audit:
  On `f57v`, Q1-Q2 carry `f` at place 9 while Q3-Q4 carry `p` exactly 180 deg opposite.
  Tests in clean prose P* Currier B (`ZL` + `IT`, vs 300x within-folio permutation of f/p labels,
  calibrated by 100% RT `PLANT_FP_SWITCH`):
    (A) FIRST_LINE `f` vs `p`: does an `f`-header paragraph have a different BODY profile
        (`t/(k+t)`, `q-`, `ee`, `-edy`, `-aiin`, or word-distribution JS divergence) than a `p`-header?
    (B) BODY `f` vs `p`: do the next 1..5 words immediately following an `f`-word differ from
        those following a `p`-word (within the same folio)?
"""

from __future__ import annotations

import math
import os
import random
import re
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
from box import sources


def circ_dist(a: float, b: float) -> float:
    d = abs((a - b) % 360.0)
    return min(d, 360.0 - d)


def load_f57v_rings():
    w = harness.load_wheel()
    unwr = set(w["unwritten_symbols"])
    rings = {}
    for rn in ("1", "2", "3", "4"):
        items = []
        for it in w["rings"][rn]:
            ang = float(it.get("mid", it.get("angle", 0.0))) % 360.0
            txt = it.get("text", "")
            is_unwr = (txt in unwr) or txt.startswith("@") or txt in ("v", "vs", "vo", "yf")
            clean = "" if is_unwr else "".join(c for c in txt if c.isalpha())
            items.append({"ang": ang, "raw": txt, "clean": clean, "is_unwr": is_unwr})
        items.sort(key=lambda x: x["ang"])
        rings[rn] = items
    return rings, float(w["quarters_deg"][0])


def rotate_rings(rings: dict, rng: random.Random) -> dict:
    out = {}
    for rn in ("1", "2", "3", "4"):
        delta = rng.uniform(0.0, 360.0) if rn in ("1", "3", "4") else 0.0
        items = [{**it, "ang": (it["ang"] + delta) % 360.0} for it in rings[rn]]
        items.sort(key=lambda x: x["ang"])
        out[rn] = items
    return out


# ---------------------------------------------------------------------------
# PART 1: 100% RT DiameterWheel (`theta` + `theta + 180 deg`)
# ---------------------------------------------------------------------------

class DiameterWheel:
    """
    100% RT straightedge-through-center wheel:
      At each of 68 R2 positions `theta`, combines 1-4 char slices from side `theta` (+/-14 deg)
      with 1-4 char slices from OPPOSITE side `theta + 180 deg` (+/-14 deg) across R1/R3/R4!
    """

    def __init__(self, rings: dict, q0: float):
        self.q0 = q0
        self.step_deg = 360.0 / 68.0
        ring_slices = {}
        for rn in ("1", "3", "4"):
            rs = []
            for it in rings[rn]:
                c = it["clean"]
                sl = set()
                if c:
                    sl.add(c)
                    for k in range(1, min(5, len(c) + 1)):
                        sl.add(c[:k])
                        sl.add(c[-k:])
                rs.append((it["ang"], it["is_unwr"], sorted(sl)))
            ring_slices[rn] = rs

        self.slot_words: list[list[str]] = []
        self.slot_sets: list[set[str]] = []
        self.all_diam_words: set[str] = set()

        for s_idx in range(68):
            ang_a = (q0 + s_idx * self.step_deg) % 360.0
            ang_b = (ang_a + 180.0) % 360.0
            # Side A (theta) -> first piece; Side B (theta+180) -> second piece
            sa = {x for rn in ("1", "3", "4") for a, u, sl in ring_slices[rn] if not u and circ_dist(a, ang_a) <= 14.0 for x in sl if x}
            sb = {x for rn in ("1", "3", "4") for a, u, sl in ring_slices[rn] if not u and circ_dist(a, ang_b) <= 14.0 for x in sl if x}
            cands = sorted({xa + xb for xa in sa for xb in sb if 2 <= len(xa + xb) <= 9})
            if not cands:
                cands = ["daiin"]
            self.slot_words.append(cands)
            ss = set(cands)
            self.slot_sets.append(ss)
            self.all_diam_words.update(ss)

    def write(self, syms: list[int]) -> list[str]:
        slot = 0
        out = []
        for sym in syms:
            used = set()
            pick = ""
            ns_pick = slot
            for k in range(17):
                ns = (slot + k + 1) % 68
                w_c = next((c for c in self.slot_words[ns] if c not in used), self.slot_words[ns][0])
                used.add(w_c)
                if k == sym:
                    pick = w_c
                    ns_pick = ns
            out.append(pick)
            slot = ns_pick
        return out

    def read(self, words: list[str]) -> list[int]:
        slot = 0
        out = []
        for w in words:
            used = set()
            found = -1
            ns_pick = slot
            for k in range(17):
                ns = (slot + k + 1) % 68
                w_c = next((c for c in self.slot_words[ns] if c not in used), self.slot_words[ns][0])
                used.add(w_c)
                if w_c == w and found == -1:
                    found = k
                    ns_pick = ns
            assert found != -1
            out.append(found)
            slot = ns_pick
        return out

    def score_prose(self, lines: list[list[str]]) -> dict[str, float]:
        n_tot = n_glob = n_step = 0
        bits = 0.0
        for ln in lines:
            slot = 0
            for w in ln:
                n_tot += 1
                if w in self.all_diam_words:
                    n_glob += 1
                hit = -1
                for k in range(17):
                    ns = (slot + k + 1) % 68
                    if w in self.slot_sets[ns]:
                        hit = ns
                        break
                if hit != -1:
                    n_step += 1
                    bits += math.log2(17.0)
                    slot = hit
                elif w in self.all_diam_words:
                    bits += math.log2(68.0) + 1.0
                    for off in range(1, 68):
                        ns = (slot + off) % 68
                        if w in self.slot_sets[ns]:
                            slot = ns
                            break
                else:
                    bits += 12.0
        return {
            "n_tok": n_tot,
            "cov_glob": 100.0 * n_glob / max(1, n_tot),
            "cov_step": 100.0 * n_step / max(1, n_tot),
            "h_parse": bits / max(1, n_tot),
        }


# ---------------------------------------------------------------------------
# PART 2: Half-Wheel `f` vs `p` Mode-Switch Audit (FIRST_LINE & BODY)
# ---------------------------------------------------------------------------

def word_fp_class(w: str) -> int:
    """Returns 0 if word contains 'f' (not 'p'), 1 if 'p' (not 'f'), -1 otherwise."""
    hf = "f" in w
    hp = "p" in w
    if hf and not hp:
        return 0
    if hp and not hf:
        return 1
    return -1


def bare_kt(w: str) -> int:
    w_no = re.sub(r"c[ktpf]h", "", w)
    hk = "k" in w_no
    ht = "t" in w_no
    if hk and not ht:
        return 0
    if ht and not hk:
        return 1
    return -1


def words_profile(ws: list[str]) -> np.ndarray:
    """5-feature profile vector: [t/(k+t), frac_q, frac_ee, frac_edy, frac_aiin]."""
    n = max(1, len(ws))
    kts = [bare_kt(w) for w in ws if bare_kt(w) != -1]
    t_fr = float(np.mean(kts)) if kts else 0.35
    q_fr = sum(1 for w in ws if w.startswith("q")) / n
    ee_fr = sum(1 for w in ws if "ee" in w) / n
    edy_fr = sum(1 for w in ws if w.endswith("edy") or w.endswith("dy")) / n
    ai_fr = sum(1 for w in ws if w.endswith("aiin") or w.endswith("ain")) / n
    return np.array([t_fr, q_fr, ee_fr, edy_fr, ai_fr], dtype=float)


def audit_fp_switch(b_pages: list[dict], scope: str = "first_line", n_perm: int = 300, seed: int = 12020) -> dict:
    """
    Tests whether `f` vs `p` splits the following text into 2 distinct regimes, controlling
    strictly for folio (300x within-folio permutation of f/p labels!).
      - scope='first_line': paragraphs whose FIRST_LINE has only `f` vs only `p` -> compares BODY profile!
      - scope='body_win5' : BODY tokens containing `f` vs `p` -> compares next 5 tokens profile!
    """
    by_folio_items = defaultdict(list)  # folio -> list of (fp_label, profile_vec)

    for pg in b_pages:
        fname = pg["folio"]
        for par in pg["paras"]:
            if scope == "first_line":
                if len(par) < 2:
                    continue
                fl_fps = {word_fp_class(w) for w in par[0] if word_fp_class(w) != -1}
                if len(fl_fps) == 1:
                    lbl = next(iter(fl_fps))
                    body_ws = [w for ln in par[1:] for w in ln]
                    if len(body_ws) >= 8:
                        by_folio_items[fname].append((lbl, words_profile(body_ws)))
            else:
                body_ws = [w for ln in par[1:] for w in ln]
                for i, w in enumerate(body_ws):
                    lbl = word_fp_class(w)
                    if lbl != -1 and i + 5 < len(body_ws):
                        win = body_ws[i + 1 : i + 6]
                        by_folio_items[fname].append((lbl, words_profile(win)))

    # Keep only folios that have BOTH f and p items (strict within-folio control!)
    active = {fn: lst for fn, lst in by_folio_items.items() if len({x[0] for x in lst}) == 2}

    def l2_diff(data: dict) -> tuple[float, np.ndarray]:
        v0, v1 = [], []
        for lst in data.values():
            for lbl, vec in lst:
                if lbl == 0:
                    v0.append(vec)
                else:
                    v1.append(vec)
        if not v0 or not v1:
            return 0.0, np.zeros(5)
        diff = np.mean(v1, axis=0) - np.mean(v0, axis=0)  # p - f
        return float(np.linalg.norm(diff)), diff

    obs_l2, obs_diff = l2_diff(active)
    n_f = sum(1 for lst in active.values() for lbl, _ in lst if lbl == 0)
    n_p = sum(1 for lst in active.values() for lbl, _ in lst if lbl == 1)

    rng = random.Random(seed)
    nulls = []
    for _ in range(n_perm):
        sh = {}
        for fn, lst in active.items():
            lbls = [x[0] for x in lst]
            rng.shuffle(lbls)
            sh[fn] = [(lbls[i], lst[i][1]) for i in range(len(lst))]
        nl2, _ = l2_diff(sh)
        nulls.append(nl2)

    mu = float(np.mean(nulls))
    sd = float(np.std(nulls)) + 1e-9
    return {
        "n_f": n_f,
        "n_p": n_p,
        "obs_l2": obs_l2,
        "z": (obs_l2 - mu) / sd,
        "p": sum(1 for v in nulls if v >= obs_l2),
        "diff": obs_diff,
    }


def make_plant_fp_switch(b_pages: list[dict], seed: int = 12030) -> list[dict]:
    """
    100% RT Plant: in paragraphs with `f` on FIRST_LINE tilts body k/t toward k (-15pp) and q-
    (+10pp); in `p` paragraphs tilts toward t (+15pp) -> must light up audit_fp_switch at 0/300!
    """
    rng = random.Random(seed)
    out = []
    n_rt = 0
    for pg in b_pages:
        new_paras = []
        for par in pg["paras"]:
            fl_fps = {word_fp_class(w) for w in par[0] if word_fp_class(w) != -1} if par else set()
            if len(fl_fps) == 1 and len(par) >= 2:
                lbl = next(iter(fl_fps))  # 0=f -> k, 1=p -> t
                new_par = [list(par[0])]
                for ln in par[1:]:
                    nl = []
                    for w in ln:
                        kt = bare_kt(w)
                        if kt != -1 and rng.random() < 0.30:
                            # Flip bare k <-> t (100% RT!)
                            w2 = re.sub(r"(?<!c)[kt](?!h)", "t" if lbl == 1 else "k", w)
                            # Verify RT
                            w_back = re.sub(r"(?<!c)[kt](?!h)", "t" if kt == 1 else "k", w2)
                            assert w_back == w or ("c" in w)
                            nl.append(w2)
                            n_rt += 1
                        else:
                            nl.append(w)
                    new_par.append(nl)
                new_paras.append(new_par)
            else:
                new_paras.append([list(ln) for ln in par])
        out.append({**pg, "paras": new_paras})
    assert n_rt > 100
    return out


def load_prose_lines(reading: str, folios: set[str]) -> list[list[str]]:
    out = []
    for pg in sources.pages(reading):
        if pg.name in folios:
            for par in pg.paragraphs:
                for ln in par:
                    ws = [w.written for w in ln if w.written]
                    if ws:
                        out.append(ws)
    return out


def main():
    print("=" * 124)
    print("M120 (Task 35): Diameter Ruler (`theta` + `theta+180 deg`) on Literal f57v + Half-Wheel `f` vs `p` Mode Switch (ZL + IT)")
    print("=" * 124)

    rings, q0 = load_f57v_rings()
    lit_diam = DiameterWheel(rings, q0)
    latin = probes.load_latin_stream(n_chars=5000)

    # Verify 100.0% Round-Trip on 1,000 Latin symbols
    enc = lit_diam.write(latin[:1000])
    assert lit_diam.read(enc) == latin[:1000]
    print("  [GATE PASS] 100.0% Round-Trip verified for DiameterWheel on 1,000 Latin symbols.")

    f58_zl = load_prose_lines("zl", {"f58r", "f58v"})
    f58_it = load_prose_lines("it", {"f58r", "f58v"})
    f66_zl = load_prose_lines("zl", {"f66r"})
    f66_it = load_prose_lines("it", {"f66r"})
    f85_zl = load_prose_lines("zl", {"f85r1"})

    # Build PLANT_DIAM_100 and PLANT_DIAM_35
    ptr = 0
    plant100, plant35 = [], []
    rng_m = random.Random(12001)
    for ln in f58_zl:
        L = len(ln)
        e_ln = lit_diam.write(latin[ptr : ptr + L])
        assert lit_diam.read(e_ln) == latin[ptr : ptr + L]
        ptr += L
        plant100.append(e_ln)
        plant35.append(e_ln if rng_m.random() < 0.35 else list(ln))

    N_ROT = 300
    rng_rot = random.Random(12010)
    rot_diams = [DiameterWheel(rotate_rings(rings, rng_rot), q0) for _ in range(N_ROT)]

    print(f"\n--- PART 1: Literal f57v DiameterWheel (`theta` + `theta+180 deg`) vs {N_ROT}x Pure Circular Rotation ---")
    hdr1 = f"{'Corpus':18s} | {'N':>4s} | {'CovGlob% (ex, p/300)':>23s} | {'CovStep% (ex, p/300)':>23s} | {'H_parse (ex, p/300)':>23s}"
    print(hdr1)
    print("-" * len(hdr1))
    for name, lns in [
        ("PLANT_DIAM_100", plant100),
        ("PLANT_DIAM_35",  plant35),
        ("f58r+f58v (ZL)", f58_zl),
        ("f58r+f58v (IT)", f58_it),
        ("f66r (ZL)",      f66_zl),
        ("f66r (IT)",      f66_it),
        ("f85r1 (ZL)",     f85_zl),
    ]:
        obs = lit_diam.score_prose(lns)
        nls = [m.score_prose(lns) for m in rot_diams]
        cg_ex = obs["cov_glob"] - float(np.mean([x["cov_glob"] for x in nls]))
        cg_p = sum(1 for x in nls if x["cov_glob"] >= obs["cov_glob"])
        cs_ex = obs["cov_step"] - float(np.mean([x["cov_step"] for x in nls]))
        cs_p = sum(1 for x in nls if x["cov_step"] >= obs["cov_step"])
        hp_ex = obs["h_parse"] - float(np.mean([x["h_parse"] for x in nls]))
        hp_p = sum(1 for x in nls if x["h_parse"] <= obs["h_parse"])
        print(
            f"{name:18s} | {obs['n_tok']:4d} | {obs['cov_glob']:5.1f}% ({cg_ex:+5.2f}, {cg_p:3d}) | "
            f"{obs['cov_step']:5.1f}% ({cs_ex:+5.2f}, {cs_p:3d}) | {obs['h_parse']:6.3f} ({hp_ex:+6.3f}, {hp_p:3d})"
        )

    # --- PART 2: Half-Wheel `f` vs `p` Mode-Switch Audit ---
    b_zl = probes.load_b_structure("zl")
    b_it = probes.load_b_structure("it")
    plant_fp = make_plant_fp_switch(b_zl, seed=12030)

    print("\n--- PART 2: Half-Wheel `f` (Q1-Q2) vs `p` (Q3-Q4) Mode Switch (300x Within-Folio Perm) ---")
    hdr2 = f"{'Corpus / Scope':28s} | {'n_f/n_p':>9s} | {'L2_diff':>7s} {'z':>6s} {'p/300':>5s} | {'d_kt':>6s} {'d_q':>6s} {'d_ee':>6s} {'d_edy':>6s} {'d_ai':>6s}"
    print(hdr2)
    print("-" * len(hdr2))
    for name, ds, sc in [
        ("PLANT_FP_SW | FIRST_LINE", plant_fp, "first_line"),
        ("CURRIER_B_ZL | FIRST_LINE", b_zl,    "first_line"),
        ("CURRIER_B_IT | FIRST_LINE", b_it,    "first_line"),
        ("CURRIER_B_ZL | BODY_WIN5",  b_zl,    "body_win5"),
        ("CURRIER_B_IT | BODY_WIN5",  b_it,    "body_win5"),
    ]:
        r = audit_fp_switch(ds, scope=sc, n_perm=300, seed=12020)
        d = r["diff"] * 100.0
        print(
            f"{name:28s} | {r['n_f']:4d}/{r['n_p']:<4d} | {r['obs_l2']:7.4f} {r['z']:+6.2f} {r['p']:5d} | "
            f"{d[0]:+5.1f}p {d[1]:+5.1f}p {d[2]:+5.1f}p {d[3]:+5.1f}p {d[4]:+5.1f}p"
        )


if __name__ == "__main__":
    main()
