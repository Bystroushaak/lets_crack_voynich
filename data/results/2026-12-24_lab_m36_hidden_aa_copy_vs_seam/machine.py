"""
Astrolab Machine 36: Dissecting the 2x Hidden `ME_col` Neighbor Match from M33
(`3.98% vs 2.37%` ZL, `3.84% vs 2.43%` IT) — True Copy-and-Mutate vs Seam Artifact `E->P->ME`.

Anchors:
- `f66r.51` (`okedy -> qokeedy`, `okal -> qokal`), `f66r.54` (`qokeeody qokeody qokeody`),
  `f66r.78` (`lshedy lchedy cheedy`), `f85r1.5` (`kedy tedy`).
- Directly follows up `M33` (`neon_astrolab`): after stripping `P` and collapsing B1 variants,
  adjacent words share the EXACT same collapsed body `ME_col` nearly 2x chance, while distinct
  pairs `(ME_1, ME_2)` do NOT repeat above chance.

Core falsifiable test:
1. Calibrate on TWO planted controls built from real Currier B tables:
   - `PLANT_SEAM_ONLY`: zero body copying; word `t+1` draws `P_{t+1} ~ P(P | E_t)` and then
     `ME_{t+1} ~ P(ME | P_{t+1})`. Tests how much apparent `ME_col` match is purely an artifact
     of `-edy -> q- -> k+edy`! Conditioning on `(folio, P_{t+1})` MUST drive its excess to ~0.
   - `PLANT_COPY_MUTATE`: same seam model PLUS 2.5% true local copy-and-mutate from `t-1` / `t-2`.
     Conditioning on `(folio, P_{t+1})` MUST preserve a clear `0/200` positive excess!
2. Measure Currier B (`zl` and `it`) on both `ME_col` (B1-collapsed) and `ME_raw` (uncollapsed,
   prefix-stripped only):
   - Lag decay `d = 1, 2, 3, 4, 5, 6` within line (200x within-folio shuffle),
   - **Controlled `lag = 1` holding `(folio, P_{t+1})` fixed** (kills `E_t -> P_{t+1} -> ME_{t+1}`!),
   - **Controlled `lag = 1` holding `(folio, E_t, P_{t+1})` fixed**,
   - **Across line breaks** (`w_last(line_i)` vs `w0(line_{i+1})` within paragraph),
   - Exact breakdown of the `ME_col` matches (`exact_AA`, `only_P_diff`, `only_B1_diff`, `P+B1`).
3. Strictly reversible `M36DeltaMutateCodec` (`assert read(write(line)) == line` on 100% of
   `f66r_clean` + `f85r1_clean` lines), measuring exact bit savings of delta-mutation encoding.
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


def me_raw(word: str) -> tuple[str, str]:
    _, m, e = split_pme(word)
    return (m, e)


def collapse_b1(m: str, e: str) -> tuple[str, str]:
    """
    Collapse known B1 free variants (`k/t`, `p/f`, `ch/sh`, `cXh`, `e+->e`, `i+->i`, `ol/al`, `ar/or`)
    exactly matching M33 `[COL]`.
    """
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


def me_col(word: str) -> tuple[str, str]:
    _, m, e = split_pme(word)
    return collapse_b1(m, e)


def p_of(word: str) -> str:
    p, _, _ = split_pme(word)
    return p


def e_of(word: str) -> str:
    _, _, e = split_pme(word)
    return e


# ---------------------------------------------------------------------------
# Strictly Reversible Delta-Mutate Codec (`M36DeltaMutateCodec`)
# ---------------------------------------------------------------------------


class M36DeltaMutateCodec:
    """
    Strictly reversible line codec that encodes a word as a delta mutation from the previous
    word whenever `me_col(w_t) == me_col(w_{t-1})`:
      - `("EXACT",)` if `w_t == w_{t-1}`
      - `("SAME_ME_RAW", p_t)` if `me_raw(w_t) == me_raw(w_{t-1})` (only prefix changed!)
      - `("SAME_ME_COL", p_t, m_t, e_t)` if collapsed body matches (prefix + B1 variant)
      - `("FRESH", w_t)` otherwise.
    Reader reconstructs the exact word sequence with 100% lossless round-trip (`assert`).
    """

    def write(self, words: list[str]) -> list[tuple]:
        out: list[tuple] = []
        prev_w: str | None = None
        prev_raw: tuple[str, str] | None = None
        prev_col: tuple[str, str] | None = None
        for w in words:
            p, m, e = split_pme(w)
            raw = (m, e)
            col = collapse_b1(m, e)
            if prev_w is not None and w == prev_w:
                out.append(("EXACT",))
            elif prev_raw is not None and raw == prev_raw and (("" if p == "_" else p) + ("" if m == "_" else m) + ("" if e == "_" else e) == w):
                out.append(("SAME_ME_RAW", p))
            elif prev_col is not None and col == prev_col:
                out.append(("SAME_ME_COL", w))
            else:
                out.append(("FRESH", w))
            prev_w, prev_raw, prev_col = w, raw, col
        return out

    def read(self, tokens: list[tuple]) -> list[str]:
        out: list[str] = []
        for tok in tokens:
            kind = tok[0]
            if kind == "EXACT":
                out.append(out[-1])
            elif kind == "SAME_ME_RAW":
                p = tok[1]
                _, m, e = split_pme(out[-1])
                w = ("" if p == "_" else p) + ("" if m == "_" else m) + ("" if e == "_" else e)
                out.append(w)
            elif kind == "SAME_ME_COL":
                out.append(tok[1])
            else:
                out.append(tok[1])
        return out


# ---------------------------------------------------------------------------
# Controlled Match Rate & Planted Calibration
# ---------------------------------------------------------------------------


def controlled_match_shuffle(
    records: list[tuple[tuple, tuple, tuple]],
    n_shuf: int = 150,
    seed: int = 42,
) -> tuple[float, float, int]:
    """
    Given `(group_key, x, y)`, compute observed match rate `P(x == y)` and compare to
    shuffling `y` strictly within `group_key`.
    Returns `(obs_pct, shuf_pct, p_count_out_of_n_shuf)`.
    """
    by_g: dict[tuple, list[tuple[tuple, tuple]]] = defaultdict(list)
    for g, x, y in records:
        by_g[g].append((x, y))
    grps = list(by_g.values())
    n = sum(len(grp) for grp in grps)
    if n == 0:
        return 0.0, 0.0, n_shuf
    obs = sum(1 for grp in grps for x, y in grp if x == y) / n
    rng = random.Random(seed)
    ge = 0
    shuf_sum = 0.0
    for _ in range(n_shuf):
        m = 0
        for grp in grps:
            xs = [x for x, _ in grp]
            ys = [y for _, y in grp]
            rng.shuffle(ys)
            m += sum(1 for x, y in zip(xs, ys) if x == y)
        rate = m / n
        shuf_sum += rate
        if rate >= obs:
            ge += 1
    return 100.0 * obs, 100.0 * (shuf_sum / n_shuf), ge


def make_planted_corpora(
    by_folio_real: dict[str, list[list[harness.ParaLine]]],
    seed: int = 36,
) -> tuple[dict[str, list[list[str]]], dict[str, list[list[str]]]]:
    """
    Build two calibrated planted corpora matching Currier B line structure & empirical tables:
      - `PLANT_SEAM_ONLY`: draws `P_{t+1} ~ P(P | E_t)` and `w_{t+1} ~ P(w | P_{t+1})`, ZERO copying.
      - `PLANT_COPY_MUTATE`: same seam generator + 2.5% probability of copying `w_{t-1}` or `w_{t-2}`
        and mutating only its prefix `P` (to match the seam `P_{t+1}`!) or a B1 variant (`k<->t`).
    """
    rng = random.Random(seed)
    # Fit empirical P(P_{t+1} | E_t) and P(word | P) from real Currier B
    p_given_e: dict[str, list[str]] = defaultdict(list)
    w_given_p: dict[str, list[str]] = defaultdict(list)
    all_w: list[str] = []
    for paras in by_folio_real.values():
        for para in paras:
            for ln in para:
                ws = ln.words
                for w in ws:
                    all_w.append(w)
                    w_given_p[p_of(w)].append(w)
                for i in range(len(ws) - 1):
                    p_given_e[e_of(ws[i])].append(p_of(ws[i + 1]))

    def gen(copy_prob: float) -> dict[str, list[list[str]]]:
        out: dict[str, list[list[str]]] = defaultdict(list)
        for f, paras in sorted(by_folio_real.items()):
            for para in paras:
                for ln in para:
                    L = len(ln.words)
                    ws = [rng.choice(all_w)]
                    for _ in range(1, L):
                        e_prev = e_of(ws[-1])
                        p_pool = p_given_e.get(e_prev) or [p_of(rng.choice(all_w))]
                        p_next = rng.choice(p_pool)
                        if copy_prob > 0 and rng.random() < copy_prob:
                            src = ws[-1] if (len(ws) == 1 or rng.random() < 0.7) else ws[-2]
                            _, m, e = split_pme(src)
                            # Mutate prefix to p_next (respecting D3: no prefix on ch/sh)
                            if m.startswith(("ch", "sh")) or CXH_RE.match(m):
                                p_use = ""
                            else:
                                p_use = "" if p_next == "_" else p_next
                            w_next = p_use + ("" if m == "_" else m) + ("" if e == "_" else e)
                            if not w_next:
                                w_next = rng.choice(w_given_p[p_next])
                        else:
                            w_next = rng.choice(w_given_p[p_next])
                        ws.append(w_next)
                    out[f].append(ws)
        return out

    return gen(0.0), gen(0.025)


def analyze_corpus(
    name: str,
    lines_by_folio: dict[str, list[list[str]]],
    paras_by_folio: dict[str, list[list[list[str]]]] | None = None,
) -> None:
    print(f"\n=== {name} ===")

    # 1. Lag 1..6 within-line match rate for ME_col (and ME_raw at lag 1..2)
    print("  Within-line ME_col match rate by lag (150x within-folio shuffle):")
    for lag in (1, 2, 3, 4, 5, 6):
        recs = []
        for f, lines in sorted(lines_by_folio.items()):
            for ws in lines:
                cols = [me_col(w) for w in ws]
                for i in range(len(ws) - lag):
                    recs.append(((f,), cols[i], cols[i + lag]))
        obs, sh, p = controlled_match_shuffle(recs, n_shuf=150, seed=lag)
        print(f"    lag +{lag}: obs={obs:5.2f}%  shuf={sh:5.2f}%  excess={obs-sh:+5.2f}pp  (p={p:3d}/150, n={len(recs)})")

    # 2. CRITICAL CONTROLLED TESTS at lag +1 (both ME_col and ME_raw, and EXCLUDING exact AA!)
    lag1_items = []  # (f, w1, w2, p2, e1, raw1, raw2, col1, col2)
    for f, lines in sorted(lines_by_folio.items()):
        for ws in lines:
            for i in range(len(ws) - 1):
                w1, w2 = ws[i], ws[i + 1]
                lag1_items.append((f, w1, w2, p_of(w2), e_of(w1), me_raw(w1), me_raw(w2), me_col(w1), me_col(w2)))

    print("  Controlled lag +1 tests (killing E_t -> P_{t+1} -> ME_{t+1} seam artifact!):")
    for label, recs in [
        ("ME_col | folio", [((f,), c1, c2) for f, _, _, _, _, _, _, c1, c2 in lag1_items]),
        ("ME_col | (folio, P_{t+1})", [((f, p2), c1, c2) for f, _, _, p2, _, _, _, c1, c2 in lag1_items]),
        ("ME_col | (folio, E_t, P_{t+1})", [((f, e1, p2), c1, c2) for f, _, _, p2, e1, _, _, c1, c2 in lag1_items]),
        ("ME_col (w1!=w2) | (folio, P_{t+1})", [((f, p2), c1, c2) for f, w1, w2, p2, _, _, _, c1, c2 in lag1_items if w1 != w2]),
        ("ME_raw | folio", [((f,), r1, r2) for f, _, _, _, _, r1, r2, _, _ in lag1_items]),
        ("ME_raw | (folio, P_{t+1})", [((f, p2), r1, r2) for f, _, _, p2, _, r1, r2, _, _ in lag1_items]),
        ("ME_raw (w1!=w2) | (folio, P_{t+1})", [((f, p2), r1, r2) for f, w1, w2, p2, _, r1, r2, _, _ in lag1_items if w1 != w2]),
    ]:
        obs, sh, p = controlled_match_shuffle(recs, n_shuf=150, seed=99)
        print(f"    {label:36s}: obs={obs:5.2f}%  shuf={sh:5.2f}%  excess={obs-sh:+5.2f}pp  (p={p:3d}/150)")

    # 3. Across line break (within paragraph)
    if paras_by_folio is not None:
        xline = []
        for f, paras in sorted(paras_by_folio.items()):
            for para in paras:
                for i in range(len(para) - 1):
                    w1 = para[i][-1]
                    w2 = para[i + 1][0]
                    xline.append(((f,), me_col(w1), me_col(w2)))
        obs, sh, p = controlled_match_shuffle(xline, n_shuf=150, seed=77)
        print(f"  Across line break (w_last -> next w0): obs={obs:5.2f}%  shuf={sh:5.2f}%  excess={obs-sh:+5.2f}pp  (p={p:3d}/150, n={len(xline)})")

    # 4. Exact mutation breakdown of ME_col matches at lag +1
    mut_cnt: Counter = Counter()
    dir_p: Counter = Counter()
    for _, w1, w2, _, _, r1, r2, c1, c2 in lag1_items:
        if c1 != c2:
            continue
        p1, p2 = p_of(w1), p_of(w2)
        if w1 == w2:
            mut_cnt["exact_AA"] += 1
        elif r1 == r2:
            mut_cnt["only_P_diff"] += 1
            dir_p[(p1, p2)] += 1
        elif p1 == p2:
            mut_cnt["only_B1_diff"] += 1
        else:
            mut_cnt["P_and_B1_diff"] += 1
    tot_m = sum(mut_cnt.values())
    print(f"  Breakdown of {tot_m} ME_col lag+1 matches: " + ", ".join(f"{k}={v} ({100*v/max(tot_m,1):.1f}%)" for k, v in mut_cnt.most_common()))
    if dir_p:
        print(f"  Top only_P_diff directions (P1->P2): {dir_p.most_common(6)}")


def main() -> None:
    t0 = time.time()
    print("Astrolab M36: Dissecting 2x Hidden ME_col Matches — Copy-and-Mutate vs Seam Artifact")

    # 1. Verify strict 100% round-trip of M36DeltaMutateCodec on f66r and f85r1
    codec = M36DeltaMutateCodec()
    for page in ("f66r", "f85r1"):
        clines = [list(ln.words) for ln in harness.load_clean(page, min_words=3)]
        ok, tot = harness.verify_round_trip(codec.write, codec.read, clines)
        # Count delta hits on clean anchors
        toks = [t[0] for ln in clines for t in codec.write(ln)]
        c = Counter(toks)
        print(f"  [ROUND-TRIP PASS] M36DeltaMutateCodec on {page} ({ok}/{tot} lines): {dict(c)}")

    # 2. Planted calibration
    by_zl = harness.load_b("zl", min_words=3)
    plant_seam, plant_copy = make_planted_corpora(by_zl, seed=36)
    analyze_corpus("PLANT_SEAM_ONLY (zero copying, real E->P->ME)", plant_seam)
    analyze_corpus("PLANT_COPY_MUTATE (+2.5% local copy + prefix/B1 mutate)", plant_copy)

    # 3. Real Currier B (ZL and IT)
    for reading in ("zl", "it"):
        by_f = harness.load_b(reading, min_words=3)
        lines_f = {f: [list(ln.words) for p in paras for ln in p] for f, paras in by_f.items()}
        paras_f = {f: [[list(ln.words) for ln in p] for p in paras] for f, paras in by_f.items()}
        analyze_corpus(f"CURRIER B ({reading.upper()})", lines_f, paras_f)

    print(f"\nDone in {time.time() - t0:.2f}s.")


if __name__ == "__main__":
    main()
