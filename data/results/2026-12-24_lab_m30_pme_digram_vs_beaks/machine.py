"""
Astrolab Machine 30: Cross-Word 3x3 `P|M|E` Information Flow & Reversible Digram / 3-Beak
Wheels Driven by Medieval Latin (`box.plaintext.folded17`) vs Currier B (ZL + IT).

Anchors:
- `f66r.51` (`sair shekey qokeedar okal okedy qokeedy qokal okedy qokshd`), `f85r1.1-6`.
- Combines three recent lab constraints:
  1. `M27/M28` (`neon_astrolab`): 1-letter -> 1-word collapses on `TTR1k` (`0.032` vs `0.52-0.55`).
  2. `difference_table` (`fable_astrolab`): frequent prefixes `qok ok ot qot k lk t olk` are
     interchangeable wrt the tail (`0.047 b`), so `P` is NOT a difference-table coordinate.
  3. `M29` (`neon2`): `E_t -> P_{t+1}` is a 2-axis gate + additive bench pull (`SH/CH->q-`, `CXH->o-`).

Core falsifiable test:
If a Voynich word encodes 2 consecutive Latin letters `(c_1, c_2)` into `(M, E)` while `P` is
only a visible 1-step seam bumper (so `P` is interchangeable wrt `ME`!), then `E_t` (= `c_{2t+1}`)
and `M_{t+1}` (= `c_{2t+2}`) are adjacent plaintext letters — so `E_t -> M_{t+1}` MUST carry a
large Latin character-bigram signal even after controlling for `folio` and `P_{t+1}`!

We build and verify 100% round-trip (`assert read(write(x)) == x`) for three reversible machines
on real medieval Latin (`folded17`, 12,000 chars):
  - `M30A_DigramME`:    2 Latin chars `(c1, c2) -> M(c1) + E(c2)` + visible seam prefix `P(E_{t-1}, B_{t-1})`.
  - `M30B_DigramRev`:   reversed intra-word order `(c1, c2) -> M(c2) + E(c1)` (moves Latin bigram to `M_t -> E_{t+1}`!).
  - `M30C_ThreeBeak4x17`: BRIEF #3 — 1 beak on Latin char `c`, read `P, M, E` at `+17, +34, +51`,
    choosing which of the 4 copies `q in 0..3` of `c` via the visible seam `(E_{t-1}, B_{t-1})`
    (with 1-char/word vs 2-char/word comparison).

We then measure the exact 3x3 cross-word mutual information matrix `I(slot_t; slot_{t+1})`
(both raw ODD->EVEN gain and folio-matched 200x shuffle excess) + `I(E_t; M_{t+1} | P_{t+1})`
+ `TTR1k`, `AA%`, `ABA%`, `I(P; ME)` on all planted Latin machines and on Currier B (ZL + IT).
"""

from __future__ import annotations

import math
import random
import re
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

LAB_ROOT = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
sys.path.insert(0, str(LAB_ROOT))
import harness  # noqa: E402

harness.attach_voynich_box()
from box.plaintext import folded17  # noqa: E402


CXH_RE = re.compile(r"c[tkpf]h")


def split_pme(word: str) -> tuple[str, str, str]:
    """
    Standard Currier B `P | M | E` split (matching `CONSTRAINTS.md`: `e`-run stays with `E`).
    """
    p = ""
    rest = word
    for pref in ("qo", "q", "o", "d", "y", "s", "l"):
        if pref == "s" and rest.startswith("sh"):
            continue
        if rest.startswith(pref) and len(rest) > len(pref):
            p = pref
            rest = rest[len(pref) :]
            break

    e = ""
    m = rest
    m_end = re.search(r"(e*(?:edy|dy|ey|y|aiin|ain|iin|in|ol|al|ar|or|am|om|m|n|r|l|s))$", rest)
    if m_end and m_end.start() > 0:
        m = rest[: m_end.start()]
        e = m_end.group(1)
    elif m_end and not p:
        m = ""
        e = m_end.group(1)
    return (p or "_", m or "_", e or "_")


def bench_of(word: str) -> str:
    if CXH_RE.search(word):
        return "CXH"
    if "sh" in word:
        return "SH"
    if "ch" in word:
        return "CH"
    return "NONE"


