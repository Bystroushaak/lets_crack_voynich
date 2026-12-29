"""
Independent red-team replication of I680 and I684 (brick W6.REDTEAM.02).

Question
  I680: Inside a line of B, does the share of t against k grow with the number of
        words with a gallows already written (while the share of ee falls), and does
        this survive a one-step word chain null that preserves the seam?
  I684: In A (hand 1), does the first word of a line carry an extra sign much more
        often when its base would start like the sign seen first on the line above;
        and is the effect weak/absent in B?

Measure
  I680: within-line fixed-effects OLS (group demeaning) on interior k/t words of
        Currier B lines (>=4 words): coefficients bG (per earlier gallows word) and
        bO (per earlier other word) in percentage points for y_t (t vs k) and
        y_ee (word contains "ee"), with classical z and line-cluster-robust z.
        Gallows = any of k,t,p,f; word type k or t only if exactly one appears.
  I684: clash = body line whose base first token equals the visible first sign of
        the line above (mark if present, else base first); statistic = marked at
        clashes vs 500 deals of the mark flag among lines with the same base-first
        sign (per-stratum binomial, seed 20261227), over starts.tsv via
        box.language.attached.evidence() (ZL only). Two cuts (starts letter/base;
        E14 only) and two paragraph segmentations (lenient = W6.RECOUNT.02;
        strict = lab bodies_of) are reported.

Null
  I680: 500 one-step chain texts (first word fixed, next word drawn from the
        corpus-wide successor table, line lengths held; seam preserved) + 100
        within-line shuffles (holds word multiset and gallows counts per line).
  I684: same-base-first deal of the mark flag (500 deals) + synthetic independent
        mark plants.

Control (all run before a manuscript verdict is read)
  I680: CUMUL plant recovers +bG_t and -bG_ee; POS plant loads on bO as well;
        SHUFFLE null gives ~0; CHAIN null is seam-only and does not show the t
        drift of the manuscript.
  I684: COLLISION plant recovers a high marked-at-clash z; INDEPENDENT plant gives
        z ~ 0.

Pre-registration (frozen before this final run; full copy in
  voynich-ledger/logs/W6.REDTEAM.02/prereg_v2.json):
  * I680 gate: CUMUL mean bG_t >= +1.5 pp (mean z >= 3), mean bG_ee <= -1.5
    (mean z <= -3), mean bO_t <= +1.5; POS mean bG_t >= +1.5 and bO_t >= +1.5 with
    bO_t/bG_t >= 0.5; SHUFFLE mean |bG_t|, |bG_ee| <= 1.0 pp and share |z|>=3
    <= 20 %; CHAIN mean bG_t <= +1.5 pp, observed REVA bG_t above all 500 draws and
    bG_ee below all 500 draws, chain seam gap within +-5 pp of the manuscript.
  * I680 verdict: holds if gate passes and REVA/ZL/IT show bG_t >= 1.5 with z >= 3
    and bG_ee <= -1.5 with z <= -3, and CHAIN p <= 0.01 on REVA; numeric agreement
    with the fact row is reported separately (tolerance +-0.25 pp, z +-1.5).
  * I684 gate: COLLISION mean z >= 3 and >= 90 % of texts z >= 3 (both languages);
    INDEPENDENT share z >= 3 <= 10 % and mean |z| <= 1.0 (both languages).
  * I684 verdict: holds if gate passes, A z >= 3 with reach <= 1/500 in both
    segmentations, B z < 3 in both; exact cisla compared verbatim.

Limits
  starts.tsv is ZL only; the extra-sign cut is a corpus annotation (A21/E14) and
  contested signs are not scan-verified here. The I680 chain null is built from the
  REVA vocabulary/transitions and judged against the REVA observed value; ZL/IT
  observed values are the same within 0.03 pp. n_gal + n_oth equals the word
  position, so a model with all three is collinear; the cumulative-vs-position
  question is answered by the CUMUL and POS plants' coefficient patterns.

Run from the repo root (about 1 minute):
  PYTHONPATH=scripts .venv/bin/python3 data/results/2026-12-27_w6_redteam_clock_mark/redteam_clock_mark.py
or from data/:
  PYTHONPATH=../scripts ../.venv/bin/python3 results/2026-12-27_w6_redteam_clock_mark/redteam_clock_mark.py
"""
from __future__ import annotations

import random
import re
import statistics
from collections import Counter, defaultdict

import numpy as np

from box import sources
from box.language import attached

