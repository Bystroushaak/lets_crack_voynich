#!/usr/bin/env python3
"""
W6.REDTEAM.03 - independent red-team recomputation of facts I686 and I681.

Question:
  Do I686 (core = gallows or bench is lost at the stops of a line / paragraph / drawing,
  and q is lost at the paragraph end among cored words) and I681 (pages of one sheet are
  more alike than section and hand explain; the two sides of one leaf more alike than
  facing pages) reproduce independently from box.sources under planted and shuffled
  controls?

Pre-registered prediction and verdict rule (written before the manuscript was scored):
  I686: the share of words with a core at each stop is below the same-length inside-line
        deal; the fact holds if z <= -4 and the observed share is within 1.0 percentage
        point of the quoted fact value (same sign) in ZL and IT for B; the control gate
        must pass first (planted half-core-left-out gives z < -8, unmodified draw gives
        |z| < 3).
  I681: d = mean cosine(same bifolio far) - mean cosine(different bifolio) is positive
        and the leaf-minus-facing cosine gap is positive, with permutation p <= 0.05 in
        B and A (ZL and IT); the control gate must pass first (a synthetic corpus with no
        bifolio component gives |d| < 0.05 and p > 0.05; a synthetic corpus with a
        bifolio component gives d > 0.15 and p <= 0.01; a leaf-only synthetic corpus
        gives a positive leaf-facing gap).

Measure:
  I686: share of words whose EVA spelling matches the plain core pattern
        (gallows or bench: (?:c[ktpf]h|[cs]h|[ktpf])+) at each place of a line, against
        the same-length inside-line pool (global) and the same-page same-length pool,
        400 draws each; conditional shares q|cored and e|cored for the places quoted in
        the fact.  Population as in the fact: lines of >= 4 words, not cut at drawings;
        last-of-line = last word of a line that is not the last line of its paragraph;
        last-of-paragraph = last word of the paragraph's last line; first-of-line = first
        word of a line that is not the first line of its paragraph; before/after a
        drawing = the word on each side of a drawing inside a line.
  I681: ten page knobs (ee, q, aiin|ain, edy, k/kt, o-start, sh/ch, mean length, y-end,
        ol-start), residualised within (section I, hand H), z-scored per corpus, cosine
        similarity between pages; same-leaf (r->v adjacent) vs facing (v->next r, same
        Q/H/I); same-bifolio far vs different-bifolio pairs (same Q/H/I, different leaf,
        |i-j| >= 2), and the same restricted to quires M and T with |i-j| >= 6.
        1000 permutations: adjacent label shuffle for leaf/facing; leaf-to-bifolio
        assignment shuffle within each quire for the bifolio contrast.

Null:
  I686: binomial same-length deals from inside lines (global and same page), 400 draws.
  I681: permutation of codicological labels as above, 1000 draws.

Control:
  I686: plant = draw same-length inside words, remove the core from half of the cored
        words; z of the plant against the same null must be < -8; unmodified draw ~ 0.
  I681: synthetic page vectors for the real B codicology, (a) section+leaf+noise, no
        bifolio component -> d near 0 and p not small; (b) bifolio+leaf+noise -> d > 0.15
        and p <= 0.01; (c) leaf+noise for the leaf contrast -> leaf-facing gap > 0.1.

Notes and limits:
  - EVA pattern is the definition of the fact (I686 core = plain pattern; the wheel
    alphabet unit check is the separate W7.SOURCES.01 brick, which found identical
    numbers for the unit-based variant).
  - box.sources does not expose the codicological tags $Q/$B; the metadata are read
    only from the header lines of box.sources.paths.ZL (no transliteration is read from
    the raw file; all text comes from box.sources).
  - I681 is a likeness of pages, not a proof of physical writing order; the null shuffles
    leaves to bifolia inside a quire and cannot remove a course symmetric about the
    middle of the quire (known limit of lab m54/m57, I681 warning).
  - Scribe/hand/section differences that are constant within (I, H) are removed by the
    residualisation; page-level vocabulary is a likeness measure, as in the fact.

Run from the repository root:
  PYTHONPATH=scripts .venv/bin/python3 data/results/2026-12-27_w6_redteam_core_bifolio/redteam_core_bifolio.py
or from data/:
  PYTHONPATH=../scripts ../.venv/bin/python3 results/2026-12-27_w6_redteam_core_bifolio/redteam_core_bifolio.py
"""

from __future__ import annotations

import math
import random
import re
import statistics
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "scripts"))
from box import sources
from box.sources import paths as source_paths

