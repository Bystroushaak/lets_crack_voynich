#!/usr/bin/env python3
"""
M109: Blind Multi-Language & 2-Letter-Per-Word (`DIGRAM_HT`) Deciphering Search Under `probes.score`
Over Clean Currier B Prose (`ZL` + `IT`) and 67 Clean Prose Lines (`f66r` + `f85r1`).

Addresses the two major open deciphering branches left after M108 (`CORE17` + Latin):
  1. **Multi-language check (15th-century Latin, Medical Italian, Middle High German):**
     Tests `CORE17` (M108) and `TAIL17` (17 clean morphological endings, fixing `slot_cut`'s
     30% `l-/ol-/r-` drop!) across all 3 period languages (`LAT`, `ITA`, `GER`), both direct
     and with within-line accumulating wheel shift (`AUTOSHIFT`).
  2. **2-letters-per-word digram cipher (`DIGRAM_HT`: `HEAD17 -> l_{2i}`, `TAIL17 -> l_{2i+1}`):**
     Each word carries TWO consecutive plaintext letters (~6.6 bits/word of language signal,
     naturally explaining strong within-word `M <-> E` coupling and cross-space `E_t -> M_{t+1}`
     leak!), tested both static (`DIGRAM_DIRECT`, 96.7 key bits) and with a within-line rotating
     wheel (`DIGRAM_WHEEL`, 108.9 key bits) across `LAT`, `ITA`, and `GER`.

Calibration gate:
  - Builds 100%-RT open-vocabulary Currier-B-shaped planted ciphertexts for `TAIL17_DIRECT`,
    `DIGRAM_DIRECT`, and `DIGRAM_WHEEL` (using disjoint period Latin), and verifies that our
    BLIND solver (SA + 2-opt, NEVER seeing the secret keys!) recovers the keys and decisively
    beats both `NullHT` and `BaselineRulerModel` on `probes.score` (`EVEN` AND 67 clean lines!).
"""

from __future__ import annotations

import math
import os
import random
import re
import sys
from collections import Counter, defaultdict

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "2026-12-24_astrolab_lab"))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
import harness
import probes

FOLD17_LETTERS = "abcdefgilmnoprstu"

LANG_FILES = {
    "LAT": (
        "latin_herbarium_egerton747.txt",
        "latin_trotula.txt",
        "latin_viterbo_de_balneis.txt",
    ),
    "ITA": (
        "italianmed_aldobrandino_libro_cura_malattie.txt",
        "italianmed_crescenzi_libro_sesto_orti_erbe_volgarizzamento.txt",
        "italianmed_bagni_di_pozzuoli_trattato_napoletano_sec15.txt",
    ),
    "GER": (
        "mhg_bartholomaus_m1.txt",
        "enhg_naturlehre_mainau_mainauer_deutschherr.txt",
        "mhg_das_buch_von_guter_speise.txt",
    ),
}


def load_lang_stream(lang: str, n_chars: int = 90000) -> list[int]:
    """Load 17-letter folded stream (`0..16`) for a 15th-century period language."""
    chars: list[int] = []
    fmap = probes.FOLD17_MAP
    for name in LANG_FILES[lang]:
        p = probes.PERIOD_DIR / name
        txt = p.read_text(encoding="utf-8", errors="ignore").lower()
        for ch in txt:
            v = fmap.get(ch)
            if v is not None:
                chars.append(v)
                if len(chars) >= n_chars:
                    return chars
    return chars


# ---------------------------------------------------------------------------
# 1. Clean 100%-Coverage `HEAD17` & `TAIL17` Split (No `slot_cut` Dropouts!)
# ---------------------------------------------------------------------------

SUFS = (
    "eedy", "edy", "ody", "ady", "dy", "eey", "ey", "y",
    "aiin", "ain", "iin", "in", "ol", "al", "or", "ar",
    "am", "om", "l", "r", "s", "m", "n", "o",
)

TAIL17_NAMES = (
    "edy", "y", "aiin", "l_r", "ar", "ey", "eey", "ain", "oth",
    "ol", "eedy", "al", "dy", "in", "or", "am_m", "o_dyv",
)
TAIL17_IDX = {k: i for i, k in enumerate(TAIL17_NAMES)}

HEAD17_NAMES = (
    "k", "ch", "t", "sh", "a", "o", "d", "ch_k", "ch_pf",
    "ch_t", "sh_G", "empty", "ckh", "s", "q", "cXh_oth", "pf_oth",
)
HEAD17_IDX = {k: i for i, k in enumerate(HEAD17_NAMES)}

_HT_CACHE: dict[str, tuple[int, int]] = {}


def split_ht17(w: str) -> tuple[int, int]:
    """Deterministic 100%-coverage split of any Voynich word into `(head17_idx, tail17_idx)`."""
    hit = _HT_CACHE.get(w)
    if hit is not None:
        return hit
    w0 = re.sub(r"^(qo|ol|or|al|ar|q|o|d|y|s|l|r)(?=[ktpfcs])", "", w)
    tail = "oth"
    body = w0
    for sf in SUFS:
        if w0.endswith(sf):
            tail = sf
            body = w0[: -len(sf)]
            break

    tmap = {
        "eedy": "eedy", "edy": "edy", "ody": "o_dyv", "ady": "o_dyv", "dy": "dy",
        "eey": "eey", "ey": "ey", "y": "y", "aiin": "aiin", "ain": "ain",
        "iin": "in", "in": "in", "ol": "ol", "al": "al", "or": "or", "ar": "ar",
        "am": "am_m", "om": "am_m", "m": "am_m", "l": "l_r", "r": "l_r",
        "s": "oth", "n": "oth", "o": "o_dyv",
    }
    t_idx = TAIL17_IDX[tmap.get(tail, "oth")]

    if "ckh" in body:
        h_cls = "ckh"
    elif "cth" in body or "cph" in body or "cfh" in body:
        h_cls = "cXh_oth"
    else:
        has_ch = "ch" in body
        has_sh = "sh" in body
        g_hit = None
        for g in ("k", "t", "p", "f"):
            if g in body:
                g_hit = g
                break
        if g_hit is not None:
            if has_ch:
                h_cls = "ch_k" if g_hit == "k" else ("ch_t" if g_hit == "t" else "ch_pf")
            elif has_sh:
                h_cls = "sh_G"
            else:
                h_cls = g_hit if g_hit in ("k", "t") else "pf_oth"
        elif has_ch:
            h_cls = "ch"
        elif has_sh:
            h_cls = "sh"
        elif not body:
            h_cls = "empty"
        elif body[0] in ("a", "o", "d", "s", "q"):
            h_cls = body[0]
        else:
            h_cls = "pf_oth"
    h_idx = HEAD17_IDX[h_cls]
    _HT_CACHE[w] = (h_idx, t_idx)
    return h_idx, t_idx


