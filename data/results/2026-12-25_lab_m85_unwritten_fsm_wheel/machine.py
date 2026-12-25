#!/usr/bin/env python3
"""
M85: 100%-RT Finite-State Machines (FSM / Flip-Flop Wheels) Driven by Unwritten
Characters of f57v (RemoteFox 2026-12-25):
  - FSM_A_DIR_TOGGLE     : 2 disks + unwritten char TOGGLES rotation direction (+1 <-> -1)
                           until next occurrence of that char (578 states).
  - FSM_B_RING_SWAP      : 2 disks + dir TOGGLE + unwritten char SWAPS input/output ring
                           roles (R2 <-> R4) until next occurrence (1,156 states).
  - FSM_C_SELF_SYNC_SET  : 2 disks + 3 self-synchronizing SET flags (dir=+1/-1, swap=0/1,
                           step=1/2) for candle-error recovery (2,312 states).
  - FSM_D_3RING_SWAP     : 3 disks + dir TOGGLE + ring SWAP (19,652 states).
  - FSM_E_VOCAB_RING_SWAP: 2 disks + unwritten char switches between TWO physically
                           distinct B sub-rings ("copy from another ring until next X":
                           Ring 0 = qo/edy-rich, Ring 1 = bench/aiin-rich, 100% real B).

Tested on:
  (1) 100.0% Round-Trip decode across all 83 Currier B folios (23,084 Latin digrams)
  (2) Turing Sync K3 + STEP4 & ParaF5_rare
  (3) Regime-Switch Autocorrelation (lag 2, 4, 6 excess over within-para shuffle)
  (4) 5 Local Currier B Walls (K4 S/D, SH->q, Hapax%, TTR1k, AA vs ABA)
  (5) Candlelight Error-Propagation Test (1 missed unwritten op mid-folio: TOGGLE vs SET).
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


def load_module(name: str, rel_path: str):
    p = Path(__file__).resolve().parent.parent / rel_path
    spec = importlib.util.spec_from_file_location(name, p)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


m68_mod = load_module("m68_mod", "2026-12-24_lab_m68_zipf_two_speed_detector/machine.py")
m70_mod = load_module("m70_mod", "2026-12-24_lab_m70_two_speed_cryptanalysis/machine.py")
m77_mod = load_module("m77_mod", "2026-12-24_lab_m77_enigma_depth_3_4_rings/machine.py")


# ---------------------------------------------------------------------------
# 100%-RT Unwritten-Character FSM Wheel
# ---------------------------------------------------------------------------

class M85UnwrittenFSMWheel:
    """
    Strictly reversible 100%-RT state-machine wheel driven by unwritten characters
    of f57v R2 ({4, 9, 12, 13, 16}), producing 100% real Currier B words.
    """

    def __init__(
        self,
        seam_ranked: dict[str, list[str]],
        e_cls_fn,
        latin_digram_ranks: dict[tuple[int, int], int],
        mode: str,
        seed: int = 8501,
    ):
        self.mode = mode
        self.e_cls = e_cls_fn
        self.pair_to_rank = dict(latin_digram_ranks)
        self.rank_to_pair = {r: p for p, r in self.pair_to_rank.items()}

        # Build two sub-ring tables for VOCAB_RING_SWAP (Ring 0: qo/edy-biased, Ring 1: bench/aiin-biased)
        self.seam_ring0: dict[str, list[str]] = {}
        self.seam_ring1: dict[str, list[str]] = {}
        self.inv_ring0: dict[str, dict[str, int]] = {}
        self.inv_ring1: dict[str, dict[str, int]] = {}

        for ec, lst in seam_ranked.items():
            base = lst[:289]
            self.seam_ring0[ec] = base
            self.inv_ring0[ec] = {w: i for i, w in enumerate(base)}

            if mode == "FSM_E_VOCAB_SWAP":
                pool = lst[:400]
                # Ring 0: boost qo-/edy in top tiers; Ring 1: boost ch/sh/-aiin in top tiers
                r0_pref = [w for w in pool if w.startswith("q") or w.endswith("edy")]
                r0_oth = [w for w in pool if not (w.startswith("q") or w.endswith("edy"))]
                r1_pref = [w for w in pool if ("ch" in w or "sh" in w or w.endswith("aiin") or w.endswith("ain"))]
                r1_oth = [w for w in pool if not ("ch" in w or "sh" in w or w.endswith("aiin") or w.endswith("ain"))]

                def interleave_289(pref, oth):
                    res, pi, oi = [], 0, 0
                    for k in range(289):
                        want_p = (k < 136 and k % 3 != 2)
                        if want_p and pi < len(pref):
                            res.append(pref[pi]); pi += 1
                        elif oi < len(oth):
                            res.append(oth[oi]); oi += 1
                        elif pi < len(pref):
                            res.append(pref[pi]); pi += 1
                    return res

                t0 = interleave_289(r0_pref, r0_oth)
                t1 = interleave_289(r1_pref, r1_oth)
                self.seam_ring0[ec] = t0
                self.seam_ring1[ec] = t1
                self.inv_ring0[ec] = {w: i for i, w in enumerate(t0)}
                self.inv_ring1[ec] = {w: i for i, w in enumerate(t1)}
            else:
                self.seam_ring1[ec] = base
                self.inv_ring1[ec] = self.inv_ring0[ec]

        rng = random.Random(seed)

        def make_perms(n_t: int):
            fwd, inv = [], []
            for _ in range(n_t):
                p = list(range(17))
                rng.shuffle(p)
                ip = [0] * 17
                for i, v in enumerate(p):
                    ip[v] = i
                fwd.append(p)
                inv.append(ip)
            return fwd, inv

        self.pa, self.pa_inv = make_perms(17)
        self.pb, self.pb_inv = make_perms(17)
        self.pc, self.pc_inv = make_perms(17)
        self.pd, self.pd_inv = make_perms(17)  # second mapping when ring_swap == 1!

        # Zipf-safe tier band perms
        bands = [(0, 3), (3, 7), (7, 12), (12, 17)]
        self.bt, self.bt_inv = [], []
        for _ in range(17):
            p = list(range(17))
            for a, b in bands:
                sub = p[a:b]
                rng.shuffle(sub)
                p[a:b] = sub
            ip = [0] * 17
            for i, v in enumerate(p):
                ip[v] = i
            self.bt.append(p)
            self.bt_inv.append(ip)

    def _enc_rank(self, r: int, st: tuple[int, int, int, int, int, int]) -> int:
        s0, s1, s2, d_dir, swap, step_f = st
        tier, slot = divmod(r, 17)
        # Direction & swap & step flags enter non-commutatively into the bijection!
        flag_idx = (0 if d_dir == 1 else 1) + 2 * swap + 4 * step_f
        t1 = self.bt[(s1 + flag_idx) % 17][tier]
        if swap == 0:
            x = self.pa[(s0 + t1) % 17][(slot + s0) % 17]
            x = self.pb[(s1 + flag_idx) % 17][x]
        else:
            # Swapped rings: enter on s1/pd first, read out through s0/pa!
            x = self.pd[(s1 + t1) % 17][(slot + s1) % 17]
            x = self.pa[(s0 + flag_idx) % 17][x]
        if self.mode == "FSM_D_3RING_SWAP":
            x = self.pc[(s2 + t1) % 17][x]
        return t1 * 17 + x

    def _dec_idx(self, idx: int, st: tuple[int, int, int, int, int, int]) -> int:
        s0, s1, s2, d_dir, swap, step_f = st
        t1, x = divmod(idx, 17)
        flag_idx = (0 if d_dir == 1 else 1) + 2 * swap + 4 * step_f
        if self.mode == "FSM_D_3RING_SWAP":
            x = self.pc_inv[(s2 + t1) % 17][x]
        if swap == 0:
            x = self.pb_inv[(s1 + flag_idx) % 17][x]
            slot = (self.pa_inv[(s0 + t1) % 17][x] - s0) % 17
        else:
            x = self.pa_inv[(s0 + flag_idx) % 17][x]
            slot = (self.pd_inv[(s1 + t1) % 17][x] - s1) % 17
        tier = self.bt_inv[(s1 + flag_idx) % 17][t1]
        return tier * 17 + slot

    def _step(self, st: tuple[int, int, int, int, int, int], u: tuple[int, int]) -> tuple[int, int, int, int, int, int]:
        s0, s1, s2, d_dir, swap, step_f = st
        c1, c2 = u
        # 1. Update FSM flags from unwritten f57v R2 characters {4, 9, 12, 13, 16}
        if self.mode == "FSM_A_DIR_TOGGLE":
            if c1 in (4, 12) or c2 in (4, 12):
                d_dir = -d_dir
        elif self.mode in ("FSM_B_RING_SWAP", "FSM_D_3RING_SWAP", "FSM_E_VOCAB_SWAP", "FSM_NULL_0PT"):
            if c1 in (4, 12):
                d_dir = -d_dir
            if c2 in (9, 13):
                swap ^= 1
        elif self.mode == "FSM_C_SELF_SYNC_SET":
            # Self-synchronizing SET rules (no TOGGLE — errors self-heal at next unwritten char!)
            for ch in (c1, c2):
                if ch == 4:
                    d_dir = 1
                elif ch == 9:
                    d_dir = -1
                elif ch == 12:
                    swap = 0
                elif ch == 13:
                    swap = 1
                elif ch == 16:
                    step_f = 1
                elif ch == 0:
                    step_f = 0

        # 2. Rotate disks in the CURRENT direction d_dir (+1 clockwise vs -1 counter-clockwise!)
        mult = 2 if step_f == 1 else 1
        if swap == 0:
            ns0 = (s0 + d_dir * mult * (c1 + 1)) % 17
            ns1 = (s1 + d_dir * (1 if c2 in m68_mod.R2_UNWRITTEN_POS else 0)) % 17
        else:
            # When rings are swapped, s1 is the fast input disk and s0 is slow!
            ns1 = (s1 + d_dir * mult * (c1 + 1)) % 17
            ns0 = (s0 + d_dir * (1 if c2 in m68_mod.R2_UNWRITTEN_POS else 0)) % 17
        ns2 = (s2 + d_dir * (1 if (c1 + c2) % 4 == 0 else 0)) % 17 if self.mode == "FSM_D_3RING_SWAP" else 0
        return (ns0, ns1, ns2, d_dir, swap, step_f)

    def _folio_init(self, fidx: int) -> tuple[int, int, int, int, int, int]:
        return ((fidx * 5 + 3) % 17, (fidx * 11 + 2) % 17, (fidx * 7 + 1) % 17 if self.mode == "FSM_D_3RING_SWAP" else 0, 1, 0, 0)

    def encode_folio(self, fstruct: dict, units: list[tuple[int, int]], inject_flag_err_at: int = -1) -> tuple[dict, int]:
        st = self._folio_init(fstruct["idx"])
        ptr = 0
        out_paras = []
        for par in fstruct["paras"]:
            ol = []
            for ln in par:
                prev_ec = "START"
                out_w = []
                for _ in ln:
                    if ptr == inject_flag_err_at:
                        # Simulate scribe missing 1 unwritten flag flip mid-folio!
                        st = (st[0], st[1], st[2], -st[3], st[4] ^ 1, st[5])
                    u = units[ptr]
                    ptr += 1
                    r = self.pair_to_rank[u]
                    idx = self._enc_rank(r, st)
                    tbl = self.seam_ring1 if st[4] == 1 else self.seam_ring0
                    w = tbl[prev_ec][idx]
                    out_w.append(w)
                    prev_ec = self.e_cls(w)
                    st = self._step(st, u)
                ol.append(out_w)
            out_paras.append(ol)
        return {"folio": fstruct["folio"], "idx": fstruct["idx"], "paras": out_paras}, ptr

    def decode_folio(self, enc_fol: dict) -> list[tuple[int, int]]:
        st = self._folio_init(enc_fol["idx"])
        out_u = []
        for par in enc_fol["paras"]:
            for ln in par:
                prev_ec = "START"
                for w in ln:
                    inv = self.inv_ring1 if st[4] == 1 else self.inv_ring0
                    idx = inv[prev_ec][w]
                    r = self._dec_idx(idx, st)
                    u = self.rank_to_pair[r]
                    out_u.append(u)
                    prev_ec = self.e_cls(w)
                    st = self._step(st, u)
        return out_u


# ---------------------------------------------------------------------------
# Probes: K3/STEP4, ParaF5_rare, Regime-Switch Lag Autocorrelation, 5 B Walls
# ---------------------------------------------------------------------------

def eval_regime_autocorr(folios: list[dict], n_perm: int = 30, seed: int = 8531) -> tuple[float, float, int]:
    """
    Detects multi-word regime switching ("copy from Ring 0 vs Ring 1 until next X"):
    For every word, define indicator z_t = +1 if (qo- or -edy), -1 if (ch/sh or -aiin), 0 else.
    Measure mean autocorrelation across lags d in {2, 4, 6} within body paragraphs
    minus 30x within-paragraph shuffle (removes 1-step seam lag=1 & paragraph topic!).
    """
    paras = []
    for f in folios:
        for par in f["paras"]:
            seq = []
            for ln in par[1:]:
                for w in ln:
                    if w.startswith("q") or w.endswith("edy"):
                        seq.append(1)
                    elif "ch" in w or "sh" in w or w.endswith("aiin") or w.endswith("ain"):
                        seq.append(-1)
                    else:
                        seq.append(0)
            if len(seq) >= 15:
                paras.append(seq)

    def lag_score(plist) -> tuple[float, float]:
        # Average normalized product at lag 2 and mean(lag 4, 6)
        res = []
        for d in (2, 4, 6):
            num = den = 0.0
            for s in plist:
                mu = sum(s) / len(s)
                for i in range(len(s) - d):
                    num += (s[i] - mu) * (s[i + d] - mu)
                    den += 1.0
            res.append(100.0 * num / max(1.0, den))
        return res[0], 0.5 * (res[1] + res[2])

    obs2, obs46 = lag_score(paras)
    rng = random.Random(seed)
    n2, n46 = [], []
    for _ in range(n_perm):
        sh = []
        for s in paras:
            s2 = list(s); rng.shuffle(s2); sh.append(s2)
        a, b = lag_score(sh)
        n2.append(a); n46.append(b)
    ex2 = obs2 - float(np.mean(n2))
    ex46 = obs46 - float(np.mean(n46))
    p46 = int(np.sum(np.array(n46) >= obs46))
    return ex2, ex46, p46


def eval_local_walls(folios: list[dict]) -> dict:
    k4_s, k4_d, _ = m70_mod.probe_k4_same_vs_diff_folio_follow(folios)
    all_w = [w for f in folios for par in f["paras"] for ln in par for w in ln]
    wc = Counter(all_w)
    hap = 100.0 * sum(1 for v in wc.values() if v == 1) / max(1, len(wc))
    ttr = float(np.mean([len(set(all_w[i : i + 1000])) / 1000.0 for i in range(0, len(all_w) - 999, 1000)]))

    sh_q = sh_n = oth_q = oth_n = 0
    aa_h = aba_h = tot_t = 0
    for f in folios:
        for par in f["paras"]:
            for ln in par:
                for i in range(len(ln) - 1):
                    a, b = ln[i], ln[i + 1]
                    if "sh" in a or "ch" in a:
                        sh_n += 1
                        if b.startswith("q"): sh_q += 1
                    else:
                        oth_n += 1
                        if b.startswith("q"): oth_q += 1
                    if a == b:
                        aa_h += 1
                    tot_t += 1
                    if i + 2 < len(ln) and ln[i] == ln[i + 2] and ln[i] != ln[i + 1]:
                        aba_h += 1
    sh_jump = (100.0 * sh_q / max(1, sh_n)) - (100.0 * oth_q / max(1, oth_n))
    return {
        "k4_sd": k4_s / max(0.01, k4_d),
        "sh_q": sh_jump,
        "hap": hap,
        "ttr": ttr,
        "aa": 100.0 * aa_h / max(1, tot_t),
        "aba": 100.0 * aba_h / max(1, tot_t),
    }


def eval_candle_error_survival(wheel: M85UnwrittenFSMWheel, b_zl: list[dict], lat_units: list[tuple[int, int]]) -> float:
    """
    Inject 1 missed unwritten-flag error at word 50 of each folio (with >= 120 words),
    then decode normally and measure % of subsequent words decoded CORRUPTED!
    """
    corrupt = total = 0
    ptr = 0
    for f in b_zl:
        n_u = sum(len(ln) for p in f["paras"] for ln in p)
        chunk = lat_units[ptr : ptr + n_u]
        ptr += n_u
        if n_u < 120:
            continue
        ef, _ = wheel.encode_folio(f, chunk, inject_flag_err_at=50)
        # Decode starting from corrupted stream (catch KeyError if VOCAB_SWAP tries wrong ring!)
        try:
            dec = wheel.decode_folio(ef)
            for a, b in zip(chunk[50:], dec[50:]):
                total += 1
                if a != b:
                    corrupt += 1
        except KeyError:
            corrupt += (n_u - 50)
            total += (n_u - 50)
    return 100.0 * corrupt / max(1, total)


def main():
    print("=" * 116)
    print("M85: 100%-RT Finite-State Machines (FSM / Flip-Flop Wheels) Driven by Unwritten Characters of f57v")
    print("=" * 116)

    b_zl = m68_mod.load_b_structure("zl")
    b_it = m68_mod.load_b_structure("it")
    odd_zl = [f for f in b_zl if f["idx"] % 2 == 1]
    seam_ranked, e_cls = m68_mod.build_zipf_odd_tables(odd_zl)

    lat_chars = m68_mod.load_latin_stream(90000)
    lat_units = [(lat_chars[2 * i], lat_chars[2 * i + 1]) for i in range(len(lat_chars) // 2)]
    uc = Counter(lat_units)
    all_pairs = [(a, b) for a in range(17) for b in range(17)]
    all_pairs.sort(key=lambda p: (-uc[p], p))
    digram_ranks = {p: i for i, p in enumerate(all_pairs)}

    rng_n = random.Random(8599)
    shuf_units = list(lat_units)
    rng_n.shuffle(shuf_units)

    def build_and_verify(mode: str, stream: list[tuple[int, int]], seed: int):
        w = M85UnwrittenFSMWheel(seam_ranked, e_cls, digram_ranks, mode=mode, seed=seed)
        enc = []
        ptr = 0
        for f in b_zl:
            n_u = sum(len(ln) for p in f["paras"] for ln in p)
            chunk = stream[ptr : ptr + n_u]
            ef, used = w.encode_folio(f, chunk)
            assert used == n_u
            assert w.decode_folio(ef) == chunk, f"RT FAILED for {mode} on {f['folio']}"
            enc.append(ef)
            ptr += n_u
        err_pct = eval_candle_error_survival(w, b_zl, stream)
        print(f"  [RT OK] {mode:20s}: {ptr:5d} digrams (100.0% RT) | 1-flag-miss avalanche = {err_pct:5.1f}% of rest of folio")
        return enc

    print("\n--- 1. Round-Trip Verification & Candlelight 1-Error Avalanche Rate ---")
    corpora = [
        ("FSM_A_DIR_TOGGLE",   build_and_verify("FSM_A_DIR_TOGGLE",   lat_units, 8501)),
        ("FSM_B_RING_SWAP",    build_and_verify("FSM_B_RING_SWAP",    lat_units, 8502)),
        ("FSM_C_SELF_SET",     build_and_verify("FSM_C_SELF_SYNC_SET", lat_units, 8503)),
        ("FSM_D_3RING_SWAP",   build_and_verify("FSM_D_3RING_SWAP",   lat_units, 8504)),
        ("FSM_E_VOCAB_SWAP",   build_and_verify("FSM_E_VOCAB_SWAP",   lat_units, 8505)),
        ("FSM_NULL_0PT",       build_and_verify("FSM_NULL_0PT",       shuf_units, 8502)),
        ("M66_0PT_CODEX",      m77_mod.build_m66_codex_as_folios(8566)),
        ("CURRIER_B_ZL",       b_zl),
        ("CURRIER_B_IT",       b_it),
    ]

    print("\n--- 2. Full Crucible: K3/STEP4, Regime-Switch Autocorr (lag 2 & 4-6), and 5 Local Currier B Walls ---")
    hdr = (
        f"{'Corpus':18s} | {'K3':>5s} {'S4':>6s} | {'RegL2':>6s} {'Reg46':>6s} {'p46':>5s} | "
        f"{'K4_SD':>5s} {'SH->q':>6s} {'Hap%':>5s} {'TTR1k':>5s} {'AA/ABA':>11s}"
    )
    print(hdr)
    print("-" * len(hdr))
    for name, corp in corpora:
        rk = m77_mod.eval_k3_and_step4(corp)
        r2, r46, p46 = eval_regime_autocorr(corp, n_perm=30, seed=8531)
        lw = eval_local_walls(corp)
        s4 = f"{rk['s4_h']}/{rk['s4_t']}"
        aa_str = f"{lw['aa']:.2f}/{lw['aba']:.2f}"
        print(
            f"{name:18s} | {rk['sync']:4.2f}x {s4:>6s} | {r2:+6.2f} {r46:+6.2f} {p46:2d}/30 | "
            f"{lw['k4_sd']:4.2f}x {lw['sh_q']:+5.1f}p {lw['hap']:4.1f}% {lw['ttr']:.3f} {aa_str:>11s}"
        )


if __name__ == "__main__":
    main()
