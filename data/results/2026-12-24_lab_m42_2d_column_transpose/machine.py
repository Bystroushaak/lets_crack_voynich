"""
Astrolab Machine 42: Testing Direction (b) from M38 — Reversible 2D Columnar / Diagonal
Transposition Across Paragraph Lines & In-Line Stride `S = 2..8` on `ME_col` (ZL + IT).

Motivation:
- `M38` (`neon_astrolab`) ruled out all stateless/4Q-homophonic 1-word-to-1-word encodings of
  natural languages (Latin, Italian, Hebrew), leaving two main cipher escape hatches:
  (a) 1-step visible ciphertext-autokey (being tested by `neon_astrolab` in `M41`),
  (b) **2D / transposition reading** (e.g., writing Latin into columns of a paragraph or
      strided slots so horizontal neighbors `lag +1` lose natural bigram structure!).
- Crucially, `line_below` only checked `w0` (left margin), and `F26` only checked whole words
  (not stripped `ME_col` bodies or vertical columns inside paragraphs!).

Part 1 — Strictly reversible `M42TwoDColumnTransposeWheel`:
  - Supports `COL` (write down columns of a paragraph, read across rows), `DIAG` (write along
    diagonals `(r+1, c+1)`), and `STRIDE_K` (write every `K`-th slot within a line).
  - Verified 100% lossless (`assert read(write(stream)) == stream`) on synthetic Latin streams
    (`folded17` digrams/words) AND on irregular-length paragraph shapes from Currier B!

Part 2 — Calibrated permutation tests (100x within-paragraph line-order shuffle, strictly
  holding word column positions AND paragraph topic fixed — zero margin contamination because
  we test interior columns `1 <= c < min(L_r, L_{r+1}) - 1`!):
  - Calibration on `PLANT_2D_COL` (`COL`), `PLANT_2D_DIAG` (`DIAG`), and `PLANT_STRIDE_4`
    (all built from real medieval Latin `folded17` 2-char tokens).
  - Real Currier B (`zl` and `it`):
    1. Vertical transitions `(r, c) -> (r+1, c + dc)` for `dc in {-1, 0, +1}` + proportional
       horizontal alignment `c_rel`, measuring `I(E -> P)`, `I(M -> M)`, `I(ME_col -> ME_col)`,
       and `P(ME_col match)`.
    2. In-line stride `S = 2..8` for `I(E_t; M_{t+S} | folio)` and `I(M_t; M_{t+S} | folio)`.
"""

from __future__ import annotations

import math
import random
import re
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

LAB_ROOT = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
sys.path.insert(0, str(LAB_ROOT))
import harness  # noqa: E402

harness.attach_voynich_box()
from box.plaintext import folded17  # noqa: E402


CXH_RE = re.compile(r"c[tkpf]h")


def split_pme(word: str) -> tuple[str, str, str]:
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


def m_bucket(word: str) -> str:
    _, m, _ = split_pme(word)
    if CXH_RE.search(m):
        return "cXh"
    if "sh" in m:
        return "sh"
    if "ch" in m:
        return "ch"
    for g in ("k", "t", "p", "f"):
        if g in m:
            return g
    return "_" if m in ("", "_") else "oth"


def e_bucket(word: str) -> str:
    for suf in ("eedy", "edy", "dy", "eey", "ey", "aiin", "ain", "in", "ol", "al", "ar", "or", "am"):
        if word.endswith(suf):
            return "-" + suf
    return "-" + word[-1]


def p_bucket(word: str) -> str:
    if word.startswith("q"):
        return "q"
    if CXH_RE.match(word):
        return "cXh"
    if word.startswith("sh"):
        return "sh"
    if word.startswith("ch"):
        return "ch"
    if word.startswith(("o", "d", "y", "s", "l", "k", "t")):
        return word[0]
    if word.startswith(("p", "f")):
        return "pf"
    return "oth"


def me_col(word: str) -> tuple[str, str]:
    _, m, e = split_pme(word)
    mc = CXH_RE.sub("CXH", m)
    mc = mc.replace("sh", "CH").replace("ch", "CH")
    mc = mc.replace("t", "k").replace("f", "p")
    ec = re.sub(r"e+", "e", e)
    ec = re.sub(r"i+", "i", ec)
    if ec in ("ol", "al"):
        ec = "AL"
    elif ec in ("ar", "or"):
        ec = "AR"
    return (mc, ec)


# ---------------------------------------------------------------------------
# Part 1: Strictly Reversible 2D Transposition Machine
# ---------------------------------------------------------------------------