def end4(w: str) -> int:
    c = w[-1]
    if c == "y":
        return 0
    if c in ("n", "m"):
        return 1
    if c in ("l", "r"):
        return 2
    return 3


# ---------------------------------------------------------------------------
# 2. Fast 17-Letter 3-Gram Language Model (Per Period Language)
# ---------------------------------------------------------------------------

class FastLM:
    def __init__(self, stream: list[int]) -> None:
        c1 = [0] * 17
        c2 = [[0] * 17 for _ in range(17)]
        t2 = [0] * 17
        c3 = [[[0] * 17 for _ in range(17)] for _ in range(17)]
        t3 = [[0] * 17 for _ in range(17)]
        tot = len(stream)
        for i, ch in enumerate(stream):
            c1[ch] += 1
            if i >= 1:
                p1 = stream[i - 1]
                c2[p1][ch] += 1
                t2[p1] += 1
            if i >= 2:
                p2, p1 = stream[i - 2], stream[i - 1]
                c3[p2][p1][ch] += 1
                t3[p2][p1] += 1
        self.p1 = [(c1[a] + 0.5) / (tot + 8.5) for a in range(17)]
        self.lp1 = [math.log2(p) for p in self.p1]
        self.p2 = [[(c2[a][b] + 2.0 * self.p1[b]) / (t2[a] + 2.0) for b in range(17)] for a in range(17)]
        self.lp2 = [[math.log2(p) for p in row] for row in self.p2]
        self.p3 = [
            [[(c3[a][b][c] + 4.0 * self.p2[b][c]) / (t3[a][b] + 4.0) for c in range(17)] for b in range(17)]
            for a in range(17)
        ]
        self.lp3 = [[[math.log2(p) for p in col] for col in mat] for mat in self.p3]


# ---------------------------------------------------------------------------
# 3. Decoders, Fast Scorers & Blind Solvers (1-Letter & 2-Letter Digram)
# ---------------------------------------------------------------------------

def decode_line_1(mode: str, hs: list[int], ts: list[int], es: list[int], perm: list[int], sh: tuple[int, int, int, int]) -> list[int]:
    seq = hs if mode.startswith("HEAD") else ts
    if mode.endswith("DIRECT"):
        return [perm[x] for x in seq]
    st = 0
    out = []
    for i, x in enumerate(seq):
        if i > 0:
            st = (st + sh[es[i - 1]]) % 17
        out.append((perm[x] - st) % 17)
    return out


def decode_line_digram(mode: str, hs: list[int], ts: list[int], es: list[int], p_h: list[int], p_t: list[int], sh: tuple[int, int, int, int]) -> list[int]:
    out = []
    st = 0
    for i, (h, t) in enumerate(zip(hs, ts)):
        if mode == "DIGRAM_WHEEL" and i > 0:
            st = (st + sh[es[i - 1]]) % 17
        out.append((p_h[h] - st) % 17)
        out.append((p_t[t] - st) % 17)
    return out


def score_stream_ll(lines_decoded: list[list[int]], lm: FastLM) -> float:
    lp1, lp2, lp3 = lm.lp1, lm.lp2, lm.lp3
    tot = 0.0
    for lts in lines_decoded:
        n = len(lts)
        if n == 0:
            continue
        l0 = lts[0]
        tot += lp1[l0]
        if n >= 2:
            l1 = lts[1]
            tot += lp2[l0][l1]
            p2, p1 = l0, l1
            for i in range(2, n):
                li = lts[i]
                tot += lp3[p2][p1][li]
                p2, p1 = p1, li
    return tot


def fast_ll_1(mode: str, enc_lines: list[tuple[list[int], list[int], list[int]]], perm: list[int], sh: tuple[int, int, int, int], lm: FastLM) -> float:
    lp1, lp2, lp3 = lm.lp1, lm.lp2, lm.lp3
    use_h = mode.startswith("HEAD")
    is_auto = mode.endswith("AUTOSHIFT")
    tot = 0.0
    for hs, ts, es in enc_lines:
        seq = hs if use_h else ts
        n = len(seq)
        if n == 0:
            continue
        if not is_auto:
            l0 = perm[seq[0]]
            tot += lp1[l0]
            if n >= 2:
                l1 = perm[seq[1]]
                tot += lp2[l0][l1]
                p2, p1 = l0, l1
                for i in range(2, n):
                    li = perm[seq[i]]
                    tot += lp3[p2][p1][li]
                    p2, p1 = p1, li
        else:
            l0 = perm[seq[0]]
            tot += lp1[l0]
            if n >= 2:
                st = sh[es[0]]
                l1 = (perm[seq[1]] - st) % 17
                tot += lp2[l0][l1]
                p2, p1 = l0, l1
                for i in range(2, n):
                    st = (st + sh[es[i - 1]]) % 17
                    li = (perm[seq[i]] - st) % 17
                    tot += lp3[p2][p1][li]
                    p2, p1 = p1, li
    return tot


