#!/usr/bin/env python3
"""Next-Hypothesis Battery (100% local, CPU-only, MIT-clean, deterministic):

1. Stratified Real Voynich 5-Part Fingerprints (ZL3b-n & IT2a-n):
   Currier B vs A, Hands H1/H2/H3, and B sections (Herbal-B, Bio/Q13, Stars/Q20).
2. Constructive Hypothesis Tournament (10 zero-Voynich-word-bigram candidates):
   - Real medieval genre-matched texts (Egerton 747 Latin herbal, Platearius medical
     recipes, Crescenzi 14th-c. Italian herbal)
   - Disguised Egerton 747 (Voynich-shaped cipher + e/i drift + 15% gluing)
   - Abbreviated / vowel-stripped Egerton 747 (abjad 2-to-1 skeleton)
   - Kummervold (arXiv:2612.17262) 11-class planar walk (i.i.d. words per folio)
   - Cardan grille 36-cell (3 rotations/folio, zero syntax)
   - Cardan grille + ultra-local W=3 copy-and-mutate
   - 32-class coarse morphological Markov + folio clustering + W=3 echo
   - Folio-shuffled Voynich + 15% random space gluing (negative control)
3. Strict lag=1 vs lag=2 vs lag=3-4 decomposition (edit<=1 zeroed, within-folio null)
   + 1-edit echo operation taxonomy (minim drift vs gallows swap vs ending vs prefix)
   at lag=1, lag=2, and lag=3-4 (plus top-12 concrete pairs on ZL_B).
"""
from __future__ import annotations

import hashlib
import json
import os
import platform
import random
import re
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

AUDIT = Path(__file__).resolve().parent
ROOT = AUDIT.parents[2]
LCV_DATA = AUDIT.parents[2]  # data/ when inside data/results/<dir>/
PERIOD_DIR = LCV_DATA / "period"

sys.path.insert(0, str(AUDIT))
import lag_separation_audit as ls  # noqa: E402  (MIT JF10R + fast Skip-PPMI)


def load_pages_with_meta(path: Path) -> list[dict]:
    """Load IVTFF prose pages retaining page ID, Currier lang, and Davis hand."""
    pages_meta: dict[str, dict[str, str]] = {}
    pages_map: dict[str, list[list[str]]] = defaultdict(list)
    order: list[str] = []
    with path.open("r", encoding="utf-8", errors="replace") as f:
        for raw_line in f:
            line = raw_line.rstrip("\r\n")
            if not line or line.startswith("#"):
                continue
            hm = ls.HEADER_RE.match(line)
            if hm:
                pages_meta[hm.group(1)] = dict(ls.META_KV_RE.findall(hm.group(2)))
                continue
            lm = ls.LOCUS_RE.match(line)
            if not lm:
                continue
            page, _, tag, body = lm.group(1), int(lm.group(2)), lm.group(3), lm.group(4)
            if "P" not in tag:
                continue
            stripped = ls.COMMENT_RE.sub("", body).replace("<%>", "").replace("<$>", "").replace("<~>", "")
            words: list[str] = []
            for seg in stripped.split("<->"):
                for part in re.split(r"([.,])", seg):
                    if part in (".", ","):
                        continue
                    w = ls.ALT_RE.sub(r"\1", ls.CURLY_RE.sub(r"\1", part)).replace("'", "").strip()
                    if w and "?" not in w and "@" not in w and "<" not in w and ">" not in w:
                        words.append(w)
            if not words:
                continue
            if page not in pages_map:
                order.append(page)
            pages_map[page].append(words)
    return [
        {
            "page": p,
            "lang": pages_meta.get(p, {}).get("L", "?"),
            "hand": pages_meta.get(p, {}).get("H", "?"),
            "lines": pages_map[p],
        }
        for p in order
    ]


def folio_num(fid: str) -> int:
    m = re.match(r"f(\d+)", fid)
    return int(m.group(1)) if m else 0


