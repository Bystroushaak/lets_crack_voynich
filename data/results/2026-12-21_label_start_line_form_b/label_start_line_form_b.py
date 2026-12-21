#!/usr/bin/env python3
"""
I643: Standalone o- labels as start-line copying from f57v Ring 2
(RemoteFox's popisek_jako_radek, Form b, 26 Oct 2026).

Follows data/results/2026-12-21_label_start_line_form_b/plan.md (seed 20261221).
Directly loads canonical labels/prose via box.sources.pages and physical Ring-2
angles via box.sources.wheel.glyphs(2).
"""

from __future__ import annotations

import csv
import itertools
import math
import pathlib
import random
import re
import sys
import time
from collections import Counter, defaultdict

import numpy as np

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
SCRIPTS_DIR = REPO_ROOT / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from box.sources import pages, wheel  # noqa: E402

OUT_DIR = pathlib.Path(__file__).resolve().parent
SEED = 20261221
N_DRAWS = 200
NEAR5 = frozenset({"l", "d", "r", "k", "t"})
WRITTEN12_SET = frozenset({"l", "d", "r", "v", "x", "k", "m", "f", "t", "s", "y", "e"})


def folio_parity(name: str) -> str | None:
    m = re.search(r"(\d+)", str(name))
    if not m:
        return None
    return "ODD" if (int(m.group(1)) % 2) == 1 else "EVEN"


def first_units(wd) -> tuple[str, ...]:
    out = []
    for pos in wd.units:
        if pos and pos[0]:
            out.extend(str(x) for x in pos[0])
    return tuple(out)


def load_ring2_geometry() -> tuple[list[str], dict[str, float], dict[str, int], list[float], float]:
    """
    Directly load physical Ring-2 glyph coordinates from box.sources.wheel.glyphs(2).
    Returns:
      row_syms: 17 canonical row symbols at places 0..16 (row_syms[0] == 'o')
      sym_fwd_deg: dict symbol -> mean forward angular distance (deg) from place 0 ('o') across 4 copies
      sym_place: dict symbol -> place index 0..16
      place_fwd_deg: list of length 17, mean forward deg from place 0
      o0_deg: physical midpoint angle of place 0 copy 0 (start line ~308-310 deg)
    """
    r2 = list(wheel.glyphs(2))
    assert len(r2) == 68, f"Expected 68 Ring-2 glyphs, got {len(r2)}"
    o0_deg = 0.5 * (r2[0].start + r2[0].end)

    # Check all 4 copies of place 0 are 'o'
    q_o_angles = []
    for q in range(4):
        g0 = r2[q * 17]
        assert g0.text.strip() == "o", f"Copy {q} place 0 is {g0.text!r}, expected 'o'"
        q_o_angles.append(0.5 * (g0.start + g0.end))

    row_syms = [r2[p].text.strip() for p in range(17)]
    place_fwd_deg = [0.0]
    for p in range(1, 17):
        angs = []
        for q in range(4):
            gp = r2[q * 17 + p]
            ang_p = 0.5 * (gp.start + gp.end)
            fwd = (ang_p - q_o_angles[q]) % 360.0
            angs.append(fwd)
        place_fwd_deg.append(float(np.mean(angs)))

    sym_fwd_deg = {row_syms[p]: place_fwd_deg[p] for p in range(17)}
    sym_place = {row_syms[p]: p for p in range(17)}
    return row_syms, sym_fwd_deg, sym_place, place_fwd_deg, o0_deg


def load_labels_and_prose(reading: str) -> dict:
    """
    Load all canonical standalone labels (kind='L', len(ln)==1, len(units)>=2, excl. f57v),
    interior prose words (kind='P', wi>=1, len(units)>=2), line-start words (wi==0),
    and A23 margin signs (wd.sign).
    """
    lbl_pages = list(pages(reading=reading, kind="L"))
    prs_pages = list(pages(reading=reading, kind="P"))

    all_labels = []  # dicts: page, parity, hand, picture, written, units, u0, u1, L
    o_labels = []
    for pg in lbl_pages:
        if pg.name == "f57v":
            continue
        par = folio_parity(pg.name)
        for pa in pg.paragraphs:
            for ln in pa:
                if len(ln) != 1:
                    continue
                wd = ln[0]
                us = first_units(wd)
                if len(us) < 2:
                    continue
                rec = {
                    "page": pg.name,
                    "parity": par,
                    "hand": str(pg.hand),
                    "picture": str(pg.picture),
                    "written": wd.written,
                    "units": us,
                    "u0": us[0],
                    "u1": us[1],
                    "L": len(us),
                }
                all_labels.append(rec)
                if us[0] == "o":
                    o_labels.append(rec)

    prose_int_o = []   # interior (wi >= 1) o-words
    lstart_o = []      # line-initial (wi == 0) o-words
    lstart_any = []    # line-initial (wi == 0) any word (>= 1 unit)
    a23_pairs = []     # (sign, first_unit)

    for pg in prs_pages:
        if pg.name == "f57v":
            continue
        par = folio_parity(pg.name)
        for pa in pg.paragraphs:
            for ln in pa:
                if not ln:
                    continue
                for wi, wd in enumerate(ln):
                    us = first_units(wd)
                    if not us:
                        continue
                    if wi == 0:
                        if wd.sign:
                            a23_pairs.append((str(wd.sign), us[0]))
                        lstart_any.append(
                            {
                                "page": pg.name,
                                "parity": par,
                                "hand": str(pg.hand),
                                "u0": us[0],
                                "L": len(us),
                            }
                        )
                        if len(us) >= 2 and us[0] == "o":
                            lstart_o.append(
                                {
                                    "page": pg.name,
                                    "parity": par,
                                    "hand": str(pg.hand),
                                    "u1": us[1],
                                    "L": len(us),
                                }
                            )
                    else:
                        if len(us) >= 2 and us[0] == "o":
                            prose_int_o.append(
                                {
                                    "page": pg.name,
                                    "parity": par,
                                    "hand": str(pg.hand),
                                    "written": wd.written,
                                    "u1": us[1],
                                    "L": len(us),
                                }
                            )

    return {
        "all_labels": all_labels,
        "o_labels": o_labels,
        "prose_int_o": prose_int_o,
        "lstart_o": lstart_o,
        "lstart_any": lstart_any,
        "a23_pairs": a23_pairs,
    }


def filter_stratum(records: list[dict], hand_grp: str, parity: str) -> list[dict]:
    out = []
    for r in records:
        if parity == "ODD" and r["parity"] != "ODD":
            continue
        if parity == "EVEN" and r["parity"] != "EVEN":
            continue
        h = r["hand"]
        if hand_grp == "H1" and h != "1":
            continue
        if hand_grp == "H2" and h != "2":
            continue
        if hand_grp == "H4" and h != "4":
            continue
        if hand_grp == "H12" and h not in ("1", "2"):
            continue
        out.append(r)
    return out


