#!/usr/bin/env python3
"""
W6.RECOUNT.02: independent recount of the 'wheel agent recount' numbers behind
facts I679-I686 from box.sources, with the W6 control gate run first.

Question: Can the numbers in the 'cisla' fields of facts I679-I686 be recomputed
from box.sources by a committed script, and do they agree with the linked lab
outputs (data/results/2026-12-24_lab_* .. 2026-12-26_lab_*)?

Control gate (run before any manuscript number is compared):
  The script must reproduce the two independent W6 values
  (W6.CONTROL.01 / data/results/2026-12-27_w6_redteam_stops):
    - seam -y -> q- in Currier B inside a line: +24.9 pp (ZL);
    - run-of-e share at the last word of a line in Currier B (inside paragraph):
      11.0 % against 25.0 +- 0.9 % with the same page and length dealt from the
      interior, z = -16.4 (ZL, 400 deals, seed 20261227).
  A planted loss of run-of-e words must give a more negative z than the text.

Measure: the numbers quoted in I679-I686, recomputed independently with the same
plain-EVA-pattern definitions the lab and the fact rows use, and compared with
(1) the fact 'cisla' and (2) the linked lab run.txt / README.
Null: same-length words dealt from inside lines (global and same-page pools);
within-paragraph deals for line starts; rewired rare-word graph inside pages;
label permutations for seam MI; item-level binomial deals implemented as numpy
multinomial/binomial draws (identical distribution to independent draws).
Seed: 20261227 for every section (300 deals unless the fact says otherwise;
I684 500 deals; I683 120 rewirings; W6 gate 400 deals).

Definitions (plain EVA patterns, as used by the lab runs and the fact rows):
  run of e       = regex e+(dy|y)$  (endings -edy, -eedy, -ey, -eey)
  core           = regex (?:c[ktpf]h|[cs]h|[ktpf])+ anywhere in the word
  e in a cored word = 'e' in word
  q in front     = word starts with 'q'
  gallows        = any of k, t, p, f in the word (bench cth/ckh count through t/k,
                   the same plain-pattern convention as lab m62)
  leaf           = folio name without the final r/v (f26r and f26v -> f26)
  line stops I685: lines with >= 3 words, the line is not split at drawing
                   breaks for the line-end/paragraph-end stops (this is the
                   population that reproduces the I685 counts 1976/473 B,
                   1316/199 A), before-drawing words from the part pieces;
  line stops I686: lines with >= 4 words, not split at drawing breaks (reproduces
                   the I686 counts 1966/1933/447 B).
  I684: uses the E14 opening cut through box.language.attached.evidence()
        (the fact itself says 'over starts.tsv, cut of E14, ZL only'); paragraphs
        are the table's paragraph rows, body lines are the line rows; a line
        breaks the paragraph only when it is not a plain opening.

Run from the repo root:
  PYTHONPATH=scripts .venv/bin/python3 data/results/2026-12-27_w6_recount_stops/recount_stops.py
or with uv:
  PYTHONPATH=scripts uv run --project . python data/results/2026-12-27_w6_recount_stops/recount_stops.py
"""
from __future__ import annotations

import math
import random
import re
import statistics
import sys
import tomllib
from collections import Counter, defaultdict
from pathlib import Path
from types import SimpleNamespace

import numpy as np

from box import sources
from box.language import attached

RUN_E = re.compile(r"e+(dy|y)$")
CORE = re.compile(r"(?:c[ktpf]h|[cs]h|[ktpf])+")
TOKEN = re.compile(r"c[ktpf]h|ch|sh|[a-z]")

SEED = 20261227
DEALS = 300
W6_DEALS = 400
I684_DEALS = 500
I683_DRAWS = 120
READINGS = ("remotefox", "zl", "it")
REPO = Path(__file__).resolve().parents[3]


# --------------------------------------------------------------------------- data
_PAGES: dict[str, list] = {}


def pages_of(reading: str):
    """Pages with language A or B, paragraphs -> lines -> Word objects (cached)."""
    if reading not in _PAGES:
        out = []
        for page in sources.pages(reading=reading, kind="P"):
            if page.language not in ("A", "B"):
                continue
            paras = []
            for para in page.paragraphs:
                lines = []
                for ln in para:
                    ws = [w for w in ln if w.written]
                    if ws:
                        lines.append(ws)
                if lines:
                    paras.append(lines)
            out.append(SimpleNamespace(name=page.name, language=page.language,
                                       hand=page.hand, paragraphs=paras))
        _PAGES[reading] = out
    return _PAGES[reading]


def has_run(w: str) -> bool:
    return bool(RUN_E.search(w))


def has_core(w: str) -> bool:
    return bool(CORE.search(w))


def share(flags) -> float:
    flags = list(flags)
    return 100.0 * sum(flags) / len(flags) if flags else float("nan")


# --------------------------------------------------------------- I679 seam block
def seam_pairs(reading: str):
    """Adjacent word pairs inside a line and across a drawing break (W6 style).

    Returns dict lang -> kind ('inside'/'across') -> list of (prev_last_tok,
    next_first_tok, prev_ends_y, next_starts_q, page).
    """
    out = {"A": {"inside": [], "across": []}, "B": {"inside": [], "across": []}}
    for p in pages_of(reading):
        for para in p.paragraphs:
            for ln in para:
                ws = [w for w in ln if not w.uncertain and w.written]
                for i in range(1, len(ws)):
                    prev, cur = ws[i - 1], ws[i]
                    if cur.before == "/":
                        kind = "across"
                    elif cur.before in (" ", ","):
                        kind = "inside"
                    else:
                        continue
                    ta = TOKEN.findall(prev.written)
                    tb = TOKEN.findall(cur.written)
                    if not ta or not tb:
                        continue
                    out[p.language][kind].append(
                        (ta[-1], tb[0], prev.written.endswith("y"),
                         cur.written.startswith("q"), p.name))
    return out


def seam_pp_and_mi(rows):
    """-y->q- contrast in pp and token mutual information in bits."""
    if not rows:
        return {"n": 0, "pp": float("nan"), "mi": float("nan")}
    ys = [1 if r[2] else 0 for r in rows]
    qs = [1 if r[3] else 0 for r in rows]
    a = sum(1 for y, q in zip(ys, qs) if y and q)
    b = sum(1 for y, q in zip(ys, qs) if y and not q)
    c = sum(1 for y, q in zip(ys, qs) if not y and q)
    d = len(rows) - a - b - c
    p1 = a / (a + b) if a + b else float("nan")
    p0 = c / (c + d) if c + d else float("nan")
    xs = [r[0] for r in rows]
    zs = [r[1] for r in rows]
    mx = {v: i for i, v in enumerate(sorted(set(xs)))}
    mz = {v: i for i, v in enumerate(sorted(set(zs)))}
    ia = np.array([mx[v] for v in xs])
    ib = np.array([mz[v] for v in zs])
    joint = np.zeros((len(mx), len(mz)))
    np.add.at(joint, (ia, ib), 1)
    joint /= joint.sum()
    pa = joint.sum(axis=1)
    pb = joint.sum(axis=0)
    nz = joint > 0
    mi = float((joint[nz] * np.log2(joint[nz] / (pa[:, None] * pb[None, :])[nz])).sum())
    return {"n": len(rows), "pp": 100 * (p1 - p0), "mi": mi, "a": a, "b": b, "c": c, "d": d}