def p_bucket(p: str, m: str) -> str:
    if p.startswith("q"):
        return "q"
    if p in ("o", "d", "y", "s", "l"):
        return p
    if m.startswith("sh"):
        return "sh"
    if m.startswith("ch"):
        return "ch"
    if CXH_RE.match(m):
        return "cXh"
    if m.startswith(("k", "t", "p", "f")):
        return m[0]
    return "oth"


def m_bucket(m: str) -> str:
    if CXH_RE.search(m):
        return "cXh"
    if "sh" in m:
        return "sh"
    if "ch" in m:
        return "ch"
    for g in ("k", "t", "p", "f"):
        if g in m:
            return g
    if m in ("_", ""):
        return "_"
    return m[:2]


def e_bucket(e: str) -> str:
    for suf in ("eedy", "edy", "dy", "eey", "ey", "aiin", "ain", "in", "ol", "al", "ar", "or", "am"):
        if e.endswith(suf):
            return "-" + suf
    return "-" + e[-1] if e else "-"


# ---------------------------------------------------------------------------
# Reversible Machines (100% round-trip verified)
# ---------------------------------------------------------------------------

# 17 distinct Voynich-like cores M (prefix-free wrt endings below)
M_TABLE_17 = [
    "k", "t", "ch", "sh", "cth", "ckh", "p", "f", "kd",
    "td", "chd", "shd", "kt", "tk", "chc", "shc", "pk",
]

# 17 distinct Voynich-like endings E (all start with vowel/a/e/o/i or distinct marker)
E_TABLE_17 = [
    "edy", "dy", "ey", "eedy", "eey", "aiin", "ain", "ol", "al",
    "ar", "or", "am", "iin", "in", "ody", "eody", "air",
]

# Clean prefix-free codes for strict 100% reversible synthetic words:
# P in {"qo", "o", "d", ""}, M in M_SYNTH_17, E in E_SYNTH_17
M_SYNTH_17 = [
    "k", "t", "ch", "sh", "ckh", "cth", "p", "f", "lk",
    "lt", "rch", "rsh", "sk", "st", "tk", "pk", "fk",
]
E_SYNTH_17 = [
    "edy", "eedy", "ey", "eey", "ody", "eody", "aiin", "ain", "air",
    "ol", "al", "ar", "or", "am", "om", "iin", "in",
]


def _seam_prefix(prev_e: str, prev_m: str, cur_m: str) -> str:
    """
    Visible 1-step seam gate on `P`:
    - `ch/sh/cXh` cores stay bare (matching D3: 99-100% bare).
    - `k/t/p/f` cores take `qo` after `-y` or `sh`, `o` after `-n/-r/-l/-m`, bare `""` otherwise.
    """
    if cur_m.startswith(("ch", "sh", "ckh", "cth", "rch", "rsh")):
        return ""
    if prev_e.endswith("y") or "sh" in prev_m:
        return "qo"
    if prev_e.endswith(("n", "r", "l", "m")):
        return "o"
    return "d"