def jsd(c1: Counter, c2: Counter) -> float:
    """Jensen-Shannon divergence (base 2, in bits) between two discrete Counters."""
    n1 = sum(c1.values())
    n2 = sum(c2.values())
    if n1 == 0 or n2 == 0:
        return 0.0
    keys = set(c1.keys()) | set(c2.keys())
    val = 0.0
    for k in keys:
        p = c1[k] / n1
        q = c2[k] / n2
        m = 0.5 * (p + q)
        if p > 0:
            val += 0.5 * p * math.log2(p / m)
        if q > 0:
            val += 0.5 * q * math.log2(q / m)
    return val


def t_over_kt(u1_list: list[str]) -> float:
    nt = sum(1 for u in u1_list if u == "t")
    nk = sum(1 for u in u1_list if u == "k")
    return nt / (nt + nk) if (nt + nk) > 0 else 0.0


def near5_share(u1_list: list[str]) -> float:
    if not u1_list:
        return 0.0
    return sum(1 for u in u1_list if u in NEAR5) / len(u1_list)


def build_matched_pools(
    labels: list[dict],
    prose: list[dict],
    same_page: bool,
    only_r2: bool = False,
) -> tuple[list[dict], list[list[str]], float]:
    """
    For each label in labels, build the exact matching pool of interior prose u1 values:
      - if same_page=True: strictly same page & exact length L (fallback L+-1, L+-2 on same page;
        drop label if page has 0 prose o-words)
      - if same_page=False: strictly same hand & exact length L (fallback L+-1, L+-2 in same hand;
        drop label if hand has 0 prose o-words)
    If only_r2=True, filter both labels and prose pools to u1 in WRITTEN12_SET.
    Returns (kept_labels, pools_of_u1, exact_length_match_frac).
    """
    prs_use = [r for r in prose if (not only_r2 or r["u1"] in WRITTEN12_SET)]
    lbl_use = [r for r in labels if (not only_r2 or r["u1"] in WRITTEN12_SET)]

    by_key_len = defaultdict(list)
    by_key_all = defaultdict(list)
    for r in prs_use:
        key = r["page"] if same_page else r["hand"]
        by_key_len[(key, r["L"])].append(r["u1"])
        by_key_all[key].append((r["L"], r["u1"]))

    kept = []
    pools = []
    n_exact = 0
    for r in lbl_use:
        key = r["page"] if same_page else r["hand"]
        if key not in by_key_all:
            continue
        exact = by_key_len.get((key, r["L"]))
        if exact:
            kept.append(r)
            pools.append(exact)
            n_exact += 1
        else:
            # Nearest length strictly within same page/hand
            avail = by_key_all[key]
            best_d = min(abs(L_p - r["L"]) for L_p, _ in avail)
            near = [u for L_p, u in avail if abs(L_p - r["L"]) == best_d]
            kept.append(r)
            pools.append(near)

    frac = n_exact / len(kept) if kept else 0.0
    return kept, pools, frac


def expected_prose_counter(pools: list[list[str]]) -> Counter:
    """Exact analytical expected prose u1 distribution for the given per-label pools."""
    exp = Counter()
    for pool in pools:
        inv = 1.0 / len(pool)
        for u in pool:
            exp[u] += inv
    return exp


# ---------------------------------------------------------------------------
# Clean, independent planted label generators (zero real-label contamination)
# ---------------------------------------------------------------------------

def generate_planted_text_u1s(
    pools: list[list[str]],
    delta_t: float,
    seed: int,
) -> list[str]:
    """
    Purely synthetic o-label u1 list drawn cleanly from each label's matched prose pool,
    tilted by +delta_t toward 't' (drawn proportionally from all non-'t' units).
    """
    rng = random.Random(seed)
    out = []
    for pool in pools:
        nt = sum(1 for u in pool if u == "t")
        n = len(pool)
        if nt == 0 or nt == n or delta_t <= 0.0:
            # If pool has no 't', inject 't' directly with prob delta_t
            if nt == 0 and delta_t > 0.0 and rng.random() < delta_t:
                out.append("t")
            else:
                out.append(pool[rng.randrange(n)])
            continue
        p0 = nt / n
        p1 = min(0.95, p0 + delta_t)
        if rng.random() < p1:
            out.append("t")
        else:
            non_t = [u for u in pool if u != "t"]
            out.append(non_t[rng.randrange(len(non_t))])
    return out


def generate_planted_geo_u1s(
    pools: list[list[str]],
    sym_fwd_deg: dict[str, float],
    mix_copier: float,
    seed: int,
) -> list[str]:
    """
    Purely synthetic start-line copier on physical f57v Ring 2:
    With prob mix_copier, draws u1 from WRITTEN12 with weight exp(-fwd_deg(0->u)/25 deg);
    with prob 1 - mix_copier, draws u1 from the matched prose pool.
    """
    rng = random.Random(seed)
    w12 = sorted(WRITTEN12_SET)
    ws = [math.exp(-sym_fwd_deg[u] / 25.0) for u in w12]
    tot = sum(ws)
    cdf = []
    acc = 0.0
    for w in ws:
        acc += w / tot
        cdf.append(acc)

    out = []
    for pool in pools:
        if rng.random() < mix_copier:
            u = rng.random()
            idx = 0
            while idx < len(cdf) - 1 and u > cdf[idx]:
                idx += 1
            out.append(w12[idx])
        else:
            out.append(pool[rng.randrange(len(pool))])
    return out


# ---------------------------------------------------------------------------
# Part 1: Text Distribution of 2nd Unit After Leading o (FORM_B_TEXT)
# ---------------------------------------------------------------------------

def run_part1_cell(
    u1_obs: list[str],
    pools: list[list[str]],
    seed: int,
    n_draws: int = N_DRAWS,
) -> dict:
    n = len(u1_obs)
    if n == 0:
        return {"n_lbl": 0}
    c_obs = Counter(u1_obs)
    c_exp = expected_prose_counter(pools)

    obs_jsd = jsd(c_obs, c_exp)
    exp_t_kt = c_exp["t"] / max(1e-12, c_exp["t"] + c_exp["k"])
    obs_t_kt = t_over_kt(u1_obs)
    obs_dt = obs_t_kt - exp_t_kt
    exp_n5 = sum(c_exp[u] for u in NEAR5) / max(1e-12, sum(c_exp.values()))
    obs_n5 = near5_share(u1_obs)
    obs_dn5 = obs_n5 - exp_n5

    rng = random.Random(seed)
    null_jsd = []
    null_dt = []
    null_dn5 = []
    for _ in range(n_draws):
        draw = [pool[rng.randrange(len(pool))] for pool in pools]
        c_d = Counter(draw)
        null_jsd.append(jsd(c_d, c_exp))
        null_dt.append(t_over_kt(draw) - exp_t_kt)
        null_dn5.append(near5_share(draw) - exp_n5)

    return {
        "n_lbl": n,
        "jsd": obs_jsd,
        "jsd_null": float(np.mean(null_jsd)),
        "wins_jsd": int(sum(obs_jsd > x for x in null_jsd)),
        "t_kt_lbl": obs_t_kt,
        "t_kt_prs": exp_t_kt,
        "delta_t_kt": obs_dt,
        "wins_dt": int(sum(obs_dt > x for x in null_dt)),
        "near5_lbl": obs_n5,
        "near5_prs": exp_n5,
        "delta_near5": obs_dn5,
        "wins_dn5": int(sum(obs_dn5 > x for x in null_dn5)),
    }


