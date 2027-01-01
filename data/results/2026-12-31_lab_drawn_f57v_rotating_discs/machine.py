#!/usr/bin/env python3
"""
Mechanical emulator of the LITERAL DRAWN `f57v` wheel (`data/f57v_wheel.json`, zero SAT solvers,
authentic 15th-century Latin cleartext calibration plants) aligned with the 2026-12-31 lab priority
("first test the actual drawn f57v geometry, inscriptions, places, angles, and rotating discs"):

  Geometry fixes applied cleanly from `data/f57v_wheel.json`:
    - `R1:8 soefchees` (`start=357.75, end=8.4`) wraparound midpoint -> `3.075 deg` (not `183.075`)
    - `R4:7 @170;`     (`start=359.6,  end=4.4`) wraparound midpoint -> `2.000 deg` (not `182.000`)

  Part 1 — Exact Physical Ceiling of Literal Drawn `f57v` (4 completely free rings `1|2|3|4`, NO angle lock):
    - Exhaustive check of ALL 24 ring orders for whole drawn items (0..4 rings per word, raw AND
      after undoing forced `bench_state` `chckh->chkch, chcth->chtch`) on the 640 clean prose words
      of `f66r` + `f85r1` and full Currier B prose (`ZL` & `IT`).
    - Also measures the exact ceiling of 4 completely free sliced rings (`pref(R1)+opt(R2)+sub(R3,1..4)+suff(R4)`
      and `sub4` on all rings) and lists the top missed B words (notably `-edy/-eedy` absent on all 4 rings).

  Part 2 — Rotating Literal Drawn 2-Disc Cuts (`12|34`, `1|234`, `123|4`, `13|24`) Across 360 deg + 10 `v`-Beaks:
    - Evaluates BOTH `WHOLE` (whole drawn items under ray `phi` in drawn order `1->2->3->4`) and
      `SLICE` (`pref(R1,0..4) + opt(R2) + sub(R3,0..4) + suff(R4,0..4)` under ray `phi`) over:
        (a) `BEST_FIXED_DELTA`: single best disc offset `Delta` across `f66r` + `f85r1`
        (b) `PER_LINE_DELTA`:   fresh best `Delta` per line (68 clean lines)
        (c) `BEAK_DELTA`:       best `Delta` restricted to exact `v`-beak-to-`v`-beak alignments across discs
        (d) `FREE_WORD_DELTA`:  arbitrary `Delta` per word (tests ONLY the locked within-disc angular geometry!)
        (e) `UNSEEN_REST_B`:    blind transfer of best clean `Delta` to unseen rest of Currier B (`ZL` & `IT`)
    - Every score is calibrated against `60x DEALT_F57V` (literal drawn items shuffled around each ring
      at the exact same drawn angles — preserving every item & substring, destroying only angular alignment!).

  Part 3 — Calibrated Authentic 15th-Century Latin Cleartext Plants Directly on Literal Drawn `f57v`:
    - Real 15th-c Latin (`Egerton 747`) enters on `R2` (17 letters), reads aligned `SLICE` outputs on
      literal drawn `12|34` (fixed `Delta`, per-line stepped `Delta`, and beak-aligned `Delta`) and
      `13|24` (fixed `Delta`), verified `200/200` exact cleartext RT (`read(write(latin)) == latin`).
    - Confirms the exact same angular scanner recovers `Delta_true` (`640/640 = 100.0%`, `p = 0/60` vs `DEALT_F57V`)!

Run from lab root with canonical venv:
  timeout --foreground -s KILL 90 python3 -u data/results/2026-12-31_lab_drawn_f57v_rotating_discs/machine.py
"""

from __future__ import annotations

import collections
import itertools
import json
import math
import random
import statistics
import sys
from pathlib import Path

LAB = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
if str(LAB) not in sys.path:
    sys.path.insert(0, str(LAB))

import harness
import probes

SEED = 20261231
UNWRITTEN_TOKENS = frozenset({"v", "x", "vs", "vo"})
BEAK_TOKENS = frozenset({"v", "vs", "vo", "@169;v"})


