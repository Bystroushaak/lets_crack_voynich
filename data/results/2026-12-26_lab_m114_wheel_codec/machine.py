#!/usr/bin/env python3
"""
M114: Wheel-as-Codec — High-Rate Encoding (~9–11 bits / 3–4 letters per Currier B word).

Tests RemoteFox's codec hypothesis ("the wheel acts more like a high-rate encoder/codec where
the cipher is purely the geometry, packing 3–4 letters / ~9–11 bits into each Currier B word
instead of wasting ~70% of word entropy on 1-letter homophones"):

  Part 1 — Model-Free Information-Theoretic Fingerprint (Real B vs 5 100%-RT Codecs):
    Compares Currier B (`ZL` + `IT`) directly against 5 exact 100%-RT codecs over 15th-century
    Latin, Italian, and German:
      - `CODEC_FIXED3_CONT`: fixed 3 letters/word from continuous plaintext into 3 slots (S1,S2,S3)
      - `CODEC_VAR14_CONT`: variable 1–4+ letters/word matching B's exact chunk-length profile
      - `CODEC_WORD1_1`: 1 natural language word -> 1 Voynich word via 17-chunk codec
      - `CODEC_SELFSYNC`: continuous plaintext split into words after delimiter symbols
      - `CODEC_3RING_POS`: 3 distinct positional ring alphabets (`P | M | E`-like) for 3 letters/word
    Measures bits/word, chunk H1/H2/H3, within-word MI, cross-space last->first vs first->last MI
    (`E->P / P->E` asymmetry), Hapax%, TTR1k, and K4 same-vs-diff.

  Part 2 — 100%-RT Calibrated Blind Deciphering Under `probes.score()` (`EVEN` + 67 clean lines):
    (A) Variable-length 1–4+ chunk morpheme codec (`CHUNK17`, mean 2.96 chunks/word ~ 9.5 b/w):
        - `CHUNK17_STREAM`: continuous plaintext stream across spaces (`LAT`, `ITA`, `GER`)
        - `CHUNK17_WORDS`: 1 Currier B word = 1 plaintext word with explicit `#` word boundaries
        - `CHUNK17_WHEEL`: variable-length chunk codec + rotating wheel (`sh[end4]`) between words
    (B) Fixed 3-slot geometric codec (`3SLOT`, 17x17x17 balanced slots = 8.95 b/w, 3 letters/word):
        - `3SLOT_DIRECT`: 3 independent 17-letter permutations `(p1, p2, p3)` (144.9 key bits)
        - `3SLOT_WHEEL`: 3 slots + rotating wheel (`sh[end4]`) between words (157.1 key bits)

Calibration gate:
  All 5 codec families are verified on 100%-RT Currier-B-shaped Latin plants (`assert read(write(x)) == x`)
  and MUST be broken blindly by our solver (exact key recovery & decisive win over both `Null` and
  `BaselineRulerModel` on `probes.score()` EVEN + 67 clean lines) before evaluating real Currier B.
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


def load_lang_stream(lang: str, n_chars: int = 180000) -> list[int]:
    """
    Load 17-letter folded character stream (`0..16`) for a 15th-century period language.
    """
    chars: list[int] = []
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


def load_lang_words(lang: str, n_words: int = 45000) -> list[list[int]]:
    """
    Load 17-letter folded natural-language words for a 15th-century period language.
    """
    words: list[list[int]] = []
    fmap = probes.FOLD17_MAP
    for name in LANG_FILES[lang]:
        txt = (probes.PERIOD_DIR / name).read_text(encoding="utf-8", errors="ignore").lower()
        for raw in re.findall(r"[a-z]+", txt):
            seq = [fmap[c] for c in raw if c in fmap]
            if seq:
                words.append(seq)
                if len(words) >= n_words:
                    return words
    return words


# ---------------------------------------------------------------------------
# 1. Canonical 100%-Coverage Codec Projections: `CHUNK17` & `3SLOT`
# ---------------------------------------------------------------------------

CHUNK_PAT = re.compile(
    r"(qo|ckh|cth|cph|cfh|ch|sh|aiin|ain|iin|eedy|edy|eey|ee|dy|"
    r"ol|al|or|ar|am|om|ey|in|k|t|p|f|o|a|d|y|e|l|r|s|m|n|q|i|c|h|.)"
)
CHUNK_MAP = {
    "qo": 0, "q": 0,
    "o": 1, "om": 1,
    "d": 2,
    "y": 3, "ey": 3,
    "ch": 4, "c": 4, "h": 4,
    "sh": 5, "s": 5,
    "k": 6, "ckh": 6,
    "t": 7, "cth": 7,
    "p": 8, "f": 8, "cph": 8, "cfh": 8,
    "e": 9, "w": 9,
    "ee": 10, "eey": 10,
    "edy": 11, "eedy": 11,
    "dy": 12,
    "aiin": 13, "ain": 13, "iin": 13, "in": 13, "i": 13,
    "ar": 14, "or": 14, "r": 14,
    "al": 15, "ol": 15, "l": 15,
    "a": 16, "am": 16, "m": 16, "n": 16,
}
CHUNK17_CANON = (
    "qo", "o", "d", "y", "ch", "sh", "k", "t", "p",
    "e", "ee", "edy", "dy", "aiin", "ar", "ol", "am",
)

_CHUNK_CACHE: dict[str, tuple[int, ...]] = {}


def tok17(w: str) -> tuple[int, ...]:
    """
    Tokenize a Voynich word left-to-right into 17 canonical wheel morpheme chunks.
    """
    hit = _CHUNK_CACHE.get(w)
    if hit is not None:
        return hit
    res = tuple(CHUNK_MAP.get(m.group(0), 16) for m in CHUNK_PAT.finditer(w))
    if not res:
        res = (16,)
    _CHUNK_CACHE[w] = res
    return res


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
S1_MAP = {
    "qo": 0, "q": 0, "o": 1, "ol": 2, "or": 3, "ar": 3, "l": 4,
    "y": 5, "d": 6, "s": 7, "r": 8, "ch": 9, "sh": 10, "k": 11, "t": 12,
    "p": 13, "f": 13, "ckh": 14, "cth": 14, "cph": 14, "cfh": 14,
    "al": 15, "a": 15, "e": 16, "": 16,
}
S1_RE = re.compile(r"^(qo|ol|or|al|ar|q|o|l|y|d|s|r|ch|sh|ckh|cth|cph|cfh|k|t|p|f|a|e)")

_S3_CACHE: dict[str, tuple[int, int, int]] = {}


def split_3slot(w: str) -> tuple[int, int, int]:
    """
    Split any Voynich word with 100% coverage into 3 balanced 17-class geometric slots `(S1, S2, S3)`.
    """
    hit = _S3_CACHE.get(w)
    if hit is not None:
        return hit
    t_str = ""
    if "w" in w:
        parts_w = w.split("w")
        stem = parts_w[0]
        tail_part = parts_w[-1]
        for sf in SUFS:
            if tail_part == sf:
                t_str = sf
                break
        if len(parts_w) == 3:
            lead = parts_w[0]
            rem = parts_w[1]
            s1 = S1_MAP.get(lead, 16)
            s3 = S3_TMAP.get(t_str, 16)
        else:
            lead = ""
            rem = ""
            s1 = -1
            s3 = S3_TMAP.get(t_str, 16)
    else:
        stem = w
        for sf in SUFS:
            if w.endswith(sf) and len(w) >= len(sf):
                t_str = sf
                stem = w[:-len(sf)]
                break
        s3 = S3_TMAP.get(t_str, 16)
        s1 = -1

    if s1 < 0:
        src = stem if stem else w
        m = S1_RE.match(src)
        lead = m.group(1) if m else ""
        rem = stem[len(lead):] if stem.startswith(lead) else ""
        s1 = S1_MAP.get(lead, 16)

    if not rem:
        s2 = 0
    elif "ckh" in rem:
        s2 = 1
    elif "cth" in rem or "cph" in rem or "cfh" in rem:
        s2 = 2
    elif "ch" in rem and "k" in rem:
        s2 = 3
    elif "ch" in rem and "t" in rem:
        s2 = 4
    elif "ch" in rem:
        s2 = 5
    elif "sh" in rem:
        s2 = 6
    elif "k" in rem:
        s2 = 7
    elif "t" in rem:
        s2 = 8
    elif "p" in rem or "f" in rem:
        s2 = 9
    elif "ee" in rem:
        s2 = 10
    elif "e" in rem:
        s2 = 11
    elif "o" in rem:
        s2 = 12
    elif "d" in rem:
        s2 = 13
    elif "a" in rem:
        s2 = 14
    elif "l" in rem or "r" in rem:
        s2 = 15
    else:
        s2 = 16

    res = (s1, s2, s3)
    _S3_CACHE[w] = res
    return res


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
# 2. Fast 3-Gram Language Models: Continuous Stream (17) & Word-Boundary (18)
# ---------------------------------------------------------------------------

class FastLM17:
    """
    Smoothed 3-gram LM over 17 folded letters (`0..16`).
    """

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


class WordBoundaryLM:
    """
    Strictly normalized 3-gram LM over 17 folded letters (`0..16`) plus word boundary `# = 17`.
    Each word `w = (l_1, ..., l_k)` is scored as `P(l_1 | #, #) * P(l_2 | #, l_1) * ... * P(# | l_{k-1}, l_k)`
    so `sum_{w in {0..16}^+} P(w) = 1.0`.
    """

    BOS = 17

    def __init__(self, words: list[list[int]]) -> None:
        v = 18
        c1 = [0] * v
        c2 = [[0] * v for _ in range(v)]
        t2 = [0] * v
        c3 = [[[0] * v for _ in range(v)] for _ in range(v)]
        t3 = [[0] * v for _ in range(v)]
        tot = 0
        bos = self.BOS
        for w in words:
            seq = [bos, bos] + w + [bos]
            for i in range(2, len(seq)):
                p2, p1, ch = seq[i - 2], seq[i - 1], seq[i]
                c1[ch] += 1
                tot += 1
                c2[p1][ch] += 1
                t2[p1] += 1
                c3[p2][p1][ch] += 1
                t3[p2][p1] += 1
        self.p1 = [(c1[a] + 0.5) / (tot + 9.0) for a in range(v)]
        self.lp1 = [math.log2(p) for p in self.p1]
        self.p2 = [[(c2[a][b] + 2.0 * self.p1[b]) / (t2[a] + 2.0) for b in range(v)] for a in range(v)]
        self.lp2 = [[math.log2(p) for p in row] for row in self.p2]
        # Guarantee empty word P(# | #, #) = 0 so distribution is over non-empty words {0..16}^+
        self.p3 = []
        self.lp3 = []
        for a in range(v):
            mat_p = []
            mat_lp = []
            for b in range(v):
                if a == bos and b == bos:
                    raw = [(c3[a][b][c] + 4.0 * self.p2[b][c]) if c < 17 else 0.0 for c in range(v)]
                    s = sum(raw)
                    row_p = [x / s for x in raw]
                else:
                    row_p = [(c3[a][b][c] + 4.0 * self.p2[b][c]) / (t3[a][b] + 4.0) for c in range(v)]
                mat_p.append(row_p)
                mat_lp.append([math.log2(p) if p > 0.0 else -1e9 for p in row_p])
            self.p3.append(mat_p)
            self.lp3.append(mat_lp)


# ---------------------------------------------------------------------------
# 3. Part 1: Model-Free Information-Theoretic Codec Fingerprint vs Real B
# ---------------------------------------------------------------------------

def _entropy(xs: list) -> float:
    c = Counter(xs)
    n = len(xs)
    if n == 0:
        return 0.0
    return -sum((v / n) * math.log2(v / n) for v in c.values())


def _mi_mbit(pairs: list[tuple]) -> float:
    n = len(pairs)
    if n == 0:
        return 0.0
    ca = Counter(a for a, _ in pairs)
    cb = Counter(b for _, b in pairs)
    cab = Counter(pairs)
    mi = 0.0
    for (a, b), v in cab.items():
        pab = v / n
        mi += pab * math.log2(pab / ((ca[a] / n) * (cb[b] / n)))
    return 1000.0 * mi


def codec_fingerprint(
    label: str,
    folios: dict[str, list[list[list[str]]]],
    chunk_fn,
) -> dict[str, float]:
    """
    Compute the unified codec information fingerprint for any text (real B or 100%-RT codec).
    """
    lines = [ln for paras in folios.values() for par in paras for ln in par if ln]
    words = [w for ln in lines for w in ln]
    toks = [chunk_fn(w) for w in words]
    mean_c = sum(len(t) for t in toks) / max(1, len(toks))
    flat = [c for t in toks for c in t]
    h1 = _entropy(flat)

    bg_in = [(t[i], t[i + 1]) for t in toks for i in range(len(t) - 1)]
    within_mi = _mi_mbit(bg_in)

    line_flat = [[c for w in ln for c in chunk_fn(w)] for ln in lines]
    bg_ln = [(s[i], s[i + 1]) for s in line_flat for i in range(len(s) - 1)]
    tg_ln = [(s[i], s[i + 1], s[i + 2]) for s in line_flat for i in range(len(s) - 2)]
    h2_ln = _entropy(bg_ln) - _entropy([a for a, _ in bg_ln])
    h3_ln = _entropy(tg_ln) - _entropy([(a, b) for a, b, _ in tg_ln])

    ep_c = [(chunk_fn(ln[i])[-1], chunk_fn(ln[i + 1])[0]) for ln in lines for i in range(len(ln) - 1)]
    pe_c = [(chunk_fn(ln[i])[0], chunk_fn(ln[i + 1])[-1]) for ln in lines for i in range(len(ln) - 1)]
    ep_mi = _mi_mbit(ep_c)
    pe_mi = _mi_mbit(pe_c)

    wc = Counter(words)
    hapax_pct = 100.0 * sum(1 for v in wc.values() if v == 1) / max(1, len(wc))
    ttr_blocks = [len(set(words[i:i + 1000])) / 1000.0 for i in range(0, len(words) - 999, 1000)]
    ttr1k = sum(ttr_blocks) / max(1, len(ttr_blocks))

    # K4 same-vs-diff
    fol_list = [{"folio": fn, "paras": ps} for fn, ps in folios.items()]
    _, _, k4_diff = probes.probe_k4_same_vs_diff(fol_list)

    return {
        "label": label,
        "mean_c": mean_c,
        "h1": h1,
        "h3_ln": h3_ln,
        "b_per_w": mean_c * h3_ln,
        "within_mi": within_mi,
        "ep_mi": ep_mi,
        "pe_mi": pe_mi,
        "asym": ep_mi / max(0.5, pe_mi),
        "hapax": hapax_pct,
        "ttr1k": ttr1k,
        "k4_diff": k4_diff,
        "h_word": _entropy(words),
    }


def build_model_free_codecs(
    ref_folios: dict[str, list[list[list[str]]]],
    stream: list[int],
    lang_words: list[list[int]],
    seed: int = 114,
) -> dict[str, tuple[dict[str, list[list[list[str]]]], object]]:
    """
    Build 5 exact 100%-RT codecs matching the folio/paragraph/line skeleton of Currier B.
    Verifies exact round-trip `decode(encode(x)) == x` on 100% of encoded plaintext.
    """
    rng = random.Random(seed)
    p_sym = list(range(17))
    rng.shuffle(p_sym)
    inv_sym = [0] * 17
    for k, v in enumerate(p_sym):
        inv_sym[v] = k

    # Distinct positional alphabets for 3-ring positional codec (P-like, M-like, E-like)
    s1_toks = ["q", "qo", "o", "ol", "or", "l", "y", "d", "s", "r", "ch", "sh", "k", "t", "p", "al", "e"]
    s2_toks = ["a", "ckh", "cth", "chk", "cht", "ch", "sh", "k", "t", "p", "ee", "e", "o", "d", "l", "r", "s"]
    s3_toks = ["eedy", "edy", "ody", "dy", "eey", "ey", "y", "aiin", "ain", "in", "ol", "al", "or", "ar", "am", "l", "s"]
    assert len(set(s1_toks)) == 17 and len(set(s2_toks)) == 17 and len(set(s3_toks)) == 17
    inv_s1 = {t: i for i, t in enumerate(s1_toks)}
    inv_s2 = {t: i for i, t in enumerate(s2_toks)}
    inv_s3 = {t: i for i, t in enumerate(s3_toks)}

    # Gather exact B chunk-length list for VAR14_CONT
    b_lens = [len(tok17(w)) for paras in ref_folios.values() for par in paras for ln in par for w in ln]

    # 1. FIXED3_CONT: 3 letters/word encoded as dot-free 3-chunk words using unique 17 chunk tokens
    fixed3: dict[str, list[list[list[str]]]] = {}
    pos = 0
    rt_src, rt_dec = [], []
    for fn, paras in ref_folios.items():
        fp = []
        for par in paras:
            pl = []
            for ln in par:
                out_ln = []
                for _ in ln:
                    a, b, c = stream[pos], stream[pos + 1], stream[pos + 2]
                    pos += 3
                    rt_src.extend((a, b, c))
                    w = f"{p_sym[a]:02d}.{p_sym[b]:02d}.{p_sym[c]:02d}"
                    out_ln.append(w)
                    ca, cb, cc = (int(x) for x in w.split("."))
                    rt_dec.extend((inv_sym[ca], inv_sym[cb], inv_sym[cc]))
                pl.append(out_ln)
            fp.append(pl)
        fixed3[fn] = fp
    assert rt_src == rt_dec, "FIXED3_CONT failed 100% RT!"

    # 2. VAR14_CONT: variable 1..4+ letters/word matching B's exact length profile
    var14: dict[str, list[list[list[str]]]] = {}
    pos = 0
    wi = 0
    rt_src, rt_dec = [], []
    for fn, paras in ref_folios.items():
        fp = []
        for par in paras:
            pl = []
            for ln in par:
                out_ln = []
                for _ in ln:
                    k = b_lens[wi]
                    wi += 1
                    seg = stream[pos:pos + k]
                    pos += k
                    rt_src.extend(seg)
                    w = ".".join(f"{p_sym[x]:02d}" for x in seg)
                    out_ln.append(w)
                    rt_dec.extend(inv_sym[int(x)] for x in w.split("."))
                pl.append(out_ln)
            fp.append(pl)
        var14[fn] = fp
    assert rt_src == rt_dec, "VAR14_CONT failed 100% RT!"

    # 3. WORD1_1: 1 natural language word -> 1 coded word
    word11: dict[str, list[list[list[str]]]] = {}
    wi = 0
    rt_src_w, rt_dec_w = [], []
    for fn, paras in ref_folios.items():
        fp = []
        for par in paras:
            pl = []
            for ln in par:
                out_ln = []
                for _ in ln:
                    seg = lang_words[wi % len(lang_words)]
                    wi += 1
                    rt_src_w.append(seg)
                    w = ".".join(f"{p_sym[x]:02d}" for x in seg)
                    out_ln.append(w)
                    rt_dec_w.append([inv_sym[int(x)] for x in w.split(".")])
                pl.append(out_ln)
            fp.append(pl)
        word11[fn] = fp
    assert rt_src_w == rt_dec_w, "WORD1_1 failed 100% RT!"

    # 4. SELFSYNC: continuous plaintext split into words whenever a delimiter letter occurs
    # Choose the 4 most common letters (`e, i, a, t` -> ~36% of stream) so mean word len ~2.85 chunks!
    delim_letters = {4, 7, 0, 15}  # e, i, a, t
    selfsync: dict[str, list[list[list[str]]]] = {}
    pos = 0
    rt_src, rt_dec = [], []
    for fn, paras in ref_folios.items():
        fp = []
        for par in paras:
            pl = []
            for ln in par:
                out_ln = []
                for _ in ln:
                    seg = []
                    while len(seg) < 6:
                        ch = stream[pos]
                        pos += 1
                        seg.append(ch)
                        if ch in delim_letters and len(seg) >= 1:
                            break
                    rt_src.extend(seg)
                    w = ".".join(f"{p_sym[x]:02d}" for x in seg)
                    out_ln.append(w)
                    rt_dec.extend(inv_sym[int(x)] for x in w.split("."))
                pl.append(out_ln)
            fp.append(pl)
        selfsync[fn] = fp
    assert rt_src == rt_dec, "SELFSYNC failed 100% RT!"

    # 5. 3RING_POS: 3 distinct ring alphabets (P-ring, M-ring, E-ring) for 3 letters/word
    pos3: dict[str, list[list[list[str]]]] = {}
    pos = 0
    rt_src, rt_dec = [], []
    for fn, paras in ref_folios.items():
        fp = []
        for par in paras:
            pl = []
            for ln in par:
                out_ln = []
                for _ in ln:
                    a, b, c = stream[pos], stream[pos + 1], stream[pos + 2]
                    pos += 3
                    rt_src.extend((a, b, c))
                    w = f"{s1_toks[a]}-{s2_toks[b]}-{s3_toks[c]}"
                    out_ln.append(w)
                    p1, p2, p3 = w.split("-")
                    rt_dec.extend((inv_s1[p1], inv_s2[p2], inv_s3[p3]))
                pl.append(out_ln)
            fp.append(pl)
        pos3[fn] = fp
    assert rt_src == rt_dec, "3RING_POS failed 100% RT!"

    dot_fn = lambda w: tuple(int(x) for x in w.split("."))
    pos3_fn = lambda w: (inv_s1[w.split("-")[0]], 17 + inv_s2[w.split("-")[1]], 34 + inv_s3[w.split("-")[2]])

    return {
        "CODEC_FIXED3_CONT": (fixed3, dot_fn),
        "CODEC_VAR14_CONT": (var14, dot_fn),
        "CODEC_WORD1_1": (word11, dot_fn),
        "CODEC_SELFSYNC": (selfsync, dot_fn),
        "CODEC_3RING_POS": (pos3, pos3_fn),
    }


# ---------------------------------------------------------------------------
# 4. Fast Blind Solvers for `CHUNK17` (`STREAM`, `WORDS`, `WHEEL`) & `3SLOT`
# ---------------------------------------------------------------------------

def _perm_bits(k: int) -> float:
    return math.lgamma(k + 1) / math.log(2.0)


def build_chunk_stream_stats(lines: list[list[str]]) -> tuple[list[tuple[int, int]], list[tuple[int, int, int]], list[tuple[int, int, int, int]]]:
    """
    Pre-aggregate chunk unigrams, bigrams, and trigrams for continuous-line decoding.
    """
    c1: Counter[int] = Counter()
    c2: Counter[tuple[int, int]] = Counter()
    c3: Counter[tuple[int, int, int]] = Counter()
    for ln in lines:
        seq = [c for w in ln for c in tok17(w)]
        if not seq:
            continue
        c1[seq[0]] += 1
        if len(seq) >= 2:
            c2[(seq[0], seq[1])] += 1
        for i in range(2, len(seq)):
            c3[(seq[i - 2], seq[i - 1], seq[i])] += 1
    return list(c1.items()), [(a, b, n) for (a, b), n in c2.items()], [(a, b, c, n) for (a, b, c), n in c3.items()]


def build_chunk_word_stats(lines: list[list[str]]) -> list[tuple[int, int, int, int]]:
    """
    Pre-aggregate `(c_{i-2}, c_{i-1}, c_i, count)` over all words wrapped with `# = 17`.
    """
    c3: Counter[tuple[int, int, int]] = Counter()
    bos = 17
    for ln in lines:
        for w in ln:
            seq = (bos, bos) + tok17(w) + (bos,)
            for i in range(2, len(seq)):
                c3[(seq[i - 2], seq[i - 1], seq[i])] += 1
    return [(a, b, c, n) for (a, b, c), n in c3.items()]


def solve_chunk17_stream(
    lines: list[list[str]],
    lm: FastLM17,
    restarts: int = 12,
    steps: int = 1800,
    seed: int = 42,
) -> tuple[list[int], float]:
    """
    Blind SA + exhaustive 2-opt solver for static 17-chunk stream codec.
    """
    rng = random.Random(seed)
    s1, s2, s3 = build_chunk_stream_stats(lines)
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

    best_p = list(range(17))
    best_sc = -1e18
    for r in range(restarts):
        p = list(range(17))
        if r > 0:
            rng.shuffle(p)
        cur = score_p(p)
        for st in range(steps):
            t = 40.0 * ((0.15 / 40.0) ** (st / steps))
            i, j = rng.sample(range(17), 2)
            p[i], p[j] = p[j], p[i]
            nv = score_p(p)
            if nv >= cur or rng.random() < math.exp((nv - cur) / max(1e-9, t)):
                cur = nv
            else:
                p[i], p[j] = p[j], p[i]
        # Exhaustive 2-opt polish
        improved = True
        while improved:
            improved = False
            for i in range(17):
                for j in range(i + 1, 17):
                    p[i], p[j] = p[j], p[i]
                    nv = score_p(p)
                    if nv > cur + 1e-6:
                        cur = nv
                        improved = True
                    else:
                        p[i], p[j] = p[j], p[i]
        if cur > best_sc:
            best_sc = cur
            best_p = list(p)
    tot_n = sum(n for _, n in s1) + sum(n for _, _, n in s2) + sum(n for _, _, _, n in s3)
    return best_p, -best_sc / max(1, tot_n)


def solve_chunk17_words(
    lines: list[list[str]],
    wlm: WordBoundaryLM,
    restarts: int = 12,
    steps: int = 1800,
    seed: int = 43,
) -> tuple[list[int], float]:
    """
    Blind SA + exhaustive 2-opt solver for 1-word-to-1-word 17-chunk codec under `WordBoundaryLM`.
    """
    rng = random.Random(seed)
    s3 = build_chunk_word_stats(lines)
    lp3 = wlm.lp3

    def score_p(p: list[int]) -> float:
        sc = 0.0
        for a, b, c, n in s3:
            pa = 17 if a == 17 else p[a]
            pb = 17 if b == 17 else p[b]
            pc = 17 if c == 17 else p[c]
            sc += n * lp3[pa][pb][pc]
        return sc

    best_p = list(range(17))
    best_sc = -1e18
    for r in range(restarts):
        p = list(range(17))
        if r > 0:
            rng.shuffle(p)
        cur = score_p(p)
        for st in range(steps):
            t = 40.0 * ((0.15 / 40.0) ** (st / steps))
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
                        cur = nv
                        improved = True
                    else:
                        p[i], p[j] = p[j], p[i]
        if cur > best_sc:
            best_sc = cur
            best_p = list(p)
    tot_n = sum(n for _, _, _, n in s3)
    return best_p, -best_sc / max(1, tot_n)


def solve_chunk17_wheel(
    lines: list[list[str]],
    lm: FastLM17,
    seed: int = 44,
) -> tuple[list[int], tuple[int, int, int, int], float]:
    """
    2-phase blind solver for rotating-wheel variable-chunk codec (`CHUNK17_WHEEL`):
      Phase 1: solve `perm` on line-initial words `i=0` where `st=0` is known exactly!
      Phase 2: solve `sh[e]` independently for each `e in 0..3` on `(w0, w1)` transitions!
      Phase 3: joint 2-opt polish on full lines (both `sh` and `perm` swaps).
    """
    w0_lines = [[ln[0]] for ln in lines if ln]
    p, _ = solve_chunk17_stream(w0_lines, lm, restarts=14, steps=1600, seed=seed)

    # Pre-encode lines as (toks_list, end4_list)
    enc = [([tok17(w) for w in ln], [end4(w) for w in ln]) for ln in lines if ln]
    lp1, lp2, lp3 = lm.lp1, lm.lp2, lm.lp3

    def score_pair_e(perm: list[int], target_e: int, shift_val: int) -> float:
        sc = 0.0
        for toks, es in enc:
            if len(toks) < 2 or es[0] != target_e:
                continue
            d0 = [perm[c] for c in toks[0]]
            d1 = [(perm[c] - shift_val) % 17 for c in toks[1]]
            seq = d0 + d1
            for k in range(len(d0), len(seq)):
                if k == 1:
                    sc += lp2[seq[0]][seq[1]]
                elif k >= 2:
                    sc += lp3[seq[k - 2]][seq[k - 1]][seq[k]]
        return sc

    sh = [0, 0, 0, 0]
    for e in range(4):
        best_sv = max(range(17), key=lambda sv: score_pair_e(p, e, sv))
        sh[e] = best_sv

    def score_full(perm: list[int], shifts: list[int]) -> tuple[float, int]:
        sc = 0.0
        n_ch = 0
        for toks, es in enc:
            st = 0
            p2 = -1
            p1 = -1
            for wi, t in enumerate(toks):
                if wi > 0:
                    st = (st + shifts[es[wi - 1]]) % 17
                for c in t:
                    ch = (perm[c] - st) % 17
                    if p1 < 0:
                        sc += lp1[ch]
                    elif p2 < 0:
                        sc += lp2[p1][ch]
                    else:
                        sc += lp3[p2][p1][ch]
                    p2, p1 = p1, ch
                    n_ch += 1
        return sc, n_ch

    # Also try starting from sh=(0,0,0,0) with full-line perm in case real B has sh=0
    p_zero, _ = solve_chunk17_stream(lines, lm, restarts=8, steps=1200, seed=seed + 100)
    sc_w, n_ch = score_full(p, sh)
    sc_z, _ = score_full(p_zero, [0, 0, 0, 0])
    if sc_z > sc_w:
        p = p_zero
        sh = [0, 0, 0, 0]
        cur = sc_z
    else:
        cur = sc_w

    # Joint 2-opt polish on full lines (shifts + perm)
    for _ in range(3):
        changed = False
        for e in range(4):
            orig = sh[e]
            best_sv, best_v = orig, cur
            for sv in range(17):
                if sv == orig:
                    continue
                sh[e] = sv
                v, _ = score_full(p, sh)
                if v > best_v + 1e-5:
                    best_v = v
                    best_sv = sv
            sh[e] = best_sv
            if best_sv != orig:
                cur = best_v
                changed = True
        if sh == [0, 0, 0, 0] and not changed:
            break
        for i in range(17):
            for j in range(i + 1, 17):
                p[i], p[j] = p[j], p[i]
                v, _ = score_full(p, sh)
                if v > cur + 1e-5:
                    cur = v
                    changed = True
                else:
                    p[i], p[j] = p[j], p[i]
        if not changed:
            break
    return p, (sh[0], sh[1], sh[2], sh[3]), -cur / max(1, n_ch)


def build_3slot_stats(lines: list[list[str]]):
    """
    Pre-aggregate phase-separated trigram tables for 3-slot decoding `(S1, S2, S3)`.
    """
    c_init1: Counter[int] = Counter()
    c_init12: Counter[tuple[int, int]] = Counter()
    c123: Counter[tuple[int, int, int]] = Counter()
    c231: Counter[tuple[int, int, int]] = Counter()
    c312: Counter[tuple[int, int, int]] = Counter()
    for ln in lines:
        ts = [split_3slot(w) for w in ln]
        if not ts:
            continue
        c_init1[ts[0][0]] += 1
        c_init12[(ts[0][0], ts[0][1])] += 1
        for i, (a, b, c) in enumerate(ts):
            c123[(a, b, c)] += 1
            if i + 1 < len(ts):
                na, nb, _ = ts[i + 1]
                c231[(b, c, na)] += 1
                c312[(c, na, nb)] += 1
    return (
        list(c_init1.items()),
        [(a, b, n) for (a, b), n in c_init12.items()],
        [(a, b, c, n) for (a, b, c), n in c123.items()],
        [(a, b, c, n) for (a, b, c), n in c231.items()],
        [(a, b, c, n) for (a, b, c), n in c312.items()],
    )


def solve_3slot_direct(
    lines: list[list[str]],
    lm: FastLM17,
    restarts: int = 10,
    steps: int = 2400,
    seed: int = 51,
) -> tuple[list[int], list[int], list[int], float]:
    """
    Blind SA + exhaustive 2-opt solver for 3 independent 17-letter slot permutations `(p1, p2, p3)`.
    """
    rng = random.Random(seed)
    s_i1, s_i12, s123, s231, s312 = build_3slot_stats(lines)
    lp1, lp2, lp3 = lm.lp1, lm.lp2, lm.lp3

    def score_all(p1: list[int], p2: list[int], p3: list[int]) -> float:
        sc = 0.0
        for a, n in s_i1:
            sc += n * lp1[p1[a]]
        for a, b, n in s_i12:
            sc += n * lp2[p1[a]][p2[b]]
        for a, b, c, n in s123:
            sc += n * lp3[p1[a]][p2[b]][p3[c]]
        for a, b, c, n in s231:
            sc += n * lp3[p2[a]][p3[b]][p1[c]]
        for a, b, c, n in s312:
            sc += n * lp3[p3[a]][p1[b]][p2[c]]
        return sc

    # Frequency-rank warm start for restart 0
    best_ps = (list(range(17)), list(range(17)), list(range(17)))
    best_sc = -1e18
    for r in range(restarts):
        ps = [list(range(17)), list(range(17)), list(range(17))]
        if r > 0:
            for p in ps:
                rng.shuffle(p)
        cur = score_all(ps[0], ps[1], ps[2])
        for st in range(steps):
            t = 50.0 * ((0.15 / 50.0) ** (st / steps))
            slot = rng.randrange(3)
            i, j = rng.sample(range(17), 2)
            p = ps[slot]
            p[i], p[j] = p[j], p[i]
            nv = score_all(ps[0], ps[1], ps[2])
            if nv >= cur or rng.random() < math.exp((nv - cur) / max(1e-9, t)):
                cur = nv
            else:
                p[i], p[j] = p[j], p[i]
        # Exhaustive 2-opt across all 3 permutations
        improved = True
        while improved:
            improved = False
            for slot in range(3):
                p = ps[slot]
                for i in range(17):
                    for j in range(i + 1, 17):
                        p[i], p[j] = p[j], p[i]
                        nv = score_all(ps[0], ps[1], ps[2])
                        if nv > cur + 1e-5:
                            cur = nv
                            improved = True
                        else:
                            p[i], p[j] = p[j], p[i]
        if cur > best_sc:
            best_sc = cur
            best_ps = (list(ps[0]), list(ps[1]), list(ps[2]))

    tot_n = (
        sum(n for _, n in s_i1) + sum(n for _, _, n in s_i12)
        + sum(n for _, _, _, n in s123) + sum(n for _, _, _, n in s231) + sum(n for _, _, _, n in s312)
    )
    return best_ps[0], best_ps[1], best_ps[2], -best_sc / max(1, tot_n)


def solve_3slot_wheel(
    lines: list[list[str]],
    lm: FastLM17,
    seed: int = 52,
) -> tuple[list[int], list[int], list[int], tuple[int, int, int, int], float]:
    """
    2-phase blind solver for rotating-wheel 3-slot codec (`3SLOT_WHEEL`):
      Phase 1: solve `(p1, p2, p3)` on line-initial words `i=0` (`st=0` known!)
      Phase 2: solve `sh[e]` for each `e in 0..3` on `(w0, w1)` transitions
      Phase 3: joint 2-opt polish on full lines (shifts + `(p1, p2, p3)`).
    """
    w0_lines = [[ln[0]] for ln in lines if ln]
    p1, p2, p3, _ = solve_3slot_direct(w0_lines, lm, restarts=6, steps=1400, seed=seed)

    enc = [([split_3slot(w) for w in ln], [end4(w) for w in ln]) for ln in lines if ln]
    lp1, lp2, lp3 = lm.lp1, lm.lp2, lm.lp3

    def score_pair_e(q1: list[int], q2: list[int], q3: list[int], target_e: int, sv: int) -> float:
        sc = 0.0
        for ts, es in enc:
            if len(ts) < 2 or es[0] != target_e:
                continue
            a0, b0, c0 = q1[ts[0][0]], q2[ts[0][1]], q3[ts[0][2]]
            a1 = (q1[ts[1][0]] - sv) % 17
            b1 = (q2[ts[1][1]] - sv) % 17
            c1 = (q3[ts[1][2]] - sv) % 17
            sc += lp3[b0][c0][a1] + lp3[c0][a1][b1] + lp3[a1][b1][c1]
        return sc

    sh = [max(range(17), key=lambda sv: score_pair_e(p1, p2, p3, e, sv)) for e in range(4)]

    def score_full(q1: list[int], q2: list[int], q3: list[int], shifts: list[int]) -> tuple[float, int]:
        sc = 0.0
        n_ch = 0
        for ts, es in enc:
            st = 0
            prev2 = -1
            prev1 = -1
            for wi, (s1, s2, s3) in enumerate(ts):
                if wi > 0:
                    st = (st + shifts[es[wi - 1]]) % 17
                a = (q1[s1] - st) % 17
                b = (q2[s2] - st) % 17
                c = (q3[s3] - st) % 17
                if wi == 0:
                    sc += lp1[a] + lp2[a][b] + lp3[a][b][c]
                else:
                    sc += lp3[prev2][prev1][a] + lp3[prev1][a][b] + lp3[a][b][c]
                prev2, prev1 = b, c
                n_ch += 3
        return sc, n_ch

    # Compare against static sh=(0,0,0,0) warm-start
    z1, z2, z3, _ = solve_3slot_direct(lines, lm, restarts=4, steps=1400, seed=seed + 100)
    sc_w, n_ch = score_full(p1, p2, p3, sh)
    sc_z, _ = score_full(z1, z2, z3, [0, 0, 0, 0])
    if sc_z > sc_w:
        p1, p2, p3, sh, cur = z1, z2, z3, [0, 0, 0, 0], sc_z
    else:
        cur = sc_w

    ps = [p1, p2, p3]
    for _ in range(3):
        changed = False
        for e in range(4):
            orig = sh[e]
            best_sv, best_v = orig, cur
            for sv in range(17):
                if sv == orig:
                    continue
                sh[e] = sv
                v, _ = score_full(ps[0], ps[1], ps[2], sh)
                if v > best_v + 1e-5:
                    best_v = v
                    best_sv = sv
            sh[e] = best_sv
            if best_sv != orig:
                cur = best_v
                changed = True
        if sh == [0, 0, 0, 0] and not changed:
            break
        for slot in range(3):
            p = ps[slot]
            for i in range(17):
                for j in range(i + 1, 17):
                    p[i], p[j] = p[j], p[i]
                    v, _ = score_full(ps[0], ps[1], ps[2], sh)
                    if v > cur + 1e-5:
                        cur = v
                        changed = True
                    else:
                        p[i], p[j] = p[j], p[i]
        if not changed:
            break
    return ps[0], ps[1], ps[2], (sh[0], sh[1], sh[2], sh[3]), -cur / max(1, n_ch)


# ---------------------------------------------------------------------------
# 5. Strictly Normalized `probes.score()` Models for Codec & Matched Nulls
# ---------------------------------------------------------------------------

class ChunkCodecModel:
    """
    Strictly normalized `probes.score()` model for `CHUNK17_STREAM`, `CHUNK17_WORDS`,
    `CHUNK17_WHEEL`, and empirical `NullChunk` baseline (`use_null=True`).
    """

    def __init__(
        self,
        mode: str,
        lm: FastLM17 | WordBoundaryLM | None,
        perm: list[int] | None = None,
        sh: tuple[int, int, int, int] = (0, 0, 0, 0),
        param_bits: float = 0.0,
        use_null: bool = False,
    ) -> None:
        self.mode = mode
        self.lm = lm
        self.perm = perm
        self.sh = sh
        self.param_bits = param_bits
        self.use_null = use_null

    def fit(self, train_folios: dict[str, list[list[list[str]]]]) -> None:
        self.char_w = probes.CharTrigramModel()
        all_w = [w for paras in train_folios.values() for par in paras for ln in par for w in ln]
        self.char_w.fit_strings(all_w)

        # Emission P(w | chunk_tuple) strictly normalized over words sharing the same chunk tuple
        self.c_w_given_t: dict[tuple[int, ...], Counter[str]] = defaultdict(Counter)
        self.t_cnt: Counter[tuple[int, ...]] = Counter()
        self.len_cnt: Counter[int] = Counter()
        self.tot_w = 0
        # Empirical chunk 3-gram for NullChunk
        self.emp_c1 = [0] * 17
        self.emp_c2 = [[0] * 17 for _ in range(17)]
        self.emp_t2 = [0] * 17
        self.emp_c3 = [[[0] * 17 for _ in range(17)] for _ in range(17)]
        self.emp_t3 = [[0] * 17 for _ in range(17)]
        emp_tot = 0

        for paras in train_folios.values():
            for par in paras:
                for ln in par:
                    seq = []
                    for w in ln:
                        t = tok17(w)
                        self.c_w_given_t[t][w] += 1
                        self.t_cnt[t] += 1
                        self.len_cnt[len(t)] += 1
                        self.tot_w += 1
                        seq.extend(t)
                    for i, c in enumerate(seq):
                        self.emp_c1[c] += 1
                        emp_tot += 1
                        if i >= 1:
                            self.emp_c2[seq[i - 1]][c] += 1
                            self.emp_t2[seq[i - 1]] += 1
                        if i >= 2:
                            self.emp_c3[seq[i - 2]][seq[i - 1]][c] += 1
                            self.emp_t3[seq[i - 2]][seq[i - 1]] += 1

        self.emp_p1 = [(self.emp_c1[a] + 0.5) / (emp_tot + 8.5) for a in range(17)]
        self.emp_p2 = [[(self.emp_c2[a][b] + 2.0 * self.emp_p1[b]) / (self.emp_t2[a] + 2.0) for b in range(17)] for a in range(17)]
        self.emp_p3 = [
            [[(self.emp_c3[a][b][c] + 4.0 * self.emp_p2[b][c]) / (self.emp_t3[a][b] + 4.0) for c in range(17)] for b in range(17)]
            for a in range(17)
        ]

    def _p_len(self, k: int) -> float:
        # Geometric tail above len 12 so sum_{k>=1} p_len(k) <= 1.0 strictly
        if k <= 12:
            return 0.999 * (self.len_cnt[k] + 0.5) / (self.tot_w + 6.0)
        return 0.001 * (0.5 ** (k - 12))

    def _p_emit(self, w: str, t: tuple[int, ...]) -> float:
        cnt = self.t_cnt[t]
        alpha = 1.5
        return (self.c_w_given_t[t][w] + alpha * self.char_w.prob(w)) / (cnt + alpha)

    def line_probs(self, line: list[str], **_kwargs) -> list[float]:
        out: list[float] = []
        p2, p1 = -1, -1
        st = 0
        for wi, w in enumerate(line):
            t = tok17(w)
            p_em = self._p_emit(w, t)
            if self.use_null:
                p_seq = self._p_len(len(t))
                for c in t:
                    if p1 < 0:
                        p_seq *= self.emp_p1[c]
                    elif p2 < 0:
                        p_seq *= self.emp_p2[p1][c]
                    else:
                        p_seq *= self.emp_p3[p2][p1][c]
                    p2, p1 = p1, c
                out.append(max(min(p_seq * p_em, 1.0), 1e-300))
                continue

            if self.mode == "CHUNK17_WORDS":
                assert isinstance(self.lm, WordBoundaryLM) and self.perm is not None
                bos = WordBoundaryLM.BOS
                seq = [bos, bos] + [self.perm[c] for c in t] + [bos]
                p_seq = 1.0
                for i in range(2, len(seq)):
                    p_seq *= self.lm.p3[seq[i - 2]][seq[i - 1]][seq[i]]
                out.append(max(min(p_seq * p_em, 1.0), 1e-300))
            else:
                assert isinstance(self.lm, FastLM17) and self.perm is not None
                if self.mode == "CHUNK17_WHEEL" and wi > 0:
                    st = (st + self.sh[end4(line[wi - 1])]) % 17
                p_seq = self._p_len(len(t))
                for c in t:
                    ch = (self.perm[c] - st) % 17 if self.mode == "CHUNK17_WHEEL" else self.perm[c]
                    if p1 < 0:
                        p_seq *= self.lm.p1[ch]
                    elif p2 < 0:
                        p_seq *= self.lm.p2[p1][ch]
                    else:
                        p_seq *= self.lm.p3[p2][p1][ch]
                    p2, p1 = p1, ch
                out.append(max(min(p_seq * p_em, 1.0), 1e-300))
        return out


class ThreeSlotCodecModel:
    """
    Strictly normalized `probes.score()` model for `3SLOT_DIRECT`, `3SLOT_WHEEL`,
    and matched empirical `Null3Slot` (`use_null=True`).
    """

    def __init__(
        self,
        mode: str,
        lm: FastLM17 | None,
        p1: list[int] | None = None,
        p2: list[int] | None = None,
        p3: list[int] | None = None,
        sh: tuple[int, int, int, int] = (0, 0, 0, 0),
        param_bits: float = 0.0,
        use_null: bool = False,
    ) -> None:
        self.mode = mode
        self.lm = lm
        self.p1 = p1
        self.p2 = p2
        self.p3 = p3
        self.sh = sh
        self.param_bits = param_bits
        self.use_null = use_null

    def fit(self, train_folios: dict[str, list[list[list[str]]]]) -> None:
        self.char_w = probes.CharTrigramModel()
        all_w = [w for paras in train_folios.values() for par in paras for ln in par for w in ln]
        self.char_w.fit_strings(all_w)

        self.c_w_given_tr: dict[tuple[int, int, int], Counter[str]] = defaultdict(Counter)
        self.tr_cnt: Counter[tuple[int, int, int]] = Counter()
        self.c_s1 = [0] * 17
        self.c_s2_g1 = [[0] * 17 for _ in range(17)]
        self.c_s3_g12 = [[[0] * 17 for _ in range(17)] for _ in range(17)]
        self.tot = 0

        for paras in train_folios.values():
            for par in paras:
                for ln in par:
                    for w in ln:
                        tr = split_3slot(w)
                        self.c_w_given_tr[tr][w] += 1
                        self.tr_cnt[tr] += 1
                        self.c_s1[tr[0]] += 1
                        self.c_s2_g1[tr[0]][tr[1]] += 1
                        self.c_s3_g12[tr[0]][tr[1]][tr[2]] += 1
                        self.tot += 1

        self.null_p1 = [(self.c_s1[a] + 0.5) / (self.tot + 8.5) for a in range(17)]
        self.null_p2 = [[(self.c_s2_g1[a][b] + 0.5) / (self.c_s1[a] + 8.5) for b in range(17)] for a in range(17)]
        self.null_p3 = [
            [[(self.c_s3_g12[a][b][c] + 0.5) / (self.c_s2_g1[a][b] + 8.5) for c in range(17)] for b in range(17)]
            for a in range(17)
        ]

    def _p_emit(self, w: str, tr: tuple[int, int, int]) -> float:
        cnt = self.tr_cnt[tr]
        alpha = 1.5
        return (self.c_w_given_tr[tr][w] + alpha * self.char_w.prob(w)) / (cnt + alpha)

    def line_probs(self, line: list[str], **_kwargs) -> list[float]:
        out: list[float] = []
        prev2, prev1 = -1, -1
        st = 0
        for wi, w in enumerate(line):
            tr = split_3slot(w)
            p_em = self._p_emit(w, tr)
            if self.use_null:
                p_tr = self.null_p1[tr[0]] * self.null_p2[tr[0]][tr[1]] * self.null_p3[tr[0]][tr[1]][tr[2]]
                out.append(max(min(p_tr * p_em, 1.0), 1e-300))
                continue

            assert self.lm is not None and self.p1 is not None and self.p2 is not None and self.p3 is not None
            if self.mode == "3SLOT_WHEEL" and wi > 0:
                st = (st + self.sh[end4(line[wi - 1])]) % 17
            a = (self.p1[tr[0]] - st) % 17 if self.mode == "3SLOT_WHEEL" else self.p1[tr[0]]
            b = (self.p2[tr[1]] - st) % 17 if self.mode == "3SLOT_WHEEL" else self.p2[tr[1]]
            c = (self.p3[tr[2]] - st) % 17 if self.mode == "3SLOT_WHEEL" else self.p3[tr[2]]
            if wi == 0:
                p_tr = self.lm.p1[a] * self.lm.p2[a][b] * self.lm.p3[a][b][c]
            else:
                p_tr = self.lm.p3[prev2][prev1][a] * self.lm.p3[prev1][a][b] * self.lm.p3[a][b][c]
            prev2, prev1 = b, c
            out.append(max(min(p_tr * p_em, 1.0), 1e-300))
        return out


# ---------------------------------------------------------------------------
# 6. 100%-RT B-Shaped Plant Builders (With Exact Round-Trip Assertions!)
# ---------------------------------------------------------------------------

def build_planted_chunk17(
    ref_folios: dict[str, list[list[list[str]]]],
    mode: str,
    plain_stream: list[int],
    plain_words: list[list[int]],
    seed: int = 701,
) -> tuple[dict[str, list[list[list[str]]]], list[int], tuple[int, int, int, int]]:
    """
    Build a 100%-RT Voynich-shaped planted ciphertext for `CHUNK17_STREAM`, `CHUNK17_WORDS`,
    or `CHUNK17_WHEEL`, asserting `decode(encode(x)) == x` on 100% of tokens.
    """
    rng = random.Random(seed)
    # Build real Voynich word pool grouped by exact chunk tuple, with canonical fallback
    pool: dict[tuple[int, ...], list[str]] = defaultdict(list)
    for paras in ref_folios.values():
        for par in paras:
            for ln in par:
                for w in ln:
                    pool[tok17(w)].append(w)

    # Secret key: chunk -> letter
    perm = list(range(17))
    rng.shuffle(perm)
    inv_perm = [0] * 17
    for c, l in enumerate(perm):
        inv_perm[l] = c
    sh = (0, 5, 11, 14) if mode == "CHUNK17_WHEEL" else (0, 0, 0, 0)

    # Canonical synthetic Voynich-like fallback string guaranteed to tokenize back to exact tuple `t`
    # Verify our 17 canonical chunks tokenize back to themselves!
    safe_chunks = ["qo", "o", "d", "y", "ch", "sh", "k", "t", "p", "e", "ee", "edy", "dy", "aiin", "ar", "ol", "am"]
    # To prevent greedy regex merging across chunk boundaries (e.g. `o` + `l` -> `ol`), verify and
    # use real Voynich words whenever available; if not, pick from non-merging fallback spellings.
    def make_word(t: tuple[int, ...]) -> str:
        cands = pool.get(t)
        if cands:
            return rng.choice(cands)
        # Try assembling with safe chunks, adjusting if regex merges adjacent chunks
        w = "".join(safe_chunks[c] for c in t)
        if tok17(w) == t:
            return w
        # Greedy-safe alternative spellings for each of the 17 chunk IDs:
        alts = [
            ("qo", "q"), ("o", "om"), ("d",), ("y", "ey"), ("ch",), ("sh", "s"),
            ("k", "ckh"), ("t", "cth"), ("p", "f"), ("e", "w"), ("ee", "eey"),
            ("edy", "eedy"), ("dy",), ("aiin", "ain", "in"), ("ar", "or", "r"),
            ("al", "ol", "l"), ("am", "m", "n"),
        ]
        # Simple DP/backtrack over small chunk tuples (len <= 10)
        parts: list[str] = []
        for idx, c in enumerate(t):
            chosen = None
            for sp in alts[c]:
                trial = "".join(parts) + sp
                if tok17(trial) == t[: idx + 1]:
                    chosen = sp
                    break
            if chosen is None:
                # Try tweaking previous part too
                for sp_prev in alts[t[idx - 1]]:
                    for sp in alts[c]:
                        trial = "".join(parts[:-1]) + sp_prev + sp
                        if tok17(trial) == t[: idx + 1]:
                            parts[-1] = sp_prev
                            chosen = sp
                            break
                    if chosen is not None:
                        break
            if chosen is None:
                raise RuntimeError(f"Cannot build RT word for tuple {t} at {idx}")
            parts.append(chosen)
        res = "".join(parts)
        assert tok17(res) == t
        return res

    b_lens = [len(tok17(w)) for paras in ref_folios.values() for par in paras for ln in par for w in ln]
    planted: dict[str, list[list[list[str]]]] = {}
    pos = 0
    wi = 0
    for fn, paras in ref_folios.items():
        fp = []
        for par in paras:
            pl = []
            for ln in par:
                out_ln = []
                st = 0
                src_line: list[int] = []
                for idx, _ in enumerate(ln):
                    if mode == "CHUNK17_WORDS":
                        seg = plain_words[wi % len(plain_words)]
                        wi += 1
                        if len(seg) > 9:
                            seg = seg[:9]
                    else:
                        k = b_lens[wi % len(b_lens)]
                        wi += 1
                        seg = plain_stream[pos:pos + k]
                        pos += k
                    src_line.extend(seg)
                    if mode == "CHUNK17_WHEEL" and idx > 0:
                        st = (st + sh[end4(out_ln[-1])]) % 17
                    t = tuple(inv_perm[(l + st) % 17] for l in seg)
                    w = make_word(t)
                    out_ln.append(w)
                # 100% RT verification per line!
                dec_line: list[int] = []
                st_d = 0
                for idx, w in enumerate(out_ln):
                    if mode == "CHUNK17_WHEEL" and idx > 0:
                        st_d = (st_d + sh[end4(out_ln[idx - 1])]) % 17
                    for c in tok17(w):
                        dec_line.append((perm[c] - st_d) % 17)
                assert dec_line == src_line, f"{mode} RT mismatch on {fn}"
                pl.append(out_ln)
            fp.append(pl)
        planted[fn] = fp
    return planted, perm, sh


def build_planted_3slot(
    ref_folios: dict[str, list[list[list[str]]]],
    mode: str,
    plain_stream: list[int],
    seed: int = 702,
) -> tuple[dict[str, list[list[list[str]]]], list[int], list[int], list[int], tuple[int, int, int, int]]:
    """
    Build a 100%-RT Voynich-shaped planted ciphertext for `3SLOT_DIRECT` or `3SLOT_WHEEL`,
    asserting `decode(encode(x)) == x` on 100% of letters.
    """
    rng = random.Random(seed)
    pool: dict[tuple[int, int, int], list[str]] = defaultdict(list)
    for paras in ref_folios.values():
        for par in paras:
            for ln in par:
                for w in ln:
                    pool[split_3slot(w)].append(w)

    # Canonical exact fallbacks for any (s1, s2, s3) triple not observed in B
    s1_f = ["qo", "o", "ol", "or", "l", "y", "d", "s", "r", "ch", "sh", "k", "t", "p", "ckh", "al", "e"]
    s2_f = ["", "ckh", "cth", "chk", "cht", "ch", "sh", "k", "t", "p", "ee", "e", "o", "d", "a", "l", "q"]
    s3_f = ["eedy", "edy", "ody", "dy", "eey", "ey", "y", "aiin", "ain", "in", "ol", "al", "or", "ar", "am", "l", "s"]

    # Pre-verify deterministic fallback builder for any (s1, s2, s3)
    fallback_cache: dict[tuple[int, int, int], str] = {}

    def make_word(tr: tuple[int, int, int]) -> str:
        cands = pool.get(tr)
        if cands:
            return rng.choice(cands)
        hit = fallback_cache.get(tr)
        if hit is not None:
            return hit
        s1, s2, s3 = tr
        w = s1_f[s1] + s2_f[s2] + s3_f[s3]
        if split_3slot(w) == tr:
            fallback_cache[tr] = w
            return w
        # Try clean separator/alt spellings so split_3slot matches tr exactly
        s1_alts = [
            ("qo",), ("o",), ("ol",), ("or", "ar"), ("l",), ("y",), ("d",), ("s",), ("r",),
            ("ch",), ("sh",), ("k",), ("t",), ("p", "f"), ("ckh", "cth"), ("al", "a"), ("e", "i"),
        ]
        s2_alts = [
            ("",), ("ckh",), ("cth", "cph"), ("chk",), ("cht",), ("ch",), ("sh",), ("k",), ("t",),
            ("p", "f"), ("ee",), ("e",), ("o",), ("d",), ("a",), ("l", "r"), ("q", "v", "z"),
        ]
        s3_alts = [
            ("eedy",), ("edy",), ("ody", "ady"), ("dy",), ("eey",), ("ey",), ("y",), ("aiin",),
            ("ain",), ("in", "iin"), ("ol",), ("al",), ("or",), ("ar",), ("am", "om"), ("l", "r"), ("s", "n"),
        ]
        for a in s1_alts[s1]:
            for b in s2_alts[s2]:
                for c in s3_alts[s3]:
                    cand = a + b + c
                    if split_3slot(cand) == tr:
                        fallback_cache[tr] = cand
                        return cand
        cand = f"{s1_f[s1]}w{s2_f[s2]}w{s3_f[s3]}"
        assert split_3slot(cand) == tr, f"Fallback failed for {tr} -> {cand} -> {split_3slot(cand)}"
        fallback_cache[tr] = cand
        return cand

    p1, p2, p3 = list(range(17)), list(range(17)), list(range(17))
    rng.shuffle(p1)
    rng.shuffle(p2)
    rng.shuffle(p3)
    inv1 = [0] * 17
    inv2 = [0] * 17
    inv3 = [0] * 17
    for k in range(17):
        inv1[p1[k]] = k
        inv2[p2[k]] = k
        inv3[p3[k]] = k
    sh = (0, 7, 4, 15) if mode == "3SLOT_WHEEL" else (0, 0, 0, 0)

    planted: dict[str, list[list[list[str]]]] = {}
    pos = 0
    for fn, paras in ref_folios.items():
        fp = []
        for par in paras:
            pl = []
            for ln in par:
                out_ln = []
                st = 0
                src_line: list[int] = []
                for idx, _ in enumerate(ln):
                    a, b, c = plain_stream[pos], plain_stream[pos + 1], plain_stream[pos + 2]
                    pos += 3
                    src_line.extend((a, b, c))
                    if mode == "3SLOT_WHEEL" and idx > 0:
                        st = (st + sh[end4(out_ln[-1])]) % 17
                    tr = (inv1[(a + st) % 17], inv2[(b + st) % 17], inv3[(c + st) % 17])
                    out_ln.append(make_word(tr))
                # 100% RT check per line!
                dec_line: list[int] = []
                st_d = 0
                for idx, w in enumerate(out_ln):
                    if mode == "3SLOT_WHEEL" and idx > 0:
                        st_d = (st_d + sh[end4(out_ln[idx - 1])]) % 17
                    s1, s2, s3 = split_3slot(w)
                    dec_line.extend(((p1[s1] - st_d) % 17, (p2[s2] - st_d) % 17, (p3[s3] - st_d) % 17))
                assert dec_line == src_line, f"{mode} RT mismatch on {fn}"
                pl.append(out_ln)
            fp.append(pl)
        planted[fn] = fp
    return planted, p1, p2, p3, sh


# ---------------------------------------------------------------------------
# 7. Main Experiment Runner
# ---------------------------------------------------------------------------

def _folio_lines(folios: dict[str, list[list[list[str]]]], names: list[str]) -> list[list[str]]:
    return [ln for fn in names for par in folios[fn] for ln in par if ln]


def _perm_acc(found: list[int], truth: list[int]) -> int:
    return sum(1 for a, b in zip(found, truth) if a == b)


def main() -> None:
    print("=" * 92)
    print("M114: WHEEL-AS-CODEC — HIGH-RATE ENCODING (~9–11 BITS / 3–4 LETTERS PER CURRIER B WORD)")
    print("=" * 92)

    # Load corpora (disjoint train vs plant halves for LAT)
    lat_all = load_lang_stream("LAT", 260000)
    lat_train_stream = lat_all[:110000]
    lat_plant_stream = lat_all[115000:]
    lat_words_all = load_lang_words("LAT", 55000)
    lat_train_words = lat_words_all[:25000]
    lat_plant_words = lat_words_all[26000:]

    lms = {
        "LAT": FastLM17(lat_train_stream),
        "ITA": FastLM17(load_lang_stream("ITA", 110000)),
        "GER": FastLM17(load_lang_stream("GER", 110000)),
    }
    wlms = {
        "LAT": WordBoundaryLM(lat_train_words),
        "ITA": WordBoundaryLM(load_lang_words("ITA", 25000)),
        "GER": WordBoundaryLM(load_lang_words("GER", 25000)),
    }

    zl_folios = probes._as_folio_dict(harness.load_b("zl"))
    it_folios = probes._as_folio_dict(harness.load_b("it"))
    clean67 = probes.load_clean_prose_67()
    clean_names = set(clean67.keys())

    # -----------------------------------------------------------------------
    # PART 1: Model-Free Codec Information Fingerprint vs Real Currier B
    # -----------------------------------------------------------------------
    print("\n--- PART 1: MODEL-FREE CODEC INFORMATION FINGERPRINT (REAL B vs 5 100%-RT CODECS) ---")
    mf_codecs = build_model_free_codecs(zl_folios, lat_plant_stream, lat_plant_words, seed=114)

    rows = [
        codec_fingerprint("REAL_B_ZL (CHUNK17)", zl_folios, tok17),
        codec_fingerprint("REAL_B_IT (CHUNK17)", it_folios, tok17),
        codec_fingerprint("REAL_B_ZL (3SLOT)", zl_folios, lambda w: (split_3slot(w)[0], 17 + split_3slot(w)[1], 34 + split_3slot(w)[2])),
    ]
    for name, (c_fol, c_fn) in mf_codecs.items():
        rows.append(codec_fingerprint(name + " (LAT)", c_fol, c_fn))

    # Also check ITA & GER on WORD1_1 and SELFSYNC for language invariance
    for lang in ("ITA", "GER"):
        c_sub = build_model_free_codecs(
            zl_folios, load_lang_stream(lang, 110000), load_lang_words(lang, 25000), seed=115
        )
        rows.append(codec_fingerprint(f"CODEC_WORD1_1 ({lang})", c_sub["CODEC_WORD1_1"][0], c_sub["CODEC_WORD1_1"][1]))
        rows.append(codec_fingerprint(f"CODEC_SELFSYNC ({lang})", c_sub["CODEC_SELFSYNC"][0], c_sub["CODEC_SELFSYNC"][1]))

    print(
        f"{'System':<26} {'c/w':>5} {'H1':>5} {'H3':>5} {'b/w':>6} "
        f"{'inMI':>6} {'E->P':>6} {'P->E':>5} {'asym':>5} {'Hpx%':>5} {'TTR1k':>6} {'K4d':>6}"
    )
    print("-" * 92)
    for r in rows:
        print(
            f"{r['label']:<26} {r['mean_c']:5.2f} {r['h1']:5.2f} {r['h3_ln']:5.2f} {r['b_per_w']:6.2f} "
            f"{r['within_mi']:6.1f} {r['ep_mi']:6.1f} {r['pe_mi']:5.1f} {r['asym']:5.1f}x "
            f"{r['hapax']:5.1f} {r['ttr1k']:6.3f} {r['k4_diff']:+6.2f}"
        )

    # -----------------------------------------------------------------------
    # PART 2: 100%-RT Calibration Gate on All 5 Blind Codec Solvers
    # -----------------------------------------------------------------------
    print("\n--- PART 2: 100%-RT CALIBRATION GATE (5 BLIND CODEC SOLVERS UNDER probes.score) ---")
    print(
        f"{'Plant':<22} {'KeyAcc':<14} {'Shifts':<12} "
        f"{'EV_Base':>7} {'EV_Null':>7} {'EV_MDL':>7} {'dNull':>7} "
        f"{'67_Base':>7} {'67_MDL':>7}"
    )
    print("-" * 92)

    pbits_1 = _perm_bits(17)
    pbits_1w = pbits_1 + 3 * math.log2(17)
    pbits_3 = 3 * _perm_bits(17)
    pbits_3w = pbits_3 + 3 * math.log2(17)

    # 2A. CHUNK17 plants
    for mode, pbits in (
        ("CHUNK17_STREAM", pbits_1),
        ("CHUNK17_WORDS", pbits_1),
        ("CHUNK17_WHEEL", pbits_1w),
    ):
        pl_fol, true_p, true_sh = build_planted_chunk17(
            zl_folios, mode, lat_plant_stream, lat_plant_words, seed=700 + len(mode)
        )
        pl_clean = {fn: pl_fol[fn] for fn in sorted(clean_names) if fn in pl_fol}
        odd_n, _ = harness.odd_even_split(pl_fol)
        train_lines = _folio_lines(pl_fol, [f for f in odd_n if f not in clean_names])

        if mode == "CHUNK17_STREAM":
            fp, _ = solve_chunk17_stream(train_lines, lms["LAT"], restarts=8, steps=1400, seed=101)
            fsh = (0, 0, 0, 0)
            mdl_obj = ChunkCodecModel(mode, lms["LAT"], perm=fp, param_bits=pbits)
        elif mode == "CHUNK17_WORDS":
            fp, _ = solve_chunk17_words(train_lines, wlms["LAT"], restarts=8, steps=1400, seed=102)
            fsh = (0, 0, 0, 0)
            mdl_obj = ChunkCodecModel(mode, wlms["LAT"], perm=fp, param_bits=pbits)
        else:
            fp, fsh, _ = solve_chunk17_wheel(train_lines, lms["LAT"], seed=103)
            mdl_obj = ChunkCodecModel(mode, lms["LAT"], perm=fp, sh=fsh, param_bits=pbits)

        sc_base = probes.score(probes.BaselineRulerModel(), by_folio=pl_fol, clean_pages=pl_clean)
        sc_null = probes.score(ChunkCodecModel(mode, None, use_null=True), by_folio=pl_fol, clean_pages=pl_clean)
        sc_mdl = probes.score(mdl_obj, by_folio=pl_fol, clean_pages=pl_clean)

        acc = _perm_acc(fp, true_p)
        dnull = sc_mdl["even_mdl"] - sc_null["even_mdl"]
        sh_s = f"{fsh}" if mode.endswith("WHEEL") else "-"
        print(
            f"{mode:<22} {f'{acc}/17':<14} {sh_s:<12} "
            f"{sc_base['even_mdl']:7.3f} {sc_null['even_mdl']:7.3f} {sc_mdl['even_mdl']:7.3f} {dnull:+7.3f} "
            f"{sc_base['clean']['mdl']:7.3f} {sc_mdl['clean']['mdl']:7.3f}"
        )

    # 2B. 3SLOT plants
    for mode, pbits in (("3SLOT_DIRECT", pbits_3), ("3SLOT_WHEEL", pbits_3w)):
        pl_fol, tp1, tp2, tp3, true_sh = build_planted_3slot(zl_folios, mode, lat_plant_stream, seed=750 + len(mode))
        pl_clean = {fn: pl_fol[fn] for fn in sorted(clean_names) if fn in pl_fol}
        odd_n, _ = harness.odd_even_split(pl_fol)
        train_lines = _folio_lines(pl_fol, [f for f in odd_n if f not in clean_names])

        if mode == "3SLOT_DIRECT":
            fp1, fp2, fp3, _ = solve_3slot_direct(train_lines, lms["LAT"], restarts=6, steps=1600, seed=104)
            fsh = (0, 0, 0, 0)
            mdl_obj = ThreeSlotCodecModel(mode, lms["LAT"], p1=fp1, p2=fp2, p3=fp3, param_bits=pbits)
        else:
            fp1, fp2, fp3, fsh, _ = solve_3slot_wheel(train_lines, lms["LAT"], seed=105)
            mdl_obj = ThreeSlotCodecModel(mode, lms["LAT"], p1=fp1, p2=fp2, p3=fp3, sh=fsh, param_bits=pbits)

        sc_base = probes.score(probes.BaselineRulerModel(), by_folio=pl_fol, clean_pages=pl_clean)
        sc_null = probes.score(ThreeSlotCodecModel(mode, None, use_null=True), by_folio=pl_fol, clean_pages=pl_clean)
        sc_mdl = probes.score(mdl_obj, by_folio=pl_fol, clean_pages=pl_clean)

        a1, a2, a3 = _perm_acc(fp1, tp1), _perm_acc(fp2, tp2), _perm_acc(fp3, tp3)
        dnull = sc_mdl["even_mdl"] - sc_null["even_mdl"]
        sh_s = f"{fsh}" if mode.endswith("WHEEL") else "-"
        print(
            f"{mode:<22} {f'{a1}/{a2}/{a3}':<14} {sh_s:<12} "
            f"{sc_base['even_mdl']:7.3f} {sc_null['even_mdl']:7.3f} {sc_mdl['even_mdl']:7.3f} {dnull:+7.3f} "
            f"{sc_base['clean']['mdl']:7.3f} {sc_mdl['clean']['mdl']:7.3f}"
        )

    # -----------------------------------------------------------------------
    # PART 3: Real Currier B (`ZL` + `IT` + 67 Clean Prose Lines) Across LAT/ITA/GER
    # -----------------------------------------------------------------------
    print("\n--- PART 3: REAL CURRIER B (`ZL` + `IT` + 67 CLEAN LINES) ACROSS LAT / ITA / GER ---")
    for reading, folios in (("ZL", zl_folios), ("IT", it_folios)):
        odd_n, _ = harness.odd_even_split(folios)
        train_lines = _folio_lines(folios, [f for f in odd_n if f not in clean_names])

        sc_base = probes.score(probes.BaselineRulerModel(), reading=reading.lower())
        sc_n_ch = probes.score(ChunkCodecModel("CHUNK17_STREAM", None, use_null=True), reading=reading.lower())
        sc_n_3s = probes.score(ThreeSlotCodecModel("3SLOT_DIRECT", None, use_null=True), reading=reading.lower())

        print(
            f"\n[{reading}] Ruler: EVEN={sc_base['even_mdl']:.3f} (67-clean={sc_base['clean']['mdl']:.3f}) | "
            f"NullChunk: EVEN={sc_n_ch['even_mdl']:.3f} (67={sc_n_ch['clean']['mdl']:.3f}) | "
            f"Null3Slot: EVEN={sc_n_3s['even_mdl']:.3f} (67={sc_n_3s['clean']['mdl']:.3f})"
        )
        print(
            f"{'Model':<16} {'Lang':<4} {'Shifts':<12} {'EV_MDL':>7} {'dNull':>7} {'dBase':>7} "
            f"{'67_MDL':>7} {'67_dN':>7} {'Sample decoded f66r.1 (first 4 words)'}"
        )
        print("-" * 92)

        f66_line = clean67["f66r"][0][0][:4]

        for lang in ("LAT", "ITA", "GER"):
            # 1. CHUNK17_STREAM
            fp, _ = solve_chunk17_stream(train_lines, lms[lang], restarts=8, steps=1400, seed=201)
            sc = probes.score(ChunkCodecModel("CHUNK17_STREAM", lms[lang], perm=fp, param_bits=pbits_1), reading=reading.lower())
            samp = " ".join("".join(FOLD17_LETTERS[fp[c]] for c in tok17(w)) for w in f66_line)
            print(
                f"{'CHUNK17_STREAM':<16} {lang:<4} {'-':<12} {sc['even_mdl']:7.3f} "
                f"{sc['even_mdl'] - sc_n_ch['even_mdl']:+7.3f} {sc['even_mdl'] - sc_base['even_mdl']:+7.3f} "
                f"{sc['clean']['mdl']:7.3f} {sc['clean']['mdl'] - sc_n_ch['clean']['mdl']:+7.3f} {samp}"
            )

            # 2. CHUNK17_WORDS
            fp, _ = solve_chunk17_words(train_lines, wlms[lang], restarts=8, steps=1400, seed=202)
            sc = probes.score(ChunkCodecModel("CHUNK17_WORDS", wlms[lang], perm=fp, param_bits=pbits_1), reading=reading.lower())
            samp = " ".join("".join(FOLD17_LETTERS[fp[c]] for c in tok17(w)) for w in f66_line)
            print(
                f"{'CHUNK17_WORDS':<16} {lang:<4} {'-':<12} {sc['even_mdl']:7.3f} "
                f"{sc['even_mdl'] - sc_n_ch['even_mdl']:+7.3f} {sc['even_mdl'] - sc_base['even_mdl']:+7.3f} "
                f"{sc['clean']['mdl']:7.3f} {sc['clean']['mdl'] - sc_n_ch['clean']['mdl']:+7.3f} {samp}"
            )

            # 3. CHUNK17_WHEEL
            fp, fsh, _ = solve_chunk17_wheel(train_lines, lms[lang], seed=203)
            sc = probes.score(ChunkCodecModel("CHUNK17_WHEEL", lms[lang], perm=fp, sh=fsh, param_bits=pbits_1w), reading=reading.lower())
            samp = " ".join("".join(FOLD17_LETTERS[fp[c]] for c in tok17(w)) for w in f66_line)
            print(
                f"{'CHUNK17_WHEEL':<16} {lang:<4} {str(fsh):<12} {sc['even_mdl']:7.3f} "
                f"{sc['even_mdl'] - sc_n_ch['even_mdl']:+7.3f} {sc['even_mdl'] - sc_base['even_mdl']:+7.3f} "
                f"{sc['clean']['mdl']:7.3f} {sc['clean']['mdl'] - sc_n_ch['clean']['mdl']:+7.3f} {samp}"
            )

            # 4. 3SLOT_DIRECT
            q1, q2, q3, _ = solve_3slot_direct(train_lines, lms[lang], restarts=6, steps=1600, seed=204)
            sc = probes.score(ThreeSlotCodecModel("3SLOT_DIRECT", lms[lang], p1=q1, p2=q2, p3=q3, param_bits=pbits_3), reading=reading.lower())
            samp = " ".join(
                FOLD17_LETTERS[q1[split_3slot(w)[0]]]
                + FOLD17_LETTERS[q2[split_3slot(w)[1]]]
                + FOLD17_LETTERS[q3[split_3slot(w)[2]]]
                for w in f66_line
            )
            print(
                f"{'3SLOT_DIRECT':<16} {lang:<4} {'-':<12} {sc['even_mdl']:7.3f} "
                f"{sc['even_mdl'] - sc_n_3s['even_mdl']:+7.3f} {sc['even_mdl'] - sc_base['even_mdl']:+7.3f} "
                f"{sc['clean']['mdl']:7.3f} {sc['clean']['mdl'] - sc_n_3s['clean']['mdl']:+7.3f} {samp}"
            )

            # 5. 3SLOT_WHEEL
            q1, q2, q3, fsh, _ = solve_3slot_wheel(train_lines, lms[lang], seed=205)
            sc = probes.score(ThreeSlotCodecModel("3SLOT_WHEEL", lms[lang], p1=q1, p2=q2, p3=q3, sh=fsh, param_bits=pbits_3w), reading=reading.lower())
            samp = " ".join(
                FOLD17_LETTERS[q1[split_3slot(w)[0]]]
                + FOLD17_LETTERS[q2[split_3slot(w)[1]]]
                + FOLD17_LETTERS[q3[split_3slot(w)[2]]]
                for w in f66_line
            )
            print(
                f"{'3SLOT_WHEEL':<16} {lang:<4} {str(fsh):<12} {sc['even_mdl']:7.3f} "
                f"{sc['even_mdl'] - sc_n_3s['even_mdl']:+7.3f} {sc['even_mdl'] - sc_base['even_mdl']:+7.3f} "
                f"{sc['clean']['mdl']:7.3f} {sc['clean']['mdl'] - sc_n_3s['clean']['mdl']:+7.3f} {samp}"
            )


if __name__ == "__main__":
    main()