def fast_ll_digram(mode: str, enc_lines: list[tuple[list[int], list[int], list[int]]], p_h: list[int], p_t: list[int], sh: tuple[int, int, int, int], lm: FastLM) -> float:
    lp1, lp2, lp3 = lm.lp1, lm.lp2, lm.lp3
    is_wh = (mode == "DIGRAM_WHEEL")
    tot = 0.0
    for hs, ts, es in enc_lines:
        n = len(hs)
        if n == 0:
            continue
        a0 = p_h[hs[0]]
        b0 = p_t[ts[0]]
        tot += lp1[a0] + lp2[a0][b0]
        p2, p1 = a0, b0
        st = 0
        for i in range(1, n):
            if is_wh:
                st = (st + sh[es[i - 1]]) % 17
                ai = (p_h[hs[i]] - st) % 17
                bi = (p_t[ts[i]] - st) % 17
            else:
                ai = p_h[hs[i]]
                bi = p_t[ts[i]]
            tot += lp3[p2][p1][ai] + lp3[p1][ai][bi]
            p2, p1 = ai, bi
    return tot


def extract_ht_lines(folios: dict[str, list[list[list[str]]]]) -> list[tuple[list[int], list[int], list[int]]]:
    out = []
    for paras in folios.values():
        for par in paras:
            for ln in par:
                hs, ts, es = [], [], []
                for w in ln:
                    h, t = split_ht17(w)
                    hs.append(h)
                    ts.append(t)
                    es.append(end4(w))
                out.append((hs, ts, es))
    return out


def solve_1letter(mode: str, train_folios: dict, lm: FastLM, restarts: int = 8, steps: int = 700, seed: int = 10900):
    all_lines = extract_ht_lines(train_folios)
    rng = random.Random(seed)
    sub = all_lines if len(all_lines) <= 320 else rng.sample(all_lines, 320)
    is_auto = mode.endswith("AUTOSHIFT")

    best_p, best_s, best_sc = list(range(17)), (0, 0, 0, 0), -1e18
    for _ in range(restarts):
        perm = list(range(17))
        rng.shuffle(perm)
        sh = (0, rng.randrange(17), rng.randrange(17), rng.randrange(17)) if is_auto else (0, 0, 0, 0)
        cur = fast_ll_1(mode, sub, perm, sh, lm)
        for st in range(steps):
            temp = max(0.3, 35.0 * (1.0 - st / steps))
            if is_auto and rng.random() < 0.25:
                k = rng.randrange(1, 4)
                nv = rng.randrange(17)
                if nv == sh[k]:
                    continue
                cs = list(sh)
                cs[k] = nv
                ct = (cs[0], cs[1], cs[2], cs[3])
                sc = fast_ll_1(mode, sub, perm, ct, lm)
                if sc >= cur or rng.random() < math.exp((sc - cur) / temp):
                    sh, cur = ct, sc
            else:
                i, j = rng.sample(range(17), 2)
                perm[i], perm[j] = perm[j], perm[i]
                sc = fast_ll_1(mode, sub, perm, sh, lm)
                if sc >= cur or rng.random() < math.exp((sc - cur) / temp):
                    cur = sc
                else:
                    perm[i], perm[j] = perm[j], perm[i]
        # 2-opt polish
        for _ in range(2):
            imp = False
            if is_auto:
                for k in range(1, 4):
                    bv, bs = sh[k], cur
                    for nv in range(17):
                        if nv == sh[k]:
                            continue
                        cs = list(sh); cs[k] = nv
                        ct = (cs[0], cs[1], cs[2], cs[3])
                        sc = fast_ll_1(mode, sub, perm, ct, lm)
                        if sc > bs + 1e-6:
                            bv, bs = nv, sc
                    if bv != sh[k]:
                        cs = list(sh); cs[k] = bv
                        sh, cur, imp = (cs[0], cs[1], cs[2], cs[3]), bs, True
            for i in range(17):
                for j in range(i + 1, 17):
                    perm[i], perm[j] = perm[j], perm[i]
                    sc = fast_ll_1(mode, sub, perm, sh, lm)
                    if sc > cur + 1e-6:
                        cur, imp = sc, True
                    else:
                        perm[i], perm[j] = perm[j], perm[i]
            if not imp:
                break
        fsc = fast_ll_1(mode, all_lines, perm, sh, lm)
        if fsc > best_sc:
            best_sc, best_p, best_s = fsc, list(perm), sh
    ntok = sum(len(x[0]) for x in all_lines)
    return best_p, best_s, -best_sc / max(1, ntok)


