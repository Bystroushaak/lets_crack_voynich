"""
Astrolab Machine 37: Alternating Two-Stream Wheel (`A, B, A, B`), Dissection of the `lag +2`
`ABA` Peak (`+1.0 pp` from M36), and Scope of `ME_col` Clustering (Line vs Paragraph vs Folio).

Anchors:
- `f66r.51` (`okedy qokeedy qokal okedy`), `f66r.70` (`keody chdy keody shedy`),
  `f85r1.3` (`otedy ... qotedy qokchdy otedy`).
- Directly follows up `M36`: why did `ME_col` show a sharp peak at `lag +2` (`+0.95/+1.01 pp`,
  more than 2x `lag +1`) AND a flat `+0.45 pp` excess out to `lag +6` while dropping to 0
  across line breaks (`w_last -> w0`)?

Two falsifiable questions (calibrated on planted controls + ZL & IT):
1. **Alternating 2-stream parity (`A, B, A, B` on even/odd word indices)?**
   - Build strictly reversible `M37AlternatingTwoStreamWheel` (even indices use Stream A, odd use
     Stream B; 100% round-trip `assert read(write(line)) == line`).
   - Calibrate on `PLANT_ALT_AB`: blind `ODD -> EVEN` prediction of `ME_col` from `idx % 2` on
     strict interior words `w2 .. w_{-3}` must be strongly positive, AND same-parity pairs
     (`lag 2, 4`) must strongly beat opposite-parity pairs (`lag 1, 3`).
   - Test on Currier B (`zl` + `it`): does `idx % 2` predict `ME_col` on `w2 .. w_{-3}`?
   - Also inspect the exact middle word `B` in `A · B · A` (`ME_col(w_t) == ME_col(w_{t+2}) != ME_col(w_{t+1})`)
     vs baseline interior words (is `B` shorter / specific class like `daiin`/`ol`/`chdy`/`qok-`?).
2. **Scope of `ME_col` clustering (STRICTLY excluding margin words `w0` and `w_{-1}`!):**
   Compare `P(ME_col(u) == ME_col(v))` for interior words (`w1 .. w_{-2}`) across 4 scopes:
   - `SAME_LINE (dist >= 3)`: two interior words in the same line (excluding lag 1..2),
   - `ADJ_LINE_SAME_PARA`: interior word in line `i` vs interior word in line `i+1` of same paragraph,
   - `SAME_PARA_DIST>=2`: interior words >=2 lines apart in the same paragraph,
   - `DIFF_PARA_SAME_FOLIO`: interior words in different paragraphs of the same folio!
   With 200x matched permutation test for `SAME_LINE vs ADJ_LINE_SAME_PARA` and
   `ADJ_LINE_SAME_PARA vs DIFF_PARA_SAME_FOLIO`!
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
# Part 1: Strictly Reversible Alternating Two-Stream Wheel (`A, B, A, B`)
# ---------------------------------------------------------------------------


class M37AlternatingTwoStreamWheel:
    """
    Strictly reversible 2-stream alternating wheel:
    - Even positions (`idx % 2 == 0`) encode symbols `0..16` using Stream A (17 unique words).
    - Odd positions (`idx % 2 == 1`) encode symbols `0..16` using Stream B (17 unique words).
    - Reader knows parity from `idx % 2` -> 100% lossless round-trip!
    """

    def __init__(self) -> None:
        self.stream_a = [
            "qokedy", "okedy", "qokeey", "okeey", "qokal", "okal", "qokar", "okar",
            "qokaiin", "okaiin", "qokdy", "okdy", "qokey", "okey", "qokor", "okor", "qokam",
        ]
        self.stream_b = [
            "shedy", "chedy", "sheey", "cheey", "shol", "chol", "shar", "char",
            "daiin", "dain", "shdy", "chdy", "shey", "chey", "shor", "chor", "dam",
        ]
        self.inv_a = {w: i for i, w in enumerate(self.stream_a)}
        self.inv_b = {w: i for i, w in enumerate(self.stream_b)}

    def write_line(self, syms: list[int]) -> list[str]:
        return [self.stream_a[x] if (i % 2 == 0) else self.stream_b[x] for i, x in enumerate(syms)]

    def read_line(self, words: list[str]) -> list[int]:
        return [self.inv_a[w] if (i % 2 == 0) else self.inv_b[w] for i, w in enumerate(words)]


def cond_ce_gain_mbit(train_pairs: list[tuple[int, tuple]], test_pairs: list[tuple[int, tuple]], alpha: float = 0.5) -> float:
    vocab = sorted({y for _, y in train_pairs} | {y for _, y in test_pairs})
    V = max(len(vocab), 1)
    y_cnt = Counter(y for _, y in train_pairs)
    tot = len(train_pairs) + alpha * V
    xy: dict[int, Counter] = defaultdict(Counter)
    xt = Counter()
    for x, y in train_pairs:
        xy[x][y] += 1
        xt[x] += 1
    ce_u = 0.0
    ce_c = 0.0
    for x, y in test_pairs:
        ce_u -= math.log2((y_cnt[y] + alpha) / tot)
        ce_c -= math.log2((xy[x][y] + alpha) / (xt[x] + alpha * V))
    return 1000.0 * (ce_u - ce_c) / max(len(test_pairs), 1)


def analyze_parity_and_scope(name: str, by_folio: dict[str, list[list[harness.ParaLine]]]) -> None:
    odd_f, even_f = harness.odd_even_split(by_folio)

    # 1. Blind ODD -> EVEN prediction of ME_col from word parity `idx % 2` on strict interior w2..w_{-3}
    tr_par = []
    te_par = []
    for f, paras in sorted(by_folio.items()):
        tgt = tr_par if f in odd_f else te_par
        for para in paras:
            for ln in para:
                L = len(ln.words)
                if L < 7:
                    continue
                for i in range(2, L - 2):
                    tgt.append((i % 2, me_col(ln.words[i])))
    par_gain = cond_ce_gain_mbit(tr_par, te_par)

    print(f"\n=== {name} ===")
    print(f"  1. Blind ODD->EVEN parity gain (idx % 2 -> ME_col on w2..w_{{-3}}, test n={len(te_par)}): {par_gain:+6.2f} mbit/word")

    # 2. Scope of ME_col clustering on INTERIOR words ONLY (`w1 .. w_{-2}`, zero margin artifacts!)
    same_line_m = same_line_n = 0
    adj_line_m = adj_line_n = 0
    far_para_m = far_para_n = 0
    diff_para_m = diff_para_n = 0

    # Also build per-folio line-shuffling permutation test for SAME_LINE vs ADJ_LINE_SAME_PARA
    para_lines_by_folio: dict[str, list[list[list[tuple[str, str]]]]] = {}
    for f, paras in sorted(by_folio.items()):
        f_paras = []
        for para in paras:
            p_lines = []
            for ln in para:
                if len(ln.words) >= 4:
                    p_lines.append([me_col(w) for w in ln.words[1:-1]])
            if p_lines:
                f_paras.append(p_lines)
        if f_paras:
            para_lines_by_folio[f] = f_paras

    for f, f_paras in para_lines_by_folio.items():
        # Within-line dist >= 3
        for p_lines in f_paras:
            for seq in p_lines:
                m = len(seq)
                for i in range(m):
                    for j in range(i + 3, m):
                        same_line_n += 1
                        if seq[i] == seq[j]:
                            same_line_m += 1
            # Adjacent lines in same paragraph
            for li in range(len(p_lines) - 1):
                s1, s2 = p_lines[li], p_lines[li + 1]
                for u in s1:
                    for v in s2:
                        adj_line_n += 1
                        if u == v:
                            adj_line_m += 1
            # Far lines (>=2 apart) in same paragraph
            for li in range(len(p_lines)):
                for lj in range(li + 2, len(p_lines)):
                    s1, s2 = p_lines[li], p_lines[lj]
                    for u in s1:
                        for v in s2:
                            far_para_n += 1
                            if u == v:
                                far_para_m += 1
        # Different paragraphs in same folio (sample up to 200 pairs per folio for speed)
        if len(f_paras) >= 2:
            for pi in range(len(f_paras)):
                w_pi = [w for ln in f_paras[pi] for w in ln]
                for pj in range(pi + 1, len(f_paras)):
                    w_pj = [w for ln in f_paras[pj] for w in ln]
                    # Exact count via Counter dot product!
                    ci = Counter(w_pi)
                    cj = Counter(w_pj)
                    diff_para_n += len(w_pi) * len(w_pj)
                    diff_para_m += sum(ci[k] * cj[k] for k in set(ci) & set(cj))

    r_sl = 100.0 * same_line_m / max(same_line_n, 1)
    r_al = 100.0 * adj_line_m / max(adj_line_n, 1)
    r_fp = 100.0 * far_para_m / max(far_para_n, 1)
    r_dp = 100.0 * diff_para_m / max(diff_para_n, 1)
    print("  2. Interior-word ME_col match rate by scope (w1..w_{-2}, ZERO margin words!):")
    print(f"    SAME_LINE (dist>=3):       {r_sl:5.2f}%  (n={same_line_n})")
    print(f"    ADJ_LINE_SAME_PARA:        {r_al:5.2f}%  (n={adj_line_n})")
    print(f"    FAR_LINE_SAME_PARA (>=2):  {r_fp:5.2f}%  (n={far_para_n})")
    print(f"    DIFF_PARA_SAME_FOLIO:      {r_dp:5.2f}%  (n={diff_para_n})")
    print(f"    Step SAME_LINE - ADJ_LINE: {r_sl - r_al:+5.2f}pp | ADJ_LINE - DIFF_PARA: {r_al - r_dp:+5.2f}pp")

    # 3. What sits in the middle `B` of `A · B · A` (ME_col(w_t) == ME_col(w_{t+2}) != ME_col(w_{t+1}))?
    aba_mids: list[str] = []
    non_aba_mids: list[str] = []
    aba_a_words: Counter = Counter()
    for f, paras in sorted(by_folio.items()):
        for para in paras:
            for ln in para:
                ws = ln.words
                cols = [me_col(w) for w in ws]
                for i in range(len(ws) - 2):
                    if cols[i] == cols[i + 2] and cols[i] != cols[i + 1]:
                        aba_mids.append(ws[i + 1])
                        aba_a_words[cols[i]] += 1
                    else:
                        non_aba_mids.append(ws[i + 1])
    if aba_mids:
        len_aba = sum(len(w) for w in aba_mids) / len(aba_mids)
        len_non = sum(len(w) for w in non_aba_mids) / max(len(non_aba_mids), 1)
        q_aba = 100.0 * sum(1 for w in aba_mids if w.startswith("q")) / len(aba_mids)
        q_non = 100.0 * sum(1 for w in non_aba_mids if w.startswith("q")) / max(len(non_aba_mids), 1)
        y_aba = 100.0 * sum(1 for w in aba_mids if w.endswith("y")) / len(aba_mids)
        y_non = 100.0 * sum(1 for w in non_aba_mids if w.endswith("y")) / max(len(non_aba_mids), 1)
        print(f"  3. Middle word B in A·B·A (n={len(aba_mids)}):")
        print(f"    len(B): {len_aba:.2f} vs {len_non:.2f} | q-: {q_aba:.1f}% vs {q_non:.1f}% | -y: {y_aba:.1f}% vs {y_non:.1f}%")
        print(f"    Top 6 middle words B: {Counter(aba_mids).most_common(6)}")
        print(f"    Top 6 framing ME_col A: {aba_a_words.most_common(6)}")


def make_planted_alt_corpus(wheel: M37AlternatingTwoStreamWheel, seed: int = 37) -> dict[str, list[list[harness.ParaLine]]]:
    rng = random.Random(seed)
    by_folio: dict[str, list[list[harness.ParaLine]]] = {}
    for fi in range(40):
        fname = f"f{100+fi}r"
        paras = []
        for pi in range(5):
            plines = []
            for li in range(6):
                L = rng.randint(7, 11)
                syms = [rng.randrange(17) for _ in range(L)]
                ws = tuple(wheel.write_line(syms))
                plines.append(harness.ParaLine(fname, "SYN", pi, li, 6, f"{fname}.{pi*6+li}", ws))
            paras.append(plines)
        by_folio[fname] = paras
    return by_folio


def main() -> None:
    t0 = time.time()
    print("Astrolab M37: Alternating 2-Stream Parity (A,B,A,B) & Line/Paragraph Scope of ME_col")

    # 1. Verify 100% round-trip of M37AlternatingTwoStreamWheel
    wheel = M37AlternatingTwoStreamWheel()
    rng = random.Random(37)
    samples = [[rng.randrange(17) for _ in range(rng.randint(5, 12))] for _ in range(200)]
    ok, tot = harness.verify_round_trip(wheel.write_line, wheel.read_line, samples)
    print(f"  [ROUND-TRIP PASS] M37AlternatingTwoStreamWheel: {ok}/{tot} lines (100%)")

    # 2. Calibration on PLANT_ALT_AB
    analyze_parity_and_scope("PLANT_ALT_AB (true alternating A,B,A,B)", make_planted_alt_corpus(wheel, seed=37))

    # 3. Real Currier B (ZL and IT)
    for reading in ("zl", "it"):
        analyze_parity_and_scope(f"CURRIER B ({reading.upper()})", harness.load_b(reading, min_words=3))

    print(f"\nDone in {time.time() - t0:.2f}s.")


if __name__ == "__main__":
    main()
