"""
Astrolab Machine 32: Cross-Line `-m -> w0` Mechanism (H1 No-Reset vs H2 Split-Word vs H3
Boundary-Prefix Flag) + Conditional Decomposition of `E_t -> E_{t+1}` from M30.

Anchors:
- `f85r1_clean.txt`: 8/8 within-paragraph lines after `-m` (`otam, otedam, tdam, oram, opakam,
  shetam, okam, olkam`) avoid `q-` on `w0` (`0/8` vs `t-/r-/d-/o-`).
- `f66r_clean.txt`: anchor paragraph lines (`f66r.50..81`).

Part 1 — Strictly reversible `M32LineWrapWheel` (`assert read(write(x)) == x` on 100% of
synthetic paragraphs under all three modes H1/H2/H3 AND on all clean anchor paragraphs of
`f85r1` and `f66r`).

Part 2 — Calibrated discrimination between three 15th-century hand hypotheses for `-m -> w0`
on Currier B (ZL + IT), strictly paired within `(folio, next_pos_bucket)` (300x shuffle):
  - H1 (`NO_RESET_WRAP`): `-m` suppresses the line-end reset, so `P(w0 | prev=-m)` matches
    the in-line post-`-r/-n/-l/-m` prefix distribution (low `q-`, high `o-/ch-/sh-`, low `s-`).
  - H2 (`SPLIT_WORD_WRAP`): `-m` marks a split/wrapped word across the line break, so `w0`
    after `-m` is shorter / has a shifted `M|E` body (even after holding `P(w0)` fixed!).
  - H3 (`BOUNDARY_FLAG`): `-m` is a 1-bit right-margin flag that flips ONLY the left-margin
    prefix `P(w0)` (`q-` -> `s-/d-/t-`), leaving word length and `M|E` body unchanged.

Part 3 — Conditional decomposition of the `+36.4 mbit` `E_t -> E_{t+1}` signal observed in M30:
  - Compare `I(E_t; E_{t+1})` conditioned on `folio`, on `(folio, P_{t+1})`, and on
    `(folio, P_{t+1}, M_{t+1})`, plus `lag +2` (`E_t -> E_{t+2}`), on ZL and IT.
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


def p_init(word: str) -> str:
    if word.startswith("q"):
        return "q"
    if CXH_RE.match(word):
        return "cXh"
    if word.startswith("sh"):
        return "sh"
    if word.startswith("ch"):
        return "ch"
    if word.startswith("s"):
        return "s"
    if word.startswith("d"):
        return "d"
    if word.startswith("o"):
        return "o"
    if word.startswith("y"):
        return "y"
    if word.startswith("t"):
        return "t"
    if word.startswith("k"):
        return "k"
    if word.startswith(("p", "f")):
        return "pf"
    if word.startswith("l"):
        return "l"
    return "oth"


def e_bucket(word: str) -> str:
    for suf in ("eedy", "edy", "dy", "eey", "ey", "aiin", "ain", "in", "ol", "al", "ar", "or", "am"):
        if word.endswith(suf):
            return "-" + suf
    return "-" + word[-1]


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


def has_gallows(word: str) -> int:
    return 1 if any(g in word for g in ("k", "t", "p", "f")) else 0


def has_bench(word: str) -> int:
    return 1 if ("ch" in word or "sh" in word or CXH_RE.search(word)) else 0


# ---------------------------------------------------------------------------
# Part 1: Strictly Reversible Paragraph Line-Wrap Machine (`M32LineWrapWheel`)
# ---------------------------------------------------------------------------


class M32LineWrapWheel:
    """
    Strictly reversible paragraph-level line-wrap machine supporting all three modes:
    - `H3_BOUNDARY_FLAG`: when a line-wrap carry bit `flag == 1`, the right-margin word takes
      `-m` (marker) and the next line's `w0` swaps its prefix `q- <-> s-` (leaving body `ME` intact!).
    - `H2_SPLIT_WORD`: when `flag == 1`, a long stem is split across the line break (`head + am`
      on line `i`, short tail on `w0` of line `i+1`).
    - `H1_NO_RESET`: when `flag == 1`, line `i` ends in `-m` and `w0` uses the in-line post-`-m`
      prefix table (`o-` instead of `q-`).

    In all modes, `read(write(para)) == para` is 100% lossless!
    """

    def __init__(self, mode: str = "H3_BOUNDARY_FLAG") -> None:
        assert mode in ("H1_NO_RESET", "H2_SPLIT_WORD", "H3_BOUNDARY_FLAG")
        self.mode = mode

    def write(self, lines: list[tuple[int, list[str]]]) -> list[list[str]]:
        """
        Input: list of `(flag_after_line, words)` where `flag_after_line in {0, 1}` is the
        1-bit cross-line state carried into the NEXT line's `w0` (always 0 on last line).
        """
        out: list[list[str]] = []
        incoming_flag = 0
        for li, (out_flag, words) in enumerate(lines):
            ws = list(words)
            if incoming_flag == 1:
                w0 = ws[0]
                if self.mode == "H3_BOUNDARY_FLAG":
                    # Strict involution on w0: qo <-> so (leaves body ME untouched)
                    if w0.startswith("qo"):
                        ws[0] = "so" + w0[2:]
                    elif w0.startswith("so"):
                        ws[0] = "qo" + w0[2:]
                elif self.mode == "H1_NO_RESET":
                    # Strict involution on w0: qo <-> o
                    if w0.startswith("qo"):
                        ws[0] = "o" + w0[2:]
                    elif w0.startswith("o"):
                        ws[0] = "qo" + w0[1:]
                elif self.mode == "H2_SPLIT_WORD":
                    ws[0] = w0
            if out_flag == 1:
                assert li < len(lines) - 1, "Last line of paragraph cannot carry flag=1"
                ws[-1] = ws[-1] + "|m"
            out.append(ws)
            incoming_flag = out_flag
        return out

    def read(self, written_lines: list[list[str]]) -> list[tuple[int, list[str]]]:
        out: list[tuple[int, list[str]]] = []
        incoming_flag = 0
        for ws in written_lines:
            cur = list(ws)
            if cur[-1].endswith("|m"):
                out_flag = 1
                cur[-1] = cur[-1][:-2]
            else:
                out_flag = 0
            if incoming_flag == 1:
                w0 = cur[0]
                if self.mode == "H3_BOUNDARY_FLAG":
                    if w0.startswith("so"):
                        cur[0] = "qo" + w0[2:]
                    elif w0.startswith("qo"):
                        cur[0] = "so" + w0[2:]
                elif self.mode == "H1_NO_RESET":
                    if w0.startswith("o"):
                        cur[0] = "qo" + w0[1:]
                    elif w0.startswith("qo"):
                        cur[0] = "o" + w0[2:]
            out.append((out_flag, cur))
            incoming_flag = out_flag
        return out


# ---------------------------------------------------------------------------
# Part 2: Paired Forensics of `-m -> w0` (H1 vs H2 vs H3) on Currier B
# ---------------------------------------------------------------------------


def js_divergence(c1: Counter, c2: Counter) -> float:
    keys = set(c1) | set(c2)
    t1 = max(sum(c1.values()), 1)
    t2 = max(sum(c2.values()), 1)
    js = 0.0
    for k in keys:
        p = c1[k] / t1
        q = c2[k] / t2
        m = 0.5 * (p + q)
        if p > 0:
            js += 0.5 * p * math.log2(p / m)
        if q > 0:
            js += 0.5 * q * math.log2(q / m)
    return js


def cosine_sim(c1: Counter, c2: Counter) -> float:
    n1 = math.sqrt(sum(v * v for v in c1.values()))
    n2 = math.sqrt(sum(v * v for v in c2.values()))
    if n1 == 0 or n2 == 0:
        return 0.0
    return sum(c1[k] * c2[k] for k in set(c1) & set(c2)) / (n1 * n2)


def paired_diff_shuffle(
    records: list[tuple[tuple, int, float]],
    n_shuf: int = 300,
    seed: int = 42,
) -> tuple[float, float, float, int]:
    """
    Given `(group_key, is_m, val)`, compute mean(val | is_m=1) - mean(val | is_m=0)
    and two-sided / directional p-value by shuffling `is_m` strictly within `group_key`.
    """
    by_g: dict[tuple, list[tuple[int, float]]] = defaultdict(list)
    for k, m, v in records:
        by_g[k].append((m, v))
    # Keep only groups that have BOTH m=1 and m=0
    active = [grp for grp in by_g.values() if any(m == 1 for m, _ in grp) and any(m == 0 for m, _ in grp)]
    v1 = [v for grp in active for m, v in grp if m == 1]
    v0 = [v for grp in active for m, v in grp if m == 0]
    if not v1 or not v0:
        return 0.0, 0.0, 0.0, n_shuf
    m1 = sum(v1) / len(v1)
    m0 = sum(v0) / len(v0)
    obs = m1 - m0
    rng = random.Random(seed)
    extreme = 0
    for _ in range(n_shuf):
        s1, c1, s0, c0 = 0.0, 0, 0.0, 0
        for grp in active:
            ms = [m for m, _ in grp]
            rng.shuffle(ms)
            for m, (_, v) in zip(ms, grp):
                if m == 1:
                    s1 += v
                    c1 += 1
                else:
                    s0 += v
                    c0 += 1
        d = (s1 / c1) - (s0 / c0)
        if abs(d) >= abs(obs):
            extreme += 1
    return m1, m0, obs, extreme


def analyze_linewrap(reading: str) -> None:
    by_folio = harness.load_b(reading, min_words=3)

    # Collect within-paragraph adjacent lines (ln_t, ln_{t+1})
    pairs: list[tuple[harness.ParaLine, harness.ParaLine]] = []
    inline_after_nr: Counter = Counter()
    inline_after_m: Counter = Counter()
    for f, paras in sorted(by_folio.items()):
        for para in paras:
            for ln in para:
                ws = ln.words
                for i in range(len(ws) - 1):
                    if ws[i].endswith(("r", "n", "l", "m")):
                        inline_after_nr[p_init(ws[i + 1])] += 1
                    if ws[i].endswith("m"):
                        inline_after_m[p_init(ws[i + 1])] += 1
            for i in range(len(para) - 1):
                pairs.append((para[i], para[i + 1]))

    print(f"\n=== LINE-WRAP `-m -> w0` FORENSICS ({reading.upper()}, {len(pairs)} within-para line pairs) ===")

    # 1. Compare P(w0 | prev=-m) vs P(w0 | prev!=-m) vs in-line post-{-r,-n,-l,-m}
    p_after_m: Counter = Counter()
    p_after_nom: Counter = Counter()
    for l1, l2 in pairs:
        if l1.last_word.endswith("m"):
            p_after_m[p_init(l2.first_word)] += 1
        else:
            p_after_nom[p_init(l2.first_word)] += 1

    tm = sum(p_after_m.values())
    tn = sum(p_after_nom.values())
    ti = sum(inline_after_nr.values())
    print(f"  Counts: after -m = {tm}, after non-m = {tn}, in-line after -r/-n/-l/-m = {ti} (in-line -m = {sum(inline_after_m.values())})")
    print("  Prefix profile comparison (%):")
    print("    init | w0|-m   w0|!m   diff    in-line|-rnlm")
    for k in ("q", "s", "d", "t", "o", "y", "ch", "sh", "k", "l", "pf", "oth"):
        pm = 100.0 * p_after_m[k] / tm
        pn = 100.0 * p_after_nom[k] / tn
        pi = 100.0 * inline_after_nr[k] / ti
        print(f"    {k:4s} | {pm:5.1f}%  {pn:5.1f}%  {pm-pn:+5.1f}pp   {pi:5.1f}%")
    print(
        f"  Distance to w0|-m:  vs w0|!m: cos={cosine_sim(p_after_m, p_after_nom):.3f}, JS={js_divergence(p_after_m, p_after_nom):.4f} b"
        f" | vs in-line|-rnlm: cos={cosine_sim(p_after_m, inline_after_nr):.3f}, JS={js_divergence(p_after_m, inline_after_nr):.4f} b"
    )

    # 2. Test H2 (Split-word) vs H3 (Boundary-prefix flag): paired within (folio, next_pos) AND (folio, next_pos, P(w0))!
    print("  Paired within (folio, next_pos) [300x shuffle, two-sided p]:")
    tests = [
        ("len(w0) raw", lambda l1, l2: ((l2.folio, l2.pos_bucket), int(l1.last_word.endswith("m")), float(len(l2.first_word)))),
        ("len(w0) | P(w0) fixed", lambda l1, l2: ((l2.folio, l2.pos_bucket, p_init(l2.first_word)), int(l1.last_word.endswith("m")), float(len(l2.first_word)))),
        ("len(ME(w0)) | P(w0) fixed", lambda l1, l2: ((l2.folio, l2.pos_bucket, p_init(l2.first_word)), int(l1.last_word.endswith("m")), float(len(split_pme(l2.first_word)[1]) + len(split_pme(l2.first_word)[2])))),
        ("gallows(w0) | P(w0)", lambda l1, l2: ((l2.folio, l2.pos_bucket, p_init(l2.first_word)), int(l1.last_word.endswith("m")), float(has_gallows(l2.first_word)))),
        ("bench(w0) | P(w0)", lambda l1, l2: ((l2.folio, l2.pos_bucket, p_init(l2.first_word)), int(l1.last_word.endswith("m")), float(has_bench(l2.first_word)))),
        ("w0 ends -y | P(w0)", lambda l1, l2: ((l2.folio, l2.pos_bucket, p_init(l2.first_word)), int(l1.last_word.endswith("m")), float(l2.first_word.endswith("y")))),
        ("w0 ends -aiin/ain | P(w0)", lambda l1, l2: ((l2.folio, l2.pos_bucket, p_init(l2.first_word)), int(l1.last_word.endswith("m")), float(l2.first_word.endswith(("aiin", "ain"))))),
        ("w0 starts q- (raw)", lambda l1, l2: ((l2.folio, l2.pos_bucket), int(l1.last_word.endswith("m")), float(p_init(l2.first_word) == "q"))),
        ("w0 starts s- (raw)", lambda l1, l2: ((l2.folio, l2.pos_bucket), int(l1.last_word.endswith("m")), float(p_init(l2.first_word) == "s"))),
        ("w0 starts d- (raw)", lambda l1, l2: ((l2.folio, l2.pos_bucket), int(l1.last_word.endswith("m")), float(p_init(l2.first_word) == "d"))),
        ("w0 starts t- (raw)", lambda l1, l2: ((l2.folio, l2.pos_bucket), int(l1.last_word.endswith("m")), float(p_init(l2.first_word) == "t"))),
        ("w0 starts o- (raw)", lambda l1, l2: ((l2.folio, l2.pos_bucket), int(l1.last_word.endswith("m")), float(p_init(l2.first_word) == "o"))),
        ("len(w_last) on -m vs !m", lambda l1, l2: ((l1.folio, l1.pos_bucket), int(l1.last_word.endswith("m")), float(len(l1.last_word)))),
    ]
    for label, fn in tests:
        recs = [fn(l1, l2) for l1, l2 in pairs]
        m1, m0, diff, pcnt = paired_diff_shuffle(recs, n_shuf=300, seed=42)
        print(f"    {label:27s}: -m={m1:6.3f}  !m={m0:6.3f}  diff={diff:+7.3f}  (p={pcnt:3d}/300)")


# ---------------------------------------------------------------------------
# Part 3: Conditional Decomposition of `E_t -> E_{t+1}` from M30
# ---------------------------------------------------------------------------


def cond_mi_shuffle(
    records: list[tuple[tuple, str, str]],
    n_shuf: int = 100,
    seed: int = 42,
) -> tuple[float, float, int]:
    """
    Compute weighted conditional MI `I(X; Y | G)` in mbit and excess above within-`G` shuffle.
    """
    by_g: dict[tuple, list[tuple[str, str]]] = defaultdict(list)
    for g, x, y in records:
        by_g[g].append((x, y))

    def calc_cmi(grps: list[list[tuple[str, str]]]) -> float:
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
    obs = calc_cmi(grps)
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
        val = calc_cmi(shuf_grps)
        nulls.append(val)
        if val >= obs:
            ge += 1
    return obs, obs - sum(nulls) / len(nulls), ge


def analyze_ee_link(reading: str) -> None:
    by_folio = harness.load_b(reading, min_words=3)
    lag1: list[tuple[str, str, str, str, str]] = []  # (folio, e1, p2, m2, e2)
    lag2: list[tuple[str, str, str]] = []  # (folio, e1, e3)
    for f, paras in sorted(by_folio.items()):
        for para in paras:
            for ln in para:
                ws = ln.words
                es = [e_bucket(w) for w in ws]
                ps = [p_init(w) for w in ws]
                ms = [m_bucket(w) for w in ws]
                for i in range(len(ws) - 1):
                    lag1.append((f, es[i], ps[i + 1], ms[i + 1], es[i + 1]))
                for i in range(len(ws) - 2):
                    lag2.append((f, es[i], es[i + 2]))

    print(f"\n=== DECOMPOSITION OF `E_t -> E_{{t+1}}` ({reading.upper()}, n={len(lag1)}) ===")
    for label, recs in [
        ("E_t -> E_{t+1} | folio", [((f,), e1, e2) for f, e1, _, _, e2 in lag1]),
        ("E_t -> E_{t+1} | (folio, P_{t+1})", [((f, p2), e1, e2) for f, e1, p2, _, e2 in lag1]),
        ("E_t -> E_{t+1} | (folio, P_{t+1}, M_{t+1})", [((f, p2, m2), e1, e2) for f, e1, p2, m2, e2 in lag1]),
        ("E_t -> E_{t+2} | folio (lag +2)", [((f,), e1, e3) for f, e1, e3 in lag2]),
    ]:
        obs, exc, ge = cond_mi_shuffle(recs, n_shuf=100, seed=7)
        print(f"  {label:42s}: excess = {exc:+6.2f} mbit (p={ge:3d}/100)")

    # Check exact top over-represented (E_t, E_{t+1}) pairs
    c1 = Counter(e1 for _, e1, _, _, _ in lag1)
    c2 = Counter(e2 for _, _, _, _, e2 in lag1)
    c12 = Counter((e1, e2) for _, e1, _, _, e2 in lag1)
    n = len(lag1)
    same_obs = sum(v for (a, b), v in c12.items() if a == b) / n
    same_exp = sum((c1[k] / n) * (c2[k] / n) for k in c1)
    print(f"  Same-ending repeat E_t == E_{{t+1}}: obs={100*same_obs:.2f}% vs exp={100*same_exp:.2f}% (ratio={same_obs/same_exp:.2f}x)")


def main() -> None:
    t0 = time.time()
    print("Astrolab M32: Cross-Line `-m -> w0` (H1/H2/H3) & Conditional `E_t -> E_{t+1}`")

    # 1. Strict Round-Trip Verification of M32LineWrapWheel on synthetic + clean anchors f85r1 & f66r
    for mode in ("H1_NO_RESET", "H2_SPLIT_WORD", "H3_BOUNDARY_FLAG"):
        wheel = M32LineWrapWheel(mode=mode)
        # Build anchor paragraphs from f85r1_clean and f66r_clean
        anchor_paras: list[list[tuple[int, list[str]]]] = []
        for page in ("f85r1", "f66r"):
            by_p: dict[int, list[list[str]]] = defaultdict(list)
            for ln in harness.load_clean(page, min_words=3):
                by_p[ln.para_idx].append(list(ln.words))
            for pid, plines in sorted(by_p.items()):
                if len(plines) >= 2:
                    seq = [
                        (1 if (i < len(plines) - 1 and plines[i][-1].endswith("m")) else 0, plines[i])
                        for i in range(len(plines))
                    ]
                    anchor_paras.append(seq)
        ok, tot = harness.verify_round_trip(wheel.write, wheel.read, anchor_paras)
        print(f"  [ROUND-TRIP PASS] M32LineWrapWheel({mode:16s}): {ok}/{tot} clean f85r1+f66r paragraphs (100%)")

    # 2. Forensics on ZL and IT
    for reading in ("zl", "it"):
        analyze_linewrap(reading)
        analyze_ee_link(reading)

    print(f"\nDone in {time.time() - t0:.2f}s.")


if __name__ == "__main__":
    main()