def load_period_pages(fname: str, max_words: int = 20000) -> list[dict]:
    txt = (PERIOD_DIR / fname).read_text(encoding="utf-8", errors="replace")
    txt = re.sub(r"<[^>]+>", " ", txt)
    words = [re.sub(r"[^a-z]", "", t.lower()) for t in txt.split()]
    words = [w for w in words if len(w) >= 1][:max_words]
    lines = [words[i : i + 9] for i in range(0, len(words), 9) if len(words[i : i + 9]) >= 2]
    return ls.chunk_lines_to_pages(lines, lines_per_page=32)


# ---------------------------------------------------------------------------
# Constructive generators (ZERO copied Voynich word bigrams)
# ---------------------------------------------------------------------------
def gen_latin_voynich_glue(pages: list[dict], glue_prob: float = 0.15, seed: int = 401) -> list[dict]:
    """Disguise real medieval Latin herbal via deterministic 1-to-1 Voynich-shaped glyph map
    + page-level e/i drift + 15% random space gluing.
    """
    rng = random.Random(seed)
    gmap = {
        "a": "o", "b": "p", "c": "ch", "d": "d", "e": "e", "f": "f", "g": "k",
        "h": "h", "i": "i", "j": "i", "k": "k", "l": "l", "m": "m", "n": "n",
        "o": "a", "p": "t", "q": "q", "r": "r", "s": "s", "t": "t", "u": "o",
        "v": "y", "w": "y", "x": "sh", "y": "y", "z": "r",
    }
    out = []
    for pg in pages:
        ee_rate = rng.uniform(0.0, 0.35)
        ii_rate = rng.uniform(0.0, 0.35)
        lns = []
        for ln in pg["lines"]:
            mapped = []
            for w in ln:
                mw = "".join(gmap.get(ch, ch) for ch in w)
                if ee_rate > 0 and "e" in mw and rng.random() < ee_rate:
                    mw = mw.replace("e", "ee", 1)
                if ii_rate > 0 and "i" in mw and rng.random() < ii_rate:
                    mw = mw.replace("i", "ii", 1)
                mapped.append(mw)
            glued = []
            i = 0
            while i < len(mapped):
                if i + 1 < len(mapped) and rng.random() < glue_prob:
                    glued.append(mapped[i] + mapped[i + 1])
                    i += 2
                else:
                    glued.append(mapped[i])
                    i += 1
            if len(glued) >= 2:
                lns.append(glued)
        if lns:
            out.append({"page": pg["page"], "lines": lns})
    return out


def gen_latin_abjad_2to1(pages: list[dict], seed: int = 402) -> list[dict]:
    """Strip vowels & collapse Latin consonants 2-to-1 into Voynich-like skeletons (preserves syntax)."""
    c2v = {
        "b": "p", "p": "p", "f": "f", "v": "f", "c": "k", "k": "k", "q": "q", "g": "k",
        "d": "t", "t": "t", "l": "l", "r": "r", "m": "m", "n": "n", "s": "s", "x": "s", "z": "s", "h": "h",
    }
    out = []
    for pg in pages:
        lns = []
        for ln in pg["lines"]:
            new_ln = []
            for w in ln:
                sk = "".join(c2v[ch] for ch in w if ch in c2v)
                if not sk:
                    sk = "o"
                # Add Voynich-like terminal vowel 'y' on word length >=3 for balanced peel behavior
                if len(sk) >= 3 and sk[-1] not in ("l", "r", "m", "n"):
                    sk += "y"
                new_ln.append(sk)
            lns.append(new_ln)
        out.append({"page": pg["page"], "lines": lns})
    return out


