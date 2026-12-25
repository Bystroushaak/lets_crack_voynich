#!/usr/bin/env python3
"""
M86 (Wave 4 — Family H1, tasks/16_selective_line_set_fsm.md):
  Part 1: Direct Test of Selective Line-Start SET on Currier B (ZL + IT, BODY -> BODY).
          In M84/I394, k/t carries across line breaks (`last_gal(r) -> first_gal(r+1)`
          and adjacent-line `r_mean = +0.10`). If SOME lines begin with an explicit SET
          marker (resetting/setting the wheel) while other lines continue uninterrupted,
          then cross-line k/t continuity must DROP sharply on SET-lines vs non-SET lines!
          Tests 6 natural SET candidates on ZL + IT (calibrated on 100%-RT PLANT_SEL_SET):
            (1) E14 extra initial mark (`w0[0] in {d,y,s,o}` prepended to common B word)
            (2) Rare/hapax w0 (freq <= 2 in B)
            (3) p/f initial word w0
            (4) Previous line ended in -m
            (5) Long w0 (len >= 6)
            (6) Per-class breakdown across all 9 main line-start classes {y,d,q,ch,sh,o,s,t,l}.
  Part 2: 100%-RT Selective-SET FSM (`M86SelectiveSetFSM` extending M85 `FSM_B_RING_SWAP`):
          Instead of resetting every line (killed by M77/M78) or never resetting (83-99%
          candlelight avalanche in M85), ~15-30% of lines execute a visible SET from w0
          while other lines run continuously. Measures:
            (a) 1-flag-miss candlelight avalanche rate (% of folio corrupted),
            (b) K3 + STEP4,
            (c) SET-line indicator depth (`SET_BG_ex` on col=2..4 among SET lines sharing w0),
            (d) 5 local Currier B walls.
"""

from __future__ import annotations

import importlib.util
import math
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

harness.attach_voynich_box()
from box import sources


def load_module(name: str, rel_path: str):
    p = Path(__file__).resolve().parent.parent / rel_path
    spec = importlib.util.spec_from_file_location(name, p)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


m68_mod = load_module("m68_mod", "2026-12-24_lab_m68_zipf_two_speed_detector/machine.py")
m77_mod = load_module("m77_mod", "2026-12-24_lab_m77_enigma_depth_3_4_rings/machine.py")
m85_mod = load_module("m85_mod", "2026-12-25_lab_m85_unwritten_fsm_wheel/machine.py")

RING9 = ("y", "d", "q", "ch", "sh", "o", "s", "t", "l")
RING9_SET = set(RING9)


def word_kt(w: str) -> int:
    hk = "k" in w
    ht = "t" in w
    if hk and not ht:
        return 0
    if ht and not hk:
        return 1
    return -1


def w0_cls9(w: str) -> str:
    if not w:
        return "O"
    if w.startswith("sh"):
        return "sh"
    if w.startswith("ch"):
        return "ch"
    return w[0] if w[0] in RING9_SET else "O"


def load_b(reading: str) -> list[dict]:
    out = []
    idx = 0
    for p in sources.pages(reading):
        if p.language != "B":
            continue
        paras = []
        tot_w = 0
        for par in p.paragraphs:
            plines = []
            for ln in par:
                ws = [w.written for w in ln if w.written and w.written.isalpha()]
                if ws:
                    plines.append(ws)
                    tot_w += len(ws)
            if plines:
                paras.append(plines)
        if tot_w >= 25:
            out.append({"folio": p.name, "idx": idx, "paras": paras})
            idx += 1
    return out


# ---------------------------------------------------------------------------
# Part 1: Direct Test of Selective Line-Start SET on Cross-Line k/t Continuity
# ---------------------------------------------------------------------------