def solve_digram(mode: str, train_folios: dict, lm: FastLM, restarts: int = 8, steps: int = 1200, seed: int = 10950):
    all_lines = extract_ht_lines(train_folios)
    rng = random.Random(seed)
    sub = all_lines if len(all_lines) <= 280 else rng.sample(all_lines, 280)
    is_wh = (mode == "DIGRAM_WHEEL")

    # Frequency-matched smart start for both H and T
    ch = Counter(h for hs, _, _ in sub for h in hs)
    ct = Counter(t for _, ts, _ in sub for t in ts)
    lat_ord = sorted(range(17), key=lambda a: -lm.p1[a])
    fh = [0] * 17
    ft = [0] * 17
    for idx, lt in zip([x for x, _ in sorted(((i, ch[i]) for i in range(17)), key=lambda z: -z[1])], lat_ord):
        fh[idx] = lt
    for idx, lt in zip([x for x, _ in sorted(((i, ct[i]) for i in range(17)), key=lambda z: -z[1])], lat_ord):
        ft[idx] = lt

    # For DIGRAM_WHEEL: warm-start (ph, pt) on line-initial words (i==0, where st==0!),
    # then solve sh[1..3] independently on i==1 (st = sh[es[0]]) before joint full-line polish!
    if is_wh:
        i0_pairs = [(hs[0], ts[0]) for hs, ts, _ in all_lines if hs]
        i1_by_e: dict[int, list[tuple[int, int, int, int]]] = defaultdict(list)
        for hs, ts, es in all_lines:
            if len(hs) >= 2:
                i1_by_e[es[0]].append((hs[0], ts[0], hs[1], ts[1]))
        lp1, lp2, lp3 = lm.lp1, lm.lp2, lm.lp3

        def ll_i0(ph_a: list[int], pt_a: list[int]) -> float:
            s = 0.0
            for h0, t0 in i0_pairs:
                a0, b0 = ph_a[h0], pt_a[t0]
                s += lp1[a0] + lp2[a0][b0]
            return s

        best_ph, best_pt, best_s, best_sc = list(fh), list(ft), (0, 0, 0, 0), -1e18
        for r in range(restarts):
            ph = list(fh) if r == 0 else rng.sample(range(17), 17)
            pt = list(ft) if r == 0 else rng.sample(range(17), 17)
            c0 = ll_i0(ph, pt)
            for st in range(500):
                temp = max(0.2, 15.0 * (1.0 - st / 500.0))
                arr = ph if rng.random() < 0.5 else pt
                i, j = rng.sample(range(17), 2)
                arr[i], arr[j] = arr[j], arr[i]
                sc = ll_i0(ph, pt)
                if sc >= c0 or rng.random() < math.exp((sc - c0) / temp):
                    c0 = sc
                else:
                    arr[i], arr[j] = arr[j], arr[i]
            # Independently solve sh[1..3] on i==1 given (ph, pt)
            sh_list = [0, 0, 0, 0]
            for k in (1, 2, 3):
                pts = i1_by_e[k]
                if not pts:
                    continue
                bv, bs = 0, -1e18
                for nv in range(17):
                    sc = 0.0
                    for h0, t0, h1, t1 in pts:
                        a0, b0 = ph[h0], pt[t0]
                        a1, b1 = (ph[h1] - nv) % 17, (pt[t1] - nv) % 17
                        sc += lp3[a0][b0][a1] + lp3[b0][a1][b1]
                    if sc > bs:
                        bv, bs = nv, sc
                sh_list[k] = bv
            sh = (sh_list[0], sh_list[1], sh_list[2], sh_list[3])
            cur = fast_ll_digram(mode, sub, ph, pt, sh, lm)
            # Joint full-line 2-opt + shift sweep
            for _ in range(5):
                imp = False
                for k in (1, 2, 3):
                    bv, bs = sh[k], cur
                    for nv in range(17):
                        if nv == sh[k]:
                            continue
                        cs = list(sh); cs[k] = nv
                        cand = (cs[0], cs[1], cs[2], cs[3])
                        sc = fast_ll_digram(mode, sub, ph, pt, cand, lm)
                        if sc > bs + 1e-6:
                            bv, bs = nv, sc
                    if bv != sh[k]:
                        cs = list(sh); cs[k] = bv
                        sh, cur, imp = (cs[0], cs[1], cs[2], cs[3]), bs, True
                for arr in (ph, pt):
                    for i in range(17):
                        for j in range(i + 1, 17):
                            arr[i], arr[j] = arr[j], arr[i]
                            sc = fast_ll_digram(mode, sub, ph, pt, sh, lm)
                            if sc > cur + 1e-6:
                                cur, imp = sc, True
                            else:
                                arr[i], arr[j] = arr[j], arr[i]
                if not imp:
                    break
            fsc = fast_ll_digram(mode, all_lines, ph, pt, sh, lm)
            if fsc > best_sc:
                best_sc, best_ph, best_pt, best_s = fsc, list(ph), list(pt), sh
        nlet = 2 * sum(len(x[0]) for x in all_lines)
        return best_ph, best_pt, best_s, -best_sc / max(1, nlet)

    best_ph, best_pt, best_s, best_sc = list(fh), list(ft), (0, 0, 0, 0), -1e18
    for r in range(restarts):
        if r == 0 and not is_wh:
            ph, pt = list(fh), list(ft)
        else:
            ph = list(range(17)); rng.shuffle(ph)
            pt = list(range(17)); rng.shuffle(pt)
        sh = (0, rng.randrange(17), rng.randrange(17), rng.randrange(17)) if is_wh else (0, 0, 0, 0)
        cur = fast_ll_digram(mode, sub, ph, pt, sh, lm)
        for st in range(steps):
            temp = max(0.4, 55.0 * (1.0 - st / steps))
            u = rng.random()
            if is_wh and u < 0.18:
                k = rng.randrange(1, 4)
                nv = rng.randrange(17)
                if nv == sh[k]:
                    continue
                cs = list(sh); cs[k] = nv
                cand = (cs[0], cs[1], cs[2], cs[3])
                sc = fast_ll_digram(mode, sub, ph, pt, cand, lm)
                if sc >= cur or rng.random() < math.exp((sc - cur) / temp):
                    sh, cur = cand, sc
            elif u < 0.59:
                i, j = rng.sample(range(17), 2)
                ph[i], ph[j] = ph[j], ph[i]
                sc = fast_ll_digram(mode, sub, ph, pt, sh, lm)
                if sc >= cur or rng.random() < math.exp((sc - cur) / temp):
                    cur = sc
                else:
                    ph[i], ph[j] = ph[j], ph[i]
            else:
                i, j = rng.sample(range(17), 2)
                pt[i], pt[j] = pt[j], pt[i]
                sc = fast_ll_digram(mode, sub, ph, pt, sh, lm)
                if sc >= cur or rng.random() < math.exp((sc - cur) / temp):
                    cur = sc
                else:
                    pt[i], pt[j] = pt[j], pt[i]
        # 2-opt polish on H, T, and shifts
        for _ in range(2):
            imp = False
            if is_wh:
                for k in range(1, 4):
                    bv, bs = sh[k], cur
                    for nv in range(17):
                        if nv == sh[k]:
                            continue
                        cs = list(sh); cs[k] = nv
                        cand = (cs[0], cs[1], cs[2], cs[3])
                        sc = fast_ll_digram(mode, sub, ph, pt, cand, lm)
                        if sc > bs + 1e-6:
                            bv, bs = nv, sc
                    if bv != sh[k]:
                        cs = list(sh); cs[k] = bv
                        sh, cur, imp = (cs[0], cs[1], cs[2], cs[3]), bs, True
            for arr in (ph, pt):
                for i in range(17):
                    for j in range(i + 1, 17):
                        arr[i], arr[j] = arr[j], arr[i]
                        sc = fast_ll_digram(mode, sub, ph, pt, sh, lm)
                        if sc > cur + 1e-6:
                            cur, imp = sc, True
                        else:
                            arr[i], arr[j] = arr[j], arr[i]
            if not imp:
                break
        fsc = fast_ll_digram(mode, all_lines, ph, pt, sh, lm)
        if fsc > best_sc:
            best_sc, best_ph, best_pt, best_s = fsc, list(ph), list(pt), sh
    nlet = 2 * sum(len(x[0]) for x in all_lines)
    return best_ph, best_pt, best_s, -best_sc / max(1, nlet)


