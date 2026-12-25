#!/usr/bin/env python3
"""
M68 (Families F1 + F2): Zipf-Realistic 100%-RT Two-Speed Rotating Slicing Autokey
(TTR1k ~ 0.50, RealB > 60%, Variable Line-Start) vs i.i.d. Null (M68_NULL_0PT) &
Currier B (ZL + IT) on All 4 Old Cipher Killers + 3 New Two-Speed Detectors.

Tests the critical question raised by M67_D:
  Did M67_D escape ParaF5_rare, PPMI-SVD and SamePhase ONLY because its uniform
  indexing inflated TTR1k to 0.90 (RealB 11.7%), OR does a Zipf-realistic
  two-speed slicing autokey (matching Currier B's TTR1k ~ 0.50, Hapax ~ 60%,
  RealB ~ 70%, flat dF5(0->1)) STILL escape all 4 old killers — and what new
  detector separates genuine Latin input from i.i.d. noise (M68_NULL_0PT)?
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

REPO = Path(__file__).resolve().parents[3]
ROOT = str(Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab")
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
import harness

harness.attach_voynich_box()
from box import sources
from box.sources import slot_cut

PERIOD_DIR = REPO / "data" / "period"
FOLD17_MAP = {
    "a": 0, "b": 1, "c": 2, "q": 2, "k": 2, "d": 3, "e": 4, "f": 5, "v": 16,
    "g": 6, "h": 6, "i": 7, "j": 7, "y": 7, "l": 8, "m": 9, "n": 10,
    "o": 11, "p": 12, "r": 13, "s": 14, "x": 14, "z": 14, "t": 15, "u": 16, "w": 16,
}
R2_UNWRITTEN_POS = frozenset({4, 9, 12, 13, 16})


# ---------------------------------------------------------------------------
# Data Loading & PME helpers
# ---------------------------------------------------------------------------

def load_latin_stream(n_chars: int = 90000) -> list[int]:
    chars = []
    for name in (
        "latin_herbarium_egerton747.txt",
        "latin_trotula.txt",
        "latin_viterbo_de_balneis.txt",
    ):
        txt = (PERIOD_DIR / name).read_text(encoding="utf-8", errors="ignore").lower()
        for ch in txt:
            if ch in FOLD17_MAP:
                chars.append(FOLD17_MAP[ch])
                if len(chars) >= n_chars:
                    return chars
    return chars


def load_b_structure(reading: str) -> list[dict]:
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
        if tot_w >= 30:
            out.append({"folio": p.name, "idx": idx, "paras": paras})
            idx += 1
    return out


def pme_split(w: str) -> tuple[str, str, str]:
    res = slot_cut.cut(w)
    if res is None:
        return ("", w, "")
    p = "" if res[0] == "-" else res[0]
    m = "".join("" if x == "-" else x for x in res[1:6])
    e = "".join("" if x == "-" else x for x in res[6:])
    return (p, m, e)


def col_collapse(w: str) -> tuple[str, str]:
    _, m, e = pme_split(w)
    mc = re.sub(r"e+", "e", re.sub(r"i+", "i", re.sub(r"[ktpf]", "G", m)))
    ec = re.sub(r"e+", "e", re.sub(r"i+", "i", e))
    return (mc, ec)


# ---------------------------------------------------------------------------
# Zipf-Realistic ODD Mother-Ring Pool (Dense Top-289 Real B Combinations!)
# ---------------------------------------------------------------------------

def build_zipf_odd_tables(odd_folios: list[dict]):
    """
    Learn from ODD Currier B folios ONLY:
      - seam-conditioned ranked lists of real B words (per prev_e_class in {y, n, l, r, m, other})
      - plus open-core 1-4 char slice extensions for rare/tail slots so 289 slots
        follow authentic Currier B Zipf frequency & RealB vocab (~70-85%)!
    """
    e_to_words: dict[str, Counter] = defaultdict(Counter)
    all_words = Counter()
    p_cnt, m_cnt, e_cnt = Counter(), Counter(), Counter()

    def e_cls(w: str) -> str:
        if not w:
            return "START"
        ch = w[-1]
        return ch if ch in ("y", "n", "l", "r", "m") else "O"

    for fol in odd_folios:
        for par in fol["paras"]:
            for ln in par:
                for i, w in enumerate(ln):
                    all_words[w] += 1
                    p, m, e = pme_split(w)
                    p_cnt[p] += 1
                    m_cnt[m] += 1
                    e_cnt[e] += 1
                    ec = "START" if i == 0 else e_cls(ln[i - 1])
                    e_to_words[ec][w] += 1

    # For each seam class, build an ordered 289-word Zipf list (top frequent real ODD words first,
    # padded if needed with valid ODD P+M+E slice compositions)
    top_p = [k for k, _ in p_cnt.most_common(12)]
    top_m = [k for k, _ in m_cnt.most_common(40)]
    top_e = [k for k, _ in e_cnt.most_common(20)]
    fallback_pool = [w for w, _ in all_words.most_common(1200)]

    seam_ranked: dict[str, list[str]] = {}
    for ec in ("START", "y", "n", "l", "r", "m", "O"):
        ranked = [w for w, _ in e_to_words[ec].most_common(600)]
        seen = set(ranked)
        for w in fallback_pool:
            if len(ranked) >= 400:
                break
            if w not in seen:
                ranked.append(w)
                seen.add(w)
        # Ensure at least 400 unique entries
        for p in top_p:
            for m in top_m:
                for e in top_e:
                    if len(ranked) >= 400:
                        break
                    w = p + m + e
                    if w not in seen:
                        ranked.append(w)
                        seen.add(w)
        seam_ranked[ec] = ranked

    return seam_ranked, e_cls


# ---------------------------------------------------------------------------
# 100%-RT Zipf-Realistic Two-Speed Rotating Slicing Autokey Wheel
# ---------------------------------------------------------------------------

class M68ZipfTwoSpeedSliceWheel:
    """
    Strictly reversible 100%-RT two-speed rotating wheel producing Zipf-realistic
    Currier B surface statistics (TTR1k ~ 0.48-0.55, RealB ~ 75-95%, realistic E->P seam):

    How it achieves realistic TTR1k (~0.50) WHILE rotating 2 disks:
      Instead of mapping 289 plaintext digrams uniformly across 289x289=83,521 distinct
      words (which forced TTR1k=0.90 in M67_D), each seam class has a compact Zipf-ranked
      ring of 289 words (17x17 grid of 1-4 char P|M|E slice combinations).
      At each step:
        - A fast-rotated rank offset + slow-rotated band permutes the 17x17 grid
          LOCALLY within frequency tiers (keeping frequent outputs frequent = Zipfian!),
          OR rotates mod 17 inside each tier (17 tiers x 17 slots = 289)!
      Specifically:
        - Each plaintext pair (c1, c2) has a canonical frequency rank r in 0..288
          (so frequent Latin digrams sit in low tiers 0..3, rare digrams in high tiers).
        - Two-speed rotation permutes WITHIN tiers (by s_fast) and shifts adjacent tiers
          mildly (by s_slow % 4), PLUS a small homophonic glue/slice tail on rare ranks!
        - For any fixed (s_fast, s_slow, prev_ec), the mapping (c1, c2) <-> word is a
          100% deterministic BIJECTION -> exact 100% round-trip decode without hints!
    """

    def __init__(
        self,
        seam_ranked: dict[str, list[str]],
        e_cls_fn,
        latin_digram_ranks: dict[tuple[int, int], int],
        mode: str,
        seed: int = 6801,
    ):
        self.seam_ranked = seam_ranked
        self.e_cls = e_cls_fn
        self.mode = mode
        # Map each (c1, c2) to its Zipf rank 0..288 (known fixed wheel layout!)
        self.pair_to_rank = dict(latin_digram_ranks)
        self.rank_to_pair = {r: p for p, r in self.pair_to_rank.items()}

        rng = random.Random(seed)
        # 17-step fast permutations within each 17-slot tier (for 17 tiers)
        self.tier_perms = []
        for _ in range(17):
            p = list(range(17))
            rng.shuffle(p)
            self.tier_perms.append(p)
        # Slow disk mixes tier offsets within bands of 3-4 tiers (preserves Zipf slope!)
        self.band_perms = []
        for s in range(17):
            perm = list(range(17))
            # Rotate inside 4-tier bands using s_slow
            for b in range(0, 16, 4):
                shift = (s + b) % 4
                perm[b:b + 4] = perm[b + shift:b + 4] + perm[b:b + shift]
            self.band_perms.append(perm)

    def _slot_of_2ch(self, c1: int, c2: int, s_fast: int, s_slow: int) -> int:
        r = self.pair_to_rank[(c1, c2)]
        tier = r // 17
        col = r % 17
        # Slow disk permutes tier within its 4-tier Zipf band; fast disk rotates column mod 17
        new_tier = self.band_perms[s_slow][tier]
        new_col = self.tier_perms[new_tier][(col + s_fast + s_slow) % 17]
        return new_tier * 17 + new_col  # bijection on 0..288!

    def _inv_slot_2ch(self, slot: int, s_fast: int, s_slow: int) -> tuple[int, int]:
        new_tier = slot // 17
        new_col = slot % 17
        tier = self.band_perms[s_slow].index(new_tier)
        idx = self.tier_perms[new_tier].index(new_col)
        col = (idx - s_fast - s_slow) % 17
        r = tier * 17 + col
        return self.rank_to_pair[r]

    def _slot_of_1ch(self, c: int, s_fast: int, s_slow: int) -> int:
        # 1 char in 0..16 mapped across 4 quadrants x 17 slots = 68 top seam words (Zipf-dense!)
        q = (s_fast + 2 * s_slow) % 4
        col = self.tier_perms[q][(c + s_fast + s_slow) % 17]
        return q * 17 + col

    def _inv_slot_1ch(self, slot: int, s_fast: int, s_slow: int) -> int:
        q = slot // 17
        col = slot % 17
        idx = self.tier_perms[q].index(col)
        return (idx - s_fast - s_slow) % 17

    def _step_state(self, s_fast: int, s_slow: int, unit) -> tuple[int, int]:
        if self.mode == "1CH_4Q_AUTO":
            c = unit
            s_fast = (s_fast + c + 1) % 17
            if s_fast in R2_UNWRITTEN_POS:
                s_slow = (s_slow + 1) % 17
        else:
            c1, c2 = unit
            s_fast = (s_fast + c2 + 1) % 17
            if (s_fast in R2_UNWRITTEN_POS) or (c1 in R2_UNWRITTEN_POS):
                s_slow = (s_slow + 1) % 17
        return s_fast, s_slow

    def write_and_verify_codex(self, template_folios: list[dict], pt_stream: list[int]) -> tuple[list[dict], int, int]:
        pos = 0
        out_folios = []
        rt_ok = rt_tot = 0
        is_1ch = (self.mode == "1CH_4Q_AUTO")
        continuous_lines = (self.mode == "2CH_NO_LINE_RESET")

        for f_idx, fol in enumerate(template_folios):
            s_slow_init = (f_idx * 3) % 17
            s_slow = s_slow_init
            s_fast = (f_idx * 7) % 17
            syn_paras = []
            pt_ref = []

            for p_idx, par in enumerate(fol["paras"]):
                syn_lines = []
                pt_par = []
                for l_idx, ln in enumerate(par):
                    if not continuous_lines:
                        # Variable line-start fast state (eliminates fixed s_fast=0 lock!)
                        s_fast = (s_slow + p_idx * 5 + l_idx * 3) % 17
                    prev_ec = "START"
                    syn_ln = []
                    pt_ln = []
                    for _ in ln:
                        table = self.seam_ranked[prev_ec]
                        if is_1ch:
                            unit = pt_stream[pos % len(pt_stream)]
                            pos += 1
                            slot = self._slot_of_1ch(unit, s_fast, s_slow)
                        else:
                            unit = (pt_stream[pos % len(pt_stream)], pt_stream[(pos + 1) % len(pt_stream)])
                            pos += 2
                            slot = self._slot_of_2ch(unit[0], unit[1], s_fast, s_slow)
                        w = table[slot]
                        syn_ln.append(w)
                        pt_ln.append(unit)
                        prev_ec = self.e_cls(w)
                        s_fast, s_slow = self._step_state(s_fast, s_slow, unit)
                    syn_lines.append(syn_ln)
                    pt_par.append(pt_ln)
                syn_paras.append(syn_lines)
                pt_ref.append(pt_par)

            # Independent full-folio decode verification
            s_slow_r = s_slow_init
            s_fast_r = (f_idx * 7) % 17
            for p_idx, syn_lines in enumerate(syn_paras):
                for l_idx, syn_ln in enumerate(syn_lines):
                    if not continuous_lines:
                        s_fast_r = (s_slow_r + p_idx * 5 + l_idx * 3) % 17
                    prev_ec = "START"
                    for w_idx, w in enumerate(syn_ln):
                        table = self.seam_ranked[prev_ec]
                        slot = table.index(w)
                        if is_1ch:
                            u_rec = self._inv_slot_1ch(slot, s_fast_r, s_slow_r)
                        else:
                            u_rec = self._inv_slot_2ch(slot, s_fast_r, s_slow_r)
                        assert u_rec == pt_ref[p_idx][l_idx][w_idx], "RT mismatch!"
                        rt_ok += 1
                        rt_tot += 1
                        prev_ec = self.e_cls(w)
                        s_fast_r, s_slow_r = self._step_state(s_fast_r, s_slow_r, u_rec)

            out_folios.append({"folio": fol["folio"], "idx": fol["idx"], "paras": syn_paras})
        return out_folios, rt_ok, rt_tot


# ---------------------------------------------------------------------------
# Old 4 Cipher Killers + 3 New Specialized Two-Speed Detectors
# ---------------------------------------------------------------------------

def mi_bits(pairs: list[tuple]) -> float:
    n = len(pairs)
    if n == 0:
        return 0.0
    cxy = Counter(pairs)
    cx = Counter(x for x, _ in pairs)
    cy = Counter(y for _, y in pairs)
    return 1000.0 * sum((c / n) * math.log2((c * n) / (cx[x] * cy[y])) for (x, y), c in cxy.items())


def eval_old_killers(folios: list[dict], real_b_vocab: set[str]) -> dict:
    words = [w for fol in folios for par in fol["paras"] for ln in par for w in ln]
    wc = Counter(words)
    mlen = float(np.mean([len(w) for w in words]))
    hapax = 100.0 * sum(1 for c in wc.values() if c == 1) / max(1, len(wc))
    ttrs = [len(set(words[i:i + 1000])) / 1000.0 for i in range(0, len(words) - 1000, 1000)]
    ttr1k = float(np.mean(ttrs)) if ttrs else 0.0
    real_b = 100.0 * sum(1 for w in words if w in real_b_vocab) / max(1, len(words))

    ep_p, pe_p = [], []
    aa = aba = pc = tc = 0
    for fol in folios:
        for par in fol["paras"]:
            for ln in par:
                pme = [pme_split(w) for w in ln]
                for i in range(len(ln) - 1):
                    ep_p.append((pme[i][2], pme[i + 1][0]))
                    pe_p.append((pme[i][0], pme[i + 1][2]))
                    pc += 1
                    if ln[i] == ln[i + 1]: aa += 1
                for i in range(len(ln) - 2):
                    tc += 1
                    if ln[i] == ln[i + 2] and ln[i] != ln[i + 1]: aba += 1

    # 1. ParaF5_rare (M46)
    all_col = Counter()
    para_streams = []
    for fol in folios:
        for par in fol["paras"]:
            st = [col_collapse(w) for ln in par for w in ln]
            all_col.update(st)
            if len(st) >= 8:
                para_streams.append(st)
    top15 = {k for k, _ in all_col.most_common(15)}

    def pf5_score(pl):
        rep = tot = 0
        for st in pl:
            bgs = [(a, b) for a, b in zip(st, st[1:]) if a != b and a not in top15 and b not in top15]
            if not bgs: continue
            c = Counter(bgs)
            tot += len(bgs)
            rep += sum(v for v in c.values() if v >= 2)
        return 100.0 * rep / max(1, tot)

    obs_pf5 = pf5_score(para_streams)
    rng = random.Random(11)
    n_pf5 = []
    for _ in range(30):
        sh = []
        for st in para_streams:
            s2 = list(st); rng.shuffle(s2); sh.append(s2)
        n_pf5.append(pf5_score(sh))
    pf5_ex = obs_pf5 - float(np.mean(n_pf5))
    pf5_p = sum(1 for v in n_pf5 if v >= obs_pf5)

    # 2. ODD->EVEN PPMI-SVD (M56)
    odd_lines = [ln for fol in folios if fol["idx"] % 2 == 1 for par in fol["paras"] for ln in par]
    even_lines = [ln for fol in folios if fol["idx"] % 2 == 0 for par in fol["paras"] for ln in par]
    owc = Counter(w for ln in odd_lines for w in ln)
    vocab = [w for w, _ in owc.most_common(400)]
    w2i = {w: i for i, w in enumerate(vocab)}
    V = len(vocab)
    M = np.zeros((V, V), dtype=np.float64)
    for ln in odd_lines:
        for a, b in zip(ln, ln[1:]):
            ia, ib = w2i.get(a), w2i.get(b)
            if ia is not None and ib is not None:
                M[ia, ib] += 1.0; M[ib, ia] += 1.0
    tot = M.sum() + 1e-9
    ppmi = np.maximum(0.0, np.log2((M * tot + 1e-9) / ((M.sum(axis=1, keepdims=True) + 1e-9) * (M.sum(axis=0, keepdims=True) + 1e-9))))
    u, s, _ = np.linalg.svd(ppmi, full_matrices=False)
    emb = u[:, :8] * np.sqrt(np.maximum(0.0, s[:8]))
    nrng = np.random.default_rng(22)
    K = min(16, max(2, V // 2))
    cent = emb[nrng.choice(V, K, replace=False)].copy()
    for _ in range(15):
        lab = ((emb[:, None, :] - cent[None, :, :]) ** 2).sum(axis=2).argmin(axis=1)
        for k in range(K):
            pts = emb[lab == k]
            if len(pts) > 0: cent[k] = pts.mean(axis=0)
    w2c = {w: int(lab[i]) for i, w in enumerate(vocab)}

    def cmi(triples):
        n = len(triples)
        if n < 20: return 0.0
        cxyz = Counter(triples)
        cxz = Counter((x, z) for x, _, z in triples)
        cyz = Counter((y, z) for _, y, z in triples)
        cz = Counter(z for _, _, z in triples)
        return 1000.0 * sum((c / n) * math.log2((c * cz[z]) / (cxz[(x, z)] * cyz[(y, z)])) for (x, y, z), c in cxyz.items())

    adj, sk1 = [], []
    for ln in even_lines:
        cs = [w2c.get(w, -1) for w in ln]
        for i in range(len(ln) - 1):
            if cs[i] >= 0 and cs[i + 1] >= 0: adj.append((cs[i], cs[i + 1], ln[i][-1]))
        for i in range(len(ln) - 2):
            if cs[i] >= 0 and cs[i + 2] >= 0: sk1.append((cs[i], cs[i + 2]))
    obs_adj, obs_sk1 = cmi(adj), mi_bits(sk1)
    by_z = defaultdict(list)
    for x, y, z in adj: by_z[z].append((x, y))
    prng = random.Random(23)
    n_adj, n_sk1 = [], []
    for _ in range(25):
        sh = []
        for z, xy in by_z.items():
            ys = [y for _, y in xy]; prng.shuffle(ys)
            for (x, _), y2 in zip(xy, ys): sh.append((x, y2, z))
        n_adj.append(cmi(sh))
    xs1, ys1 = [a for a, _ in sk1], [b for _, b in sk1]
    for _ in range(25):
        prng.shuffle(ys1); n_sk1.append(mi_bits(list(zip(xs1, ys1))))
    svd_adj = obs_adj - float(np.mean(n_adj))
    svd_sk1 = obs_sk1 - float(np.mean(n_sk1))
    svd_p = sum(1 for v in n_adj if v >= obs_adj)

    # 3 & 4. M49 dF5(0->1) vs (3->4) and MaxSamePhase
    clines = [[col_collapse(w) for w in ln] for fol in folios for par in fol["paras"] for ln in par if len(ln) >= 6]

    def pos_f5(i):
        pairs = [(ln[i], ln[i + 1]) for ln in clines]
        c = Counter(pairs)
        obs = 100.0 * sum(v for v in c.values() if v >= 2) / max(1, len(pairs))
        xs, ys = [a for a, _ in pairs], [b for _, b in pairs]
        r2 = random.Random(49 + i)
        ns = []
        for _ in range(10):
            r2.shuffle(ys); c2 = Counter(zip(xs, ys))
            ns.append(100.0 * sum(v for v in c2.values() if v >= 2) / max(1, len(pairs)))
        return obs - float(np.mean(ns))

    f01, f34 = pos_f5(0), pos_f5(3)
    best_sph = -999.0
    for P in range(2, 7):
        by_ph = defaultdict(list)
        for ln in clines:
            for i in range(1, len(ln) - 2): by_ph[i % P].append((ln[i], ln[i + 1]))
        all_p = [x for v in by_ph.values() for x in v]
        in_h = sum(k for v in by_ph.values() for k in Counter(v).values() if k >= 2)
        tot_p = max(1, len(all_p))
        r3 = random.Random(490 + P)
        sh = list(all_p); r3.shuffle(sh)
        off = sh_h = 0
        for v in by_ph.values():
            sub = sh[off:off + len(v)]; off += len(v)
            sh_h += sum(k for k in Counter(sub).values() if k >= 2)
        ex = 100.0 * (in_h - sh_h) / tot_p
        if ex > best_sph: best_sph = ex

    return {
        "len": mlen, "ttr1k": ttr1k, "hapax": hapax, "real_b": real_b,
        "ep": mi_bits(ep_p), "pe": mi_bits(pe_p),
        "aa": 100.0 * aa / max(1, pc), "aba": 100.0 * aba / max(1, tc),
        "pf5_ex": pf5_ex, "pf5_p": pf5_p,
        "svd_adj": svd_adj, "svd_sk1": svd_sk1, "svd_p": svd_p,
        "f01": f01, "f34": f34, "max_sph": best_sph,
    }


def eval_new_detectors(folios: list[dict], n_perm: int = 40, seed: int = 6811) -> dict:
    """
    3 NEW specialized detectors targeting two-speed Zipf-slicing autokey:
      D1 (WIN12_SLOW_BLOCK): Excess [COL] match rate inside 12-word windows (where s_slow
         is nearly constant!) vs within-paragraph shuffle (distinguishes slow-disk bands!).
      D2 (LOGFREQ_LAG1_2): Lag+1 and Lag+2 Pearson correlation of word log-frequency
         (residualized on last_char seam!) — catches Latin V-C digram rank alternation!
      D3 (LOCAL_RANK_BIGRAM_MI): MI(freq_tier(w_t); freq_tier(w_{t+1}) | last_char(w_t))
         where freq_tier in {0..4} (5 quintiles of global word frequency) vs 40x within-seam shuffle!
         Why D3 is a killer: even when 2-speed rotation scrambles WHICH word appears inside a
         tier, Latin's frequent/rare digram transitions STILL couple freq_tier(w_t) -> freq_tier(w_{t+1}),
         whereas M68_NULL_0PT (i.i.d.) has ZERO tier-to-tier coupling!
    """
    all_w = [w for fol in folios for par in fol["paras"] for ln in par for w in ln]
    wc = Counter(all_w)
    # Assign 5 equal-token frequency tiers (quintiles 0..4)
    ranked_w = sorted(wc.keys(), key=lambda x: -wc[x])
    tot_tok = len(all_w)
    w_tier = {}
    acc = 0
    for w in ranked_w:
        w_tier[w] = min(4, int(5 * acc / max(1, tot_tok)))
        acc += wc[w]
    w_logf = {w: math.log(c) for w, c in wc.items()}

    # D1: 12-word window [COL] match excess over within-paragraph shuffle
    para_cols = [[col_collapse(w) for ln in par for w in ln] for fol in folios for par in fol["paras"]]
    para_cols = [p for p in para_cols if len(p) >= 16]

    def win12_rate(plist):
        hits = tot = 0
        for st in plist:
            n = len(st)
            for i in range(n):
                a = st[i]
                hi = min(n, i + 12)
                for j in range(i + 2, hi):  # skip lag+1 (seam)
                    tot += 1
                    if a == st[j]:
                        hits += 1
        return 100.0 * hits / max(1, tot)

    d1_obs = win12_rate(para_cols)
    rng = random.Random(seed)
    d1_null = []
    for _ in range(25):
        sh = []
        for st in para_cols:
            s2 = list(st); rng.shuffle(s2); sh.append(s2)
        d1_null.append(win12_rate(sh))
    d1_ex = d1_obs - float(np.mean(d1_null))
    d1_p = sum(1 for v in d1_null if v >= d1_obs)

    # D2: Lag+1 and Lag+2 correlation of log-frequency (residualized on prev last_char)
    by_lc = defaultdict(list)
    pairs_l1, pairs_l2 = [], []
    for fol in folios:
        for par in fol["paras"]:
            for ln in par:
                for i in range(len(ln) - 1):
                    lc = ln[i][-1]
                    by_lc[lc].append(w_logf[ln[i + 1]])
                    pairs_l1.append((w_logf[ln[i]], w_logf[ln[i + 1]], lc))
                for i in range(len(ln) - 2):
                    pairs_l2.append((w_logf[ln[i]], w_logf[ln[i + 2]]))
    lc_mean = {k: float(np.mean(v)) for k, v in by_lc.items()}
    x1 = np.array([a for a, _, _ in pairs_l1])
    y1 = np.array([b - lc_mean[lc] for _, b, lc in pairs_l1])
    r_l1 = float(np.corrcoef(x1, y1)[0, 1]) if len(x1) > 10 else 0.0
    x2 = np.array([a for a, _ in pairs_l2])
    y2 = np.array([b for _, b in pairs_l2])
    r_l2 = float(np.corrcoef(x2, y2)[0, 1]) if len(x2) > 10 else 0.0

    # D3: Conditional MI(tier_t; tier_{t+1} | last_char_t) AND Skip-1 MI(tier_t; tier_{t+2})
    triples = []
    sk1_t = []
    for fol in folios:
        for par in fol["paras"]:
            for ln in par:
                for i in range(len(ln) - 1):
                    triples.append((w_tier[ln[i]], w_tier[ln[i + 1]], ln[i][-1]))
                for i in range(len(ln) - 2):
                    sk1_t.append((w_tier[ln[i]], w_tier[ln[i + 2]]))

    def cmi(tr):
        n = len(tr)
        if n < 20: return 0.0
        cxyz = Counter(tr)
        cxz = Counter((x, z) for x, _, z in tr)
        cyz = Counter((y, z) for _, y, z in tr)
        cz = Counter(z for _, _, z in tr)
        return 1000.0 * sum((c / n) * math.log2((c * cz[z]) / (cxz[(x, z)] * cyz[(y, z)])) for (x, y, z), c in cxyz.items())

    d3_obs = cmi(triples)
    d3_sk_obs = mi_bits(sk1_t)
    by_z = defaultdict(list)
    for x, y, z in triples: by_z[z].append((x, y))
    d3_null, d3_sk_null = [], []
    for _ in range(n_perm):
        sh = []
        for z, xy in by_z.items():
            ys = [y for _, y in xy]; rng.shuffle(ys)
            for (x, _), y2 in zip(xy, ys): sh.append((x, y2, z))
        d3_null.append(cmi(sh))
    xs, ys = [a for a, _ in sk1_t], [b for _, b in sk1_t]
    for _ in range(n_perm):
        rng.shuffle(ys); d3_sk_null.append(mi_bits(list(zip(xs, ys))))

    return {
        "d1_ex": d1_ex, "d1_p": d1_p,
        "r_l1": r_l1, "r_l2": r_l2,
        "d3_ex": d3_obs - float(np.mean(d3_null)), "d3_p": sum(1 for v in d3_null if v >= d3_obs),
        "d3_sk_ex": d3_sk_obs - float(np.mean(d3_sk_null)), "d3_sk_p": sum(1 for v in d3_sk_null if v >= d3_sk_obs),
    }


def main():
    print("=== M68 (F1+F2): Zipf-Realistic Two-Speed Slicing Autokey & Tier-Coupling Detector ===")
    b_zl = load_b_structure("zl")
    b_it = load_b_structure("it")
    real_b_vocab = {w for fol in b_zl for par in fol["paras"] for ln in par for w in ln}
    odd_zl = [fol for fol in b_zl if fol["idx"] % 2 == 1]

    pt_latin = load_latin_stream(90000)
    # Build canonical Zipf rank of Latin 2-grams (0..288)
    dg_cnt = Counter((pt_latin[i], pt_latin[i + 1]) for i in range(0, len(pt_latin) - 1, 2))
    all_pairs = [(a, b) for a in range(17) for b in range(17)]
    all_pairs.sort(key=lambda p: (-dg_cnt[p], p))
    latin_digram_ranks = {p: i for i, p in enumerate(all_pairs)}

    # Build matched i.i.d. 0-plaintext stream (exact same 1-gram char distribution as Latin, ZERO bigram memory!)
    rng_iid = random.Random(6899)
    pt_iid = [rng_iid.choice(pt_latin) for _ in range(len(pt_latin))]

    seam_ranked, e_cls_fn = build_zipf_odd_tables(odd_zl)

    configs = [
        ("M68_NULL_0PT_IID", "2CH_VAR_START", pt_iid, 6801),
        ("M68_A_ZIPF_2CH_VAR", "2CH_VAR_START", pt_latin, 6801),
        ("M68_B_ZIPF_2CH_CONT", "2CH_NO_LINE_RESET", pt_latin, 6802),
        ("M68_C_ZIPF_1CH_4Q", "1CH_4Q_AUTO", pt_latin, 6803),
    ]

    corpora = []
    for name, mode, stream, sd in configs:
        w = M68ZipfTwoSpeedSliceWheel(seam_ranked, e_cls_fn, latin_digram_ranks, mode, seed=sd)
        syn_f, ok, tot = w.write_and_verify_codex(b_zl, stream)
        assert ok == tot and tot > 0
        print(f"  RT 100% PASS: {name:<20s} ({ok}/{tot} words decoded identically)")
        corpora.append((name, syn_f))
    corpora.append(("CURRIER_B_ZL", b_zl))
    corpora.append(("CURRIER_B_IT", b_it))

    print("\n--- TABLE 1: Surface & All 4 Old Cipher Killers at Realistic TTR1k ~ 0.50 ---")
    print(f"{'Corpus':<20s} | {'TTR1k':>5s} {'Hap%':>5s} {'RealB':>5s} {'E->P':>5s} {'AA/ABA':>9s} | {'ParaF5(p/30)':<15s} | {'SVD|sm(p/25)':<14s} {'sk1':>6s} | {'dF5(01/34)':<12s} {'MaxPh':>6s}")
    for name, fols in corpora:
        r = eval_old_killers(fols, real_b_vocab)
        print(
            f"{name:<20s} | {r['ttr1k']:5.3f} {r['hapax']:5.1f} {r['real_b']:5.1f} {r['ep']:5.1f} {r['aa']:4.2f}/{r['aba']:4.2f} | "
            f"{r['pf5_ex']:+5.2f} ({r['pf5_p']:2d}/30)  | "
            f"{r['svd_adj']:+5.1f} ({r['svd_p']:2d}/25) {r['svd_sk1']:+6.1f} | "
            f"{r['f01']:+5.1f}/{r['f34']:+5.1f} {r['max_sph']:+6.2f}"
        )

    print("\n--- TABLE 2: 3 NEW Specialized Two-Speed Detectors (Calibrated vs M68_NULL_0PT_IID) ---")
    print(f"{'Corpus':<20s} | {'D1 Win12 [COL] (p/25)':<22s} | {'D2 r_lag1':>9s} {'r_lag2':>8s} | {'D3 TierMI|sm (p/40)':<20s} | {'D3 TierSkip1 (p/40)'}")
    for name, fols in corpora:
        d = eval_new_detectors(fols, n_perm=40)
        print(
            f"{name:<20s} | {d['d1_ex']:+6.2f}pp (p={d['d1_p']:2d}/25)    | "
            f"{d['r_l1']:+9.4f} {d['r_l2']:+8.4f} | "
            f"{d['d3_ex']:+6.2f} mbit (p={d['d3_p']:2d}/40) | "
            f"{d['d3_sk_ex']:+6.2f} mbit (p={d['d3_sk_p']:2d}/40)"
        )


if __name__ == "__main__":
    main()