def make_selective_set_kt_plant(base_folios: list[dict], seed: int = 8601) -> list[dict]:
    """
    100%-RT calibrated positive control for Part 1:
    Shuffles body lines inside paragraphs, then applies a continuous k/t wave across
    line breaks EXCEPT when w0[r+1] has an E14-like prefix (`d/y/s/o` + common B stem),
    where the wave RESETS/SETS freshly! Every edit is logged and reverse-verified 100% RT.
    """
    wc = Counter(w for f in base_folios for p in f["paras"] for ln in p for w in ln)
    common = {w for w, c in wc.items() if c >= 5}

    def is_e14(w: str) -> bool:
        return len(w) >= 3 and w[0] in ("d", "y", "s", "o") and w[1:] in common

    rng = random.Random(seed)
    out = []
    n_ops = 0
    for f in base_folios:
        op = []
        for par in f["paras"]:
            body = [list(ln) for ln in par[1:]]
            rng.shuffle(body)
            orig = [list(ln) for ln in body]
            ops = []
            state = rng.choice([0, 1])
            for r, ln in enumerate(body):
                if r > 0 and is_e14(ln[0]):
                    # Explicit SET: reset state independently!
                    state = rng.choice([0, 1])
                elif r > 0 and rng.random() < 0.08:
                    state ^= 1
                # Gently imprint current state onto k/t words of line r (reversible)
                for j, w in enumerate(ln):
                    cur = word_kt(w)
                    if cur != -1 and cur != state and rng.random() < 0.45:
                        old_w = w
                        ln[j] = old_w.replace("k", "t") if state == 1 else old_w.replace("t", "k")
                        ops.append((r, j, old_w))
            chk = [list(ln) for ln in body]
            for r_i, j_i, old_w in reversed(ops):
                chk[r_i][j_i] = old_w
            assert chk == orig, "PLANT_SEL_SET RT FAILED!"
            n_ops += len(ops)
            op.append([list(par[0])] + body)
        out.append({"folio": f["folio"], "idx": f["idx"], "paras": op})
    print(f"  [RT OK] PLANT_SEL_SET_E14 : {n_ops:4d} reversible edits verified 100.0% RT")
    return out


