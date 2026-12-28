#!/usr/bin/env python3
"""
M139 (Follows M136 & M138): Blind Differential Whole-Word Breaker for Surviving Hidden-State 1-Letter Classes:
  Exploits exact state-elimination identities over disjoint word-group map `g: word -> 0..16`:
    (1) AUTOKEY_1L (`st_t = st_{t-1} + x_{t-1}`, `c_t = x_t + st_t` mod 17):
          Exact identity: `x_t = (g[w_t] - g[w_{t-1}]) mod 17`!
          Every consecutive pair (u, v) yields unigram `x_t`, every triple (u, v, z) yields bigram `(x_{t-1}, x_t)`!
    (2) TWOTAP_1L (`c_t = (c_{t-1} + c_{t-2} + x_t) mod 17`, 1-letter version of M136 `R17_2TAP_SEED`):
          Exact identity: `x_t = (g[w_t] - g[w_{t-1}] - g[w_{t-2}]) mod 17`!
          Every triple (u, v, z) yields unigram `x_t`, every 4-tuple (a, b, c, d) yields bigram `(x_{t-1}, x_t)`!

  Part 1 — 100% RT Calibration on `PLANT_AUTOKEY_1L` and `PLANT_TWOTAP_1L` under `probes.score()`.
  Part 2 — Live Blind Runs on Currier B (`ZL` + `IT` + 67 clean lines f66r/f85r1) across `LAT`, `ITA`, `GER`.
"""

from __future__ import annotations

import glob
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


def load_lang_17(lang: str, n_chars: int = 120000) -> tuple[list[int], np.ndarray, np.ndarray]:
    """Returns (ids_0_16, unigram_log2_17, bigram_log2_17x17) for LAT, ITA, or GER."""
    if lang == "LAT":
        raw = probes.load_latin_stream(n_chars=n_chars)
        top17 = [ch for ch, _ in Counter(raw).most_common(17)]
        mp = {ch: i for i, ch in enumerate(top17)}
        ids = [mp[ch] for ch in raw if ch in mp]
    else:
        pdir = str(harness.VOYNICH_ROOT / "data" / "period")
        pat = "italian_" if lang == "ITA" else "enhg_"
        files = sorted(f for f in glob.glob(os.path.join(pdir, "*.txt")) if os.path.basename(f).lower().startswith(pat))
        assert files, f"No {lang} corpus found in {pdir}"
        txt = ""
        for fp in files:
            with open(fp, encoding="utf-8", errors="ignore") as fh:
                txt += " " + fh.read().lower()
            if len(txt) > n_chars * 2:
                break
        chars = [ch for ch in re.sub(r"[^a-z]", "", txt)][:n_chars]
        top17 = [ch for ch, _ in Counter(chars).most_common(17)]
        mp = {ch: i for i, ch in enumerate(top17)}
        ids = [mp[ch] for ch in chars if ch in mp]

    uni = np.ones(17, dtype=float) * 0.5
    bg = np.ones((17, 17), dtype=float) * 0.5
    for a in ids[:60000]:
        uni[a] += 1.0
    for a, b in zip(ids[:60000], ids[1:60001]):
        bg[a, b] += 1.0
    uni /= uni.sum()
    bg /= bg.sum(axis=1, keepdims=True)
    return ids, np.log2(uni), np.log2(bg)


def e_cls(w: str) -> str:
    if w.endswith("y"):
        return "Y"
    if w.endswith(("n", "m")):
        return "N"
    if w.endswith(("l", "r")):
        return "LR"
    return "O"


# ---------------------------------------------------------------------------
# PART 1: 100% RT Plants (`PLANT_AUTOKEY_1L` and `PLANT_TWOTAP_1L`)
# ---------------------------------------------------------------------------

