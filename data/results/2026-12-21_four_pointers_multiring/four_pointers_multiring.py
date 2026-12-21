#!/usr/bin/env python3
"""
I614: Multi-ring extension of Astra's four-pink-arrow simultaneous pointer
copying on f57v across R1, R3, and R4 (raw and eody->edy normalized), vs.
100x perturbed 4-arm crosses, 100x length-matched dealt_rings, and positive
planted controls.
"""

from collections import Counter
import csv
from pathlib import Path
import random
import re
import sys

import numpy as np

REPO_ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO_ROOT / "scripts"))

from box import sources, wheel
from box.wheel import dealt_items

OUT_DIR = Path(__file__).resolve().parent
SEED = 20261221
N_STEPS = 68
MAX_K = 3
MAX_WORD_LEN = 10
TOL_DEG = 7.5
N_NULL = 100
PINK_V_SLOTS = (4, 21, 38, 55)
CORE_WORDS = (
    "qokedy",
    "qokeedy",
    "chedy",
    "shedy",
    "daiin",
    "qokaiin",
    "qokeey",
    "ol",
    "chol",
)
CONFIGS = [
    ("R1x4", (1, 1, 1, 1)),
    ("R3x4", (3, 3, 3, 3)),
    ("R4x4", (4, 4, 4, 4)),
    ("R1_R1_R3_R4", (1, 1, 3, 4)),
    ("R1_R3_R3_R4", (1, 3, 3, 4)),
    ("R1_R3_R4_R4", (1, 3, 4, 4)),
]


def wtext(tok):
    r = tok.readings()
    return "".join(r[0]) if r and r[0] else ""


def norm_eody(s):
    return s.replace("eeody", "eedy").replace("eody", "edy")


def mid_deg_item(it):
    a0, a1 = it.glyphs[0].start, it.glyphs[-1].end
    return (a0 + 0.5 * ((a1 - a0) % 360.0)) % 360.0


def load_corpus_counts(ed, lang=None, page_only=None, eody_norm=False):
    cnt = Counter()
    for p in sources.pages(ed):
        if page_only is not None:
            if p.name != page_only:
                continue
        elif lang is not None and p.language != lang:
            continue
        for ln in p.lines():
            for tok in ln:
                s = wtext(tok)
                if s and re.fullmatch(r"[a-z]+", s):
                    cnt[norm_eody(s) if eody_norm else s] += 1
    return cnt


def ring_glyph_stream(items, eody_norm=False):
    gs = []
    for it in items:
        if it.text.startswith("@") or it.text in ("v", "x"):
            continue
        drop_idx = set()
        if eody_norm and "eody" in it.text:
            chars = [g.text for g in it.glyphs]
            for idx in range(len(chars) - 3):
                if chars[idx:idx + 4] == ["e", "o", "d", "y"]:
                    drop_idx.add(idx + 1)
        for idx, g in enumerate(it.glyphs):
            if idx in drop_idx:
                continue
            if re.fullmatch(r"[a-z]+", g.text):
                a0, a1 = g.start, g.end
                m = (a0 + 0.5 * ((a1 - a0) % 360.0)) % 360.0
                gs.append((m, g.text))
    return gs


def pieces_at_angle(gs, ang):
    best_i = None
    best_d = 999.0
    for i, (m, _) in enumerate(gs):
        d = abs(m - ang) % 360.0
        if d > 180.0:
            d = 360.0 - d
        if d < best_d:
            best_d = d
            best_i = i
    if best_i is None or best_d > TOL_DEG:
        return ("",)
    out = [""]
    s = ""
    n = len(gs)
    for k in range(MAX_K):
        s += gs[(best_i + k) % n][1]
        out.append(s)
    return tuple(out)