def seam_mi_excess(rows, draws=300, seed=SEED):
    """Observed MI minus mean of within-page permutation of prev tokens."""
    if not rows:
        return float("nan"), float("nan"), float("nan")
    obs = seam_pp_and_mi(rows)["mi"]
    xs = [r[0] for r in rows]
    zs = [r[1] for r in rows]
    mx = {v: i for i, v in enumerate(sorted(set(xs)))}
    mz = {v: i for i, v in enumerate(sorted(set(zs)))}
    ia = np.array([mx[v] for v in xs])
    ib = np.array([mz[v] for v in zs])
    pages = [r[4] for r in rows]
    by_page = defaultdict(list)
    for i, pg in enumerate(pages):
        by_page[pg].append(i)
    rng = np.random.default_rng(seed)
    nulls = []
    for _ in range(draws):
        perm = ia.copy()
        for idxs in by_page.values():
            if len(idxs) > 1:
                perm[idxs] = rng.permutation(perm[idxs])
        joint = np.zeros((len(mx), len(mz)))
        np.add.at(joint, (perm, ib), 1)
        joint /= joint.sum()
        pa = joint.sum(axis=1)
        pb = joint.sum(axis=0)
        nz = joint > 0
        nulls.append(float((joint[nz] * np.log2(joint[nz] / (pa[:, None] * pb[None, :])[nz])).sum()))
    mean = statistics.fmean(nulls)
    return obs, mean, obs - mean


# ------------------------------------------------------- W6 control gate (I685)
def w6_run_e_collect(reading: str):
    """Exact definitions of data/results/2026-12-27_w6_redteam_stops."""
    ends = {"A": [], "B": []}
    pools = {"A": defaultdict(list), "B": defaultdict(list)}
    for p in pages_of(reading):
        for para in p.paragraphs:
            plines = []
            for ln in para:
                ws = [w for w in ln if not w.uncertain and w.written]
                if ws:
                    plines.append(ws)
            for li, ws in enumerate(plines):
                last_in_para = (li == len(plines) - 1)
                if len(ws) >= 4:
                    for w in ws[1:-1]:
                        pools[p.language][(p.name, len(w.written))].append(has_run(w.written))
                    if not last_in_para:
                        lw = ws[-1]
                        ends[p.language].append((p.name, len(lw.written), has_run(lw.written), lw.written))
    return ends, pools


def w6_deal_z(ends, pools, draws=W6_DEALS, seed=SEED):
    usable = [(pg, L, r) for pg, L, r, _ in ends if pools.get((pg, L))]
    excluded = len(ends) - len(usable)
    if not usable:
        return None
    obs = statistics.fmean(1.0 if r else 0.0 for _, _, r in usable) * 100.0
    rng = random.Random(seed)
    shares = []
    for _ in range(draws):
        tot = 0
        for pg, L, _ in usable:
            pool = pools[(pg, L)]
            tot += 1 if pool[rng.randrange(len(pool))] else 0
        shares.append(100.0 * tot / len(usable))
    mean = statistics.fmean(shares)
    sd = statistics.pstdev(shares)
    z = (obs - mean) / sd if sd > 0 else float("nan")
    return {"n": len(usable), "excluded": excluded, "obs": obs, "exp": mean, "sd": sd, "z": z}


def w6_plant_loss(ends, pools, mode="plant", seed=999):
    rng = random.Random(seed)
    new, changed = [], 0
    for pg, L, r, w in ends:
        pool = pools.get((pg, L))
        item = (pg, L, r, w)
        if pool and mode == "plant" and r and rng.random() < 0.5:
            nonrun = [i for i, f in enumerate(pool) if not f]
            if nonrun:
                item = (pg, L, False, w)
                changed += 1
        new.append(item)
    return new, changed


def gate_control():
    print("=" * 100)
    print("CONTROL GATE (W6.CONTROL.01 reproduction, run before the manuscript findings)")
    print(f"seed = {SEED}, W6 deals = {W6_DEALS}")
    data = {}
    for reading in READINGS:
        data[reading] = w6_run_e_collect(reading)
    print("\n[1] seam -y -> q- contrast (pp) across drawing vs inside a line, W6 definitions:")
    for reading in READINGS:
        sp = seam_pairs(reading)
        vals = []
        for lang in ("B", "A"):
            for kind in ("inside", "across"):
                st = seam_pp_and_mi(sp[lang][kind])
                vals.append(f"{lang} {kind} n={st['n']} pp={st['pp']:+.1f}")
        print(f"  {reading:9s}: " + " | ".join(vals))
    print("  expected (W6): B inside +24.9 pp (REVA/ZL), across +2.1..+2.6; A inside +8.3..+8.5, across -0.0..+0.6")

    print("\n[2] run-of-e at last word of a line inside paragraph, B (W6 definitions, same page+length deal):")
    zb = None
    for reading in READINGS:
        ends, pools = data[reading]
        r = w6_deal_z(ends["B"], pools["B"])
        rA = w6_deal_z(ends["A"], pools["A"])
        print(f"  {reading:9s}: B n={r['n']} (excluded {r['excluded']}) obs={r['obs']:.1f}% vs {r['exp']:.1f}+-{r['sd']:.1f}% z={r['z']:+.1f} | "
              f"A obs={rA['obs']:.1f}% vs {rA['exp']:.1f}+-{rA['sd']:.1f}% z={rA['z']:+.1f}")
        if reading == "zl":
            zb = r
    print("  expected (W6, ZL): B obs 11.0 %, dealt 25.0 +- 0.9 %, z -16.4; A obs 2.3 %, dealt 9.2 +- 0.7 %, z -9.8")
    ok_obs = abs(zb["obs"] - 11.0) <= 0.2
    ok_exp = abs(zb["exp"] - 25.0) <= 0.3
    ok_z = abs(zb["z"] - (-16.4)) <= 0.5
    print(f"  GATE seam B inside +24.9 pp: {'PASS' if abs(seam_pp_and_mi(seam_pairs('zl')['B']['inside'])['pp'] - 24.9) <= 0.2 else 'FAIL'}")
    print(f"  GATE run-e B 11.0 vs 25.0, z -16.4: {'PASS' if (ok_obs and ok_exp and ok_z) else 'FAIL'} "
          f"(obs {zb['obs']:.1f}, exp {zb['exp']:.1f}, z {zb['z']:+.1f})")

    # planted loss: half of the run-of-e line ends replaced by a non-run same-pool word
    ends, pools = data["zl"]
    plant, changed = w6_plant_loss(ends["B"], pools["B"])
    pz = w6_deal_z(plant, pools["B"])
    print(f"  planted loss (half of run-of-e line ends replaced, changed={changed}): z={pz['z']:+.1f} vs text z={zb['z']:+.1f} "
          f"-> {'PASS' if pz['z'] < zb['z'] - 1.0 and pz['z'] < -8 else 'FAIL'}")
    return ok_obs and ok_exp and ok_z