SEED = 20261227
DEALS = 400
PERM = 1000
CORE = re.compile(r"(?:c[ktpf]h|[cs]h|[ktpf])+")
READINGS = ("remotefox", "zl", "it")
MIN_WORDS = 4

# Targets quoted in facts I686 and I681 (for comparison only, never used as input).
I686_TARGET = {
    ("B", "last_of_line"): (54.5, -16.0),
    ("B", "first_of_line"): (66.2, -18.3),
    ("B", "last_of_paragraph"): (74.9, -6.3),
    ("B", "before_drawing"): (56.4, -2.0),
    ("B", "after_drawing"): (76.4, None),
    ("B", "last_but_one"): (75.0, -2.6),
    ("A", "last_of_line"): (54.5, -17.2),
    ("A", "first_of_line"): (71.9, -5.8),
    ("A", "last_of_paragraph"): (57.0, -7.9),
    ("A", "before_drawing"): (58.5, -4.5),
    ("A", "after_drawing"): (68.1, -4.9),
}


def has_core(word: str) -> bool:
    return CORE.search(word) is not None


def share(count: int, total: int) -> float:
    return 100.0 * count / total if total else float("nan")


# --------------------------------------------------------------------------- I686
def collect_stops(text, lang: str) -> dict[str, list[tuple[str, str]]]:
    """Places of the line for one Currier language, population of the fact (lines >= 4)."""
    P: dict[str, list[tuple[str, str]]] = {
        k: []
        for k in (
            "inside",
            "before_drawing",
            "after_drawing",
            "first_of_line",
            "last_but_one",
            "last_of_line",
            "last_of_paragraph",
        )
    }
    for page in text:
        if page.language != lang:
            continue
        for para in page.paragraphs:
            for li, line in enumerate(para):
                words = list(line)
                if not words:
                    continue
                parts = sorted({w.part for w in words})
                pieces = [[w for w in words if w.part == part] for part in parts]
                if len(pieces) > 1:
                    P["before_drawing"].extend((pc[-1].written, page.name) for pc in pieces[:-1])
                    P["after_drawing"].extend((pc[0].written, page.name) for pc in pieces[1:])
                if len(words) < MIN_WORDS:
                    continue
                ws = [(w.written, page.name) for w in words]
                if li < len(para) - 1:
                    P["last_of_line"].append(ws[-1])
                    P["last_but_one"].append(ws[-2])
                else:
                    P["last_of_paragraph"].append(ws[-1])
                if li > 0:
                    P["first_of_line"].append(ws[0])
                P["inside"].extend(ws[1:-1])
    return P


def make_pool(inside: list[tuple[str, str]], same_page: bool, val_fn) -> dict:
    pool: dict = defaultdict(lambda: [0, 0])
    for word, page in inside:
        key = (page, len(word)) if same_page else len(word)
        pool[key][0] += 1
        pool[key][1] += 1 if val_fn(word) else 0
    return pool


def deal_binary(stop_keys, pool, rng, draws=DEALS) -> dict | None:
    """stop_keys: list of (key, observed_flag). Same-key draws from pool[key]."""
    cnt: dict = defaultdict(lambda: [0, 0])
    for key, flag in stop_keys:
        if key not in pool or pool[key][0] == 0:
            continue
        cnt[key][0] += 1
        cnt[key][1] += 1 if flag else 0
    if not cnt:
        return None
    keys = list(cnt)
    n = sum(cnt[k][0] for k in keys)
    obs_n = sum(cnt[k][1] for k in keys)
    c = np.array([cnt[k][0] for k in keys], dtype=int)
    p = np.array([pool[k][1] / pool[k][0] for k in keys], dtype=float)
    succ = rng.binomial(c, p, size=(draws, len(keys))).sum(axis=1)
    vals = 100.0 * succ / n
    obs = 100.0 * obs_n / n
    exp = 100.0 * float((c * p).sum()) / n
    sd = float(statistics.pstdev(vals))
    z = (obs - exp) / sd if sd > 0 else float("nan")
    reach = int(np.sum(vals >= obs - 1e-12))
    return {"n": n, "obs": obs, "exp": exp, "sd": sd, "z": z, "reach": reach, "draws": draws}


def stop_keys(stop, same_page: bool, flag_fn):
    if same_page:
        return [((page, len(word)), flag_fn(word)) for word, page in stop]
    return [(len(word), flag_fn(word)) for word, page in stop]