def build_plant_diff_1l(
    b_folios: list[dict],
    pt_ids: list[int],
    mode: str,
    seed: int = 13910,
) -> tuple[list[dict], dict[str, int]]:
    """
    100% RT seam-balanced whole-word 1-letter plants:
      - AUTOKEY_1L: c_t = (c_{t-1} + x_t) % 17 (exact equivalent of st_t=st_{t-1}+x_{t-1}, c_t=x_t+st_t)
      - TWOTAP_1L : c_t = (c_{t-1} + c_{t-2} + x_t) % 17
    Initial seeds per line are random (simulating per-line `SET` on w0/w1 without shared reset!).
    """
    rng = random.Random(seed)
    wc = Counter()
    wc_by_pe = defaultdict(Counter)
    for f in b_folios:
        for par in f["paras"]:
            for ln in par:
                pe = "O"
                for w in ln:
                    wc[w] += 1
                    wc_by_pe[pe][w] += 1
                    pe = e_cls(w)

    groups: list[list[str]] = [[] for _ in range(17)]
    g_mass = [0] * 17
    word_to_g: dict[str, int] = {}
    for w, cnt in wc.most_common():
        gi = min(range(17), key=lambda k: g_mass[k])
        groups[gi].append(w)
        g_mass[gi] += cnt
        word_to_g[w] = gi

    seam_cands = {}
    for pe in ("Y", "N", "LR", "O"):
        c_pe = wc_by_pe[pe]
        for gi in range(17):
            ws = groups[gi]
            wts = [c_pe[w] + 0.15 * wc[w] for w in ws]
            seam_cands[(pe, gi)] = (ws, wts)

    out_folios = []
    pt_idx = 0
    enc_pt = []
    line_seeds = []
    for f in b_folios:
        out_p = []
        for par in f["paras"]:
            out_l = []
            for ln in par:
                c_prev2 = rng.randrange(17)
                c_prev1 = rng.randrange(17)
                line_seeds.append((c_prev2, c_prev1))
                pe = "O"
                ws_ln = []
                for _ in ln:
                    x = pt_ids[pt_idx % len(pt_ids)]
                    pt_idx += 1
                    enc_pt.append(x)
                    if mode == "AUTOKEY_1L":
                        c = (c_prev1 + x) % 17
                    elif mode == "TWOTAP_1L":
                        c = (c_prev1 + c_prev2 + x) % 17
                    else:
                        raise ValueError(mode)
                    cands, wts = seam_cands[(pe, c)]
                    w = rng.choices(cands, weights=wts, k=1)[0]
                    ws_ln.append(w)
                    c_prev2, c_prev1 = c_prev1, c
                    pe = e_cls(w)
                out_l.append(ws_ln)
            out_p.append(out_l)
        out_folios.append({"folio": f["folio"], "paras": out_p})

    # Verify 100% RT decoding!
    dec = []
    si = 0
    for f in out_folios:
        for par in f["paras"]:
            for ln in par:
                c_prev2, c_prev1 = line_seeds[si]
                si += 1
                for w in ln:
                    c = word_to_g[w]
                    if mode == "AUTOKEY_1L":
                        x = (c - c_prev1) % 17
                    else:
                        x = (c - c_prev1 - c_prev2) % 17
                    dec.append(x)
                    c_prev2, c_prev1 = c_prev1, c
    assert dec == enc_pt, f"100% RT failed on {mode}!"
    return out_folios, word_to_g


# ---------------------------------------------------------------------------
# PART 2: Blind Differential Whole-Word Clustering Breaker under `probes.score()`
# ---------------------------------------------------------------------------