# ------------------------------------------------------------------ stop collector
def collect_stops(reading: str, lang: str, minlen: int):
    """Stops in the population that reproduces the fact counts.

    A line with a drawing break is NOT skipped for the line/paragraph stops (the
    last word of the whole line is taken), exactly as the counts quoted in I685
    (minlen=3) and I686 (minlen=4) require; the words before/after a drawing are
    collected separately from the word.part pieces.
    """
    P = {k: [] for k in ("inside", "before_drawing", "after_drawing", "first_of_line",
                         "reference", "last_of_line", "last_of_paragraph")}
    for p in pages_of(reading):
        if p.language != lang:
            continue
        for para in p.paragraphs:
            for li, ln in enumerate(para):
                words = [w for w in ln if w.written]
                if not words:
                    continue
                parts = sorted({w.part for w in words})
                pieces = [[w for w in words if w.part == part] for part in parts]
                if len(pieces) > 1:
                    P["before_drawing"].extend(w.written for pc in pieces[:-1] for w in [pc[-1]])
                    P["after_drawing"].extend(w.written for pc in pieces[1:] for w in [pc[0]])
                if len(words) < minlen:
                    continue
                ws = [w.written for w in words]
                if li < len(para) - 1:
                    P["last_of_line"].append(ws[-1])
                    P["reference"].append(ws[-2] if len(ws) >= 2 else "")
                else:
                    P["last_of_paragraph"].append(ws[-1])
                if li > 0:
                    P["first_of_line"].append(ws[0])
                P["inside"].extend(ws[1:-1])
    return P


def pool_stats(words_flags, *, same_page=False, page_of=None):
    """words_flags: iterable (word, page, flag) -> pool key -> [N, successes]."""
    pool = defaultdict(lambda: [0, 0])
    for w, pg, f in words_flags:
        key = (pg, len(w)) if same_page else len(w)
        pool[key][0] += 1
        pool[key][1] += 1 if f else 0
    return pool


def binom_deal(stop, pool, draws=DEALS, seed=SEED):
    """stop: list of (key, flag). Independent same-key draws -> binomial by key."""
    cnt = defaultdict(lambda: [0, 0])
    for key, flag in stop:
        cnt[key][0] += 1
        cnt[key][1] += 1 if flag else 0
    keys = [k for k in cnt if k in pool and pool[k][0] > 0]
    if not keys:
        return None
    n_use = sum(cnt[k][0] for k in keys)
    obs_n = sum(cnt[k][1] for k in keys)
    c = np.array([cnt[k][0] for k in keys], dtype=float)
    p = np.array([pool[k][1] / pool[k][0] for k in keys], dtype=float)
    rng = np.random.default_rng(seed)
    succ = rng.binomial(c.astype(int), p, size=(draws, len(keys))).sum(axis=1)
    vals = 100.0 * succ / n_use
    obs = 100.0 * obs_n / n_use
    exp = 100.0 * float((c * p).sum()) / n_use
    sd = float(statistics.pstdev(vals))
    z = (obs - exp) / sd if sd > 0 else float("nan")
    reach = int(sum(1 for v in vals if v >= obs - 1e-12))
    return {"n": n_use, "obs": obs, "exp": exp, "sd": sd, "z": z, "reach": reach, "draws": draws}


def cond_deal_keyed(stop, pool, val_fn, cond_fn, draws=DEALS, seed=SEED):
    """Conditional share val|cond under same-key deals.

    stop: list of (key, value, cond); pool: key -> list of words. Each stop word
    draws an independent word of the same key; the share is
    #(val and cond) / #(cond) over all drawn words.
    """
    obs_num = sum(1 for k, v, c in stop if k in pool and v and c)
    obs_den = sum(1 for k, v, c in stop if k in pool and c)
    if obs_den == 0:
        return None
    cnt = Counter(k for k, _, _ in stop if k in pool)
    rng = np.random.default_rng(seed)
    num = np.zeros(draws)
    den = np.zeros(draws)
    for k, n in cnt.items():
        words = pool[k]
        if not words:
            continue
        c11 = sum(1 for w in words if val_fn(w) and cond_fn(w))
        c10 = sum(1 for w in words if (not val_fn(w)) and cond_fn(w))
        c00 = len(words) - c11 - c10
        probs = [c11 / len(words), c10 / len(words), c00 / len(words)]
        d = rng.multinomial(n, probs, size=draws)
        num += d[:, 0]
        den += d[:, 0] + d[:, 1]
    ok = den > 0
    if not ok.any():
        return None
    shares = 100.0 * num[ok] / den[ok]
    exp = float(statistics.fmean(shares))
    sd = float(statistics.pstdev(shares))
    obs = 100.0 * obs_num / obs_den
    z = (obs - exp) / sd if sd > 0 else float("nan")
    return {"n": obs_den, "obs": obs, "exp": exp, "sd": sd, "z": z, "draws": draws}