# Kummervold 11-class planar graph (arXiv:2612.17262 lines 653, 666)
K11_CLASS_EMIT = {
    "Q": ["qo", "q"],
    "S": ["sh", "s"],
    "O": ["o"],
    "A": ["a"],
    "K": ["k", "t", "p", "f"],
    "C": ["ch"],
    "E": ["e", "ee"],
    "D": ["d"],
    "Y": ["y"],
    "L": ["l", "r", "m"],
    "N": ["n", "in", "iin"],
}
K11_EDGES = {
    "Q": ["O", "K", "S"],
    "S": ["O", "E", "C", "K", "Y", "L"],
    "O": ["K", "C", "E", "A", "D", "L", "Y", "N"],
    "K": ["O", "E", "C", "D", "Y", "L"],
    "C": ["O", "A", "E", "K", "D", "Y"],  # includes upper-eyelid glides C->O, C->A, C<->Y
    "E": ["O", "A", "D", "K", "C", "Y", "L", "N"],  # includes E->O, E->A
    "A": ["L", "N", "D", "Y"],
    "D": ["Y", "E", "O", "A", "L"],
    "Y": [],
    "L": [],
    "N": [],
}


def word_to_k11(w: str) -> list[str]:
    gs = re.findall(r"c[ktpf]h|ch|sh|i+n|.", w)
    out = []
    for g in gs:
        if g in ("ckh", "cth", "cph", "cfh"):
            out.extend(["C", "K"])
        elif g == "ch":
            out.append("C")
        elif g in ("sh", "s"):
            out.append("S")
        elif g == "q":
            out.append("Q")
        elif g == "o":
            out.append("O")
        elif g == "a":
            out.append("A")
        elif g in ("k", "t", "p", "f"):
            out.append("K")
        elif g == "e":
            out.append("E")
        elif g == "d":
            out.append("D")
        elif g == "y":
            out.append("Y")
        elif g in ("l", "r", "m"):
            out.append("L")
        elif g.endswith("n"):
            out.append("N")
    return out


def gen_kummervold_11class_walk(even_lines: list[list[str]], page_lens: list[list[int]], seed: int = 403) -> list[dict]:
    """Generate folio-clustered i.i.d. words strictly by walking Kummervold's 11-class planar graph
    (transition probs fitted word-internally on ZL_B_even ONLY; ZERO inter-word bigrams).
    """
    rng = random.Random(seed)
    start_c: Counter[str] = Counter()
    trans_c: dict[str, Counter[str]] = defaultdict(Counter)
    emit_c: dict[str, Counter[str]] = defaultdict(Counter)
    for ln in even_lines:
        for w in ln:
            seq = word_to_k11(w)
            if not seq:
                continue
            if seq[0] not in ("Y", "L", "N"):
                start_c[seq[0]] += 1
            for a, b in zip(seq[:-1], seq[1:]):
                if b in K11_EDGES.get(a, []) or a == b:
                    trans_c[a][b] += 1
    p_start = ls._weighted_picker(start_c, rng)
    p_trans = {k: ls._weighted_picker(v, rng) for k, v in sorted(trans_c.items()) if v}
    pages = []
    for pi, pl in enumerate(page_lens):
        # Mild folio-level exit bias ({Y,L,N}) & e/o preference to mirror real page clustering
        exit_bias = rng.choice(["Y", "L", "N"])
        lns = []
        for L in pl:
            ln = []
            for _ in range(L):
                cur = p_start()
                tok = rng.choice(K11_CLASS_EMIT[cur])
                for step in range(5):
                    if cur in ("Y", "L", "N"):
                        break
                    nxt = p_trans[cur]() if cur in p_trans else exit_bias
                    if nxt in ("Y", "L", "N") and rng.random() < 0.45:
                        nxt = exit_bias
                    if nxt == "E" and step >= 3:
                        nxt = exit_bias
                    tok += rng.choice(K11_CLASS_EMIT[nxt])
                    cur = nxt
                if cur not in ("Y", "L", "N") and rng.random() < 0.6:
                    tok += rng.choice(K11_CLASS_EMIT[exit_bias])
                ln.append(tok)
            lns.append(ln)
        pages.append({"page": f"k11_{pi:03d}", "lines": lns})
    return pages