class DiffWholeWordBreakerModel:
    """
    Blind differential whole-word clustering breaker (`word -> 0..16`) for:
      - AUTOKEY_1L: x_t = (g[w_t] - g[w_{t-1}]) % 17  (uses pairs for unigram + triples for bigram)
      - TWOTAP_1L : x_t = (g[w_t] - g[w_{t-1}] - g[w_{t-2}]) % 17 (uses triples for unigram)
    Pays exact MDL `param_bits = K * log2(17) + 8` under `probes.score()`.
    """
    last_stats = (-4.087, 0.0, 0.0, {})

    def __init__(self, mode: str, uni_log2: np.ndarray, bg_log2: np.ndarray, top_k: int = 120, seed: int = 13950):
        self.mode = mode
        self.uni_log2 = uni_log2
        self.uni_prob = 2.0 ** uni_log2
        self.bg_log2 = bg_log2
        self.bg_prob = 2.0 ** bg_log2
        self.top_k = top_k
        self.seed = seed
        self.base = probes.BaselineRulerModel()
        self.g_map: dict[str, int] = {}
        self.p_w_given_g: dict[str, float] = {}
        self.topk_mass: float = 0.0
        self.alpha: float = 0.0
        self.val_gain: float = 0.0
        self.train_ll: float = -4.087
        self.param_bits: float = top_k * math.log2(17.0) + 8.0

    def _optimize_autokey(self, fdict, w2i: dict[str, int]) -> tuple[np.ndarray, float]:
        K = len(w2i)
        # Aggregate pairs (u, v) and triples (u, v, z)
        p_out = [Counter() for _ in range(K)]
        p_in = [Counter() for _ in range(K)]
        t_pos0 = [Counter() for _ in range(K)]  # (v, z) where u is pos 0
        t_pos1 = [Counter() for _ in range(K)]  # (u, z) where v is pos 1
        t_pos2 = [Counter() for _ in range(K)]  # (u, v) where z is pos 2
        n_pairs = 0
        for paras in fdict.values():
            for par in paras:
                for ln in par:
                    ids = [w2i.get(w, -1) for w in ln]
                    L = len(ids)
                    for i in range(L - 1):
                        u, v = ids[i], ids[i + 1]
                        if u >= 0 and v >= 0:
                            p_out[u][v] += 1
                            p_in[v][u] += 1
                            n_pairs += 1
                    for i in range(L - 2):
                        u, v, z = ids[i], ids[i + 1], ids[i + 2]
                        if u >= 0 and v >= 0 and z >= 0:
                            t_pos0[u][(v, z)] += 1
                            t_pos1[v][(u, z)] += 1
                            t_pos2[z][(u, v)] += 1

        def pack_pairs(cs):
            arr = []
            for c in cs:
                if c:
                    ks = list(c.keys())
                    arr.append((np.array(ks, dtype=np.int32), np.array([c[k] for k in ks], dtype=np.float64)))
                else:
                    arr.append(None)
            return arr

        def pack_triples(cs):
            arr = []
            for c in cs:
                if c:
                    ks = list(c.keys())
                    arr.append((
                        np.array([k[0] for k in ks], dtype=np.int32),
                        np.array([k[1] for k in ks], dtype=np.int32),
                        np.array([c[k] for k in ks], dtype=np.float64),
                    ))
                else:
                    arr.append(None)
            return arr

        po = pack_pairs(p_out)
        pi = pack_pairs(p_in)
        t0 = pack_triples(t_pos0)
        t1 = pack_triples(t_pos1)
        t2 = pack_triples(t_pos2)

        uni = self.uni_log2
        bg = self.bg_log2
        c17 = np.arange(17, dtype=np.int32)[:, None]
        rng = random.Random(self.seed)
        order = list(range(K))

        # Word token counts within fdict for exact generative term P(w|g) = count(w) / mass[g]
        w_cnt = np.zeros(K, dtype=np.float64)
        for paras in fdict.values():
            for par in paras:
                for ln in par:
                    for w in ln:
                        idx = w2i.get(w, -1)
                        if idx >= 0:
                            w_cnt[idx] += 1.0

        def group_ent_delta(mass: np.ndarray, wu: float) -> np.ndarray:
            """Exact change in sum_c (-mass[c] * log2(mass[c])) when adding wu tokens to candidate group c."""
            m0 = np.maximum(mass, 1e-9)
            m1 = mass + wu
            return -(m1 * np.log2(m1) - m0 * np.log2(m0))

        def eval_ll(g: np.ndarray) -> float:
            mass = np.bincount(g, weights=w_cnt, minlength=17).astype(np.float64)
            s = float(-0.30 * np.sum(mass * np.log2(np.maximum(mass, 1.0))))
            for u in range(K):
                if po[u] is not None:
                    vs, ws = po[u]
                    s += float((uni[(g[vs] - int(g[u])) % 17] * ws).sum())
                if t0[u] is not None:
                    vs, zs, ws = t0[u]
                    x1 = (g[vs] - int(g[u])) % 17
                    x2 = (g[zs] - g[vs]) % 17
                    s += float((bg[x1, x2] * ws).sum())
            return s / max(1.0, float(w_cnt.sum()))

        # Spectral initialization: strongest complex conjugate eigenvector of Z = (C - E) / sqrt(E + 1)
        C = np.zeros((K, K), dtype=np.float64)
        for u in range(K):
            if po[u] is not None:
                vs, ws = po[u]
                for v, w in zip(vs, ws):
                    C[u, int(v)] += float(w)
        r_sum = C.sum(axis=1, keepdims=True) + 1e-9
        c_sum = C.sum(axis=0, keepdims=True) + 1e-9
        E = r_sum @ c_sum / max(1.0, C.sum())
        Z = (C - E) / np.sqrt(E + 1.0)
        vals, vecs = np.linalg.eig(Z)
        eig_ord = np.argsort(-np.abs(vals))
        base_g = None
        for ei in eig_ord:
            v = vecs[:, ei]
            if np.max(np.abs(v.imag)) > 1e-6:
                ang = np.angle(v) % (2.0 * math.pi)
                base_g = np.floor(17.0 * ang / (2.0 * math.pi)).astype(np.int32) % 17
                break
        if base_g is None:
            base_g = np.array([rng.randrange(17) for _ in range(K)], dtype=np.int32)

        # Try all 16 cyclic multipliers k in 1..16 with pure greedy coordinate ascent (preserving phase!)
        best_g = np.zeros(K, dtype=np.int32)
        best_ll = -1e9
        for k in range(1, 17):
            g = (base_g * k) % 17
            mass = np.bincount(g, weights=w_cnt, minlength=17).astype(np.float64)
            for sweep in range(8):
                changed = False
                for u in order:
                    old_c = int(g[u])
                    wu = float(w_cnt[u])
                    mass[old_c] -= wu
                    sc = 0.30 * group_ent_delta(mass, wu)
                    if po[u] is not None:
                        vs, ws = po[u]
                        sc += (uni[(g[vs][None, :] - c17) % 17] * ws[None, :]).sum(axis=1)
                    if pi[u] is not None:
                        ps, ws = pi[u]
                        sc += (uni[(c17 - g[ps][None, :]) % 17] * ws[None, :]).sum(axis=1)
                    if t0[u] is not None:
                        vs, zs, ws = t0[u]
                        x1 = (g[vs][None, :] - c17) % 17
                        x2 = (g[zs] - g[vs]) % 17
                        sc += (bg[x1, x2[None, :]] * ws[None, :]).sum(axis=1)
                    if t1[u] is not None:
                        us, zs, ws = t1[u]
                        x1 = (c17 - g[us][None, :]) % 17
                        x2 = (g[zs][None, :] - c17) % 17
                        sc += (bg[x1, x2] * ws[None, :]).sum(axis=1)
                    if t2[u] is not None:
                        us, vs, ws = t2[u]
                        x1 = (g[vs] - g[us]) % 17
                        x2 = (c17 - g[vs][None, :]) % 17
                        sc += (bg[x1[None, :], x2] * ws[None, :]).sum(axis=1)
                    new_c = int(np.argmax(sc))
                    if new_c != old_c:
                        changed = True
                    g[u] = new_c
                    mass[new_c] += wu
                if not changed:
                    break
            ll = eval_ll(g)
            if ll > best_ll:
                best_ll = ll
                best_g = g.copy()
        return best_g, best_ll

    def _optimize_twotap(self, fdict, w2i: dict[str, int]) -> tuple[np.ndarray, float]:
        K = len(w2i)
        t_pos0 = [Counter() for _ in range(K)]
        t_pos1 = [Counter() for _ in range(K)]
        t_pos2 = [Counter() for _ in range(K)]
        n_tri = 0
        for paras in fdict.values():
            for par in paras:
                for ln in par:
                    ids = [w2i.get(w, -1) for w in ln]
                    for i in range(len(ids) - 2):
                        u, v, z = ids[i], ids[i + 1], ids[i + 2]
                        if u >= 0 and v >= 0 and z >= 0:
                            t_pos0[u][(v, z)] += 1
                            t_pos1[v][(u, z)] += 1
                            t_pos2[z][(u, v)] += 1
                            n_tri += 1

        def pack_triples(cs):
            arr = []
            for c in cs:
                if c:
                    ks = list(c.keys())
                    arr.append((
                        np.array([k[0] for k in ks], dtype=np.int32),
                        np.array([k[1] for k in ks], dtype=np.int32),
                        np.array([c[k] for k in ks], dtype=np.float64),
                    ))
                else:
                    arr.append(None)
            return arr

        t0 = pack_triples(t_pos0)
        t1 = pack_triples(t_pos1)
        t2 = pack_triples(t_pos2)
        uni = self.uni_log2
        c17 = np.arange(17, dtype=np.int32)[:, None]
        rng = random.Random(self.seed)
        order = list(range(K))

        w_cnt = np.zeros(K, dtype=np.float64)
        for paras in fdict.values():
            for par in paras:
                for ln in par:
                    for w in ln:
                        idx = w2i.get(w, -1)
                        if idx >= 0:
                            w_cnt[idx] += 1.0

        def group_ent_delta(mass: np.ndarray, wu: float) -> np.ndarray:
            m0 = np.maximum(mass, 1e-9)
            m1 = mass + wu
            return -(m1 * np.log2(m1) - m0 * np.log2(m0))

        def eval_ll(g: np.ndarray) -> float:
            mass = np.bincount(g, weights=w_cnt, minlength=17).astype(np.float64)
            s = float(-np.sum(mass * np.log2(np.maximum(mass, 1.0))))
            for u in range(K):
                if t0[u] is not None:
                    vs, zs, ws = t0[u]
                    x = (g[zs] - g[vs] - int(g[u])) % 17
                    s += float((uni[x] * ws).sum())
            return s / max(1.0, float(w_cnt.sum()))

        best_g = np.zeros(K, dtype=np.int32)
        best_ll = -1e9
        for _ in range(2):
            g = np.array([rng.randrange(17) for _ in range(K)], dtype=np.int32)
            mass = np.bincount(g, weights=w_cnt, minlength=17).astype(np.float64)
            for sweep in range(14):
                rng.shuffle(order)
                temp = 0.8 * ((0.02 / 0.8) ** (sweep / 8.0)) if sweep < 8 else 0.0
                for u in order:
                    old_c = int(g[u])
                    wu = float(w_cnt[u])
                    mass[old_c] -= wu
                    sc = 0.30 * group_ent_delta(mass, wu)
                    if t0[u] is not None:
                        vs, zs, ws = t0[u]
                        x = (g[zs][None, :] - g[vs][None, :] - c17) % 17
                        sc += (uni[x] * ws[None, :]).sum(axis=1)
                    if t1[u] is not None:
                        us, zs, ws = t1[u]
                        x = (g[zs][None, :] - c17 - g[us][None, :]) % 17
                        sc += (uni[x] * ws[None, :]).sum(axis=1)
                    if t2[u] is not None:
                        us, vs, ws = t2[u]
                        x = (c17 - g[vs][None, :] - g[us][None, :]) % 17
                        sc += (uni[x] * ws[None, :]).sum(axis=1)
                    if temp > 0.0:
                        logits = (sc - sc.max()) / max(temp, 1e-6)
                        probs = np.exp(np.clip(logits, -40.0, 0.0))
                        probs /= probs.sum()
                        r = rng.random()
                        acc = 0.0
                        ch = 16
                        for ci in range(17):
                            acc += float(probs[ci])
                            if r <= acc:
                                ch = ci
                                break
                        g[u] = ch
                    else:
                        g[u] = int(np.argmax(sc))
                    mass[int(g[u])] += wu
            ll = eval_ll(g)
            if ll > best_ll:
                best_ll = ll
                best_g = g.copy()
        return best_g, best_ll

    def _pred_prob(self, line: list[str], i: int, g_map: dict[str, int], pw_g: dict[str, float], tkm: float) -> float | None:
        w = line[i]
        if w not in g_map:
            return None
        if self.mode == "AUTOKEY_1L":
            if i >= 2 and line[i - 1] in g_map and line[i - 2] in g_map:
                x1 = (g_map[line[i - 1]] - g_map[line[i - 2]]) % 17
                x2 = (g_map[w] - g_map[line[i - 1]]) % 17
                return tkm * float(self.bg_prob[x1, x2]) * pw_g[w]
            if i >= 1 and line[i - 1] in g_map:
                x2 = (g_map[w] - g_map[line[i - 1]]) % 17
                return tkm * float(self.uni_prob[x2]) * pw_g[w]
        else:
            if i >= 2 and line[i - 1] in g_map and line[i - 2] in g_map:
                x = (g_map[w] - g_map[line[i - 1]] - g_map[line[i - 2]]) % 17
                return tkm * float(self.uni_prob[x]) * pw_g[w]
        return None

    def fit(self, train_folios: dict[str, list[list[list[str]]]]) -> "DiffWholeWordBreakerModel":
        self.base.fit(train_folios)
        fnames = sorted(train_folios.keys())
        cut = max(1, int(0.8 * len(fnames)))
        tr_f = {k: train_folios[k] for k in fnames[:cut]}
        va_f = {k: train_folios[k] for k in fnames[cut:]}

        opt_fn = self._optimize_autokey if self.mode == "AUTOKEY_1L" else self._optimize_twotap

        # Internal 80/20 validation for alpha
        wc_tr = Counter(w for ps in tr_f.values() for p in ps for ln in p for w in ln)
        top_tr = [w for w, _ in wc_tr.most_common(self.top_k)]
        w2i_tr = {w: i for i, w in enumerate(top_tr)}
        g_tr, _ = opt_fn(tr_f, w2i_tr)
        g_map_tr = {w: int(g_tr[i]) for w, i in w2i_tr.items()}
        tkm_tr = sum(wc_tr[w] for w in top_tr) / max(1, sum(wc_tr.values()))
        gt_tr = Counter()
        for w in top_tr:
            gt_tr[g_map_tr[w]] += wc_tr[w]
        pw_tr = {w: wc_tr[w] / max(1, gt_tr[g_map_tr[w]]) for w in top_tr}

        b_tr = probes.BaselineRulerModel()
        b_tr.fit(tr_f)
        va_recs = []
        for fn, paras in va_f.items():
            if hasattr(b_tr, "begin_folio"):
                b_tr.begin_folio(fn)
            for par in paras:
                for li, ln in enumerate(par):
                    bps = b_tr.line_probs(ln, prev_line=par[li - 1] if li > 0 else None, line_in_para=li, para_len=len(par), folio=fn)
                    va_recs.append((ln, bps))

        best_vg, best_a = 0.0, 0.0
        for a in (0.10, 0.25, 0.45, 0.65, 0.85):
            db = 0.0
            nt = 0
            for ln, bps in va_recs:
                for i, bp in enumerate(bps):
                    nt += 1
                    pm = self._pred_prob(ln, i, g_map_tr, pw_tr, tkm_tr)
                    if pm is not None:
                        pmix = (1.0 - a) * bp + a * pm
                        db += (-math.log2(max(bp, 1e-300))) - (-math.log2(max(pmix, 1e-300)))
            gv = db / max(1, nt)
            if gv > best_vg:
                best_vg, best_a = gv, a

        self.val_gain = best_vg

        # Fit final g_map on full ODD
        wc = Counter(w for ps in train_folios.values() for p in ps for ln in p for w in ln)
        top_w = [w for w, _ in wc.most_common(self.top_k)]
        w2i = {w: i for i, w in enumerate(top_w)}
        g_full, ll_full = opt_fn(train_folios, w2i)
        self.train_ll = ll_full
        self.g_map = {w: int(g_full[i]) for w, i in w2i.items()}
        self.topk_mass = sum(wc[w] for w in top_w) / max(1, sum(wc.values()))
        gt = Counter()
        for w in top_w:
            gt[self.g_map[w]] += wc[w]
        self.p_w_given_g = {w: wc[w] / max(1, gt[self.g_map[w]]) for w in top_w}
        self.alpha = best_a if best_vg > 0.010 else 0.0
        DiffWholeWordBreakerModel.last_stats = (self.train_ll, self.val_gain, self.alpha, dict(self.g_map))
        return self

    def begin_folio(self, folio: str) -> None:
        if hasattr(self.base, "begin_folio"):
            self.base.begin_folio(folio)

    def line_probs(self, line: list[str], **kwargs) -> list[float]:
        bps = self.base.line_probs(line, **kwargs)
        if self.alpha <= 0.0:
            return bps
        a = self.alpha
        out = []
        for i, bp in enumerate(bps):
            pm = self._pred_prob(line, i, self.g_map, self.p_w_given_g, self.topk_mass)
            if pm is not None:
                out.append((1.0 - a) * bp + a * pm)
            else:
                out.append(bp)
        return out