SEED = 20261227
READINGS = ("remotefox", "zl", "it")
CHAIN_DRAWS = 500
SHUFFLE_DRAWS = 100
PLANT_DRAWS = 20
DEALS = 500
PLANT_DEALS = 200
TOKEN = re.compile(r"c[ktpf]h|ch|sh|[a-z]")

FACT_I680 = {
    "ZL": {"tG": 2.84, "tGz": 7.3, "tO": 0.76, "tOz": 1.3, "eG": -2.79, "eGz": -8.8, "eO": 1.08, "eOz": 2.2},
    "IT": {"tG": 2.75, "tGz": 7.1, "tO": 1.08, "tOz": None, "eG": -2.74, "eGz": None, "eO": 1.18, "eOz": None},
    "lab_ZL": {"tG": 2.80, "tO": 0.67, "eG": -2.81, "eO": 1.21},
    "lab_IT": {"tG": 2.73, "tO": 0.98, "eG": -2.71, "eO": 1.33},
}
FACT_I684 = {
    "A": {"lines": 1068, "clashes": 92, "marked": 72, "exp": 47.0, "sd": 3.9, "z": 6.5, "reach": "0/500",
          "hand1": (88, 70, 45.1, 6.3)},
    "B": {"lines": None, "clashes": 90, "marked": 39, "exp": 35.4, "sd": 3.3, "z": 1.1, "reach": "89/500",
          "hand2": (42, 18, 15.8), "hand3": (45, 19, 15.4)},
    "lab_A": {"clashes": 80, "marked": 61, "exp": 41.5, "sd": 3.5, "z": 5.5, "reach": "0/500"},
    "lab_B": {"clashes": 88, "marked": 38, "exp": 32.8, "sd": 3.3, "z": 1.6},
}


# ---------------------------------------------------------------- generic helpers
def mean_sd(xs):
    xs = list(xs)
    return statistics.fmean(xs), (statistics.pstdev(xs) if len(xs) > 1 else 0.0)


def pp(x, nd=2):
    return f"{x:+.{nd}f}"


# ------------------------------------------------------------------- I680: clock
def gallows_type(w: str) -> str:
    has = [g for g in "ktpf" if g in w]
    if not has:
        return ""
    return has[0] if len(has) == 1 else "M"


def any_gal(w: str) -> bool:
    return any(g in w for g in "ktpf")


def load_clock_lines(reading: str, lang: str = "B") -> list[list[str]]:
    out = []
    for p in sources.pages(reading=reading):
        if p.language != lang:
            continue
        for par in p.paragraphs:
            for ln in par:
                ws = [w.written for w in ln if w.written and w.written.isalpha()]
                if len(ws) >= 4:
                    out.append(ws)
    return out


def clock_records(lines: list[list[str]], margin: int = 1):
    """Records (lid, wi, n_gal, n_oth, y_t, y_ee) for interior k/t words."""
    recs = []
    for lid, ws in enumerate(lines):
        L = len(ws)
        if L < 2 * margin + 2:
            continue
        if sum(any_gal(w) for w in ws) < 2:
            continue
        ng = no = 0
        for wi, w in enumerate(ws):
            gt = gallows_type(w)
            if margin <= wi < L - margin and gt in ("k", "t"):
                recs.append((lid, wi, ng, no, 1.0 if gt == "t" else 0.0,
                             1.0 if "ee" in w else 0.0))
            if any_gal(w):
                ng += 1
            else:
                no += 1
    return recs


def line_fe(recs, ycol: int, xcols=(2, 3)):
    """Within-line fixed-effects OLS via group demeaning.

    Returns (beta_pp, z_classical, z_cluster, n_obs, n_groups).
    """
    by = defaultdict(list)
    for r in recs:
        by[r[0]].append(r)
    Xs, ys = [], []
    groups = []
    for lid, grp in by.items():
        if len(grp) < 2:
            continue
        X = np.array([[r[x] for x in xcols] for r in grp], dtype=float)
        y = np.array([r[ycol] for r in grp], dtype=float)
        X -= X.mean(axis=0)
        y -= y.mean()
        Xs.append(X)
        ys.append(y)
        groups.append(len(grp))
    if not Xs:
        k = len(xcols)
        return np.zeros(k), np.zeros(k), np.zeros(k), 0, 0
    X = np.vstack(Xs)
    y = np.concatenate(ys)
    n, k = X.shape
    G = len(groups)
    df = max(1, n - G - k)
    bread = np.linalg.pinv(X.T @ X)
    beta = bread @ (X.T @ y)
    resid = y - X @ beta
    s2 = float(resid @ resid / df)
    se_classic = np.sqrt(np.maximum(1e-18, np.diag(bread) * s2))
    z_classic = beta / se_classic
    # cluster-robust (clusters = lines), small-sample correction
    at = 0
    meat = np.zeros((k, k))
    for c in groups:
        Xg = X[at:at + c]
        ug = resid[at:at + c]
        sg = Xg.T @ ug
        meat += np.outer(sg, sg)
        at += c
    scale = (G / max(1, G - 1)) * ((n - 1) / max(1, n - k))
    V = bread @ meat @ bread * scale
    se_cluster = np.sqrt(np.maximum(1e-18, np.diag(V)))
    z_cluster = beta / se_cluster
    return beta * 100.0, z_classic, z_cluster, n, G


