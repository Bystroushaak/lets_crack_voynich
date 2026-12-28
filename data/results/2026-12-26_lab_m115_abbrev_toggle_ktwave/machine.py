#!/usr/bin/env python3
"""
M115: Medieval Abbreviated Latin (~35–40% Compression), 2-State `TOGGLE` Wheel Automata,
and Forensic Dissection of the Live 1–2 Line `k/t` Wave (M112).

Three tightly linked experiments over Clean Currier B Prose (`ZL` + `IT` + 67 clean lines):

  Part 1 — Medieval Abbreviated Latin (`LAT_ABBR`, ~35–40% shorter than expanded prose):
    Applies authentic 15th-century Latin scribal abbreviations (Capelli-style sigla, prefix/suffix
    contractions, nasal tilde drops) to the period medical/herbal Latin corpus, verifies exact
    character/word compression ratio, compares its model-free codec profile against Currier B,
    and runs 100%-RT calibrated blind decipherers under `probes.score()` across `HEAD17`,
    `DIGRAM_HT`, `CHUNK17_STREAM`, `CHUNK17_WORDS`, and `3SLOT_DIRECT`.

  Part 2 — 2-State `TOGGLE` Wheel Automata (RemoteFox's 1-bit human flip-flop on wheel triggers):
    (2A) `TOGGLE_2PERM`: switches between two 17-letter ring readings `perm_0 <-> perm_1` until
         the next occurrence of a trigger class (`end_y`, `end_nm`, `end_lr`, `has_sh`, `has_ch`,
         `has_qo`), tested both line-reset and paragraph-carried on `HEAD17` and `CHUNK17` against
         both expanded `LAT` and abbreviated `LAT_ABBR`.
    (2B) `TOGGLE_DIR`: switches wheel rotation direction (`+step <-> -step` mod 17) until the next
         trigger occurrence, searching blindly over triggers and steps `1..8`.
    Both families are calibrated first on 100%-RT Voynich-shaped Latin plants (`17/17 + 17/17`
    and exact trigger/step recovery!).

  Part 3 — Forensic Dissection of the Live 1–2 Line `k/t` Wave (`M112`, `DIFF_W p = 2–3/300`):
    Breaks down the surviving word-disjoint `k/t` wave across Davis hands (`H2/H3/H4/H5`) and
    sections (`BALNEO/STARS/HERBAL`), tests whether it is a line-length / `k->t` clock artifact
    (`LEN_RESID`, `POS_RESID`), checks bimodal 1-bit switch vs smooth drift, and hunts for
    triggers (`-m`, `w0`, `p/f`, `cXh`, `len` jump) predicting `k <-> t` polarity flips.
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

LATIN_FILES = (
    "latin_herbarium_egerton747.txt",
    "latin_trotula.txt",
    "latin_viterbo_de_balneis.txt",
)


# ---------------------------------------------------------------------------
# 1. Authentic 15th-Century Medieval Latin Scribal Abbreviator (~35–40% shorter)
# ---------------------------------------------------------------------------

SIGLA_WORDS = {
    "et": "t", "in": "i", "de": "d", "ad": "a", "cum": "c", "per": "p", "pro": "p",
    "non": "n", "quod": "q", "est": "e", "vel": "l", "sunt": "s", "sed": "s",
    "autem": "a", "enim": "e", "hoc": "h", "haec": "h", "hec": "h", "aut": "a",
    "que": "q", "qui": "q", "quae": "q", "item": "i", "quia": "q", "quam": "q",
    "tamen": "t", "ergo": "g", "igitur": "g", "ideo": "i", "vero": "v", "sicut": "s",
    "contra": "ct", "aqua": "aq", "aquam": "aq", "aquae": "aq", "aque": "aq",
    "herba": "hb", "herbae": "hb", "herbe": "hb", "radix": "rx", "radicis": "rx",
    "folia": "fl", "oleum": "ol", "oleo": "ol", "vinum": "vn", "vino": "vn",
    "dominus": "dn", "valet": "vl", "calida": "cl", "frigida": "fg", "sicca": "sc",
    "humida": "hm", "pulvis": "pl", "pulvere": "pl", "recipe": "rc", "bibat": "bb",
    "decoctio": "dc", "emplastrum": "ep", "unguentum": "ug", "dolorem": "dl",
    "dolor": "dl", "stomachum": "st", "capitis": "cp", "caput": "cp", "febres": "fb",
    "mulieris": "ml", "mulier": "ml", "sanguinem": "sg", "sanguis": "sg",
}


def abbreviate_word_medieval(w: str) -> str:
    """
    Contract a Latin word using 15th-century Capelli-style scribal abbreviations.
    """
    if w in SIGLA_WORDS:
        return SIGLA_WORDS[w]
    s = w.replace("ae", "e").replace("oe", "e").replace("ph", "f").replace("th", "t")
    # Prefix abbreviations (per/pro/pre/con/com/sub/inter/trans)
    for pref, rep in (
        ("trans", "t"), ("inter", "i"), ("super", "s"), ("contra", "c"),
        ("con", "c"), ("com", "c"), ("per", "p"), ("pro", "p"), ("pre", "p"),
        ("sub", "s"), ("dis", "d"),
    ):
        if len(s) > len(pref) + 2 and s.startswith(pref):
            s = rep + s[len(pref):]
            break
    # Suffix abbreviations (-orum, -arum, -ibus, -tionem, -tur, -ter, -que, -us/-um/-is/-em)
    for suf, rep in (
        ("tionem", "tn"), ("tionis", "tn"), ("tione", "tn"), ("orum", "r"), ("arum", "r"),
        ("ibus", "b"), ("ebus", "b"), ("mentum", "mt"), ("menti", "mt"),
        ("tur", "t"), ("ter", "t"), ("que", "q"), ("ntur", "nt"),
        ("us", "s"), ("um", "m"), ("am", "m"), ("em", "m"), ("is", "s"), ("es", "s"),
        ("nt", "n"),
    ):
        if len(s) > len(suf) + 1 and s.endswith(suf):
            s = s[:-len(suf)] + rep
            break
    # Drop nasal tilde (n/m before consonant) and double letters
    s = re.sub(r"[nm](?=[bcdfgpqrstvxz])", "", s)
    s = re.sub(r"(.)\1+", r"\1", s)
    # Collapse `qu` -> `q`
    s = s.replace("qu", "q")
    return s if s else w[0]


def load_latin_expanded_and_abbrev(n_words: int = 55000):
    """
    Load 15th-century Latin words and produce both expanded and medieval-abbreviated streams.
    """
    raw_words: list[str] = []
    for name in LATIN_FILES:
        txt = (probes.PERIOD_DIR / name).read_text(encoding="utf-8", errors="ignore").lower()
        for w in re.findall(r"[a-z]+", txt):
            raw_words.append(w)
            if len(raw_words) >= n_words:
                break
        if len(raw_words) >= n_words:
            break

    fmap = probes.FOLD17_MAP
    exp_words: list[list[int]] = []
    abbr_words: list[list[int]] = []
    exp_chars = 0
    abbr_chars = 0
    for w in raw_words:
        ew = [fmap[c] for c in w if c in fmap]
        aw_s = abbreviate_word_medieval(w)
        aw = [fmap[c] for c in aw_s if c in fmap]
        if ew and aw:
            exp_words.append(ew)
            abbr_words.append(aw)
            exp_chars += len(ew)
            abbr_chars += len(aw)
    comp_pct = 100.0 * (1.0 - abbr_chars / max(1, exp_chars))
    return exp_words, abbr_words, comp_pct


# ---------------------------------------------------------------------------
# 2. Projections (`HEAD17`, `TAIL17`, `CHUNK17`, `3SLOT`) & Trigger Predicates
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
S1_MAP = {
    "qo": 0, "q": 0, "o": 1, "ol": 2, "or": 3, "ar": 3, "l": 4,
    "y": 5, "d": 6, "s": 7, "r": 8, "ch": 9, "sh": 10, "k": 11, "t": 12,
    "p": 13, "f": 13, "ckh": 14, "cth": 14, "cph": 14, "cfh": 14,
    "al": 15, "a": 15, "e": 16, "": 16,
}
S1_RE = re.compile(r"^(qo|ol|or|al|ar|q|o|l|y|d|s|r|ch|sh|ckh|cth|cph|cfh|k|t|p|f|a|e)")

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

HEAD17_NAMES = (
    "k", "ch", "t", "sh", "a", "o", "d", "ch_k", "ch_pf",
    "ch_t", "sh_G", "empty", "ckh", "s", "q", "cXh_oth", "pf_oth",
)
HEAD17_IDX = {k: i for i, k in enumerate(HEAD17_NAMES)}

_CHUNK_CACHE: dict[str, tuple[int, ...]] = {}
_S3_CACHE: dict[str, tuple[int, int, int]] = {}
_HT_CACHE: dict[str, tuple[int, int]] = {}


def tok17(w: str) -> tuple[int, ...]:
    hit = _CHUNK_CACHE.get(w)
    if hit is not None:
        return hit
    res = tuple(CHUNK_MAP.get(m.group(0), 16) for m in CHUNK_PAT.finditer(w))
    if not res:
        res = (16,)
    _CHUNK_CACHE[w] = res
    return res


def split_ht17(w: str) -> tuple[int, int]:
    hit = _HT_CACHE.get(w)
    if hit is not None:
        return hit
    if "w" in w:
        body, t_str = w.split("w", 1)
    else:
        w0 = re.sub(r"^(qo|ol|or|al|ar|q|o|d|y|s|l|r)(?=[ktpfcs])", "", w)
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


def split_3slot(w: str) -> tuple[int, int, int]:
    hit = _S3_CACHE.get(w)
    if hit is not None:
        return hit
    t_str = ""
    if "w" in w:
        pw = w.split("w")
        stem = pw[0]
        tail_part = pw[-1]
        for sf in SUFS:
            if tail_part == sf:
                t_str = sf
                break
        if len(pw) == 3:
            lead, rem = pw[0], pw[1]
            s1 = S1_MAP.get(lead, 16)
            s3 = S3_TMAP.get(t_str, 16)
        else:
            s1, rem, s3 = -1, "", S3_TMAP.get(t_str, 16)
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


TRIGGERS = {
    "end_y": lambda w: w.endswith("y"),
    "end_nm": lambda w: w.endswith(("n", "m")),
    "end_lr": lambda w: w.endswith(("l", "r")),
    "has_sh": lambda w: "sh" in w,
    "has_ch": lambda w: "ch" in w,
    "has_qo": lambda w: w.startswith("qo"),
}


# ---------------------------------------------------------------------------
# 3. Fast 3-Gram LMs (Continuous Stream 17 & WordBoundary 18)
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


class WordBoundaryLM:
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
        self.p2 = [[(c2[a][b] + 2.0 * self.p1[b]) / (t2[a] + 2.0) for b in range(v)] for a in range(v)]
        self.p3 = []
        self.lp3 = []
        for a in range(v):
            mp, mlp = [], []
            for b in range(v):
                if a == bos and b == bos:
                    raw = [(c3[a][b][c] + 4.0 * self.p2[b][c]) if c < 17 else 0.0 for c in range(v)]
                    s = sum(raw)
                    rp = [x / s for x in raw]
                else:
                    rp = [(c3[a][b][c] + 4.0 * self.p2[b][c]) / (t3[a][b] + 4.0) for c in range(v)]
                mp.append(rp)
                mlp.append([math.log2(p) if p > 0.0 else -1e9 for p in rp])
            self.p3.append(mp)
            self.lp3.append(mlp)


# ---------------------------------------------------------------------------
# 4. Fast Pre-Aggregated Solvers (1-Slot, 2-Slot, 3-Slot, Chunk, TOGGLE_2PERM, TOGGLE_DIR)
# ---------------------------------------------------------------------------

def _perm_bits(k: int) -> float:
    return math.lgamma(k + 1) / math.log(2.0)


def _solve_1perm_stats(s1, s2, s3, lm: FastLM17, restarts: int = 8, steps: int = 1200, seed: int = 11) -> tuple[list[int], float]:
    rng = random.Random(seed)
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
                        cur = nv
                        improved = True
                    else:
                        p[i], p[j] = p[j], p[i]
        if cur > best_sc:
            best_sc = cur
            best_p = list(p)
    tot = sum(n for _, n in s1) + sum(n for _, _, n in s2) + sum(n for _, _, _, n in s3)
    return best_p, -best_sc / max(1, tot)


def solve_seq_1perm(seqs: list[list[int]], lm: FastLM17, restarts: int = 8, steps: int = 1200, seed: int = 11) -> tuple[list[int], float]:
    c1: Counter[int] = Counter()
    c2: Counter[tuple[int, int]] = Counter()
    c3: Counter[tuple[int, int, int]] = Counter()
    for seq in seqs:
        if not seq:
            continue
        c1[seq[0]] += 1
        if len(seq) >= 2:
            c2[(seq[0], seq[1])] += 1
        for i in range(2, len(seq)):
            c3[(seq[i - 2], seq[i - 1], seq[i])] += 1
    return _solve_1perm_stats(
        list(c1.items()),
        [(a, b, n) for (a, b), n in c2.items()],
        [(a, b, c, n) for (a, b, c), n in c3.items()],
        lm, restarts=restarts, steps=steps, seed=seed,
    )


def solve_chunk_words(lines: list[list[str]], wlm: WordBoundaryLM, restarts: int = 8, steps: int = 1200, seed: int = 12) -> tuple[list[int], float]:
    c3: Counter[tuple[int, int, int]] = Counter()
    bos = 17
    for ln in lines:
        for w in ln:
            seq = (bos, bos) + tok17(w) + (bos,)
            for i in range(2, len(seq)):
                c3[(seq[i - 2], seq[i - 1], seq[i])] += 1
    s3 = [(a, b, c, n) for (a, b, c), n in c3.items()]
    lp3 = wlm.lp3
    rng = random.Random(seed)

    def score_p(p: list[int]) -> float:
        sc = 0.0
        for a, b, c, n in s3:
            sc += n * lp3[17 if a == 17 else p[a]][17 if b == 17 else p[b]][17 if c == 17 else p[c]]
        return sc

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
                        cur = nv
                        improved = True
                    else:
                        p[i], p[j] = p[j], p[i]
        if cur > best_sc:
            best_sc = cur
            best_p = list(p)
    tot = sum(n for _, _, _, n in s3)
    return best_p, -best_sc / max(1, tot)


def solve_kslot(seqs: list[list[tuple[int, ...]]], k: int, lm: FastLM17, restarts: int = 8, steps: int = 1600, seed: int = 13):
    """
    Generic phase-separated trigram solver for `k=2` (`DIGRAM_HT`) or `k=3` (`3SLOT_DIRECT`).
    """
    c_i1: Counter[int] = Counter()
    c_i12: Counter[tuple[int, int]] = Counter()
    # Map phase (slot_a, slot_b, slot_c) -> Counter[(a, b, c)]
    by_phase: dict[tuple[int, int, int], Counter[tuple[int, int, int]]] = defaultdict(Counter)
    for ln in seqs:
        flat_vals = []
        flat_slots = []
        for tup in ln:
            for si, val in enumerate(tup):
                flat_vals.append(val)
                flat_slots.append(si)
        if not flat_vals:
            continue
        c_i1[flat_vals[0]] += 1
        if len(flat_vals) >= 2:
            c_i12[(flat_vals[0], flat_vals[1])] += 1
        for i in range(2, len(flat_vals)):
            ph = (flat_slots[i - 2], flat_slots[i - 1], flat_slots[i])
            by_phase[ph][(flat_vals[i - 2], flat_vals[i - 1], flat_vals[i])] += 1

    s_i1 = list(c_i1.items())
    s_i12 = [(a, b, n) for (a, b), n in c_i12.items()]
    ph_lists = [(ph, [(a, b, c, n) for (a, b, c), n in cnt.items()]) for ph, cnt in by_phase.items()]
    lp1, lp2, lp3 = lm.lp1, lm.lp2, lm.lp3
    rng = random.Random(seed)

    def score_ps(ps: list[list[int]]) -> float:
        sc = 0.0
        p0, p1 = ps[0], ps[1]
        for a, n in s_i1:
            sc += n * lp1[p0[a]]
        for a, b, n in s_i12:
            sc += n * lp2[p0[a]][p1[b]]
        for (sa, sb, sc_s), items in ph_lists:
            pa, pb, pc = ps[sa], ps[sb], ps[sc_s]
            for a, b, c, n in items:
                sc += n * lp3[pa[a]][pb[b]][pc[c]]
        return sc

    best_ps = [list(range(17)) for _ in range(k)]
    best_sc = -1e18
    for r in range(restarts):
        ps = [list(range(17)) for _ in range(k)]
        if r > 0:
            for p in ps:
                rng.shuffle(p)
        cur = score_ps(ps)
        for st in range(steps):
            t = 45.0 * ((0.15 / 45.0) ** (st / steps))
            sl = rng.randrange(k)
            i, j = rng.sample(range(17), 2)
            p = ps[sl]
            p[i], p[j] = p[j], p[i]
            nv = score_ps(ps)
            if nv >= cur or rng.random() < math.exp((nv - cur) / max(1e-9, t)):
                cur = nv
            else:
                p[i], p[j] = p[j], p[i]
        improved = True
        while improved:
            improved = False
            for sl in range(k):
                p = ps[sl]
                for i in range(17):
                    for j in range(i + 1, 17):
                        p[i], p[j] = p[j], p[i]
                        nv = score_ps(ps)
                        if nv > cur + 1e-5:
                            cur = nv
                            improved = True
                        else:
                            p[i], p[j] = p[j], p[i]
        if cur > best_sc:
            best_sc = cur
            best_ps = [list(p) for p in ps]
    tot = sum(n for _, n in s_i1) + sum(n for _, _, n in s_i12) + sum(n for _, items in ph_lists for _, _, _, n in items)
    return best_ps, -best_sc / max(1, tot)


def solve_toggle_2perm(
    state_sym_seqs: list[list[tuple[int, int]]],
    lm: FastLM17,
    restarts: int = 8,
    steps: int = 1600,
    seed: int = 21,
) -> tuple[list[int], list[int], float]:
    """
    Fast pre-aggregated 2-state solver over sequences of `(state_bit in {0,1}, sym in 0..16)`.
    Recovers `(perm_0, perm_1)` jointly in <0.5s via phase-separated trigram tables!
    """
    c_i1: dict[int, Counter[int]] = defaultdict(Counter)
    c_i12: dict[tuple[int, int], Counter[tuple[int, int]]] = defaultdict(Counter)
    by_ph: dict[tuple[int, int, int], Counter[tuple[int, int, int]]] = defaultdict(Counter)
    for seq in state_sym_seqs:
        if not seq:
            continue
        c_i1[seq[0][0]][seq[0][1]] += 1
        if len(seq) >= 2:
            c_i12[(seq[0][0], seq[1][0])][(seq[0][1], seq[1][1])] += 1
        for i in range(2, len(seq)):
            ph = (seq[i - 2][0], seq[i - 1][0], seq[i][0])
            by_ph[ph][(seq[i - 2][1], seq[i - 1][1], seq[i][1])] += 1

    s1_list = [(st, list(cnt.items())) for st, cnt in c_i1.items()]
    s2_list = [(ph, [(a, b, n) for (a, b), n in cnt.items()]) for ph, cnt in c_i12.items()]
    s3_list = [(ph, [(a, b, c, n) for (a, b, c), n in cnt.items()]) for ph, cnt in by_ph.items()]
    lp1, lp2, lp3 = lm.lp1, lm.lp2, lm.lp3
    rng = random.Random(seed)

    def score_ps(ps: list[list[int]]) -> float:
        sc = 0.0
        for st, items in s1_list:
            pa = ps[st]
            for a, n in items:
                sc += n * lp1[pa[a]]
        for (sa, sb), items in s2_list:
            pa, pb = ps[sa], ps[sb]
            for a, b, n in items:
                sc += n * lp2[pa[a]][pb[b]]
        for (sa, sb, sc_s), items in s3_list:
            pa, pb, pc = ps[sa], ps[sb], ps[sc_s]
            for a, b, c, n in items:
                sc += n * lp3[pa[a]][pb[b]][pc[c]]
        return sc

    best_ps = [list(range(17)), list(range(17))]
    best_sc = -1e18
    for r in range(restarts):
        ps = [list(range(17)), list(range(17))]
        if r > 0:
            rng.shuffle(ps[0])
            rng.shuffle(ps[1])
        cur = score_ps(ps)
        for st in range(steps):
            t = 40.0 * ((0.15 / 40.0) ** (st / steps))
            sl = rng.randrange(2)
            i, j = rng.sample(range(17), 2)
            p = ps[sl]
            p[i], p[j] = p[j], p[i]
            nv = score_ps(ps)
            if nv >= cur or rng.random() < math.exp((nv - cur) / max(1e-9, t)):
                cur = nv
            else:
                p[i], p[j] = p[j], p[i]
        improved = True
        while improved:
            improved = False
            for sl in range(2):
                p = ps[sl]
                for i in range(17):
                    for j in range(i + 1, 17):
                        p[i], p[j] = p[j], p[i]
                        nv = score_ps(ps)
                        if nv > cur + 1e-5:
                            cur = nv
                            improved = True
                        else:
                            p[i], p[j] = p[j], p[i]
        if cur > best_sc:
            best_sc = cur
            best_ps = [list(ps[0]), list(ps[1])]
    tot = (
        sum(n for _, items in s1_list for _, n in items)
        + sum(n for _, items in s2_list for _, _, n in items)
        + sum(n for _, items in s3_list for _, _, _, n in items)
    )
    return best_ps[0], best_ps[1], -best_sc / max(1, tot)


def solve_toggle_dir(
    lines: list[list[str]],
    lm: FastLM17,
    seed: int = 31,
) -> tuple[str, int, list[int], float]:
    """
    2-stage blind solver for `TOGGLE_DIR` (`pos = (pos + dir * step) % 17`, `dir *= -1` on trigger):
      Stage 1: Screen all 49 `(trigger, step)` candidates rapidly on 250 lines using pre-aggregated
               unigram+bigram tables (`<= 1s` total), plus solve exact `perm` on line-initial `i=0`
               words (where `pos=0` is known!) to test every `(trigger, step)` in microseconds!
      Stage 2: Full 3-gram SA + 2-opt on the top-4 screened candidates + static `("none", 0)`.
    """
    lp1, lp2, lp3 = lm.lp1, lm.lp2, lm.lp3
    hs_lines = [[split_ht17(w)[0] for w in ln] for ln in lines if ln]

    # Warm-start perm from line-initial words (where pos=0 is known exactly!)
    w0_seqs = [[hs[0]] for hs in hs_lines]
    p_init, _ = solve_seq_1perm(w0_seqs, lm, restarts=4, steps=400, seed=seed)

    # Also evaluate using bigram-frequency warm-start for each candidate on 300 lines
    cands: list[tuple[str, int]] = [("none", 0)]
    for tname in TRIGGERS:
        for step in range(1, 9):
            cands.append((tname, step))

    sub_lines = lines[:300]
    sub_hs = hs_lines[:300]
    screened: list[tuple[float, str, int, list[int]]] = []
    for tname, step in cands:
        tfn = TRIGGERS.get(tname)
        c1: Counter[tuple[int, int]] = Counter()
        c2: Counter[tuple[int, int, int, int]] = Counter()
        tot2 = 0
        for ln, hs in zip(sub_lines, sub_hs):
            pos, d = 0, 1
            offs = []
            for w in ln:
                offs.append(pos)
                if tfn is not None and tfn(w):
                    d = -d
                pos = (pos + d * step) % 17
            c1[(hs[0], offs[0])] += 1
            tot2 += 1
            for i in range(1, len(hs)):
                c2[(hs[i - 1], offs[i - 1], hs[i], offs[i])] += 1
                tot2 += 1
        s1 = [(a, oa, n) for (a, oa), n in c1.items()]
        s2 = [(a, oa, b, ob, n) for (a, oa, b, ob), n in c2.items()]

        def score_2(p: list[int]) -> float:
            sc = 0.0
            for a, oa, n in s1:
                sc += n * lp1[(p[a] - oa) % 17]
            for a, oa, b, ob, n in s2:
                sc += n * lp2[(p[a] - oa) % 17][(p[b] - ob) % 17]
            return sc

        # Quick 2-opt from frequency-aligned + w0 warm-start (2 starts, fast!)
        rng = random.Random(seed + step * 17 + len(tname))
        best_loc_p, best_loc_sc = list(p_init), score_2(p_init)
        for st_p in (list(p_init), list(range(17))):
            p = list(st_p)
            cur = score_2(p)
            for _ in range(180):
                i, j = rng.sample(range(17), 2)
                p[i], p[j] = p[j], p[i]
                nv = score_2(p)
                if nv >= cur:
                    cur = nv
                else:
                    p[i], p[j] = p[j], p[i]
            # 1 pass 2-opt
            for i in range(17):
                for j in range(i + 1, 17):
                    p[i], p[j] = p[j], p[i]
                    nv = score_2(p)
                    if nv > cur + 1e-5:
                        cur = nv
                    else:
                        p[i], p[j] = p[j], p[i]
            if cur > best_loc_sc:
                best_loc_sc = cur
                best_loc_p = list(p)
        screened.append((-best_loc_sc / max(1, tot2), tname, step, best_loc_p))

    screened.sort(key=lambda x: x[0])
    top_cands = [(t, s, p) for _, t, s, p in screened[:2]]
    if not any(t == "none" and s == 0 for t, s, _ in top_cands):
        top_cands.append(("none", 0, list(p_init)))

    # Stage 2: Full 3-gram polish on ALL lines for the top candidates
    best_all = ("none", 0, list(range(17)), 1e9)
    for tname, step, warm_p in top_cands:
        tfn = TRIGGERS.get(tname)
        c1 = Counter()
        c2 = Counter()
        c3: Counter[tuple[int, int, int, int, int, int]] = Counter()
        tot = 0
        for ln, hs in zip(lines, hs_lines):
            pos, d = 0, 1
            offs = []
            for w in ln:
                offs.append(pos)
                if tfn is not None and tfn(w):
                    d = -d
                pos = (pos + d * step) % 17
            c1[(hs[0], offs[0])] += 1; tot += 1
            if len(hs) >= 2:
                c2[(hs[0], offs[0], hs[1], offs[1])] += 1; tot += 1
            for i in range(2, len(hs)):
                c3[(hs[i - 2], offs[i - 2], hs[i - 1], offs[i - 1], hs[i], offs[i])] += 1; tot += 1
        s1 = [(a, oa, n) for (a, oa), n in c1.items()]
        s2 = [(a, oa, b, ob, n) for (a, oa, b, ob), n in c2.items()]
        s3 = [(a, oa, b, ob, c, oc, n) for (a, oa, b, ob, c, oc), n in c3.items()]

        def score_3(p: list[int]) -> float:
            sc = 0.0
            for a, oa, n in s1:
                sc += n * lp1[(p[a] - oa) % 17]
            for a, oa, b, ob, n in s2:
                sc += n * lp2[(p[a] - oa) % 17][(p[b] - ob) % 17]
            for a, oa, b, ob, c, oc, n in s3:
                sc += n * lp3[(p[a] - oa) % 17][(p[b] - ob) % 17][(p[c] - oc) % 17]
            return sc

        rng = random.Random(seed + step * 31 + len(tname))
        loc_p, loc_sc = list(warm_p), score_3(warm_p)
        for r in range(2):
            p = list(warm_p) if r == 0 else list(range(17))
            if r > 0:
                rng.shuffle(p)
            cur = score_3(p)
            for st in range(300):
                t = 25.0 * ((0.2 / 25.0) ** (st / 300))
                i, j = rng.sample(range(17), 2)
                p[i], p[j] = p[j], p[i]
                nv = score_3(p)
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
                        nv = score_3(p)
                        if nv > cur + 1e-5:
                            cur = nv
                            improved = True
                        else:
                            p[i], p[j] = p[j], p[i]
            if cur > loc_sc:
                loc_sc = cur
                loc_p = list(p)
        h_tr = -loc_sc / max(1, tot)
        if h_tr < best_all[3]:
            best_all = (tname, step, loc_p, h_tr)

    return best_all


# ---------------------------------------------------------------------------
# 5. Strictly Normalized `probes.score()` Models
# ---------------------------------------------------------------------------

class UnifiedSlotModel:
    """
    Strictly normalized `probes.score()` model for `HEAD17`, `DIGRAM_HT`, `3SLOT_DIRECT`,
    `CHUNK17_STREAM`, `CHUNK17_WORDS`, `TOGGLE_2PERM`, `TOGGLE_DIR`, and their exact Nulls.
    """

    def __init__(
        self,
        kind: str,
        lm: FastLM17 | WordBoundaryLM | None,
        perms: list[list[int]] | None = None,
        trig_name: str = "end_y",
        step: int = 0,
        para_carry: bool = False,
        param_bits: float = 0.0,
        use_null: bool = False,
    ) -> None:
        self.kind = kind
        self.lm = lm
        self.perms = perms
        self.trig_name = trig_name
        self.step = step
        self.para_carry = para_carry
        self.param_bits = param_bits
        self.use_null = use_null
        self._para_state = 0

    def _key_of(self, w: str):
        if self.kind in ("HEAD17", "TOGGLE_2PERM_H", "TOGGLE_DIR"):
            return split_ht17(w)[0]
        if self.kind == "DIGRAM_HT":
            return split_ht17(w)
        if self.kind == "3SLOT_DIRECT":
            return split_3slot(w)
        return tok17(w)

    def fit(self, train_folios: dict[str, list[list[list[str]]]]) -> None:
        self.char_w = probes.CharTrigramModel()
        all_w = [w for paras in train_folios.values() for par in paras for ln in par for w in ln]
        self.char_w.fit_strings(all_w)
        self.c_w: dict = defaultdict(Counter)
        self.k_cnt: Counter = Counter()
        self.len_cnt: Counter[int] = Counter()
        self.tot_w = 0
        # Empirical 3-gram over keys for Null
        self.e1 = [0] * 17
        self.e2 = [[0] * 17 for _ in range(17)]
        self.et2 = [0] * 17
        self.e3 = [[[0] * 17 for _ in range(17)] for _ in range(17)]
        self.et3 = [[0] * 17 for _ in range(17)]
        etot = 0
        for paras in train_folios.values():
            for par in paras:
                for ln in par:
                    flat = []
                    for w in ln:
                        k = self._key_of(w)
                        self.c_w[k][w] += 1
                        self.k_cnt[k] += 1
                        self.tot_w += 1
                        if isinstance(k, tuple):
                            self.len_cnt[len(k)] += 1
                            flat.extend(k)
                        else:
                            flat.append(k)
                    for i, c in enumerate(flat):
                        self.e1[c] += 1
                        etot += 1
                        if i >= 1:
                            self.e2[flat[i - 1]][c] += 1
                            self.et2[flat[i - 1]] += 1
                        if i >= 2:
                            self.e3[flat[i - 2]][flat[i - 1]][c] += 1
                            self.et3[flat[i - 2]][flat[i - 1]] += 1
        self.ep1 = [(self.e1[a] + 0.5) / (etot + 8.5) for a in range(17)]
        self.ep2 = [[(self.e2[a][b] + 2.0 * self.ep1[b]) / (self.et2[a] + 2.0) for b in range(17)] for a in range(17)]
        self.ep3 = [
            [[(self.e3[a][b][c] + 4.0 * self.ep2[b][c]) / (self.et3[a][b] + 4.0) for c in range(17)] for b in range(17)]
            for a in range(17)
        ]

    def begin_para(self) -> None:
        self._para_state = 0

    def _p_len(self, k: int) -> float:
        if k <= 12:
            return 0.999 * (self.len_cnt[k] + 0.5) / (self.tot_w + 6.0)
        return 0.001 * (0.5 ** (k - 12))

    def _p_emit(self, w: str, key) -> float:
        cnt = self.k_cnt[key]
        return (self.c_w[key][w] + 1.5 * self.char_w.prob(w)) / (cnt + 1.5)

    def line_probs(self, line: list[str], **_kwargs) -> list[float]:
        out: list[float] = []
        p2, p1 = -1, -1
        st = self._para_state if self.para_carry else 0
        pos = 0
        d = 1
        tfn = TRIGGERS.get(self.trig_name)
        is_var = self.kind in ("CHUNK17_STREAM", "CHUNK17_WORDS", "TOGGLE_2PERM_C")

        for w in line:
            key = self._key_of(w)
            p_em = self._p_emit(w, key)
            if self.use_null:
                seq = key if isinstance(key, tuple) else (key,)
                p_seq = self._p_len(len(seq)) if is_var else 1.0
                for c in seq:
                    if p1 < 0:
                        p_seq *= self.ep1[c]
                    elif p2 < 0:
                        p_seq *= self.ep2[p1][c]
                    else:
                        p_seq *= self.ep3[p2][p1][c]
                    p2, p1 = p1, c
                out.append(max(min(p_seq * p_em, 1.0), 1e-300))
                continue

            if self.kind == "CHUNK17_WORDS":
                assert isinstance(self.lm, WordBoundaryLM) and self.perms is not None
                bos = WordBoundaryLM.BOS
                perm = self.perms[0]
                seq = [bos, bos] + [perm[c] for c in key] + [bos]
                p_seq = 1.0
                for i in range(2, len(seq)):
                    p_seq *= self.lm.p3[seq[i - 2]][seq[i - 1]][seq[i]]
                out.append(max(min(p_seq * p_em, 1.0), 1e-300))
                continue

            assert isinstance(self.lm, FastLM17) and self.perms is not None
            if self.kind == "HEAD17":
                decoded = (self.perms[0][key],)
            elif self.kind == "DIGRAM_HT":
                decoded = (self.perms[0][key[0]], self.perms[1][key[1]])
            elif self.kind == "3SLOT_DIRECT":
                decoded = (self.perms[0][key[0]], self.perms[1][key[1]], self.perms[2][key[2]])
            elif self.kind == "CHUNK17_STREAM":
                decoded = tuple(self.perms[0][c] for c in key)
            elif self.kind == "TOGGLE_2PERM_H":
                decoded = (self.perms[st][key],)
                if tfn is not None and tfn(w):
                    st ^= 1
            elif self.kind == "TOGGLE_2PERM_C":
                decoded = tuple(self.perms[st][c] for c in key)
                if tfn is not None and tfn(w):
                    st ^= 1
            elif self.kind == "TOGGLE_DIR":
                decoded = ((self.perms[0][key] - pos) % 17,)
                if tfn is not None and tfn(w):
                    d = -d
                pos = (pos + d * self.step) % 17
            else:
                raise ValueError(self.kind)

            p_seq = self._p_len(len(decoded)) if is_var else 1.0
            for ch in decoded:
                if p1 < 0:
                    p_seq *= self.lm.p1[ch]
                elif p2 < 0:
                    p_seq *= self.lm.p2[p1][ch]
                else:
                    p_seq *= self.lm.p3[p2][p1][ch]
                p2, p1 = p1, ch
            out.append(max(min(p_seq * p_em, 1.0), 1e-300))

        if self.para_carry:
            self._para_state = st
        return out


# ---------------------------------------------------------------------------
# 6. 100%-RT Plant Builders for Abbreviated Latin & `TOGGLE` Automata
# ---------------------------------------------------------------------------

def _make_ht_word(h: int, t: int, pool_ht: dict, rng: random.Random) -> str:
    cands = pool_ht.get((h, t))
    if cands:
        return rng.choice(cands)
    h_f = ["k", "ch", "t", "sh", "a", "o", "d", "chk", "chp", "cht", "shk", "", "ckh", "s", "q", "cth", "p"]
    t_f = ["eedy", "edy", "ody", "dy", "eey", "ey", "y", "aiin", "ain", "in", "ol", "al", "or", "ar", "am", "l", "s"]
    cand = f"{h_f[h]}w{t_f[t]}"
    assert split_ht17(cand) == (h, t)
    return cand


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
        chosen = None
        for sp in alts[c]:
            if tok17("".join(parts) + sp) == tup[: idx + 1]:
                chosen = sp
                break
        if chosen is None:
            for sp_p in alts[tup[idx - 1]]:
                for sp in alts[c]:
                    if tok17("".join(parts[:-1]) + sp_p + sp) == tup[: idx + 1]:
                        parts[-1] = sp_p
                        chosen = sp
                        break
                if chosen is not None:
                    break
        assert chosen is not None, f"Chunk RT fail {tup}"
        parts.append(chosen)
    res = "".join(parts)
    assert tok17(res) == tup
    return res


def _make_3slot_word(tr: tuple[int, int, int], pool_3s: dict, rng: random.Random) -> str:
    cands = pool_3s.get(tr)
    if cands:
        return rng.choice(cands)
    s1_f = ["qo", "o", "ol", "or", "l", "y", "d", "s", "r", "ch", "sh", "k", "t", "p", "ckh", "al", "e"]
    s2_f = ["", "ckh", "cth", "chk", "cht", "ch", "sh", "k", "t", "p", "ee", "e", "o", "d", "a", "l", "q"]
    s3_f = ["eedy", "edy", "ody", "dy", "eey", "ey", "y", "aiin", "ain", "in", "ol", "al", "or", "ar", "am", "l", "s"]
    cand = f"{s1_f[tr[0]]}w{s2_f[tr[1]]}w{s3_f[tr[2]]}"
    assert split_3slot(cand) == tr
    return cand


def build_plant_part1(
    ref_folios: dict[str, list[list[list[str]]]],
    kind: str,
    plain_stream: list[int],
    plain_words: list[list[int]],
    seed: int,
):
    """
    Build 100%-RT Voynich-shaped plant for abbreviated Latin (`HEAD17`, `DIGRAM_HT`,
    `CHUNK17_STREAM`, `CHUNK17_WORDS`, `3SLOT_DIRECT`).
    """
    rng = random.Random(seed)
    pool_ht: dict = defaultdict(list)
    pool_h: dict = defaultdict(list)
    pool_ch: dict = defaultdict(list)
    pool_3s: dict = defaultdict(list)
    b_lens = []
    for paras in ref_folios.values():
        for par in paras:
            for ln in par:
                for w in ln:
                    ht = split_ht17(w)
                    pool_ht[ht].append(w)
                    pool_h[ht[0]].append(w)
                    t = tok17(w)
                    pool_ch[t].append(w)
                    b_lens.append(len(t))
                    pool_3s[split_3slot(w)].append(w)

    k = 1 if kind in ("HEAD17", "CHUNK17_STREAM", "CHUNK17_WORDS") else (2 if kind == "DIGRAM_HT" else 3)
    perms = [list(range(17)) for _ in range(k)]
    invs = [[0] * 17 for _ in range(k)]
    for si in range(k):
        rng.shuffle(perms[si])
        for c, l in enumerate(perms[si]):
            invs[si][l] = c

    out: dict[str, list[list[list[str]]]] = {}
    pos = 0
    wi = 0
    for fn, paras in ref_folios.items():
        fp = []
        for par in paras:
            pl = []
            for ln in par:
                out_ln = []
                src_ln: list[int] = []
                for _ in ln:
                    if kind == "HEAD17":
                        a = plain_stream[pos]; pos += 1
                        src_ln.append(a)
                        out_ln.append(rng.choice(pool_h[invs[0][a]]))
                    elif kind == "DIGRAM_HT":
                        a, b = plain_stream[pos], plain_stream[pos + 1]; pos += 2
                        src_ln.extend((a, b))
                        out_ln.append(_make_ht_word(invs[0][a], invs[1][b], pool_ht, rng))
                    elif kind == "3SLOT_DIRECT":
                        a, b, c = plain_stream[pos], plain_stream[pos + 1], plain_stream[pos + 2]; pos += 3
                        src_ln.extend((a, b, c))
                        out_ln.append(_make_3slot_word((invs[0][a], invs[1][b], invs[2][c]), pool_3s, rng))
                    elif kind == "CHUNK17_STREAM":
                        cl = b_lens[wi % len(b_lens)]; wi += 1
                        seg = plain_stream[pos:pos + cl]; pos += cl
                        src_ln.extend(seg)
                        out_ln.append(_make_chunk_word(tuple(invs[0][x] for x in seg), pool_ch, rng))
                    else:  # CHUNK17_WORDS
                        seg = plain_words[wi % len(plain_words)][:9]; wi += 1
                        src_ln.extend(seg)
                        out_ln.append(_make_chunk_word(tuple(invs[0][x] for x in seg), pool_ch, rng))
                # 100% RT assert!
                dec: list[int] = []
                for w in out_ln:
                    if kind == "HEAD17":
                        dec.append(perms[0][split_ht17(w)[0]])
                    elif kind == "DIGRAM_HT":
                        h, t = split_ht17(w)
                        dec.extend((perms[0][h], perms[1][t]))
                    elif kind == "3SLOT_DIRECT":
                        s1, s2, s3 = split_3slot(w)
                        dec.extend((perms[0][s1], perms[1][s2], perms[2][s3]))
                    else:
                        dec.extend(perms[0][c] for c in tok17(w))
                assert dec == src_ln, f"{kind} RT fail"
                pl.append(out_ln)
            fp.append(pl)
        out[fn] = fp
    return out, perms


def build_plant_toggle(
    ref_folios: dict[str, list[list[list[str]]]],
    mode: str,
    plain_stream: list[int],
    trig_name: str = "end_y",
    step: int = 3,
    seed: int = 801,
):
    """
    Build 100%-RT planted ciphertext for `TOGGLE_2PERM_H` or `TOGGLE_DIR` over `HEAD17`.
    """
    rng = random.Random(seed)
    pool_h: dict[int, list[str]] = defaultdict(list)
    for paras in ref_folios.values():
        for par in paras:
            for ln in par:
                for w in ln:
                    pool_h[split_ht17(w)[0]].append(w)

    tfn = TRIGGERS[trig_name]
    if mode == "TOGGLE_2PERM_H":
        p0, p1 = list(range(17)), list(range(17))
        rng.shuffle(p0); rng.shuffle(p1)
        i0, i1 = [0] * 17, [0] * 17
        for c in range(17):
            i0[p0[c]] = c; i1[p1[c]] = c
        perms = [p0, p1]
    else:
        p0 = list(range(17))
        rng.shuffle(p0)
        i0 = [0] * 17
        for c in range(17):
            i0[p0[c]] = c
        perms = [p0]

    out: dict[str, list[list[list[str]]]] = {}
    pos_s = 0
    for fn, paras in ref_folios.items():
        fp = []
        for par in paras:
            pl = []
            for ln in par:
                out_ln = []
                src_ln = []
                st = 0
                wpos = 0
                d = 1
                for _ in ln:
                    ch = plain_stream[pos_s]; pos_s += 1
                    src_ln.append(ch)
                    if mode == "TOGGLE_2PERM_H":
                        h = i0[ch] if st == 0 else i1[ch]
                        w = rng.choice(pool_h[h])
                        if tfn(w):
                            st ^= 1
                    else:
                        h = i0[(ch + wpos) % 17]
                        w = rng.choice(pool_h[h])
                        if tfn(w):
                            d = -d
                        wpos = (wpos + d * step) % 17
                    out_ln.append(w)
                # 100% RT verification
                dec = []
                st_d, wpos_d, d_d = 0, 0, 1
                for w in out_ln:
                    h = split_ht17(w)[0]
                    if mode == "TOGGLE_2PERM_H":
                        dec.append(perms[st_d][h])
                        if tfn(w):
                            st_d ^= 1
                    else:
                        dec.append((perms[0][h] - wpos_d) % 17)
                        if tfn(w):
                            d_d = -d_d
                        wpos_d = (wpos_d + d_d * step) % 17
                assert dec == src_ln, f"{mode} RT fail"
                pl.append(out_ln)
            fp.append(pl)
        out[fn] = fp
    return out, perms


# ---------------------------------------------------------------------------
# 7. Part 3: Forensic Dissection of the Live 1–2 Line `k/t` Wave (M112)
# ---------------------------------------------------------------------------

def _fast_r(xs: list[float], ys: list[float]) -> float:
    n = len(xs)
    if n < 15:
        return 0.0
    sx = sum(xs); sy = sum(ys)
    sxx = sum(x * x for x in xs); syy = sum(y * y for y in ys)
    sxy = sum(x * y for x, y in zip(xs, ys))
    vx = n * sxx - sx * sx; vy = n * syy - sy * sy
    if vx <= 1e-18 or vy <= 1e-18:
        return 0.0
    return (n * sxy - sx * sy) / math.sqrt(vx * vy)


def _line_kt(words: list[str], exclude: set[str] | None = None) -> float | None:
    gs = [g for w in words if (exclude is None or w not in exclude) for g in re.findall(r"(?<!c)[kt]", w)]
    if not gs:
        return None
    return sum(1.0 for g in gs if g == "t") / len(gs)


def _line_kt_pos_resid(words: list[str], pos_curve: list[float], exclude: set[str] | None = None) -> float | None:
    """
    Mean `(is_t - E[t | relative_pos_bin])` over non-excluded words, removing the within-line
    `k -> t` clock AND line-length effects!
    """
    n = len(words)
    if n == 0:
        return None
    diffs = []
    nb = len(pos_curve)
    for i, w in enumerate(words):
        if exclude is not None and w in exclude:
            continue
        gs = re.findall(r"(?<!c)[kt]", w)
        if not gs:
            continue
        b = min(nb - 1, int(i * nb / n))
        exp_t = pos_curve[b]
        for g in gs:
            diffs.append((1.0 if g == "t" else 0.0) - exp_t)
    return (sum(diffs) / len(diffs)) if diffs else None


def part3_kt_wave_dissection() -> None:
    print("\n" + "=" * 92)
    print("PART 3: FORENSIC DISSECTION OF THE LIVE 1–2 LINE `k/t` WAVE (`M112`, `dealt_places_noself`)")
    print("=" * 92)
    harness.attach_voynich_box()
    from box import sources

    DEALS = 300
    for rd in ("zl", "it"):
        hand_map = {p.name: getattr(p, "hand", "-") for p in sources.pages(rd)}
        by_fol = harness.load_b(rd)

        # Build empirical 5-bin within-line `k->t` clock curve over all body lines
        nb = 5
        bin_t = [0] * nb
        bin_n = [0] * nb
        for fparas in by_fol.values():
            for par in fparas:
                if len(par) < 4:
                    continue
                for ln in par[1:]:
                    ws = ln.words
                    n = len(ws)
                    for i, w in enumerate(ws):
                        gs = re.findall(r"(?<!c)[kt]", w)
                        if not gs:
                            continue
                        b = min(nb - 1, int(i * nb / n))
                        bin_n[b] += len(gs)
                        bin_t[b] += sum(1 for g in gs if g == "t")
        pos_curve = [bin_t[b] / max(1, bin_n[b]) for b in range(nb)]
        print(f"\n[{rd.upper()}] Within-line k->t clock (5 bins L->R): {[round(x, 3) for x in pos_curve]}")

        # Breakdown by hand and by section
        slices = [
            ("ALL_B", lambda fn: True),
            ("HAND_2", lambda fn: hand_map.get(fn) == "2"),
            ("HAND_3", lambda fn: hand_map.get(fn) == "3"),
            ("HAND_4+5+other", lambda fn: hand_map.get(fn) not in ("2", "3")),
            ("SEC_BALNEO", lambda fn: harness.folio_section(fn) == "BALNEO"),
            ("SEC_STARS", lambda fn: harness.folio_section(fn) == "STARS"),
            ("SEC_HERBAL", lambda fn: harness.folio_section(fn) == "HERBAL_OTHER"),
        ]

        print(
            f"{'Slice':<15} {'Paras':>5} {'Pairs':>5} | "
            f"{'RAW_r':>7} {'p/300':>5} | {'DIFFW_r':>7} {'p/300':>5} | "
            f"{'RESID_r':>7} {'p/300':>5} | {'Len_r':>6}"
        )
        print("-" * 92)

        all_body_paras = []
        for sl_name, pred in slices:
            paras = []
            for fn, fparas in by_fol.items():
                if not pred(fn):
                    continue
                for par in fparas:
                    if len(par) < 4:
                        continue
                    paras.append([list(ln.words) for ln in par[1:]])
            if sl_name == "ALL_B":
                all_body_paras = paras

            # Precompute per-line word sets and per-word (gallows_list, rel_bin) for 15x speedup!
            def pack_line(words):
                n = len(words)
                wset = frozenset(words)
                items = []
                for idx_w, w in enumerate(words):
                    gs = re.findall(r"(?<!c)[kt]", w)
                    if gs:
                        b = min(nb - 1, int(idx_w * nb / n))
                        exp_t = pos_curve[b]
                        nt = sum(1.0 for g in gs if g == "t")
                        ng = len(gs)
                        items.append((w, nt, ng, nt - ng * exp_t))
                return (wset, items)

            packed_paras = [[pack_line(ln) for ln in p] for p in paras if len(p) >= 2]
            grouped = [
                [((i, pp[i]), (i + 1, pp[i + 1])) for i in range(len(pp) - 1)]
                for pp in packed_paras
            ]

            def eval_all(gp):
                rx, ry, dx, dy, ex, ey = [], [], [], [], [], []
                for pairs in gp:
                    for (_, (wa, ia)), (_, (wb, ib)) in pairs:
                        # Raw
                        ga = sum(x[2] for x in ia); gb = sum(x[2] for x in ib)
                        if ga and gb:
                            rx.append(sum(x[1] for x in ia) / ga)
                            ry.append(sum(x[1] for x in ib) / gb)
                        # Diff-word & pos-resid
                        sh = wa & wb
                        dga = sum(x[2] for x in ia if x[0] not in sh)
                        dgb = sum(x[2] for x in ib if x[0] not in sh)
                        if dga and dgb:
                            dx.append(sum(x[1] for x in ia if x[0] not in sh) / dga)
                            dy.append(sum(x[1] for x in ib if x[0] not in sh) / dgb)
                            ex.append(sum(x[3] for x in ia if x[0] not in sh) / dga)
                            ey.append(sum(x[3] for x in ib if x[0] not in sh) / dgb)
                return _fast_r(rx, ry), _fast_r(dx, dy), _fast_r(ex, ey), len(rx)

            def eval_len_kt(ps):
                xs, ys = [], []
                for p in ps:
                    for ln in p:
                        v = _line_kt(ln)
                        if v is not None:
                            xs.append(float(len(ln))); ys.append(v)
                return _fast_r(xs, ys)

            obs_raw, obs_dw, obs_res, n_pr = eval_all(grouped)
            obs_len = eval_len_kt(paras)

            if n_pr < 40:
                print(f"{sl_name:<15} {len(paras):5d} {n_pr:5d} | (too few pairs)")
                continue

            p_raw = p_dw = p_res = 0
            for rep in range(DEALS):
                dp = probes.dealt_places_noself(grouped, seed=11500 + len(sl_name) * 1000 + rep)
                rr, rd_w, re_w, _ = eval_all(dp)
                if rr >= obs_raw:
                    p_raw += 1
                if rd_w >= obs_dw:
                    p_dw += 1
                if re_w >= obs_res:
                    p_res += 1
            print(
                f"{sl_name:<15} {len(paras):5d} {n_pr:5d} | "
                f"{obs_raw:+7.4f} {p_raw:5d} | {obs_dw:+7.4f} {p_dw:5d} | "
                f"{obs_res:+7.4f} {p_res:5d} | {obs_len:+6.3f}"
            )

        # Distribution shape (bimodal 1-bit switch vs unimodal) + Polarity-flip triggers!
        kt_vals = []
        for p in all_body_paras:
            for ln in p:
                gs = [g for w in ln for g in re.findall(r"(?<!c)[kt]", w)]
                if len(gs) >= 3:
                    kt_vals.append(sum(1.0 for g in gs if g == "t") / len(gs))
        med = sorted(kt_vals)[len(kt_vals) // 2]
        # Histogram in 5 bins: [0,0.2), [0.2,0.4), [0.4,0.6), [0.6,0.8), [0.8,1.0]
        hist = [0] * 5
        for v in kt_vals:
            hist[min(4, int(v * 5))] += 1
        hist_pct = [round(100.0 * c / len(kt_vals), 1) for c in hist]

        # Test whether `flip` (crossing median between r and r+1) correlates with boundary/trigger features
        trig_stats: dict[str, list[int]] = defaultdict(lambda: [0, 0, 0, 0])  # [flip_1, tot_1, flip_0, tot_0]
        runs_obs = []
        for p in all_body_paras:
            pols = []
            for ln in p:
                v = _line_kt(ln)
                pols.append(None if v is None else (1 if v >= med else 0))
            # Run lengths
            cur_r = 0
            cur_v = None
            for pv in pols:
                if pv is None:
                    continue
                if pv == cur_v:
                    cur_r += 1
                else:
                    if cur_r > 0:
                        runs_obs.append(cur_r)
                    cur_v = pv
                    cur_r = 1
            if cur_r > 0:
                runs_obs.append(cur_r)

            for i in range(len(p) - 1):
                if pols[i] is None or pols[i + 1] is None:
                    continue
                fl = 1 if pols[i] != pols[i + 1] else 0
                la, lb = p[i], p[i + 1]
                feats = {
                    "prev_end_m": la[-1].endswith("m"),
                    "prev_end_y": la[-1].endswith("y"),
                    "next_w0_q": lb[0].startswith("q"),
                    "next_w0_y": lb[0].startswith("y"),
                    "prev_has_pf": any(("p" in w or "f" in w) for w in la),
                    "prev_has_cXh": any(("ckh" in w or "cth" in w or "cph" in w or "cfh" in w) for w in la),
                    "len_jump>=3": abs(len(lb) - len(la)) >= 3,
                }
                for fk, fval in feats.items():
                    if fval:
                        trig_stats[fk][0] += fl; trig_stats[fk][1] += 1
                    else:
                        trig_stats[fk][2] += fl; trig_stats[fk][3] += 1

        mean_run = sum(runs_obs) / max(1, len(runs_obs))
        print(f"  [{rd.upper()}] Distribution of line t/(k+t) (n>=3 gallows, N={len(kt_vals)}, med={med:.3f}): 5-bin% = {hist_pct} | mean_run={mean_run:.3f}")
        print(f"  [{rd.upper()}] Polarity flip rate P(flip | feat=1) vs P(flip | feat=0):")
        for fk, (f1, n1, f0, n0) in trig_stats.items():
            p1 = 100.0 * f1 / max(1, n1)
            p0 = 100.0 * f0 / max(1, n0)
            print(f"    {fk:<15}: feat=1 {p1:5.1f}% (n={n1:4d}) vs feat=0 {p0:5.1f}% (n={n0:4d}) | diff={p1 - p0:+5.1f} pp")


# ---------------------------------------------------------------------------
# 8. Main Runner
# ---------------------------------------------------------------------------

def _folio_lines(folios: dict, names: list[str]) -> list[list[str]]:
    return [ln for fn in names for par in folios[fn] for ln in par if ln]


def _perm_acc(found: list[int], truth: list[int]) -> int:
    return sum(1 for a, b in zip(found, truth) if a == b)


def _codec_fp(label: str, folios: dict, chunk_fn) -> dict:
    lines = [ln for paras in folios.values() for par in paras for ln in par if ln]
    words = [w for ln in lines for w in ln]
    toks = [chunk_fn(w) for w in words]
    mean_c = sum(len(t) for t in toks) / max(1, len(toks))

    def ent(xs):
        c = Counter(xs); n = len(xs)
        return -sum((v / n) * math.log2(v / n) for v in c.values()) if n else 0.0

    def mi(ps):
        n = len(ps)
        if not n:
            return 0.0
        ca = Counter(a for a, _ in ps); cb = Counter(b for _, b in ps); cab = Counter(ps)
        return 1000.0 * sum((v / n) * math.log2((v / n) / ((ca[a] / n) * (cb[b] / n))) for (a, b), v in cab.items())

    bg_in = [(t[i], t[i + 1]) for t in toks for i in range(len(t) - 1)]
    lf = [[c for w in ln for c in chunk_fn(w)] for ln in lines]
    tg = [(s[i], s[i + 1], s[i + 2]) for s in lf for i in range(len(s) - 2)]
    h3 = ent(tg) - ent([(a, b) for a, b, _ in tg])
    ep = mi([(chunk_fn(ln[i])[-1], chunk_fn(ln[i + 1])[0]) for ln in lines for i in range(len(ln) - 1)])
    pe = mi([(chunk_fn(ln[i])[0], chunk_fn(ln[i + 1])[-1]) for ln in lines for i in range(len(ln) - 1)])
    wc = Counter(words)
    hpx = 100.0 * sum(1 for v in wc.values() if v == 1) / max(1, len(wc))
    ttrs = [len(set(words[i:i + 1000])) / 1000.0 for i in range(0, len(words) - 999, 1000)]
    _, _, k4d = probes.probe_k4_same_vs_diff([{"folio": fn, "paras": ps} for fn, ps in folios.items()])
    return {
        "label": label, "c/w": mean_c, "h3": h3, "b/w": mean_c * h3,
        "inMI": mi(bg_in), "ep": ep, "pe": pe, "asym": ep / max(0.5, pe),
        "hpx": hpx, "ttr": sum(ttrs) / max(1, len(ttrs)), "k4d": k4d,
    }


def main() -> None:
    if "--part3-only" in sys.argv:
        part3_kt_wave_dissection()
        return
    print("=" * 92)
    print("M115: MEDIEVAL ABBREVIATED LATIN (~40% COMPRESSION), `TOGGLE` AUTOMATA & `k/t` WAVE PITVA")
    print("=" * 92)

    exp_words, abbr_words, comp_pct = load_latin_expanded_and_abbrev(60000)
    exp_tr_w, exp_pl_w = exp_words[:26000], exp_words[27000:]
    abbr_tr_w, abbr_pl_w = abbr_words[:26000], abbr_words[27000:]
    exp_tr_s = [c for w in exp_tr_w for c in w]
    exp_pl_s = [c for w in exp_pl_w for c in w]
    abbr_tr_s = [c for w in abbr_tr_w for c in w]
    abbr_pl_s = [c for w in abbr_pl_w for c in w]

    mean_exp = sum(len(w) for w in exp_words) / len(exp_words)
    mean_abbr = sum(len(w) for w in abbr_words) / len(abbr_words)
    print(
        f"\nMedieval Latin abbreviator: mean word len {mean_exp:.2f} -> {mean_abbr:.2f} chars "
        f"(compression = {comp_pct:.1f}%)"
    )

    lm_exp = FastLM17(exp_tr_s)
    lm_abbr = FastLM17(abbr_tr_s)
    wlm_abbr = WordBoundaryLM(abbr_tr_w)

    zl_fol = probes._as_folio_dict(harness.load_b("zl"))
    it_fol = probes._as_folio_dict(harness.load_b("it"))
    clean67 = probes.load_clean_prose_67()
    clean_names = set(clean67.keys())

    # -----------------------------------------------------------------------
    # PART 1A: Model-Free Fingerprint of Abbreviated Latin vs Currier B
    # -----------------------------------------------------------------------
    print("\n--- PART 1A: MODEL-FREE PROFILE OF MEDIEVAL ABBREVIATED LATIN vs CURRIER B ---")
    b_lens = [len(tok17(w)) for paras in zl_fol.values() for par in paras for ln in par for w in ln]

    def mk_dot_fol(src_mode: str):
        fol = {}
        wi = 0; pos = 0
        for fn, paras in zl_fol.items():
            fp = []
            for par in paras:
                pl = []
                for ln in par:
                    oln = []
                    for _ in ln:
                        if src_mode == "WORD":
                            seg = abbr_pl_w[wi % len(abbr_pl_w)]; wi += 1
                        else:
                            k = b_lens[wi % len(b_lens)]; wi += 1
                            seg = abbr_pl_s[pos:pos + k]; pos += k
                        oln.append(".".join(f"{c:02d}" for c in seg))
                    pl.append(oln)
                fp.append(pl)
            fol[fn] = fp
        return fol

    dot_fn = lambda w: tuple(int(x) for x in w.split("."))
    fps = [
        _codec_fp("REAL_B_ZL (CHUNK17)", zl_fol, tok17),
        _codec_fp("REAL_B_IT (CHUNK17)", it_fol, tok17),
        _codec_fp("ABBR_WORD1_1 (LAT_ABBR)", mk_dot_fol("WORD"), dot_fn),
        _codec_fp("ABBR_VAR14 (LAT_ABBR)", mk_dot_fol("VAR"), dot_fn),
    ]
    print(f"{'System':<25} {'c/w':>5} {'H3':>5} {'b/w':>6} {'inMI':>6} {'E->P':>6} {'P->E':>5} {'asym':>5} {'Hpx%':>5} {'TTR1k':>6} {'K4d':>6}")
    print("-" * 92)
    for r in fps:
        print(
            f"{r['label']:<25} {r['c/w']:5.2f} {r['h3']:5.2f} {r['b/w']:6.2f} "
            f"{r['inMI']:6.1f} {r['ep']:6.1f} {r['pe']:5.1f} {r['asym']:5.1f}x "
            f"{r['hpx']:5.1f} {r['ttr']:6.3f} {r['k4d']:+6.2f}"
        )

    # -----------------------------------------------------------------------
    # PART 1B: 100%-RT Calibrated Blind Deciphering for `LAT_ABBR`
    # -----------------------------------------------------------------------
    print("\n--- PART 1B: 100%-RT CALIBRATION & BLIND DECIPHERING FOR `LAT_ABBR` UNDER probes.score ---")
    p1_specs = [
        ("HEAD17", _perm_bits(17)),
        ("DIGRAM_HT", 2 * _perm_bits(17)),
        ("CHUNK17_STREAM", _perm_bits(17)),
        ("CHUNK17_WORDS", _perm_bits(17)),
        ("3SLOT_DIRECT", 3 * _perm_bits(17)),
    ]

    print("  [Calibration Plants — 100% RT Abbreviated Latin]")
    print(f"  {'Kind':<16} {'KeyAcc':<12} {'EV_Base':>7} {'EV_Null':>7} {'EV_MDL':>7} {'dNull':>7} {'67_MDL':>7}")
    for kind, pbits in p1_specs:
        pl_fol, tperms = build_plant_part1(zl_fol, kind, abbr_pl_s, abbr_pl_w, seed=1151 + len(kind))
        pl_cl = {fn: pl_fol[fn] for fn in sorted(clean_names) if fn in pl_fol}
        on, _ = harness.odd_even_split(pl_fol)
        tl = _folio_lines(pl_fol, [f for f in on if f not in clean_names])

        if kind == "HEAD17":
            fp, _ = solve_seq_1perm([[split_ht17(w)[0] for w in ln] for ln in tl], lm_abbr, seed=11)
            fperms = [fp]; use_lm = lm_abbr
        elif kind == "DIGRAM_HT":
            fperms, _ = solve_kslot([[split_ht17(w) for w in ln] for ln in tl], 2, lm_abbr, seed=12)
            use_lm = lm_abbr
        elif kind == "3SLOT_DIRECT":
            fperms, _ = solve_kslot([[split_3slot(w) for w in ln] for ln in tl], 3, lm_abbr, seed=13)
            use_lm = lm_abbr
        elif kind == "CHUNK17_STREAM":
            fp, _ = solve_seq_1perm([[c for w in ln for c in tok17(w)] for ln in tl], lm_abbr, seed=14)
            fperms = [fp]; use_lm = lm_abbr
        else:
            fp, _ = solve_chunk_words(tl, wlm_abbr, seed=15)
            fperms = [fp]; use_lm = wlm_abbr

        sb = probes.score(probes.BaselineRulerModel(), by_folio=pl_fol, clean_pages=pl_cl)
        sn = probes.score(UnifiedSlotModel(kind, None, use_null=True), by_folio=pl_fol, clean_pages=pl_cl)
        sm = probes.score(UnifiedSlotModel(kind, use_lm, perms=fperms, param_bits=pbits), by_folio=pl_fol, clean_pages=pl_cl)
        acc_s = "/".join(str(_perm_acc(f, t)) for f, t in zip(fperms, tperms))
        print(
            f"  {kind:<16} {acc_s:<12} {sb['even_mdl']:7.3f} {sn['even_mdl']:7.3f} "
            f"{sm['even_mdl']:7.3f} {sm['even_mdl'] - sn['even_mdl']:+7.3f} {sm['clean']['mdl']:7.3f}"
        )

    print("\n  [Real Currier B (`ZL` + `IT` + 67 Clean Lines) vs `LAT_ABBR`]")
    print(f"  {'Rd':<3} {'Kind':<16} {'EV_Base':>7} {'EV_Null':>7} {'EV_MDL':>7} {'dNull':>7} {'67_MDL':>7} {'67_dN':>7}")
    for rd, fol in (("ZL", zl_fol), ("IT", it_fol)):
        on, _ = harness.odd_even_split(fol)
        tl = _folio_lines(fol, [f for f in on if f not in clean_names])
        sb = probes.score(probes.BaselineRulerModel(), reading=rd.lower())
        for kind, pbits in p1_specs:
            if kind == "HEAD17":
                fp, _ = solve_seq_1perm([[split_ht17(w)[0] for w in ln] for ln in tl], lm_abbr, seed=21)
                fperms = [fp]; use_lm = lm_abbr
            elif kind == "DIGRAM_HT":
                fperms, _ = solve_kslot([[split_ht17(w) for w in ln] for ln in tl], 2, lm_abbr, seed=22)
                use_lm = lm_abbr
            elif kind == "3SLOT_DIRECT":
                fperms, _ = solve_kslot([[split_3slot(w) for w in ln] for ln in tl], 3, lm_abbr, seed=23)
                use_lm = lm_abbr
            elif kind == "CHUNK17_STREAM":
                fp, _ = solve_seq_1perm([[c for w in ln for c in tok17(w)] for ln in tl], lm_abbr, seed=24)
                fperms = [fp]; use_lm = lm_abbr
            else:
                fp, _ = solve_chunk_words(tl, wlm_abbr, seed=25)
                fperms = [fp]; use_lm = wlm_abbr

            sn = probes.score(UnifiedSlotModel(kind, None, use_null=True), reading=rd.lower())
            sm = probes.score(UnifiedSlotModel(kind, use_lm, perms=fperms, param_bits=pbits), reading=rd.lower())
            print(
                f"  {rd:<3} {kind:<16} {sb['even_mdl']:7.3f} {sn['even_mdl']:7.3f} "
                f"{sm['even_mdl']:7.3f} {sm['even_mdl'] - sn['even_mdl']:+7.3f} "
                f"{sm['clean']['mdl']:7.3f} {sm['clean']['mdl'] - sn['clean']['mdl']:+7.3f}"
            )

    # -----------------------------------------------------------------------
    # PART 2: 2-State `TOGGLE` Wheel Automata (`TOGGLE_2PERM` & `TOGGLE_DIR`)
    # -----------------------------------------------------------------------
    print("\n" + "=" * 92)
    print("PART 2: 2-STATE `TOGGLE` WHEEL AUTOMATA (`TOGGLE_2PERM` & `TOGGLE_DIR`)")
    print("=" * 92)
    pb_2p = 2 * _perm_bits(17) + math.log2(len(TRIGGERS))
    pb_dir = _perm_bits(17) + math.log2(len(TRIGGERS) * 8 + 1)

    def make_toggle_seqs(paras_list: list[list[list[str]]], trig_name: str, is_chunk: bool, para_carry: bool):
        tfn = TRIGGERS[trig_name]
        seqs = []
        for par in paras_list:
            st = 0
            for ln in par:
                if not para_carry:
                    st = 0
                seq = []
                for w in ln:
                    if is_chunk:
                        for c in tok17(w):
                            seq.append((st, c))
                    else:
                        seq.append((st, split_ht17(w)[0]))
                    if tfn(w):
                        st ^= 1
                seqs.append(seq)
        return seqs

    # 2.1 Calibration Plants for TOGGLE_2PERM_H and TOGGLE_DIR
    print("  [Calibration Plants — 100% RT Latin `TOGGLE` Automata]")
    pl_2p, tp_2p = build_plant_toggle(zl_fol, "TOGGLE_2PERM_H", exp_pl_s, trig_name="end_y", seed=811)
    pl_2p_cl = {fn: pl_2p[fn] for fn in sorted(clean_names) if fn in pl_2p}
    on_p, _ = harness.odd_even_split(pl_2p)
    tr_paras_p = [par for fn in on_p if fn not in clean_names for par in pl_2p[fn]]
    # Blind search over ALL 6 triggers!
    best_t2 = ("", [], [], 1e9)
    for tnm in TRIGGERS:
        p0, p1, htr = solve_toggle_2perm(make_toggle_seqs(tr_paras_p, tnm, False, False), lm_exp, restarts=3, steps=600, seed=41)
        if htr < best_t2[3]:
            best_t2 = (tnm, p0, p1, htr)
    sb_p = probes.score(probes.BaselineRulerModel(), by_folio=pl_2p, clean_pages=pl_2p_cl)
    sn_p = probes.score(UnifiedSlotModel("TOGGLE_2PERM_H", None, use_null=True), by_folio=pl_2p, clean_pages=pl_2p_cl)
    sm_p = probes.score(
        UnifiedSlotModel("TOGGLE_2PERM_H", lm_exp, perms=[best_t2[1], best_t2[2]], trig_name=best_t2[0], param_bits=pb_2p),
        by_folio=pl_2p, clean_pages=pl_2p_cl,
    )
    a0, a1 = _perm_acc(best_t2[1], tp_2p[0]), _perm_acc(best_t2[2], tp_2p[1])
    print(
        f"  PLANT TOGGLE_2PERM_H (true=end_y) | found={best_t2[0]:<6} acc={a0}/{a1} | "
        f"EV_Base={sb_p['even_mdl']:.3f} EV_Null={sn_p['even_mdl']:.3f} EV_MDL={sm_p['even_mdl']:.3f} "
        f"(dNull={sm_p['even_mdl'] - sn_p['even_mdl']:+.3f}) | 67_MDL={sm_p['clean']['mdl']:.3f}"
    )

    pl_dir, tp_dir = build_plant_toggle(zl_fol, "TOGGLE_DIR", exp_pl_s, trig_name="has_sh", step=3, seed=812)
    pl_dir_cl = {fn: pl_dir[fn] for fn in sorted(clean_names) if fn in pl_dir}
    on_d, _ = harness.odd_even_split(pl_dir)
    tr_lines_d = _folio_lines(pl_dir, [f for f in on_d if f not in clean_names])
    ftnm, fstep, fperm, _ = solve_toggle_dir(tr_lines_d, lm_exp, seed=42)
    sb_d = probes.score(probes.BaselineRulerModel(), by_folio=pl_dir, clean_pages=pl_dir_cl)
    sn_d = probes.score(UnifiedSlotModel("TOGGLE_DIR", None, use_null=True), by_folio=pl_dir, clean_pages=pl_dir_cl)
    sm_d = probes.score(
        UnifiedSlotModel("TOGGLE_DIR", lm_exp, perms=[fperm], trig_name=ftnm, step=fstep, param_bits=pb_dir),
        by_folio=pl_dir, clean_pages=pl_dir_cl,
    )
    # Direction-toggle key is unique up to exact cyclic shift if pos starts at 0 (actually pos=0 anchors shift!)
    ad = _perm_acc(fperm, tp_dir[0])
    print(
        f"  PLANT TOGGLE_DIR (true=has_sh,s=3)| found={ftnm:<6} s={fstep} acc={ad}/17 | "
        f"EV_Base={sb_d['even_mdl']:.3f} EV_Null={sn_d['even_mdl']:.3f} EV_MDL={sm_d['even_mdl']:.3f} "
        f"(dNull={sm_d['even_mdl'] - sn_d['even_mdl']:+.3f}) | 67_MDL={sm_d['clean']['mdl']:.3f}"
    )

    # 2.2 Real Currier B (`ZL` + `IT`) for TOGGLE_2PERM (HEAD17 line/para, CHUNK17 line) & TOGGLE_DIR
    print("\n  [Real Currier B (`ZL` + `IT` + 67 Clean Lines) — `TOGGLE` Automata (`LAT` & `LAT_ABBR`)]")
    print(f"  {'Rd':<3} {'Mode':<18} {'Lang':<8} {'BestTrig':<11} {'EV_Null':>7} {'EV_MDL':>7} {'dNull':>7} {'67_MDL':>7} {'67_dN':>7}")
    for rd, fol in (("ZL", zl_fol), ("IT", it_fol)):
        on, _ = harness.odd_even_split(fol)
        tr_paras = [par for fn in on if fn not in clean_names for par in fol[fn]]
        tr_lines = [ln for par in tr_paras for ln in par]
        sn_h = probes.score(UnifiedSlotModel("TOGGLE_2PERM_H", None, use_null=True), reading=rd.lower())
        sn_c = probes.score(UnifiedSlotModel("TOGGLE_2PERM_C", None, use_null=True), reading=rd.lower())

        for lname, lm in (("LAT", lm_exp), ("LAT_ABBR", lm_abbr)):
            # TOGGLE_2PERM_H (line reset) & (para carry)
            for m_lbl, is_ch, pcarry, sn_ref in (
                ("TOG2P_HEAD_LINE", False, False, sn_h),
                ("TOG2P_HEAD_PARA", False, True, sn_h),
                ("TOG2P_CHUNK_LINE", True, False, sn_c),
            ):
                best = ("", [], [], 1e9)
                for tnm in TRIGGERS:
                    p0, p1, htr = solve_toggle_2perm(
                        make_toggle_seqs(tr_paras, tnm, is_ch, pcarry), lm, restarts=3, steps=600, seed=51
                    )
                    if htr < best[3]:
                        best = (tnm, p0, p1, htr)
                kind_m = "TOGGLE_2PERM_C" if is_ch else "TOGGLE_2PERM_H"
                sm = probes.score(
                    UnifiedSlotModel(kind_m, lm, perms=[best[1], best[2]], trig_name=best[0], para_carry=pcarry, param_bits=pb_2p),
                    reading=rd.lower(),
                )
                print(
                    f"  {rd:<3} {m_lbl:<18} {lname:<8} {best[0]:<11} {sn_ref['even_mdl']:7.3f} "
                    f"{sm['even_mdl']:7.3f} {sm['even_mdl'] - sn_ref['even_mdl']:+7.3f} "
                    f"{sm['clean']['mdl']:7.3f} {sm['clean']['mdl'] - sn_ref['clean']['mdl']:+7.3f}"
                )

            # TOGGLE_DIR
            ftnm, fstep, fperm, _ = solve_toggle_dir(tr_lines, lm, seed=52)
            sm = probes.score(
                UnifiedSlotModel("TOGGLE_DIR", lm, perms=[fperm], trig_name=ftnm, step=fstep, param_bits=pb_dir),
                reading=rd.lower(),
            )
            print(
                f"  {rd:<3} {'TOG_DIR_HEAD':<18} {lname:<8} {f'{ftnm}:s{fstep}':<11} {sn_h['even_mdl']:7.3f} "
                f"{sm['even_mdl']:7.3f} {sm['even_mdl'] - sn_h['even_mdl']:+7.3f} "
                f"{sm['clean']['mdl']:7.3f} {sm['clean']['mdl'] - sn_h['clean']['mdl']:+7.3f}"
            )

    # -----------------------------------------------------------------------
    # PART 3: Forensic Dissection of the Live `k/t` Wave
    # -----------------------------------------------------------------------
    part3_kt_wave_dissection()


if __name__ == "__main__":
    main()