# ---------------------------------------------------------------------------
# 4. 100%-RT Open-Vocabulary Planted Ciphers (Tail17 & Digram HT)
# ---------------------------------------------------------------------------

def build_planted(
    mode: str,
    real_folios: dict,
    clean_67: dict,
    stream: list[int],
    seed: int,
):
    """Build a 100%-RT open-vocabulary B-shaped ciphertext carrying real 15th-c plaintext."""
    rng = random.Random(seed)
    by_ht: dict[tuple[int, int], Counter] = defaultdict(Counter)
    by_t: dict[int, Counter] = defaultdict(Counter)
    by_h: dict[int, Counter] = defaultdict(Counter)
    for paras in real_folios.values():
        for par in paras:
            for ln in par:
                for w in ln:
                    h, t = split_ht17(w)
                    by_ht[(h, t)][w] += 1
                    by_h[h][w] += 1
                    by_t[t][w] += 1

    # Guarantee every (h, t) cell has at least one synthetic B-like word if rare in real B
    t_ex = {t: TAIL17_NAMES[t] for t in range(17)}
    ht_pool = {}
    for h in range(17):
        for t in range(17):
            cnt = by_ht[(h, t)]
            if cnt:
                ht_pool[(h, t)] = (list(cnt.keys()), list(cnt.values()))
            else:
                # Synthesize a strictly round-trip word landing cleanly in (h, t)
                # by taking a frequent word from h and swapping its suffix cleanly
                base_h = HEAD17_NAMES[h]
                h_str = "" if base_h == "empty" else ("cth" if base_h == "cXh_oth" else ("p" if base_h == "pf_oth" else ("shk" if base_h == "sh_G" else ("chp" if base_h == "ch_pf" else base_h.replace("_", "")))))
                t_cands = {"l_r": ("l", "r"), "am_m": ("am", "m"), "o_dyv": ("o", "ody"), "oth": ("s", "n")}.get(t_ex[t], (t_ex[t],))
                syn = None
                for ts_c in t_cands:
                    for cand in (h_str + ts_c, h_str + "a" + ts_c, h_str + "e" + ts_c, "o" + h_str + ts_c, "q" + h_str + ts_c, h_str + "o" + ts_c):
                        if cand and split_ht17(cand) == (h, t):
                            syn = cand
                            break
                    if syn is not None:
                        break
                assert syn is not None and split_ht17(syn) == (h, t), f"Failed synth for {(h, t)} ({base_h}, {t_ex[t]})"
                ht_pool[(h, t)] = ([syn], [1])
    t_pool = {t: (list(cnt.keys()), list(cnt.values())) for t, cnt in by_t.items()}

    ph = list(range(17)); rng.shuffle(ph)
    pt = list(range(17)); rng.shuffle(pt)
    inv_ph = [0] * 17
    inv_pt = [0] * 17
    for i, v in enumerate(ph):
        inv_ph[v] = i
    for i, v in enumerate(pt):
        inv_pt[v] = i
    sh = (0, rng.randrange(1, 17), rng.randrange(1, 17), rng.randrange(1, 17)) if mode in ("TAIL_AUTOSHIFT", "DIGRAM_WHEEL") else (0, 0, 0, 0)

    ptr = 0

    def fill(struct: dict) -> dict:
        nonlocal ptr
        res = {}
        for fn in sorted(struct.keys()):
            fp = []
            for par in struct[fn]:
                pl = []
                for ln in par:
                    n = len(ln)
                    if mode.startswith("DIGRAM"):
                        lts = stream[ptr : ptr + 2 * n]
                        ptr += 2 * n
                        ws = []
                        st = 0
                        for i in range(n):
                            if mode == "DIGRAM_WHEEL" and i > 0:
                                st = (st + sh[end4(ws[-1])]) % 17
                            hi = inv_ph[(lts[2 * i] + st) % 17]
                            ti = inv_pt[(lts[2 * i + 1] + st) % 17]
                            pool_w, pool_wt = ht_pool[(hi, ti)]
                            ws.append(rng.choices(pool_w, weights=pool_wt, k=1)[0])
                        hs = [split_ht17(w)[0] for w in ws]
                        ts = [split_ht17(w)[1] for w in ws]
                        es = [end4(w) for w in ws]
                        assert decode_line_digram(mode, hs, ts, es, ph, pt, sh) == lts, f"RT FAIL {mode}"
                        pl.append(ws)
                    else:
                        lts = stream[ptr : ptr + n]
                        ptr += n
                        ws = []
                        st = 0
                        for i, lt in enumerate(lts):
                            if mode == "TAIL_AUTOSHIFT" and i > 0:
                                st = (st + sh[end4(ws[-1])]) % 17
                            ti = inv_pt[(lt + st) % 17]
                            pool_w, pool_wt = t_pool[ti]
                            ws.append(rng.choices(pool_w, weights=pool_wt, k=1)[0])
                        hs = [split_ht17(w)[0] for w in ws]
                        ts = [split_ht17(w)[1] for w in ws]
                        es = [end4(w) for w in ws]
                        assert decode_line_1(mode, hs, ts, es, pt, sh) == lts, f"RT FAIL {mode}"
                        pl.append(ws)
                fp.append(pl)
            res[fn] = fp
        return res

    return fill(real_folios), fill(clean_67), ph, pt, sh


# ---------------------------------------------------------------------------
# 5. Strictly Normalized Scorers for `probes.score()` (1-Letter & Digram)
# ---------------------------------------------------------------------------