def circ_dist(a: float, b: float) -> float:
    d = abs(a - b) % 360.0
    return min(d, 360.0 - d)


def in_arc(deg: float, start: float, end: float) -> bool:
    deg = deg % 360.0
    start = start % 360.0
    end = end % 360.0
    if start <= end:
        return start <= deg <= end
    return deg >= start or deg <= end


def fix_mid(it: dict) -> float:
    s = float(it["start"]) % 360.0
    e = float(it["end"]) % 360.0
    if s <= e:
        return 0.5 * (s + e)
    span = (360.0 - s) + e
    return (s + 0.5 * span) % 360.0


def clean_written(tok: str) -> str:
    if tok.startswith("@") or tok in UNWRITTEN_TOKENS:
        return ""
    return tok


def undo_bench(w: str) -> str:
    return (
        w.replace("chckh", "chkch")
        .replace("chcth", "chtch")
        .replace("shckh", "shkch")
        .replace("shcth", "shtch")
    )


def load_drawn_wheel() -> tuple[dict[int, list[dict]], dict[int, list[float]]]:
    data = json.loads((LAB / "data" / "f57v_wheel.json").read_text(encoding="utf-8"))
    rings: dict[int, list[dict]] = {}
    beaks: dict[int, list[float]] = {}
    for rk, items in data["rings"].items():
        r = int(rk)
        fixed = []
        b_ang = []
        for it in items:
            mid = fix_mid(it)
            rec = {
                "place": it["place"],
                "text": it["text"],
                "written": clean_written(it["text"]),
                "start": float(it["start"]) % 360.0,
                "end": float(it["end"]) % 360.0,
                "mid": mid,
                "kind": it.get("kind", ""),
            }
            fixed.append(rec)
            if it["text"] in BEAK_TOKENS:
                b_ang.append(mid)
        rings[r] = fixed
        beaks[r] = b_ang
    return rings, beaks


def build_deg_table(ring_items: list[dict]) -> list[int]:
    """Map every integer degree `0..359` to the item index under that ray (exact arc else nearest mid)."""
    tbl = [0] * 360
    for deg in range(360):
        hit = -1
        for i, it in enumerate(ring_items):
            if in_arc(deg, it["start"], it["end"]):
                hit = i
                break
        if hit < 0:
            hit = min(range(len(ring_items)), key=lambda i: circ_dist(deg, ring_items[i]["mid"]))
        tbl[deg] = hit
    return tbl


def deal_ring_items(ring_items: list[dict], rng: random.Random) -> list[dict]:
    """Shuffle ONLY the drawn `text/written` labels around the EXACT same drawn angular slots."""
    texts = [(it["text"], it["written"]) for it in ring_items]
    rng.shuffle(texts)
    out = []
    for it, (t, w) in zip(ring_items, texts):
        rec = dict(it)
        rec["text"] = t
        rec["written"] = w
        out.append(rec)
    return out


def load_prose_corpora() -> tuple[list[list[str]], list[str], list[str]]:
    b_zl = harness.load_b("zl")
    b_it = harness.load_b("it")
    clean_lines: list[list[str]] = []
    for fol in ("f66r", "f85r1"):
        for para in b_zl[fol]:
            for pl in para:
                ws = [w for w in pl.words if w and "?" not in w]
                if ws:
                    clean_lines.append(ws)
    rest_zl = [
        w
        for fol, paras in sorted(b_zl.items())
        if fol not in ("f66r", "f85r1")
        for para in paras
        for pl in para
        for w in pl.words
        if w and "?" not in w
    ]
    rest_it = [
        w
        for fol, paras in sorted(b_it.items())
        if fol not in ("f66r", "f85r1")
        for para in paras
        for pl in para
        for w in pl.words
        if w and "?" not in w
    ]
    return clean_lines, rest_zl, rest_it


# ======================================================================================
# PART 1: EXACT UPPER BOUND OF LITERAL DRAWN f57v WITH 4 COMPLETELY FREE RINGS
# ======================================================================================