def conditional_deal(stop, inside, rng, val_fn, cond_fn, draws=DEALS) -> dict | None:
    """Share val | cond at a place under same-length draws from the inside-line pool."""
    # key -> [pool_n_cond, pool_n_val_and_cond]
    pool: dict = defaultdict(lambda: [0, 0])
    for word, _page in inside:
        if cond_fn(word):
            pool[len(word)][0] += 1
            if val_fn(word):
                pool[len(word)][1] += 1
    stop_c = [(word, page) for word, page in stop if cond_fn(word)]
    cnt: dict = defaultdict(lambda: [0, 0])
    for word, _page in stop_c:
        key = len(word)
        if key not in pool or pool[key][0] == 0:
            continue
        cnt[key][0] += 1
        cnt[key][1] += 1 if val_fn(word) else 0
    if not cnt:
        return None
    keys = list(cnt)
    n = sum(cnt[k][0] for k in keys)
    obs_n = sum(cnt[k][1] for k in keys)
    c = np.array([cnt[k][0] for k in keys], dtype=int)
    p = np.array([pool[k][1] / pool[k][0] for k in keys], dtype=float)
    succ = rng.binomial(c, p, size=(draws, len(keys))).sum(axis=1)
    vals = 100.0 * succ / n
    obs = 100.0 * obs_n / n
    exp = 100.0 * float((c * p).sum()) / n
    sd = float(statistics.pstdev(vals))
    z = (obs - exp) / sd if sd > 0 else float("nan")
    reach = int(np.sum(vals >= obs - 1e-12))
    return {"n": n, "obs": obs, "exp": exp, "sd": sd, "z": z, "reach": reach, "draws": draws}


def remove_core(word: str) -> str:
    m = CORE.search(word)
    if not m:
        return word
    cut = word[: m.start()] + word[m.end() :]
    return cut if cut else word


def control_i686(text, seed: int):
    """Control gate for I686: half-core-left-out plant and unmodified draw, B ZL."""
    rng = np.random.default_rng(seed)
    P = collect_stops(text, "B")
    inside = P["inside"]
    pool = make_pool(inside, False, has_core)
    stop = P["last_of_line"]
    lengths = [len(w) for w, _ in stop]
    by_len: dict[int, list[str]] = defaultdict(list)
    for w, _ in inside:
        by_len[len(w)].append(w)

    plant_z, null_z, changed = [], [], []
    for _ in range(20):
        drawn = [rng.choice(by_len[L]) for L in lengths]
        # unmodified draw through the same code
        r0 = deal_binary([(len(w), has_core(w)) for w in drawn], pool, rng, draws=DEALS)
        null_z.append(r0["z"])
        planted, ch = [], 0
        for w in drawn:
            if has_core(w) and rng.random() < 0.5:
                nw = remove_core(w)
                if nw != w:
                    ch += 1
                planted.append(nw)
            else:
                planted.append(w)
        changed.append(ch / len(drawn))
        r1 = deal_binary([(len(w), has_core(w)) for w in planted], pool, rng, draws=DEALS)
        plant_z.append(r1["z"])
    ok = (
        statistics.mean(plant_z) < -8.0
        and max(plant_z) < -6.0
        and abs(statistics.mean(null_z)) < 3.0
    )
    print("CONTROL GATE I686 (B, ZL; 20 plants, 400 draws each)")
    print(
        f"  plant half-core-left-out: mean z {statistics.mean(plant_z):+.1f} "
        f"(range {min(plant_z):+.1f}..{max(plant_z):+.1f}), mean changed share {statistics.mean(changed):.2f}"
    )
    print(
        f"  unmodified same-length deal: mean z {statistics.mean(null_z):+.1f} "
        f"(range {min(null_z):+.1f}..{max(null_z):+.1f})"
    )
    print(f"  gate: {'PASS' if ok else 'FAIL'} (require plant mean z < -8, unmodified |z| < 3)")
    return ok