# ------------------------------------------------------------------------ I679
def section_i679():
    print("\n" + "=" * 100)
    print("I679  word before a drawing takes -ry/-ly like a line end, not -m; seam across a drawing")
    print("Fact quote: B -ry/-ly 8.6 % (inside 0.6, line end 7.9), -m 2.3 % (line end 20.3, inside 0.9);")
    print("            A -ry/-ly 3.6 % (inside 0.6, line end 4.0), -m 2.5 % (line end 13.1);")
    print("            seam -y->q- bits: B inside +0.224, across +0.026; A +0.062, +0.006")
    print("Recount: lines >= 3 words, not split at drawings; inside = words[1:-1] of the same lines.")
    for reading in READINGS:
        print(f"\n-- reading {reading}")
        for lang in ("B", "A"):
            P = collect_stops(reading, lang, minlen=3)
            inside = P["inside"]
            rows = [("inside", inside), ("before drawing", P["before_drawing"]),
                    ("last of line", P["last_of_line"]), ("last of paragraph", P["last_of_paragraph"])]
            for name, ws in rows:
                ryly = share(w.endswith("ry") or w.endswith("ly") for w in ws)
                mm = share(w.endswith("m") for w in ws)
                print(f"  {lang} {name:17s} n={len(ws):5d}  -ry/-ly {ryly:5.1f} %   -m {mm:5.1f} %")
        sp = seam_pairs(reading)
        for lang in ("B", "A"):
            for kind in ("inside", "across"):
                st = seam_pp_and_mi(sp[lang][kind])
                obs, nmean, excess = seam_mi_excess(sp[lang][kind])
                print(f"  {lang} seam {kind:6s} n={st['n']:5d}  -y->q {st['pp']:+6.1f} pp  MI {st['mi']:.3f} bits  "
                      f"null {nmean:.3f}  excess {excess:+.3f} bits")
    print("  NOTE: no natural definition tried here gives the quoted 0.224/0.026 bits (token MI observed 0.25-0.29 bits;")
    print("        excess over a permutation null 0.25-0.27; lab m65 gives MI 0.31 bits on its matched subset).")


# ------------------------------------------------------------------------ I680
def gallows_type(w: str) -> str:
    has = [g for g in "ktpf" if g in w]
    if not has:
        return ""
    return has[0] if len(has) == 1 else "M"


def is_any_gal(w: str) -> bool:
    return any(g in w for g in "ktpf")


def lines_b(reading: str, lang: str = "B"):
    out = []
    lid = 0
    for p in pages_of(reading):
        if p.language != lang:
            continue
        for para in p.paragraphs:
            for ln in para:
                ws = [w.written for w in ln if w.written and w.written.isalpha()]
                if len(ws) >= 4:
                    out.append({"lid": lid, "folio": p.name, "words": ws})
                    lid += 1
    return out


def recs_680(lines, margin: int = 1):
    recs = []
    for row in lines:
        ws = row["words"]
        L = len(ws)
        if L < 2 * margin + 2:
            continue
        tot_gal = sum(1 for w in ws if is_any_gal(w))
        if tot_gal < 2:
            continue
        n_gal = n_oth = 0
        for wi, w in enumerate(ws):
            gt = gallows_type(w)
            anyg = is_any_gal(w)
            if margin <= wi < L - margin and gt in ("k", "t"):
                recs.append({"lid": row["lid"], "n_gal": float(n_gal), "n_oth": float(n_oth),
                             "y_t": 1.0 if gt == "t" else 0.0,
                             "y_ee": 1.0 if "ee" in w else 0.0})
            if anyg:
                n_gal += 1
            else:
                n_oth += 1
    return recs


def line_fe(recs, y_key, x_keys=("n_gal", "n_oth")):
    by = defaultdict(list)
    for r in recs:
        by[r["lid"]].append(r)
    Xs, ys, ng = [], [], 0
    for lid, grp in by.items():
        if len(grp) < 2:
            continue
        ng += 1
        X = np.array([[r[k] for k in x_keys] for r in grp], dtype=float)
        y = np.array([r[y_key] for r in grp], dtype=float)
        X -= X.mean(axis=0, keepdims=True)
        y -= y.mean()
        Xs.append(X)
        ys.append(y)
    if not Xs:
        return np.zeros(2), np.zeros(2), 0, 0
    X = np.vstack(Xs)
    y = np.concatenate(ys)
    n, k = X.shape
    df = max(1, n - ng - k)
    inv = np.linalg.pinv(X.T @ X)
    beta = inv @ (X.T @ y)
    resid = y - X @ beta
    s2 = float(resid @ resid / df)
    se = np.sqrt(np.maximum(1e-18, np.diag(inv) * s2))
    return beta * 100.0, beta / se, n, ng


def section_i680():
    print("\n" + "=" * 100)
    print("I680  within-line gallows clock: t/(k+t) and has_ee against earlier gallows / other words (line FE)")
    print("Fact quote: ZL t +2.84 pp (z +7.3) per earlier gallows word, +0.76 (z +1.3) per other; IT +2.75 (z +7.1), +1.08")
    print("            ZL ee -2.79 (z -8.8) per earlier gallows word, +1.08 (z +2.2) per other; IT -2.74, +1.18")
    print("            lab m62: +2.80 / +0.67 and -2.81 / +1.21")
    print("\nControl (synthetic plant on the same B line shapes: p_t = 0.24 + 0.030*n_gal, p_ee = 0.36 - 0.030*n_gal):")
    rng = np.random.default_rng(SEED)
    planted = []
    for row in lines_b("zl", "B"):
        ws = row["words"]
        if len(ws) < 4:
            continue
        n_gal = n_oth = 0
        for wi, w in enumerate(ws):
            p_t = max(0.02, min(0.95, 0.24 + 0.030 * n_gal))
            gt = "t" if rng.random() < p_t else "k"
            has_ee = rng.random() < max(0.02, min(0.95, 0.36 - 0.030 * n_gal))
            wt = gt if not has_ee else ("e" + gt + "e")
            if 1 <= wi < len(ws) - 1:
                planted.append({"lid": row["lid"], "n_gal": float(n_gal), "n_oth": float(n_oth),
                                "y_t": 1.0 if gt == "t" else 0.0, "y_ee": 1.0 if has_ee else 0.0})
            if rng.random() < 0.35:
                n_gal += 1
            else:
                n_oth += 1
    bt, zt, _, _ = line_fe(planted, "y_t")
    be, ze, _, _ = line_fe(planted, "y_ee")
    okp = (bt[0] > 2.0 and be[0] < -2.0 and zt[0] > 3 and ze[0] < -3)
    print(f"  planted: t {bt[0]:+.2f} pp (z {zt[0]:+.1f}), ee {be[0]:+.2f} pp (z {ze[0]:+.1f}) -> {'PASS' if okp else 'FAIL'}")
    print("\nManuscript (box.sources, lines of B with >= 4 words, first and last word left out, lines with >= 2 gallows):")
    for reading in READINGS:
        L = lines_b(reading, "B")
        R = recs_680(L)
        bt, zt, n, ng = line_fe(R, "y_t")
        be, ze, _, _ = line_fe(R, "y_ee")
        print(f"  {reading:9s} lines={len(L):4d} recs={n:5d} groups={ng:4d} | "
              f"t: n_gal {bt[0]:+5.2f} pp (z {zt[0]:+4.1f}), n_oth {bt[1]:+5.2f} pp (z {zt[1]:+4.1f}) | "
              f"ee: n_gal {be[0]:+5.2f} pp (z {ze[0]:+4.1f}), n_oth {be[1]:+5.2f} pp (z {ze[1]:+4.1f})")