def fit_clock(lines):
    recs = clock_records(lines)
    bt, zt, ztc, n, G = line_fe(recs, 4)
    be, ze, zec, _, _ = line_fe(recs, 5)
    return {"n": n, "G": G,
            "tG": float(bt[0]), "tGz": float(zt[0]), "tGzc": float(ztc[0]),
            "tO": float(bt[1]), "tOz": float(zt[1]), "tOzc": float(ztc[1]),
            "eG": float(be[0]), "eGz": float(ze[0]), "eGzc": float(zec[0]),
            "eO": float(be[1]), "eOz": float(ze[1]), "eOzc": float(zec[1])}


def seam_gap(lines) -> float:
    """P(next starts q | prev ends y) - P(next starts q | prev not y), in pp."""
    yq = [0, 0]
    nq = [0, 0]
    for ln in lines:
        for a, b in zip(ln, ln[1:]):
            if a.endswith("y"):
                yq[0] += 1
                yq[1] += b.startswith("q")
            else:
                nq[0] += 1
                nq[1] += b.startswith("q")
    return 100.0 * (yq[1] / max(1, yq[0]) - nq[1] / max(1, nq[0]))


def build_pools(lines):
    pools = defaultdict(list)
    for ln in lines:
        for w in ln:
            gt = gallows_type(w)
            if gt == "k":
                pools[("k", "ee" in w)].append(w)
            elif gt == "t":
                pools[("t", "ee" in w)].append(w)
            elif any_gal(w):
                pools["other_gal"].append(w)
            else:
                pools["nongal"].append(w)
    succ = defaultdict(list)
    all_succ = []
    for ln in lines:
        for a, b in zip(ln, ln[1:]):
            succ[a].append(b)
            all_succ.append(b)
    return pools, {k: v for k, v in succ.items()}, all_succ


def synth_clock(rng, lines, pools, mode: str, slope_t=0.05, slope_e=0.05, p_gal=0.36):
    """Synthetic Currier-B-shaped text.

    mode='cumul': p_t and p_ee depend on the number of earlier gallows words.
    mode='pos'  : p_t and p_ee depend on the word index in the line.
    """
    out = []
    for ln in lines:
        L = len(ln)
        row = []
        ng = 0
        for j in range(L):
            if rng.random() < p_gal:
                ref = ng if mode == "cumul" else j
                pt = min(0.90, max(0.05, 0.25 + slope_t * ref))
                pe = min(0.90, max(0.02, 0.30 - slope_e * ref))
                g = "t" if rng.random() < pt else "k"
                ee = rng.random() < pe
                pool = pools.get((g, ee)) or pools.get((g, not ee))
                row.append(pool[rng.randrange(len(pool))])
                ng += 1
            else:
                pool = pools["nongal"]
                row.append(pool[rng.randrange(len(pool))])
        out.append(row)
    return out


def synth_chain(rng, lines, succ, all_succ):
    out = []
    for ln in lines:
        row = [ln[0]]
        for _ in range(1, len(ln)):
            sv = succ.get(row[-1])
            row.append(sv[rng.randrange(len(sv))] if sv else all_succ[rng.randrange(len(all_succ))])
        out.append(row)
    return out


def shuffle_within(rng, lines):
    out = []
    for ln in lines:
        a = list(ln)
        rng.shuffle(a)
        out.append(a)
    return out