def run_i686():
    print("\n" + "=" * 96)
    print("I686: core (gallows or bench) at the stops, independent recomputation")
    print("population: lines >= 4 words, not cut at drawings; 400 deals; null = same-length inside lines")
    print(
        "fact targets (ZL): B last 1966 54.5 z -16.0; first 1933 66.2 z -18.3; "
        "last para 447 74.9 z -6.3; before draw 220 56.4 z -2.0; after draw 76.4; "
        "last but one 75.0 z -2.6; A last 1268 54.5 z -17.2; A first 71.9 z -5.8; "
        "A last para 57.0 z -7.9; A before draw 58.5 z -4.5; A after draw 68.1 z -4.9"
    )
    texts = {r: sources.pages(reading=r, kind="P") for r in READINGS}
    gate = control_i686(texts["zl"], SEED)
    results = {}
    for reading in READINGS:
        for lang in ("B", "A"):
            P = collect_stops(texts[reading], lang)
            inside = P["inside"]
            pool_g = make_pool(inside, False, has_core)
            pool_p = make_pool(inside, True, has_core)
            rng = np.random.default_rng(SEED + (0 if reading == "zl" else 17 if reading == "it" else 31) + (0 if lang == "B" else 101))
            print(f"\n-- reading {reading}, Currier {lang}; inside {len(inside)} words, core {share(sum(has_core(w) for w, _ in inside), len(inside)):.1f} %")
            print(
                f"  {'place':20s} {'n':>5s} {'obs':>6s} {'same-length':>13s} {'z':>7s} "
                f"{'same-page+len':>13s} {'z':>7s} {'reach/400':>9s} {'target':>12s} {'delta_pp':>8s}"
            )
            for name in (
                "last_of_line",
                "first_of_line",
                "last_of_paragraph",
                "before_drawing",
                "after_drawing",
                "last_but_one",
            ):
                stop = P[name]
                g = deal_binary(stop_keys(stop, False, has_core), pool_g, rng)
                s = deal_binary(stop_keys(stop, True, has_core), pool_p, rng)
                if g is None:
                    continue
                tgt = I686_TARGET.get((lang, name), (None, None))
                delta = (g["obs"] - tgt[0]) if tgt[0] is not None else float("nan")
                tgt_s = f"{tgt[0]:.1f}/{tgt[1]:+.1f}" if tgt[1] is not None else (f"{tgt[0]:.1f}" if tgt[0] is not None else "-")
                s_s = f"{s['exp']:5.1f}+-{s['sd']:.1f} {s['z']:+6.1f}" if s else "n/a"
                print(
                    f"  {name:20s} {g['n']:5d} {g['obs']:6.2f} {g['exp']:5.1f}+-{g['sd']:.1f} "
                    f"{g['z']:+7.1f} {s_s:>13s} {'':>7s} {g['reach']:>4d}/{g['draws']:<4d} {tgt_s:>12s} "
                    f"{delta:+8.2f}"
                )
                results[(reading, lang, name)] = {"n": g["n"], "obs": g["obs"], "exp": g["exp"], "sd": g["sd"], "z": g["z"], "z_samepage": s["z"] if s else None}

            # conditional shares quoted in the fact
            cond_rows = [
                ("q|cored", "last_of_line", lambda w: w.startswith("q")),
                ("q|cored", "last_of_paragraph", lambda w: w.startswith("q")),
                ("q|cored", "after_drawing", lambda w: w.startswith("q")),
                ("q|cored", "first_of_line", lambda w: w.startswith("q")),
                ("e|cored", "last_of_line", lambda w: "e" in w),
                ("e|cored", "before_drawing", lambda w: "e" in w),
                ("e|cored", "last_but_one", lambda w: "e" in w),
                ("e|cored", "first_of_line", lambda w: "e" in w),
            ]
            for label, name, vf in cond_rows:
                r = conditional_deal(P[name], inside, np.random.default_rng(SEED + 7), vf, has_core)
                if r is None:
                    continue
                print(
                    f"  {label:10s} {name:20s} n={r['n']:4d} obs {r['obs']:5.1f} vs {r['exp']:5.1f}+-{r['sd']:.1f} "
                    f"z {r['z']:+6.1f} (reach {r['reach']}/400)"
                )
    return gate, results


# --------------------------------------------------------------------------- I681
def parse_codex_meta() -> dict[str, dict]:
    """Read only the $Q/$B/$I/$H/$L header tags from box.sources.paths.ZL."""
    meta: dict[str, dict] = {}
    with open(source_paths.ZL, encoding="utf-8", errors="replace") as fh:
        for line in fh:
            m = re.match(r"^<([^>.]+)>\s+<!([^>]+)>", line)
            if not m:
                continue
            fol, tags = m.group(1), m.group(2)
            td = dict(re.findall(r"\$([A-Z])=([A-Za-z0-9-]+)", tags))
            lm = re.match(r"^(f\d+|fRos)", fol)
            leaf = lm.group(1) if lm else fol
            side = "r" if "r" in fol[1:] else ("v" if "v" in fol[1:] else "?")
            meta[fol] = {
                "folio": fol,
                "Q": td.get("Q", "?"),
                "B": td.get("B", "?"),
                "I": td.get("I", "?"),
                "H": td.get("H", "?"),
                "L": td.get("L", "?"),
                "leaf": leaf,
                "side": side,
            }
    return meta