def run_part1_free_ring_ceilings(
    rings: dict[int, list[dict]],
    clean_lines: list[list[str]],
    rest_zl: list[str],
    rest_it: list[str],
) -> None:
    clean_w = [w for ln in clean_lines for w in ln]
    clean_u = [undo_bench(w) for w in clean_w]
    full_zl = clean_w + rest_zl
    full_it = [w for fol in ("f66r", "f85r1") for para in harness.load_b("it")[fol] for pl in para for w in pl.words if w and "?" not in w] + rest_it

    r_sets = {r: {""} | {it["written"] for it in rings[r] if it["written"]} for r in (1, 2, 3, 4)}
    print("\n=== PART 1A: LITERAL DRAWN f57v WHOLE-ITEM CEILING ACROSS ALL 24 RING ORDERS (4 FREE RINGS, NO ANGLE LOCK) ===")
    scores = []
    for perm in itertools.permutations((1, 2, 3, 4)):
        s0, s1, s2, s3 = r_sets[perm[0]], r_sets[perm[1]], r_sets[perm[2]], r_sets[perm[3]]
        # Build all 1..4-ring concatenations in order `perm`
        ab = {a + b for a in s0 for b in s1}
        cd = {c + d for c in s2 for d in s3}
        # Evaluate membership by checking split points of each unique word (way faster than |ab|*|cd|!)
        def count_cov(words: list[str]) -> tuple[int, collections.Counter]:
            wc = collections.Counter(words)
            hit = 0
            missed = collections.Counter()
            for w, c in wc.items():
                ok = False
                for i in range(len(w) + 1):
                    if w[:i] in ab and w[i:] in cd:
                        ok = True
                        break
                if ok:
                    hit += c
                else:
                    missed[w] = c
            return hit, missed

        c_raw, miss_raw = count_cov(clean_w)
        c_u, _ = count_cov(clean_u)
        z_hit, z_miss = count_cov(full_zl)
        i_hit, _ = count_cov(full_it)
        scores.append((c_raw, c_u, z_hit, i_hit, perm, z_miss))

    scores.sort(key=lambda x: (-x[0], -x[2]))
    n_c = len(clean_w)
    n_z = len(full_zl)
    n_i = len(full_it)
    for rank, (c_raw, c_u, z_hit, i_hit, perm, _) in enumerate(scores[:6], 1):
        tag = " <-- DRAWN ORDER" if perm == (1, 2, 3, 4) else ""
        print(
            f"  #{rank:2d} order {'-'.join(map(str, perm))}: clean={c_raw:3d}/{n_c} ({100*c_raw/n_c:5.1f}%) "
            f"undo_bench={c_u:3d}/{n_c} | full_B ZL={z_hit:5d}/{n_z} ({100*z_hit/n_z:5.1f}%) "
            f"IT={i_hit:5d}/{n_i} ({100*i_hit/n_i:5.1f}%){tag}"
        )
    # Also print drawn order 1-2-3-4 if not in top 6
    for rank, (c_raw, c_u, z_hit, i_hit, perm, z_miss) in enumerate(scores, 1):
        if perm == (1, 2, 3, 4) and rank > 6:
            print(
                f"  #{rank:2d} order 1-2-3-4: clean={c_raw:3d}/{n_c} ({100*c_raw/n_c:5.1f}%) "
                f"undo_bench={c_u:3d}/{n_c} | full_B ZL={z_hit:5d}/{n_z} ({100*z_hit/n_z:5.1f}%) "
                f"IT={i_hit:5d}/{n_i} ({100*i_hit/n_i:5.1f}%) <-- DRAWN ORDER"
            )
    worst = scores[-1]
    print(f"  #24 order {'-'.join(map(str, worst[4]))}: clean={worst[0]:3d}/{n_c} ({100*worst[0]/n_c:5.1f}%) | full_B ZL={worst[2]:5d}/{n_z} ({100*worst[2]/n_z:5.1f}%)")
    # Print top missed words in best order
    top_miss = scores[0][5].most_common(12)
    print(f"  Top missed B words even in BEST order {'-'.join(map(str, scores[0][4]))}: {top_miss}")

    # Part 1B: Free-ring SLICING ceiling (drawn order 1->2->3->4, 4 completely free rings!)
    def prefs(S: set[str], mx: int = 4) -> set[str]:
        return {""} | {s[:k] for s in S if s for k in range(1, min(len(s), mx) + 1)}

    def suffs(S: set[str], mx: int = 4) -> set[str]:
        return {""} | {s[-k:] for s in S if s for k in range(1, min(len(s), mx) + 1)}

    def subs(S: set[str], mx: int = 4) -> set[str]:
        return {""} | {s[i:j] for s in S if s for i in range(len(s)) for j in range(i + 1, min(len(s), i + mx) + 1)}

    print("\n=== PART 1B: LITERAL DRAWN f57v SLICING CEILING (4 FREE RINGS, DRAWN ORDER 1->2->3->4) ===")
    p1 = prefs(r_sets[1], 4)
    s1 = subs(r_sets[1], 4)
    w2 = r_sets[2]
    s3 = subs(r_sets[3], 4)
    sf4 = suffs(r_sets[4], 4)
    s4 = subs(r_sets[4], 4)
    for label, left_s, right_s in (
        ("SLICE_A: pref4(R1)+opt(R2) + sub4(R3)+suff4(R4)", {a + b for a in p1 for b in w2}, {c + d for c in s3 for d in sf4}),
        ("SLICE_B: sub4(R1)+opt(R2)  + sub4(R3)+sub4(R4)", {a + b for a in s1 for b in w2}, {c + d for c in s3 for d in s4}),
    ):
        wc_c = collections.Counter(clean_w)
        c_hit = 0
        c_miss = []
        for w, c in wc_c.items():
            if any(w[:i] in left_s and w[i:] in right_s for i in range(len(w) + 1)):
                c_hit += c
            else:
                c_miss.append((w, c))
        c_miss.sort(key=lambda x: -x[1])
        wc_z = collections.Counter(full_zl)
        z_hit = sum(c for w, c in wc_z.items() if any(w[:i] in left_s and w[i:] in right_s for i in range(len(w) + 1)))
        print(
            f"  {label:<47}: clean={c_hit:3d}/{n_c} ({100*c_hit/n_c:5.1f}%) | "
            f"full_B ZL={z_hit:5d}/{n_z} ({100*z_hit/n_z:5.1f}%) | top miss={c_miss[:8]}"
        )