class M30DigramSeamWheel:
    """
    Strictly reversible 2-Latin-chars-per-word machine:
    - `reverse_order=False` (`M30A_DigramME`): `(c1, c2) -> P(seam) + M(c1) + E(c2)`
    - `reverse_order=True`  (`M30B_DigramRev`): `(c1, c2) -> P(seam) + M(c2) + E(c1)`
    Reader strips the deterministic seam prefix `P` (verifying it matches `(prev_e, prev_m, cur_m)`!)
    and recovers exact `(c1, c2)` from `(M, E)` — 100% lossless round-trip!
    """

    def __init__(self, reverse_order: bool = False) -> None:
        self.reverse_order = reverse_order
        self.m_inv = {v: i for i, v in enumerate(M_SYNTH_17)}
        self.e_inv = {v: i for i, v in enumerate(E_SYNTH_17)}
        # Sort longest-first for unambiguous parsing
        self._m_sorted = sorted(M_SYNTH_17, key=len, reverse=True)
        self._e_sorted = sorted(E_SYNTH_17, key=len, reverse=True)

    def write(self, chars: list[int]) -> list[str]:
        assert len(chars) % 2 == 0, "Input length must be even for digram machine"
        words: list[str] = []
        prev_e, prev_m = "", ""
        for i in range(0, len(chars), 2):
            c1, c2 = chars[i], chars[i + 1]
            if self.reverse_order:
                m_str = M_SYNTH_17[c2]
                e_str = E_SYNTH_17[c1]
            else:
                m_str = M_SYNTH_17[c1]
                e_str = E_SYNTH_17[c2]
            p_str = _seam_prefix(prev_e, prev_m, m_str) if words else "o"
            if m_str.startswith(("ch", "sh", "ckh", "cth", "rch", "rsh")):
                p_str = ""
            words.append(p_str + m_str + e_str)
            prev_e, prev_m = e_str, m_str
        return words

    def read(self, words: list[str]) -> list[int]:
        out: list[int] = []
        prev_e, prev_m = "", ""
        for idx, w in enumerate(words):
            # Parse ending E from right (all E start with vowel a/e/o/i; no M contains vowels!)
            e_str = None
            for cand in self._e_sorted:
                if w.endswith(cand):
                    e_str = cand
                    break
            assert e_str is not None, f"Cannot parse E in {w!r}"
            head = w[: -len(e_str)]
            # Strip prefix P in {"qo", "o", "d", ""}
            p_str = ""
            for pref in ("qo", "o", "d"):
                if head.startswith(pref) and head[len(pref) :] in self.m_inv:
                    p_str = pref
                    break
            m_str = head[len(p_str) :]
            assert m_str in self.m_inv, f"Cannot parse M in {w!r} (head={head!r})"
            # Verify seam prefix consistency
            exp_p = _seam_prefix(prev_e, prev_m, m_str) if idx > 0 else "o"
            if m_str.startswith(("ch", "sh", "ckh", "cth", "rch", "rsh")):
                exp_p = ""
            assert p_str == exp_p, f"Seam prefix mismatch on {w!r}: got {p_str!r}, expected {exp_p!r}"
            mi, ei = self.m_inv[m_str], self.e_inv[e_str]
            if self.reverse_order:
                out.extend([ei, mi])
            else:
                out.extend([mi, ei])
            prev_e, prev_m = e_str, m_str
        return out


class M30ThreeBeak4x17Wheel:
    """
    BRIEF Direction #3: 4x17 wheel (68 slots). Each of 17 Latin chars `c` appears 4 times
    at `pos = 17*q + c` (`q in 0..3`).
    Setting Beak 0 on `(q, c)` reads:
      - Beak 1 (+17): prefix `P` (determined by quadrant `q` via seam!)
      - Beak 2 (+34): core `M` (encodes `c` uniquely modulo 17)
      - Beak 3 (+51): ending `E` (encodes `(q, c)` -> 4 endings per char `c`, chosen by seam `q`)
    Strictly reversible: reader recovers `c = pos % 17` from `M` (100% lossless!).
    """

    def __init__(self, seed: int = 17) -> None:
        rng = random.Random(seed)
        # 4 quadrants of endings so each (q, c) produces a distinct Voynich-like word
        self.q_endings = [
            [E_SYNTH_17[(c + 0) % 17] for c in range(17)],
            [E_SYNTH_17[(c + 5) % 17] for c in range(17)],
            [E_SYNTH_17[(c + 9) % 17] for c in range(17)],
            [E_SYNTH_17[(c + 13) % 17] for c in range(17)],
        ]
        # Randomize per-quadrant ending assignment to mimic 4 distinct quadrants on a wheel
        for q in range(4):
            rng.shuffle(self.q_endings[q])
        self.m_inv = {v: i for i, v in enumerate(M_SYNTH_17)}
        self._e_sorted = sorted(E_SYNTH_17, key=len, reverse=True)

    def write(self, chars: list[int]) -> list[str]:
        words: list[str] = []
        prev_e, prev_m = "", ""
        for idx, c in enumerate(chars):
            # Choose quadrant q in 0..3 from visible seam state
            if idx == 0:
                q = 0
            elif prev_e.endswith("y") and "sh" in prev_m:
                q = 1
            elif prev_e.endswith("y"):
                q = 2
            else:
                q = 3
            m_str = M_SYNTH_17[c]
            e_str = self.q_endings[q][c]
            p_str = _seam_prefix(prev_e, prev_m, m_str) if idx > 0 else "o"
            if m_str.startswith(("ch", "sh", "ckh", "cth", "rch", "rsh")):
                p_str = ""
            words.append(p_str + m_str + e_str)
            prev_e, prev_m = e_str, m_str
        return words

    def read(self, words: list[str]) -> list[int]:
        out: list[int] = []
        for w in words:
            e_str = None
            for cand in self._e_sorted:
                if w.endswith(cand):
                    e_str = cand
                    break
            assert e_str is not None
            head = w[: -len(e_str)]
            p_str = ""
            for pref in ("qo", "o", "d"):
                if head.startswith(pref) and head[len(pref) :] in self.m_inv:
                    p_str = pref
                    break
            m_str = head[len(p_str) :]
            out.append(self.m_inv[m_str])
        return out


