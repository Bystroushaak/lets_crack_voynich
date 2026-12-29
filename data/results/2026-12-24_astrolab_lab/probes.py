"""
Shared canonical probe helpers for astrolab-lab.

Provides standard loaders, `P|M|E` splitting, 17-letter folded Latin, and the
recurring local/cryptanalytic wall metrics (`K3/STEP4`, `K4_SD`, `SH->q`, `Hapax`,
`TTR1k`, `AA/ABA`, `E->P/P->E`, `ParaF5_rare`) so new runs do not need fragile
`importlib` hooks into old `runs/` directories.
"""

from __future__ import annotations

import copy
import math
import random
import re
from collections import Counter, defaultdict
from itertools import pairwise
from pathlib import Path
from typing import Any, TypeVar

import numpy as np

T = TypeVar("T")
U = TypeVar("U")

import harness

harness.attach_voynich_box()
from box import sources
from box.sources import slot_cut

PERIOD_DIR = harness.VOYNICH_ROOT / "data" / "period"
FOLD17_MAP = {
    "a": 0, "b": 1, "c": 2, "q": 2, "k": 2, "d": 3, "e": 4, "f": 5, "v": 16,
    "g": 6, "h": 6, "i": 7, "j": 7, "y": 7, "l": 8, "m": 9, "n": 10,
    "o": 11, "p": 12, "r": 13, "s": 14, "x": 14, "z": 14, "t": 15, "u": 16, "w": 16,
}


def pme_split(word: str) -> tuple[str, str, str]:
    """
    Split a Voynich token into `(P, M, E)` using canonical `box.sources.slot_cut`.
    """
    res = slot_cut.cut(word)
    if res is None:
        return ("", word, "")
    p = "" if res[0] == "-" else res[0]
    m = "".join("" if x == "-" else x for x in res[1:6])
    e = "".join("" if x == "-" else x for x in res[6:])
    return (p, m, e)


def col_collapse(word: str) -> tuple[str, str]:
    """
    Return collapsed `(M_col, E_col)` merging gallows `[ktpf]->G` and `e+/i+` runs.
    """
    _, m, e = pme_split(word)
    mc = re.sub(r"e+", "e", re.sub(r"i+", "i", re.sub(r"[ktpf]", "G", m)))
    ec = re.sub(r"e+", "e", re.sub(r"i+", "i", e))
    return (mc, ec)


def e_cls(word: str) -> str:
    """
    Coarse seam ending class (`START`, `y`, `n`, `l`, `r`, `m`, `O`).
    """
    if not word:
        return "START"
    ch = word[-1]
    return ch if ch in ("y", "n", "l", "r", "m") else "O"


def load_latin_stream(n_chars: int = 90000) -> list[int]:
    """
    Load 15th-century folded-17 Latin character indices (`0..16`) from `data/period/`.
    """
    chars: list[int] = []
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


def load_b_structure(reading: str = "zl") -> list[dict]:
    """
    Load Currier B folios (`zl` or `it`) as `[{"folio", "idx", "paras": [[words...]]}]`.
    """
    out: list[dict] = []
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


def eval_ep_asymmetry(folios: list[dict]) -> tuple[float, float, float]:
    """
    Compute forward `E->P` vs backward `P->E` mutual information (mbit) and ratio.
    """
    def mi_pairs(pairs: list[tuple[str, str]]) -> float:
        n = len(pairs)
        if n == 0:
            return 0.0
        ca = Counter(a for a, _ in pairs)
        cb = Counter(b for _, b in pairs)
        cab = Counter(pairs)
        mi = 0.0
        for (a, b), c in cab.items():
            pab = c / n
            mi += pab * math.log2(pab / ((ca[a] / n) * (cb[b] / n)))
        return 1000.0 * mi

    ep_pairs = []
    pe_pairs = []
    for f in folios:
        for par in f["paras"]:
            for ln in par:
                for a, b in pairwise(ln):
                    if a and b:
                        ep_pairs.append((a[-1], b[0]))
                        pe_pairs.append((a[0], b[-1]))
    ep = mi_pairs(ep_pairs)
    pe = mi_pairs(pe_pairs)
    return ep, pe, ep / max(0.5, pe)