# ---------------------------------------------------------------------------
# Part 2: Direct Physical f57v Ring-2 Proximity to Start Line 308 deg
# ---------------------------------------------------------------------------

def mean_fwd_deg(u1_list: list[str], ang_map: dict[str, float]) -> float:
    vals = [ang_map[u] for u in u1_list if u in ang_map]
    return float(np.mean(vals)) if vals else 0.0


def run_part2_cell(
    u1_obs: list[str],
    type_u1_obs: list[str],
    pools: list[list[str]],
    row_syms: list[str],
    place_fwd_deg: list[float],
    sym_fwd_deg: dict[str, float],
    seed: int,
    n_draws: int = N_DRAWS,
) -> dict:
    """
    Evaluate physical f57v Ring-2 proximity of o-label 2nd units (filtered to WRITTEN12)
    against:
      - 200x RING2_PERM_ALL16 (permute all 16 non-o places 1..16)
      - 200x RING2_PERM_WRITTEN12 (permute only the 12 written signs among their 12 drawn angles)
      - 200x PROSE_MATCHED (1:1 matched interior o-prose draws on drawn Ring 2)
    Lower mean forward angle = closer to start line 308 deg (so wins = sum(obs < null)).
    """
    n = len(u1_obs)
    if n == 0:
        return {"n_lbl": 0}

    obs_deg = mean_fwd_deg(u1_obs, sym_fwd_deg)
    obs_type_deg = mean_fwd_deg(type_u1_obs, sym_fwd_deg)

    # Expected matched prose angle on drawn Ring 2
    exp_prs_deg = float(np.mean([mean_fwd_deg(pool, sym_fwd_deg) for pool in pools]))
    obs_delta_deg = obs_deg - exp_prs_deg

    rng = random.Random(seed)

    # 1. RING2_PERM_ALL16
    syms_16 = row_syms[1:]
    angs_16 = place_fwd_deg[1:]
    n16_tok = []
    n16_typ = []
    for _ in range(n_draws):
        perm = list(syms_16)
        rng.shuffle(perm)
        amap = {s: a for s, a in zip(perm, angs_16)}
        n16_tok.append(mean_fwd_deg(u1_obs, amap))
        n16_typ.append(mean_fwd_deg(type_u1_obs, amap))

    # 2. RING2_PERM_WRITTEN12
    w12_places = [p for p in range(1, 17) if row_syms[p] in WRITTEN12_SET]
    w12_syms = [row_syms[p] for p in w12_places]
    w12_angs = [place_fwd_deg[p] for p in w12_places]
    n12_tok = []
    n12_typ = []
    for _ in range(n_draws):
        perm = list(w12_syms)
        rng.shuffle(perm)
        amap = {s: a for s, a in zip(perm, w12_angs)}
        n12_tok.append(mean_fwd_deg(u1_obs, amap))
        n12_typ.append(mean_fwd_deg(type_u1_obs, amap))

    # 3. PROSE_MATCHED (1:1 draw on drawn Ring 2)
    np_tok = []
    for _ in range(n_draws):
        draw = [pool[rng.randrange(len(pool))] for pool in pools]
        np_tok.append(mean_fwd_deg(draw, sym_fwd_deg))

    return {
        "n_lbl": n,
        "n_types": len(type_u1_obs),
        "mean_deg_lbl": obs_deg,
        "mean_deg_prs": exp_prs_deg,
        "delta_deg": obs_delta_deg,
        "mean_deg_type": obs_type_deg,
        "R16_mean": float(np.mean(n16_tok)),
        "R16_wins_tok": int(sum(obs_deg < x for x in n16_tok)),
        "R16_wins_typ": int(sum(obs_type_deg < x for x in n16_typ)),
        "R12_mean": float(np.mean(n12_tok)),
        "R12_wins_tok": int(sum(obs_deg < x for x in n12_tok)),
        "R12_wins_typ": int(sum(obs_type_deg < x for x in n12_typ)),
        "PM_wins_tok": int(sum(obs_deg < x for x in np_tok)),
    }


# ---------------------------------------------------------------------------
# Part 3: General Label u0->u1 vs A23 Margin-Sign sign->u0 Table
# ---------------------------------------------------------------------------

def run_part3_a23(
    all_labels: list[dict],
    a23_pairs: list[tuple[str, str]],
    seed: int,
    plant_mix: float | None = None,
) -> dict:
    """
    Compare row-centered transition matrix P(u1 | label u0=s) vs P(u0 | A23 sign=s)
    across all shared signs s with >= 5 occurrences in both.
    """
    lbl_by_s = defaultdict(Counter)
    for r in all_labels:
        lbl_by_s[r["u0"]][r["u1"]] += 1

    a23_by_s = defaultdict(Counter)
    for s, u0 in a23_pairs:
        a23_by_s[s][u0] += 1

    shared = sorted(s for s in set(lbl_by_s) & set(a23_by_s) if sum(lbl_by_s[s].values()) >= 5 and sum(a23_by_s[s].values()) >= 5)
    if len(shared) < 2:
        return {"n_shared": len(shared), "shared_signs": "".join(shared), "cos_a23": 0.0, "wins": 0, "n_null": 0}

    # Optional clean synthetic plant
    if plant_mix is not None:
        rng_p = random.Random(seed + 999)
        pooled_lbl = []
        for s in shared:
            for u, c in lbl_by_s[s].items():
                pooled_lbl.extend([u] * c)
        new_lbl = defaultdict(Counter)
        for s in shared:
            n_s = sum(lbl_by_s[s].values())
            a23_pool = []
            for u, c in a23_by_s[s].items():
                a23_pool.extend([u] * c)
            for _ in range(n_s):
                if rng_p.random() < plant_mix:
                    new_lbl[s][a23_pool[rng_p.randrange(len(a23_pool))]] += 1
                else:
                    new_lbl[s][pooled_lbl[rng_p.randrange(len(pooled_lbl))]] += 1
        lbl_by_s = new_lbl

    vocab = sorted(set().union(*[set(lbl_by_s[s]) | set(a23_by_s[s]) for s in shared]))
    v_idx = {u: i for i, u in enumerate(vocab)}

    def mat_from(dct, order):
        m = np.zeros((len(order), len(vocab)), dtype=np.float64)
        for ri, s in enumerate(order):
            tot = sum(dct[s].values())
            for u, c in dct[s].items():
                m[ri, v_idx[u]] = c / tot
        m -= m.mean(axis=0, keepdims=True)
        return m

    m_l = mat_from(lbl_by_s, shared)
    m_a = mat_from(a23_by_s, shared)

    def cos_m(a, b):
        na, nb = float(np.linalg.norm(a)), float(np.linalg.norm(b))
        return float(np.sum(a * b) / (na * nb)) if (na > 1e-12 and nb > 1e-12) else 0.0

    obs = cos_m(m_l, m_a)

    # Exact permutation if |shared| <= 5 (<= 120 perms -> also check 200 draws if >= 5)
    if len(shared) <= 4:
        perms = [list(p) for p in itertools.permutations(shared)]
        nulls = [cos_m(mat_from(lbl_by_s, p), m_a) for p in perms]
        return {
            "n_shared": len(shared),
            "shared_signs": "".join(shared),
            "cos_a23": obs,
            "null_mean": float(np.mean(nulls)),
            "wins": int(sum(obs > x for x in nulls)),
            "n_null": len(nulls),
        }

    rng = random.Random(seed)
    nulls = []
    for _ in range(N_DRAWS):
        p = list(shared)
        rng.shuffle(p)
        nulls.append(cos_m(mat_from(lbl_by_s, p), m_a))
    return {
        "n_shared": len(shared),
        "shared_signs": "".join(shared),
        "cos_a23": obs,
        "null_mean": float(np.mean(nulls)),
        "wins": int(sum(obs > x for x in nulls)),
        "n_null": N_DRAWS,
    }