def _make_grille_word(rng: random.Random, cell_p, cell_c, cell_e) -> str:
    return rng.choice(cell_p) + rng.choice(cell_c) + rng.choice(cell_e)


def gen_cardan_grille_36(page_lens: list[list[int]], with_w3_copy: bool = False, seed: int = 404) -> list[dict]:
    """36-cell Rugg-style Cardan grille (3 rotations/folio for genuine page-level clustering,
    zero inter-word bigrams). Optional ultra-local W=3 copy-and-mutate overlay.
    """
    rng = random.Random(seed)
    prefs = ["qo", "o", "ch", "sh", "d", "s", "y", "ok", "ot", "ol", "or", ""]
    cores = ["ke", "kee", "te", "che", "she", "e", "ee", "a", "o", "k", "t", "ch", "sh", "d", "ckh", "cth", "l", "r"]
    ends = ["y", "dy", "ey", "edy", "aiin", "ain", "ol", "or", "al", "ar", "am", "n", "l", "r"]
    pages = []
    for pi, pl in enumerate(page_lens):
        # 3 distinct grille subsets per folio (authentic page clustering!)
        rot_p = [rng.sample(prefs, 4) for _ in range(3)]
        rot_c = [rng.sample(cores, 6) for _ in range(3)]
        rot_e = [rng.sample(ends, 4) for _ in range(3)]
        lns = []
        recent: list[str] = []
        for li, L in enumerate(pl):
            r = (li // 4) % 3
            ln = []
            for _ in range(L):
                if with_w3_copy and recent and rng.random() < 0.22:
                    src = recent[rng.randrange(max(0, len(recent) - 3), len(recent))]
                    w = ls._slot_mutate(src, rng) if rng.random() < 0.75 else src
                else:
                    w = _make_grille_word(rng, rot_p[r], rot_c[r], rot_e[r])
                ln.append(w)
                recent.append(w)
            lns.append(ln)
        pages.append({"page": f"cg{pi:03d}", "lines": lns})
    return pages


def gen_32cls_syntax_plus_w3(even_lines: list[list[str]], page_lens: list[list[int]], seed: int = 405) -> list[dict]:
    """32 coarse morphological classes (prefix-group x ending-group, NO word bigrams!)
    + mild folio vocabulary weighting + W=3 1-edit echo.
    """
    rng = random.Random(seed)

    def cls32(w: str) -> tuple[str, str]:
        fg = ls.first_char_group(w)
        lg = ls.last_char_group(w)
        return (fg, lg)

    start_c: Counter = Counter()
    trans_c: dict = defaultdict(Counter)
    emit_c: dict = defaultdict(Counter)
    top_classes = Counter()
    for ln in even_lines:
        for w in ln:
            top_classes[cls32(w)] += 1
    keep = {c for c, _ in sorted(top_classes.items(), key=lambda kv: (-kv[1], kv[0]))[:31]}

    def cid(w: str) -> str:
        c = cls32(w)
        return f"{c[0]}_{c[1]}" if c in keep else "OTHER"

    for ln in even_lines:
        start_c[cid(ln[0])] += 1
        for w in ln:
            emit_c[cid(w)][w] += 1
        for a, b in zip(ln[:-1], ln[1:]):
            trans_c[cid(a)][cid(b)] += 1
    p_start = ls._weighted_picker(start_c, rng)
    p_trans = {k: ls._weighted_picker(v, rng) for k, v in sorted(trans_c.items())}
    p_emit = {k: ls._weighted_picker(v, rng) for k, v in sorted(emit_c.items())}
    # Build 6 folio theme biases (multiplicative boost on subsets of words)
    all_w = sorted({w for ln in even_lines for w in ln})
    word_theme = {w: rng.randrange(6) for w in all_w}

    pages = []
    for pi, pl in enumerate(page_lens):
        theme = pi % 6
        lns = []
        recent: list[str] = []
        for L in pl:
            st = p_start()
            ln = []
            for _ in range(L):
                if recent and rng.random() < 0.14:
                    w = ls._slot_mutate(recent[rng.randrange(max(0, len(recent) - 3), len(recent))], rng)
                else:
                    # Rejection-lite: prefer words matching folio theme when available
                    w = p_emit[st]()
                    if word_theme.get(w, -1) != theme and rng.random() < 0.5:
                        w2 = p_emit[st]()
                        if word_theme.get(w2, -1) == theme:
                            w = w2
                ln.append(w)
                recent.append(w)
                st = p_trans.get(st, p_start)()
            lns.append(ln)
        pages.append({"page": f"m32_{pi:03d}", "lines": lns})
    return pages


def glue_pages(pages: list[dict], prob: float = 0.15, seed: int = 406) -> list[dict]:
    rng = random.Random(seed)
    out = []
    for pg in pages:
        lns = []
        for ln in pg["lines"]:
            gl = []
            i = 0
            while i < len(ln):
                if i + 1 < len(ln) and rng.random() < prob:
                    gl.append(ln[i] + ln[i + 1])
                    i += 2
                else:
                    gl.append(ln[i])
                    i += 1
            if len(gl) >= 2:
                lns.append(gl)
        if lns:
            out.append({"page": pg["page"], "lines": lns})
    return out


# ---------------------------------------------------------------------------
# 1-edit echo taxonomy (non-exact edit==1 pairs at lag 1, 2, 3-4)
# ---------------------------------------------------------------------------
def classify_edit1(a: str, b: str) -> str:
    la, lb = len(a), len(b)
    if la == lb:
        idx = next(i for i, (x, y) in enumerate(zip(a, b)) if x != y)
        cx, cy = a[idx], b[idx]
        if {cx, cy} in ({"k", "t"}, {"p", "f"}, {"k", "p"}, {"k", "f"}, {"t", "p"}, {"t", "f"}):
            return "gallows_swap"
        if {cx, cy} in ({"e", "i"}, {"e", "o"}, {"a", "o"}, {"c", "e"}):
            return "minim_or_vowel"
        if idx >= la - 2:
            return "ending_sub"
        if idx <= 1:
            return "prefix_sub"
        return "interior_sub"
    # Length diff == 1: find insertion/deletion position
    short, long_ = (a, b) if la < lb else (b, a)
    i = j = 0
    pos = len(short)
    while i < len(short) and j < len(long_):
        if short[i] == long_[j]:
            i += 1
            j += 1
        else:
            pos = j
            break
    ch = long_[pos]
    if ch in ("e", "i") and ((pos > 0 and long_[pos - 1] == ch) or (pos + 1 < len(long_) and long_[pos + 1] == ch)):
        return "minim_redup"
    if pos >= len(long_) - 2:
        return "ending_indel"
    if pos <= 1:
        return "prefix_indel"
    return "interior_indel"


def edit1_taxonomy(pages: list[dict]) -> dict:
    def scan(pgs: list[dict]) -> dict:
        out = {}
        for lbl, lags in (("lag1", (1,)), ("lag2", (2,)), ("lag3_4", (3, 4))):
            cats: Counter[str] = Counter()
            pair_cnt: Counter[tuple[str, str]] = Counter()
            tot_pairs = 0
            exact_cnt = 0
            for pg in pgs:
                for ln in pg["lines"]:
                    L = len(ln)
                    for d_lag in lags:
                        for i in range(L - d_lag):
                            a, b = ln[i], ln[i + d_lag]
                            tot_pairs += 1
                            if a == b:
                                exact_cnt += 1
                            elif ls.fast_edit_le1(a, b):
                                cats[classify_edit1(a, b)] += 1
                                pair_cnt[(a, b) if a <= b else (b, a)] += 1
            n_e1 = sum(cats.values())
            out[lbl] = {
                "tot_pairs": tot_pairs,
                "exact_pct": round(100.0 * exact_cnt / max(1, tot_pairs), 2),
                "edit1_nonexact_pct": round(100.0 * n_e1 / max(1, tot_pairs), 2),
                "categories": dict(sorted(cats.items(), key=lambda kv: (-kv[1], kv[0]))),
                "top12_pairs": [{"a": p[0], "b": p[1], "n": n} for p, n in pair_cnt.most_common(12)],
            }
        return out

    obs = scan(pages)
    # Within-folio shuffle baseline (average 3 draws)
    sh_rates = {k: [0.0, 0.0] for k in ("lag1", "lag2", "lag3_4")}
    for s in range(3):
        sc = scan(ls.shuffle_pages(pages, within_folio=True, seed=900 + s))
        for k in sh_rates:
            sh_rates[k][0] += sc[k]["exact_pct"] / 3.0
            sh_rates[k][1] += sc[k]["edit1_nonexact_pct"] / 3.0
    for k in sh_rates:
        obs[k]["folio_null_exact_pct"] = round(sh_rates[k][0], 2)
        obs[k]["folio_null_edit1_pct"] = round(sh_rates[k][1], 2)
        obs[k]["delta_exact_vs_folio_pp"] = round(obs[k]["exact_pct"] - sh_rates[k][0], 2)
        obs[k]["delta_edit1_vs_folio_pp"] = round(obs[k]["edit1_nonexact_pct"] - sh_rates[k][1], 2)
    return obs


def eval_profile(pages: list[dict], n_shuf: int = 200) -> dict:
    l1_4 = ((1, 0.35), (2, 0.30), (3, 0.20), (4, 0.15))
    l8_16 = ((8, 0.25), (10, 0.25), (12, 0.25), (16, 0.25))
    rg = ls.eval_lag_band(pages, l1_4, within_folio_null=False, strict_zero_edit=False, join_lines_within_folio=False, n_shuf=n_shuf, seed=174)
    rf = ls.eval_lag_band(pages, l1_4, within_folio_null=True, strict_zero_edit=False, join_lines_within_folio=False, n_shuf=n_shuf, seed=174)
    rne = ls.eval_lag_band(pages, l1_4, within_folio_null=True, strict_zero_edit=True, join_lines_within_folio=False, n_shuf=n_shuf, seed=174)
    rm = ls.eval_lag_band(pages, l8_16, within_folio_null=True, strict_zero_edit=False, join_lines_within_folio=True, n_shuf=n_shuf, seed=174)
    # Within-folio lag1 vs lag2 vs lag3-4 (strict edit<=1 zeroed)
    rl1 = ls.eval_lag_band(pages, ((1, 1.0),), within_folio_null=True, strict_zero_edit=True, join_lines_within_folio=False, n_shuf=n_shuf, seed=174)
    rl2 = ls.eval_lag_band(pages, ((2, 1.0),), within_folio_null=True, strict_zero_edit=True, join_lines_within_folio=False, n_shuf=n_shuf, seed=174)
    rl34 = ls.eval_lag_band(pages, ((3, 0.5), (4, 0.5)), within_folio_null=True, strict_zero_edit=True, join_lines_within_folio=False, n_shuf=n_shuf, seed=174)
    w8 = ls.window_repeat_rates(pages, 8, seed=77)
    # Compare against WITHIN-FOLIO shuffled W=8 echo (true excess beyond page clustering!)
    pf_sh = ls.shuffle_pages(pages, within_folio=True, seed=555)
    w8_fsh = ls.window_repeat_rates(pf_sh, 8, seed=77)
    return {
        "n_pages": len(pages),
        "n_tok": rg["n_tok"],
        "G_l1_4": rg,
        "F_l1_4": rf,
        "F_NoEd": rne,
        "F_l1_NoEd": rl1,
        "F_l2_NoEd": rl2,
        "F_l34_NoEd": rl34,
        "F_l8_16": rm,
        "win8": w8,
        "win8_folio_null_edit1_pct": w8_fsh["obs_edit1_pct"],
        "delta_delta_E1_8_pp": round(w8["obs_edit1_pct"] - w8_fsh["obs_edit1_pct"], 2),
        "page_drop_pct": round(100.0 * (1.0 - rf["excess_sv_mass"] / max(0.01, rg["excess_sv_mass"])), 1),
    }


def main() -> int:
    t0 = time.time()
    n_shuf = 200
    zl_all = load_pages_with_meta(LCV_DATA / "ZL3b-n.txt")
    it_all = load_pages_with_meta(LCV_DATA / "IT2a-n.txt")

    def filt(pgs, fn):
        return [{"page": p["page"], "lines": p["lines"]} for p in pgs if fn(p)]

    zl_b = filt(zl_all, lambda p: p["lang"] == "B")
    it_b = filt(it_all, lambda p: p["lang"] == "B")
    zl_a = filt(zl_all, lambda p: p["lang"] == "A")
    it_a = filt(it_all, lambda p: p["lang"] == "A")

    # Section splits on Currier B (ZL)
    zl_bio = filt(zl_all, lambda p: p["lang"] == "B" and 75 <= folio_num(p["page"]) <= 84)
    zl_stars = filt(zl_all, lambda p: p["lang"] == "B" and 103 <= folio_num(p["page"]) <= 116)
    zl_herb_b = filt(zl_all, lambda p: p["lang"] == "B" and not (75 <= folio_num(p["page"]) <= 84) and not (103 <= folio_num(p["page"]) <= 116))

    zl_b_ev = [pg for i, pg in enumerate(zl_b) if i % 2 == 0]
    zl_even_lines = [ln for pg in zl_b_ev for ln in pg["lines"]]
    page_lens = [[len(ln) for ln in pg["lines"]] for pg in zl_b]

    egerton = load_period_pages("latin_herbarium_egerton747.txt", 20000)
    platearius = load_period_pages("latin_platearius_practica.txt", 20000)
    crescenzi = load_period_pages("italianmed_crescenzi_libro_sesto_orti_erbe_volgarizzamento.txt", 20000)

    print(f"{'Name':<28} {'tok':>5} {'G:l1-4':>6} {'F:l1-4':>6} {'F:NoEd':>6} {'l1':>5} {'l2':>5} {'l3-4':>5} {'l8-16':>6} {'dE1':>6} {'ddE1':>6} {'drop%':>6}", flush=True)

    def run_group(items):
        out = {}
        for name, pgs in items:
            r = eval_profile(pgs, n_shuf=n_shuf)
            out[name] = r
            print(
                f"{name:<28} {r['n_tok']:5d} {r['G_l1_4']['excess_sv_mass']:6.2f} {r['F_l1_4']['excess_sv_mass']:6.2f} "
                f"{r['F_NoEd']['excess_sv_mass']:6.2f} {r['F_l1_NoEd']['excess_sv_mass']:5.2f} {r['F_l2_NoEd']['excess_sv_mass']:5.2f} "
                f"{r['F_l34_NoEd']['excess_sv_mass']:5.2f} {r['F_l8_16']['excess_sv_mass']:6.2f} "
                f"{r['win8']['delta_edit1_pp']:+6.2f} {r['delta_delta_E1_8_pp']:+6.2f} {r['page_drop_pct']:5.1f}%",
                flush=True,
            )
        return out

    print("\n=== 1. STRATIFIED REAL VOYNICH (A/B, Hands, B Sections) ===", flush=True)
    strat = run_group([
        ("ZL_B_full", zl_b),
        ("IT_B_full", it_b),
        ("ZL_A_full", zl_a),
        ("IT_A_full", it_a),
        ("ZL_H1_A", filt(zl_all, lambda p: p["hand"] == "1")),
        ("IT_H1_A", filt(it_all, lambda p: p["hand"] == "1")),
        ("ZL_H2_B", filt(zl_all, lambda p: p["hand"] == "2")),
        ("IT_H2_B", filt(it_all, lambda p: p["hand"] == "2")),
        ("ZL_H3_B", filt(zl_all, lambda p: p["hand"] == "3")),
        ("IT_H3_B", filt(it_all, lambda p: p["hand"] == "3")),
        ("ZL_B_Bio_Q13", zl_bio),
        ("ZL_B_Stars_Q20", zl_stars),
        ("ZL_B_Herbal", zl_herb_b),
    ])

    print("\n=== 2. CONSTRUCTIVE HYPOTHESIS TOURNAMENT (zero Voynich word bigrams) ===", flush=True)
    tour = run_group([
        ("LATIN_EGERTON747_HERBAL", egerton),
        ("LATIN_PLATEARIUS_MED", platearius),
        ("ITAL_CRESCENZI_HERBAL", crescenzi),
        ("CAND_EGERTON_VOY_GLUE15", gen_latin_voynich_glue(egerton, 0.15, 401)),
        ("CAND_EGERTON_ABJAD_2TO1", gen_latin_abjad_2to1(egerton, 402)),
        ("CAND_KUMMERVOLD_11CLS_WALK", gen_kummervold_11class_walk(zl_even_lines, page_lens, 403)),
        ("CAND_CARDAN_GRILLE_36", gen_cardan_grille_36(page_lens, False, 404)),
        ("CAND_GRILLE36_COPY_W3_M75", gen_cardan_grille_36(page_lens, True, 404)),
        ("CAND_32CLS_SYNTAX_W3_ECHO", gen_32cls_syntax_plus_w3(zl_even_lines, page_lens, 405)),
        ("CTRL_SHUF_ZL_B_GLUE15", glue_pages(ls.shuffle_pages(zl_b, within_folio=True, seed=2026), 0.15, 406)),
    ])

    print("\n=== 3. 1-EDIT ECHO TAXONOMY (lag 1, 2, 3-4 vs within-folio null) ===", flush=True)
    tax = {
        "ZL_B": edit1_taxonomy(zl_b),
        "IT_B": edit1_taxonomy(it_b),
        "ZL_A": edit1_taxonomy(zl_a),
        "IT_A": edit1_taxonomy(it_a),
        "LATIN_EGERTON747": edit1_taxonomy(egerton),
    }
    for tr in ("ZL_B", "IT_B", "ZL_A", "LATIN_EGERTON747"):
        l1 = tax[tr]["lag1"]
        l2 = tax[tr]["lag2"]
        print(f"  {tr:<18} lag1: ex={l1['delta_exact_vs_folio_pp']:+.2f}pp e1={l1['delta_edit1_vs_folio_pp']:+.2f}pp | lag2: ex={l2['delta_exact_vs_folio_pp']:+.2f}pp e1={l2['delta_edit1_vs_folio_pp']:+.2f}pp | cats1={l1['categories']}", flush=True)
    print("  ZL_B top12 lag1 edit=1 pairs:", tax["ZL_B"]["lag1"]["top12_pairs"], flush=True)
    print("  ZL_B top12 lag2 edit=1 pairs:", tax["ZL_B"]["lag2"]["top12_pairs"], flush=True)

    payload = {
        "stratified_voynich": strat,
        "hypothesis_tournament": tour,
        "edit1_taxonomy": tax,
    }
    num_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    out_obj = {
        "meta": {
            "python_hash_seed": os.environ.get("PYTHONHASHSEED", "random"),
            "python_version": sys.version.split()[0],
            "numpy_version": np.__version__,
            "platform": platform.platform(),
            "n_shuf": n_shuf,
            "runtime_s": round(time.time() - t0, 2),
            "numeric_sha256": num_sha,
        },
        **payload,
    }
    out_path = AUDIT / "next_hypothesis_out.json"
    out_path.write_text(json.dumps(out_obj, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"\nWROTE {out_path.name} runtime_s={out_obj['meta']['runtime_s']} numeric_sha256={num_sha[:16]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