def produced_vocab(streams, arm_rings, arm_angs, filter_set=None):
    produced = set()
    step_deg = 360.0 / N_STEPS
    for step in range(N_STEPS):
        shift = step * step_deg
        ap = [
            pieces_at_angle(streams[r], (a + shift) % 360.0)
            for r, a in zip(arm_rings, arm_angs)
        ]
        for st in range(4):
            s0, s1, s2, s3 = ap[st], ap[(st + 1) & 3], ap[(st + 2) & 3], ap[(st + 3) & 3]
            for p0 in s0:
                a0 = 1 if p0 else 0
                l0 = len(p0)
                for p1 in s1:
                    l01 = l0 + len(p1)
                    if l01 > MAX_WORD_LEN:
                        continue
                    a01 = a0 + (1 if p1 else 0)
                    w01 = p0 + p1
                    for p2 in s2:
                        l012 = l01 + len(p2)
                        if l012 > MAX_WORD_LEN:
                            continue
                        a012 = a01 + (1 if p2 else 0)
                        w012 = w01 + p2
                        for p3 in s3:
                            if a012 + (1 if p3 else 0) < 2:
                                continue
                            if l012 + len(p3) > MAX_WORD_LEN:
                                continue
                            wd = w012 + p3
                            if filter_set is None or wd in filter_set:
                                produced.add(wd)
    return produced


def coverage_pct(produced, cnt):
    tot = sum(cnt.values())
    if not tot:
        return 0.0, 0
    hits = produced & cnt.keys()
    return 100.0 * sum(cnt[w] for w in hits) / tot, len(hits)


def build_planted_corpus(full_vocab, oov_pool, rng, n_tokens=2000, wheel_frac=0.70):
    elig = sorted(w for w in full_vocab if 2 <= len(w) <= 7)
    oov_words = [w for w, _ in oov_pool.most_common() if w not in full_vocab]
    oov_weights = [oov_pool[w] for w in oov_words]
    n_wheel = int(round(n_tokens * wheel_frac))
    n_oov = n_tokens - n_wheel
    cnt = Counter()
    for _ in range(n_wheel):
        cnt[rng.choice(elig)] += 1
    for w in rng.choices(oov_words, weights=oov_weights, k=n_oov):
        cnt[w] += 1
    return cnt


def write_tsv(path, rows):
    with path.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()), delimiter="\t")
        w.writeheader()
        w.writerows(rows)


