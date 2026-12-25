"""
Astrolab Machine 45: Does the Sharp 2-Word Echo Window on Rare `ME_col` Bodies (`> top10`,
M44) Reset at Line Breaks or Flow Across Line Breaks (`w_{-1}->w0`, `w_{-2}->w0`, `w_{-1}->w1`)?
Plus Section Breakdown (BALNEO/STARS/HERBAL), `same_M_diff_E` vs `same_E_diff_M` vs `edit_dist=1`,
and Real Anchor Examples from `f66r_clean.txt` / `f85r1_clean.txt` (ZL + IT).

Motivation:
- `M44` proved that against strict within-paragraph shuffles, rare `ME_col` bodies (`rank > 10`)
  have a sharp 2-word echo window (`lag +1 = +0.45 pp`, `lag +2 = +0.46 pp`, `0/120` ZL+IT)
  that drops immediately to zero at `lag +3` (`+0.06-0.07 pp`).
- Crucial diagnostic:
  * If this 2-word rare-body echo **RESETS at line breaks** (just like the seam `E1`), it is a
    line-scoped scribal/mechanical buffer!
  * If it **FLOWS ACROSS line breaks** (`w_{-1} -> w0` or `w_{-2} -> w0` / `w_{-1} -> w1`),
    it is a continuous cross-line semantic/plaintext motif (unlike the seam!).

Part 1 — Strictly reversible `M45RareEchoCrossLineCodec` (`assert read(write(para)) == para`
  on 100% of `f66r` and `f85r1` paragraphs), listing exact real rare-body echoes on `f66r`/`f85r1`.
Part 2 — Calibrated cross-line vs within-line tests (150x within-paragraph shuffle) on:
  - `PLANT_FLOW_ECHO` (2-word echo flows across line breaks),
  - `PLANT_RESET_ECHO` (2-word echo resets at every line break),
  - Real Currier B (`zl` and `it`), split by:
    (a) within-line `lag +1, +2, +3` vs cross-line `x1 (w_{-1}->w0)` and `x2 (w_{-2}->w0, w_{-1}->w1)`,
    (b) section (`BALNEO`, `STARS`, `HERBAL_OTHER`),
    (c) match type (`rare_ME_col`, `same_M_diff_E`, `same_E_diff_M`, `edit_dist == 1`).
"""

from __future__ import annotations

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


def split_exact_pme(word: str) -> tuple[str, str, str]:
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
    return p, m, e


def me_col(word: str) -> tuple[str, str]:
    _, m, e = split_exact_pme(word)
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


def is_edit_dist_1(a: str, b: str) -> bool:
    if a == b:
        return False
    la, lb = len(a), len(b)
    if abs(la - lb) > 1:
        return False
    if la == lb:
        diffs = 0
        for ca, cb in zip(a, b):
            if ca != cb:
                diffs += 1
                if diffs > 1:
                    return False
        return diffs == 1
    # Ensure a is shorter
    if la > lb:
        a, b = b, a
        la, lb = lb, la
    i = j = diffs = 0
    while i < la and j < lb:
        if a[i] == b[j]:
            i += 1
            j += 1
        else:
            diffs += 1
            if diffs > 1:
                return False
            j += 1
    return True


class M45RareEchoCrossLineCodec:
    """
    Strictly reversible paragraph codec tagging 2-word rare-body echoes (`lag 1..2`) both
    within lines and across line breaks (`assert read(write(para)) == para`).
    """

    def __init__(self, top10: set[tuple[str, str]]) -> None:
        self.top10 = top10

    def write(self, para: list[list[str]]) -> tuple[list[int], list[tuple]]:
        lens = [len(ln) for ln in para]
        flat = [w for ln in para for w in ln]
        cols = [me_col(w) for w in flat]
        out: list[tuple] = []
        for i, w in enumerate(flat):
            c = cols[i]
            if c not in self.top10 and i >= 1 and cols[i - 1] == c:
                out.append(("RARE_ECHO_1", w))
            elif c not in self.top10 and i >= 2 and cols[i - 2] == c:
                out.append(("RARE_ECHO_2", w))
            else:
                out.append(("WORD", w))
        return lens, out

    def read(self, payload: tuple[list[int], list[tuple]]) -> list[list[str]]:
        lens, toks = payload
        flat = [w for _, w in toks]
        out: list[list[str]] = []
        pos = 0
        for L in lens:
            out.append(flat[pos : pos + L])
            pos += L
        return out


