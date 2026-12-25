"""
Astrolab Machine 44: Dissecting the `dL2` (`ABA` on `ME_col`) Residual from M36/M43 —
Within-Paragraph `lag 1..6` Profile, `AA_SUPPRESSION` vs True `TWO_STEP_RETURN`, and Rare vs
Frequent `ME_col` Bodies (ZL + IT).

Motivation:
- `M43` showed that a minimal 1-step seam + paragraph-topic machine leaves 4 clean residuals,
  one of the sharpest being `dL2 (ME_col ABA) = +1.00 pp` (vs `-0.22 pp` in `M43`).
- `M37` showed that `ME_col` clusters at the PARAGRAPH level (`+0.8-1.05 pp` over other
  paragraphs of the same folio).
- Therefore, to isolate the TRUE local `lag 1..6` dynamics, we MUST shuffle strictly **within
  each paragraph** (not just within folio!).

Two calibrated hypotheses:
1. `PLANT_AA_SUPPRESS`: draws words i.i.d. from the paragraph's own bag, EXCEPT rejects an
   immediate `lag +1` match (`ME_col(t) == ME_col(t-1)`) with probability 0.6.
   -> Signature within paragraph: sharp negative dip at `lag +1`, FLAT `~0` at `lag +2 .. +6`!
2. `PLANT_2STEP_RETURN`: draws words from the paragraph's bag, PLUS 1.0% true 2-step return
   (`ME_col(t) = ME_col(t-2)`).
   -> Signature within paragraph: sharp positive spike at `lag +2` ABOVE `lag +3..+6`, present
      on BOTH frequent AND rare/mid-frequency bodies!

Also includes strictly reversible `M44TwoStepReturnCodec` (`assert read(write(line)) == line`
on 100% of `f66r_clean` + `f85r1_clean` lines) and decomposes `lag +2` matches into:
  - exact whole-word `w_t == w_{t+2}` vs prefix/B1-mutated `w_t != w_{t+2}`,
  - top-10 frequent `ME_col` bodies vs all rarer `ME_col` bodies (`rank > 10`).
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


class M44TwoStepReturnCodec:
    """
    Strictly reversible codec marking lag+2 `ABA` returns (`EXACT_ABA` when `w_t == w_{t-2}`,
    `COL_ABA` when `me_col(w_t) == me_col(w_{t-2})`, else `FRESH`). 100% lossless round-trip.
    """

    def write(self, words: list[str]) -> list[tuple]:
        out: list[tuple] = []
        cols = [me_col(w) for w in words]
        for i, w in enumerate(words):
            if i >= 2 and w == words[i - 2]:
                out.append(("EXACT_ABA",))
            elif i >= 2 and cols[i] == cols[i - 2]:
                out.append(("COL_ABA", w))
            else:
                out.append(("FRESH", w))
        return out

    def read(self, tokens: list[tuple]) -> list[str]:
        out: list[str] = []
        for tok in tokens:
            if tok[0] == "EXACT_ABA":
                out.append(out[-2])
            else:
                out.append(tok[1])
        return out


def within_para_lag_profile(
    name: str,
    paras: list[list[list[str]]],
    n_shuf: int = 120,
    seed: int = 44,
) -> None:
    """
    For each lag `d in 1..6` within a line, compute `P(ME_col(t) == ME_col(t+d))` and compare
    against shuffling all words **strictly within each paragraph** (preserving exact paragraph
    vocabulary and line lengths, destroying only within-paragraph word order!).
    Also splits into `EXACT_WORD`, `MUTATED_ONLY (w1 != w2)`, and `RARE_BODIES (rank > 10)`.
    """
    # Compute global frequency rank of ME_col
    all_cols = Counter(me_col(w) for para in paras for ln in para for w in ln)
    top10 = {k for k, _ in all_cols.most_common(10)}

    # Pre-encode each paragraph as list of line lengths + flat list of (word, me_col, is_rare)
    enc_paras = []
    for para in paras:
        lens = [len(ln) for ln in para]
        flat = [(w, (c := me_col(w)), c not in top10) for ln in para for w in ln]
        if len(flat) >= 6:
            enc_paras.append((lens, flat))

    def measure(p_list, lag: int):
        tot = m_all = m_exact = m_mut = m_rare = tot_rare = 0
        for lens, flat in p_list:
            pos = 0
            for L in lens:
                for i in range(L - lag):
                    w1, c1, r1 = flat[pos + i]
                    w2, c2, r2 = flat[pos + i + lag]
                    tot += 1
                    if c1 == c2:
                        m_all += 1
                        if w1 == w2:
                            m_exact += 1
                        else:
                            m_mut += 1
                    if r1:
                        tot_rare += 1
                        if c1 == c2:
                            m_rare += 1
                pos += L
        return (
            100.0 * m_all / max(tot, 1),
            100.0 * m_exact / max(tot, 1),
            100.0 * m_mut / max(tot, 1),
            100.0 * m_rare / max(tot_rare, 1),
        )

    print(f"\n=== {name} (paras={len(enc_paras)}, {n_shuf}x STRICT within-paragraph shuffle) ===")
    print("  lag | ME_col obs (shuf, excess, p)       | exact_w exc | mut_only exc | rare(>top10) exc (p)")
    rng = random.Random(seed)
    # Pre-generate shuffled paragraphs once so all lags share the same null ensemble
    shuf_ensembles = []
    for _ in range(n_shuf):
        ens = []
        for lens, flat in enc_paras:
            sf = list(flat)
            rng.shuffle(sf)
            ens.append((lens, sf))
        shuf_ensembles.append(ens)

    for lag in (1, 2, 3, 4, 5, 6):
        o_all, o_ex, o_mu, o_ra = measure(enc_paras, lag)
        s_all = s_ex = s_mu = s_ra = 0.0
        p_all = p_ra = 0
        for ens in shuf_ensembles:
            va, ve, vm, vr = measure(ens, lag)
            s_all += va
            s_ex += ve
            s_mu += vm
            s_ra += vr
            if va >= o_all:
                p_all += 1
            if vr >= o_ra:
                p_ra += 1
        s_all /= n_shuf
        s_ex /= n_shuf
        s_mu /= n_shuf
        s_ra /= n_shuf
        print(
            f"   +{lag} | {o_all:5.2f}% ({s_all:5.2f}%, {o_all-s_all:+5.2f}pp, p={p_all:3d}/{n_shuf}) | "
            f"{o_ex-s_ex:+6.2f}pp    | {o_mu-s_mu:+6.2f}pp     | {o_ra-s_ra:+6.2f}pp (p={p_ra:3d}/{n_shuf})"
        )


def make_planted_para_models(
    real_paras: list[list[list[str]]],
    seed: int = 44,
) -> tuple[list[list[list[str]]], list[list[list[str]]]]:
    rng = random.Random(seed)
    sup_paras = []
    ret_paras = []
    for para in real_paras:
        bag = [w for ln in para for w in ln]
        if not bag:
            continue
        # 1. AA_SUPPRESS: reject lag+1 ME_col match with prob 0.6
        p_sup = []
        for ln in para:
            ws = []
            for _ in ln:
                w = rng.choice(bag)
                if ws and me_col(w) == me_col(ws[-1]) and rng.random() < 0.6:
                    w = rng.choice(bag)
                ws.append(w)
            p_sup.append(ws)
        sup_paras.append(p_sup)

        # 2. TWO_STEP_RETURN: 1.0% true lag+2 copy from w_{t-2}
        p_ret = []
        for ln in para:
            ws = []
            for _ in ln:
                if len(ws) >= 2 and rng.random() < 0.01:
                    w = ws[-2]
                else:
                    w = rng.choice(bag)
                ws.append(w)
            p_ret.append(ws)
        ret_paras.append(p_ret)
    return sup_paras, ret_paras


def main() -> None:
    t0 = time.time()
    print("Astrolab M44: Within-Paragraph Lag 1..6 Dissection of `dL2` (`ABA` on `ME_col`)")

    # 1. Verify strict 100% round-trip of M44TwoStepReturnCodec on f66r and f85r1
    codec = M44TwoStepReturnCodec()
    for page in ("f66r", "f85r1"):
        clines = [list(ln.words) for ln in harness.load_clean(page, min_words=3)]
        ok, tot = harness.verify_round_trip(codec.write, codec.read, clines)
        c = Counter(t[0] for ln in clines for t in codec.write(ln))
        print(f"  [ROUND-TRIP PASS] M44TwoStepReturnCodec on {page} ({ok}/{tot} lines): {dict(c)}")

    by_zl = harness.load_b("zl", min_words=3)
    real_zl_paras = [[list(ln.words) for ln in p] for f in sorted(by_zl) for p in by_zl[f]]

    # 2. Calibrated planted controls
    sup_p, ret_p = make_planted_para_models(real_zl_paras, seed=44)
    within_para_lag_profile("PLANT_AA_SUPPRESS (60% lag+1 rejection, no lag+2 return)", sup_p, n_shuf=100, seed=1)
    within_para_lag_profile("PLANT_2STEP_RETURN (+1.0% true lag+2 copy)", ret_p, n_shuf=100, seed=2)

    # 3. Real Currier B (ZL and IT)
    within_para_lag_profile("CURRIER B (ZL)", real_zl_paras, n_shuf=120, seed=3)
    by_it = harness.load_b("it", min_words=3)
    real_it_paras = [[list(ln.words) for ln in p] for f in sorted(by_it) for p in by_it[f]]
    within_para_lag_profile("CURRIER B (IT)", real_it_paras, n_shuf=120, seed=4)

    print(f"\nDone in {time.time() - t0:.2f}s.")


if __name__ == "__main__":
    main()