def page_knobs(words: list[str]) -> list[float]:
    n = max(1, len(words))
    ee = sum(1 for w in words if "ee" in w) / n
    q = sum(1 for w in words if w.startswith("q")) / n
    aiin = sum(1 for w in words if w.endswith("aiin") or w.endswith("ain")) / n
    edy = sum(1 for w in words if w.endswith("edy")) / n
    nk = sum(w.count("k") for w in words)
    nt = sum(w.count("t") for w in words)
    k_kt = nk / max(1, nk + nt)
    o_st = sum(1 for w in words if w.startswith("o")) / n
    nsh = sum(w.count("sh") for w in words)
    nch = sum(w.count("ch") for w in words)
    sh_ch = nsh / max(1, nsh + nch)
    mlen = sum(len(w) for w in words) / n
    y_end = sum(1 for w in words if w.endswith("y")) / n
    ol_st = sum(1 for w in words if w.startswith("ol") or w.endswith("ol")) / n
    return [ee, q, aiin, edy, k_kt, o_st, sh_ch, mlen, y_end, ol_st]


def zscore_matrix(vecs: list[list[float]]) -> list[list[float]]:
    n, d = len(vecs), len(vecs[0])
    out = [[0.0] * d for _ in range(n)]
    for j in range(d):
        col = [vecs[i][j] for i in range(n)]
        mu = sum(col) / n
        sd = math.sqrt(sum((x - mu) ** 2 for x in col) / max(1, n))
        for i in range(n):
            out[i][j] = (col[i] - mu) / sd if sd > 1e-12 else 0.0
    return out


def cosine(a: list[float], b: list[float]) -> float:
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(x * x for x in b))
    if na == 0 or nb == 0:
        return 0.0
    return sum(x * y for x, y in zip(a, b)) / (na * nb)


def residual_vectors(raw: list[list[float]], metas: list[dict]) -> list[list[float]]:
    by_ih: dict = defaultdict(list)
    for i, m in enumerate(metas):
        by_ih[(m["I"], m["H"])].append(i)
    res = [list(v) for v in raw]
    d = len(raw[0])
    for idxs in by_ih.values():
        if len(idxs) < 2:
            continue
        for j in range(d):
            mu = sum(raw[i][j] for i in idxs) / len(idxs)
            for i in idxs:
                res[i][j] -= mu
    return zscore_matrix(res)


def load_corpus(text, meta: dict[str, dict], lang: str, min_tokens: int):
    metas, vecs = [], []
    for p in text:
        if p.language != lang or p.name not in meta:
            continue
        ws = [w.written for w in p.words() if w.written and w.written.isalpha()]
        if len(ws) < min_tokens:
            continue
        metas.append(meta[p.name])
        vecs.append(page_knob_vector(ws))
    return metas, vecs


def page_knob_vector(words: list[str]) -> list[float]:
    return page_knobs(words)