# ---------------------------------------------------------------------------
# Startup sanity checks (100% pass required before main run)
# ---------------------------------------------------------------------------

def run_sanity_checks(
    row_syms: list[str],
    place_fwd_deg: list[float],
    sym_fwd_deg: dict[str, float],
    o0_deg: float,
    zl_data: dict,
) -> None:
    print("=== STARTUP SANITY CHECKS ===")

    # Check 1: Physical Ring-2 angle monotonicity and start-line anchor
    assert row_syms[0] == "o" and abs(o0_deg - 308.0) <= 2.5, f"Unexpected start line: {row_syms[0]}@{o0_deg}"
    for p in range(1, 16):
        assert place_fwd_deg[p] < place_fwd_deg[p + 1], f"Non-monotonic Ring-2 angle at p={p}"
    print(
        f"  [Check 1] Physical f57v Ring 2 verified: 68 places, o@0={o0_deg:.1f} deg, "
        f"strictly increasing fwd_deg {place_fwd_deg[1]:.1f}..{place_fwd_deg[16]:.1f} deg."
    )

    # Check 2: Zero f57v labels, exact length match fraction > 95% on H12
    assert all(r["page"] != "f57v" for r in zl_data["o_labels"])
    h12_l = filter_stratum(zl_data["o_labels"], "H12", "FULL")
    h12_p = filter_stratum(zl_data["prose_int_o"], "H12", "FULL")
    kept, pools, ex_frac = build_matched_pools(h12_l, h12_p, same_page=False, only_r2=False)
    print(f"  [Check 2] ZL H12 o-labels={len(kept)}, exact-length match={100*ex_frac:.1f}%, zero f57v/wi==0 leakage.")
    assert ex_frac > 0.95, f"Low exact length match fraction: {ex_frac}"

    # Check 3: Naive scalar loop vs fast mean_fwd_deg & t_over_kt across 50 random draws
    rng = random.Random(SEED)
    kept_r2, pools_r2, _ = build_matched_pools(h12_l, h12_p, same_page=False, only_r2=True)
    max_diff = 0.0
    for _ in range(50):
        draw = [pool[rng.randrange(len(pool))] for pool in pools_r2]
        fast_m = mean_fwd_deg(draw, sym_fwd_deg)
        naive_m = sum(sym_fwd_deg[u] for u in draw) / len(draw)
        fast_t = t_over_kt(draw)
        nt = sum(1 for u in draw if u == "t")
        nk = sum(1 for u in draw if u == "k")
        naive_t = nt / (nt + nk) if (nt + nk) else 0.0
        max_diff = max(max_diff, abs(fast_m - naive_m), abs(fast_t - naive_t))
    print(f"  [Check 3] Metric exactness vs naive scalar loop (50 draws): max_diff={max_diff:.3e}")
    assert max_diff < 1e-12
    print("  ALL 3 STARTUP SANITY CHECKS PASSED 100%.\n")


# ---------------------------------------------------------------------------
# Static 3-panel SVG diagram
# ---------------------------------------------------------------------------