def analyze_crossline_and_types(
    name: str,
    paras_with_sec: list[tuple[str, list[list[str]]]],
    n_shuf: int = 120,
    seed: int = 45,
) -> None:
    all_cols = Counter(me_col(w) for _, para in paras_with_sec for ln in para for w in ln)
    top10 = {k for k, _ in all_cols.most_common(10)}

    # Encode each paragraph: (sec, lens, flat[(w, m_c, e_c, is_rare)])
    enc = []
    for sec, para in paras_with_sec:
        lens = [len(ln) for ln in para]
        flat = []
        for ln in para:
            for w in ln:
                mc, ec = me_col(w)
                flat.append((w, mc, ec, (mc, ec) not in top10))
        if len(flat) >= 6:
            enc.append((sec, lens, flat))

    def eval_rates(p_list, sec_filter: str | None = None):
        # Measure:
        #   in1, in2, in3: within-line rare ME_col match at lag 1, 2, 3
        #   x1: cross-line (w_{-1} -> w0) rare ME_col match
        #   x2: cross-line (w_{-2} -> w0 and w_{-1} -> w1) rare ME_col match
        #   m1, m2, m3: within-line same_M_diff_E (rare/all) at lag 1, 2, 3
        #   ed1, ed2, ed3: within-line edit_dist == 1 at lag 1, 2, 3
        st = defaultdict(lambda: [0, 0])  # key -> [hits, tot]
        for sec, lens, flat in p_list:
            if sec_filter is not None and sec != sec_filter:
                continue
            pos = 0
            for li, L in enumerate(lens):
                # Within-line lags 1, 2, 3
                for lag in (1, 2, 3):
                    for i in range(L - lag):
                        w1, m1, e1, r1 = flat[pos + i]
                        w2, m2, e2, r2 = flat[pos + i + lag]
                        if r1:
                            st[f"in{lag}"][1] += 1
                            if m1 == m2 and e1 == e2:
                                st[f"in{lag}"][0] += 1
                        st[f"sameM{lag}"][1] += 1
                        if m1 == m2 and e1 != e2:
                            st[f"sameM{lag}"][0] += 1
                        st[f"sameE{lag}"][1] += 1
                        if e1 == e2 and m1 != m2:
                            st[f"sameE{lag}"][0] += 1
                        st[f"ed{lag}"][1] += 1
                        if is_edit_dist_1(w1, w2):
                            st[f"ed{lag}"][0] += 1
                # Cross-line to next line in same paragraph
                if li < len(lens) - 1:
                    L_next = lens[li + 1]
                    next_pos = pos + L
                    # x1: w_{-1} -> w0
                    w1, m1, e1, r1 = flat[pos + L - 1]
                    w2, m2, e2, r2 = flat[next_pos]
                    if r1:
                        st["x1"][1] += 1
                        if m1 == m2 and e1 == e2:
                            st["x1"][0] += 1
                    st["x1_ed"][1] += 1
                    if is_edit_dist_1(w1, w2):
                        st["x1_ed"][0] += 1
                    # x2: (w_{-2} -> w0) and (w_{-1} -> w1)
                    if L >= 2:
                        wa, ma, ea, ra = flat[pos + L - 2]
                        if ra:
                            st["x2"][1] += 1
                            if ma == m2 and ea == e2:
                                st["x2"][0] += 1
                    if L_next >= 2:
                        wb, mb, eb, rb = flat[next_pos + 1]
                        if r1:
                            st["x2"][1] += 1
                            if m1 == mb and e1 == eb:
                                st["x2"][0] += 1
                pos += L
        return {k: 100.0 * h / max(t, 1) for k, (h, t) in st.items()}, {k: t for k, (_, t) in st.items()}

    rng = random.Random(seed)
    shuf_ens = []
    for _ in range(n_shuf):
        ens = []
        for sec, lens, flat in enc:
            sf = list(flat)
            rng.shuffle(sf)
            ens.append((sec, lens, sf))
        shuf_ens.append(ens)

    obs, tots = eval_rates(enc)
    nulls = defaultdict(list)
    for ens in shuf_ens:
        r, _ = eval_rates(ens)
        for k, v in r.items():
            nulls[k].append(v)

    def fmt(k: str) -> str:
        o = obs.get(k, 0.0)
        ns = nulls[k]
        m = sum(ns) / len(ns)
        p = sum(1 for v in ns if v >= o)
        return f"{o:5.2f}% ({o-m:+5.2f}pp, p={p:3d}/{n_shuf}, n={tots.get(k,0)})"

    print(f"\n=== {name} ({n_shuf}x STRICT within-paragraph shuffle) ===")
    print("  [A] Rare ME_col (>top10) — Within-line vs Cross-line:")
    print(f"    within-line lag +1: {fmt('in1')}")
    print(f"    within-line lag +2: {fmt('in2')}")
    print(f"    within-line lag +3: {fmt('in3')}")
    print(f"    CROSS-LINE  lag +1 (w_-1->w0):            {fmt('x1')}")
    print(f"    CROSS-LINE  lag +2 (w_-2->w0, w_-1->w1):  {fmt('x2')}")
    print("  [B] Match-type decomposition (within-line lag +1 / +2 / +3):")
    print(f"    same_M_diff_E:  +1 {fmt('sameM1')} | +2 {fmt('sameM2')} | +3 {fmt('sameM3')}")
    print(f"    same_E_diff_M:  +1 {fmt('sameE1')} | +2 {fmt('sameE2')} | +3 {fmt('sameE3')}")
    print(f"    edit_dist == 1: +1 {fmt('ed1')} | +2 {fmt('ed2')} | +3 {fmt('ed3')} | cross-line x1: {fmt('x1_ed')}")

    # Section breakdown for rare ME_col lag +1 and +2
    secs = sorted({s for s, _, _ in enc})
    if len(secs) > 1:
        print("  [C] Section breakdown (rare ME_col >top10):")
        for s in secs:
            os_, ts_ = eval_rates(enc, sec_filter=s)
            n1 = [eval_rates(ens, sec_filter=s)[0].get("in1", 0.0) for ens in shuf_ens[:40]]
            n2 = [eval_rates(ens, sec_filter=s)[0].get("in2", 0.0) for ens in shuf_ens[:40]]
            o1, o2 = os_.get("in1", 0.0), os_.get("in2", 0.0)
            p1 = sum(1 for v in n1 if v >= o1)
            p2 = sum(1 for v in n2 if v >= o2)
            print(
                f"    {s:13s}: lag+1 {o1:4.2f}% ({o1-sum(n1)/40:+5.2f}pp, p={p1:2d}/40) | "
                f"lag+2 {o2:4.2f}% ({o2-sum(n2)/40:+5.2f}pp, p={p2:2d}/40)"
            )