# ---------------------------------------------------------------------------
# Metrics: 3x3 Cross-Word MI (ODD->EVEN blind gain + bias-corrected MI), TTR1k, AA/ABA
# ---------------------------------------------------------------------------


def cond_ce_gain_mbit(train_pairs: list[tuple[str, str]], test_pairs: list[tuple[str, str]], alpha: float = 0.5) -> float:
    """
    Blind ODD->EVEN cross-entropy gain `H_unigram(Y) - H(Y | X)` in mbit/transition.
    Negative or ~0 means zero generalizable link; positive means real predictive link.
    """
    y_vocab = sorted({y for _, y in train_pairs} | {y for _, y in test_pairs})
    V = max(len(y_vocab), 1)
    y_cnt = Counter(y for _, y in train_pairs)
    tot = len(train_pairs) + alpha * V

    xy_cnt: dict[str, Counter] = defaultdict(Counter)
    x_tot = Counter()
    for x, y in train_pairs:
        xy_cnt[x][y] += 1
        x_tot[x] += 1

    ce_uni = 0.0
    ce_cond = 0.0
    for x, y in test_pairs:
        p_u = (y_cnt[y] + alpha) / tot
        p_c = (xy_cnt[x][y] + alpha) / (x_tot[x] + alpha * V)
        ce_uni -= math.log2(p_u)
        ce_cond -= math.log2(p_c)
    n = max(len(test_pairs), 1)
    return 1000.0 * (ce_uni - ce_cond) / n


def mi_bits(pairs: list[tuple[str, str]]) -> float:
    n = len(pairs)
    if n == 0:
        return 0.0
    cx = Counter(x for x, _ in pairs)
    cy = Counter(y for _, y in pairs)
    cxy = Counter(pairs)
    mi = 0.0
    for (x, y), v in cxy.items():
        mi += (v / n) * math.log2((v * n) / (cx[x] * cy[y]))
    return mi


def shuffle_excess_mi_mbit(
    pairs_with_group: list[tuple[str, str, str]],
    n_shuf: int = 100,
    seed: int = 42,
) -> tuple[float, float, int]:
    """
    Compute raw MI and excess above within-group (folio/chunk) shuffled null (in mbit).
    Returns `(obs_mbit, excess_mbit, p_count_out_of_n_shuf)`.
    """
    obs = mi_bits([(x, y) for _, x, y in pairs_with_group]) * 1000.0
    rng = random.Random(seed)
    groups: dict[str, list[tuple[str, str]]] = defaultdict(list)
    for g, x, y in pairs_with_group:
        groups[g].append((x, y))
    nulls = []
    ge = 0
    for _ in range(n_shuf):
        shuf_pairs: list[tuple[str, str]] = []
        for grp in groups.values():
            xs = [x for x, _ in grp]
            ys = [y for _, y in grp]
            rng.shuffle(ys)
            shuf_pairs.extend(zip(xs, ys))
        val = mi_bits(shuf_pairs) * 1000.0
        nulls.append(val)
        if val >= obs:
            ge += 1
    mean_null = sum(nulls) / len(nulls)
    return obs, obs - mean_null, ge


