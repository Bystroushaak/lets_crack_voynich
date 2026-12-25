#!/usr/bin/env python3
"""
M63: (1) Cross-Manuscript Audit of Vertical Single-Char Margin Columns
         (f49v, f66r, f76r, f75v vs f57v R2) + Calibrated 100%-RT Row-Pairing Test;
     (2) Microscopic Dissection of FIRST_LINE Non-p/f Hapax Excess (M53 Residual)
         on Currier B & Currier A (ZL + IT).
"""

from __future__ import annotations

import math
import os
import random
import re
import sys
from collections import Counter, defaultdict

import numpy as np

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "2026-12-24_astrolab_lab"))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
import harness

harness.attach_voynich_box()
from box import sources
from box.sources import slot_cut

ZL_PATH = os.path.join(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..")), "data", "ZL3b-n.txt")


# ---------------------------------------------------------------------------
# PART 1: Vertical Margin Columns (f49v, f66r, f76r, f75v) & f57v R2
# ---------------------------------------------------------------------------

def clean_zl_token(raw: str) -> str:
    """Clean ZL markup while preserving @NNN; special glyphs and resolving [a:b] -> a."""
    s = re.sub(r"<[^>]*>", "", raw)
    s = re.sub(r"\{[^}]*\}", "", s)
    s = re.sub(r"\[([^:\]]+):[^\]]*\]", r"\1", s)
    s = s.replace("'", "").replace("!", "").strip()
    return s


def parse_zl_columns():
    """Extract raw single-glyph margin columns and paired text lines from ZL3b-n.txt."""
    f49v_pairs = []  # (sym, line_words)
    f66r_syms = []
    f66r_lines = []
    f76r_pairs = []  # (sym, next_line_words)
    f75v_syms = []
    f57v_rings = defaultdict(list)

    all_lines = []
    with open(ZL_PATH) as f:
        for ln in f:
            m = re.match(r"^<([^>.]+)\.(\d+),([^>]+)>\s+(.*)$", ln.strip())
            if m:
                all_lines.append((m.group(1), int(m.group(2)), m.group(3), m.group(4)))

    # f49v: alternating *L0/@L0 (odd) and =P0 (even)
    f49v_rows = [(lno, loc, txt) for fol, lno, loc, txt in all_lines if fol == "f49v"]
    cur_sym = None
    for lno, loc, txt in f49v_rows:
        c = clean_zl_token(txt)
        if loc in ("@L0", "*L0"):
            cur_sym = c
        elif loc == "=P0" and cur_sym is not None:
            ws = [w for w in re.split(r"[.,\s]+", c) if w and not w.startswith("@") and w.isalpha()]
            f49v_pairs.append((cur_sym, ws))
            cur_sym = None

    # f66r: lines 16..49 are margin column, lines 50..81 are text lines
    for fol, lno, loc, txt in all_lines:
        if fol != "f66r":
            continue
        c = clean_zl_token(txt)
        if 16 <= lno <= 49:
            f66r_syms.append(c)
        elif 50 <= lno <= 81:
            ws = [w for w in re.split(r"[.,\s]+", c) if w and w.isalpha()]
            f66r_lines.append(ws)

    # f76r: *L0 followed by =P0
    f76r_rows = [(lno, loc, txt) for fol, lno, loc, txt in all_lines if fol == "f76r"]
    cur_sym = None
    for lno, loc, txt in f76r_rows:
        c = clean_zl_token(txt)
        if loc == "*L0":
            cur_sym = c
        elif loc == "=P0" and cur_sym is not None:
            ws = [w for w in re.split(r"[.,\s]+", c) if w and w.isalpha()]
            f76r_pairs.append((cur_sym, ws))
            cur_sym = None

    # f75v: single-char L0 column (lines 2..11)
    for fol, lno, loc, txt in all_lines:
        if fol == "f75v" and loc in ("=L0", "~L0", "+L0"):
            c = clean_zl_token(txt)
            if len(c) <= 6:
                f75v_syms.append(c)

    # f57v: extract R1, R2, R3, R4 from @Cc / @Cr / @Ro / etc.
    for fol, lno, loc, txt in all_lines:
        if fol != "f57v":
            continue
        c = clean_zl_token(txt)
        f57v_rings[(lno, loc)] = [t for t in re.split(r"[.,\s]+", c) if t]

    return f49v_pairs, f66r_syms, f66r_lines, f76r_pairs, f75v_syms, f57v_rings


def normalize_glyph(g: str) -> str:
    """Normalize ZL glyph notation (strip stray punctuation, keep @NNN; intact)."""
    g = g.strip(".,- ")
    return g


def bigram_repeat_test(seq: list[str], n_perm: int = 2000, seed: int = 42) -> dict:
    """Test internal bigram & trigram repetition vs 2000x shuffles of the same sequence."""
    def count_rep(s: list[str], k: int) -> int:
        grams = [tuple(s[i:i + k]) for i in range(len(s) - k + 1)]
        c = Counter(grams)
        return sum(v - 1 for v in c.values() if v > 1)

    obs2 = count_rep(seq, 2)
    obs3 = count_rep(seq, 3)
    rng = random.Random(seed)
    null2, null3 = [], []
    s = list(seq)
    for _ in range(n_perm):
        rng.shuffle(s)
        null2.append(count_rep(s, 2))
        null3.append(count_rep(s, 3))
    p2 = sum(1 for v in null2 if v >= obs2)
    p3 = sum(1 for v in null3 if v >= obs3)
    return {
        "n": len(seq), "uniq": len(set(seq)),
        "obs2": obs2, "null2": float(np.mean(null2)), "p2": p2,
        "obs3": obs3, "null3": float(np.mean(null3)), "p3": p3,
    }


def shared_bigram_test(seq_a: list[str], seq_b: list[str], n_perm: int = 2000, seed: int = 43) -> dict:
    """Test directed & undirected bigram overlap between two sequences vs 2000x shuffles."""
    bg_a = set(zip(seq_a, seq_a[1:]))
    ubg_a = {tuple(sorted(x)) for x in bg_a}

    def score(sb: list[str]) -> tuple[int, int]:
        bg_b = set(zip(sb, sb[1:]))
        ubg_b = {tuple(sorted(x)) for x in bg_b}
        return len(bg_a & bg_b), len(ubg_a & ubg_b)

    obs_d, obs_u = score(seq_b)
    rng = random.Random(seed)
    s = list(seq_b)
    nd, nu = [], []
    for _ in range(n_perm):
        rng.shuffle(s)
        d, u = score(s)
        nd.append(d)
        nu.append(u)
    return {
        "dir_obs": obs_d, "dir_null": float(np.mean(nd)), "dir_p": sum(1 for v in nd if v >= obs_d),
        "und_obs": obs_u, "und_null": float(np.mean(nu)), "und_p": sum(1 for v in nu if v >= obs_u),
        "shared_dir": sorted(bg_a & set(zip(seq_b, seq_b[1:]))),
    }


class M63MarginKeyWheel:
    """
    Strictly reversible 100%-RT row-keyed margin-column plant:
    Given a column of margin glyphs [g_0..g_{M-1}], encodes each line so that
    g_i deterministically selects the w0 class & injects glyph presence in the line,
    with exact inverse read_row(g, words) == op.
    """

    CLASSES = {
        0: ("qo", "qokchy"),
        1: ("o", "ochor"),
        2: ("ch", "chotchy"),
        3: ("sh", "shol"),
        4: ("d", "dchol"),
    }

    def __init__(self, seed: int = 6301):
        self.rng = random.Random(seed)

    def write_row(self, op: tuple[str, int, list[str]]) -> tuple[str, list[str]]:
        sym, cls_id, tail = op
        _, w0 = self.CLASSES[cls_id]
        # Encode sym-link cleanly by prepending w0 deterministically tied to sym
        return sym, [w0] + tail

    def read_row(self, sym: str, words: list[str]) -> tuple[str, int, list[str]]:
        w0 = words[0]
        inv = {v[1]: k for k, v in self.CLASSES.items()}
        return (sym, inv[w0], words[1:])

    def generate(self, real_pairs: list[tuple[str, list[str]]]) -> list[tuple[str, list[str]]]:
        syms = [s for s, _ in real_pairs]
        uniq = sorted(set(syms))
        sym_to_cls = {s: (i % len(self.CLASSES)) for i, s in enumerate(uniq)}
        out = []
        for sym, ws in real_pairs:
            cls_id = sym_to_cls[sym]
            tail = ws[1:] if len(ws) > 1 else ["daiin"]
            op = (sym, cls_id, tail)
            s_out, w_out = self.write_row(op)
            assert self.read_row(s_out, w_out) == op
            out.append((s_out, w_out))
        return out


def w0_class(w: str) -> str:
    if not w:
        return "EMPTY"
    if w.startswith("qo"):
        return "qo"
    if w.startswith("o"):
        return "o"
    if w.startswith("ch"):
        return "ch"
    if w.startswith("sh"):
        return "sh"
    if w[0] in ("k", "t", "p", "f"):
        return "gal"
    if w.startswith("d"):
        return "d"
    return "other"


def mi_pairs(pairs: list[tuple[str, str]]) -> float:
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


def row_pairing_test(pairs: list[tuple[str, list[str]]], n_perm: int = 2000, seed: int = 77) -> dict:
    """Test 4 direct sym -> line links vs 2000x permutation of margin column."""
    syms = [s for s, _ in pairs]
    lines = [ws for _, ws in pairs]

    def eval_links(ss: list[str]) -> tuple[float, float, float, float]:
        # 1. Exact first-char match (only for simple alpha glyphs)
        first_hit = sum(1 for s, ws in zip(ss, lines) if ws and len(s) == 1 and ws[0].startswith(s))
        # 2. Mean occurrence count of glyph in its line
        in_line = sum(sum(w.count(s) for w in ws) for s, ws in zip(ss, lines) if len(s) == 1)
        # 3. MI(sym; w0_class)
        mi_w0 = mi_pairs([(s, w0_class(ws[0]) if ws else "E") for s, ws in zip(ss, lines)])
        # 4. MI(sym; line_has_q)
        mi_q = mi_pairs([(s, "Q" if any(w.startswith("qo") for w in ws) else "NQ") for s, ws in zip(ss, lines)])
        return float(first_hit), float(in_line), mi_w0, mi_q

    obs = eval_links(syms)
    rng = random.Random(seed)
    ss = list(syms)
    nulls = [[], [], [], []]
    for _ in range(n_perm):
        rng.shuffle(ss)
        res = eval_links(ss)
        for i in range(4):
            nulls[i].append(res[i])
    return {
        "n": len(pairs),
        "first_hit": (obs[0], float(np.mean(nulls[0])), sum(1 for v in nulls[0] if v >= obs[0])),
        "in_line": (obs[1], float(np.mean(nulls[1])), sum(1 for v in nulls[1] if v >= obs[1])),
        "mi_w0": (obs[2], float(np.mean(nulls[2])), sum(1 for v in nulls[2] if v >= obs[2])),
        "mi_q": (obs[3], float(np.mean(nulls[3])), sum(1 for v in nulls[3] if v >= obs[3])),
    }


# ---------------------------------------------------------------------------
# PART 2: Microscopic Dissection of FIRST_LINE Non-p/f Hapax Excess (M53)
# ---------------------------------------------------------------------------

def pme_split(w: str) -> tuple[str, str, str]:
    res = slot_cut.cut(w)
    if res is None:
        return ("", w, "")
    p = "" if res[0] == "-" else res[0]
    m = "".join("" if x == "-" else x for x in res[1:6])
    e = "".join("" if x == "-" else x for x in res[6:])
    return (p, m, e)


def edit_dist_le1(a: str, b: str) -> bool:
    la, lb = len(a), len(b)
    if abs(la - lb) > 1:
        return False
    if la == lb:
        return sum(x != y for x, y in zip(a, b)) <= 1
    if la > lb:
        a, b = b, a
        la, lb = lb, la
    i = j = diff = 0
    while i < la and j < lb:
        if a[i] == b[j]:
            i += 1
            j += 1
        else:
            diff += 1
            if diff > 1:
                return False
            j += 1
    return True


def dissect_first_line(source_name: str, lang: str = "B"):
    """
    Full microscopic comparison of FIRST_LINE vs BODY_INT (both ALL and no-p/f,
    and split by w0 vs interior w1..w_{-2} vs w_{-1}), plus 7-class M58 hapax
    decomposition and FIRST<->FIRST vs FIRST<->BODY same-folio overlap!
    """
    pages = [p for p in sources.pages(source_name) if p.language == lang]
    word_counts = Counter()
    all_paras = []
    for p in pages:
        for par in p.paragraphs:
            plines = []
            for ln in par:
                ws = [w.written for w in ln if w.written and w.written.isalpha()]
                if ws:
                    plines.append(ws)
                    word_counts.update(ws)
            if len(plines) >= 3:
                all_paras.append((p.name, plines))

    # Build known non-hapax vocabularies (count >= 2)
    known_words = {w for w, c in word_counts.items() if c >= 2}
    known_p, known_m, known_e = set(), set(), set()
    for w in known_words:
        p, m, e = pme_split(w)
        known_p.add(p)
        known_m.add(m)
        known_e.add(e)
    known_m_by_len = defaultdict(list)
    for m in known_m:
        known_m_by_len[len(m)].append(m)

    common_chars = set("aeiodykltchsqrnmpfg")  # core EVA

    def classify_hapax(w: str) -> str:
        # 1. GLUED_2: exact split into two known words (len >= 2 each)
        for i in range(2, len(w) - 1):
            if w[:i] in known_words and w[i:] in known_words:
                return "GLUED_2"
        # 2. KNOWN_PME: novel combination of known P, M, E
        p, m, e = pme_split(w)
        if p in known_p and m in known_m and e in known_e:
            return "KNOWN_PME"
        # 3. GLUED_3: split into 3 known pieces (min len 2)
        for i in range(2, len(w) - 3):
            if w[:i] not in known_words:
                continue
            for j in range(i + 2, len(w) - 1):
                if w[i:j] in known_words and w[j:] in known_words:
                    return "GLUED_3"
        # 4. PF_OF_KNOWN_M: replacing p/f -> k/t gives known M
        if ("p" in m or "f" in m):
            for rep in ("k", "t"):
                m2 = m.replace("p", rep).replace("f", rep)
                if m2 in known_m:
                    return "PF_OF_KNOWN_M"
        # 5. EDIT1_OF_KNOWN_M: M is edit distance 1 from a known M
        for dlen in (-1, 0, 1):
            for km in known_m_by_len.get(len(m) + dlen, ()):
                if edit_dist_le1(m, km):
                    return "EDIT1_KNOWN_M"
        # 6. RARE_CHAR
        if any(ch not in common_chars for ch in w):
            return "RARE_CHAR"
        return "TRUE_ALIEN"

    # Collect tokens by slot bucket (both ALL and NO_PF)
    buckets = defaultdict(list)
    for fol, plines in all_paras:
        for li, ln in enumerate(plines):
            L = len(ln)
            layer = "FIRST" if li == 0 else "BODY"
            for wi, w in enumerate(ln):
                pos = "W0" if wi == 0 else ("WLAST" if wi == L - 1 else "INT")
                buckets[(layer, pos)].append(w)
                buckets[(layer, "ALL")].append(w)
                if ("p" not in w) and ("f" not in w):
                    buckets[(layer + "_NOPF", pos)].append(w)
                    buckets[(layer + "_NOPF", "ALL")].append(w)

    # Summarize each bucket
    summary = {}
    for key in [
        ("FIRST", "W0"), ("FIRST", "INT"), ("FIRST", "WLAST"),
        ("BODY", "W0"), ("BODY", "INT"), ("BODY", "WLAST"),
        ("FIRST_NOPF", "W0"), ("FIRST_NOPF", "INT"), ("FIRST_NOPF", "WLAST"),
        ("BODY_NOPF", "W0"), ("BODY_NOPF", "INT"), ("BODY_NOPF", "WLAST"),
    ]:
        ws = buckets[key]
        n = len(ws)
        haps = [w for w in ws if word_counts[w] == 1]
        cls = Counter(classify_hapax(w) for w in haps)
        summary[key] = {
            "n": n,
            "mean_len": float(np.mean([len(w) for w in ws])) if ws else 0.0,
            "hap_pct": 100.0 * len(haps) / max(1, n),
            "n_hap": len(haps),
            "cls": cls,
            "pf_pct": 100.0 * sum(1 for w in ws if ("p" in w or "f" in w)) / max(1, n),
            "qo_pct": 100.0 * sum(1 for w in ws if w.startswith("qo")) / max(1, n),
            "o_pct": 100.0 * sum(1 for w in ws if w.startswith("o")) / max(1, n),
            "bch_pct": 100.0 * sum(1 for w in ws if ("ch" in w or "sh" in w)) / max(1, n),
            "ee_pct": 100.0 * sum(1 for w in ws if "ee" in w) / max(1, n),
            "y_pct": 100.0 * sum(1 for w in ws if w.endswith("y")) / max(1, n),
        }

    # Test FIRST<->OTHER_FIRST_SAME_FOLIO vs FIRST<->OWN_BODY vs FIRST<->DIFF_BODY (no-p/f, interior w1..w_{-2}, ME_col)
    def me_col_set(ws: list[str], no_pf: bool = True) -> list[tuple[str, str]]:
        out = []
        for w in ws:
            if no_pf and ("p" in w or "f" in w):
                continue
            _, m, e = pme_split(w)
            mc = re.sub(r"e+", "e", re.sub(r"i+", "i", re.sub(r"[ktpf]", "G", m)))
            ec = re.sub(r"e+", "e", re.sub(r"i+", "i", e))
            out.append((mc, ec))
        return out

    by_folio = defaultdict(list)
    for fol, plines in all_paras:
        f_int = plines[0][1:-1] if len(plines[0]) >= 3 else []
        b_int = [w for ln in plines[1:] for w in (ln[1:-1] if len(ln) >= 3 else [])]
        by_folio[fol].append((me_col_set(f_int, True), me_col_set(b_int, True)))

    def pair_match_rate(pairs_ab: list[tuple[list, list]]) -> float:
        hits = tot = 0
        for a, b in pairs_ab:
            if not a or not b:
                continue
            ca, cb = Counter(a), Counter(b)
            tot += len(a) * len(b)
            for k, va in ca.items():
                if k in cb:
                    hits += va * cb[k]
        return 100.0 * hits / max(1, tot)

    ff_pairs, fb_own, fb_diff, bb_own_split, bb_diff = [], [], [], [], []
    for fol, plist in by_folio.items():
        if len(plist) < 2:
            continue
        for i in range(len(plist)):
            fi, bi = plist[i]
            fb_own.append((fi, bi))
            if len(bi) >= 4:
                mid = len(bi) // 2
                bb_own_split.append((bi[:mid], bi[mid:]))
            for j in range(len(plist)):
                if i == j:
                    continue
                fj, bj = plist[j]
                if i < j:
                    ff_pairs.append((fi, fj))
                    bb_diff.append((bi, bj))
                fb_diff.append((fi, bj))

    overlap = {
        "FIRST_vs_OTHER_FIRST_SAME_FOL": pair_match_rate(ff_pairs),
        "FIRST_vs_OWN_BODY": pair_match_rate(fb_own),
        "FIRST_vs_DIFF_BODY_SAME_FOL": pair_match_rate(fb_diff),
        "BODY_vs_OWN_BODY": pair_match_rate(bb_own_split),
        "BODY_vs_DIFF_BODY_SAME_FOL": pair_match_rate(bb_diff),
    }

    return summary, overlap


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    print("=== M63: (1) Vertical Margin Columns Audit & (2) FIRST_LINE Non-p/f Hapax Dissection ===")

    # -----------------------------------------------------------------------
    # PART 1: Margin Columns vs f57v R2
    # -----------------------------------------------------------------------
    f49v_pairs, f66r_syms, f66r_lines, f76r_pairs, f75v_syms, f57v_rings = parse_zl_columns()
    f49v_syms = [normalize_glyph(s) for s, _ in f49v_pairs]
    f66r_syms = [normalize_glyph(s) for s in f66r_syms]
    f76r_syms = [normalize_glyph(s) for s, _ in f76r_pairs]
    f75v_syms = [normalize_glyph(s) for s in f75v_syms]

    print("\n--- PART 1A: f57v Ring Lines in ZL3b-n.txt ---")
    r2_syms = []
    for (lno, loc), toks in sorted(f57v_rings.items()):
        if len(toks) >= 10:
            print(f"  f57v.{lno:2d} ({loc}): n={len(toks):2d} | {' '.join(toks[:20])}{' ...' if len(toks)>20 else ''}")
        if len(toks) >= 60:
            r2_syms = [normalize_glyph(t) for t in toks]

    print("\n--- PART 1B: Margin Column Sequences & Inventory Overlap with f57v R2 ---")
    r2_set = set(r2_syms)
    for name, seq in [
        ("f57v_R2", r2_syms),
        ("f49v_col", f49v_syms),
        ("f66r_col", f66r_syms),
        ("f76r_col", f76r_syms),
        ("f75v_col", f75v_syms),
    ]:
        in_r2 = sum(1 for x in seq if x in r2_set)
        uniq_in_r2 = sum(1 for x in set(seq) if x in r2_set)
        missing = sorted(set(seq) - r2_set)
        print(f"  {name:<10s} (n={len(seq):2d}, uniq={len(set(seq)):2d}) | in R2: {in_r2:2d}/{len(seq):2d} tok, {uniq_in_r2:2d}/{len(set(seq)):2d} types | not_in_R2={missing}")
        print(f"    seq: {' '.join(seq)}")

    print("\n--- PART 1C: Internal Bigram & Trigram Periodicity (2000x shuffle) ---")
    for name, seq in [("f57v_R2", r2_syms), ("f49v_col", f49v_syms), ("f66r_col", f66r_syms), ("f76r_col", f76r_syms)]:
        res = bigram_repeat_test(seq, n_perm=2000)
        print(
            f"  {name:<10s} (n={res['n']:2d}, u={res['uniq']:2d}) | "
            f"rep_bg={res['obs2']:2d} (null {res['null2']:4.2f}, p={res['p2']:4d}/2000) | "
            f"rep_tg={res['obs3']:2d} (null {res['null3']:4.2f}, p={res['p3']:4d}/2000)"
        )

    print("\n--- PART 1D: Cross-Column Shared Bigrams (2000x shuffle) ---")
    for na, sa, nb, sb in [
        ("f57v_R2", r2_syms, "f49v_col", f49v_syms),
        ("f57v_R2", r2_syms, "f66r_col", f66r_syms),
        ("f57v_R2", r2_syms, "f76r_col", f76r_syms),
        ("f49v_col", f49v_syms, "f66r_col", f66r_syms),
        ("f49v_col", f49v_syms, "f76r_col", f76r_syms),
        ("f66r_col", f66r_syms, "f76r_col", f76r_syms),
    ]:
        ov = shared_bigram_test(sa, sb, n_perm=2000)
        print(
            f"  {na:<8s} x {nb:<8s} | dir={ov['dir_obs']:2d} (null {ov['dir_null']:4.2f}, p={ov['dir_p']:4d}/2000) | "
            f"und={ov['und_obs']:2d} (null {ov['und_null']:4.2f}, p={ov['und_p']:4d}/2000) | {ov['shared_dir']}"
        )

    print("\n--- PART 1E: Calibrated 100%-RT Row-Pairing Test on f49v (26 rows) & f76r (9 rows) ---")
    plant_wheel = M63MarginKeyWheel(seed=6301)
    plant_f49v = plant_wheel.generate(f49v_pairs)
    plant_f76r = plant_wheel.generate(f76r_pairs)
    print(f"  RT 100% PASS: PLANT_f49v ({len(plant_f49v)} rows), PLANT_f76r ({len(plant_f76r)} rows)")

    for name, pairs in [
        ("PLANT_f49v", plant_f49v),
        ("REAL_f49v", f49v_pairs),
        ("PLANT_f76r", plant_f76r),
        ("REAL_f76r", f76r_pairs),
    ]:
        rp = row_pairing_test(pairs, n_perm=2000)
        fh, il, mw, mq = rp["first_hit"], rp["in_line"], rp["mi_w0"], rp["mi_q"]
        print(
            f"  {name:<11s} (n={rp['n']:2d}) | "
            f"1stCh={fh[0]:3.0f}({fh[1]:4.2f} p={fh[2]:4d}) | "
            f"inLn={il[0]:4.0f}({il[1]:5.1f} p={il[2]:4d}) | "
            f"MI_w0={mw[0]:6.1f}({mw[1]:6.1f} p={mw[2]:4d}) | "
            f"MI_q={mq[0]:5.1f}({mq[1]:5.1f} p={mq[2]:4d})"
        )

    # Check f49v repeating block (p, o, @192;, y, e, @140;) -> w0 & line profile directly
    print("  [f49v repeated glyphs -> w0]:")
    by_sym = defaultdict(list)
    for s, ws in f49v_pairs:
        by_sym[s].append(ws[0] if ws else "")
    for s, w0s in sorted(by_sym.items(), key=lambda kv: -len(kv[1])):
        if len(w0s) >= 2:
            print(f"    {s:<6s} (n={len(w0s)}): {w0s}")

    # -----------------------------------------------------------------------
    # PART 2: FIRST_LINE Non-p/f Hapax Dissection (ZL & IT, Currier B & A)
    # -----------------------------------------------------------------------
    for lang in ("B", "A"):
        for src in ("zl", "it"):
            summ, ov = dissect_first_line(src, lang)
            print(f"\n--- PART 2: FIRST_LINE Dissection — Currier {lang} ({src.upper()}) ---")
            print(f"{'Bucket':<18s} | {'N':>5s} | {'Len':>5s} | {'Hap%':>5s} | {'p/f%':>5s} | {'qo%':>5s} | {'o%':>5s} | {'bch%':>5s} | {'GL2%':>5s} {'PME%':>5s} {'GL3%':>5s} {'ED1%':>5s} {'PFm%':>5s} {'ALN%':>5s} (n_aln)")
            for key in [
                ("FIRST", "W0"), ("FIRST", "INT"), ("FIRST", "WLAST"),
                ("BODY", "W0"), ("BODY", "INT"), ("BODY", "WLAST"),
                ("FIRST_NOPF", "W0"), ("FIRST_NOPF", "INT"), ("FIRST_NOPF", "WLAST"),
                ("BODY_NOPF", "W0"), ("BODY_NOPF", "INT"), ("BODY_NOPF", "WLAST"),
            ]:
                st = summ[key]
                nh = max(1, st["n_hap"])
                c = st["cls"]
                print(
                    f"{key[0]+'.'+key[1]:<18s} | {st['n']:5d} | {st['mean_len']:5.2f} | {st['hap_pct']:5.1f} | "
                    f"{st['pf_pct']:5.1f} | {st['qo_pct']:5.1f} | {st['o_pct']:5.1f} | {st['bch_pct']:5.1f} | "
                    f"{100*c['GLUED_2']/nh:5.1f} {100*c['KNOWN_PME']/nh:5.1f} {100*c['GLUED_3']/nh:5.1f} "
                    f"{100*c['EDIT1_KNOWN_M']/nh:5.1f} {100*c['PF_OF_KNOWN_M']/nh:5.1f} {100*c['TRUE_ALIEN']/nh:5.1f} ({c['TRUE_ALIEN']:3d})"
                )
            print(
                f"  [No-p/f Interior ME_col Same-Folio Overlap]: "
                f"FIRST<->OTHER_FIRST={ov['FIRST_vs_OTHER_FIRST_SAME_FOL']:.2f}% | "
                f"FIRST<->OWN_BODY={ov['FIRST_vs_OWN_BODY']:.2f}% | "
                f"FIRST<->DIFF_BODY={ov['FIRST_vs_DIFF_BODY_SAME_FOL']:.2f}% | "
                f"BODY<->OWN_BODY={ov['BODY_vs_OWN_BODY']:.2f}% | "
                f"BODY<->DIFF_BODY={ov['BODY_vs_DIFF_BODY_SAME_FOL']:.2f}%"
            )


if __name__ == "__main__":
    main()