def test_selective_set_breakers(folios: list[dict], n_perm: int = 200, seed: int = 8611) -> dict:
    """
    On pure BODY -> BODY transitions (r >= 1 -> r+1) in Currier B, measure whether
    cross-line k/t continuity (both `same_kt(last(r), first(r+1))` and `r_mean(r, r+1)`
    within-paragraph centered product) DROPS on candidate SET lines vs non-SET lines!
    """
    wc = Counter(w for f in folios for p in f["paras"] for ln in p for w in ln)
    common = {w for w, c in wc.items() if c >= 5}

    # Build transition records: (para_id, same_wrap, centered_prod, tags_dict)
    trans = []
    pid = 0
    for f in folios:
        for par in f["paras"]:
            body = par[1:]
            # Compute k/t stats per line
            linfo = []
            for ln in body:
                vals = [word_kt(w) for w in ln if word_kt(w) != -1]
                if vals:
                    linfo.append((ln, vals[0], vals[-1], sum(vals) / len(vals)))
                else:
                    linfo.append((ln, -1, -1, None))
            valid_means = [x[3] for x in linfo if x[3] is not None]
            if len(valid_means) < 2:
                pid += 1
                continue
            pm = sum(valid_means) / len(valid_means)
            for i in range(len(linfo) - 1):
                ln1, _, last1, m1 = linfo[i]
                ln2, first2, _, m2 = linfo[i + 1]
                if last1 == -1 or first2 == -1 or m1 is None or m2 is None:
                    continue
                w0 = ln2[0]
                tags = {
                    "E14_MARK": len(w0) >= 3 and w0[0] in ("d", "y", "s", "o") and w0[1:] in common,
                    "RARE_W0":  wc[w0] <= 2,
                    "PF_W0":    ("p" in w0 or "f" in w0),
                    "PREV_M":   ln1[-1].endswith("m"),
                    "LONG_W0":  len(w0) >= 6,
                    "CLS9":     w0_cls9(w0),
                }
                trans.append((pid, 1 if last1 == first2 else 0, (m1 - pm) * (m2 - pm), m1 - pm, m2 - pm, tags))
            pid += 1

    def split_metric(pred_name: str):
        set_s, non_s = [], []
        sx1, sy1, sx0, sy0 = [], [], [], []
        for _, sw, _, x, y, tags in trans:
            if tags[pred_name]:
                set_s.append(sw); sx1.append(x); sy1.append(y)
            else:
                non_s.append(sw); sx0.append(x); sy0.append(y)

        def corr(xs, ys):
            if len(xs) < 15:
                return 0.0
            a, b = np.array(xs), np.array(ys)
            d = math.sqrt(float(np.sum(a * a) * np.sum(b * b)))
            return float(np.sum(a * b) / d) if d > 1e-9 else 0.0

        sm_set = 100.0 * sum(set_s) / max(1, len(set_s))
        sm_non = 100.0 * sum(non_s) / max(1, len(non_s))
        r_set = corr(sx1, sy1)
        r_non = corr(sx0, sy0)
        obs_d_sm = sm_set - sm_non  # NEGATIVE if SET lines break k/t continuity!
        obs_d_r = r_set - r_non

        # 200x permutation of SET labels across transitions (exact p-value for DROP: null <= obs)
        rng = random.Random(seed)
        flags = [t[5][pred_name] for t in trans]
        sws = np.array([t[1] for t in trans], dtype=float)
        xs = np.array([t[3] for t in trans], dtype=float)
        ys = np.array([t[4] for t in trans], dtype=float)
        idx_all = list(range(len(trans)))
        n_set = sum(flags)
        nd_sm, nd_r = [], []
        for _ in range(n_perm):
            rng.shuffle(idx_all)
            s_idx = idx_all[:n_set]
            o_idx = idx_all[n_set:]
            nd_sm.append(100.0 * (float(np.mean(sws[s_idx])) - float(np.mean(sws[o_idx]))))
            a1, b1 = xs[s_idx], ys[s_idx]
            a0, b0 = xs[o_idx], ys[o_idx]
            d1 = math.sqrt(float(np.sum(a1 * a1) * np.sum(b1 * b1)))
            d0 = math.sqrt(float(np.sum(a0 * a0) * np.sum(b0 * b0)))
            r1 = float(np.sum(a1 * b1) / d1) if d1 > 1e-9 else 0.0
            r0 = float(np.sum(a0 * b0) / d0) if d0 > 1e-9 else 0.0
            nd_r.append(r1 - r0)
        p_sm_drop = int(np.sum(np.array(nd_sm) <= obs_d_sm))
        p_r_drop = int(np.sum(np.array(nd_r) <= obs_d_r))
        return {
            "n_set": n_set, "n_non": len(trans) - n_set,
            "sm_set": sm_set, "sm_non": sm_non, "d_sm": obs_d_sm, "p_sm": p_sm_drop,
            "r_set": r_set, "r_non": r_non, "d_r": obs_d_r, "p_r": p_r_drop,
        }

    cand_res = {k: split_metric(k) for k in ("E14_MARK", "RARE_W0", "PF_W0", "PREV_M", "LONG_W0")}

    # Per-class breakdown across RING9
    cls_res = {}
    for c in RING9:
        sub = [t for t in trans if t[5]["CLS9"] == c]
        if len(sub) < 15:
            continue
        sm = 100.0 * sum(t[1] for t in sub) / len(sub)
        a = np.array([t[3] for t in sub]); b = np.array([t[4] for t in sub])
        d = math.sqrt(float(np.sum(a * a) * np.sum(b * b)))
        r = float(np.sum(a * b) / d) if d > 1e-9 else 0.0
        cls_res[c] = (len(sub), sm, r)

    return {"n_tot": len(trans), "cands": cand_res, "cls9": cls_res}


# ---------------------------------------------------------------------------
# Part 2: 100%-RT Selective-SET FSM (`M86SelectiveSetFSM`)
# ---------------------------------------------------------------------------