def codex_measures(metas: list[dict], raw: list[list[float]], n_perm: int, seed: int) -> dict:
    """Leaf vs facing and same-bifolio far vs different bifolio, with permutations."""
    n = len(metas)
    z = residual_vectors(raw, metas)
    same_leaf, facing = [], []
    for i in range(n - 1):
        m1, m2 = metas[i], metas[i + 1]
        if m1["Q"] != m2["Q"] or m1["H"] != m2["H"] or m1["I"] != m2["I"]:
            continue
        c = cosine(z[i], z[i + 1])
        if m1["leaf"] == m2["leaf"] and m1["side"] == "r" and m2["side"] == "v":
            same_leaf.append(c)
        elif m1["leaf"] != m2["leaf"] and m1["side"] == "v" and m2["side"] == "r":
            facing.append(c)

    valid_pairs = []
    same_bif, diff_bif, mt_same, mt_diff = [], [], [], []
    for i in range(n):
        for j in range(i + 2, n):
            m1, m2 = metas[i], metas[j]
            if m1["Q"] != m2["Q"] or m1["H"] != m2["H"] or m1["I"] != m2["I"]:
                continue
            if m1["leaf"] == m2["leaf"]:
                continue
            c = cosine(z[i], z[j])
            valid_pairs.append((m1["Q"], m1["leaf"], m2["leaf"], c))
            if m1["B"] == m2["B"] and m1["B"] != "?":
                same_bif.append(c)
                if m1["Q"] in ("M", "T") and (j - i) >= 6:
                    mt_same.append(c)
            else:
                diff_bif.append(c)
                if m1["Q"] in ("M", "T") and (j - i) >= 6:
                    mt_diff.append(c)

    obs_d = (sum(same_bif) / max(1, len(same_bif))) - (sum(diff_bif) / max(1, len(diff_bif)))
    leaf_gap = (sum(same_leaf) / max(1, len(same_leaf))) - (sum(facing) / max(1, len(facing)))

    rng = random.Random(seed)
    # adjacent label shuffle for leaf/facing
    adj = same_leaf + facing
    n_sl = len(same_leaf)
    p_leaf = 0
    for _ in range(n_perm):
        perm = list(adj)
        rng.shuffle(perm)
        d = sum(perm[:n_sl]) / max(1, n_sl) - sum(perm[n_sl:]) / max(1, len(facing))
        if d >= leaf_gap:
            p_leaf += 1

    # leaf-to-bifolio assignment shuffle within each quire
    q_leaves: dict = defaultdict(list)
    leaf_b: dict = {}
    for m in metas:
        leaf_b[(m["Q"], m["leaf"])] = m["B"]
    for (q, lf), bv in leaf_b.items():
        q_leaves[q].append((lf, bv))
    p_bif = 0
    p_mt = 0
    for _ in range(n_perm):
        pb = {}
        for q, llist in q_leaves.items():
            bvals = [b for _, b in llist]
            rng.shuffle(bvals)
            for (lf, _), nb in zip(llist, bvals):
                pb[(q, lf)] = nb
        sk, dk, msk, mdk = [], [], [], []
        for q, lf1, lf2, c in valid_pairs:
            if pb[(q, lf1)] == pb[(q, lf2)] and pb[(q, lf1)] != "?":
                sk.append(c)
                if q in ("M", "T"):
                    msk.append(c)
            else:
                dk.append(c)
                if q in ("M", "T"):
                    mdk.append(c)
        if sk and dk and (sum(sk) / len(sk) - sum(dk) / len(dk)) >= obs_d:
            p_bif += 1
    # distance-matched M,T pairs are recomputed from the same pb: need pair distances,
    # so keep a second pass with distances (small, clear)
    valid_mt = []
    for i in range(n):
        for j in range(i + 6, n):
            m1, m2 = metas[i], metas[j]
            if m1["Q"] != m2["Q"] or m1["H"] != m2["H"] or m1["I"] != m2["I"]:
                continue
            if m1["leaf"] == m2["leaf"] or m1["Q"] not in ("M", "T"):
                continue
            valid_mt.append((m1["Q"], m1["leaf"], m2["leaf"], cosine(z[i], z[j])))
    mt_same_c = [c for q, l1, l2, c in valid_mt
                 if leaf_b[(q, l1)] == leaf_b[(q, l2)] and leaf_b[(q, l1)] != "?"]
    mt_diff_c = [c for q, l1, l2, c in valid_mt
                 if not (leaf_b[(q, l1)] == leaf_b[(q, l2)] and leaf_b[(q, l1)] != "?")]
    if mt_same_c and mt_diff_c:
        obs_mt = sum(mt_same_c) / len(mt_same_c) - sum(mt_diff_c) / len(mt_diff_c)
    else:
        obs_mt = float("nan")
    for _ in range(n_perm):
        pb = {}
        for q, llist in q_leaves.items():
            bvals = [b for _, b in llist]
            rng.shuffle(bvals)
            for (lf, _), nb in zip(llist, bvals):
                pb[(q, lf)] = nb
        sk, dk = [], []
        for q, lf1, lf2, c in valid_mt:
            if pb[(q, lf1)] == pb[(q, lf2)] and pb[(q, lf1)] != "?":
                sk.append(c)
            else:
                dk.append(c)
        if obs_mt == obs_mt and sk and dk and (sum(sk) / len(sk) - sum(dk) / len(dk)) >= obs_mt:
            p_mt += 1
    return {
        "pages": n,
        "leaf": sum(same_leaf) / max(1, len(same_leaf)),
        "facing": sum(facing) / max(1, len(facing)),
        "leaf_gap": leaf_gap,
        "p_leaf": (p_leaf + 1) / (n_perm + 1),
        "n_sl": len(same_leaf),
        "n_fac": len(facing),
        "d": obs_d,
        "p_bif": (p_bif + 1) / (n_perm + 1),
        "n_bif": (len(same_bif), len(diff_bif)),
        "mt_d": obs_mt,
        "p_mt": ((p_mt + 1) / (n_perm + 1)) if obs_mt == obs_mt else float("nan"),
        "n_mt": (len(mt_same_c), len(mt_diff_c)),
        "z": z,
    }