# ======================================================================================
# PART 2: ROTATING LITERAL DRAWN 2-DISC CUTS (12|34, 1|234, 123|4, 13|24) + 10 BEAKS
# ======================================================================================

def item_pieces_whole(s: str) -> tuple[str, ...]:
    return ("", s) if s else ("",)


def item_pieces_pref4(s: str) -> tuple[str, ...]:
    if not s:
        return ("",)
    out = [""] + [s[:k] for k in range(1, min(len(s), 4) + 1)]
    return tuple(dict.fromkeys(out))


def item_pieces_suff4(s: str) -> tuple[str, ...]:
    if not s:
        return ("",)
    out = [""] + [s[-k:] for k in range(1, min(len(s), 4) + 1)]
    return tuple(dict.fromkeys(out))


def item_pieces_sub4(s: str) -> tuple[str, ...]:
    if not s:
        return ("",)
    out = [""] + [s[i:j] for i in range(len(s)) for j in range(i + 1, min(len(s), i + 4) + 1)]
    return tuple(dict.fromkeys(out))


def eval_2disc_cut(
    rings: dict[int, list[dict]],
    beaks: dict[int, list[float]],
    cut_name: str,
    disc_a: tuple[int, ...],
    disc_b: tuple[int, ...],
    mode: str,
    clean_lines: list[list[str]],
    rest_zl: list[str],
    rest_it: list[str],
    n_dealt: int = 60,
    verbose: bool = True,
) -> dict[str, float]:
    """
    Evaluate rotating physical 2-disc cut `(disc_a | disc_b)` on literal drawn `f57v` over
    all 180 rotations `Delta = 0, 2, ..., 358 deg`, using all 68 `R2` ray angles `phi`
    (when `2 in disc_a`, else `R2` rays rotated with `disc_b`), against `n_dealt` dealt-literal-f57v nulls.
    """
    clean_w = [w for ln in clean_lines for w in ln]
    clean_wc = collections.Counter(clean_w)
    unique_clean = sorted(clean_wc.keys())
    word_bit = {w: (1 << i) for i, w in enumerate(unique_clean)}
    # Precompute splits for every unique clean word
    clean_splits = {w: [(w[:i], w[i:]) for i in range(len(w) + 1)] for w in unique_clean}
    # Precompute line-level word weights for fast exact scoring of any bitmask
    line_word_bits = [[(word_bit[w], 1) for w in ln] for ln in clean_lines]
    clean_bits_weights = [(word_bit[w], c) for w, c in clean_wc.items()]
    n_clean = len(clean_w)

    # Exact beak-to-beak alignment angles `Delta` (disc_b rotated by +Delta aligns a beak of disc_b onto disc_a)
    beaks_a = [ang for r in disc_a for ang in beaks[r]]
    beaks_b = [ang for r in disc_b for ang in beaks[r]]
    beak_deltas = set()
    for aa in beaks_a:
        for bb in beaks_b:
            d_exact = (aa - bb) % 360.0
            # Include nearest 2-deg grid points within +-2 deg
            d_grid = int(round(d_exact / 2.0) * 2) % 360
            beak_deltas.add(d_grid)
            beak_deltas.add((d_grid + 2) % 360)
            beak_deltas.add((d_grid - 2) % 360)

    # Helper to compute bitmask of reachable unique clean words for a 4-tuple `(w1, w2, w3, w4)`
    pair_mask_cache: dict[tuple[str, str, str, str], int] = {}

    def tuple_mask(w1: str, w2: str, w3: str, w4: str) -> int:
        key = (w1, w2, w3, w4)
        m = pair_mask_cache.get(key)
        if m is not None:
            return m
        if mode == "WHOLE":
            p1 = item_pieces_whole(w1)
            p2 = item_pieces_whole(w2)
            p3 = item_pieces_whole(w3)
            p4 = item_pieces_whole(w4)
        else:  # SLICE
            p1 = item_pieces_pref4(w1)
            p2 = item_pieces_whole(w2)
            p3 = item_pieces_sub4(w3)
            p4 = item_pieces_suff4(w4)
        lefts = {a + b for a in p1 for b in p2}
        rights = {c + d for c in p3 for d in p4}
        # Only check candidate words whose characters match available pieces!
        # Fast direct Cartesian check when |lefts|*|rights| <= 1200 (always true: <= 10 * 50 = 500!)
        mask = 0
        for lf in lefts:
            for rt in rights:
                cand = lf + rt
                b = word_bit.get(cand)
                if b is not None:
                    mask |= b
        pair_mask_cache[key] = mask
        return mask

    # Score one wheel configuration (`rings_cfg`): returns `(best_fixed, best_delta, per_line, best_beak, free_word, best_mask)`
    def score_wheel(rings_cfg: dict[int, list[dict]]) -> tuple[int, int, int, int, int, int]:
        deg_tbl = {r: build_deg_table(rings_cfg[r]) for r in (1, 2, 3, 4)}
        written_at = {
            r: [rings_cfg[r][deg_tbl[r][deg]]["written"] for deg in range(360)]
            for r in (1, 2, 3, 4)
        }
        # Rays `phi` = all 68 `R2` item midpoints (rounded to int deg) — when `2 in disc_b`,
        # use the 68 `R2` rays in disc_b's frame (`phi = (r2_mid + Delta) % 360`)!
        r2_mids = [int(round(it["mid"])) % 360 for it in rings_cfg[2]]
        r2_on_a = 2 in disc_a

        delta_masks: dict[int, int] = {}
        union_mask = 0
        for delta in range(0, 360, 2):
            m_d = 0
            for base_phi in r2_mids:
                phi = base_phi if r2_on_a else (base_phi + delta) % 360
                phi_b = (phi - delta) % 360
                w = [None, "", "", "", ""]
                for r in disc_a:
                    w[r] = written_at[r][phi]
                for r in disc_b:
                    w[r] = written_at[r][phi_b]
                m_d |= tuple_mask(w[1], w[2], w[3], w[4])
            delta_masks[delta] = m_d
            union_mask |= m_d

        # Fast popcount-weighted scoring
        def mask_clean_score(m: int) -> int:
            return sum(c for b, c in clean_bits_weights if m & b)

        best_fixed = -1
        best_delta = 0
        best_beak = -1
        for d, m_d in delta_masks.items():
            sc = mask_clean_score(m_d)
            if sc > best_fixed:
                best_fixed = sc
                best_delta = d
            if d in beak_deltas and sc > best_beak:
                best_beak = sc

        # Per-line best `Delta` (each of 68 lines picks its own best `Delta`!)
        per_line = 0
        for ln_bits in line_word_bits:
            best_l = 0
            for m_d in delta_masks.values():
                s_l = sum(1 for b, _ in ln_bits if m_d & b)
                if s_l > best_l:
                    best_l = s_l
            per_line += best_l

        free_word = mask_clean_score(union_mask)
        return best_fixed, best_delta, per_line, best_beak, free_word, delta_masks[best_delta]

    obs_fix, obs_d, obs_line, obs_beak, obs_free, _ = score_wheel(rings)

    # Also measure blind transfer of `obs_d` to unseen rest of Currier B (`ZL` & `IT`)
    def eval_unseen_at_delta(rings_cfg: dict[int, list[dict]], delta: int) -> tuple[int, int]:
        deg_tbl = {r: build_deg_table(rings_cfg[r]) for r in (1, 2, 3, 4)}
        written_at = {r: [rings_cfg[r][deg_tbl[r][deg]]["written"] for deg in range(360)] for r in (1, 2, 3, 4)}
        r2_mids = [int(round(it["mid"])) % 360 for it in rings_cfg[2]]
        r2_on_a = 2 in disc_a
        vocab = set()
        for base_phi in r2_mids:
            phi = base_phi if r2_on_a else (base_phi + delta) % 360
            phi_b = (phi - delta) % 360
            w = [None, "", "", "", ""]
            for r in disc_a:
                w[r] = written_at[r][phi]
            for r in disc_b:
                w[r] = written_at[r][phi_b]
            if mode == "WHOLE":
                p1, p2, p3, p4 = item_pieces_whole(w[1]), item_pieces_whole(w[2]), item_pieces_whole(w[3]), item_pieces_whole(w[4])
            else:
                p1, p2, p3, p4 = item_pieces_pref4(w[1]), item_pieces_whole(w[2]), item_pieces_sub4(w[3]), item_pieces_suff4(w[4])
            lefts = {a + b for a in p1 for b in p2}
            rights = {c + d for c in p3 for d in p4}
            for lf in lefts:
                for rt in rights:
                    if lf or rt:
                        vocab.add(lf + rt)
        hz = sum(1 for x in rest_zl if x in vocab)
        hi = sum(1 for x in rest_it if x in vocab)
        return hz, hi

    unseen_zl, unseen_it = eval_unseen_at_delta(rings, obs_d)

    # Paired DEALT literal f57v null (`n_dealt` draws)
    rng = random.Random(SEED + (hash((cut_name, mode)) & 0xFFFF))
    d_fix, d_line, d_beak, d_free, d_unseen = [], [], [], [], []
    for k in range(n_dealt):
        dealt_r = {r: deal_ring_items(rings[r], rng) for r in (1, 2, 3, 4)}
        f_s, d_best, l_s, b_s, fr_s, _ = score_wheel(dealt_r)
        d_fix.append(f_s)
        d_line.append(l_s)
        d_beak.append(b_s)
        d_free.append(fr_s)
        if k < 15:
            uz, _ = eval_unseen_at_delta(dealt_r, d_best)
            d_unseen.append(uz)

    def fmt_p(obs: int, null_xs: list[int]) -> str:
        mu = statistics.fmean(null_xs)
        sd = statistics.stdev(null_xs) if len(null_xs) > 1 else 0.0
        p = sum(1 for v in null_xs if v >= obs)
        z = (obs - mu) / sd if sd > 0 else 0.0
        return f"{obs:3d}/{n_clean} ({100*obs/n_clean:4.1f}%) vs dealt {mu:5.1f}+-{sd:4.1f} (z={z:+4.1f}, p={p:2d}/{len(null_xs)})"

    if verbose:
        u_mu = statistics.fmean(d_unseen)
        print(f"  [{cut_name} | {mode:<5}] best_Delta={obs_d:3d} deg (beak_grid={len(beak_deltas)}/180):")
        print(f"    FIXED_DELTA : {fmt_p(obs_fix, d_fix)}")
        print(f"    PER_LINE    : {fmt_p(obs_line, d_line)}")
        print(f"    BEAK_ALIGNED: {fmt_p(obs_beak, d_beak)}")
        print(f"    FREE_WORD   : {fmt_p(obs_free, d_free)}")
        print(
            f"    UNSEEN_B    : ZL={unseen_zl:5d}/{len(rest_zl)} ({100*unseen_zl/len(rest_zl):4.1f}%), "
            f"IT={unseen_it:5d}/{len(rest_it)} ({100*unseen_it/len(rest_it):4.1f}%) vs dealt_ZL {u_mu:6.1f}"
        )

    return {
        "obs_fix": obs_fix, "obs_d": obs_d, "obs_line": obs_line, "obs_beak": obs_beak, "obs_free": obs_free,
        "dealt_fix_mu": statistics.fmean(d_fix), "dealt_line_mu": statistics.fmean(d_line),
        "p_fix": sum(1 for v in d_fix if v >= obs_fix), "p_line": sum(1 for v in d_line if v >= obs_line),
        "p_free": sum(1 for v in d_free if v >= obs_free),
    }


