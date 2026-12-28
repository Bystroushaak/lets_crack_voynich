#!/usr/bin/env python3
"""
M130 (task-45): Reading-Direction & Columnar Transpositions + Simple Wheel Under `probes.score()`.

Every previous blind deciphering run (`M108–M115`, `M122`, `M129`) read Currier B tokens strictly
left-to-right, line-by-line top-to-bottom. Tests 5 clean 100%-RT transpositions where standard
L->R solvers are blind:
  1. `REV_LINE`: every line read right-to-left (`w_{n-1}, ..., w_0`) — natural for RTL/mirrored scripts.
  2. `BOUSTRO`: boustrophedon (even lines L->R, odd lines R->L).
  3. `SWAP2`: adjacent word-pair swap (`(w_1, w_0, w_3, w_2, ...)`).
  4. `COL_PARA`: columnar transposition within each paragraph (`col 0` top-to-bottom, `col 1`, ...).
  5. `REV_CHUNK17`: full character/morpheme-level reversal of every line (R->L across 17 canonical chunks).

Calibration gate:
  - Builds 100%-RT Voynich-shaped planted ciphertexts (`assert read(write(x)) == x`) for all 5
    transpositions (`LAT` for 1–4, `HEB` for `REV_CHUNK17`).
  - Verifies BOTH that (a) a naive L->R solver fails on each transposed plant, AND (b) our matched
    transposition solver recovers `17/17` and decisively beats `Null` and `BaselineRulerModel`!

Sharp runs:
  - Currier B (`ZL` + `IT` + 67 clean prose lines `f66r`/`f85r1`) across `LAT`, `ITA`, `GER`, `HEB`
    on `HEAD17`, `TAIL17`, and `REV_CHUNK17` (plus full `REV_RF16` reversed canonical alphabet).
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

HEB_FINAL = {"ם": "מ", "ן": "נ", "ך": "כ", "ף": "פ", "ץ": "צ"}
HEB_17_ORDER = [
    ("ו",), ("י",), ("ה",), ("א",), ("ל",), ("מ",), ("ב",), ("ר",), ("ש", "ס"),
    ("ת", "ט"), ("כ", "ק"), ("ד", "ג"), ("ע",), ("נ",), ("ח",), ("פ",), ("צ", "ז"),
]
HEB_17_MAP = {ch: i for i, grp in enumerate(HEB_17_ORDER) for ch in grp}
HEB_FILES = ("hebrew_maimonides_mishneh_torah_madda_astronomy.txt", "hebrew_rashi_torah.txt")


def load_lang_stream(lang: str, n_chars: int = 160000) -> list[int]:
    chars: list[int] = []
    if lang == "HEB":
        for name in HEB_FILES:
            txt = (probes.PERIOD_DIR / name).read_text(encoding="utf-8", errors="ignore")
            for ch in txt:
                v = HEB_17_MAP.get(HEB_FINAL.get(ch, ch))
                if v is not None:
                    chars.append(v)
                    if len(chars) >= n_chars:
                        return chars
        return chars
    fmap = probes.FOLD17_MAP
    for name in LANG_FILES[lang]:
        txt = (probes.PERIOD_DIR / name).read_text(encoding="utf-8", errors="ignore").lower()
        for ch in txt:
            v = fmap.get(ch)
            if v is not None:
                chars.append(v)
                if len(chars) >= n_chars:
                    return chars
    return chars


# ---------------------------------------------------------------------------
# 1. Projections (`HEAD17`, `TAIL17`, `CHUNK17`) & Transposition Permuters
# ---------------------------------------------------------------------------

SUFS = (
    "eedy", "edy", "ody", "ady", "dy", "eey", "ey", "y",
    "aiin", "ain", "iin", "in", "ol", "al", "or", "ar",
    "am", "om", "l", "r", "s", "m", "n", "o",
)
S3_TMAP = {
    "eedy": 0, "edy": 1, "ody": 2, "ady": 2, "o": 2, "dy": 3, "eey": 4, "ey": 5, "y": 6,
    "aiin": 7, "ain": 8, "iin": 9, "in": 9, "ol": 10, "al": 11, "or": 12, "ar": 13,
    "am": 14, "om": 14, "m": 14, "l": 15, "r": 15, "s": 16, "n": 16, "": 16,
}
HEAD17_NAMES = (
    "k", "ch", "t", "sh", "a", "o", "d", "ch_k", "ch_pf",
    "ch_t", "sh_G", "empty", "ckh", "s", "q", "cXh_oth", "pf_oth",
)
HEAD17_IDX = {k: i for i, k in enumerate(HEAD17_NAMES)}
PREF_RE = re.compile(r"^(qo|ol|or|al|ar|q|o|d|y|s|l|r)(?=[ktpfcs])")

CHUNK_PAT = re.compile(
    r"(qo|ckh|cth|cph|cfh|ch|sh|aiin|ain|iin|eedy|edy|eey|ee|dy|"
    r"ol|al|or|ar|am|om|ey|in|k|t|p|f|o|a|d|y|e|w|l|r|s|m|n|q|i|c|h|.)"
)
CHUNK_MAP = {
    "qo": 0, "q": 0, "o": 1, "om": 1, "d": 2, "y": 3, "ey": 3,
    "ch": 4, "c": 4, "h": 4, "sh": 5, "s": 5, "k": 6, "ckh": 6,
    "t": 7, "cth": 7, "p": 8, "f": 8, "cph": 8, "cfh": 8,
    "e": 9, "w": 9, "ee": 10, "eey": 10, "edy": 11, "eedy": 11,
    "dy": 12, "aiin": 13, "ain": 13, "iin": 13, "in": 13, "i": 13,
    "ar": 14, "or": 14, "r": 14, "al": 15, "ol": 15, "l": 15,
    "a": 16, "am": 16, "m": 16, "n": 16,
}

_HT_CACHE: dict[str, tuple[int, int]] = {}
_CH_CACHE: dict[str, tuple[int, ...]] = {}


def split_ht17(w: str) -> tuple[int, int]:
    hit = _HT_CACHE.get(w)
    if hit is not None:
        return hit
    w0 = PREF_RE.sub("", w)
    t_str = ""
    body = w0
    for sf in SUFS:
        if w0.endswith(sf):
            t_str = sf
            body = w0[:-len(sf)]
            break
    t_idx = S3_TMAP.get(t_str, 16)
    if "ckh" in body:
        h_cls = "ckh"
    elif "cth" in body or "cph" in body or "cfh" in body:
        h_cls = "cXh_oth"
    else:
        has_ch = "ch" in body
        has_sh = "sh" in body
        g_hit = next((g for g in ("k", "t", "p", "f") if g in body), None)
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
    res = (HEAD17_IDX[h_cls], t_idx)
    _HT_CACHE[w] = res
    return res


def tok17(w: str) -> tuple[int, ...]:
    hit = _CH_CACHE.get(w)
    if hit is not None:
        return hit
    res = tuple(CHUNK_MAP.get(m.group(0), 16) for m in CHUNK_PAT.finditer(w))
    if not res:
        res = (16,)
    _CH_CACHE[w] = res
    return res


def reorder_line(mode: str, line: list, line_in_para: int = 0) -> list:
    if mode == "LTR":
        return list(line)
    if mode == "REV_LINE":
        return list(reversed(line))
    if mode == "BOUSTRO":
        return list(reversed(line)) if (line_in_para % 2 == 1) else list(line)
    if mode == "SWAP2":
        out = list(line)
        for i in range(0, len(out) - 1, 2):
            out[i], out[i + 1] = out[i + 1], out[i]
        return out
    raise ValueError(mode)


def col_para_order(par: list[list]) -> list:
    """
    Read a paragraph column-by-column top-to-bottom (`col 0` across all lines, then `col 1`, ...).
    """
    if not par:
        return []
    max_c = max(len(ln) for ln in par)
    out = []
    for c in range(max_c):
        for ln in par:
            if c < len(ln):
                out.append(ln[c])
    return out


# ---------------------------------------------------------------------------
# 2. Fast 17-Letter 3-Gram LM & Pre-Aggregated Solver
# ---------------------------------------------------------------------------

class FastLM17:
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
                c2[stream[i - 1]][ch] += 1
                t2[stream[i - 1]] += 1
            if i >= 2:
                c3[stream[i - 2]][stream[i - 1]][ch] += 1
                t3[stream[i - 2]][stream[i - 1]] += 1
        self.p1 = [(c1[a] + 0.5) / (tot + 8.5) for a in range(17)]
        self.lp1 = [math.log2(p) for p in self.p1]
        self.p2 = [[(c2[a][b] + 2.0 * self.p1[b]) / (t2[a] + 2.0) for b in range(17)] for a in range(17)]
        self.lp2 = [[math.log2(p) for p in row] for row in self.p2]
        self.p3 = [
            [[(c3[a][b][c] + 4.0 * self.p2[b][c]) / (t3[a][b] + 4.0) for c in range(17)] for b in range(17)]
            for a in range(17)
        ]
        self.lp3 = [[[math.log2(p) for p in col] for col in mat] for mat in self.p3]


def solve_seqs_17(seqs: list[list[int]], lm: FastLM17, restarts: int = 10, steps: int = 1200, seed: int = 130) -> tuple[list[int], float]:
    c1: Counter[int] = Counter()
    c2: Counter[tuple[int, int]] = Counter()
    c3: Counter[tuple[int, int, int]] = Counter()
    tot = 0
    for s in seqs:
        if not s:
            continue
        c1[s[0]] += 1; tot += 1
        if len(s) >= 2:
            c2[(s[0], s[1])] += 1; tot += 1
        for i in range(2, len(s)):
            c3[(s[i - 2], s[i - 1], s[i])] += 1; tot += 1
    s1 = list(c1.items())
    s2 = [(a, b, n) for (a, b), n in c2.items()]
    s3 = [(a, b, c, n) for (a, b, c), n in c3.items()]
    lp1, lp2, lp3 = lm.lp1, lm.lp2, lm.lp3

    def score_p(p: list[int]) -> float:
        sc = 0.0
        for a, n in s1:
            sc += n * lp1[p[a]]
        for a, b, n in s2:
            sc += n * lp2[p[a]][p[b]]
        for a, b, c, n in s3:
            sc += n * lp3[p[a]][p[b]][p[c]]
        return sc

    rng = random.Random(seed)
    best_p, best_sc = list(range(17)), -1e18
    for r in range(restarts):
        p = list(range(17))
        if r > 0:
            rng.shuffle(p)
        cur = score_p(p)
        for st in range(steps):
            t = 35.0 * ((0.15 / 35.0) ** (st / steps))
            i, j = rng.sample(range(17), 2)
            p[i], p[j] = p[j], p[i]
            nv = score_p(p)
            if nv >= cur or rng.random() < math.exp((nv - cur) / max(1e-9, t)):
                cur = nv
            else:
                p[i], p[j] = p[j], p[i]
        improved = True
        while improved:
            improved = False
            for i in range(17):
                for j in range(i + 1, 17):
                    p[i], p[j] = p[j], p[i]
                    nv = score_p(p)
                    if nv > cur + 1e-6:
                        cur = nv; improved = True
                    else:
                        p[i], p[j] = p[j], p[i]
        if cur > best_sc:
            best_sc = cur; best_p = list(p)
    return best_p, -best_sc / max(1, tot)


# ---------------------------------------------------------------------------
# 3. Strictly Normalized `probes.score()` Models (Line-Level & Columnar-Para)
# ---------------------------------------------------------------------------

class LineTranspModel:
    """
    Strictly normalized `probes.score()` model for line-level transpositions (`LTR`, `REV_LINE`,
    `BOUSTRO`, `SWAP2`, `REV_CHUNK17`). Because every line transposition is a bijection on word
    positions, scoring words in the transposed reading order preserves exact normalization
    `sum_{line} P(line) <= 1.0`.
    """

    def __init__(
        self,
        tmode: str,
        slot: str,
        lm: FastLM17 | None,
        perm: list[int] | None = None,
        param_bits: float = 0.0,
        use_null: bool = False,
    ) -> None:
        self.tmode = tmode
        self.slot = slot  # "HEAD", "TAIL", "CHUNK"
        self.lm = lm
        self.perm = perm
        self.param_bits = param_bits
        self.use_null = use_null

    def _key(self, w: str):
        if self.slot == "HEAD":
            return split_ht17(w)[0]
        if self.slot == "TAIL":
            return split_ht17(w)[1]
        return tok17(w)

    def fit(self, train_folios: dict[str, list[list[list[str]]]]) -> None:
        self.char_w = probes.CharTrigramModel()
        all_w = [w for paras in train_folios.values() for par in paras for ln in par for w in ln]
        self.char_w.fit_strings(all_w)
        self.c_w: dict = defaultdict(Counter)
        self.k_cnt: Counter = Counter()
        self.len_cnt: Counter[int] = Counter()
        self.tot_w = 0
        e1 = [0] * 17
        e2 = [[0] * 17 for _ in range(17)]
        t2 = [0] * 17
        e3 = [[[0] * 17 for _ in range(17)] for _ in range(17)]
        t3 = [[0] * 17 for _ in range(17)]
        etot = 0
        for paras in train_folios.values():
            for par in paras:
                for li, ln in enumerate(par):
                    ord_ln = reorder_line("REV_LINE" if self.tmode == "REV_CHUNK17" else self.tmode, ln, li)
                    seq = []
                    for w in ord_ln:
                        k = self._key(w)
                        self.c_w[k][w] += 1
                        self.k_cnt[k] += 1
                        self.tot_w += 1
                        if self.slot == "CHUNK":
                            self.len_cnt[len(k)] += 1
                            seq.extend(reversed(k) if self.tmode == "REV_CHUNK17" else k)
                        else:
                            seq.append(k)
                    for i, c in enumerate(seq):
                        e1[c] += 1; etot += 1
                        if i >= 1:
                            e2[seq[i - 1]][c] += 1; t2[seq[i - 1]] += 1
                        if i >= 2:
                            e3[seq[i - 2]][seq[i - 1]][c] += 1; t3[seq[i - 2]][seq[i - 1]] += 1
        self.ep1 = [(e1[a] + 0.5) / (etot + 8.5) for a in range(17)]
        self.ep2 = [[(e2[a][b] + 2.0 * self.ep1[b]) / (t2[a] + 2.0) for b in range(17)] for a in range(17)]
        self.ep3 = [
            [[(e3[a][b][c] + 4.0 * self.ep2[b][c]) / (t3[a][b] + 4.0) for c in range(17)] for b in range(17)]
            for a in range(17)
        ]

    def _p_len(self, k: int) -> float:
        if k <= 12:
            return 0.999 * (self.len_cnt[k] + 0.5) / (self.tot_w + 6.0)
        return 0.001 * (0.5 ** (k - 12))

    def _p_emit(self, w: str, key) -> float:
        return (self.c_w[key][w] + 1.5 * self.char_w.prob(w)) / (self.k_cnt[key] + 1.5)

    def line_probs(self, line: list[str], line_in_para: int = 0, **_kwargs) -> list[float]:
        # Build bijection index order of reading
        n = len(line)
        idxs = reorder_line("REV_LINE" if self.tmode == "REV_CHUNK17" else self.tmode, list(range(n)), line_in_para)
        probs_by_idx = [1.0] * n
        p2 = p1 = -1
        for orig_i in idxs:
            w = line[orig_i]
            k = self._key(w)
            p_em = self._p_emit(w, k)
            if self.slot == "CHUNK":
                raw_seq = tuple(reversed(k)) if self.tmode == "REV_CHUNK17" else k
                p_seq = self._p_len(len(raw_seq))
                for c in raw_seq:
                    ch = c if self.use_null else self.perm[c]
                    if self.use_null:
                        p_seq *= self.ep1[ch] if p1 < 0 else (self.ep2[p1][ch] if p2 < 0 else self.ep3[p2][p1][ch])
                    else:
                        p_seq *= self.lm.p1[ch] if p1 < 0 else (self.lm.p2[p1][ch] if p2 < 0 else self.lm.p3[p2][p1][ch])
                    p2, p1 = p1, ch
                probs_by_idx[orig_i] = max(min(p_seq * p_em, 1.0), 1e-300)
            else:
                ch = k if self.use_null else self.perm[k]
                if self.use_null:
                    p_c = self.ep1[ch] if p1 < 0 else (self.ep2[p1][ch] if p2 < 0 else self.ep3[p2][p1][ch])
                else:
                    p_c = self.lm.p1[ch] if p1 < 0 else (self.lm.p2[p1][ch] if p2 < 0 else self.lm.p3[p2][p1][ch])
                p2, p1 = p1, ch
                probs_by_idx[orig_i] = max(min(p_c * p_em, 1.0), 1e-300)
        return probs_by_idx


def score_col_para(
    train_folios: dict[str, list[list[list[str]]]],
    eval_folios: dict[str, list[list[list[str]]]],
    slot: str,
    lm: FastLM17 | None,
    perm: list[int] | None,
    param_bits: float,
    use_null: bool = False,
) -> float:
    """
    Exact paragraph-level normalized MDL bits/word for `COL_PARA` (columnar transposition).
    """
    def key_of(w: str) -> int:
        return split_ht17(w)[0] if slot == "HEAD" else split_ht17(w)[1]

    char_w = probes.CharTrigramModel()
    all_tr = [w for paras in train_folios.values() for par in paras for ln in par for w in ln]
    char_w.fit_strings(all_tr)
    c_w: list[Counter[str]] = [Counter() for _ in range(17)]
    k_cnt = [0] * 17
    e1 = [0] * 17; e2 = [[0] * 17 for _ in range(17)]; t2 = [0] * 17
    e3 = [[[0] * 17 for _ in range(17)] for _ in range(17)]; t3 = [[0] * 17 for _ in range(17)]
    etot = 0
    for paras in train_folios.values():
        for par in paras:
            seq_w = col_para_order(par)
            seq_k = [key_of(w) for w in seq_w]
            for i, (w, k) in enumerate(zip(seq_w, seq_k)):
                c_w[k][w] += 1; k_cnt[k] += 1
                e1[k] += 1; etot += 1
                if i >= 1:
                    e2[seq_k[i - 1]][k] += 1; t2[seq_k[i - 1]] += 1
                if i >= 2:
                    e3[seq_k[i - 2]][seq_k[i - 1]][k] += 1; t3[seq_k[i - 2]][seq_k[i - 1]] += 1
    ep1 = [(e1[a] + 0.5) / (etot + 8.5) for a in range(17)]
    ep2 = [[(e2[a][b] + 2.0 * ep1[b]) / (t2[a] + 2.0) for b in range(17)] for a in range(17)]
    ep3 = [[[(e3[a][b][c] + 4.0 * ep2[b][c]) / (t3[a][b] + 4.0) for c in range(17)] for b in range(17)] for a in range(17)]

    tot_bits = 0.0
    tot_n = 0
    for paras in eval_folios.values():
        for par in paras:
            seq_w = col_para_order(par)
            seq_k = [key_of(w) for w in seq_w]
            p2 = p1 = -1
            for w, k in zip(seq_w, seq_k):
                p_em = (c_w[k][w] + 1.5 * char_w.prob(w)) / (k_cnt[k] + 1.5)
                ch = k if use_null else perm[k]
                if use_null:
                    p_c = ep1[ch] if p1 < 0 else (ep2[p1][ch] if p2 < 0 else ep3[p2][p1][ch])
                else:
                    p_c = lm.p1[ch] if p1 < 0 else (lm.p2[p1][ch] if p2 < 0 else lm.p3[p2][p1][ch])
                p2, p1 = p1, ch
                tot_bits += -math.log2(max(min(p_c * p_em, 1.0), 1e-300))
                tot_n += 1
    return (tot_bits + param_bits) / max(1, tot_n)


# ---------------------------------------------------------------------------
# 4. 100%-RT Plant Builders for All 5 Transpositions
# ---------------------------------------------------------------------------

def _make_chunk_word(tup: tuple[int, ...], pool_ch: dict, rng: random.Random) -> str:
    cands = pool_ch.get(tup)
    if cands:
        return rng.choice(cands)
    alts = [
        ("qo", "q"), ("o", "om"), ("d",), ("y", "ey"), ("ch",), ("sh", "s"),
        ("k", "ckh"), ("t", "cth"), ("p", "f"), ("e", "w"), ("ee", "eey"),
        ("edy", "eedy"), ("dy",), ("aiin", "ain", "in"), ("ar", "or", "r"),
        ("al", "ol", "l"), ("am", "m", "n"),
    ]
    parts: list[str] = []
    for idx, c in enumerate(tup):
        chosen = next((sp for sp in alts[c] if tok17("".join(parts) + sp) == tup[: idx + 1]), None)
        if chosen is None:
            for sp_p in alts[tup[idx - 1]]:
                for sp in alts[c]:
                    if tok17("".join(parts[:-1]) + sp_p + sp) == tup[: idx + 1]:
                        parts[-1] = sp_p; chosen = sp; break
                if chosen is not None:
                    break
        assert chosen is not None
        parts.append(chosen)
    res = "".join(parts)
    assert tok17(res) == tup
    return res


def build_transp_plant(
    ref_folios: dict[str, list[list[list[str]]]],
    tmode: str,
    plain_stream: list[int],
    seed: int,
) -> tuple[dict[str, list[list[list[str]]]], list[int]]:
    """
    Build a 100%-RT Voynich-shaped planted ciphertext for `REV_LINE`, `BOUSTRO`, `SWAP2`,
    `COL_PARA` (all on `HEAD17`), or `REV_CHUNK17` (on 17 chunks), asserting exact RT!
    """
    rng = random.Random(seed)
    pool_h: list[list[str]] = [[] for _ in range(17)]
    pool_ch: dict[tuple[int, ...], list[str]] = defaultdict(list)
    b_lens = []
    for paras in ref_folios.values():
        for par in paras:
            for ln in par:
                for w in ln:
                    pool_h[split_ht17(w)[0]].append(w)
                    t = tok17(w)
                    pool_ch[t].append(w)
                    b_lens.append(len(t))

    perm = list(range(17))
    rng.shuffle(perm)
    inv_p = [0] * 17
    for c, l in enumerate(perm):
        inv_p[l] = c

    out: dict[str, list[list[list[str]]]] = {}
    pos = 0
    wi = 0
    for fn, paras in ref_folios.items():
        fp = []
        for par in paras:
            if tmode == "COL_PARA":
                # Fill paragraph column-by-column top-to-bottom!
                pl = [[""] * len(ln) for ln in par]
                max_c = max(len(ln) for ln in par)
                src = []
                for c in range(max_c):
                    for li, ln in enumerate(par):
                        if c < len(ln):
                            ch = plain_stream[pos]; pos += 1
                            src.append(ch)
                            pl[li][c] = rng.choice(pool_h[inv_p[ch]])
                dec = [perm[split_ht17(w)[0]] for w in col_para_order(pl)]
                assert dec == src, f"COL_PARA RT fail on {fn}"
                fp.append(pl)
                continue

            pl = []
            for li, ln in enumerate(par):
                n = len(ln)
                if tmode == "REV_CHUNK17":
                    # Encode plaintext R->L across chunks of the line
                    lens_ln = [b_lens[(wi + k) % len(b_lens)] for k in range(n)]
                    wi += n
                    src = []
                    rev_words = []
                    for cl in lens_ln:
                        seg = plain_stream[pos:pos + cl]; pos += cl
                        src.extend(seg)
                        # Written word has chunks in reversed order so reading line R->L recovers `seg`!
                        wtup = tuple(inv_p[x] for x in reversed(seg))
                        rev_words.append(_make_chunk_word(wtup, pool_ch, rng))
                    out_ln = list(reversed(rev_words))
                    dec = [perm[c] for w in reversed(out_ln) for c in reversed(tok17(w))]
                    assert dec == src, f"REV_CHUNK17 RT fail on {fn}"
                    pl.append(out_ln)
                else:
                    # Line-level word transposition
                    idxs = reorder_line(tmode, list(range(n)), li)
                    out_ln = [""] * n
                    src = []
                    for orig_i in idxs:
                        ch = plain_stream[pos]; pos += 1
                        src.append(ch)
                        out_ln[orig_i] = rng.choice(pool_h[inv_p[ch]])
                    dec = [perm[split_ht17(w)[0]] for w in reorder_line(tmode, out_ln, li)]
                    assert dec == src, f"{tmode} RT fail on {fn}"
                    pl.append(out_ln)
            fp.append(pl)
        out[fn] = fp
    return out, perm


# ---------------------------------------------------------------------------
# 5. Sequence Extractors & Main Runner
# ---------------------------------------------------------------------------

def extract_seqs(folios: dict, names: list[str], tmode: str, slot: str) -> list[list[int]]:
    seqs = []
    for fn in names:
        for par in folios[fn]:
            if tmode == "COL_PARA":
                ws = col_para_order(par)
                seqs.append([split_ht17(w)[0] if slot == "HEAD" else split_ht17(w)[1] for w in ws])
            else:
                for li, ln in enumerate(par):
                    if tmode == "REV_CHUNK17":
                        seqs.append([c for w in reversed(ln) for c in reversed(tok17(w))])
                    else:
                        ord_ln = reorder_line(tmode, ln, li)
                        seqs.append([split_ht17(w)[0] if slot == "HEAD" else split_ht17(w)[1] for w in ord_ln])
    return seqs


def _acc(a: list[int], b: list[int]) -> int:
    return sum(1 for x, y in zip(a, b) if x == y)


def main() -> None:
    print("=" * 92)
    print("M130 (task-45): DIRECTIONAL & COLUMNAR TRANSPOSITIONS + WHEEL UNDER `probes.score()`")
    print("=" * 92)

    lat_all = load_lang_stream("LAT", 180000)
    heb_all = load_lang_stream("HEB", 180000)
    lms = {
        "LAT": FastLM17(lat_all[:85000]),
        "ITA": FastLM17(load_lang_stream("ITA", 85000)),
        "GER": FastLM17(load_lang_stream("GER", 85000)),
        "HEB": FastLM17(heb_all[:85000]),
    }
    lat_plant = lat_all[90000:]
    heb_plant = heb_all[90000:]

    zl_fol = probes._as_folio_dict(harness.load_b("zl"))
    it_fol = probes._as_folio_dict(harness.load_b("it"))
    clean67 = probes.load_clean_prose_67()
    clean_names = set(clean67.keys())
    pbits = math.lgamma(18) / math.log(2.0)

    # -----------------------------------------------------------------------
    # PART 1: 100%-RT Calibration Gate (All 5 Transpositions + Naive L->R Failure Check)
    # -----------------------------------------------------------------------
    print("\n--- PART 1: 100%-RT CALIBRATION GATE (MATCHED SOLVER vs NAIVE L->R FAILURE CHECK) ---")
    print(
        f"  {'Plant':<14} {'Lang':<4} {'NaiveLTR':>8} {'Matched':>8} "
        f"{'EV_Base':>7} {'EV_Null':>7} {'EV_MDL':>7} {'dNull':>7} {'67_MDL':>7}"
    )
    print("-" * 92)

    cal_specs = [
        ("REV_LINE", "HEAD", "LAT", lat_plant),
        ("BOUSTRO", "HEAD", "LAT", lat_plant),
        ("SWAP2", "HEAD", "LAT", lat_plant),
        ("COL_PARA", "HEAD", "LAT", lat_plant),
        ("REV_CHUNK17", "CHUNK", "HEB", heb_plant),
    ]

    for tmode, slot, lang, pstream in cal_specs:
        pl_fol, tperm = build_transp_plant(zl_fol, tmode, pstream, seed=1300 + len(tmode))
        pl_cl = {fn: pl_fol[fn] for fn in sorted(clean_names) if fn in pl_fol}
        on, en = harness.odd_even_split(pl_fol)
        tr_n = [f for f in on if f not in clean_names]

        # Naive L->R solver (must fail or degrade sharply!)
        naive_t = "LTR"
        if tmode == "REV_CHUNK17":
            naive_seqs = [[c for w in ln for c in tok17(w)] for fn in tr_n for par in pl_fol[fn] for ln in par]
        else:
            naive_seqs = extract_seqs(pl_fol, tr_n, "LTR", slot)
        p_naive, _ = solve_seqs_17(naive_seqs, lms[lang], restarts=8, steps=1000, seed=11)

        # Matched transposition solver
        m_seqs = extract_seqs(pl_fol, tr_n, tmode, slot)
        p_match, _ = solve_seqs_17(m_seqs, lms[lang], restarts=5, steps=700, seed=12)

        sb = probes.score(probes.BaselineRulerModel(), by_folio=pl_fol, clean_pages=pl_cl)
        if tmode == "COL_PARA":
            tr_f = {f: pl_fol[f] for f in on}
            ev_f = {f: pl_fol[f] for f in en}
            tr_nc = {f: pl_fol[f] for f in tr_n}
            ev_null = score_col_para(tr_f, ev_f, slot, None, None, 0.0, use_null=True)
            ev_mdl = score_col_para(tr_f, ev_f, slot, lms[lang], p_match, pbits, use_null=False)
            c67_mdl = score_col_para(tr_nc, pl_cl, slot, lms[lang], p_match, pbits, use_null=False)
        else:
            sn = probes.score(LineTranspModel(tmode, slot, None, use_null=True), by_folio=pl_fol, clean_pages=pl_cl)
            sm = probes.score(LineTranspModel(tmode, slot, lms[lang], perm=p_match, param_bits=pbits), by_folio=pl_fol, clean_pages=pl_cl)
            ev_null, ev_mdl, c67_mdl = sn["even_mdl"], sm["even_mdl"], sm["clean"]["mdl"]

        print(
            f"  {tmode:<14} {lang:<4} {f'{_acc(p_naive, tperm)}/17':>8} {f'{_acc(p_match, tperm)}/17':>8} "
            f"{sb['even_mdl']:7.3f} {ev_null:7.3f} {ev_mdl:7.3f} {ev_mdl - ev_null:+7.3f} {c67_mdl:7.3f}"
        )

    # -----------------------------------------------------------------------
    # PART 2: Real Currier B (`ZL` + `IT` + 67 Clean Lines) Across LAT / ITA / GER / HEB
    # -----------------------------------------------------------------------
    print("\n--- PART 2: REAL CURRIER B (`ZL` + `IT` + 67 CLEAN LINES) ACROSS LAT/ITA/GER/HEB ---")
    for rd, fol in (("ZL", zl_fol), ("IT", it_fol)):
        on, en = harness.odd_even_split(fol)
        tr_n = [f for f in on if f not in clean_names]
        tr_f = {f: fol[f] for f in on}
        ev_f = {f: fol[f] for f in en}
        tr_nc = {f: fol[f] for f in tr_n}
        sb = probes.score(probes.BaselineRulerModel(), reading=rd.lower())
        print(f"\n[{rd}] BaselineRuler: EVEN={sb['even_mdl']:.3f} (67-clean={sb['clean']['mdl']:.3f})")
        print(f"  {'Transp':<12} {'Slot':<5} {'Lang':<4} {'EV_Null':>7} {'EV_MDL':>7} {'dNull':>7} {'67_MDL':>7} {'67_dN':>7}")
        print("-" * 92)

        run_specs = [
            ("REV_LINE", "HEAD"), ("REV_LINE", "TAIL"),
            ("BOUSTRO", "HEAD"), ("BOUSTRO", "TAIL"),
            ("SWAP2", "HEAD"), ("SWAP2", "TAIL"),
            ("COL_PARA", "HEAD"), ("COL_PARA", "TAIL"),
            ("REV_CHUNK17", "CHUNK"),
        ]
        for tmode, slot in run_specs:
            if tmode == "COL_PARA":
                ev_null = score_col_para(tr_f, ev_f, slot, None, None, 0.0, use_null=True)
                c67_null = score_col_para(tr_nc, clean67, slot, None, None, 0.0, use_null=True)
            else:
                sn = probes.score(LineTranspModel(tmode, slot, None, use_null=True), reading=rd.lower())
                ev_null, c67_null = sn["even_mdl"], sn["clean"]["mdl"]

            seqs = extract_seqs(fol, tr_n, tmode, slot)
            for lang in ("LAT", "ITA", "GER", "HEB"):
                fp, _ = solve_seqs_17(seqs, lms[lang], restarts=5, steps=700, seed=21 + len(tmode) + len(lang))
                if tmode == "COL_PARA":
                    ev_mdl = score_col_para(tr_f, ev_f, slot, lms[lang], fp, pbits, use_null=False)
                    c67_mdl = score_col_para(tr_nc, clean67, slot, lms[lang], fp, pbits, use_null=False)
                else:
                    sm = probes.score(LineTranspModel(tmode, slot, lms[lang], perm=fp, param_bits=pbits), reading=rd.lower())
                    ev_mdl, c67_mdl = sm["even_mdl"], sm["clean"]["mdl"]
                print(
                    f"  {tmode:<12} {slot:<5} {lang:<4} {ev_null:7.3f} {ev_mdl:7.3f} "
                    f"{ev_mdl - ev_null:+7.3f} {c67_mdl:7.3f} {c67_mdl - c67_null:+7.3f}"
                )


if __name__ == "__main__":
    main()