class HTDecipherRuler:
    """Strictly normalized scorer (`sum_w P(w|ctx) <= 1.0`) for `HEAD`/`TAIL` 1-letter and `DIGRAM_HT`."""

    def __init__(self, mode: str, lm: FastLM, ph: list[int], pt: list[int], sh: tuple[int, int, int, int]) -> None:
        self.mode = mode
        self.lm = lm
        self.ph = list(ph)
        self.pt = list(pt)
        self.sh = sh
        b17 = math.lgamma(18) / math.log(2.0)  # 48.34 b
        bsh = 3.0 * math.log2(17.0)  # 12.26 b
        if mode == "DIGRAM_DIRECT":
            self.param_bits = 2.0 * b17
        elif mode == "DIGRAM_WHEEL":
            self.param_bits = 2.0 * b17 + bsh
        elif mode.endswith("AUTOSHIFT"):
            self.param_bits = b17 + bsh
        elif mode.startswith("NULL"):
            self.param_bits = 0.0
        else:
            self.param_bits = b17

        self.char_m = probes.CharTrigramModel()
        self.c_bin: dict[object, Counter] = defaultdict(Counter)
        self.t_bin: Counter = Counter()
        self.tot = 0
        self._fc: dict[object, Counter] = defaultdict(Counter)
        self._ft: Counter = Counter()

    def _bin_of(self, h: int, t: int):
        if self.mode.startswith("DIGRAM") or self.mode == "NULL_HT":
            return (h, t)
        return h if self.mode.startswith("HEAD") or self.mode == "NULL_H" else t

    def fit(self, train_folios: dict) -> None:
        ws = []
        self.c_bin.clear()
        self.t_bin.clear()
        self.tot = 0
        for paras in train_folios.values():
            for par in paras:
                for ln in par:
                    for w in ln:
                        ws.append(w)
                        h, t = split_ht17(w)
                        bk = self._bin_of(h, t)
                        self.c_bin[bk][w] += 1
                        self.t_bin[bk] += 1
                        self.tot += 1
        self.char_m.fit_strings(ws)

    def begin_folio(self, _folio: str) -> None:
        self._fc.clear()
        self._ft.clear()

    def line_probs(self, line: list[str], **_kwargs) -> list[float]:
        hs = [split_ht17(w)[0] for w in line]
        ts = [split_ht17(w)[1] for w in line]
        es = [end4(w) for w in line]
        out = []

        if self.mode.startswith("NULL"):
            n_bins = 289.0 if self.mode == "NULL_HT" else 17.0
            for w, h, t in zip(line, hs, ts):
                bk = self._bin_of(h, t)
                p_bin = (self.t_bin[bk] + 1.0) / (self.tot + n_bins)
                p_w = self._emit_prob(bk, w)
                out.append(max(min(p_bin * p_w, 1.0), 1e-300))
            return out

        if self.mode.startswith("DIGRAM"):
            lts = decode_line_digram(self.mode, hs, ts, es, self.ph, self.pt, self.sh)
            p2 = p1 = None
            for i, (w, h, t) in enumerate(zip(line, hs, ts)):
                a, b = lts[2 * i], lts[2 * i + 1]
                pa = self.lm.p1[a] if p1 is None else (self.lm.p2[p1][a] if p2 is None else self.lm.p3[p2][p1][a])
                pb = self.lm.p2[a][b] if p1 is None else self.lm.p3[p1][a][b]
                p2, p1 = a, b
                p_w = self._emit_prob((h, t), w)
                out.append(max(min(pa * pb * p_w, 1.0), 1e-300))
            return out

        perm = self.ph if self.mode.startswith("HEAD") else self.pt
        lts = decode_line_1(self.mode, hs, ts, es, perm, self.sh)
        p2 = p1 = None
        for w, h, t, lt in zip(line, hs, ts, lts):
            p_lt = self.lm.p1[lt] if p1 is None else (self.lm.p2[p1][lt] if p2 is None else self.lm.p3[p2][p1][lt])
            p2, p1 = p1, lt
            bk = self._bin_of(h, t)
            p_w = self._emit_prob(bk, w)
            out.append(max(min(p_lt * p_w, 1.0), 1e-300))
        return out

    def _emit_prob(self, bk, w: str) -> float:
        p_cw = self.char_m.prob(w)
        ac = max(3.0, 0.06 * len(self.c_bin[bk]))
        p_s = (self.c_bin[bk][w] + ac * p_cw) / (self.t_bin[bk] + ac)
        ft = self._ft[bk]
        if ft > 0:
            lam = min(0.14, ft / (ft + 30.0) * 0.14)
            p_f = (self._fc[bk][w] + 1.0 * p_s) / (ft + 1.0)
            p_res = (1.0 - lam) * p_s + lam * p_f
        else:
            p_res = p_s
        self._fc[bk][w] += 1
        self._ft[bk] += 1
        return p_res


def perm_match(rec: list[int], true: list[int]) -> int:
    return max(sum((rec[i] - true[i]) % 17 == off for i in range(17)) for off in range(17))