def main():
    w_obj = wheel.Wheel(discs="12|34")
    r2 = list(w_obj.items(2))
    pink_angs = tuple(mid_deg_item(r2[i]) for i in PINK_V_SLOTS)
    base_rings = {r: tuple(w_obj.items(r)) for r in (1, 2, 3, 4)}

    corpora_by_mode = {}
    for mode, en in [("RAW", False), ("EODY_NORM", True)]:
        corpora_by_mode[mode] = {
            "ZL_B": load_corpus_counts("zl", lang="B", eody_norm=en),
            "IT_B": load_corpus_counts("it", lang="B", eody_norm=en),
            "ZL_A": load_corpus_counts("zl", lang="A", eody_norm=en),
            "IT_A": load_corpus_counts("it", lang="A", eody_norm=en),
            "f66r": load_corpus_counts("zl", page_only="f66r", eody_norm=en),
        }

    # Pre-generate 100 perturbed crosses and 100 matched dealt wheels (shared across configs for fairness & speed)
    rng = random.Random(SEED)
    pert_crosses = [tuple(sorted(rng.uniform(0.0, 360.0) for _ in range(4))) for _ in range(N_NULL)]
    dealt_wheels = []
    for _ in range(N_NULL):
        d = dealt_items.dealt_rings({r: base_rings[r] for r in (1, 3, 4)}, rng, matched=True)
        d[2] = base_rings[2]
        dealt_wheels.append(d)

    # Build positive planted controls on RAW for R1x4, R3x4, R1_R3_R3_R4
    raw_streams_real = {r: ring_glyph_stream(base_rings[r], eody_norm=False) for r in (1, 3, 4)}
    planted_corpora = {}
    for cname, arm_rings in [("R1x4", (1, 1, 1, 1)), ("R3x4", (3, 3, 3, 3)), ("R1_R3_R3_R4", (1, 3, 3, 4))]:
        full_v = produced_vocab(raw_streams_real, arm_rings, pink_angs, filter_set=None)
        planted_corpora[cname] = build_planted_corpus(full_v, corpora_by_mode["RAW"]["ZL_B"], rng)

    rows_main = []
    rows_planted = []

    for mode, en in [("RAW", False), ("EODY_NORM", True)]:
        real_streams = {r: ring_glyph_stream(base_rings[r], eody_norm=en) for r in (1, 3, 4)}
        dealt_streams = [
            {r: ring_glyph_stream(dw[r], eody_norm=en) for r in (1, 3, 4)}
            for dw in dealt_wheels
        ]
        corps = corpora_by_mode[mode]
        all_words = set().union(*(c.keys() for c in corps.values()))
        if mode == "RAW":
            all_words = all_words | set().union(*(c.keys() for c in planted_corpora.values()))

        for cname, arm_rings in CONFIGS:
            obs_vocab = produced_vocab(real_streams, arm_rings, pink_angs, filter_set=all_words)
            core_hits = [w for w in CORE_WORDS if w in obs_vocab]

            pert_vocabs = [
                produced_vocab(real_streams, arm_rings, pa, filter_set=all_words)
                for pa in pert_crosses
            ]
            dealt_vocabs = [
                produced_vocab(ds, arm_rings, pink_angs, filter_set=all_words)
                for ds in dealt_streams
            ]

            for ds_name, cnt in corps.items():
                obs_cov, obs_types = coverage_pct(obs_vocab, cnt)
                p_covs = np.array([coverage_pct(v, cnt)[0] for v in pert_vocabs])
                d_covs = np.array([coverage_pct(v, cnt)[0] for v in dealt_vocabs])
                rows_main.append({
                    "mode": mode,
                    "config": cname,
                    "arm_rings": ",".join(map(str, arm_rings)),
                    "corpus": ds_name,
                    "obs_cov_pct": round(obs_cov, 3),
                    "obs_types": obs_types,
                    "pert_mean_pct": round(float(p_covs.mean()), 3),
                    "pert_sd_pct": round(float(p_covs.std(ddof=1)), 3),
                    "obs_gt_pert": int(sum(obs_cov > x for x in p_covs)),
                    "dealt_mean_pct": round(float(d_covs.mean()), 3),
                    "dealt_sd_pct": round(float(d_covs.std(ddof=1)), 3),
                    "obs_gt_dealt": int(sum(obs_cov > x for x in d_covs)),
                    "n_null": N_NULL,
                    "core_hits_n": len(core_hits),
                    "core_hits": ",".join(core_hits) if core_hits else "-",
                })

            if mode == "RAW" and cname in planted_corpora:
                pcnt = planted_corpora[cname]
                obs_cov, obs_types = coverage_pct(obs_vocab, pcnt)
                p_covs = np.array([coverage_pct(v, pcnt)[0] for v in pert_vocabs])
                d_covs = np.array([coverage_pct(v, pcnt)[0] for v in dealt_vocabs])
                rows_planted.append({
                    "config": cname,
                    "planted_tokens": sum(pcnt.values()),
                    "obs_cov_pct": round(obs_cov, 3),
                    "obs_types": obs_types,
                    "pert_mean_pct": round(float(p_covs.mean()), 3),
                    "obs_gt_pert": int(sum(obs_cov > x for x in p_covs)),
                    "dealt_mean_pct": round(float(d_covs.mean()), 3),
                    "obs_gt_dealt": int(sum(obs_cov > x for x in d_covs)),
                    "n_null": N_NULL,
                })

    write_tsv(OUT_DIR / "multiring_4pointers.tsv", rows_main)
    write_tsv(OUT_DIR / "planted_controls.tsv", rows_planted)

    print("Planted controls (70% wheel + 30% OOV, 2000 tokens):")
    for r in rows_planted:
        print(
            f"  {r['config']:12s}: obs={r['obs_cov_pct']:5.2f}% | "
            f">pert={r['obs_gt_pert']:3d}/100 (mean {r['pert_mean_pct']:5.2f}%) | "
            f">dealt={r['obs_gt_dealt']:3d}/100 (mean {r['dealt_mean_pct']:5.2f}%)"
        )

    print("\nReal ZL_B & IT_B summary:")
    for r in rows_main:
        if r["corpus"] in ("ZL_B", "IT_B"):
            print(
                f"  [{r['mode']:9s}] {r['config']:12s} {r['corpus']}: cov={r['obs_cov_pct']:5.2f}% "
                f"| >pert={r['obs_gt_pert']:3d}/100 ({r['pert_mean_pct']:5.2f}%) "
                f"| >dealt={r['obs_gt_dealt']:3d}/100 ({r['dealt_mean_pct']:5.2f}%) "
                f"| core({r['core_hits_n']}/9)={r['core_hits']}"
            )


if __name__ == "__main__":
    main()