def write_svg_diagram(
    row_syms: list[str],
    place_fwd_deg: list[float],
    unit_rows: list[dict],
    p1_lookup: dict,
    out_path: pathlib.Path,
) -> None:
    W, H = 1220, 470
    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
        "<style>",
        '  text { font-family: "DejaVu Sans", Arial, sans-serif; fill: #222; }',
        "  .title { font-size: 16px; font-weight: bold; }",
        "  .sub { font-size: 11px; fill: #555; }",
        "  .panel { font-size: 13px; font-weight: bold; }",
        "  .lbl { font-size: 10px; fill: #444; }",
        "  .grid { stroke: #e5e8ec; stroke-width: 1; }",
        "  .axis { stroke: #666; stroke-width: 1.2; }",
        "</style>",
        f'<rect x="0" y="0" width="{W}" height="{H}" fill="#fcfcfd"/>',
        '<text x="20" y="28" class="title">I643: Standalone o- Labels vs. Length-Matched o- Prose &amp; Physical f57v Ring-2 Start Line (308°)</text>',
        '<text x="20" y="45" class="sub">Form (b) of popisek_jako_radek: 2nd unit after leading o across ZL &amp; IT (ODD exploratory vs. untouched EVEN holdout &amp; SAME_PAGE)</text>',
    ]

    # --- Panel A: Bar chart along physical Ring-2 order (places 1..16 from o @ 308 deg) ---
    ax, ay, aw, ah = 52, 85, 385, 285
    lines.append(f'<rect x="{ax}" y="{ay}" width="{aw}" height="{ah}" fill="#ffffff" stroke="#ccc"/>')
    lines.append(f'<text x="{ax}" y="{ay - 12}" class="panel">A. 2nd Unit Along Physical Ring 2 (o @ 308° → +86°)</text>')
    ymax = 0.50
    for tick in (0.1, 0.2, 0.3, 0.4, 0.5):
        yy = ay + ah - (tick / ymax) * ah
        lines.append(f'<line x1="{ax}" y1="{yy:.1f}" x2="{ax + aw}" y2="{yy:.1f}" class="grid"/>')
        lines.append(f'<text x="{ax - 6}" y="{yy + 3:.1f}" text-anchor="end" class="lbl">{int(100*tick)}%</text>')

    u_map = {r["unit"]: r for r in unit_rows}
    w12_ordered = [row_syms[p] for p in range(1, 17) if row_syms[p] in WRITTEN12_SET]
    grp_w = (aw - 16) / len(w12_ordered)
    bw = grp_w * 0.38
    for i, u in enumerate(w12_ordered):
        gx = ax + 8 + i * grp_w
        r = u_map.get(u, {})
        pl = float(r.get("zl_all_lbl", 0.0))
        pp = float(r.get("zl_all_prs", 0.0))
        hl = min(ymax, pl) / ymax * ah
        hp = min(ymax, pp) / ymax * ah
        lines.append(f'<rect x="{gx + 2:.1f}" y="{ay + ah - hl:.1f}" width="{bw:.1f}" height="{hl:.1f}" fill="#0275d8"/>')
        lines.append(f'<rect x="{gx + 2 + bw + 1:.1f}" y="{ay + ah - hp:.1f}" width="{bw:.1f}" height="{hp:.1f}" fill="#adb5bd"/>')
        lines.append(f'<text x="{gx + grp_w / 2:.1f}" y="{ay + ah + 14}" text-anchor="middle" class="lbl" font-weight="bold">{u}</text>')
        lines.append(f'<text x="{gx + grp_w / 2:.1f}" y="{ay + ah + 26}" text-anchor="middle" font-size="8.5" fill="#666">{int(round(place_fwd_deg[row_syms.index(u)]))}°</text>')

    lines.append(f'<rect x="{ax}" y="{ay + ah + 42}" width="11" height="10" fill="#0275d8"/>')
    lines.append(f'<text x="{ax + 15}" y="{ay + ah + 51}" class="lbl">o- labels (ZL ALL)</text>')
    lines.append(f'<rect x="{ax + 130}" y="{ay + ah + 42}" width="11" height="10" fill="#adb5bd"/>')
    lines.append(f'<text x="{ax + 145}" y="{ay + ah + 51}" class="lbl">length+hand matched o- prose (ZL ALL)</text>')

    # --- Panel B: t/(k+t) shift across ODD, EVEN (blind), SAME_PAGE, H1, H2, H4 ---
    bx, by, bw_p, bh_p = 480, 85, 345, 285
    lines.append(f'<rect x="{bx}" y="{by}" width="{bw_p}" height="{bh_p}" fill="#ffffff" stroke="#ccc"/>')
    lines.append(f'<text x="{bx}" y="{by - 12}" class="panel">B. t/(k+t) Excess (o-Labels − Matched o-Prose)</text>')
    y0 = by + bh_p * 0.72
    lines.append(f'<line x1="{bx}" y1="{y0:.1f}" x2="{bx + bw_p}" y2="{y0:.1f}" class="axis"/>')
    for tick in (-0.10, 0.10, 0.20, 0.30, 0.40):
        yy = y0 - (tick / 0.45) * (bh_p * 0.68)
        if by <= yy <= by + bh_p:
            lines.append(f'<line x1="{bx}" y1="{yy:.1f}" x2="{bx + bw_p}" y2="{yy:.1f}" class="grid"/>')
            lines.append(f'<text x="{bx - 6}" y="{yy + 3:.1f}" text-anchor="end" class="lbl">{int(100*tick):+d}pp</text>')

    b_items = [
        ("ODD\nH12", ("ZL", "H12", "ODD"), ("IT", "H12", "ODD")),
        ("EVEN*\nH12", ("ZL", "H12", "EVEN"), ("IT", "H12", "EVEN")),
        ("SAME\nPG", ("ZL", "SAME_PAGE", "FULL"), ("IT", "SAME_PAGE", "FULL")),
        ("EVEN*\nSMPG", ("ZL", "SAME_PAGE", "EVEN"), ("IT", "SAME_PAGE", "EVEN")),
        ("H1\nFULL", ("ZL", "H1", "FULL"), ("IT", "H1", "FULL")),
        ("H2\nFULL", ("ZL", "H2", "FULL"), ("IT", "H2", "FULL")),
        ("H4\nFULL", ("ZL", "H4", "FULL"), ("IT", "H4", "FULL")),
    ]
    gw = (bw_p - 16) / len(b_items)
    bbar = gw * 0.36
    for i, (lbl_txt, kz, ki) in enumerate(b_items):
        gx = bx + 8 + i * gw
        for off, kkey, col in ((0, kz, "#d9534f"), (bbar + 2, ki, "#f0ad4e")):
            val = float(p1_lookup.get(kkey, {}).get("delta_t_kt", 0.0))
            val_cl = max(-0.14, min(0.44, val))
            h_px = abs(val_cl) / 0.45 * (bh_p * 0.68)
            yy = y0 - h_px if val_cl >= 0 else y0
            lines.append(f'<rect x="{gx + 3 + off:.1f}" y="{yy:.1f}" width="{bbar:.1f}" height="{h_px:.1f}" fill="{col}"/>')
        p1_l, p2_l = lbl_txt.split("\n")
        lines.append(f'<text x="{gx + gw/2:.1f}" y="{by + bh_p + 13}" text-anchor="middle" font-size="9" fill="#333">{p1_l}</text>')
        lines.append(f'<text x="{gx + gw/2:.1f}" y="{by + bh_p + 24}" text-anchor="middle" font-size="9" fill="#555">{p2_l}</text>')

    lines.append(f'<rect x="{bx}" y="{by + bh_p + 42}" width="11" height="10" fill="#d9534f"/>')
    lines.append(f'<text x="{bx + 15}" y="{by + bh_p + 51}" class="lbl">ZL (* = blind EVEN holdout)</text>')
    lines.append(f'<rect x="{bx + 175}" y="{by + bh_p + 42}" width="11" height="10" fill="#f0ad4e"/>')
    lines.append(f'<text x="{bx + 190}" y="{by + bh_p + 51}" class="lbl">IT</text>')

    # --- Panel C: Scatter physical fwd_deg (308° -> u) vs (o-label minus o-prose) ---
    cx, cy, cw, ch = 875, 85, 315, 285
    lines.append(f'<rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" fill="#ffffff" stroke="#ccc"/>')
    lines.append(f'<text x="{cx}" y="{cy - 12}" class="panel">C. Ring-2 Distance from o vs. Label Excess</text>')
    cy0 = cy + ch * 0.55
    lines.append(f'<line x1="{cx}" y1="{cy0:.1f}" x2="{cx + cw}" y2="{cy0:.1f}" class="axis"/>')
    for tick in (-0.15, -0.05, 0.05, 0.15, 0.25):
        yy = cy0 - (tick / 0.28) * (ch * 0.50)
        if cy <= yy <= cy + ch:
            lines.append(f'<line x1="{cx}" y1="{yy:.1f}" x2="{cx + cw}" y2="{yy:.1f}" class="grid"/>')
            lines.append(f'<text x="{cx - 6}" y="{yy + 3:.1f}" text-anchor="end" class="lbl">{int(100*tick):+d}pp</text>')
    for ang_t in (0, 20, 40, 60, 80):
        xx = cx + 14 + (ang_t / 88.0) * (cw - 28)
        lines.append(f'<line x1="{xx:.1f}" y1="{cy}" x2="{xx:.1f}" y2="{cy + ch}" class="grid"/>')
        lines.append(f'<text x="{xx:.1f}" y="{cy + ch + 14}" text-anchor="middle" class="lbl">{ang_t}°</text>')
    lines.append(f'<text x="{cx + cw/2:.1f}" y="{cy + ch + 30}" text-anchor="middle" class="lbl">Physical forward angle along Ring 2 from o (308°)</text>')

    for u in w12_ordered:
        r = u_map.get(u, {})
        ang = place_fwd_deg[row_syms.index(u)]
        diff = float(r.get("zl_all_lbl", 0.0)) - float(r.get("zl_all_prs", 0.0))
        xx = cx + 14 + (ang / 88.0) * (cw - 28)
        yy = cy0 - (max(-0.20, min(0.26, diff)) / 0.28) * (ch * 0.50)
        col = "#d9534f" if u in ("k", "t") else ("#2ca02c" if u in ("l", "d", "r") else "#555")
        lines.append(f'<circle cx="{xx:.1f}" cy="{yy:.1f}" r="4.5" fill="{col}" opacity="0.88"/>')
        lines.append(f'<text x="{xx + 6:.1f}" y="{yy + 3:.1f}" font-size="10" font-weight="bold" fill="{col}">{u}</text>')

    lines.append("</svg>")
    out_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_tsv(path: pathlib.Path, fieldnames: list[str], rows: list[dict]) -> None:
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames, delimiter="\t", extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow(r)