class M86SelectiveSetFSM(m85_mod.M85UnwrittenFSMWheel):
    """
    Extends M85 `FSM_B_RING_SWAP` (2 disks + dir toggle + ring swap = 1,156 states)
    with SELECTIVE line-start SET:
      - Only lines whose authentic Currier B `w0` matches a visible SET trigger
        (e.g., E14 mark ~33% of lines, or rare w0 ~18% of lines) explicitly SET
        `(s0, s1, dir, swap)` directly from `w0`!
      - All non-SET lines continue seamlessly across the line break!
      - 100% deterministic & reversible (reader sees `w0` and knows whether to SET!).
    """

    def __init__(self, seam_ranked, e_cls_fn, latin_digram_ranks, set_mode: str, common_vocab: set[str], rare_vocab: set[str], seed: int = 8650):
        super().__init__(seam_ranked, e_cls_fn, latin_digram_ranks, mode="FSM_B_RING_SWAP", seed=seed)
        self.set_mode = set_mode
        self.common_vocab = common_vocab
        self.rare_vocab = rare_vocab

    def _is_set_w0(self, w0: str) -> bool:
        if self.set_mode in ("SELSET_E14_GLOB", "SELSET_E14_FOLIO"):
            return len(w0) >= 3 and w0[0] in ("d", "y", "s", "o") and w0[1:] in self.common_vocab
        if self.set_mode == "SELSET_RARE_WORD":
            return w0 in self.rare_vocab
        if self.set_mode == "SELSET_EVERY_PARA":
            return False  # handled at paragraph start
        return False

    def _set_state_from_w0(self, w0: str, fidx: int) -> tuple[int, int, int, int, int, int]:
        h = sum((i + 1) * ord(ch) for i, ch in enumerate(w0))
        if self.set_mode == "SELSET_E14_GLOB":
            ic = ord(w0[0]) % 17
            return (ic, (ic * 5 + 3) % 17, 0, 1 if ic % 2 == 0 else -1, (ic // 2) % 2, 0)
        if self.set_mode == "SELSET_E14_FOLIO":
            ic = ord(w0[0]) % 17
            return ((ic + fidx * 3) % 17, (ic * 5 + fidx * 7) % 17, 0, 1 if (ic + fidx) % 2 == 0 else -1, (ic // 2) % 2, 0)
        return (h % 17, (h // 17) % 17, 0, 1 if (h // 289) % 2 == 0 else -1, (h // 578) % 2, 0)

    def encode_folio(self, fstruct: dict, units: list[tuple[int, int]], inject_flag_err_at: int = -1) -> tuple[dict, int]:
        fidx = fstruct["idx"]
        st = self._folio_init(fidx)
        ptr = 0
        out_paras = []
        for pi, par in enumerate(fstruct["paras"]):
            if self.set_mode == "SELSET_EVERY_PARA":
                st = self._set_state_from_w0(par[0][0], fidx)
            ol = []
            for ri, ln in enumerate(par):
                w0 = ln[0]
                if self._is_set_w0(w0):
                    st = self._set_state_from_w0(w0, fidx)
                prev_ec = self.e_cls(w0)
                out_w = [w0]
                for _ in range(len(ln) - 1):
                    if ptr == inject_flag_err_at:
                        st = ((st[0] + 3) % 17, st[1], st[2], -st[3], st[4] ^ 1, st[5])
                    u = units[ptr]
                    ptr += 1
                    r = self.pair_to_rank[u]
                    idx = self._enc_rank(r, st)
                    w = self.seam_ring0[prev_ec][idx]
                    out_w.append(w)
                    prev_ec = self.e_cls(w)
                    st = self._step(st, u)
                ol.append(out_w)
            out_paras.append(ol)
        return {"folio": fstruct["folio"], "idx": fidx, "paras": out_paras}, ptr

    def decode_folio(self, enc_fol: dict) -> list[tuple[int, int]]:
        fidx = enc_fol["idx"]
        st = self._folio_init(fidx)
        out_u = []
        for par in enc_fol["paras"]:
            if self.set_mode == "SELSET_EVERY_PARA":
                st = self._set_state_from_w0(par[0][0], fidx)
            for ln in par:
                w0 = ln[0]
                if self._is_set_w0(w0):
                    st = self._set_state_from_w0(w0, fidx)
                prev_ec = self.e_cls(w0)
                for w in ln[1:]:
                    idx = self.inv_ring0[prev_ec][w]
                    r = self._dec_idx(idx, st)
                    u = self.rank_to_pair[r]
                    out_u.append(u)
                    prev_ec = self.e_cls(w)
                    st = self._step(st, u)
        return out_u


def eval_set_line_depth(folios: list[dict], common_vocab: set[str], n_perm: int = 40, seed: int = 8671) -> tuple[float, int]:
    """
    Targeted Enigma depth ONLY on E14-trigger body lines sharing the same w0[0]:
    excess same-col bigram match on col=(1,2) and (2,3) over diff-col, vs 40x shuffle of w0[0].
    """
    rows = []
    for fi, f in enumerate(folios):
        for par in f["paras"]:
            for ln in par[1:]:
                if len(ln) >= 5 and len(ln[0]) >= 3 and ln[0][0] in ("d", "y", "s", "o") and ln[0][1:] in common_vocab:
                    rows.append((fi, ln[0][0], ln))

    def score(rlist) -> float:
        by_c = defaultdict(list)
        for _, ch, ln in rlist:
            by_c[ch].append(ln)
        sh = st = dh = dt = 0
        for g in by_c.values():
            if len(g) < 2:
                continue
            for c in (1, 2):
                h, t = m77_mod.pair_match_rate([(ln[c], ln[c + 1]) for ln in g])
                sh += h; st += t
            it1 = [(ln[1], ln[2]) for ln in g]
            it2 = [(ln[2], ln[3]) for ln in g]
            ha, ta = m77_mod.cross_pair_match_rate(it1, it2)
            hs = sum(1 for a, b in zip(it1, it2) if a == b)
            dh += ha - hs; dt += ta - len(g)
        return (100.0 * sh / max(1, st)) - (100.0 * dh / max(1, dt))

    obs = score(rows)
    rng = random.Random(seed)
    nulls = []
    for _ in range(n_perm):
        chs = [r[1] for r in rows]
        rng.shuffle(chs)
        nulls.append(score([(r[0], c2, r[2]) for r, c2 in zip(rows, chs)]))
    return obs - float(np.mean(nulls)), int(np.sum(np.array(nulls) >= obs))


def eval_avalanche(wheel: M86SelectiveSetFSM, b_zl: list[dict], stream: list[tuple[int, int]]) -> float:
    corrupt = total = 0
    ptr = 0
    for f in b_zl:
        n_u = sum(max(0, len(ln) - 1) for p in f["paras"] for ln in p)
        chunk = stream[ptr : ptr + n_u]
        ptr += n_u
        if n_u < 120:
            continue
        ef, _ = wheel.encode_folio(f, chunk, inject_flag_err_at=50)
        dec = wheel.decode_folio(ef)
        for a, b in zip(chunk[50:], dec[50:]):
            total += 1
            if a != b:
                corrupt += 1
    return 100.0 * corrupt / max(1, total)


def main():
    print("=" * 114)
    print("M86 (Wave 4 — Family H1): Selective Line-Start SET Test on Currier B (ZL + IT) & 100%-RT Selective-SET FSM")
    print("=" * 114)

    b_zl = load_b("zl")
    b_it = load_b("it")
    m66_f = m77_mod.build_m66_codex_as_folios(8666)
    p_sel = make_selective_set_kt_plant(b_zl, seed=8601)

    print("\n--- 1. PART 1: Do Candidate SET Line-Starts Break Cross-Line k/t Continuity (BODY -> BODY, 200x perm)? ---")
    print("       (Negative d_sm / d_r with low p = SET lines BREAK k/t memory while non-SET lines carry it!)")
    for name, corp in [("PLANT_SEL_SET_E14", p_sel), ("M66_0PT_CODEX", m66_f), ("CURRIER_B_ZL", b_zl), ("CURRIER_B_IT", b_it)]:
        res = test_selective_set_breakers(corp, n_perm=200, seed=8611)
        print(f"\n  [{name}] (N_trans={res['n_tot']})")
        for ck, v in res["cands"].items():
            print(
                f"    {ck:10s} (n={v['n_set']:4d}/{v['n_non']:4d}): same_kt SET={v['sm_set']:5.1f}% vs NON={v['sm_non']:5.1f}% "
                f"(diff={v['d_sm']:+5.2f}pp, p_drop={v['p_sm']:3d}/200) | r_mean SET={v['r_set']:+.3f} vs NON={v['r_non']:+.3f} "
                f"(diff={v['d_r']:+.3f}, p_drop={v['p_r']:3d}/200)"
            )
        if name in ("CURRIER_B_ZL", "CURRIER_B_IT"):
            cstr = " | ".join(f"{c}({n}):{sm:.0f}%/r={r:+.2f}" for c, (n, sm, r) in res["cls9"].items())
            print(f"    [per-w0-cls9] {cstr}")

    # --- PART 2: 100%-RT Selective-SET FSM ---
    print("\n--- 2. PART 2: 100%-RT Selective-SET FSM (Avalanche Recovery vs K3/STEP4, SET-Depth & Local B Walls) ---")
    odd_zl = [f for f in b_zl if f["idx"] % 2 == 1]
    seam_ranked, e_cls = m68_mod.build_zipf_odd_tables(odd_zl)
    wc_zl = Counter(w for f in b_zl for p in f["paras"] for ln in p for w in ln)
    common_v = {w for w, c in wc_zl.items() if c >= 5}
    rare_v = {w for w, c in wc_zl.items() if c <= 2}

    lat_chars = m68_mod.load_latin_stream(90000)
    lat_units = [(lat_chars[2 * i], lat_chars[2 * i + 1]) for i in range(len(lat_chars) // 2)]
    uc = Counter(lat_units)
    all_pairs = [(a, b) for a in range(17) for b in range(17)]
    all_pairs.sort(key=lambda p: (-uc[p], p))
    digram_ranks = {p: i for i, p in enumerate(all_pairs)}

    hdr2 = (
        f"{'Corpus':18s} | {'Aval%':>6s} | {'K3':>5s} {'S4':>6s} | {'SetBG_ex':>8s} {'p':>5s} | "
        f"{'K4_SD':>5s} {'SH->q':>6s} {'Hap%':>5s} {'TTR1k':>5s} {'AA/ABA':>10s}"
    )
    print("\n" + hdr2)
    print("-" * len(hdr2))

    for mode, seed in [
        ("SELSET_E14_GLOB",   8651),
        ("SELSET_E14_FOLIO",  8652),
        ("SELSET_RARE_WORD",  8653),
        ("SELSET_EVERY_PARA", 8654),
    ]:
        w = M86SelectiveSetFSM(seam_ranked, e_cls, digram_ranks, mode, common_v, rare_v, seed=seed)
        enc = []
        ptr = 0
        for f in b_zl:
            n_u = sum(max(0, len(ln) - 1) for p in f["paras"] for ln in p)
            chunk = lat_units[ptr : ptr + n_u]
            ef, used = w.encode_folio(f, chunk)
            assert used == n_u
            assert w.decode_folio(ef) == chunk, f"RT FAILED for {mode} on {f['folio']}"
            enc.append(ef)
            ptr += n_u
        aval = eval_avalanche(w, b_zl, lat_units)
        rk = m77_mod.eval_k3_and_step4(enc)
        sd_ex, sd_p = eval_set_line_depth(enc, common_v, n_perm=40, seed=8671)
        lw = m85_mod.eval_local_walls(enc)
        s4 = f"{rk['s4_h']}/{rk['s4_t']}"
        aa = f"{lw['aa']:.2f}/{lw['aba']:.2f}"
        print(
            f"{mode:18s} | {aval:5.1f}% | {rk['sync']:4.2f}x {s4:>6s} | {sd_ex:+7.4f}  {sd_p:2d}/40 | "
            f"{lw['k4_sd']:4.2f}x {lw['sh_q']:+5.1f}p {lw['hap']:4.1f}% {lw['ttr']:.3f} {aa:>10s}"
        )

    for name, corp in [("M66_0PT_CODEX", m66_f), ("CURRIER_B_ZL", b_zl), ("CURRIER_B_IT", b_it)]:
        rk = m77_mod.eval_k3_and_step4(corp)
        sd_ex, sd_p = eval_set_line_depth(corp, common_v, n_perm=40, seed=8671)
        lw = m85_mod.eval_local_walls(corp)
        s4 = f"{rk['s4_h']}/{rk['s4_t']}"
        aa = f"{lw['aa']:.2f}/{lw['aba']:.2f}"
        print(
            f"{name:18s} |    n/a | {rk['sync']:4.2f}x {s4:>6s} | {sd_ex:+7.4f}  {sd_p:2d}/40 | "
            f"{lw['k4_sd']:4.2f}x {lw['sh_q']:+5.1f}p {lw['hap']:4.1f}% {lw['ttr']:.3f} {aa:>10s}"
        )


if __name__ == "__main__":
    main()