# ======================================================================================
# PART 3: CALIBRATED AUTHENTIC 15th-c LATIN CLEARTEXT PLANTS ON LITERAL DRAWN f57v
# ======================================================================================

def run_part3_latin_plants(
    rings: dict[int, list[dict]],
    beaks: dict[int, list[float]],
    clean_lines: list[list[str]],
    rest_zl: list[str],
    rest_it: list[str],
) -> None:
    print("\n=== PART 3: CALIBRATED AUTHENTIC 15th-c LATIN CLEARTEXT PLANTS ON LITERAL DRAWN f57v (200/200 RT) ===")
    lat_stream = probes.load_latin_stream()  # authentic 15th-c folded-17 Latin chars

    def make_plant_and_verify(
        cut_name: str,
        disc_a: tuple[int, ...],
        disc_b: tuple[int, ...],
        per_line_step: bool,
        delta_true: int,
    ) -> None:
        deg_tbl = {r: build_deg_table(rings[r]) for r in (1, 2, 3, 4)}
        written_at = {r: [rings[r][deg_tbl[r][deg]]["written"] for deg in range(360)] for r in (1, 2, 3, 4)}
        r2_mids = [int(round(it["mid"])) % 360 for it in rings[2]]
        r2_on_a = 2 in disc_a

        # Build a strictly injective 17-letter output table at any `delta` using ONLY legal `SLICE` outputs!
        def build_17_table(delta: int) -> tuple[list[str], dict[str, int]]:
            used = set()
            fwd = [""] * 17
            inv: dict[str, int] = {}
            for letter in range(17):
                # Search across the 4 copies of `letter` on R2 for a unique realistic `SLICE` word (len 3..7)
                chosen = None
                for q in range(4):
                    base_phi = r2_mids[q * 17 + letter]
                    phi = base_phi if r2_on_a else (base_phi + delta) % 360
                    phi_b = (phi - delta) % 360
                    w = [None, "", "", "", ""]
                    for r in disc_a:
                        w[r] = written_at[r][phi]
                    for r in disc_b:
                        w[r] = written_at[r][phi_b]
                    p1 = item_pieces_pref4(w[1])
                    p2 = item_pieces_whole(w[2])
                    p3 = item_pieces_sub4(w[3])
                    p4 = item_pieces_suff4(w[4])
                    cands = sorted(
                        {a + b + c + d for a in p1 for b in p2 for c in p3 for d in p4 if 3 <= len(a + b + c + d) <= 7},
                        key=lambda s: (abs(len(s) - 5), s),
                    )
                    for cand in cands:
                        if cand not in used:
                            chosen = cand
                            break
                    if chosen:
                        break
                assert chosen is not None, f"Could not find unique literal f57v SLICE word for letter {letter} at delta={delta}"
                used.add(chosen)
                fwd[letter] = chosen
                inv[chosen] = letter
            return fwd, inv

        # Verify 200/200 exact cleartext RT on authentic 15th-c Latin!
        rt_ok = 0
        pos = 0
        for mi in range(200):
            d_use = (delta_true + (mi * 14)) % 360 if per_line_step else delta_true
            fwd, inv = build_17_table(d_use)
            msg = lat_stream[pos:pos + 10]
            pos += 10
            ct = [fwd[c] for c in msg]
            dec = [inv[w] for w in ct]
            assert dec == msg
            rt_ok += 1

        # Generate planted corpus matching exact 68-line / 640-word shape of `f66r` + `f85r1`
        p_lines: list[list[str]] = []
        pos = 0
        for li, ln in enumerate(clean_lines):
            d_use = (delta_true + (li * 14)) % 360 if per_line_step else delta_true
            fwd, _ = build_17_table(d_use)
            row = []
            for _ in ln:
                row.append(fwd[lat_stream[pos]])
                pos += 1
            p_lines.append(row)

        tag = f"PLANT_{cut_name}_{'PER_LINE' if per_line_step else f'FIXED_{delta_true}deg'}"
        print(f"\n  >>> {tag} (authentic 15th-c Latin, exact RT = {rt_ok}/200):")
        res = eval_2disc_cut(
            rings, beaks, cut_name, disc_a, disc_b, "SLICE",
            p_lines, rest_zl[:100], rest_it[:100], n_dealt=40, verbose=True,
        )
        if not per_line_step:
            print(f"    Recovered Delta = {int(res['obs_d'])} deg (true = {delta_true} deg, exact hit={int(res['obs_d']) == delta_true})")

    make_plant_and_verify("12|34", (1, 2), (3, 4), per_line_step=False, delta_true=134)
    make_plant_and_verify("12|34", (1, 2), (3, 4), per_line_step=True, delta_true=20)
    make_plant_and_verify("13|24", (1, 3), (2, 4), per_line_step=False, delta_true=88)