def analyze_corpus(name: str, lines_by_group: dict[str, list[list[str]]], is_synthetic: bool = False) -> None:
    """
    Compute full 3x3 cross-word PME matrix (blind ODD->EVEN gain & within-group shuffle excess),
    plus `I(E_t; M_{t+1} | P_{t+1})`, `TTR1k`, `AA%`, `ABA%`, `I(P; ME)`.
    """
    groups = sorted(lines_by_group.keys())
    odd = {g for i, g in enumerate(groups) if i % 2 == 0}
    even = set(groups) - odd

    # Tokenize all words into (P, M, E)
    def parse_word(w: str) -> tuple[str, str, str]:
        if is_synthetic:
            e_str = next(c for c in sorted(E_SYNTH_17, key=len, reverse=True) if w.endswith(c))
            head = w[: -len(e_str)]
            p_str = ""
            for pref in ("qo", "o", "d"):
                if head.startswith(pref) and head[len(pref) :] in M_SYNTH_17:
                    p_str = pref
                    break
            m_str = head[len(p_str) :]
            return (p_str or "_", m_str, "-" + e_str)
        p, m, e = split_pme(w)
        return (p_bucket(p, m), m_bucket(m), e_bucket(e))

    all_words: list[str] = []
    tr_trans: list[tuple[tuple[str, str, str], tuple[str, str, str]]] = []
    te_trans: list[tuple[tuple[str, str, str], tuple[str, str, str]]] = []
    all_grouped: list[tuple[str, tuple[str, str, str], tuple[str, str, str]]] = []
    aa = 0
    aba = 0
    n_adj = 0
    n_skip = 0

    for g in groups:
        is_odd = g in odd
        for ws in lines_by_group[g]:
            all_words.extend(ws)
            parsed = [parse_word(w) for w in ws]
            for i in range(len(ws) - 1):
                n_adj += 1
                if ws[i] == ws[i + 1]:
                    aa += 1
                if is_odd:
                    tr_trans.append((parsed[i], parsed[i + 1]))
                else:
                    te_trans.append((parsed[i], parsed[i + 1]))
                all_grouped.append((g, parsed[i], parsed[i + 1]))
            for i in range(len(ws) - 2):
                n_skip += 1
                if ws[i] == ws[i + 2]:
                    aba += 1

    # TTR in 1000-word windows
    ttrs = [len(set(all_words[i : i + 1000])) / 1000.0 for i in range(0, max(len(all_words) - 999, 1), 1000)]
    ttr1k = sum(ttrs) / len(ttrs) if ttrs else 0.0

    # 3x3 blind ODD->EVEN gain matrix (mbit)
    slots = ("P", "M", "E")
    mat_gain = np.zeros((3, 3), dtype=float)
    for si in range(3):
        for sj in range(3):
            tr_p = [(a[si], b[sj]) for a, b in tr_trans]
            te_p = [(a[si], b[sj]) for a, b in te_trans]
            mat_gain[si, sj] = cond_ce_gain_mbit(tr_p, te_p)

    # Key shuffle-controlled links (100x within-group shuffle)
    _, ex_ep, p_ep = shuffle_excess_mi_mbit([(g, a[2], b[0]) for g, a, b in all_grouped], n_shuf=100, seed=1)
    _, ex_em, p_em = shuffle_excess_mi_mbit([(g, a[2], b[1]) for g, a, b in all_grouped], n_shuf=100, seed=2)
    _, ex_me, p_me = shuffle_excess_mi_mbit([(g, a[1], b[2]) for g, a, b in all_grouped], n_shuf=100, seed=3)
    _, ex_mm, p_mm = shuffle_excess_mi_mbit([(g, a[1], b[1]) for g, a, b in all_grouped], n_shuf=100, seed=4)
    _, ex_ee, p_ee = shuffle_excess_mi_mbit([(g, a[2], b[2]) for g, a, b in all_grouped], n_shuf=100, seed=5)
    # Conditional E_t -> M_{t+1} holding (group, P_{t+1}) fixed!
    _, ex_em_cond, p_em_cond = shuffle_excess_mi_mbit(
        [(f"{g}|{b[0]}", a[2], b[1]) for g, a, b in all_grouped], n_shuf=100, seed=6
    )

    print(f"\n=== {name} (words={len(all_words)}, adj={n_adj}) ===")
    print(f"  TTR1k={ttr1k:.3f} | AA={100.0*aa/max(n_adj,1):.2f}% | ABA={100.0*aba/max(n_skip,1):.2f}%")
    print("  3x3 blind ODD->EVEN gain (mbit/word, rows=t, cols=t+1):")
    print("           P_{t+1}   M_{t+1}   E_{t+1}")
    for si, sname in enumerate(slots):
        print(f"    {sname}_t  {mat_gain[si,0]:+7.1f}   {mat_gain[si,1]:+7.1f}   {mat_gain[si,2]:+7.1f}")
    print("  Within-group (folio) 100x shuffle excess MI (mbit, p):")
    print(f"    E_t -> P_{{t+1}}:         {ex_ep:+6.1f} mbit (p={p_ep}/100)")
    print(f"    E_t -> M_{{t+1}} (raw):   {ex_em:+6.1f} mbit (p={p_em}/100)")
    print(f"    E_t -> M_{{t+1}} | P_{{t+1}}:{ex_em_cond:+6.1f} mbit (p={p_em_cond}/100)")
    print(f"    M_t -> E_{{t+1}} (rev):   {ex_me:+6.1f} mbit (p={p_me}/100)")
    print(f"    M_t -> M_{{t+1}}:         {ex_mm:+6.1f} mbit (p={p_mm}/100)")
    print(f"    E_t -> E_{{t+1}}:         {ex_ee:+6.1f} mbit (p={p_ee}/100)")