def main() -> None:
    print("=" * 124)
    print("M109: MULTI-LANGUAGE (LAT/ITA/GER) & 2-LETTER-PER-WORD (`DIGRAM_HT`) BLIND DECIPHERING UNDER `probes.score`")
    print("=" * 124)

    lms: dict[str, FastLM] = {}
    streams: dict[str, list[int]] = {}
    for lang in ("LAT", "ITA", "GER"):
        st = load_lang_stream(lang, 120000)
        lms[lang] = FastLM(st[:45000])
        streams[lang] = st[45000:]
        ref_lns = [st[45000 + i : 45000 + i + 12] for i in range(0, 9600, 12)]
        h_ref = -score_stream_ll(ref_lns, lms[lang]) / 9600.0
        print(f"  [{lang}] Period 17-letter 3-gram entropy ref: {h_ref:.3f} b/letter (2-letter/word ~ {2*h_ref:.2f} b/w)")

    real_b = probes._as_folio_dict(harness.load_b("zl"))
    clean_67 = probes.load_clean_prose_67()

    print("\n--- 1. Blind Solver Calibration on 100%-RT Planted B-Shaped Latin Ciphers (TAIL17 & 2-Letter DIGRAM_HT) ---")
    for mi, mode in enumerate(("TAIL_DIRECT", "DIGRAM_DIRECT", "DIGRAM_WHEEL")):
        fol_p, cl_p, t_ph, t_pt, t_sh = build_planted(mode, real_b, clean_67, streams["LAT"], seed=10910 + mi)
        odd_n, even_n = harness.odd_even_split(fol_p)
        odd_f = {f: fol_p[f] for f in odd_n if f not in ("f66r", "f85r1")}
        even_f = {f: fol_p[f] for f in even_n}

        r_bl = probes.score(probes.BaselineRulerModel(), by_folio=fol_p, clean_pages=cl_p)
        null_mode = "NULL_HT" if mode.startswith("DIGRAM") else "NULL_T"
        r_nu = probes.score(HTDecipherRuler(null_mode, lms["LAT"], list(range(17)), list(range(17)), (0, 0, 0, 0)), by_folio=fol_p, clean_pages=cl_p)

        if mode.startswith("DIGRAM"):
            r_ph, r_pt, r_sh, tr_h = solve_digram(mode, odd_f, lms["LAT"], restarts=8, steps=1200, seed=10920 + mi)
            ev_h = -fast_ll_digram(mode, extract_ht_lines(even_f), r_ph, r_pt, r_sh, lms["LAT"]) / (2 * sum(len(x[0]) for x in extract_ht_lines(even_f)))
            r_dc = probes.score(HTDecipherRuler(mode, lms["LAT"], r_ph, r_pt, r_sh), by_folio=fol_p, clean_pages=cl_p)
            km = f"H={perm_match(r_ph, t_ph):2d}/17 T={perm_match(r_pt, t_pt):2d}/17"
        else:
            r_pt, r_sh, tr_h = solve_1letter(mode, odd_f, lms["LAT"], restarts=8, steps=700, seed=10920 + mi)
            r_ph = list(range(17))
            ev_h = -fast_ll_1(mode, extract_ht_lines(even_f), r_pt, r_sh, lms["LAT"]) / sum(len(x[0]) for x in extract_ht_lines(even_f))
            r_dc = probes.score(HTDecipherRuler(mode, lms["LAT"], r_ph, r_pt, r_sh), by_folio=fol_p, clean_pages=cl_p)
            km = f"T={perm_match(r_pt, t_pt):2d}/17         "

        print(
            f"  PLANT {mode:13s} | {km} | H tr={tr_h:.3f} ev={ev_h:.3f} | "
            f"EVEN: Base={r_bl['even_mdl']:6.3f} Null={r_nu['even_mdl']:6.3f} Solv={r_dc['even_mdl']:6.3f} "
            f"(dBase={r_dc['even_mdl']-r_bl['even_mdl']:+.3f}, dNull={r_dc['even_mdl']-r_nu['even_mdl']:+.3f}) | "
            f"67-CLN dNull={r_dc['clean']['mdl']-r_nu['clean']['mdl']:+.3f}"
        )

    print("\n--- 2. Real Currier B (`ZL` & `IT`) Across 3 Period Languages (`LAT`, `ITA`, `GER`): 1-Letter & 2-Letter Digram ---")
    sample_ln = clean_67["f66r"][0][0]
    s_hs = [split_ht17(w)[0] for w in sample_ln]
    s_ts = [split_ht17(w)[1] for w in sample_ln]
    s_es = [end4(w) for w in sample_ln]

    for rd in ("zl", "it"):
        folios = probes._as_folio_dict(harness.load_b(rd))
        odd_n, even_n = harness.odd_even_split(folios)
        odd_f = {f: folios[f] for f in odd_n if f not in ("f66r", "f85r1")}
        even_f = {f: folios[f] for f in even_n}
        ev_lines = extract_ht_lines(even_f)
        n_ev_w = sum(len(x[0]) for x in ev_lines)

        r_bl = probes.score(probes.BaselineRulerModel(), reading=rd)
        r_nh = probes.score(HTDecipherRuler("NULL_H", lms["LAT"], list(range(17)), list(range(17)), (0, 0, 0, 0)), reading=rd)
        r_nt = probes.score(HTDecipherRuler("NULL_T", lms["LAT"], list(range(17)), list(range(17)), (0, 0, 0, 0)), reading=rd)
        r_nht = probes.score(HTDecipherRuler("NULL_HT", lms["LAT"], list(range(17)), list(range(17)), (0, 0, 0, 0)), reading=rd)
        print(
            f"\n  [{rd.upper()} BASELINES] Base={r_bl['even_mdl']:.3f} (67={r_bl['clean']['mdl']:.3f}) | "
            f"Null_H={r_nh['even_mdl']:.3f} | Null_T={r_nt['even_mdl']:.3f} | Null_HT={r_nht['even_mdl']:.3f} (67={r_nht['clean']['mdl']:.3f})"
        )

        # (a) 1-letter HEAD & TAIL across LAT, ITA, GER
        for lang in ("LAT", "ITA", "GER"):
            lm = lms[lang]
            for mode, r_nu in (("HEAD_DIRECT", r_nh), ("TAIL_DIRECT", r_nt), ("TAIL_AUTOSHIFT", r_nt)):
                # Skip HEAD_DIRECT+LAT on ZL since M108 already tested CORE17+LAT, still fast (~2s) so run all for complete matrix!
                rp, rsh, tr_h = solve_1letter(mode, odd_f, lm, restarts=6, steps=600, seed=10960)
                ev_h = -fast_ll_1(mode, ev_lines, rp, rsh, lm) / n_ev_w
                ph_arg = rp if mode.startswith("HEAD") else list(range(17))
                pt_arg = rp if mode.startswith("TAIL") else list(range(17))
                r_dc = probes.score(HTDecipherRuler(mode, lm, ph_arg, pt_arg, rsh), reading=rd)
                print(
                    f"  {rd.upper()} {lang} {mode:14s} | H tr={tr_h:.3f} ev={ev_h:.3f} | "
                    f"EVEN={r_dc['even_mdl']:6.3f} (dBase={r_dc['even_mdl']-r_bl['even_mdl']:+.3f}, dNull={r_dc['even_mdl']-r_nu['even_mdl']:+.3f}) | "
                    f"67-CLN dNull={r_dc['clean']['mdl']-r_nu['clean']['mdl']:+.3f} | sh={rsh}"
                )

        # (b) 2-letter DIGRAM_DIRECT & DIGRAM_WHEEL across LAT, ITA, GER
        for lang in ("LAT", "ITA", "GER"):
            lm = lms[lang]
            for mode in ("DIGRAM_DIRECT", "DIGRAM_WHEEL"):
                r_ph, r_pt, r_sh, tr_h = solve_digram(mode, odd_f, lm, restarts=8, steps=1200, seed=10980)
                ev_h = -fast_ll_digram(mode, ev_lines, r_ph, r_pt, r_sh, lm) / (2 * n_ev_w)
                r_dc = probes.score(HTDecipherRuler(mode, lm, r_ph, r_pt, r_sh), reading=rd)
                print(
                    f"  {rd.upper()} {lang} {mode:14s} | H tr={tr_h:.3f} ev={ev_h:.3f} | "
                    f"EVEN={r_dc['even_mdl']:6.3f} (dBase={r_dc['even_mdl']-r_bl['even_mdl']:+.3f}, dNull={r_dc['even_mdl']-r_nht['even_mdl']:+.3f}) | "
                    f"67-CLN dNull={r_dc['clean']['mdl']-r_nht['clean']['mdl']:+.3f} | sh={r_sh}"
                )
                if rd == "zl" and mode == "DIGRAM_DIRECT":
                    lts = decode_line_digram(mode, s_hs, s_ts, s_es, r_ph, r_pt, r_sh)
                    print(f"      f66r.50 ({lang} 2-let/w) -> {''.join(FOLD17_LETTERS[x] for x in lts)}")