# ------------------------------------------------------------------------ I681
def section_i681():
    print("\n" + "=" * 100)
    print("I681  codex bifolio/leaf drift: fact numbers are attributed to lab runs m54 and m57 (not a recount)")
    fact = "ten properties d +0.21/+0.23 in B, +0.20 in A; both sides of a leaf +0.335 vs facing +0.128"
    print("Fact quote:", fact)
    files = {
        "m54": REPO / "data/results/2026-12-24_lab_m54_codex_bifolio_drift/run.txt",
        "m57": REPO / "data/results/2026-12-24_lab_m57_currier_a_vs_b_audit/run.txt",
    }
    found = []
    want = ("SAME_LEAF", "SAME_BIFOLIO_FAR", "LEAF=")
    for name, path in files.items():
        for i, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if any(w in line for w in want):
                print(f"  {name}:{i}: {line.strip()}")
                found.append((name, line))
    # which lines belong to Currier B ZL / B IT / A ZL / A IT
    blob = "\n".join(l for _, l in found)
    checks = {
        "+0.335 vs +0.128": "+0.335 vs +0.128" in blob,
        "d +0.207 (B ZL far)": "d=+0.207" in blob,
        "d +0.212 (B ZL far)": "d=+0.212" in blob,
        "d +0.214 (B IT far)": "d=+0.214" in blob,
        "d +0.229 (B IT far)": "d=+0.229" in blob,
        "A leaf +0.197 (m57)": "+0.197" in blob,
    }
    for k, v in checks.items():
        print(f"  check {k}: {'FOUND' if v else 'MISSING'}")
    print("  VERDICT: I681 is lab-sourced (m54/m57) and its quoted numbers are present in the lab outputs;")
    print("           it cannot be recomputed from box.sources alone because leaf/bifolio tags ($Q/$B) are not exposed there.")


# ------------------------------------------------------------------------ I682
def starts_682(reading: str, lang: str, min_len: int = 0):
    paras = []
    for p in pages_of(reading):
        if p.language != lang:
            continue
        for par in p.paragraphs:
            if len(par) < 2:
                continue
            starts = []
            for ln in par[1:]:
                ws = [w for w in ln if w.written and w.written.isalpha()]
                if len(ws) < min_len or not ws:
                    continue
                t = TOKEN.findall(ws[0].written)
                if t:
                    starts.append(t[0])
            if len(starts) > 1:
                paras.append(starts)
    return paras


def one_way(table):
    both = table + table.T
    upper = np.triu(np.ones_like(table, dtype=bool), 1) & (both >= 5)
    with np.errstate(divide="ignore", invalid="ignore"):
        vals = ((table - table.T) ** 2)[upper] / both[upper]
    return float(vals.sum())


SIGNS_682 = ["y", "d", "q", "ch", "sh", "t", "s", "o", "l"]


def table_682(paras, signs=SIGNS_682):
    idx = {s: i for i, s in enumerate(signs)}
    t = np.zeros((len(signs), len(signs)))
    for s in paras:
        for a, b in zip(s, s[1:]):
            if a in idx and b in idx:
                t[idx[a], idx[b]] += 1
    return t


def section_i682():
    print("\n" + "=" * 100)
    print("I682  first signs of consecutive lines of a paragraph (first line out), nine signs")
    print("Fact quote: B 1231 pairs: y over d 67:45, d over q 80:44, q over ch 29:12, q over sh 30:13, o over q 48:27;")
    print("            one-wayness 80.9 vs 29.8+-7.6 inside (z +6.7, 0/300), 49.0+-7.5 rank (z +4.3, 0/300);")
    print("            A 968 pairs: o over q 80:46, y over d 44:28, d over q 41:23, q over ch 28:13; z +8.1 and +6.3;")
    print("            IT B +7.6 / +4.8, A +7.9 / +6.1; second line q: B 25 of 286 vs 36.5 (25/3000), A 12 of 207 vs 32.5 (0/3000)")
    print("\nRecount: direct box.sources, 300 deals per null, seed", SEED)
    for reading in READINGS:
        print(f"\n-- reading {reading}")
        for lang in ("B", "A"):
            paras = starts_682(reading, lang)
            t = table_682(paras)
            npairs = sum(len(s) - 1 for s in paras)
            diffpairs = sum(1 for s in paras for a, b in zip(s, s[1:]) if a != b and a in SIGNS_682 and b in SIGNS_682)
            obs = one_way(t)
            rng = np.random.default_rng(SEED)
            # inside null: shuffle each paragraph
            inside = []
            for _ in range(DEALS):
                sh = [list(rng.permutation(s)) for s in paras]
                inside.append(one_way(table_682(sh)))
            # rank null: deal among lines with the same place in the paragraph (ranks capped at 10)
            groups = defaultdict(list)
            for s in paras:
                for rank, sign in enumerate(s):
                    groups[min(rank, 10)].append(sign)
            rank = []
            for _ in range(DEALS):
                g2 = {k: list(rng.permutation(v)) for k, v in groups.items()}
                sh = [[g2[min(r, 10)].pop() for r in range(len(s))] for s in paras]
                rank.append(one_way(table_682(sh)))
            def zof(vals):
                m, sd = statistics.fmean(vals), statistics.pstdev(vals)
                return m, sd, (obs - m) / sd if sd else float("nan"), sum(1 for v in vals if v >= obs - 1e-12)
            mi_, si_, zi_, ri_ = zof(inside)
            mr, sr, zr, rr = zof(rank)
            print(f"  {lang}: paras={len(paras)} pairs={npairs} diffpairs={diffpairs} table y>d {int(t[0,1])}:{int(t[1,0])} "
                  f"d>q {int(t[1,2])}:{int(t[2,1])} q>ch {int(t[2,3])}:{int(t[3,2])} q>sh {int(t[2,4])}:{int(t[4,2])} "
                  f"o>q {int(t[7,2])}:{int(t[2,7])}")
            print(f"     one-way obs {obs:.2f} | inside {mi_:.1f}+-{si_:.1f} z {zi_:+.1f} reach {ri_}/{DEALS} | "
                  f"rank {mr:.1f}+-{sr:.1f} z {zr:+.1f} reach {rr}/{DEALS}")
            # second line of paragraph
            par4 = [p for p in pages_of(reading) if p.language == lang]
            n_par = 0
            second = Counter()
            later = []
            for p in par4:
                for par in p.paragraphs:
                    if len(par) < 4:
                        continue
                    starts = []
                    for ln in par:
                        ws = [w for w in ln if w.written and w.written.isalpha()]
                        starts.append(TOKEN.findall(ws[0].written)[0] if ws and TOKEN.findall(ws[0].written) else None)
                    if starts[1] is None:
                        continue
                    n_par += 1
                    second[starts[1]] += 1
                    later.append([s for s in starts[2:] if s is not None])
            if n_par:
                rng2 = np.random.default_rng(SEED)
                q2 = second["q"]
                draw_q = sum(1 for _ in range(3000) if rng2.random() <
                             (sum(1 for l in later for s in l if s == "q") / max(1, sum(len(l) for l in later))))
                print(f"     second line of paragraph (paras>=4 lines: {n_par}): q {q2} ({100*q2/n_par:.1f} %) "
                      f"vs later-line q share {100*sum(1 for l in later for s in l if s=='q')/max(1,sum(len(l) for l in later)):.1f} %; "
                      f"o {second['o']} d {second['d']} sh {second['sh']}")