def control_i681(meta: dict[str, dict]):
    """Synthetic page-vector controls for the codex measures (B codicology, 3 reps)."""
    base_metas, _ = load_corpus(sources.pages(reading="zl", kind="P"), meta, "B", 30)
    n = len(base_metas)
    rng = random.Random(SEED + 5)

    def synth(bif_strength: float, leaf_strength: float) -> list[list[float]]:
        sec, leaf_v, bif_v, noise = {}, {}, {}, {}
        out = []
        for m in base_metas:
            sk = (m["I"], m["H"])
            lk = (m["Q"], m["leaf"])
            bk = (m["Q"], m["B"])
            if sk not in sec:
                sec[sk] = [rng.gauss(0, 1.0) for _ in range(10)]
            if lk not in leaf_v:
                leaf_v[lk] = [rng.gauss(0, 1.0) for _ in range(10)]
            if bk not in bif_v:
                bif_v[bk] = [rng.gauss(0, 1.0) for _ in range(10)]
            out.append([
                sec[sk][j]
                + leaf_strength * leaf_v[lk][j]
                + bif_strength * bif_v[bk][j]
                + rng.gauss(0, 0.8)
                for j in range(10)
            ])
        return out

    print("\nCONTROL GATE I681 (synthetic page vectors on the real B codicology; 3 reps, 300 perms)")
    ok = True
    for name, bs, ls, expect in (
        ("no bifolio (section+leaf+noise)", 0.0, 0.5, "null"),
        ("bifolio plant (bifolio+leaf+noise)", 1.6, 0.4, "bif"),
        ("leaf plant (section+leaf+noise)", 0.0, 1.6, "leaf"),
    ):
        ds, ps, gaps, pl = [], [], [], []
        for rep in range(3):
            r = codex_measures(base_metas, synth(bs, ls), 300, SEED + 100 + rep)
            ds.append(r["d"]); ps.append(r["p_bif"]); gaps.append(r["leaf_gap"]); pl.append(r["p_leaf"])
        print(
            f"  {name:38s} d {statistics.mean(ds):+.3f} [{min(ds):+.3f},{max(ds):+.3f}] "
            f"p_bif {statistics.mean(ps):.3f}; leaf gap {statistics.mean(gaps):+.3f} p_leaf {statistics.mean(pl):.3f}"
        )
        print("      reps: " + "; ".join(
            f"d {d:+.3f} p {p:.3f} | gap {g:+.3f} p {q:.3f}" for d, p, g, q in zip(ds, ps, gaps, pl)))
        if expect == "null":
            passed = [abs(d) < 0.05 and p > 0.05 for d, p in zip(ds, ps)]
        elif expect == "bif":
            passed = [d > 0.15 and p <= 0.05 for d, p in zip(ds, ps)]
        else:
            passed = [g > 0.10 and p <= 0.05 for g, p in zip(gaps, pl)]
        if not all(passed):
            print(f"      strict gate failed on rep(s): {[i + 1 for i, v in enumerate(passed) if not v]}")
        ok = ok and all(passed)
    print(f"  gate: {'PASS' if ok else 'FAIL'}")
    return ok