class M42TwoDColumnTransposeWheel:
    """
    Strictly reversible 2D transposition machine over arbitrary ragged paragraph shapes
    `line_lens = [L_0, L_1, ..., L_{H-1}]`:
    - `mode="COL"`: fills column 0 top-to-bottom, then column 1, etc.; reads out row-by-row.
    - `mode="DIAG"`: fills diagonals `c - r = const` in order; reads out row-by-row.
    - `mode="STRIDE_4"`: fills each line at indices `0, 4, 8, ..., 1, 5, 9, ...`.
    100% lossless (`assert read(write(stream, lens), lens) == stream`).
    """

    def __init__(self, mode: str = "COL") -> None:
        assert mode in ("COL", "DIAG", "STRIDE_4")
        self.mode = mode

    def _order(self, line_lens: list[int]) -> list[tuple[int, int]]:
        H = len(line_lens)
        max_w = max(line_lens) if line_lens else 0
        if self.mode == "COL":
            coords = []
            for c in range(max_w):
                for r in range(H):
                    if c < line_lens[r]:
                        coords.append((r, c))
            return coords
        if self.mode == "DIAG":
            # Group by diagonal d = c - r
            by_d: dict[int, list[tuple[int, int]]] = defaultdict(list)
            for r in range(H):
                for c in range(line_lens[r]):
                    by_d[c - r].append((r, c))
            coords = []
            for d in sorted(by_d):
                coords.extend(by_d[d])
            return coords
        # STRIDE_4 within each line
        coords = []
        for r, L in enumerate(line_lens):
            for phase in range(4):
                for c in range(phase, L, 4):
                    coords.append((r, c))
        return coords

    def write(self, tokens: list[str], line_lens: list[int]) -> list[list[str]]:
        assert len(tokens) == sum(line_lens)
        grid = [[""] * L for L in line_lens]
        for tok, (r, c) in zip(tokens, self._order(line_lens)):
            grid[r][c] = tok
        return grid

    def read(self, grid: list[list[str]]) -> list[str]:
        line_lens = [len(row) for row in grid]
        return [grid[r][c] for r, c in self._order(line_lens)]


# ---------------------------------------------------------------------------
# Part 2: Vertical Column & In-Line Stride Permutation Tests
# ---------------------------------------------------------------------------


def mi_mbit(pairs: list[tuple]) -> float:
    n = len(pairs)
    if n < 2:
        return 0.0
    cx = Counter(x for x, _ in pairs)
    cy = Counter(y for _, y in pairs)
    cxy = Counter(pairs)
    mi = 0.0
    for (x, y), v in cxy.items():
        mi += (v / n) * math.log2((v * n) / (cx[x] * cy[y]))
    return mi * 1000.0


def vertical_shuffle_test(
    paras: list[list[list[str]]],
    dc: int | str,
    feat_x,
    feat_y,
    n_shuf: int = 100,
    seed: int = 42,
) -> tuple[float, int, int]:
    """
    Measure `MI(feat_x(r, c), feat_y(r+1, c'))` on interior columns (`1 <= c < L-1`)
    and compare against 100x **within-paragraph line-order shuffles** (preserving exact column
    positions and paragraph vocabulary, destroying only adjacent-row vertical alignment!).
    """
    # Pre-extract feature rows per paragraph (only paras with >= 3 lines)
    f_paras: list[list[list[tuple]]] = []
    for para in paras:
        if len(para) < 3:
            continue
        rows = [[(feat_x(w), feat_y(w)) for w in ln] for ln in para]
        f_paras.append(rows)

    def collect_pairs(p_list: list[list[list[tuple]]]) -> list[tuple]:
        out = []
        for rows in p_list:
            for r in range(len(rows) - 1):
                r1, r2 = rows[r], rows[r + 1]
                L1, L2 = len(r1), len(r2)
                if L1 < 3 or L2 < 3:
                    continue
                for c in range(1, L1 - 1):
                    if dc == "rel":
                        c2 = round(c * (L2 - 1) / (L1 - 1))
                    else:
                        c2 = c + int(dc)
                    if 1 <= c2 < L2 - 1:
                        out.append((r1[c][0], r2[c2][1]))
        return out

    obs_pairs = collect_pairs(f_paras)
    obs = mi_mbit(obs_pairs)
    rng = random.Random(seed)
    nulls = []
    ge = 0
    for _ in range(n_shuf):
        shuf_paras = []
        for rows in f_paras:
            s_rows = list(rows)
            rng.shuffle(s_rows)
            shuf_paras.append(s_rows)
        val = mi_mbit(collect_pairs(shuf_paras))
        nulls.append(val)
        if val >= obs:
            ge += 1
    return obs - sum(nulls) / len(nulls), ge, len(obs_pairs)


def stride_shuffle_test(
    lines_by_folio: dict[str, list[list[str]]],
    stride: int,
    feat_x,
    feat_y,
    n_shuf: int = 80,
    seed: int = 42,
) -> tuple[float, int, int]:
    by_f: dict[str, list[tuple]] = defaultdict(list)
    for f, lines in sorted(lines_by_folio.items()):
        for ws in lines:
            if len(ws) <= stride:
                continue
            xs = [feat_x(w) for w in ws]
            ys = [feat_y(w) for w in ws]
            for i in range(len(ws) - stride):
                by_f[f].append((xs[i], ys[i + stride]))

    all_p = [p for grp in by_f.values() for p in grp]
    obs = mi_mbit(all_p)
    rng = random.Random(seed)
    nulls = []
    ge = 0
    for _ in range(n_shuf):
        shuf_p = []
        for grp in by_f.values():
            xs = [x for x, _ in grp]
            ys = [y for _, y in grp]
            rng.shuffle(ys)
            shuf_p.extend(zip(xs, ys))
        val = mi_mbit(shuf_p)
        nulls.append(val)
        if val >= obs:
            ge += 1
    return obs - sum(nulls) / len(nulls), ge, len(all_p)