def group_recovery_acc(g_pred: dict[str, int], g_true: dict[str, int]) -> float:
    shared = [w for w in g_pred if w in g_true]
    if not shared:
        return 0.0
    best = 0
    for shift in range(17):
        hits = sum(1 for w in shared if (g_pred[w] + shift) % 17 == g_true[w])
        if hits > best:
            best = hits
    return 100.0 * best / len(shared)


def folios_to_dict(folios: list[dict]) -> dict[str, list[list[list[str]]]]:
    return {f["folio"]: f["paras"] for f in folios}


def main():
    print("=" * 126)
    print("M139: Blind Differential Whole-Word Breaker for AUTOKEY_1L & TWOTAP_1L under probes.score() (ZL + IT + 67 lines)")
    print("=" * 126)

    b_zl = probes.load_b_structure("zl")
    lat_ids, lat_u, lat_b = load_lang_17("LAT")
    _, ita_u, ita_b = load_lang_17("ITA")
    _, ger_u, ger_b = load_lang_17("GER")
    langs = {"LAT": (lat_u, lat_b), "ITA": (ita_u, ita_b), "GER": (ger_u, ger_b)}

    # --- PART 1: Calibration on 2x 100% RT Plants ---
    print("\n--- PART 1: Calibration on 2x 100% RT Hidden-State Plants (K=100, param_bits=416.7 b) ---")
    hdr1 = (
        f"{'Plant / Mode':22s} | {'RecAcc%':>7s} {'val_g':>7s} {'a':>4s} | "
        f"{'EVEN mdl (dBase)':>18s} | {'67-ln raw (dBase)':>18s} | {'Verdict':>10s}"
    )
    print(hdr1)
    print("-" * len(hdr1))

    for mode, sd in [("AUTOKEY_1L", 13911), ("TWOTAP_1L", 13912)]:
        p_fols, g_true = build_plant_diff_1l(b_zl, lat_ids, mode, seed=sd)
        fdict = folios_to_dict(p_fols)
        anch = {k: fdict[k] for k in ("f66r", "f85r1") if k in fdict}
        sb = probes.score(probes.BaselineRulerModel(), by_folio=fdict, clean_pages=anch)
        brk = DiffWholeWordBreakerModel(mode, lat_u, lat_b, top_k=100, seed=13950)
        sm = probes.score(brk, by_folio=fdict, clean_pages=anch)
        tr_ll, val_g, alp, g_mp = DiffWholeWordBreakerModel.last_stats
        acc = group_recovery_acc(g_mp, g_true)
        de_ev = sm["even_mdl"] - sb["even_mdl"]
        de_an = sm["clean"]["bits_all"] - sb["clean"]["bits_all"]
        verdict = "CRACKED" if de_ev < -0.05 else "FAIL/NULL"
        print(
            f"{mode:22s} | {acc:6.1f}% {val_g:+7.4f} {alp:4.2f} | "
            f"{sm['even_mdl']:6.3f} ({de_ev:+6.3f}) | {sm['clean']['bits_all']:6.3f} ({de_an:+6.3f}) | {verdict:>10s}"
        )

    # --- PART 2: Live Blind Runs on Currier B (ZL + IT + 67 lines) ---
    print("\n--- PART 2: Live Blind Runs on Currier B (ZL + IT + 67 lines) across AUTOKEY_1L x LAT/ITA/GER ---")
    hdr2 = (
        f"{'Target / Mode / Lang':28s} | {'tr_ll':>7s} {'val_g':>7s} {'a':>4s} | "
        f"{'EVEN mdl (dBase)':>18s} | {'67-ln raw (dBase)':>18s} | {'Verdict':>10s}"
    )
    print(hdr2)
    print("-" * len(hdr2))

    sb_cache = {
        "zl": probes.score(probes.BaselineRulerModel(), reading="zl"),
        "it": probes.score(probes.BaselineRulerModel(), reading="it"),
    }

    for reading in ("zl", "it"):
        sb = sb_cache[reading]
        for mode in ("AUTOKEY_1L",):
            for lang in ("LAT", "ITA", "GER"):
                u_l, b_l = langs[lang]
                brk = DiffWholeWordBreakerModel(mode, u_l, b_l, top_k=100, seed=13950)
                sm = probes.score(brk, reading=reading)
                tr_ll, val_g, alp, _ = DiffWholeWordBreakerModel.last_stats
                de_ev = sm["even_mdl"] - sb["even_mdl"]
                de_an = sm["clean"]["bits_all"] - sb["clean"]["bits_all"]
                verdict = "CRACKED" if de_ev < -0.05 else "FAIL/NULL"
                lbl = f"B_{reading.upper()} {mode:10s} {lang}"
                print(
                    f"{lbl:28s} | {tr_ll:+7.3f} {val_g:+7.4f} {alp:4.2f} | "
                    f"{sm['even_mdl']:6.3f} ({de_ev:+6.3f}) | {sm['clean']['bits_all']:6.3f} ({de_an:+6.3f}) | {verdict:>10s}"
                )


    # --- PART 3: Zero-Parameter Spectral Circulant Test |lambda_imag_max| (100x Seam+Bench Null) ---
    print("\n--- PART 3: Zero-Parameter Spectral Circulant Test |lambda_imag_max| (top-100 words, 100x (e_cls, bench) Null) ---")
    hdr3 = f"{'Corpus':24s} | {'N_pr':>5s} | {'obs |lam|':>9s} | {'null (sd)':>13s} | {'z':>6s} | {'p/100':>5s}"
    print(hdr3)
    print("-" * len(hdr3))

    def max_imag_eig(pairs: list[tuple[int, int]], K: int = 100) -> float:
        C = np.zeros((K, K), dtype=np.float64)
        for a, b in pairs:
            C[a, b] += 1.0
        r = C.sum(axis=1, keepdims=True) + 1e-9
        c = C.sum(axis=0, keepdims=True) + 1e-9
        E = r @ c / max(1.0, C.sum())
        Z = (C - E) / np.sqrt(E + 1.0)
        vals = np.linalg.eigvals(Z)
        im = [abs(v) for v in vals if abs(v.imag) > 1e-4]
        return float(max(im)) if im else 0.0

    def run_spectral_test(label: str, fols: list[dict], n_perm: int = 100, seed: int = 13999):
        wc = Counter(w for f in fols for p in f["paras"] for ln in p for w in ln)
        top = [w for w, _ in wc.most_common(100)]
        w2i = {w: i for i, w in enumerate(top)}
        key_of = [(e_cls(w), 1 if ("sh" in w or "ch" in w) else 0) for w in top]
        pairs = []
        by_k = defaultdict(list)
        for f in fols:
            for p in f["paras"]:
                for ln in p:
                    for a, b in zip(ln, ln[1:]):
                        if a in w2i and b in w2i:
                            ia, ib = w2i[a], w2i[b]
                            pairs.append((ia, ib))
                            by_k[key_of[ia]].append((ia, ib))
        obs = max_imag_eig(pairs)
        rng = random.Random(seed)
        nulls = []
        for _ in range(n_perm):
            sh = []
            for plist in by_k.values():
                ls = [x for x, _ in plist]
                rs = [y for _, y in plist]
                rng.shuffle(rs)
                sh.extend(zip(ls, rs))
            nulls.append(max_imag_eig(sh))
        mu = float(np.mean(nulls))
        sd = float(np.std(nulls)) + 1e-9
        p_cnt = sum(1 for v in nulls if v >= obs)
        print(f"{label:24s} | {len(pairs):5d} | {obs:9.2f} | {mu:5.2f} ({sd:4.2f}) | {(obs - mu) / sd:+6.1f} | {p_cnt:5d}")

    b_it = probes.load_b_structure("it")
    ita_ids, _, _ = load_lang_17("ITA")
    ger_ids, _, _ = load_lang_17("GER")
    for lbl, ids_l, md, sd in [
        ("PLANT_AUTOKEY_1L_LAT", lat_ids, "AUTOKEY_1L", 13911),
        ("PLANT_AUTOKEY_1L_ITA", ita_ids, "AUTOKEY_1L", 13912),
        ("PLANT_AUTOKEY_1L_GER", ger_ids, "AUTOKEY_1L", 13913),
        ("PLANT_TWOTAP_1L_LAT",  lat_ids, "TWOTAP_1L",  13914),
    ]:
        pf, _ = build_plant_diff_1l(b_zl, ids_l, md, seed=sd)
        run_spectral_test(lbl, pf)
    run_spectral_test("CURRIER_B_ZL", b_zl)
    run_spectral_test("CURRIER_B_IT", b_it)


if __name__ == "__main__":
    main()