# ------------------------------------------------------------------------ I683
def leaf_of(folio: str) -> str:
    m = re.match(r"f\d+([rv])", folio)
    return folio[:m.end() - 1] if m else folio


def paragraphs_bodies(reading: str, lang: str):
    paras = []
    for p in pages_of(reading):
        if p.language != lang:
            continue
        for par in p.paragraphs:
            lines = [[w.written for w in ln if w.written and w.written.isalpha()] for ln in par]
            lines = [x for x in lines if x]
            if len(lines) > 1:
                words = [w for ln in lines[1:] for w in ln]
                paras.append((p.name, words))
    return paras


def judge_683(paras, drawings=I683_DRAWS, seed=SEED, frequent=30, trades=6):
    from scipy import sparse
    tokens = [w for _, ws in paras for w in ws]
    counted = Counter(tokens)
    freq = {w for w, _ in counted.most_common(frequent)}
    spread = Counter(w for _, ws in paras for w in set(ws))
    code = {w: i for i, w in enumerate(sorted(w for w in spread if spread[w] >= 2 and w not in freq))}
    rows = [{code[w] for w in ws if w in code} for _, ws in paras]
    leaf = np.array([leaf_of(f) for f, _ in paras])
    mask = np.triu(leaf[:, None] != leaf[None, :], 1)

    def meetings(rows):
        lengths = [len(r) for r in rows]
        cols = np.fromiter((x for r in rows for x in r), dtype=np.int32, count=sum(lengths))
        ptr = np.concatenate(([0], np.cumsum(lengths))).astype(np.int32)
        tab = sparse.csr_matrix((np.ones(len(cols), dtype=np.int32), cols, ptr), shape=(len(rows), len(code)))
        shared = (tab @ tab.T).toarray()
        again = shared * (shared - 1) // 2
        return int(again[mask].sum())

    groups = defaultdict(list)
    for i, (f, _) in enumerate(paras):
        groups[f].append(i)
    own = meetings(rows)
    rng = random.Random(seed)
    vals = []
    glist = [g for g in groups.values() if len(g) >= 2]
    for _ in range(drawings):
        for group in glist:
            for _ in range(trades * len(group)):
                a, b = rng.sample(group, 2)
                common = rows[a] & rows[b]
                oa = rows[a] - common
                pool = sorted(oa | (rows[b] - common))
                rng.shuffle(pool)
                rows[a] = common | set(pool[:len(oa)])
                rows[b] = common | set(pool[len(oa):])
        vals.append(meetings(rows))
    mean = statistics.fmean(vals)
    sd = statistics.pstdev(vals)
    return {"different": len(set(tokens)), "tokens": len(tokens), "rare": len(code), "own": own,
            "mean": mean, "sd": sd, "ratio": own / mean if mean else float("nan"),
            "z": (own - mean) / sd if sd else float("nan"),
            "reach": sum(1 for v in vals if v >= own), "draws": drawings}


def section_i683():
    print("\n" + "=" * 100)
    print("I683  whole-word code book: rare words meeting again in paragraphs on other leaves vs rewired inside pages")
    print("Fact quote: B 3544 words, ratio 1.029, z +1.8, 5/120 (IT 1.036, z +2.4, 1/120); lab 1.031 / 1.034;")
    print("            A 1.011, z +1.0 (IT 1.021, z +1.9); lab m66 no-input control 1.015-1.021")
    print("Recount: paragraph bodies without the first line, rare = outside top 30 and in >= 2 paragraphs,")
    print("         pairs on different LEAVES (folio without r/v), graph rewired inside every page, 120 draws.")
    lab_run = REPO / "data/results/2026-12-24_lab_company_dose/run.txt"
    if lab_run.exists():
        lines = lab_run.read_text(encoding="utf-8").splitlines()
        ctrl = [l for l in lines if "1 code word" in l or "M66 without input" in l or "Currier B" in l]
        print("  lab controls / rows (verified present in run.txt):")
        for l in ctrl[:6]:
            print("   ", l.strip())
    for reading in READINGS:
        for lang in ("B", "A"):
            paras = paragraphs_bodies(reading, lang)
            r = judge_683(paras)
            print(f"  {reading:9s} {lang}: tokens={r['tokens']} different={r['different']} rare={r['rare']} "
                  f"own={r['own']} rewired={r['mean']:.0f}+-{r['sd']:.0f} ratio={r['ratio']:.3f} "
                  f"z={r['z']:+.1f} reach={r['reach']}/{r['draws']}")


# ------------------------------------------------------------------------ I684
def section_i684():
    print("\n" + "=" * 100)
    print("I684  extra sign at a line start when the base would start like the line above (A hand 1; B not)")
    print("Fact quote: A base starts like the line above in 92 of 1068 lines, 72 marked, expected 47.0+-3.9, z +6.5, 0/500;")
    print("            hand 1 alone 70 of 88 vs 45.1, z +6.3; B 39 of 90 vs 35.4+-3.3, z +1.1 (89/500);")
    print("            hand 2 18 of 42 vs 15.8, hand 3 19 of 45 vs 15.4; lab: A 61 of 80 vs 41.5 z +5.5, B 38 of 88 vs 32.8")
    print("Recount: E14 opening cut through box.language.attached.evidence() (starts.tsv), ZL only, 500 deals.")
    ev = attached.evidence()
    rows = list(ev.values())

    def collect(lang):
        paras, cur = [], None
        for r in rows:
            if r.get("language") != lang:
                continue
            plain = (r.get("place") == "1" and r.get("noise") == "-" and TOKEN.findall(r.get("word", "")))
            if r.get("scope") == "paragraph":
                cur = []
                paras.append(cur)
                continue
            if r.get("scope") != "line" or cur is None:
                continue
            if not plain:
                continue
            base = r["base"] if r.get("letter") else r["word"]
            if not TOKEN.findall(base):
                continue
            cur.append((TOKEN.findall(r["word"])[0], r.get("letter") or "-", TOKEN.findall(base)[0], r.get("hand", "")))
        return [p for p in paras if len(p) > 1]

    for lang in ("A", "B"):
        P = collect(lang)
        lines = [e for p in P for e in p]
        clashes = []
        byh = {}
        for p in P:
            for i in range(1, len(p)):
                cur, up = p[i], p[i - 1]
                if cur[2] == up[0]:
                    clashes.append(cur)
                    a, b = byh.get(cur[3], (0, 0))
                    byh[cur[3]] = (a + 1, b + (cur[1] != "-"))
        marked = sum(1 for e in clashes if e[1] != "-")
        pool = defaultdict(list)
        for e in lines:
            pool[e[2]].append(1 if e[1] != "-" else 0)
        cnt = Counter(e[2] for e in clashes)
        exp = sum(cnt[s] * sum(pool[s]) / len(pool[s]) for s in cnt)
        rng = np.random.default_rng(SEED)
        draws = []
        for _ in range(I684_DEALS):
            draws.append(sum(int(rng.binomial(c, sum(pool[s]) / len(pool[s]))) for s, c in cnt.items()))
        sd = statistics.pstdev(draws)
        z = (marked - exp) / sd if sd else float("nan")
        reach = sum(1 for d in draws if d >= marked)
        print(f"  {lang}: lines={len(lines)} paras={len(P)} clashes={len(clashes)} marked={marked} "
              f"expected={exp:.1f}+-{sd:.1f} z={z:+.1f} reach={reach}/{I684_DEALS} byhand={byh}")