def make_planted_echo(
    real_paras: list[tuple[str, list[list[str]]]],
    cross_line: bool,
    seed: int = 45,
) -> list[tuple[str, list[list[str]]]]:
    rng = random.Random(seed)
    out = []
    for sec, para in real_paras:
        bag = [w for ln in para for w in ln]
        if not bag:
            continue
        p_out = []
        prev_hist: list[str] = []
        for ln in para:
            if not cross_line:
                prev_hist = []
            ws = []
            for _ in ln:
                if len(prev_hist) >= 1 and rng.random() < 0.015:
                    w = prev_hist[-1] if (len(prev_hist) == 1 or rng.random() < 0.5) else prev_hist[-2]
                else:
                    w = rng.choice(bag)
                ws.append(w)
                prev_hist.append(w)
            p_out.append(ws)
        out.append((sec, p_out))
    return out


def main() -> None:
    t0 = time.time()
    print("Astrolab M45: Cross-Line vs Within-Line Rare-Body Echoes (>top10) & Edit-Distance-1 Twins")

    by_zl = harness.load_b("zl", min_words=3)
    all_cols_zl = Counter(me_col(w) for paras in by_zl.values() for p in paras for ln in p for w in ln.words)
    top10_zl = {k for k, _ in all_cols_zl.most_common(10)}

    # 1. Verify strict 100% round-trip & print real rare echoes on f66r and f85r1
    codec = M45RareEchoCrossLineCodec(top10_zl)
    for page in ("f66r", "f85r1"):
        by_p: dict[int, list[list[str]]] = defaultdict(list)
        for ln in harness.load_clean(page, min_words=3):
            by_p[ln.para_idx].append(list(ln.words))
        paras = [pl for _, pl in sorted(by_p.items()) if len(pl) >= 2]
        ok, tot = harness.verify_round_trip(codec.write, codec.read, paras)
        # Collect concrete rare-echo examples
        examples = []
        for para in paras:
            flat = [w for ln in para for w in ln]
            cols = [me_col(w) for w in flat]
            for i in range(len(flat)):
                if cols[i] not in top10_zl:
                    if i >= 1 and cols[i - 1] == cols[i]:
                        examples.append(f"{flat[i-1]}->{flat[i]}(+1)")
                    elif i >= 2 and cols[i - 2] == cols[i]:
                        examples.append(f"{flat[i-2]}·{flat[i-1]}·{flat[i]}(+2)")
        print(f"  [ROUND-TRIP PASS] {page} ({ok}/{tot} paras) | rare echoes ({len(examples)}): {', '.join(examples[:8])}")

    # 2. Calibrated planted controls (FLOW vs RESET across line breaks)
    zl_paras = [(paras[0][0].section, [[w for w in ln.words] for ln in p]) for f, paras in sorted(by_zl.items()) for p in paras]
    analyze_crossline_and_types("PLANT_FLOW_ECHO (2-word echo FLOWS across line break)", make_planted_echo(zl_paras, True, 1), n_shuf=80, seed=1)
    analyze_crossline_and_types("PLANT_RESET_ECHO (2-word echo RESETS at line break)", make_planted_echo(zl_paras, False, 2), n_shuf=80, seed=2)

    # 3. Real Currier B (ZL and IT)
    analyze_crossline_and_types("CURRIER B (ZL)", zl_paras, n_shuf=100, seed=3)
    by_it = harness.load_b("it", min_words=3)
    it_paras = [(paras[0][0].section, [[w for w in ln.words] for ln in p]) for f, paras in sorted(by_it.items()) for p in paras]
    analyze_crossline_and_types("CURRIER B (IT)", it_paras, n_shuf=100, seed=4)

    print(f"\nDone in {time.time() - t0:.2f}s.")


if __name__ == "__main__":
    main()
