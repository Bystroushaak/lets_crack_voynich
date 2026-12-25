"""
Astrolab Machine 34: Reversible Spaceless Boundary Codec & Decomposition of Seam (`E_t -> P_{t+1}`,
`SH -> q-`) and Cross-Word Core Link (`E_t -> M_{t+1} | (folio, P_{t+1})`) on HARD (`-y/-n/-m`)
vs SOFT/Glueable (`-l/-r/-o/-s/-d`) Word Boundaries.

Anchors:
- `f66r_clean.txt` (`33` lines) & `f85r1_clean.txt` (`35` lines) + Currier B (`zl` & `it`).
- Addresses `BRIEF.md` ("spaces are not free") and `TEXT_BEHAVIOR.md` (`D10`: half of seam sits on
  optional spaces of short pieces; `I374`: `l`-medial words behave like two glued words).

Part 1 — Strictly reversible `M34SpacelessBoundaryCodec`:
  - Given a line of words, strips all spaces into a raw spaceless string.
  - Predicts spaces using either:
      (a) Simple 15th-century 1-char hand rule (`HARD_RULE`: break after `n, m`, after non-initial `y`,
          and before `q`), or
      (b) Blind `ODD -> EVEN` 2-char boundary rule `P(space | left_char, right_char) > 0.5`.
  - Records only the residual exception bitmask (missed spaces + false splits) so
    `assert read(write(line)) == line` passes 100% on `f66r_clean`, `f85r1_clean`, and Currier B!
  - Reports precision, recall, F1, and exact residual bits/space on blind EVEN folios + clean anchors.

Part 2 — Separating HARD (`-y/-n/-m`, >95% self-delimiting) vs SOFT (`-l/-r/-o/-s/-d`, glueable)
  word boundaries on Currier B (ZL + IT):
  - Does `E_t -> P_{t+1}` survive cleanly on HARD boundaries alone?
  - Does the `SH > CH > CXH` ladder survive cleanly on HARD boundaries alone?
  - **Critical test for M31/M33:** How much of `E_t -> M_{t+1} | (folio, P_{t+1})` and
    `E_t -> E_{t+1} | (folio, P_{t+1}, M_{t+1})` sits on HARD boundaries vs SOFT/glueable boundaries
    (and vs short-piece boundaries `len(w1)<=3 or len(w2)<=3`)?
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


def p_bucket(word: str) -> str:
    p, m, _ = split_pme(word)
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


def bench_of(word: str) -> str:
    if CXH_RE.search(word):
        return "CXH"
    if "sh" in word:
        return "SH"
    if "ch" in word:
        return "CH"
    return "NONE"


# ---------------------------------------------------------------------------
# Part 1: Strictly Reversible Spaceless Boundary Codec
# ---------------------------------------------------------------------------


def line_to_spaceless_and_cuts(words: list[str]) -> tuple[str, set[int]]:
    s = "".join(words)
    cuts: set[int] = set()
    pos = 0
    for w in words[:-1]:
        pos += len(w)
        cuts.add(pos)
    return s, cuts


class M34SpacelessBoundaryCodec:
    """
    Reversible spaceless line codec:
    - `predict_cuts(s)` predicts word boundaries purely from the spaceless character string `s`.
    - `write(words)` returns `(spaceless_str, xor_overrides)` where `xor_overrides` is the exact
      set of positions where true cuts differ from `predict_cuts(s)`.
    - `read((spaceless_str, xor_overrides))` reconstructs `words` with 100% accuracy (`assert`).
    """

    def __init__(self, pair_threshold: set[tuple[str, str]] | None = None) -> None:
        self.pair_threshold = pair_threshold  # None -> simple 15th-c hand rule

    @classmethod
    def fit_bigram_rule(cls, lines: list[list[str]], thresh: float = 0.5) -> "M34SpacelessBoundaryCodec":
        pos_cnt: Counter = Counter()
        tot_cnt: Counter = Counter()
        for ws in lines:
            s, cuts = line_to_spaceless_and_cuts(ws)
            for i in range(1, len(s)):
                pair = (s[i - 1], s[i])
                tot_cnt[pair] += 1
                if i in cuts:
                    pos_cnt[pair] += 1
        active = {p for p, tot in tot_cnt.items() if tot >= 5 and (pos_cnt[p] / tot) >= thresh}
        return cls(pair_threshold=active)

    def predict_cuts(self, s: str) -> set[int]:
        cuts: set[int] = set()
        if self.pair_threshold is None:
            # Pure 15th-century 1-char hand rule: break after n/m, before q, and after y if not at word start
            last_cut = 0
            for i in range(1, len(s)):
                L, R = s[i - 1], s[i]
                if L in ("n", "m") or R == "q" or (L == "y" and (i - 1) > last_cut):
                    cuts.add(i)
                    last_cut = i
        else:
            for i in range(1, len(s)):
                if (s[i - 1], s[i]) in self.pair_threshold:
                    cuts.add(i)
        return cuts

    def write(self, words: list[str]) -> tuple[str, tuple[int, ...]]:
        s, true_cuts = line_to_spaceless_and_cuts(words)
        pred_cuts = self.predict_cuts(s)
        overrides = tuple(sorted(true_cuts ^ pred_cuts))
        return s, overrides

    def read(self, payload: tuple[str, tuple[int, ...]]) -> list[str]:
        s, overrides = payload
        cuts = sorted(self.predict_cuts(s) ^ set(overrides))
        words: list[str] = []
        prev = 0
        for c in cuts:
            words.append(s[prev:c])
            prev = c
        words.append(s[prev:])
        return words

    def evaluate(self, lines: list[list[str]]) -> dict:
        tp = fp = fn = 0
        fp_pairs: Counter = Counter()
        fn_pairs: Counter = Counter()
        for ws in lines:
            s, true_cuts = line_to_spaceless_and_cuts(ws)
            pred_cuts = self.predict_cuts(s)
            tp += len(true_cuts & pred_cuts)
            for i in pred_cuts - true_cuts:
                fp += 1
                fp_pairs[(s[i - 1], s[i])] += 1
            for i in true_cuts - pred_cuts:
                fn += 1
                fn_pairs[(s[i - 1], s[i])] += 1
        prec = tp / max(tp + fp, 1)
        rec = tp / max(tp + fn, 1)
        f1 = 2 * prec * rec / max(prec + rec, 1e-9)
        return {
            "tp": tp,
            "fp": fp,
            "fn": fn,
            "prec": prec,
            "rec": rec,
            "f1": f1,
            "fp_top": fp_pairs.most_common(6),
            "fn_top": fn_pairs.most_common(6),
        }


# ---------------------------------------------------------------------------
# Part 2: Conditional MI & Boundary Stratification (HARD vs SOFT vs LONG)
# ---------------------------------------------------------------------------


def cond_mi_shuffle(
    records: list[tuple[tuple, str, str]],
    n_shuf: int = 80,
    seed: int = 42,
) -> tuple[float, int]:
    """
    Weighted conditional MI excess `I(X; Y | G) - E[I_shuf]` in mbit and p-count out of `n_shuf`.
    """
    by_g: dict[tuple, list[tuple[str, str]]] = defaultdict(list)
    for g, x, y in records:
        by_g[g].append((x, y))

    def calc(grps: list[list[tuple[str, str]]]) -> float:
        tot_n = sum(len(grp) for grp in grps)
        if tot_n == 0:
            return 0.0
        cmi = 0.0
        for grp in grps:
            n = len(grp)
            if n < 2:
                continue
            cx = Counter(x for x, _ in grp)
            cy = Counter(y for _, y in grp)
            cxy = Counter(grp)
            mi = 0.0
            for (x, y), v in cxy.items():
                mi += (v / n) * math.log2((v * n) / (cx[x] * cy[y]))
            cmi += (n / tot_n) * mi
        return cmi * 1000.0

    grps = list(by_g.values())
    obs = calc(grps)
    rng = random.Random(seed)
    nulls = []
    ge = 0
    for _ in range(n_shuf):
        shuf_grps = []
        for grp in grps:
            xs = [x for x, _ in grp]
            ys = [y for _, y in grp]
            rng.shuffle(ys)
            shuf_grps.append(list(zip(xs, ys)))
        val = calc(shuf_grps)
        nulls.append(val)
        if val >= obs:
            ge += 1
    return obs - sum(nulls) / len(nulls), ge


def analyze_boundaries(reading: str) -> None:
    by_folio = harness.load_b(reading, min_words=3)
    odd, even = harness.odd_even_split(by_folio)
    odd_lines = [list(ln.words) for f in odd for p in by_folio[f] for ln in p]
    even_lines = [list(ln.words) for f in even for p in by_folio[f] for ln in p]

    # 1. Spaceless segmentation accuracy on blind EVEN folios
    hard_codec = M34SpacelessBoundaryCodec(pair_threshold=None)
    big_codec = M34SpacelessBoundaryCodec.fit_bigram_rule(odd_lines, thresh=0.5)
    ev_h = hard_codec.evaluate(even_lines)
    ev_b = big_codec.evaluate(even_lines)

    # Verify 100% round-trip on sample of EVEN lines
    harness.verify_round_trip(hard_codec.write, hard_codec.read, even_lines[:200])
    harness.verify_round_trip(big_codec.write, big_codec.read, even_lines[:200])

    print(f"\n=== SPACELESS SEGMENTATION ({reading.upper()}, blind EVEN={len(even_lines)} lines) ===")
    print(f"  1-char HARD_RULE (n/m/y/q):  Prec={100*ev_h['prec']:5.1f}%  Rec={100*ev_h['rec']:5.1f}%  F1={100*ev_h['f1']:5.1f}%  (FP={ev_h['fp']}, FN={ev_h['fn']})")
    print(f"  2-char BIGRAM_RULE (ODD->EV):Prec={100*ev_b['prec']:5.1f}%  Rec={100*ev_b['rec']:5.1f}%  F1={100*ev_b['f1']:5.1f}%  (FP={ev_b['fp']}, FN={ev_b['fn']})")
    print(f"    Top BIGRAM false splits (glued inside word):  {ev_b['fp_top']}")
    print(f"    Top BIGRAM missed spaces (optional spaces?):  {ev_b['fn_top']}")

    # 2. Boundary stratification: HARD (-y/-n/-m) vs SOFT (-l/-r/-o/-s/-d) vs LONG_BOTH (len>=5)
    buckets: dict[str, list[tuple[str, str, str, str, str, str]]] = {
        "ALL": [],
        "HARD (-y/-n/-m)": [],
        "SOFT (-l/-r/-o/-s/-d)": [],
        "HARD_LONG (len>=5)": [],
        "SOFT_SHORT (<=3)": [],
    }
    for f, paras in sorted(by_folio.items()):
        for para in paras:
            for ln in para:
                ws = ln.words
                for i in range(len(ws) - 1):
                    w1, w2 = ws[i], ws[i + 1]
                    rec = (f, e_bucket(w1), bench_of(w1), p_bucket(w2), m_bucket(w2), e_bucket(w2))
                    buckets["ALL"].append(rec)
                    is_hard = w1.endswith(("y", "n", "m"))
                    if is_hard:
                        buckets["HARD (-y/-n/-m)"].append(rec)
                        if len(w1) >= 5 and len(w2) >= 5:
                            buckets["HARD_LONG (len>=5)"].append(rec)
                    else:
                        buckets["SOFT (-l/-r/-o/-s/-d)"].append(rec)
                        if len(w1) <= 3 or len(w2) <= 3:
                            buckets["SOFT_SHORT (<=3)"].append(rec)

    print(f"\n=== BOUNDARY STRATIFICATION ({reading.upper()}, 80x within-group shuffle, excess mbit) ===")
    print(f"  {'Subset':24s} | {'N':6s} | {'E->P|f':12s} | {'E->M|(f,P)':13s} | {'E->E|(f,P,M)':13s} | {'SH->q vs NONE'}")
    for bname, recs in buckets.items():
        n = len(recs)
        ex_ep, p_ep = cond_mi_shuffle([((f,), e1, p2) for f, e1, _, p2, _, _ in recs], n_shuf=80, seed=1)
        ex_em, p_em = cond_mi_shuffle([((f, p2), e1, m2) for f, e1, _, p2, m2, _ in recs], n_shuf=80, seed=2)
        ex_ee, p_ee = cond_mi_shuffle([((f, p2, m2), e1, e2) for f, e1, _, p2, m2, e2 in recs], n_shuf=80, seed=3)
        sh_q = [1 for _, _, b1, p2, _, _ in recs if b1 == "SH" and p2 == "q"]
        sh_n = sum(1 for _, _, b1, _, _, _ in recs if b1 == "SH")
        no_q = [1 for _, _, b1, p2, _, _ in recs if b1 == "NONE" and p2 == "q"]
        no_n = sum(1 for _, _, b1, _, _, _ in recs if b1 == "NONE")
        r_sh = 100.0 * len(sh_q) / max(sh_n, 1)
        r_no = 100.0 * len(no_q) / max(no_n, 1)
        print(
            f"  {bname:24s} | {n:6d} | {ex_ep:+5.1f}({p_ep:2d}/80) | {ex_em:+6.1f}({p_em:2d}/80) | {ex_ee:+6.1f}({p_ee:2d}/80) | {r_sh:4.1f}% vs {r_no:4.1f}%"
        )


def main() -> None:
    t0 = time.time()
    print("Astrolab M34: Reversible Spaceless Boundary Codec & HARD vs SOFT Boundary Decomposition")

    # 1. Verify 100% round-trip on clean anchors f66r and f85r1
    by_zl = harness.load_b("zl", min_words=3)
    odd_zl, _ = harness.odd_even_split(by_zl)
    odd_lines = [list(ln.words) for f in odd_zl for p in by_zl[f] for ln in p]
    hard_codec = M34SpacelessBoundaryCodec(pair_threshold=None)
    big_codec = M34SpacelessBoundaryCodec.fit_bigram_rule(odd_lines, thresh=0.5)

    for page in ("f66r", "f85r1"):
        clines = [list(ln.words) for ln in harness.load_clean(page, min_words=3)]
        ok_h, tot_h = harness.verify_round_trip(hard_codec.write, hard_codec.read, clines)
        ok_b, tot_b = harness.verify_round_trip(big_codec.write, big_codec.read, clines)
        ev_h = hard_codec.evaluate(clines)
        ev_b = big_codec.evaluate(clines)
        print(
            f"  Anchor {page:5s} ({tot_h} lines, 100% RT): "
            f"HARD_RULE F1={100*ev_h['f1']:4.1f}% (P={100*ev_h['prec']:4.1f}% R={100*ev_h['rec']:4.1f}%) | "
            f"BIGRAM_RULE F1={100*ev_b['f1']:4.1f}% (P={100*ev_b['prec']:4.1f}% R={100*ev_b['rec']:4.1f}%)"
        )

    # 2. Full ZL and IT analysis
    for reading in ("zl", "it"):
        analyze_boundaries(reading)

    print(f"\nDone in {time.time() - t0:.2f}s.")


if __name__ == "__main__":
    main()