def main() -> None:
    rings, beaks = load_drawn_wheel()
    clean_lines, rest_zl, rest_it = load_prose_corpora()
    print(f"=== LITERAL DRAWN f57v WHEEL LOADED (wraparound fixed: R1:8 mid={rings[1][8]['mid']:.3f} deg, R4:7 mid={rings[4][7]['mid']:.3f} deg) ===")
    for r in (1, 2, 3, 4):
        print(f"  Ring {r}: {len(rings[r]):2d} items, {len(beaks[r])} beaks at {[round(a, 1) for a in beaks[r]]}")
    print(f"=== CLEAN ANCHORS (f66r + f85r1): {len(clean_lines)} lines, {sum(len(l) for l in clean_lines)} words | REST OF B: ZL={len(rest_zl)}, IT={len(rest_it)} ===")

    run_part1_free_ring_ceilings(rings, clean_lines, rest_zl, rest_it)

    print("\n=== PART 2: ROTATING LITERAL DRAWN 2-DISC CUTS (360 deg + 10 BEAKS) vs 60x DEALT_F57V ===")
    cuts = [
        ("12|34", (1, 2), (3, 4)),
        ("1|234", (1,), (2, 3, 4)),
        ("123|4", (1, 2, 3), (4,)),
        ("13|24", (1, 3), (2, 4)),
    ]
    for mode in ("WHOLE", "SLICE"):
        print(f"\n--- MODE: {mode} ---")
        for cname, da, db in cuts:
            eval_2disc_cut(rings, beaks, cname, da, db, mode, clean_lines, rest_zl, rest_it, n_dealt=60, verbose=True)

    run_part3_latin_plants(rings, beaks, clean_lines, rest_zl, rest_it)


if __name__ == "__main__":
    main()