def probe_k4_same_vs_diff(folios: list[dict]) -> tuple[float, float, float]:
    """
    K4: `P(w_{i+1}==w_{j+1} | w_i==w_j)` within same folio vs across different folios (%).
    """
    by_w_fol: dict[str, dict[int, Counter]] = defaultdict(lambda: defaultdict(Counter))
    by_w_all: dict[str, Counter] = defaultdict(Counter)
    for fi, fol in enumerate(folios):
        for par in fol["paras"]:
            for ln in par:
                for a, b in pairwise(ln):
                    if a and b:
                        by_w_fol[a][fi][b] += 1
                        by_w_all[a][b] += 1

    same_h = same_t = tot_h = tot_t = 0
    for w, c_all in by_w_all.items():
        n_all = sum(c_all.values())
        if n_all < 4:
            continue
        tot_t += n_all * (n_all - 1) // 2
        tot_h += sum(v * (v - 1) // 2 for v in c_all.values())
        for c_f in by_w_fol[w].values():
            nf = sum(c_f.values())
            if nf < 2:
                continue
            same_t += nf * (nf - 1) // 2
            same_h += sum(v * (v - 1) // 2 for v in c_f.values())

    diff_t = max(1, tot_t - same_t)
    diff_h = max(0, tot_h - same_h)
    p_same = 100.0 * same_h / max(1, same_t)
    p_diff = 100.0 * diff_h / diff_t
    return p_same, p_diff, p_same - p_diff


def eval_k3_and_step4(folios: list[dict]) -> dict:
    """
    Compute Turing 2-word sync ratio `K3` (`bg_fol_pct / k4_same`) and `STEP4` continuation hits.
    """
    bg_fol_h = bg_fol_t = s4_h = s4_t = 0
    for fol in folios:
        st = [w for par in fol["paras"] for ln in par for w in ln if w]
        bg_next: dict[tuple[str, str], list[str]] = defaultdict(list)
        for i in range(len(st) - 2):
            bg = (st[i], st[i + 1])
            nxt2 = st[i + 2]
            for prev in bg_next[bg]:
                bg_fol_t += 1
                if prev == nxt2:
                    bg_fol_h += 1
            bg_next[bg].append(nxt2)

        tg_next: dict[tuple[str, str, str], list[str]] = defaultdict(list)
        for i in range(len(st) - 3):
            tg = (st[i], st[i + 1], st[i + 2])
            nxt3 = st[i + 3]
            for prev in tg_next[tg]:
                s4_t += 1
                if prev == nxt3:
                    s4_h += 1
            tg_next[tg].append(nxt3)

    k3_fol = 100.0 * bg_fol_h / max(1, bg_fol_t)
    k4_same, k4_diff, _ = probe_k4_same_vs_diff(folios)
    return {
        "k3_fol": k3_fol,
        "k4_same": k4_same,
        "k4_diff": k4_diff,
        "sync": k3_fol / max(0.05, k4_same),
        "s4_h": s4_h,
        "s4_t": s4_t,
    }


def eval_local_walls(folios: list[dict]) -> dict:
    """
    Evaluate the 5 recurring local Currier B walls (`K4_SD`, `SH->q`, `Hapax%`, `TTR1k`, `AA/ABA`).
    """
    k4_s, k4_d, _ = probe_k4_same_vs_diff(folios)
    all_w = [w for f in folios for par in f["paras"] for ln in par for w in ln if w]
    wc = Counter(all_w)
    hap = 100.0 * sum(1 for v in wc.values() if v == 1) / max(1, len(wc))
    chunks = [len(set(all_w[i : i + 1000])) / 1000.0 for i in range(0, len(all_w) - 999, 1000)]
    ttr = float(np.mean(chunks)) if chunks else 0.0

    sh_q = sh_n = oth_q = oth_n = aa_h = aba_h = tot_t = 0
    for f in folios:
        for par in f["paras"]:
            for ln in par:
                for i in range(len(ln) - 1):
                    a, b = ln[i], ln[i + 1]
                    if not a or not b:
                        continue
                    if "sh" in a or "ch" in a:
                        sh_n += 1
                        if b.startswith("q"):
                            sh_q += 1
                    else:
                        oth_n += 1
                        if b.startswith("q"):
                            oth_q += 1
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


def eval_para_f5_rare(folios: list[dict]) -> float:
    """
    Within-paragraph vs different-paragraph same-folio rare-word echo (percentage points).
    """
    all_w = [w for f in folios for par in f["paras"] for ln in par for w in ln if w]
    wc = Counter(all_w)
    rare = {w for w, c in wc.items() if 2 <= c <= 20}
    same_h = same_t = diff_h = diff_t = 0
    for f in folios:
        p_sets = []
        for par in f["paras"]:
            ws = [w for ln in par for w in ln if w in rare]
            if len(ws) >= 4:
                p_sets.append(ws)
        for ws in p_sets:
            mid = len(ws) // 2
            s1, s2 = set(ws[:mid]), set(ws[mid:])
            same_h += len(s1 & s2)
            same_t += max(1, len(s1))
        for i in range(len(p_sets)):
            for j in range(i + 1, len(p_sets)):
                s1, s2 = set(p_sets[i]), set(p_sets[j])
                diff_h += len(s1 & s2)
                diff_t += max(1, len(s1))
    return 100.0 * (same_h / max(1, same_t) - diff_h / max(1, diff_t))


def dealt_places(grouped_pairs: list[list[tuple[T, U]]], seed: int) -> list[list[tuple[T, U]]]:
    """
    Place-preserving within-paragraph break null (ported from M105 `opus_astrolab`).

    Each element of `grouped_pairs` is one paragraph's list of `(above, below)` break pairs.
    Shuffles only the `below` values within each paragraph so both sides keep their exact
    line-role multisets (the paragraph's last line never leaks into `above`, nor line 1 into `below`).

    CAUTION: for whole-line aggregates `(m_r, m_{r+1})`, raw `dealt_places` allows a middle
    line `i` to pair with itself `(m_i, m_i)`, artificially inflating the null correlation.
    Use `dealt_places_noself` whenever `above` and `below` measure the same whole-line property.
    """
    rng = random.Random(seed)
    out: list[list[tuple[T, U]]] = []
    for pairs in grouped_pairs:
        below = [b for _, b in pairs]
        rng.shuffle(below)
        out.append([(a, b) for (a, _), b in zip(pairs, below)])
    return out


def dealt_places_noself(
    grouped_indexed_pairs: list[list[tuple[tuple[int, T], tuple[int, U]]]],
    seed: int,
) -> list[list[tuple[tuple[int, T], tuple[int, U]]]]:
    """
    Place-preserving within-paragraph break null forbidding same-line self-pairing `(i, i)`.

    Each element of `grouped_indexed_pairs` is one paragraph's list of
    `((above_line_idx, above_val), (below_line_idx, below_val))` pairs. Preserves both side
    multisets like `dealt_places`, while rejecting/swapping out `above_line_idx == below_line_idx`.
    """
    rng = random.Random(seed)
    out: list[list[tuple[tuple[int, T], tuple[int, U]]]] = []
    for pairs in grouped_indexed_pairs:
        n = len(pairs)
        if n <= 1:
            out.append(list(pairs))
            continue
        above = [a for a, _ in pairs]
        below = [b for _, b in pairs]
        ok = False
        for _ in range(25):
            rng.shuffle(below)
            if all(above[k][0] != below[k][0] for k in range(n)):
                ok = True
                break
        if not ok:
            for k in range(n):
                if above[k][0] == below[k][0]:
                    for j in range(n):
                        if j != k and above[k][0] != below[j][0] and above[j][0] != below[k][0]:
                            below[k], below[j] = below[j], below[k]
                            break
        out.append(list(zip(above, below)))
    return out


# ---------------------------------------------------------------------------
# Unified Bits-Per-Word Ruler (`task-30`, M107)
# ---------------------------------------------------------------------------

def _first_reading(word: str) -> str:
    """Resolve `{a|b}` editorial alternatives in clean scan readings to the first option."""
    return re.sub(r"\{([^|}]*)[^}]*\}", r"\1", word)


def load_clean_prose_67() -> dict[str, list[list[list[str]]]]:
    """
    Load RemoteFox's 67 verified prose lines (`f66r` 32 lines excluding caption `f66r.82`,
    plus `f85r1` 35 lines) grouped as `{folio: [para -> [line -> [words...]]]}`.
    """
    out: dict[str, list[list[list[str]]]] = {}
    for page in ("f66r", "f85r1"):
        by_para: dict[int, list[list[str]]] = defaultdict(list)
        for ln in harness.load_clean(page, min_words=3):
            if ln.locus == "f66r.82":
                continue
            ws: list[str] = []
            for raw in ln.words:
                cleaned = _first_reading(raw)
                for part in cleaned.split(","):
                    part = part.strip()
                    if part and part.isalpha():
                        ws.append(part)
            if ws:
                by_para[ln.para_idx].append(ws)
        out[page] = [by_para[k] for k in sorted(by_para)]
    return out


class CharTrigramModel:
    """Strictly normalized interpolated char 3-gram/2-gram/1-gram over `Sigma*` (`sum <= 1`)."""

    def __init__(self, alpha1: float = 0.5, alpha2: float = 1.5, alpha3: float = 3.0):
        self.a1, self.a2, self.a3 = alpha1, alpha2, alpha3
        self.c1: Counter = Counter()
        self.c2: dict[str, Counter] = defaultdict(Counter)
        self.t2: Counter = Counter()
        self.c3: dict[tuple[str, str], Counter] = defaultdict(Counter)
        self.t3: Counter = Counter()
        self.tot1 = 0
        self.vocab: set[str] = set()
        self.V = 2

    def fit_strings(self, strings: list[str]) -> None:
        self.c1.clear()
        self.c2.clear()
        self.t2.clear()
        self.c3.clear()
        self.t3.clear()
        self.tot1 = 0
        self.vocab.clear()
        for s in strings:
            seq = ["^", "^"] + list(s) + ["$"]
            for i in range(2, len(seq)):
                ch = seq[i]
                if ch != "$":
                    self.vocab.add(ch)
                self.c1[ch] += 1
                self.tot1 += 1
                p1 = seq[i - 1]
                p2 = (seq[i - 2], seq[i - 1])
                self.c2[p1][ch] += 1
                self.t2[p1] += 1
                self.c3[p2][ch] += 1
                self.t3[p2] += 1
        self.V = len(self.vocab) + 2

    def prob(self, s: str) -> float:
        p = 1.0
        seq = ["^", "^"] + list(s) + ["$"]
        for i in range(2, len(seq)):
            ch = seq[i]
            p1 = seq[i - 1]
            p2 = (seq[i - 2], seq[i - 1])
            if ch == "$" or ch in self.vocab:
                q1 = (self.c1[ch] + self.a1) / (self.tot1 + self.a1 * self.V)
            else:
                q1 = (self.a1 / (self.tot1 + self.a1 * self.V)) / 128.0
            q2 = (self.c2[p1][ch] + self.a2 * q1) / (self.t2[p1] + self.a2)
            q3 = (self.c3[p2][ch] + self.a3 * q2) / (self.t3[p2] + self.a3)
            p *= q3
        return max(p, 1e-300)

    def fit(self, train_folios: dict[str, list[list[list[str]]]]) -> None:
        ws = [w for paras in train_folios.values() for par in paras for ln in par for w in ln]
        self.fit_strings(ws)

    def line_probs(self, line: list[str], **_kwargs: Any) -> list[float]:
        return [self.prob(w) for w in line]


def _strict_pme(w: str) -> tuple[bool, str, str, str]:
    res = slot_cut.cut(w)
    if res is None:
        return (False, "", w, "")
    p = "" if res[0] == "-" else res[0]
    m = "".join("" if x == "-" else x for x in res[1:6])
    e = "".join("" if x == "-" else x for x in res[6:])
    if p + m + e == w:
        return (True, p, m, e)
    return (False, "", w, "")


def _ruler_e_cls(w: str) -> str:
    if not w:
        return "START"
    if w.endswith("dy"):
        return "dy"
    if w.endswith("y"):
        return "y"
    if w.endswith("aiin") or w.endswith("ain"):
        return "ain"
    if w.endswith("n"):
        return "n"
    if w.endswith("m"):
        return "m"
    if w.endswith("ol") or w.endswith("or"):
        return "olr"
    if w.endswith("al") or w.endswith("ar"):
        return "alr"
    return "oth"


class BaselineRulerModel:
    """
    Canonical M94-level blind baseline ruler for `probes.score()`:
    PME (`P|M`, `P<->E|M`) + 1-step cross-space seam (`E->P`, `SH->q`, `E->M`)
    + line position (`W0/END`) + strictly causal online folio cache, backed off to
    `CharTrigramModel` so `sum_{w in Sigma*} P(w | context) <= 1.0` holds strictly.
    """

    param_bits: float = 0.0

    def __init__(self) -> None:
        self.char_w = CharTrigramModel()
        self.char_p = CharTrigramModel()
        self.char_m = CharTrigramModel()
        self.char_e = CharTrigramModel()
        self._folio_cache: Counter = Counter()
        self._folio_tot = 0

    def fit(self, train_folios: dict[str, list[list[list[str]]]]) -> None:
        self.c_w: Counter = Counter()
        self.c_m: Counter = Counter()
        self.c_pm: dict[str, Counter] = defaultdict(Counter)
        self.c_pem: dict[tuple[str, str], Counter] = defaultdict(Counter)
        self.c_seam_p: dict[tuple[str, int], Counter] = defaultdict(Counter)
        self.t_seam_p: Counter = Counter()
        self.c_seam_m: dict[tuple[str, str], Counter] = defaultdict(Counter)
        self.t_seam_m: Counter = Counter()
        self.c_pos_p: dict[str, Counter] = defaultdict(Counter)
        self.t_pos_p: Counter = Counter()
        self.c_pos_e: dict[str, Counter] = defaultdict(Counter)
        self.t_pos_e: Counter = Counter()
        self.c_p: Counter = Counter()
        self.c_e: Counter = Counter()
        self.tot_w = 0
        self.n_pme = 0
        ws, ps, ms, es = [], [], [], []
        self._pme_cache: dict[str, tuple[bool, str, str, str]] = {}

        for paras in train_folios.values():
            for par in paras:
                for ln in par:
                    n = len(ln)
                    for i, w in enumerate(ln):
                        ws.append(w)
                        self.c_w[w] += 1
                        self.tot_w += 1
                        ok, p, m, e = _strict_pme(w)
                        self._pme_cache[w] = (ok, p, m, e)
                        if not ok:
                            continue
                        self.n_pme += 1
                        ps.append(p)
                        ms.append(m)
                        es.append(e)
                        self.c_p[p] += 1
                        self.c_m[m] += 1
                        self.c_e[e] += 1
                        self.c_pm[m][p] += 1
                        self.c_pem[(m, p)][e] += 1
                        pos = "W0" if i == 0 else ("END" if i == n - 1 else "MID")
                        self.c_pos_p[pos][p] += 1
                        self.t_pos_p[pos] += 1
                        self.c_pos_e[pos][e] += 1
                        self.t_pos_e[pos] += 1
                        if i > 0:
                            pw = ln[i - 1]
                            ec = _ruler_e_cls(pw)
                            sh = 1 if ("sh" in pw or "ch" in pw) else 0
                            self.c_seam_p[(ec, sh)][p] += 1
                            self.t_seam_p[(ec, sh)] += 1
                            self.c_seam_m[(ec, p)][m] += 1
                            self.t_seam_m[(ec, p)] += 1

        self.char_w.fit_strings(ws)
        self.char_p.fit_strings(ps or [""])
        self.char_m.fit_strings(ms or ["o"])
        self.char_e.fit_strings(es or [""])
        self.p_is_pme = (self.n_pme + 1.0) / (self.tot_w + 2.0)
        self.w_alpha = max(12.0, 0.08 * len(self.c_w))
        self.m_alpha = max(8.0, 0.05 * len(self.c_m))
        self.p_alpha = 6.0
        self.e_alpha = 6.0

    def begin_folio(self, _folio: str) -> None:
        self._folio_cache.clear()
        self._folio_tot = 0

    def _pme_for(self, w: str) -> tuple[bool, str, str, str]:
        hit = self._pme_cache.get(w)
        if hit is not None:
            return hit
        hit = _strict_pme(w)
        self._pme_cache[w] = hit
        return hit

    def line_probs(self, line: list[str], **_kwargs: Any) -> list[float]:
        out: list[float] = []
        n = len(line)
        for i, w in enumerate(line):
            p_cw = self.char_w.prob(w)
            p_uni = (self.c_w[w] + self.w_alpha * p_cw) / (self.tot_w + self.w_alpha)

            ok, p, m, e = self._pme_for(w)
            if ok:
                p_m_base = (self.c_m[m] + self.m_alpha * self.char_m.prob(m)) / (self.n_pme + self.m_alpha)
                p_p_base = (self.c_p[p] + self.p_alpha * self.char_p.prob(p)) / (self.n_pme + self.p_alpha)
                p_e_base = (self.c_e[e] + self.e_alpha * self.char_e.prob(e)) / (self.n_pme + self.e_alpha)

                pos = "W0" if i == 0 else ("END" if i == n - 1 else "MID")
                p_p_pos = (self.c_pos_p[pos][p] + 10.0 * p_p_base) / (self.t_pos_p[pos] + 10.0)
                p_e_pos = (self.c_pos_e[pos][e] + 10.0 * p_e_base) / (self.t_pos_e[pos] + 10.0)

                if i > 0:
                    pw = line[i - 1]
                    ec = _ruler_e_cls(pw)
                    sh = 1 if ("sh" in pw or "ch" in pw) else 0
                    p_p_seam = (self.c_seam_p[(ec, sh)][p] + 12.0 * p_p_pos) / (self.t_seam_p[(ec, sh)] + 12.0)
                    p_m_seam = (self.c_seam_m[(ec, p)][m] + 25.0 * p_m_base) / (self.t_seam_m[(ec, p)] + 25.0)
                else:
                    p_p_seam = p_p_pos
                    p_m_seam = p_m_base

                p_p_given_m = (self.c_pm[m][p] + 6.0 * p_p_seam) / (self.c_m[m] + 6.0)
                # Factorized strictly normalized joint over (P, M, E):
                # P(M|seam_m_prior) -> here we mix two proper joints:
                # J1 = P(M) * P(P|M) * P(E|M,P), J2 = P(P|seam) * P(M|ec,P) * P(E|M,P)
                c_mp = self.c_pm[m][p]
                p_e_mp = (self.c_pem[(m, p)][e] + 4.0 * p_e_pos) / (c_mp + 4.0)
                j1 = p_m_base * p_p_given_m * p_e_mp
                j2 = p_p_seam * p_m_seam * p_e_mp
                p_pme = self.p_is_pme * (0.55 * j1 + 0.45 * j2)
            else:
                p_pme = (1.0 - self.p_is_pme) * p_cw

            p_static = 0.72 * p_pme + 0.22 * p_uni + 0.06 * p_cw
            if self._folio_tot > 0:
                lam = min(0.14, self._folio_tot / (self._folio_tot + 350.0) * 0.14)
                p_cache = (self._folio_cache[w] + 1.0 * p_static) / (self._folio_tot + 1.0)
                p_final = (1.0 - lam) * p_static + lam * p_cache
            else:
                p_final = p_static

            out.append(max(min(p_final, 1.0), 1e-300))
            self._folio_cache[w] += 1
            self._folio_tot += 1
        return out


def _as_folio_dict(by_folio: dict[str, Any]) -> dict[str, list[list[list[str]]]]:
    """Normalize `harness.load_b()` ParaLine structures or plain nested word lists."""
    out: dict[str, list[list[list[str]]]] = {}
    for fname, paras in by_folio.items():
        fp: list[list[list[str]]] = []
        for par in paras:
            pl: list[list[str]] = []
            for ln in par:
                ws = list(ln.words) if hasattr(ln, "words") else list(ln)
                if ws:
                    pl.append(ws)
            if pl:
                fp.append(pl)
        if fp:
            out[fname] = fp
    return out


def _eval_folio_set(
    model: Any,
    folios: dict[str, list[list[list[str]]]],
    known_vocab: set[str],
) -> dict[str, float]:
    tot_bits = 0.0
    tot_n = 0
    kn_bits = 0.0
    kn_n = 0
    n_lines = 0
    for fname in sorted(folios.keys()):
        if hasattr(model, "begin_folio"):
            model.begin_folio(fname)
        for par in folios[fname]:
            if hasattr(model, "begin_para"):
                model.begin_para()
            prev_ln: list[str] | None = None
            plen = len(par)
            for li, ln in enumerate(par):
                n_lines += 1
                ps = model.line_probs(ln, prev_line=prev_ln, line_in_para=li, para_len=plen, folio=fname)
                if len(ps) != len(ln):
                    raise ValueError(f"line_probs returned {len(ps)} probs for {len(ln)} words on {fname}")
                for w, p in zip(ln, ps):
                    if not (0.0 < p <= 1.0 + 1e-12):
                        raise ValueError(f"Invalid probability {p!r} for word {w!r} on {fname}")
                    b = -math.log2(min(p, 1.0))
                    tot_bits += b
                    tot_n += 1
                    if w in known_vocab:
                        kn_bits += b
                        kn_n += 1
                prev_ln = ln
    return {
        "bits_all": tot_bits / max(1, tot_n),
        "bits_known": kn_bits / max(1, kn_n),
        "n_tokens": float(tot_n),
        "n_known": float(kn_n),
        "n_lines": float(n_lines),
        "oov_rate": 1.0 - (kn_n / max(1, tot_n)),
    }


def score(
    model: Any,
    reading: str = "zl",
    param_bits: float | None = None,
    by_folio: dict[str, Any] | None = None,
    clean_pages: dict[str, list[list[list[str]]]] | None = None,
) -> dict[str, Any]:
    """
    Unified bits-per-word ruler (`task-30`, M107).

    Trains `model` on ODD folios (if `model.fit` exists) and scores strict predictive codelength
    in bits/word on blind EVEN folios plus separately on the 67 clean prose lines of `f66r` and
    `f85r1` (excluding `f66r`/`f85r1` from training so the 67-line score is strictly blind!).

    Free parameters (key permutation + any learned `word -> sign` table beyond the fixed physical
    rule) are charged in bits (`mdl = bits_all + param_bits / n_tokens`). A machine that cannot
    assign probabilities via `line_probs()` is a generator and cannot be scored here.
    """
    if not hasattr(model, "line_probs"):
        raise TypeError("Model lacks `line_probs(line, ...)`: record it as a generator, not a scorer.")
    p_bits = float(getattr(model, "param_bits", 0.0) if param_bits is None else param_bits)

    raw_folios = harness.load_b(reading) if by_folio is None else by_folio
    folios = _as_folio_dict(raw_folios)
    odd_names, even_names = harness.odd_even_split(folios)
    odd_folios = {f: folios[f] for f in odd_names}
    even_folios = {f: folios[f] for f in even_names}
    odd_vocab = {w for paras in odd_folios.values() for par in paras for ln in par for w in ln}

    m_even = copy.deepcopy(model) if hasattr(model, "fit") else model
    if hasattr(m_even, "fit"):
        m_even.fit(odd_folios)
    ev = _eval_folio_set(m_even, even_folios, odd_vocab)

    c_pages = load_clean_prose_67() if (clean_pages is None and by_folio is None) else clean_pages
    clean_res: dict[str, Any] | None = None
    if c_pages:
        clean_names = set(c_pages.keys())
        odd_no_clean = {f: v for f, v in odd_folios.items() if f not in clean_names}
        clean_vocab = {w for paras in odd_no_clean.values() for par in paras for ln in par for w in ln}
        m_clean = copy.deepcopy(model) if hasattr(model, "fit") else model
        if hasattr(m_clean, "fit"):
            m_clean.fit(odd_no_clean)
        cl = _eval_folio_set(m_clean, c_pages, clean_vocab)
        by_pg = {}
        for pg in sorted(c_pages.keys()):
            m_pg = copy.deepcopy(m_clean) if hasattr(m_clean, "begin_folio") else m_clean
            r_pg = _eval_folio_set(m_pg, {pg: c_pages[pg]}, clean_vocab)
            by_pg[pg] = {
                "bits_all": r_pg["bits_all"],
                "bits_known": r_pg["bits_known"],
                "mdl": r_pg["bits_all"] + p_bits / max(1.0, r_pg["n_tokens"]),
                "n_lines": int(r_pg["n_lines"]),
                "n_tokens": int(r_pg["n_tokens"]),
            }
        clean_res = {
            "bits_all": cl["bits_all"],
            "bits_known": cl["bits_known"],
            "mdl": cl["bits_all"] + p_bits / max(1.0, cl["n_tokens"]),
            "oov_rate": cl["oov_rate"],
            "n_lines": int(cl["n_lines"]),
            "n_tokens": int(cl["n_tokens"]),
            "by_page": by_pg,
        }

    return {
        "reading": reading,
        "param_bits": p_bits,
        "even_all": ev["bits_all"],
        "even_known": ev["bits_known"],
        "even_mdl": ev["bits_all"] + p_bits / max(1.0, ev["n_tokens"]),
        "even_oov_rate": ev["oov_rate"],
        "even_n_tokens": int(ev["n_tokens"]),
        "even_n_lines": int(ev["n_lines"]),
        "clean": clean_res,
    }