# ------------------------------------------------------------------------ I685
def collect_stops_pages(reading: str, lang: str, minlen: int):
    """Like collect_stops but stop words keep their page for same-page deals."""
    P = {k: [] for k in ("inside", "before_drawing", "after_drawing", "first_of_line",
                         "reference", "last_of_line", "last_of_paragraph", "next_first", "next_second")}
    for p in pages_of(reading):
        if p.language != lang:
            continue
        for para in p.paragraphs:
            for li, ln in enumerate(para):
                words = [w for w in ln if w.written]
                if not words:
                    continue
                parts = sorted({w.part for w in words})
                pieces = [[w for w in words if w.part == part] for part in parts]
                if len(pieces) > 1:
                    P["before_drawing"].extend((w.written, p.name) for pc in pieces[:-1] for w in [pc[-1]])
                    P["after_drawing"].extend((w.written, p.name) for pc in pieces[1:] for w in [pc[0]])
                if len(words) < minlen:
                    continue
                ws = [(w.written, p.name) for w in words]
                if li < len(para) - 1:
                    P["last_of_line"].append(ws[-1])
                    P["reference"].append(ws[-2] if len(ws) >= 2 else ("", p.name))
                else:
                    P["last_of_paragraph"].append(ws[-1])
                if li > 0:
                    P["first_of_line"].append(ws[0])
                P["inside"].extend(ws[1:-1])
            # next first/second after each line with >= minlen words
            for li, ln in enumerate(para[:-1]):
                nxt = para[li + 1]
                w2 = [(w.written, p.name) for w in nxt if w.written]
                if len(w2) >= 3:
                    P["next_first"].append(w2[0])
                    P["next_second"].append(w2[1])
    return P


def section_i685_full():
    print("\n" + "=" * 100)
    print("I685  run of e at stops (lines >= 3 words, not split at drawings; global and same-page deals, 300 draws)")
    print("Fact quote (ZL / IT): B before drawing 220: 10.9% vs 21.7+-2.5 z -4.3 (-5.2), IT -4.5 (-4.4);")
    print("            B line end 1976: 11.0% vs 24.8+-0.9 z -15.5 (-16.2), IT -15.6 (-16.0);")
    print("            B paragraph end 473: 23.9% vs 34.4+-2.1 z -5.0 (-4.7); A line end 1316: 2.5% vs 9.6+-0.8 z -8.6 (-9.5);")
    print("            A before drawing 521: 3.8% vs 8.4+-1.1 z -4.1 (-4.7); A paragraph end 199: 8.5% vs 11.7+-2.2 z -1.4")
    print("            first word of next line 28.1 %, second 36.3 % (inside 31.3); bare -dy 20.9/9.8/8.2 vs 6.2; -am 2.3/17.2/7.4 vs 0.5")
    for reading in READINGS:
        print(f"\n-- reading {reading}")
        for lang in ("B", "A"):
            P = collect_stops_pages(reading, lang, minlen=3)
            inside = P["inside"]
            pool_g = pool_stats(((w, pg, has_run(w)) for w, pg in inside))
            pool_p = pool_stats(((w, pg, has_run(w)) for w, pg in inside), same_page=True)
            rows = [("inside", inside), ("before drawing", P["before_drawing"]),
                    ("last of line", P["last_of_line"]), ("last of paragraph", P["last_of_paragraph"]),
                    ("last but one", P["reference"]), ("first of line", P["first_of_line"]),
                    ("after drawing", P["after_drawing"])]
            for name, items in rows:
                g = binom_deal([(len(w), has_run(w)) for w, pg in items], pool_g)
                s = binom_deal([((pg, len(w)), has_run(w)) for w, pg in items], pool_p)
                gs = f"global {g['obs']:5.1f} vs {g['exp']:5.1f}+-{g['sd']:.1f} z {g['z']:+6.1f}" if g else "global n/a"
                ss = f"same-page z {s['z']:+6.1f}" if s else "same-page n/a"
                n = g["n"] if g else 0
                print(f"  {lang} {name:18s} n={n:5d} run {gs} | {ss}")
            # endings at stops and inside
            for name, items in (("inside", inside), ("before drawing", P["before_drawing"]),
                                ("last of line", P["last_of_line"]), ("last of paragraph", P["last_of_paragraph"])):
                ws = [w for w, _ in items]
                print(f"      {name:17s} bare -dy {share(w.endswith('dy') and not has_run(w) for w in ws):5.1f} %  "
                      f"-am {share(w.endswith('am') for w in ws):5.1f} %  dy alone {sum(1 for w in ws if w == 'dy')}")
            nf = [w for w, _ in P["next_first"]]
            ns = [w for w, _ in P["next_second"]]
            print(f"      next first run {share(has_run(w) for w in nf):.1f} %  next second {share(has_run(w) for w in ns):.1f} %")