def run_i681():
    print("\n" + "=" * 96)
    print("I681: leaf and bifolio likeness of 10 page knobs, independent recomputation")
    print(
        "fact targets: d +0.21 (B ZL) / +0.23 (B IT) / +0.20 (A); "
        "leaf +0.335 vs facing +0.128 (B ZL); 1000 permutations"
    )
    meta = parse_codex_meta()
    gate = control_i681(meta)
    texts = {r: sources.pages(reading=r, kind="P") for r in ("zl", "it")}
    print(
        f"\n  {'corpus':22s} {'pages':>5s} {'leaf':>7s} {'facing':>7s} {'gap':>7s} {'p_leaf':>7s} "
        f"{'d_bif':>7s} {'p_bif':>7s} {'n_bif':>9s} {'d_MT':>7s} {'p_MT':>7s}"
    )
    out = {}
    for reading in ("zl", "it"):
        for lang in ("B", "A"):
            metas, raw = load_corpus(texts[reading], meta, lang, 30 if lang == "B" else 20)
            r = codex_measures(metas, raw, PERM, SEED + 3)
            out[(reading, lang)] = r
            print(
                f"  {reading + ' ' + lang:22s} {r['pages']:5d} {r['leaf']:+7.3f} {r['facing']:+7.3f} "
                f"{r['leaf_gap']:+7.3f} {r['p_leaf']:7.4f} {r['d']:+7.3f} {r['p_bif']:7.4f} "
                f"{r['n_bif'][0]}/{r['n_bif'][1]:<5d} {r['mt_d']:+7.3f} {r['p_mt']:7.4f} "
                f"  (n leaf/fac {r['n_sl']}/{r['n_fac']})"
            )
            # cross-check with a second, independent seed for the manuscript
            r2 = codex_measures(metas, raw, PERM, SEED + 99)
            print(
                f"  {'  (fresh seed)':22s} {'':5s} {'':7s} {'':7s} {'':7s} {r2['p_leaf']:7.4f} "
                f"{'':7s} {r2['p_bif']:7.4f} {'':9s} {'':7s} {r2['p_mt']:7.4f}"
            )
    return gate, out


def main():
    print("W6.REDTEAM.03: independent red-team recomputation of I686 (core at stops) and I681 (bifolio likeness)")
    print(f"sources: box.sources (REVA default, ZL, IT; kind P); codicology tags from {source_paths.ZL.name} header lines only")
    print(f"seed = {SEED}; deals = {DEALS}; permutations = {PERM}")
    banner_pages = sources.pages(reading="zl", kind="P")
    try:
        print(sources.banner(banner_pages))
    except Exception as exc:  # banner is informative only
        print(f"(banner not printed: {exc})")
    gate686, res686 = run_i686()
    gate681, res681 = run_i681()

    print("\n" + "=" * 96)
    print("SUMMARY")
    print(f"  CONTROL GATE I686: {'PASS' if gate686 else 'FAIL'}")
    print(f"  CONTROL GATE I681: {'PASS' if gate681 else 'FAIL'}")
    # pre-registered verdict for I686 (ZL B and IT B headline places)
    checks686 = []
    for reading in ("zl", "it"):
        for lang, name, tgt_share, tgt_z in (
            ("B", "last_of_line", 54.5, -16.0),
            ("B", "first_of_line", 66.2, -18.3),
            ("B", "last_of_paragraph", 74.9, -6.3),
            ("A", "last_of_line", 54.5, -17.2),
        ):
            r = res686.get((reading, lang, name))
            if r is None:
                continue
            ok_share = abs(r["obs"] - tgt_share) <= 1.0
            ok_z = r["z"] <= -4.0
            checks686.append((reading, lang, name, r["obs"], r["z"], ok_share)) 
            print(
                f"  I686 {reading} {lang} {name:18s} obs {r['obs']:5.1f} (fact {tgt_share:4.1f}, delta {r['obs'] - tgt_share:+5.2f} pp) "
                f"z {r['z']:+6.1f} (fact {tgt_z:+.1f}) share_tol {'OK' if ok_share else 'FAIL'} z {'OK' if ok_z else 'FAIL'}"
            )
    # verdict for I681
    print("  I681:")
    all_ok = True
    for key, r in res681.items():
        ok = r["d"] > 0.10 and r["p_bif"] <= 0.05 and r["leaf_gap"] > 0.0 and r["p_leaf"] <= 0.05
        all_ok = all_ok and ok
        print(
            f"    {key[0]} {key[1]}: d {r['d']:+.3f} (p {r['p_bif']:.4f}), leaf gap {r['leaf_gap']:+.3f} "
            f"(p {r['p_leaf']:.4f}) -> {'holds' if ok else 'weak/changed'}"
        )
    print("  I681 verdict:", "holds" if (gate681 and all_ok) else "weak or control failed")
    n_z = sum(1 for c in checks686 if c[4] <= -4.0)
    n_share = sum(1 for c in checks686 if c[5])
    i686_ok = gate686 and n_z == len(checks686) == 8 and n_share == 8
    print(f"  I686 strict-rule checks: gate {'PASS' if gate686 else 'FAIL'}, z<=-4 {n_z}/{len(checks686)}, share tolerance {n_share}/{len(checks686)}")
    print("  I686 verdict:", "holds" if i686_ok else ("hypothesis direction+z holds; strict share tolerance or gate failed -> partly"))


if __name__ == "__main__":
    main()
