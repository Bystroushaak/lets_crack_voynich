#!/usr/bin/env python3
"""
M67 (Families F1 + F2): 100%-RT Two-Speed Rotating Slicing Wheel (1-4 char slices)
over Medieval Latin vs ALL Previous Cipher Killers (ParaF5_rare, ODD->EVEN PPMI-SVD,
SamePhase P=2..6, Line-Start Lock dF5(0->1)) & Hard Currier B Fingerprints (ZL + IT).

Tests 4 concrete 100%-RT two-speed slicing cipher variants on the exact 83-folio /
488-paragraph / 2,400+ line geometry of Currier B:
  M67_A: F57V_LITERAL_2SPEED_1CH  — literal f57v rings (R1/R3/R4) with 1-4 char L/M/R slicing;
                                    s_fast (+1/w, line reset), s_slow (+1 on R2 unwritten {4,9,12,13,16}, para carry)
  M67_B: B_SLICE_ROW_PARA_1CH     — ODD-learned 3x17 mother-word rings (1-4 char slices) + E->P seam;
                                    s_fast (+1/w, line reset), s_slow (+1 on unwritten/gallows, para carry)
  M67_C: B_SLICE_AUTOKEY_FOL_1CH  — same 3x17 mother-word rings, 1 char/word,
                                    s_fast = (s_fast + c + 1)%17 (line reset),
                                    s_slow = (s_slow + 1)%17 on R2 unwritten (CONTINUOUS across folio!)
  M67_D: B_SLICE_AUTOKEY_FOL_2CH  — same 3x17 mother-word rings, 2 chars/word (c1 on s_slow, c2 on s_fast),
                                    s_fast autokey (line reset), s_slow continuous across folio!

Key question: Does a genuine 15th-c. two-speed rotating slicing cipher over medieval
Latin ESCAPE all previous cipher killers (ParaF5_rare, PPMI-SVD, SamePhase, dF5 0->1),
or does it leave a detectable signature we can immediately test on Currier B?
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
from box.sources import slot_cut

PERIOD_DIR = REPO / "data" / "period"
FOLD17_MAP = {
    "a": 0, "b": 1, "c": 2, "q": 2, "k": 2, "d": 3, "e": 4, "f": 5, "v": 16,
    "g": 6, "h": 6, "i": 7, "j": 7, "y": 7, "l": 8, "m": 9, "n": 10,
    "o": 11, "p": 12, "r": 13, "s": 14, "x": 14, "z": 14, "t": 15, "u": 16, "w": 16,
}
R2_UNWRITTEN_POS = frozenset({4, 9, 12, 13, 16})  # v, @169;v, @170;, @171;, @172;


# ---------------------------------------------------------------------------
# Data Loading
# ---------------------------------------------------------------------------

def load_latin_stream(n_chars: int = 80000) -> list[int]:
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
    """Return list of folios: [{folio, idx, paras: [list[list[str]]]}]."""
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
# Mother-Ring Slicing Tables (Literal f57v & ODD-Learned Currier B 3x17)
# ---------------------------------------------------------------------------

def build_f57v_slice_pools() -> tuple[list[str], list[str], list[str]]:
    """
    Build 3 pools of 1-4 char slices strictly extracted from literal f57v R1, R3, R4:
      - L_pool (from R1 left 1-3 chars)
      - M_pool (from R3/R1 core 1-4 chars)
      - R_pool (from R4/R3 right 1-4 chars)
    """
    with open(os.path.join(ROOT, "data", "f57v_wheel.json")) as f:
        w = json.load(f)

    def clean_ring_words(r_id: str) -> list[str]:
        return [it["text"] for it in w["rings"][r_id] if "@" not in it["text"] and "v" not in it["text"] and it["text"].isalpha()]

    r1 = clean_ring_words("1")
    r3 = clean_ring_words("3")
    r4 = clean_ring_words("4")

    # Left slices (1-3 ch) from R1 (plus empty prefix)
    l_set = [""]
    for wd in r1:
        for k in (1, 2, 3):
            if k <= len(wd) and wd[:k] not in l_set:
                l_set.append(wd[:k])
    # Core slices (1-4 ch) from R3 + R1 words
    m_set = []
    for wd in r3 + r1:
        if len(wd) >= 2:
            for k in (2, 3, 1, 4):
                if k <= len(wd):
                    sl = wd[:k]
                    if sl not in m_set:
                        m_set.append(sl)
    # Right slices (1-4 ch) from R4 + R3 words
    r_set = []
    for wd in r4 + r3:
        for k in (2, 3, 1, 4):
            if k <= len(wd):
                sl = wd[-k:]
                if sl not in r_set:
                    r_set.append(sl)
    return l_set[:34], m_set[:68], r_set[:34]


def build_b_mother_slice_pools(odd_folios: list[dict]) -> tuple[list[str], list[str], list[str], dict[str, list[str]]]:
    """
    Learn a compact 51-word 'mother ring' from ODD Currier B folios and extract
    canonical 1-4 char left (P), middle (M), and right (E) slices + E->P seam biases.
    """
    p_cnt, m_cnt, e_cnt = Counter(), Counter(), Counter()
    ep_cnt = defaultdict(Counter)
    for fol in odd_folios:
        for par in fol["paras"]:
            for ln in par:
                pme = [pme_split(w) for w in ln]
                for i, (p, m, e) in enumerate(pme):
                    if len(p) <= 3: p_cnt[p] += 1
                    if 1 <= len(m) <= 4: m_cnt[m] += 1
                    if 1 <= len(e) <= 4: e_cnt[e] += 1
                    if i > 0 and len(p) <= 3:
                        ep_cnt[pme[i - 1][2]][p] += 1

    # Top 17 P-slices, top 68 M-slices (4 quadrants x 17), top 34 E-slices (2 x 17)
    p_pool = [k for k, _ in p_cnt.most_common(17)]
    m_pool = [k for k, _ in m_cnt.most_common(68)]
    e_pool = [k for k, _ in e_cnt.most_common(34)]
    # Ensure exact sizes
    while len(p_pool) < 17: p_pool.append(p_pool[0])
    while len(m_pool) < 68: m_pool.append(m_pool[len(m_pool) % max(1, len(m_pool))])
    while len(e_pool) < 34: e_pool.append(e_pool[len(e_pool) % max(1, len(e_pool))])

    # Build top seam prefixes per previous ending E
    seam_pref = {}
    for e_prev in e_pool + [""]:
        c = ep_cnt.get(e_prev)
        if c:
            seam_pref[e_prev] = [k for k, _ in c.most_common(4)]
        else:
            seam_pref[e_prev] = p_pool[:4]
    return p_pool, m_pool, e_pool, seam_pref


# ---------------------------------------------------------------------------
# 100%-RT Two-Speed Rotating Slicing Wheel (M67TwoSpeedSliceWheel)
# ---------------------------------------------------------------------------

class M67TwoSpeedSliceWheel:
    """
    Strictly reversible 100%-RT two-speed rotating slicing wheel over 17-letter folded Latin.

    State = (s_fast in 0..16, s_slow in 0..16, prev_e):
      - 1-char mode (M67_A/B/C): encodes 1 plaintext char c in 0..16 per word.
        Position on M-ring = (c + s_slow) % 17 (with quadrant q = (s_fast + s_slow) % 4).
        Position on E-ring = (c * 3 + s_fast) % 17 (with half h = s_slow % 2).
        Prefix P-slice chosen by seam(prev_e) + fast state (so E->P seam is genuine!).
        Because all 17 candidates for c in 0..16 are distinct at any (s_fast, s_slow, prev_e),
        the reader uniquely recovers c in O(17) lookups with 100% round-trip!
      - 2-char mode (M67_D): encodes 2 plaintext chars (c1, c2) per word:
        c1 selects M-slice on (c1 + s_slow) % 17 + quadrant (s_fast % 4),
        c2 selects E-slice on (c2 + s_fast) % 17 + half (s_slow % 2),
        and if any collision occurs among the 289 pairs, appends a 1-char deterministic
        disambiguator slice from R4 so read_word is 100% bijective!
    """

    def __init__(
        self,
        p_pool: list[str],
        m_pool: list[str],
        e_pool: list[str],
        seam_pref: dict[str, list[str]],
        mode: str,
        seed: int = 6701,
    ):
        self.p_pool = p_pool
        self.m_pool = m_pool
        self.e_pool = e_pool
        self.seam_pref = seam_pref
        self.mode = mode  # 'A_F57V', 'B_ROW_PARA', 'C_AUTO_FOL_1CH', 'D_AUTO_FOL_2CH'
        rng = random.Random(seed)
        # Fixed 17-letter ring permutations (unknown wheel configuration)
        self.perm_m = list(range(len(m_pool)))
        self.perm_e = list(range(len(e_pool)))
        rng.shuffle(self.perm_m)
        rng.shuffle(self.perm_e)
        # Disambiguator tags for rare 2-char slice-concatenation collisions (guaranteed bijection)
        self.disamb = ["", "y", "l", "r", "n", "s", "d", "o", "a"]

    def _cand_1ch(self, c: int, s_fast: int, s_slow: int, prev_e: str) -> str:
        # Seam-guided prefix slice (1-3 chars from left of ring)
        sp = self.seam_pref.get(prev_e, self.p_pool[:4])
        # Choose among top seam prefixes using (c + s_fast) so E->P seam is strong & realistic
        p_idx = 0 if ((c + s_fast) % 5 < 3) else ((c + s_fast) % len(sp))
        p_sl = sp[p_idx]
        # Core slice from slow disk + quadrant
        q = (s_fast + s_slow) % 4
        m_slot = (q * 17 + ((c + s_slow) % 17)) % len(self.m_pool)
        m_sl = self.m_pool[self.perm_m[m_slot]]
        # Ending slice from fast disk + slow half
        h = (s_slow // 2) % 2
        e_slot = (h * 17 + ((c * 5 + s_fast) % 17)) % len(self.e_pool)
        e_sl = self.e_pool[self.perm_e[e_slot]]
        return p_sl + m_sl + e_sl

    def _build_table_1ch(self, s_fast: int, s_slow: int, prev_e: str) -> tuple[list[str], dict[str, int]]:
        """Deterministic collision-free 17-entry table at current (s_fast, s_slow, prev_e)."""
        enc = []
        dec = {}
        for c in range(17):
            base = self._cand_1ch(c, s_fast, s_slow, prev_e)
            w = base
            k = 0
            while w in dec:
                k += 1
                tag = self.disamb[k % len(self.disamb)] * (1 + k // len(self.disamb))
                w = base + tag
            enc.append(w)
            dec[w] = c
        return enc, dec

    def _build_table_2ch(self, s_fast: int, s_slow: int, prev_e: str) -> tuple[dict[tuple[int, int], str], dict[str, tuple[int, int]]]:
        """Deterministic collision-free 17x17=289-entry table at current (s_fast, s_slow, prev_e)."""
        sp = self.seam_pref.get(prev_e, self.p_pool[:4])
        enc = {}
        dec = {}
        for c1 in range(17):
            q = (s_fast + c1 // 4) % 4
            m_slot = (q * 17 + ((c1 + s_slow) % 17)) % len(self.m_pool)
            m_sl = self.m_pool[self.perm_m[m_slot]]
            for c2 in range(17):
                p_idx = 0 if ((c1 + c2 + s_fast) % 5 < 3) else ((c1 + c2 + s_fast) % len(sp))
                p_sl = sp[p_idx]
                h = (s_slow + c2 // 9) % 2
                e_slot = (h * 17 + ((c2 + s_fast) % 17)) % len(self.e_pool)
                e_sl = self.e_pool[self.perm_e[e_slot]]
                base = p_sl + m_sl + e_sl
                w = base
                k = 0
                while w in dec:
                    k += 1
                    tag = self.disamb[k % len(self.disamb)] * (1 + k // len(self.disamb))
                    w = base + tag
                enc[(c1, c2)] = w
                dec[w] = (c1, c2)
        return enc, dec

    def _step_state(self, s_fast: int, s_slow: int, pt_unit, w_out: str) -> tuple[int, int]:
        if self.mode in ("A_F57V", "B_ROW_PARA"):
            s_fast = (s_fast + 1) % 17
            # Slow disk steps when fast hits R2 unwritten position OR word has gallows
            if (s_fast in R2_UNWRITTEN_POS) or ("k" in w_out) or ("t" in w_out):
                s_slow = (s_slow + 1) % 17
        elif self.mode == "C_AUTO_FOL_1CH":
            c = pt_unit
            s_fast = (s_fast + c + 1) % 17
            if s_fast in R2_UNWRITTEN_POS:
                s_slow = (s_slow + 1) % 17
        elif self.mode == "D_AUTO_FOL_2CH":
            c1, c2 = pt_unit
            s_fast = (s_fast + c2 + 1) % 17
            if (s_fast in R2_UNWRITTEN_POS) or (c1 in R2_UNWRITTEN_POS):
                s_slow = (s_slow + 1) % 17
        return s_fast, s_slow

    def write_and_verify_codex(self, template_folios: list[dict], pt_stream: list[int]) -> tuple[list[dict], int, int]:
        """Encode Latin stream across exact Currier B folio/para/line geometry & assert 100% RT."""
        pos = 0
        out_folios = []
        rt_ok = rt_tot = 0
        is_2ch = (self.mode == "D_AUTO_FOL_2CH")
        para_reset = self.mode in ("A_F57V", "B_ROW_PARA")

        for f_idx, fol in enumerate(template_folios):
            # Initial folio state (could be fixed 0,0 or folio-keyed)
            s_slow_init = (f_idx * 3) % 17 if not para_reset else 0
            s_slow = s_slow_init
            syn_paras = []
            pt_folio_ref = []  # store plaintext per para/line to verify exact full-folio readback!

            for p_idx, par in enumerate(fol["paras"]):
                if para_reset:
                    s_slow = 0
                syn_lines = []
                pt_par_ref = []
                for ln in par:
                    s_fast = 0  # fast disk resets at every line break!
                    prev_e = ""
                    syn_ln = []
                    pt_ln = []
                    for _ in ln:
                        if is_2ch:
                            unit = (pt_stream[pos % len(pt_stream)], pt_stream[(pos + 1) % len(pt_stream)])
                            pos += 2
                            enc, _ = self._build_table_2ch(s_fast, s_slow, prev_e)
                            w = enc[unit]
                        else:
                            unit = pt_stream[pos % len(pt_stream)]
                            pos += 1
                            enc, _ = self._build_table_1ch(s_fast, s_slow, prev_e)
                            w = enc[unit]
                        syn_ln.append(w)
                        pt_ln.append(unit)
                        prev_e = pme_split(w)[2]
                        s_fast, s_slow = self._step_state(s_fast, s_slow, unit, w)
                    syn_lines.append(syn_ln)
                    pt_par_ref.append(pt_ln)
                syn_paras.append(syn_lines)
                pt_folio_ref.append(pt_par_ref)

            # FULL INDEPENDENT READBACK (decoder starts only from initial folio state & ciphertext!)
            s_slow_r = s_slow_init
            for p_idx, syn_lines in enumerate(syn_paras):
                if para_reset:
                    s_slow_r = 0
                for l_idx, syn_ln in enumerate(syn_lines):
                    s_fast_r = 0
                    prev_e_r = ""
                    for w_idx, w in enumerate(syn_ln):
                        if is_2ch:
                            _, dec = self._build_table_2ch(s_fast_r, s_slow_r, prev_e_r)
                            u_rec = dec[w]
                        else:
                            _, dec = self._build_table_1ch(s_fast_r, s_slow_r, prev_e_r)
                            u_rec = dec[w]
                        assert u_rec == pt_folio_ref[p_idx][l_idx][w_idx], "Round-trip decode mismatch!"
                        rt_ok += 1
                        rt_tot += 1
                        prev_e_r = pme_split(w)[2]
                        s_fast_r, s_slow_r = self._step_state(s_fast_r, s_slow_r, u_rec, w)

            out_folios.append({"folio": fol["folio"], "idx": fol["idx"], "paras": syn_paras})
        return out_folios, rt_ok, rt_tot


# ---------------------------------------------------------------------------
# Comprehensive Cipher-Killer + Hard-Fingerprint Evaluator
# ---------------------------------------------------------------------------

def mi_bits(pairs: list[tuple]) -> float:
    n = len(pairs)
    if n == 0:
        return 0.0
    cxy = Counter(pairs)
    cx = Counter(x for x, _ in pairs)
    cy = Counter(y for _, y in pairs)
    mi = 0.0
    for (x, y), c in cxy.items():
        mi += (c / n) * math.log2((c * n) / (cx[x] * cy[y]))
    return mi * 1000.0


def eval_para_f5_rare(folios: list[dict], n_perm: int = 30, seed: int = 11) -> tuple[float, int]:
    """M46/M38 killer: within-paragraph distinct (A!=B) rare (>top15) [COL] bigram repeat excess vs within-folio shuffle."""
    all_col = Counter()
    para_streams = []
    for fol in folios:
        for par in fol["paras"]:
            st = [col_collapse(w) for ln in par for w in ln]
            all_col.update(st)
            if len(st) >= 8:
                para_streams.append((fol["folio"], st))
    top15 = {k for k, _ in all_col.most_common(15)}

    def score(p_list):
        rep = tot = 0
        for _, st in p_list:
            bgs = [(a, b) for a, b in zip(st, st[1:]) if a != b and a not in top15 and b not in top15]
            if not bgs:
                continue
            c = Counter(bgs)
            tot += len(bgs)
            rep += sum(v for v in c.values() if v >= 2)
        return 100.0 * rep / max(1, tot)

    obs = score(para_streams)
    rng = random.Random(seed)
    nulls = []
    for _ in range(n_perm):
        sh = []
        for f, st in para_streams:
            s2 = list(st)
            rng.shuffle(s2)
            sh.append((f, s2))
        nulls.append(score(sh))
    mu = float(np.mean(nulls))
    return obs - mu, sum(1 for v in nulls if v >= obs)


def eval_ppmi_svd(folios: list[dict], n_perm: int = 25, seed: int = 22) -> tuple[float, float, int]:
    """
    M56 Naibbe/Homophonic killer: ODD->EVEN blind PPMI-SVD word clustering (16 clusters),
    measuring MI(C_t; C_{t+1} | seam_t) excess over within-folio shuffle AND skip-1 MI(C_t; C_{t+2}).
    """
    odd_lines = [ln for fol in folios if fol["idx"] % 2 == 1 for par in fol["paras"] for ln in par]
    even_lines = [(fol["folio"], ln) for fol in folios if fol["idx"] % 2 == 0 for par in fol["paras"] for ln in par]

    # Top 400 frequent words on ODD
    wc = Counter(w for ln in odd_lines for w in ln)
    vocab = [w for w, _ in wc.most_common(400)]
    w2i = {w: i for i, w in enumerate(vocab)}
    V = len(vocab)
    if V < 20:
        return 0.0, 0.0, n_perm

    # Co-occurrence matrix on ODD (window ±1)
    M = np.zeros((V, V), dtype=np.float64)
    for ln in odd_lines:
        for a, b in zip(ln, ln[1:]):
            ia, ib = w2i.get(a), w2i.get(b)
            if ia is not None and ib is not None:
                M[ia, ib] += 1.0
                M[ib, ia] += 1.0
    tot = M.sum()
    if tot < 10:
        return 0.0, 0.0, n_perm
    row_s = M.sum(axis=1, keepdims=True) + 1e-9
    col_s = M.sum(axis=0, keepdims=True) + 1e-9
    ppmi = np.maximum(0.0, np.log2((M * tot + 1e-9) / (row_s * col_s)))
    u, s, _ = np.linalg.svd(ppmi, full_matrices=False)
    emb = u[:, :8] * np.sqrt(np.maximum(0.0, s[:8]))
    # Deterministic k-means (16 clusters) on emb
    rng = np.random.default_rng(seed)
    K = min(16, V // 2)
    cent = emb[rng.choice(V, K, replace=False)].copy()
    for _ in range(15):
        d2 = ((emb[:, None, :] - cent[None, :, :]) ** 2).sum(axis=2)
        lab = d2.argmin(axis=1)
        for k in range(K):
            pts = emb[lab == k]
            if len(pts) > 0:
                cent[k] = pts.mean(axis=0)
    w2c = {w: int(lab[i]) for i, w in enumerate(vocab)}

    # Evaluate on EVEN lines: MI(C_t; C_{t+1} | last_char_t) & skip-1 MI(C_t; C_{t+2})
    def cond_mi(triples):
        n = len(triples)
        if n < 20:
            return 0.0
        cxyz = Counter(triples)
        cxz = Counter((x, z) for x, _, z in triples)
        cyz = Counter((y, z) for _, y, z in triples)
        cz = Counter(z for _, _, z in triples)
        return 1000.0 * sum((c / n) * math.log2((c * cz[z]) / (cxz[(x, z)] * cyz[(y, z)])) for (x, y, z), c in cxyz.items())

    adj = []
    sk1 = []
    for f, ln in even_lines:
        cs = [w2c.get(w, -1) for w in ln]
        for i in range(len(ln) - 1):
            if cs[i] >= 0 and cs[i + 1] >= 0:
                adj.append((cs[i], cs[i + 1], ln[i][-1]))
        for i in range(len(ln) - 2):
            if cs[i] >= 0 and cs[i + 2] >= 0:
                sk1.append((cs[i], cs[i + 2]))

    obs_adj = cond_mi(adj)
    obs_sk1 = mi_bits(sk1)

    # Shuffle null within last_char z (preserves seam!)
    prng = random.Random(seed + 1)
    by_z = defaultdict(list)
    for x, y, z in adj:
        by_z[z].append((x, y))
    null_adj = []
    for _ in range(n_perm):
        sh = []
        for z, xy in by_z.items():
            ys = [y for _, y in xy]
            prng.shuffle(ys)
            for (x, _), y2 in zip(xy, ys):
                sh.append((x, y2, z))
        null_adj.append(cond_mi(sh))

    null_sk1 = []
    xs1 = [a for a, _ in sk1]
    ys1 = [b for _, b in sk1]
    for _ in range(n_perm):
        prng.shuffle(ys1)
        null_sk1.append(mi_bits(list(zip(xs1, ys1))))

    ex_adj = obs_adj - float(np.mean(null_adj))
    ex_sk1 = obs_sk1 - float(np.mean(null_sk1))
    p_adj = sum(1 for v in null_adj if v >= obs_adj)
    return ex_adj, ex_sk1, p_adj


def eval_m49_checks(folios: list[dict]) -> tuple[float, float, float, int]:
    """
    M49 killers:
      - Line-start lock: dF5(0->1) minus dF5(3->4) in pp on [COL]
      - Max SamePhasePair(P=2..6) excess on pure interiors w1..w_{-2}
    """
    lines = [[col_collapse(w) for w in ln] for fol in folios for par in fol["paras"] for ln in par if len(ln) >= 6]

    def pos_f5(i: int) -> float:
        pairs = [(ln[i], ln[i + 1]) for ln in lines]
        c = Counter(pairs)
        obs = 100.0 * sum(v for v in c.values() if v >= 2) / max(1, len(pairs))
        xs = [a for a, _ in pairs]
        ys = [b for _, b in pairs]
        rng = random.Random(49 + i)
        ns = []
        for _ in range(10):
            rng.shuffle(ys)
            c2 = Counter(zip(xs, ys))
            ns.append(100.0 * sum(v for v in c2.values() if v >= 2) / max(1, len(pairs)))
        return obs - float(np.mean(ns))

    f5_01 = pos_f5(0)
    f5_34 = pos_f5(3)

    # Max SamePhasePair over P = 2..6 on interior w1..w_{-2}
    best_p = 2
    best_ex = -999.0
    for P in range(2, 7):
        by_ph = defaultdict(list)
        for ln in lines:
            for i in range(1, len(ln) - 2):
                by_ph[i % P].append((ln[i], ln[i + 1]))
        all_p = [x for v in by_ph.values() for x in v]
        # Repeat rate within same phase vs across all
        in_hits = in_tot = 0
        for v in by_ph.values():
            c = Counter(v)
            in_tot += len(v)
            in_hits += sum(k for k in c.values() if k >= 2)
        in_r = 100.0 * in_hits / max(1, in_tot)
        rng = random.Random(490 + P)
        # Random phase assignment null of same sizes
        sh = list(all_p)
        rng.shuffle(sh)
        off = 0
        sh_hits = 0
        for v in by_ph.values():
            sub = sh[off:off + len(v)]
            off += len(v)
            c = Counter(sub)
            sh_hits += sum(k for k in c.values() if k >= 2)
        ex = in_r - 100.0 * sh_hits / max(1, in_tot)
        if ex > best_ex:
            best_ex = ex
            best_p = P

    return f5_01, f5_34, best_ex, best_p


def eval_basic_and_seam(folios: list[dict], real_b_vocab: set[str]) -> dict:
    words = [w for fol in folios for par in fol["paras"] for ln in par for w in ln]
    wc = Counter(words)
    mlen = float(np.mean([len(w) for w in words]))
    hapax = 100.0 * sum(1 for c in wc.values() if c == 1) / max(1, len(wc))
    ttrs = [len(set(words[i:i + 1000])) / 1000.0 for i in range(0, len(words) - 1000, 1000)]
    ttr1k = float(np.mean(ttrs)) if ttrs else 0.0
    real_b = 100.0 * sum(1 for w in words if w in real_b_vocab) / max(1, len(words))

    ep_pairs, pe_pairs = [], []
    aa = aba = pc = tc = 0
    for fol in folios:
        for par in fol["paras"]:
            for ln in par:
                pme = [pme_split(w) for w in ln]
                for i in range(len(ln) - 1):
                    ep_pairs.append((pme[i][2], pme[i + 1][0]))
                    pe_pairs.append((pme[i][0], pme[i + 1][2]))
                    pc += 1
                    if ln[i] == ln[i + 1]:
                        aa += 1
                for i in range(len(ln) - 2):
                    tc += 1
                    if ln[i] == ln[i + 2] and ln[i] != ln[i + 1]:
                        aba += 1

    # Character conditional entropy h2
    bg = Counter()
    ug = Counter()
    for w in words:
        s = "^" + w + "$"
        for a, b in zip(s, s[1:]):
            bg[(a, b)] += 1
            ug[a] += 1
    tot_b = sum(bg.values())
    h2 = -sum((c / tot_b) * math.log2(c / ug[a]) for (a, _), c in bg.items())

    return {
        "len": mlen, "ttr1k": ttr1k, "hapax": hapax, "h2": h2, "real_b": real_b,
        "ep": mi_bits(ep_pairs), "pe": mi_bits(pe_pairs),
        "aa": 100.0 * aa / max(1, pc), "aba": 100.0 * aba / max(1, tc),
    }


def main():
    print("=== M67 (F1+F2): 100%-RT Two-Speed Rotating Slicing Wheel (1-4 char) vs Cipher Killers ===")
    b_zl = load_b_structure("zl")
    b_it = load_b_structure("it")
    real_b_vocab = {w for fol in b_zl for par in fol["paras"] for ln in par for w in ln}
    odd_zl = [fol for fol in b_zl if fol["idx"] % 2 == 1]

    pt_stream = load_latin_stream(90000)
    print(f"Loaded medieval Latin stream: {len(pt_stream)} folded17 chars (Egerton747 + Trotula + De Balneis)")

    # Build slice pools
    f57_p, f57_m, f57_e = build_f57v_slice_pools()
    f57_seam = {e: f57_p[:4] for e in f57_e + [""]}
    b_p, b_m, b_e, b_seam = build_b_mother_slice_pools(odd_zl)

    # Run all 4 100%-RT two-speed slicing wheels
    models = [
        ("M67_A_F57V_2SPD_1CH", M67TwoSpeedSliceWheel(f57_p, f57_m, f57_e, f57_seam, "A_F57V", seed=6701)),
        ("M67_B_BSLC_ROW_1CH", M67TwoSpeedSliceWheel(b_p, b_m, b_e, b_seam, "B_ROW_PARA", seed=6702)),
        ("M67_C_AUTO_FOL_1CH", M67TwoSpeedSliceWheel(b_p, b_m, b_e, b_seam, "C_AUTO_FOL_1CH", seed=6703)),
        ("M67_D_AUTO_FOL_2CH", M67TwoSpeedSliceWheel(b_p, b_m, b_e, b_seam, "D_AUTO_FOL_2CH", seed=6704)),
    ]

    corpora = []
    for name, wheel in models:
        syn_f, ok, tot = wheel.write_and_verify_codex(b_zl, pt_stream)
        assert ok == tot and tot > 0
        print(f"  RT 100% PASS: {name:<20s} ({ok}/{tot} words decoded identically)")
        corpora.append((name, syn_f))
    corpora.append(("CURRIER_B_ZL", b_zl))
    corpora.append(("CURRIER_B_IT", b_it))

    print("\n--- TABLE 1: Surface, Seam Asymmetry & Repetition ---")
    print(f"{'Corpus':<20s} | {'len':>4s} {'TTR1k':>5s} {'Hap%':>5s} {'h2':>4s} {'RealB':>5s} | {'E->P':>5s} {'P->E':>5s} | {'AA%':>4s} {'ABA%':>4s}")
    for name, fols in corpora:
        s = eval_basic_and_seam(fols, real_b_vocab)
        print(
            f"{name:<20s} | {s['len']:4.2f} {s['ttr1k']:5.3f} {s['hapax']:5.1f} {s['h2']:4.2f} {s['real_b']:5.1f} | "
            f"{s['ep']:5.1f} {s['pe']:5.1f} | {s['aa']:4.2f} {s['aba']:4.2f}"
        )

    print("\n--- TABLE 2: ALL 4 CIPHER KILLERS (ParaF5_rare, ODD->EVEN PPMI-SVD, LineStart Lock, SamePhase P=2..6) ---")
    print(f"{'Corpus':<20s} | {'ParaF5_rare (p/30)':<19s} | {'SVD|sm (p/25)':<16s} {'SVD_sk1':>8s} | {'dF5(0->1) vs (3->4)':<20s} | {'MaxSamePh (P)'}")
    for name, fols in corpora:
        pf5, p_pf5 = eval_para_f5_rare(fols, n_perm=30)
        svd_a, svd_s1, p_svd = eval_ppmi_svd(fols, n_perm=25)
        f01, f34, sph, bp = eval_m49_checks(fols)
        print(
            f"{name:<20s} | {pf5:+6.2f}pp (p={p_pf5:2d}/30)  | "
            f"{svd_a:+6.1f} (p={p_svd:2d}/25) {svd_s1:+8.1f} | "
            f"{f01:+6.2f} vs {f34:+6.2f}    | {sph:+6.2f}pp (P={bp})"
        )


if __name__ == "__main__":
    main()