def main() -> None:
    t0 = time.time()
    print("Loading physical f57v Ring-2 geometry and canonical ZL/IT corpora ...")
    row_syms, sym_fwd_deg, sym_place, place_fwd_deg, o0_deg = load_ring2_geometry()
    data = {
        "ZL": load_labels_and_prose("zl"),
        "IT": load_labels_and_prose("it"),
    }
    for src, d in data.items():
        print(
            f"  {src}: all_labels={len(d['all_labels'])}, o_labels={len(d['o_labels'])}, "
            f"prose_int_o={len(d['prose_int_o'])}, a23={len(d['a23_pairs'])}"
        )

    run_sanity_checks(row_syms, place_fwd_deg, sym_fwd_deg, o0_deg, data["ZL"])

    # --- PART 1: Text Distribution of 2nd Unit After Leading o ---
    print("=== PART 1: FORM (b) TEXT DISTRIBUTION (200x PROSE_MATCHED) ===")
    p1_rows = []
    p1_lookup = {}
    strata = [
        ("H12", "FULL", False),
        ("H12", "EVEN", False),
        ("H12", "ODD", False),
        ("SAME_PAGE", "FULL", True),
        ("SAME_PAGE", "EVEN", True),
        ("SAME_PAGE", "ODD", True),
        ("H1", "FULL", False),
        ("H2", "FULL", False),
        ("H4", "FULL", False),
        ("ALL", "FULL", False),
        ("ALL", "EVEN", False),
    ]

    # Calibrated controls on ZL skeleton first
    for si, (st_name, par, is_sp) in enumerate(
        [("H12", "FULL", False), ("H12", "EVEN", False), ("SAME_PAGE", "FULL", True), ("SAME_PAGE", "EVEN", True), ("H1", "FULL", False), ("H2", "FULL", False), ("H4", "FULL", False), ("ALL", "FULL", False)]
    ):
        hg = "ALL" if st_name == "SAME_PAGE" else st_name
        lbls = filter_stratum(data["ZL"]["o_labels"], hg, par)
        prss = filter_stratum(data["ZL"]["prose_int_o"], hg, par)
        kept, pools, ex_frac = build_matched_pools(lbls, prss, same_page=is_sp, only_r2=False)
        for pname, dt_val, soff in (("PLANT_100", 0.15, 100), ("PLANT_50", 0.075, 200)):
            syn_u1 = generate_planted_text_u1s(pools, dt_val, SEED + soff + si * 7)
            res = run_part1_cell(syn_u1, pools, SEED + 300 + soff + si * 11)
            row = {
                "source": pname, "stratum": st_name, "parity": par,
                "n_lbl": res["n_lbl"], "exact_len_frac": f"{ex_frac:.3f}",
                "jsd": f'{res["jsd"]:.4f}', "jsd_null": f'{res["jsd_null"]:.4f}', "wins_jsd": res["wins_jsd"],
                "t_kt_lbl": f'{res["t_kt_lbl"]:.4f}', "t_kt_prs": f'{res["t_kt_prs"]:.4f}',
                "delta_t_kt": f'{res["delta_t_kt"]:+.4f}', "wins_dt": res["wins_dt"],
                "near5_lbl": f'{res["near5_lbl"]:.4f}', "near5_prs": f'{res["near5_prs"]:.4f}',
                "delta_near5": f'{res["delta_near5"]:+.4f}', "wins_dn5": res["wins_dn5"],
            }
            p1_rows.append(row)
            print(
                f"  {pname:9s} {st_name:9s} {par:4s} (n={res['n_lbl']:3d}): "
                f"JSD={res['jsd']:.4f} [{res['wins_jsd']:3d}] | "
                f"d_t/kt={res['delta_t_kt']:+.3f} [{res['wins_dt']:3d}] | "
                f"d_n5={res['delta_near5']:+.3f} [{res['wins_dn5']:3d}]"
            )

    # Real ZL and IT
    for src in ("ZL", "IT"):
        for si, (st_name, par, is_sp) in enumerate(strata):
            hg = "ALL" if st_name == "SAME_PAGE" else st_name
            lbls = filter_stratum(data[src]["o_labels"], hg, par)
            prss = filter_stratum(data[src]["prose_int_o"], hg, par)
            kept, pools, ex_frac = build_matched_pools(lbls, prss, same_page=is_sp, only_r2=False)
            u1_obs = [r["u1"] for r in kept]
            res = run_part1_cell(u1_obs, pools, SEED + 1000 + (0 if src == "ZL" else 500) + si * 13)
            p1_lookup[(src, st_name, par)] = res
            row = {
                "source": src, "stratum": st_name, "parity": par,
                "n_lbl": res["n_lbl"], "exact_len_frac": f"{ex_frac:.3f}",
                "jsd": f'{res["jsd"]:.4f}', "jsd_null": f'{res["jsd_null"]:.4f}', "wins_jsd": res["wins_jsd"],
                "t_kt_lbl": f'{res["t_kt_lbl"]:.4f}', "t_kt_prs": f'{res["t_kt_prs"]:.4f}',
                "delta_t_kt": f'{res["delta_t_kt"]:+.4f}', "wins_dt": res["wins_dt"],
                "near5_lbl": f'{res["near5_lbl"]:.4f}', "near5_prs": f'{res["near5_prs"]:.4f}',
                "delta_near5": f'{res["delta_near5"]:+.4f}', "wins_dn5": res["wins_dn5"],
            }
            p1_rows.append(row)
            print(
                f"  {src:9s} {st_name:9s} {par:4s} (n={res['n_lbl']:3d}, ex={ex_frac:.2f}): "
                f"JSD={res['jsd']:.4f} [{res['wins_jsd']:3d}] | "
                f"t/kt {res['t_kt_lbl']:.3f} vs {res['t_kt_prs']:.3f} ({res['delta_t_kt']:+.3f} [{res['wins_dt']:3d}]) | "
                f"n5 {res['near5_lbl']:.3f} vs {res['near5_prs']:.3f} ({res['delta_near5']:+.3f} [{res['wins_dn5']:3d}])"
            )

    # Descriptive JSD of o-labels vs line-start o-words (LSTR_o2nd) and line-start 1st units (LSTR_u0)
    print("\n--- Descriptive JSD to Line-Start Distributions (H12 FULL) ---")
    for src in ("ZL", "IT"):
        lbl_h12 = filter_stratum(data[src]["o_labels"], "H12", "FULL")
        prs_h12 = filter_stratum(data[src]["prose_int_o"], "H12", "FULL")
        lso_h12 = filter_stratum(data[src]["lstart_o"], "H12", "FULL")
        lsu_h12 = filter_stratum(data[src]["lstart_any"], "H12", "FULL")
        c_lbl = Counter(r["u1"] for r in lbl_h12)
        c_prs = Counter(r["u1"] for r in prs_h12)
        c_lso = Counter(r["u1"] for r in lso_h12)
        c_lsu = Counter(r["u0"] for r in lsu_h12)
        print(
            f"  {src} H12: JSD(lbl, int_o_prose)={jsd(c_lbl, c_prs):.4f} b | "
            f"JSD(lbl, line_start_o)={jsd(c_lbl, c_lso):.4f} b | "
            f"JSD(lbl, line_start_u0)={jsd(c_lbl, c_lsu):.4f} b"
        )

    write_tsv(
        OUT_DIR / "form_b_text_results.tsv",
        [
            "source", "stratum", "parity", "n_lbl", "exact_len_frac",
            "jsd", "jsd_null", "wins_jsd",
            "t_kt_lbl", "t_kt_prs", "delta_t_kt", "wins_dt",
            "near5_lbl", "near5_prs", "delta_near5", "wins_dn5",
        ],
        p1_rows,
    )

    # --- PART 2: Direct Physical f57v Ring-2 Proximity to Start Line 308 deg ---
    print("\n=== PART 2: PHYSICAL f57v RING-2 PROXIMITY TO START LINE 308 deg (R16 / R12 / PM) ===")
    p2_rows = []
    p2_strata = [
        ("ALL", "FULL", False),
        ("ALL", "EVEN", False),
        ("H12", "FULL", False),
        ("H12", "EVEN", False),
        ("SAME_PAGE", "FULL", True),
        ("H1", "FULL", False),
        ("H2", "FULL", False),
        ("H4", "FULL", False),
    ]

    # Calibrated controls on ZL skeleton
    for si, (st_name, par, is_sp) in enumerate([("ALL", "FULL", False), ("H12", "FULL", False), ("SAME_PAGE", "FULL", True)]):
        hg = "ALL" if st_name == "SAME_PAGE" else st_name
        lbls = filter_stratum(data["ZL"]["o_labels"], hg, par)
        prss = filter_stratum(data["ZL"]["prose_int_o"], hg, par)
        kept_r2, pools_r2, _ = build_matched_pools(lbls, prss, same_page=is_sp, only_r2=True)
        for pname, mix_c, soff in (("PLANT_GEO_100", 1.0, 2000), ("PLANT_GEO_50", 0.5, 2100)):
            syn_u1 = generate_planted_geo_u1s(pools_r2, sym_fwd_deg, mix_c, SEED + soff + si * 7)
            # For planted type-weighted check, generate synthetic types with same count as real unique types
            n_real_types = len({r["written"] for r in kept_r2})
            syn_typ = generate_planted_geo_u1s(pools_r2[:n_real_types], sym_fwd_deg, mix_c, SEED + soff + 50 + si * 7)
            res = run_part2_cell(syn_u1, syn_typ, pools_r2, row_syms, place_fwd_deg, sym_fwd_deg, SEED + soff + 200 + si * 11)
            row = {
                "source": pname, "stratum": st_name, "parity": par,
                "n_lbl_r2": res["n_lbl"], "r2_cov": "1.000", "n_types": res["n_types"],
                "mean_deg_lbl": f'{res["mean_deg_lbl"]:.2f}',
                "mean_deg_prs": f'{res["mean_deg_prs"]:.2f}',
                "delta_deg": f'{res["delta_deg"]:+.2f}',
                "mean_deg_type": f'{res["mean_deg_type"]:.2f}',
                "R16_w_tok": res["R16_wins_tok"], "R16_w_typ": res["R16_wins_typ"],
                "R12_w_tok": res["R12_wins_tok"], "R12_w_typ": res["R12_wins_typ"],
                "PM_w_tok": res["PM_wins_tok"],
            }
            p2_rows.append(row)
            print(
                f"  {pname:13s} {st_name:9s} {par:4s} (n={res['n_lbl']:3d}): "
                f"deg={res['mean_deg_lbl']:.2f} vs prs={res['mean_deg_prs']:.2f} ({res['delta_deg']:+.2f}) | "
                f"R16={res['R16_wins_tok']:3d}/{res['R16_wins_typ']:3d} | "
                f"R12={res['R12_wins_tok']:3d}/{res['R12_wins_typ']:3d} | PM={res['PM_wins_tok']:3d}"
            )

    for src in ("ZL", "IT"):
        for si, (st_name, par, is_sp) in enumerate(p2_strata):
            hg = "ALL" if st_name == "SAME_PAGE" else st_name
            lbls = filter_stratum(data[src]["o_labels"], hg, par)
            prss = filter_stratum(data[src]["prose_int_o"], hg, par)
            kept_all, _, _ = build_matched_pools(lbls, prss, same_page=is_sp, only_r2=False)
            kept_r2, pools_r2, _ = build_matched_pools(lbls, prss, same_page=is_sp, only_r2=True)
            r2_cov = len(kept_r2) / max(1, len(kept_all))
            u1_obs = [r["u1"] for r in kept_r2]
            seen_types = {}
            for r in kept_r2:
                seen_types[r["written"]] = r["u1"]
            typ_u1 = list(seen_types.values())
            res = run_part2_cell(
                u1_obs, typ_u1, pools_r2, row_syms, place_fwd_deg, sym_fwd_deg,
                SEED + 3000 + (0 if src == "ZL" else 500) + si * 13,
            )
            row = {
                "source": src, "stratum": st_name, "parity": par,
                "n_lbl_r2": res["n_lbl"], "r2_cov": f"{r2_cov:.3f}", "n_types": res["n_types"],
                "mean_deg_lbl": f'{res["mean_deg_lbl"]:.2f}',
                "mean_deg_prs": f'{res["mean_deg_prs"]:.2f}',
                "delta_deg": f'{res["delta_deg"]:+.2f}',
                "mean_deg_type": f'{res["mean_deg_type"]:.2f}',
                "R16_w_tok": res["R16_wins_tok"], "R16_w_typ": res["R16_wins_typ"],
                "R12_w_tok": res["R12_wins_tok"], "R12_w_typ": res["R12_wins_typ"],
                "PM_w_tok": res["PM_wins_tok"],
            }
            p2_rows.append(row)
            print(
                f"  {src:13s} {st_name:9s} {par:4s} (n={res['n_lbl']:3d}, cov={r2_cov:.3f}): "
                f"deg={res['mean_deg_lbl']:.2f} vs prs={res['mean_deg_prs']:.2f} ({res['delta_deg']:+.2f}) | "
                f"R16={res['R16_wins_tok']:3d}/{res['R16_wins_typ']:3d} | "
                f"R12={res['R12_wins_tok']:3d}/{res['R12_wins_typ']:3d} | PM={res['PM_wins_tok']:3d}"
            )

    write_tsv(
        OUT_DIR / "form_b_ring2_geo_results.tsv",
        [
            "source", "stratum", "parity", "n_lbl_r2", "r2_cov", "n_types",
            "mean_deg_lbl", "mean_deg_prs", "delta_deg", "mean_deg_type",
            "R16_w_tok", "R16_w_typ", "R12_w_tok", "R12_w_typ", "PM_w_tok",
        ],
        p2_rows,
    )

    # --- PART 3: General Label u0->u1 vs A23 Margin-Sign Table ---
    print("\n=== PART 3: GENERAL LABEL u0->u1 vs. A23 MARGIN-SIGN TABLE ===")
    p3_rows = []
    for name, src, pmix in (
        ("PLANT_A23_100", "ZL", 1.0),
        ("PLANT_A23_50", "ZL", 0.5),
        ("ZL", "ZL", None),
        ("IT", "IT", None),
    ):
        res = run_part3_a23(data[src]["all_labels"], data[src]["a23_pairs"], SEED + 4000 + len(p3_rows) * 19, pmix)
        row = {
            "source": name,
            "n_shared": res["n_shared"],
            "shared_signs": res["shared_signs"],
            "cos_a23": f'{res["cos_a23"]:+.4f}',
            "null_mean": f'{res.get("null_mean", 0.0):+.4f}',
            "wins": res["wins"],
            "n_null": res["n_null"],
        }
        p3_rows.append(row)
        print(
            f"  {name:14s} (shared={res['shared_signs']} [{res['n_shared']}]): "
            f"cos={res['cos_a23']:+.4f} (null={res.get('null_mean', 0.0):+.4f}) [{res['wins']}/{res['n_null']}]"
        )

    write_tsv(
        OUT_DIR / "form_b_a23_results.tsv",
        ["source", "n_shared", "shared_signs", "cos_a23", "null_mean", "wins", "n_null"],
        p3_rows,
    )

    # --- Per-unit table & SVG ---
    print("\nWriting per-unit Ring-2 table and static 3-panel SVG ...")
    unit_rows = []
    zl_kept_all, zl_pools_all, _ = build_matched_pools(data["ZL"]["o_labels"], data["ZL"]["prose_int_o"], same_page=False, only_r2=False)
    it_kept_all, it_pools_all, _ = build_matched_pools(data["IT"]["o_labels"], data["IT"]["prose_int_o"], same_page=False, only_r2=False)
    zl_kept_h12, zl_pools_h12, _ = build_matched_pools(
        filter_stratum(data["ZL"]["o_labels"], "H12", "FULL"),
        filter_stratum(data["ZL"]["prose_int_o"], "H12", "FULL"),
        same_page=False, only_r2=False,
    )
    czl_l = Counter(r["u1"] for r in zl_kept_all)
    czl_p = expected_prose_counter(zl_pools_all)
    cit_l = Counter(r["u1"] for r in it_kept_all)
    cit_p = expected_prose_counter(it_pools_all)
    ch12_l = Counter(r["u1"] for r in zl_kept_h12)
    ch12_p = expected_prose_counter(zl_pools_h12)

    all_units = [row_syms[p] for p in range(1, 17)] + sorted(set(czl_l) - set(row_syms))
    for u in all_units:
        pl = sym_place.get(u, -1)
        deg = sym_fwd_deg.get(u, -1.0)
        unit_rows.append(
            {
                "unit": u,
                "ring2_place": pl,
                "fwd_deg_from_o": f"{deg:.2f}" if deg >= 0 else "NA",
                "zl_all_lbl_n": czl_l[u],
                "zl_all_lbl": f"{czl_l[u] / max(1, len(zl_kept_all)):.4f}",
                "zl_all_prs": f"{czl_p[u] / max(1e-9, sum(czl_p.values())):.4f}",
                "it_all_lbl": f"{cit_l[u] / max(1, len(it_kept_all)):.4f}",
                "it_all_prs": f"{cit_p[u] / max(1e-9, sum(cit_p.values())):.4f}",
                "zl_h12_lbl": f"{ch12_l[u] / max(1, len(zl_kept_h12)):.4f}",
                "zl_h12_prs": f"{ch12_p[u] / max(1e-9, sum(ch12_p.values())):.4f}",
            }
        )

    write_tsv(
        OUT_DIR / "form_b_unit_table.tsv",
        [
            "unit", "ring2_place", "fwd_deg_from_o", "zl_all_lbl_n",
            "zl_all_lbl", "zl_all_prs", "it_all_lbl", "it_all_prs",
            "zl_h12_lbl", "zl_h12_prs",
        ],
        unit_rows,
    )

    write_svg_diagram(row_syms, place_fwd_deg, unit_rows, p1_lookup, OUT_DIR / "label_start_line_f57v.svg")
    print(f"Done in {time.time() - t0:.1f}s. Artifacts written to {OUT_DIR}")


if __name__ == "__main__":
    main()