# ------------------------------------------------------------------- I684: marks
def build_i684_paragraphs(rows, lang, strict: bool, cut: str, include_first: bool = False):
    """Paragraph bodies as lists of (mark, base_first, hand) [and visible token]."""
    paras, cur, page = [], None, None
    for r in rows:
        if r.get("language") != lang:
            if strict:
                cur = None
            continue
        plain = (r.get("place") == "1" and r.get("noise") == "-"
                 and bool(TOKEN.findall(r.get("word", ""))))
        scope = r.get("scope")
        if strict:
            if scope == "shifted" or not plain or r.get("page") != page:
                cur = None
            page = r.get("page")
            if not plain:
                continue
        if scope == "paragraph":
            cur = []
            paras.append(cur)
            if include_first and plain:
                tok_w = TOKEN.findall(r["word"])
                if cut == "letter":
                    letter = r.get("letter") or ""
                    base_w = r["base"] if letter else r["word"]
                else:  # e14 cut
                    ok = r.get("e14") == "1"
                    letter = r.get("first_glyph", "") if ok else ""
                    base_w = r.get("rest", "") if ok else r["word"]
                tok_b = TOKEN.findall(base_w)
                if tok_w and tok_b:
                    cur.append((letter or "-", tok_b[0], r.get("hand", "")))
            continue
        if scope != "line" or cur is None or not plain:
            continue
        tok_w = TOKEN.findall(r["word"])
        if cut == "letter":
            letter = r.get("letter") or ""
            base_w = r["base"] if letter else r["word"]
        else:
            ok = r.get("e14") == "1"
            letter = r.get("first_glyph", "") if ok else ""
            base_w = r.get("rest", "") if ok else r["word"]
        tok_b = TOKEN.findall(base_w)
        if not tok_w or not tok_b:
            continue
        cur.append((letter or "-", tok_b[0], r.get("hand", "")))
    return [p for p in paras if len(p) > 1]


def i684_clashes(paras):
    clashes = []
    for p in paras:
        for i in range(1, len(p)):
            cur, up = p[i], p[i - 1]
            visible_up = up[0] if up[0] != "-" else up[1]
            if cur[1] == visible_up:
                clashes.append((cur, i, len(p)))
    return clashes


def i684_stats(paras, seed=SEED, deals=DEALS, rng=None):
    """Marked at clashes vs same-base-first deal of the mark flag."""
    lines = [e for p in paras for e in p]
    clashes = i684_clashes(paras)
    marked = sum(1 for e, _, _ in clashes if e[0] != "-")
    pool = defaultdict(list)
    for p in paras:
        for e in p:
            pool[e[1]].append(1 if e[0] != "-" else 0)
    cnt = Counter(e[1] for e, _, _ in clashes)
    shares = {s: (sum(v) / len(v), len(v)) for s, v in pool.items()}
    exp = sum(cnt[s] * shares[s][0] for s in cnt)
    if rng is None:
        rng = np.random.default_rng(seed)
    draws = np.zeros(deals, dtype=int)
    for s, c in cnt.items():
        draws += rng.binomial(c, shares[s][0], size=deals)
    sd = float(np.std(draws)) if deals > 1 else 0.0
    z = (marked - exp) / sd if sd > 0 else float("nan")
    reach = int(np.sum(draws >= marked))
    byhand = {}
    for e, _, _ in clashes:
        a, b = byhand.get(e[2], (0, 0))
        byhand[e[2]] = (a + 1, b + (e[0] != "-"))
    # secondary pool definitions (diagnostics only)
    sec = {}
    for mode in ("rank_top", "rank_both", "global"):
        pl = defaultdict(list)
        for p in paras:
            for i, e in enumerate(p):
                key = e[1] if mode == "global" else (e[1], i if mode == "rank_top" else min(i, len(p) - i))
                pl[key].append(1 if e[0] != "-" else 0)
        c2 = Counter(e[1] if mode == "global" else (e[1], i if mode == "rank_top" else min(i, L - i))
                     for e, i, L in clashes)
        exp2 = sum(c2[k] * sum(pl[k]) / len(pl[k]) for k in c2)
        var2 = sum(c2[k] * (sum(pl[k]) / len(pl[k])) * (1 - sum(pl[k]) / len(pl[k])) for k in c2)
        sec[mode] = (exp2, (marked - exp2) / (var2 ** 0.5) if var2 > 0 else float("nan"))
    return {"lines": len(lines), "paras": len(paras), "pairs": len(lines) - len(paras),
            "clashes": len(clashes), "marked": marked, "exp": exp, "sd": sd, "z": z,
            "reach": reach, "deals": deals, "byhand": byhand, "secondary": sec}