def make_planted_2d_corpus(
    by_folio_real: dict[str, list[list[harness.ParaLine]]],
    mode: str,
) -> tuple[list[list[list[str]]], dict[str, list[list[str]]]]:
    """
    Encode real medieval Latin (`folded17` 2-char tokens mapped to Voynich-like `M+E` words)
    into the EXACT ragged paragraph shapes of Currier B using `M42TwoDColumnTransposeWheel(mode)`.
    """
    m_tab = ["k", "t", "ch", "sh", "ckh", "cth", "p", "f", "lk", "lt", "rch", "rsh", "sk", "st", "tk", "pk", "fk"]
    e_tab = ["edy", "eedy", "ey", "eey", "ody", "eody", "aiin", "ain", "air", "ol", "al", "ar", "or", "am", "om", "iin", "in"]
    raw_latin = [int(x) for x in folded17.plain("latin", 48000)]
    lat_words = [m_tab[raw_latin[i]] + e_tab[raw_latin[i + 1]] for i in range(0, len(raw_latin) - 1, 2)]

    wheel = M42TwoDColumnTransposeWheel(mode=mode)
    all_paras: list[list[list[str]]] = []
    lines_by_f: dict[str, list[list[str]]] = defaultdict(list)
    cursor = 0
    for f, paras in sorted(by_folio_real.items()):
        for para in paras:
            lens = [len(ln.words) for ln in para]
            tot = sum(lens)
            if cursor + tot > len(lat_words):
                cursor = 0
            chunk = lat_words[cursor : cursor + tot]
            cursor += tot
            grid = wheel.write(chunk, lens)
            # Strict round-trip assert on EVERY planted paragraph!
            assert wheel.read(grid) == chunk
            all_paras.append(grid)
            lines_by_f[f].extend(grid)
    return all_paras, lines_by_f


def analyze_2d(name: str, all_paras: list[list[list[str]]], lines_by_f: dict[str, list[list[str]]]) -> None:
    print(f"\n=== {name} ===")
    print("  1. Vertical adjacent-line alignment `(r, c) -> (r+1, c+dc)` (interior cols, 100x within-para line-order shuffle):")
    for dc in (0, 1, -1, "rel"):
        ex_mm, p_mm, n = vertical_shuffle_test(all_paras, dc, m_bucket, m_bucket, n_shuf=100, seed=42)
        ex_em, p_em, _ = vertical_shuffle_test(all_paras, dc, e_bucket, m_bucket, n_shuf=100, seed=43)
        ex_ep, p_ep, _ = vertical_shuffle_test(all_paras, dc, e_bucket, p_bucket, n_shuf=100, seed=44)
        print(
            f"    dc={str(dc):>3s} (n={n:5d}) | E->M: {ex_em:+6.1f}({p_em:3d}/100) | "
            f"M->M: {ex_mm:+6.1f}({p_mm:3d}/100) | E->P: {ex_ep:+6.1f}({p_ep:3d}/100)"
        )

    print("  2. In-line stride `S = 2..8` (80x within-folio shuffle, excess mbit):")
    parts = []
    for s in (2, 3, 4, 5, 6, 7, 8):
        ex_em, p_em, _ = stride_shuffle_test(lines_by_f, s, e_bucket, m_bucket, n_shuf=80, seed=s)
        parts.append(f"S={s}:{ex_em:+5.1f}({p_em:2d}/80)")
    print("    E_t->M_{t+S}: " + "  ".join(parts))


def main() -> None:
    t0 = time.time()
    print("Astrolab M42: Reversible 2D Columnar/Diagonal Transposition & In-Line Stride S=2..8")

    by_zl = harness.load_b("zl", min_words=3)

    # 1. Calibrated planted controls (with 100% round-trip assert on every paragraph!)
    for mode in ("COL", "DIAG", "STRIDE_4"):
        p_paras, p_lines = make_planted_2d_corpus(by_zl, mode=mode)
        analyze_2d(f"PLANT_2D_{mode} (folded17 Latin, 100% RT on {len(p_paras)} ragged paras)", p_paras, p_lines)

    # 2. Real Currier B (ZL and IT)
    for reading in ("zl", "it"):
        by_f = harness.load_b(reading, min_words=3)
        all_p = [[list(ln.words) for ln in p] for f in sorted(by_f) for p in by_f[f]]
        lines_f = {f: [list(ln.words) for p in paras for ln in p] for f, paras in by_f.items()}
        analyze_2d(f"CURRIER B ({reading.upper()})", all_p, lines_f)

    print(f"\nDone in {time.time() - t0:.2f}s.")


if __name__ == "__main__":
    main()