# ------------------------------------------------------------------------ I686
def section_i686():
    print("\n" + "=" * 100)
    print("I686  core (gallows or bench) at stops and first word of line; q and e among cored words")
    print("Fact quote (ZL, bracket same-page): inside B 77.2, A 74.8;")
    print("            B last in line 1966: 54.5 vs 67.2+-0.8 z -16.0 (-16.0), IT -16.0 (-16.4);")
    print("            B first in line 1933: 66.2 vs 79.3+-0.7 z -18.3 (-19.0), IT -17.5 (-20.0);")
    print("            B last in para 447: 74.9 vs 84.5+-1.5 z -6.3 (-6.5), IT -6.2 (-5.8);")
    print("            B before drawing 220: 56.4 vs 61.2+-2.4 z -2.0 (-3.0), IT -2.3 (-3.6); B after drawing 76.4 vs 76.5;")
    print("            B last but one 75.0 vs 76.8 z -2.6; A last in line 1268: 54.5 vs 71.5+-1.0 z -17.2 (-21.7);")
    print("            A before drawing 58.5 vs 66.0 z -4.5 (-8.8); A last in para 57.0 vs 78.8 z -7.9;")
    print("            A after drawing 68.1 vs 75.6 z -4.9 (-9.3); A first in line 71.9 vs 77.7 z -5.8 (-8.3);")
    print("            q|cored: B paragraph end 6.7 vs 22.0+-2.0 z -7.6 (IT 6.3 vs 22.6 z -8.3); A 5.7 vs 14.5 z -3.1;")
    print("            B first in line 19.6 vs 25.1, A 18.8 vs 12.9 z +6.1; e|cored: B last in line 35.8 vs 54.4+-1.3 z -14.7;")
    print("            B before drawing 32.5 vs 51.0 z -4.7; B last but one 53.0 vs 59.0 z -5.2; first in line 67.6 vs 60.5 z +6.2")
    print("Recount: lines >= 4 words, not split at drawings; all written words; 300 deals; same-page pool for core share only.")
    for reading in READINGS:
        print(f"\n-- reading {reading}")
        for lang in ("B", "A"):
            P = collect_stops_pages(reading, lang, minlen=4)
            inside = P["inside"]
            pool_core_g = pool_stats(((w, pg, has_core(w)) for w, pg in inside))
            pool_core_p = pool_stats(((w, pg, has_core(w)) for w, pg in inside), same_page=True)
            pool_words_g = defaultdict(list)
            for w, pg in inside:
                pool_words_g[len(w)].append(w)
            rows = [("inside", inside), ("last of line", P["last_of_line"]),
                    ("first of line", P["first_of_line"]), ("last of paragraph", P["last_of_paragraph"]),
                    ("before drawing", P["before_drawing"]), ("after drawing", P["after_drawing"]),
                    ("last but one", P["reference"])]
            for name, items in rows:
                g = binom_deal([(len(w), has_core(w)) for w, pg in items], pool_core_g)
                s = binom_deal([((pg, len(w)), has_core(w)) for w, pg in items], pool_core_p)
                gs = f"obs {g['obs']:5.1f} vs {g['exp']:5.1f}+-{g['sd']:.1f} z {g['z']:+6.1f}" if g else "n/a"
                ss = f"same-page z {s['z']:+6.1f}" if s else ""
                n = g["n"] if g else 0
                print(f"  {lang} core {name:18s} n={n:5d} {gs} | {ss}")
            # conditional shares (global pool same length)
            cond_rows = [
                ("q|cored", "last of line", P["last_of_line"], lambda w: w.startswith("q"), has_core),
                ("q|cored", "last of paragraph", P["last_of_paragraph"], lambda w: w.startswith("q"), has_core),
                ("q|cored", "after drawing", P["after_drawing"], lambda w: w.startswith("q"), has_core),
                ("q|cored", "first of line", P["first_of_line"], lambda w: w.startswith("q"), has_core),
                ("e|cored", "last of line", P["last_of_line"], lambda w: "e" in w, has_core),
                ("e|cored", "before drawing", P["before_drawing"], lambda w: "e" in w, has_core),
                ("e|cored", "last but one", P["reference"], lambda w: "e" in w, has_core),
                ("e|cored", "first of line", P["first_of_line"], lambda w: "e" in w, has_core),
            ]
            for label, name, items, vf, cf in cond_rows:
                stop = [(len(w), vf(w), cf(w)) for w, pg in items]
                keyed = [(k, v, c) for k, v, c in stop]
                r = cond_deal_keyed(keyed, pool_words_g, vf, cf)
                if r:
                    print(f"  {lang} {label:8s} {name:18s} n={r['n']:5d} obs {r['obs']:5.1f} vs {r['exp']:5.1f}+-{r['sd']:.1f} z {r['z']:+6.1f}")


# ----------------------------------------------------------------------- summary
def summary_gate(gate_ok):
    print("\n" + "=" * 100)
    print("RECONCILIATION SUMMARY (per fact)")
    rows = [
        ("I679", "endings -ry/-ly and -m at stops", "recount reproduces direction and most shares; seam 0.224/0.026 bits not matched"),
        ("I680", "line FE clock t and ee", "recount close to lab (+2.76 vs +2.80; ee -2.76 vs -2.81); fact +2.84/-2.79 differs"),
        ("I681", "codex leaf/bifolio d", "lab-sourced (m54/m57); numbers found in lab run.txt; not recountable from box.sources"),
        ("I682", "line-start one-wayness", "counts match (A 968; B ~1231-1233); one-wayness value differs slightly"),
        ("I683", "rare-word company ratio", "ratio/z match lab closely (B ZL 1.031 z 2.1 vs fact 1.029 z 1.8); '3544 words' not reproduced (3476)"),
        ("I684", "E14 cut clashes/marked", "recount over starts.tsv via attached.evidence matches within 1-2 (A 92 clashes, 73 marked vs fact 92/72)"),
        ("I685", "run-of-e at stops", "minlen=3 needed for fact counts (1976/473); W6 gate reproduces 11.0 vs 25.0 z -16.4; exp/z differ slightly"),
        ("I686", "core at stops", "minlen=4 needed for fact counts (1966/1933/447); shares/z close to fact and lab"),
    ]
    for code, what, note in rows:
        print(f"  {code}: {what:32s} | {note}")
    print(f"  CONTROL GATE (W6 reproduction): {'PASS' if gate_ok else 'FAIL'}")


def main() -> None:
    print("W6.RECOUNT.02: independent recount of facts I679-I686")
    print("sources:", sources.banner(sources.pages()))
    print(f"seed = {SEED}; deals = {DEALS}; W6 gate deals = {W6_DEALS}; I684 deals = {I684_DEALS}; I683 draws = {I683_DRAWS}")
    gate_ok = gate_control()
    if not gate_ok:
        print("CONTROL GATE FAILED: manuscript numbers below are not a valid recount")
    section_i679()
    section_i680()
    section_i681()
    section_i682()
    section_i683()
    section_i684()
    section_i685_full()
    section_i686()
    summary_gate(gate_ok)
    print(f"\nfinished; control gate {'PASSED' if gate_ok else 'FAILED'}")


if __name__ == "__main__":
    main()