def run_wheel_only() -> None:
    lms, streams = {}, {}
    for lang in ("LAT", "ITA", "GER"):
        st = load_lang_stream(lang, 120000)
        lms[lang], streams[lang] = FastLM(st[:45000]), st[45000:]
    real_b = probes._as_folio_dict(harness.load_b("zl"))
    clean_67 = probes.load_clean_prose_67()
    print("\n--- 3. Two-Phase DIGRAM_WHEEL Re-Test (Warm-Start i=0 + Independent i=1 Shifts) ---")
    fol_p, cl_p, t_ph, t_pt, t_sh = build_planted("DIGRAM_WHEEL", real_b, clean_67, streams["LAT"], seed=10912)
    odd_n, even_n = harness.odd_even_split(fol_p)
    odd_f = {f: fol_p[f] for f in odd_n if f not in ("f66r", "f85r1")}
    even_f = {f: fol_p[f] for f in even_n}
    r_bl = probes.score(probes.BaselineRulerModel(), by_folio=fol_p, clean_pages=cl_p)
    r_nu = probes.score(HTDecipherRuler("NULL_HT", lms["LAT"], list(range(17)), list(range(17)), (0, 0, 0, 0)), by_folio=fol_p, clean_pages=cl_p)
    r_ph, r_pt, r_sh, tr_h = solve_digram("DIGRAM_WHEEL", odd_f, lms["LAT"], restarts=12, steps=1200, seed=10922)
    ev_l = extract_ht_lines(even_f)
    ev_h = -fast_ll_digram("DIGRAM_WHEEL", ev_l, r_ph, r_pt, r_sh, lms["LAT"]) / (2 * sum(len(x[0]) for x in ev_l))
    r_dc = probes.score(HTDecipherRuler("DIGRAM_WHEEL", lms["LAT"], r_ph, r_pt, r_sh), by_folio=fol_p, clean_pages=cl_p)
    print(
        f"  PLANT DIGRAM_WHEEL  | H={perm_match(r_ph, t_ph):2d}/17 T={perm_match(r_pt, t_pt):2d}/17 sh={r_sh} (true={t_sh}) | "
        f"H tr={tr_h:.3f} ev={ev_h:.3f} | EVEN Base={r_bl['even_mdl']:.3f} Null={r_nu['even_mdl']:.3f} Solv={r_dc['even_mdl']:.3f} "
        f"(dBase={r_dc['even_mdl']-r_bl['even_mdl']:+.3f}, dNull={r_dc['even_mdl']-r_nu['even_mdl']:+.3f}) | "
        f"67-CLN dNull={r_dc['clean']['mdl']-r_nu['clean']['mdl']:+.3f}"
    )
    for rd in ("zl", "it"):
        folios = probes._as_folio_dict(harness.load_b(rd))
        odd_n, even_n = harness.odd_even_split(folios)
        odd_f = {f: folios[f] for f in odd_n if f not in ("f66r", "f85r1")}
        even_f = {f: folios[f] for f in even_n}
        ev_l = extract_ht_lines(even_f)
        r_bl = probes.score(probes.BaselineRulerModel(), reading=rd)
        r_nu = probes.score(HTDecipherRuler("NULL_HT", lms["LAT"], list(range(17)), list(range(17)), (0, 0, 0, 0)), reading=rd)
        for lang in ("LAT", "ITA", "GER"):
            r_ph, r_pt, r_sh, tr_h = solve_digram("DIGRAM_WHEEL", odd_f, lms[lang], restarts=12, steps=1200, seed=10982)
            ev_h = -fast_ll_digram("DIGRAM_WHEEL", ev_l, r_ph, r_pt, r_sh, lms[lang]) / (2 * sum(len(x[0]) for x in ev_l))
            r_dc = probes.score(HTDecipherRuler("DIGRAM_WHEEL", lms[lang], r_ph, r_pt, r_sh), reading=rd)
            print(
                f"  {rd.upper()} {lang} DIGRAM_WHEEL | H tr={tr_h:.3f} ev={ev_h:.3f} | "
                f"EVEN={r_dc['even_mdl']:.3f} (dBase={r_dc['even_mdl']-r_bl['even_mdl']:+.3f}, dNull={r_dc['even_mdl']-r_nu['even_mdl']:+.3f}) | "
                f"67-CLN dNull={r_dc['clean']['mdl']-r_nu['clean']['mdl']:+.3f} | sh={r_sh}"
            )


if __name__ == "__main__":
    if "--wheel-only" in sys.argv:
        run_wheel_only()
    else:
        main()