def synth_i684(rng, paras, mark_pool, mode: str, p_clash=0.85, p_non=0.10):
    """Synthetic starts text from real paragraph skeletons.

    mode='collision': mark a clash with prob p_clash, a non-clash line with p_non.
    mode='independent': mark every body line with prob p_non, blind to the clash.
    """
    out = []
    for p in paras:
        cur = []
        for i, (_, base_first, hand) in enumerate(p):
            if i == 0:
                clash = False
                vis_up = None
            else:
                up = cur[i - 1]
                vis_up = up[0] if up[0] != "-" else up[1]
                clash = (base_first == vis_up)
            pm = p_clash if (mode == "collision" and clash) else p_non
            if rng.random() < pm:
                mark = mark_pool[rng.randrange(len(mark_pool))]
            else:
                mark = "-"
            cur.append((mark, base_first, hand))
        out.append(cur)
    return out


# ------------------------------------------------------------------------- output
def main():
    print("=" * 100)
    print("W6.REDTEAM.02  independent replication of I680 (gallows clock) and I684 (extra sign at line start)")
    print("Preregistration: frozen before this run (voynich-ledger/logs/W6.REDTEAM.02/prereg_v2.json)")
    print("=" * 100)

    # ---- sources banner (box.sources door only)
    texts = {r: sources.pages(reading=r) for r in READINGS}
    print(sources.banner(texts["remotefox"])[:400] + " ...")
    print()

    # ================================================================ I680
    print("=" * 100)
    print("I680  within-line gallows clock, Currier B, interior k/t words (lines >= 4 words, >= 2 gallows words)")
    print("Definition: gallows = k/t/p/f; y_t = t vs k; y_ee = 'ee' in word; n_gal / n_oth = earlier words with /")
    print("without a gallows; within-line fixed-effects OLS; beta in percentage points; z classical (df n-G-2).")
    print("=" * 100)
    clock_lines = {}
    obs = {}
    for r in READINGS:
        lines = load_clock_lines(r, "B")
        clock_lines[r] = lines
        v = fit_clock(lines)
        obs[r] = v
        print(f"  {r:9s} lines={len(lines):4d} recs={v['n']:5d} G={v['G']:4d} | "
              f"t: bG {pp(v['tG'])} (z {pp(v['tGz'],1)}, cluster {pp(v['tGzc'],1)}) "
              f"bO {pp(v['tO'])} (z {pp(v['tOz'],1)}) | "
              f"ee: bG {pp(v['eG'])} (z {pp(v['eGz'],1)}, cluster {pp(v['eGzc'],1)}) "
              f"bO {pp(v['eO'])} (z {pp(v['eOz'],1)})")
    print(f"  manuscript seam gap (q|prev -y minus q|prev not -y), REVA B lines: {seam_gap(clock_lines['remotefox']):+.2f} pp")
    print("  fact row I680: ZL t +2.84 (z+7.3) / +0.76; ee -2.79 (z-8.8) / +1.08; IT +2.75 (z+7.1) / +1.08; -2.74 / +1.18")
    print("  lab m62:       ZL t +2.80 / +0.67; ee -2.81 / +1.21; IT +2.73 / +0.98; -2.71 / +1.33")

    # plants / nulls
    lines = clock_lines["remotefox"]
    pools, succ, all_succ = build_pools(lines)

    print("\n-- I680 controls (run before the manuscript verdict)")
    rng = random.Random(SEED + 1)
    cum = [fit_clock(synth_clock(rng, lines, pools, "cumul")) for _ in range(PLANT_DRAWS)]
    print(f"  CUMUL plant ({PLANT_DRAWS}): t bG {pp(mean_sd(v['tG'] for v in cum)[0])} "
          f"(z {pp(mean_sd(v['tGz'] for v in cum)[0],1)}), bO_t {pp(mean_sd(v['tO'] for v in cum)[0])}; "
          f"ee bG {pp(mean_sd(v['eG'] for v in cum)[0])} (z {pp(mean_sd(v['eGz'] for v in cum)[0],1)}), "
          f"bO_ee {pp(mean_sd(v['eO'] for v in cum)[0])}")
    c_tg, c_tgz = mean_sd(v["tG"] for v in cum)[0], mean_sd(v["tGz"] for v in cum)[0]
    c_eg, c_egz = mean_sd(v["eG"] for v in cum)[0], mean_sd(v["eGz"] for v in cum)[0]
    c_to = mean_sd(v["tO"] for v in cum)[0]
    pass_cumul = (c_tg >= 1.5 and c_tgz >= 3.0 and c_eg <= -1.5 and c_egz <= -3.0 and c_to <= 1.5)
    print(f"    -> CUMUL pass: {pass_cumul} (need bG_t >= +1.5, z >= 3; bG_ee <= -1.5, z <= -3; bO_t <= +1.5)")

    rng = random.Random(SEED + 2)
    pos = [fit_clock(synth_clock(rng, lines, pools, "pos")) for _ in range(PLANT_DRAWS)]
    p_tg = mean_sd(v["tG"] for v in pos)[0]
    p_to = mean_sd(v["tO"] for v in pos)[0]
    pass_pos = (p_tg >= 1.5 and p_to >= 1.5 and p_to / p_tg >= 0.5 if p_tg else False)
    print(f"  POS plant ({PLANT_DRAWS}): t bG {pp(p_tg)}, bO {pp(p_to)}, bO/bG {p_to / p_tg:.2f}; "
          f"ee bG {pp(mean_sd(v['eG'] for v in pos)[0])}, bO {pp(mean_sd(v['eO'] for v in pos)[0])} -> pass: {pass_pos}")

    rng = random.Random(SEED + 3)
    shuf = [fit_clock(shuffle_within(rng, lines)) for _ in range(SHUFFLE_DRAWS)]
    sh_t = mean_sd(abs(v["tG"]) for v in shuf)[0]
    sh_e = mean_sd(abs(v["eG"]) for v in shuf)[0]
    sh_z3 = sum(1 for v in shuf if abs(v["tGz"]) >= 3 or abs(v["eGz"]) >= 3) / len(shuf)
    pass_shuf = (sh_t <= 1.0 and sh_e <= 1.0 and sh_z3 <= 0.20)
    print(f"  SHUFFLE null ({SHUFFLE_DRAWS}, within-line order): mean|bG_t| {sh_t:.2f}, mean|bG_ee| {sh_e:.2f}, "
          f"share |z|>=3 {sh_z3:.2%} -> pass: {pass_shuf} (need <=1.0, <=1.0, <=20%)")

    rng = random.Random(SEED + 4)
    chain = []
    chain_gap = []
    for i in range(CHAIN_DRAWS):
        L = synth_chain(rng, lines, succ, all_succ)
        chain.append(fit_clock(L))
        if i < 50:
            chain_gap.append(seam_gap(L))
    ch_tg_m, ch_tg_s = mean_sd(v["tG"] for v in chain)
    ch_eg_m, ch_eg_s = mean_sd(v["eG"] for v in chain)
    ch_tgz_m, _ = mean_sd(v["tGz"] for v in chain)
    ch_egz_m, _ = mean_sd(v["eGz"] for v in chain)
    ch_gap_m, _ = mean_sd(chain_gap)
    obs_tg, obs_eg = obs["remotefox"]["tG"], obs["remotefox"]["eG"]
    up_t = sum(1 for v in chain if v["tG"] >= obs_tg)
    lo_e = sum(1 for v in chain if v["eG"] <= obs_eg)
    p_t = (1 + up_t) / (CHAIN_DRAWS + 1)
    p_e = (1 + lo_e) / (CHAIN_DRAWS + 1)
    sh_tz3 = sum(1 for v in chain if v["tGz"] >= 3) / CHAIN_DRAWS
    man_gap = seam_gap(lines)
    pass_chain = (ch_tg_m <= 1.5 and p_t <= 0.01 and p_e <= 0.01 and abs(ch_gap_m - man_gap) <= 5.0)
    print(f"  CHAIN null ({CHAIN_DRAWS}, one-step word chain, line lengths held): "
          f"bG_t mean {pp(ch_tg_m)} sd {ch_tg_s:.2f} (mean z {pp(ch_tgz_m,1)}; share z>=3 {sh_tz3:.1%}) | "
          f"bG_ee mean {pp(ch_eg_m)} sd {ch_eg_s:.2f} (mean z {pp(ch_egz_m,1)})")
    print(f"    chain seam gap mean {ch_gap_m:+.2f} pp vs manuscript {man_gap:+.2f} pp (need within +-5 pp)")
    print(f"    observed REVA bG_t {pp(obs_tg)}: chain draws >= obs {up_t}/{CHAIN_DRAWS} -> "
          f"p_upper {p_t:.4f}; observed bG_ee {pp(obs_eg)}: draws <= obs {lo_e}/{CHAIN_DRAWS} -> p_lower {p_e:.4f}")
    print(f"    -> CHAIN pass: {pass_chain} (need mean chain bG_t <= +1.5, p_t <= 0.01, p_e <= 0.01, seam gap within +-5 pp)")

    gate_680 = bool(pass_cumul and pass_pos and pass_shuf and pass_chain)
    print(f"  CONTROL GATE I680: {'PASS' if gate_680 else 'FAIL'}")

    # numeric agreement flags
    zl, it = obs["zl"], obs["it"]
    def within(a, b, tol):
        return b is not None and abs(a - b) <= tol
    agree = {
        "ZL tG vs fact": within(zl["tG"], 2.84, 0.25), "ZL tGz vs fact": within(zl["tGz"], 7.3, 1.5),
        "ZL eG vs fact": within(zl["eG"], -2.79, 0.25), "ZL eGz vs fact": within(zl["eGz"], -8.8, 1.5),
        "IT tG vs fact": within(it["tG"], 2.75, 0.25), "IT eG vs fact": within(it["eG"], -2.74, 0.25),
        "ZL vs lab tG": within(zl["tG"], 2.80, 0.10), "ZL vs lab eG": within(zl["eG"], -2.81, 0.10),
        "IT vs lab tG": within(it["tG"], 2.73, 0.10), "IT vs lab eG": within(it["eG"], -2.71, 0.10),
    }
    print("  numeric agreement flags: " + ", ".join(f"{k}={'ok' if v else 'MISMATCH'}" for k, v in agree.items()))
    clock_holds = (gate_680 and all(obs[r]["tG"] >= 1.5 and obs[r]["tGz"] >= 3 and
                                    obs[r]["eG"] <= -1.5 and obs[r]["eGz"] <= -3 for r in READINGS)
                   and p_t <= 0.01 and p_e <= 0.01)
    print(f"  VERDICT I680: {'holds (reproduced)' if clock_holds else ('control failed / void' if not gate_680 else 'no')}")

    # ================================================================ I684
    print("\n" + "=" * 100)
    print("I684  extra sign at a line start when the base would start like the line above (starts.tsv, ZL only)")
    print("clash = body line whose base-first token equals the visible first sign of the line above;")
    print("null = mark flag dealt among lines with the same base-first sign (500 deals, seed 20261227).")
    print("=" * 100)
    rows = list(attached.evidence().values())
    variants = {}
    for lang in ("A", "B"):
        for seg, strict in (("LENIENT", False), ("STRICT", True)):
            for cut in ("letter", "e14"):
                key = (lang, seg, cut)
                P = build_i684_paragraphs(rows, lang, strict=strict, cut=cut)
                st = i684_stats(P, seed=SEED, deals=DEALS)
                variants[key] = (P, st)
                print(f"  {lang} {seg:7s} cut={cut:6s}: lines={st['lines']:4d} paras={st['paras']:3d} "
                      f"pairs={st['pairs']:4d} clashes={st['clashes']:3d} marked={st['marked']:3d} "
                      f"exp={st['exp']:.1f}+-{st['sd']:.1f} z={st['z']:+.2f} reach={st['reach']}/{DEALS} "
                      f"byhand={st['byhand']}")
    print("  fact row I684: A 1068 lines, 92 clashes, 72 marked, 47.0+-3.9, z +6.5, 0/500; hand1 70/88 vs 45.1 z+6.3;")
    print("                 B 39/90, 35.4+-3.3, z +1.1 (89/500); hand2 18/42, hand3 19/45")
    print("  lab mark_when_needed: A 61/80 vs 41.5+-3.5 z+5.5 (0/300); B 38/88 vs 32.8+-3.3 z+1.6 (27/300)")
    print("  sensitivity (include paragraph first line as body line, lenient, letter cut):")
    for lang in ("A", "B"):
        P = build_i684_paragraphs(rows, lang, strict=False, cut="letter", include_first=True)
        st = i684_stats(P, seed=SEED, deals=DEALS)
        print(f"    {lang}: lines={st['lines']} clashes={st['clashes']} marked={st['marked']} "
              f"exp={st['exp']:.1f} z={st['z']:+.2f} reach={st['reach']}/{DEALS}")
    print("  secondary null pool diagnostics on LENIENT letter cut (exp, z):")
    for lang in ("A", "B"):
        st = variants[(lang, "LENIENT", "letter")][1]
        print(f"    {lang}: " + ", ".join(f"{k}=({v[0]:.1f}, {v[1]:+.2f})" for k, v in st["secondary"].items()))

    # controls
    print("\n-- I684 controls (run before the manuscript verdict)")
    gate_parts = []
    for lang in ("A", "B"):
        P_real = variants[(lang, "STRICT", "letter")][0]
        marks = [e[0] for p in P_real for e in p if e[0] != "-"]
        rng = random.Random(SEED + 5 + (0 if lang == "A" else 10))
        pos_z = []
        for _ in range(20):
            T = synth_i684(rng, P_real, marks, "collision", p_clash=0.85, p_non=0.10)
            pos_z.append(i684_stats(T, seed=SEED + 11, deals=PLANT_DEALS, rng=np.random.default_rng(SEED + 11))["z"])
        neg_z = []
        for _ in range(30):
            T = synth_i684(rng, P_real, marks, "independent", p_non=0.10)
            neg_z.append(i684_stats(T, seed=SEED + 12, deals=PLANT_DEALS, rng=np.random.default_rng(SEED + 12))["z"])
        pos_pass = (statistics.fmean(pos_z) >= 3.0 and sum(z >= 3 for z in pos_z) / len(pos_z) >= 0.90)
        neg_pass = (sum(z >= 3 for z in neg_z) / len(neg_z) <= 0.10 and abs(statistics.fmean(neg_z)) <= 1.0)
        gate_parts.append(pos_pass and neg_pass)
        print(f"  {lang}: COLLISION plant 20 texts: mean z {statistics.fmean(pos_z):+.2f}, "
              f"min {min(pos_z):+.2f}, share z>=3 {sum(z >= 3 for z in pos_z)}/20 -> {'PASS' if pos_pass else 'FAIL'}")
        print(f"  {lang}: INDEPENDENT plant 30 texts: mean z {statistics.fmean(neg_z):+.2f}, "
              f"share z>=3 {sum(z >= 3 for z in neg_z)}/30 -> {'PASS' if neg_pass else 'FAIL'}")
    gate_684 = all(gate_parts)
    print(f"  CONTROL GATE I684: {'PASS' if gate_684 else 'FAIL'}")

    # verdict + exact-number comparison
    a_len = variants[("A", "LENIENT", "letter")][1]
    a_str = variants[("A", "STRICT", "letter")][1]
    b_len = variants[("B", "LENIENT", "letter")][1]
    b_str = variants[("B", "STRICT", "letter")][1]
    a_holds = (gate_684 and a_len["z"] >= 3 and a_len["reach"] <= 1 and a_str["z"] >= 3 and a_str["reach"] <= 1)
    b_weak = (b_len["z"] < 3 and b_str["z"] < 3)
    print(f"  VERDICT I684: {'A holds' if a_holds else ('control failed / void' if not gate_684 else 'A NOT confirmed')}"
          f"; B {'weak/not (as claimed)' if b_weak else 'NOT weak'}")
    print("  exact-number comparison against the fact recount (LENIENT letter cut):")
    print(f"    A: lines {a_len['lines']} vs 1068; clashes {a_len['clashes']} vs 92; marked {a_len['marked']} vs 72; "
          f"exp {a_len['exp']:.1f} vs 47.0; sd {a_len['sd']:.1f} vs 3.9; z {a_len['z']:+.2f} vs +6.5; "
          f"reach {a_len['reach']}/500 vs 0/500")
    print(f"    B: clashes {b_len['clashes']} vs 90; marked {b_len['marked']} vs 39; "
          f"exp {b_len['exp']:.1f} vs 35.4; sd {b_len['sd']:.1f} vs 3.3; z {b_len['z']:+.2f} vs +1.1; "
          f"reach {b_len['reach']}/500 vs 89/500")
    print("  exact-number comparison against lab mark_when_needed (STRICT letter cut):")
    print(f"    A: clashes {a_str['clashes']} vs 80; marked {a_str['marked']} vs 61; exp {a_str['exp']:.1f} vs 41.5; "
          f"z {a_str['z']:+.2f} vs +5.5")
    print(f"    B: clashes {b_str['clashes']} vs 88; marked {b_str['marked']} vs 38; exp {b_str['exp']:.1f} vs 32.8; "
          f"z {b_str['z']:+.2f} vs +1.6")

    # overall
    print("\n" + "=" * 100)
    print(f"OVERALL W6.REDTEAM.02: I680 {'reproduced (numeric mismatches flagged)' if clock_holds else 'not reproduced/void'}; "
          f"I684 {'A reproduced, B weak (numeric mismatch vs recount)' if (a_holds and b_weak) else 'not reproduced/void'}")
    print("=" * 100)


if __name__ == "__main__":
    main()