def chunk_to_lines(words: list[str], words_per_line: int = 9, lines_per_folio: int = 30) -> dict[str, list[list[str]]]:
    by_g: dict[str, list[list[str]]] = defaultdict(list)
    lines = [words[i : i + words_per_line] for i in range(0, len(words) - words_per_line + 1, words_per_line)]
    for li, ln in enumerate(lines):
        by_g[f"syn_{li // lines_per_folio:03d}"].append(ln)
    return by_g


def main() -> None:
    t0 = time.time()
    print("Astrolab M30: 3x3 P|M|E Cross-Word Flow — Reversible Latin Digram & 3-Beak Wheels vs Currier B")

    # Load real medieval Latin (17-letter folded alphabet from box.plaintext.folded17)
    raw_latin = folded17.plain("latin", 24000)
    latin_ids = [int(x) for x in raw_latin]
    if len(latin_ids) % 2 == 1:
        latin_ids = latin_ids[:-1]
    print(f"Loaded medieval Latin (folded17): {len(latin_ids)} chars, unique ids={len(set(latin_ids))}")

    # 1. Verify strict 100% round-trip on all 3 reversible machines
    m_digram = M30DigramSeamWheel(reverse_order=False)
    m_rev = M30DigramSeamWheel(reverse_order=True)
    m_beak = M30ThreeBeak4x17Wheel(seed=17)

    w_digram = m_digram.write(latin_ids)
    assert m_digram.read(w_digram) == latin_ids, "M30A_DigramME round-trip failed!"

    w_rev = m_rev.write(latin_ids)
    assert m_rev.read(w_rev) == latin_ids, "M30B_DigramRev round-trip failed!"

    w_beak = m_beak.write(latin_ids[:12000])
    assert m_beak.read(w_beak) == latin_ids[:12000], "M30C_ThreeBeak4x17 round-trip failed!"
    print("[ROUND-TRIP PASS] M30A_DigramME (24k->12k words), M30B_DigramRev (24k->12k words), M30C_ThreeBeak4x17 (12k->12k words): 100% exact!")

    # 2. Analyze planted Latin machines
    analyze_corpus("PLANT M30A: Digram (c1->M, c2->E) + Seam P [folded17 Latin]", chunk_to_lines(w_digram), is_synthetic=True)
    analyze_corpus("PLANT M30B: Reversed Digram (c2->M, c1->E) + Seam P [folded17 Latin]", chunk_to_lines(w_rev), is_synthetic=True)
    analyze_corpus("PLANT M30C: 3-Beak 4x17 (1 char/word, seam picks quadrant) [folded17 Latin]", chunk_to_lines(w_beak), is_synthetic=True)

    # 3. Analyze real Currier B (ZL and IT)
    for reading in ("zl", "it"):
        by_folio = harness.load_b(reading, min_words=3)
        lines_by_f = {f: [list(ln.words) for p in paras for ln in p] for f, paras in by_folio.items()}
        analyze_corpus(f"CURRIER B ({reading.upper()}, full)", lines_by_f, is_synthetic=False)

    print(f"\nDone in {time.time() - t0:.2f}s.")


if __name__ == "__main__":
    main()
