"""
Is the drawn relative disc position (Delta = 0 deg) special on box.wheel.thread
against dealt wheels? (I639)

Follows blind pre-registered plan.md (commit d106614e) with zero parameter
deviations. Directly calls box.wheel.thread, box.wheel.envelope, box.wheel.arcs,
box.wheel.dealt_items.install_at_source, box.wheel.knife.SPECIAL, and
box.sources.pages.
"""

import csv
import dataclasses
import multiprocessing as mp
import os
import random
import sys
import time
import zlib
from collections import Counter

import numpy as np

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))

OUT_DIR = os.path.dirname(os.path.abspath(__file__))
SEED = 20261221
N_NULL = 200
N_WORKERS = 12
G1 = 360
GRID_1D = np.arange(G1, dtype=np.float64)
EXCLUDED_PAGES = {"f57v", "f66r", "f49v", "f76r"}
NULL_NAMES = ("DEALT_MATCHED", "DEALT_POOLED_MATCHED", "RING_ROT")

PRIMARY_CLASSES = (
    "o_lbl_rest_ALL",
    "o_lbl_rest_H12",
    "o_lbl_rest_H4",
    "o_prose_rest_H12",
    "o_prose_rest_ALL",
    "o_lbl_whole_ALL",
    "o_prose_whole_ALL",
    "nono_lbl_whole_ALL",
    "nono_prose_whole_H1",
    "nono_prose_whole_H2",
    "nono_prose_whole_ALL",
    "all_prose_whole_ALL",
)

PREFIX_CLASSES = (
    "ok_prose_rest",
    "ot_prose_rest",
    "o_other_prose_rest",
    "ok_lbl_rest",
    "ot_lbl_rest",
    "o_other_lbl_rest",
    "q_prose",
    "ch_prose",
    "sh_prose",
    "k_prose",
    "t_prose",
    "d_prose",
    "s_prose",
    "l_prose",
    "y_prose",
    "other_nono_prose",
)


def det_seed(*parts):
    """
    Deterministic integer seed derived from master SEED and label parts.
    """
    key = "|".join(str(x) for x in parts).encode("utf-8")
    return SEED + (zlib.crc32(key) & 0x7FFFFFFF)


def arc_mask_1d(a, grid_deg):
    """
    Rasterize a circular Arc onto grid_deg (1-degree integer grid).
    """
    lo, hi = a
    span = hi - lo
    if span >= 360.0 - 1e-9:
        return np.ones(len(grid_deg), dtype=np.uint8)
    return (((grid_deg - lo) % 360.0) <= (span + 1e-9)).astype(np.uint8)


def region_mask_12_34(reg, arcs_mod):
    """
    Exact 360-degree binary mask for a 12|34 thread Region.
    """
    a, b = reg.discs
    if a is None or b is None:
        return np.ones(G1, dtype=np.uint8)
    return arc_mask_1d(arcs_mod.arc(a[0] - b[1], a[1] - b[0]), GRID_1D)


def install_ring_rot_at_source(seed):
    """
    Replace box.sources.wheel.glyphs so Ring 2 stays fixed at 0 deg while
    Rings (1, 5), Ring 3, and Rings (4, 0) are rigidly rotated by independent
    uniform angles in [0, 360), preserving every ring's internal geometry.
    """
    from box.sources import wheel as wdata
    from box.wheel import cut

    if cut.items.cache_info().currsize or cut.ring_atoms.cache_info().currsize:
        raise ValueError("wheel already cut in this process before install_ring_rot_at_source")

    rng = random.Random(seed)
    phi_1 = rng.uniform(0.0, 360.0)
    phi_3 = rng.uniform(0.0, 360.0)
    phi_4 = rng.uniform(0.0, 360.0)
    shifts = {1: phi_1, 5: phi_1, 2: 0.0, 3: phi_3, 4: phi_4, 0: phi_4}

    drawn = wdata.glyphs
    rotated = {}

    def rotate_item(item, phi):
        if phi == 0.0:
            return item
        glyphs = tuple(
            dataclasses.replace(g, start=(g.start + phi) % 360.0, end=(g.end + phi) % 360.0)
            for g in item.glyphs
        )
        units = tuple(
            dataclasses.replace(u, start=(u.start + phi) % 360.0, end=(u.end + phi) % 360.0)
            for u in item.units
        )
        return dataclasses.replace(item, glyphs=glyphs, units=units)

    def glyphs(ring, alphabet=cut.CANON):
        key = (ring, alphabet)
        if key not in rotated:
            phi = shifts.get(ring, 0.0)
            rotated[key] = [rotate_item(it, phi) for it in drawn(ring, alphabet)]
        return list(rotated[key])

    wdata.glyphs = glyphs
    return shifts


def compute_all_masks_current_wheel(all_types):
    """
    Compute 12|34 360-degree binary masks for all_types on the wheel currently
    active in this process (drawn or installed null).
    """
    from box.wheel import arcs, envelope, thread

    masks = {}
    for word in all_types:
        variants = envelope.decompose_spellings((word,), rings=thread.RINGS)
        m1 = np.zeros(G1, dtype=np.uint8)
        for v in variants:
            comps = thread.compositions(
                v,
                thread.PROTOTYPE_CUTS,
                rings=thread.RINGS,
                groupings=("12|34",),
                same=thread.CLEAN,
            )
            for c in comps:
                reg = c.region("12|34")
                if reg is None:
                    continue
                m1 |= region_mask_12_34(reg, arcs)
                if m1.all():
                    break
            if m1.all():
                break
        masks[word] = m1
    return masks


def eval_class_metrics(counter, masks_1d):
    """
    Compute all pre-registered type-level and token-weighted metrics for one
    word class Counter on one wheel's masks_1d.
    """
    n_tot_ty = len(counter)
    n_tot_tok = sum(counter.values())
    info = []
    n_joker_ty = 0
    n_zero_ty = 0
    n_joker_tok = 0
    n_zero_tok = 0
    for w, cnt in counter.items():
        s = int(masks_1d[w].sum())
        if s == 0:
            n_zero_ty += 1
            n_zero_tok += cnt
        elif s == G1:
            n_joker_ty += 1
            n_joker_tok += cnt
        else:
            info.append(w)

    n_info_ty = len(info)
    n_info_tok = sum(counter[w] for w in info)
    if n_info_ty == 0:
        return {
            "n_tot_ty": n_tot_ty,
            "n_tot_tok": n_tot_tok,
            "n_info_ty": 0,
            "n_info_tok": 0,
            "n_joker_ty": n_joker_ty,
            "n_zero_ty": n_zero_ty,
            "mean_w_ty": 0.0,
            "raw0_ty": 0.0,
            "cov0_all_ty": 100.0 * n_joker_ty / n_tot_ty if n_tot_ty else 0.0,
            "ex0_ty": 0.0,
            "rank0_ty": 0,
            "z0_ty": 0.0,
            "peak_ex_ty": 0.0,
            "arg_ty": 0,
            "ex0_tok": 0.0,
            "rank0_tok": 0,
            "peak_ex_tok": 0.0,
            "arg_tok": 0,
        }

    m = np.stack([masks_1d[w] for w in info], axis=0).astype(np.float64)
    raw_ty = m.mean(axis=0) * 100.0
    mean_ty = float(raw_ty.mean())
    ex_ty = raw_ty - mean_ty
    ex0_ty = float(ex_ty[0])
    raw0_ty = float(raw_ty[0])
    rank0_ty = int(np.sum(ex_ty[1:] < ex0_ty))
    std_ty = float(ex_ty.std())
    z0_ty = ex0_ty / std_ty if std_ty > 1e-12 else 0.0
    arg_ty = int(np.argmax(ex_ty))
    peak_ex_ty = float(ex_ty[arg_ty])
    cov0_all_ty = 100.0 * (n_joker_ty + float(m[:, 0].sum())) / n_tot_ty
    mean_w_ty = float(m.sum(axis=1).mean())

    wts = np.array([counter[w] for w in info], dtype=np.float64)
    raw_tok = (wts @ m) / wts.sum() * 100.0
    mean_tok = float(raw_tok.mean())
    ex_tok = raw_tok - mean_tok
    ex0_tok = float(ex_tok[0])
    rank0_tok = int(np.sum(ex_tok[1:] < ex0_tok))
    arg_tok = int(np.argmax(ex_tok))
    peak_ex_tok = float(ex_tok[arg_tok])

    return {
        "n_tot_ty": n_tot_ty,
        "n_tot_tok": n_tot_tok,
        "n_info_ty": n_info_ty,
        "n_info_tok": n_info_tok,
        "n_joker_ty": n_joker_ty,
        "n_zero_ty": n_zero_ty,
        "mean_w_ty": mean_w_ty,
        "raw0_ty": raw0_ty,
        "cov0_all_ty": cov0_all_ty,
        "ex0_ty": ex0_ty,
        "rank0_ty": rank0_ty,
        "z0_ty": z0_ty,
        "peak_ex_ty": peak_ex_ty,
        "arg_ty": arg_ty,
        "ex0_tok": ex0_tok,
        "rank0_tok": rank0_tok,
        "peak_ex_tok": peak_ex_tok,
        "arg_tok": arg_tok,
    }


def _null_wheel_worker(task):
    """
    Fresh-process worker for one null wheel. Installs the requested null before
    any box.wheel cut/cache, evaluates all_types on 12|34, and returns scalar
    metrics for every dataset Counter.
    """
    null_name, idx, seed, all_types, counters_map = task

    if ROOT not in sys.path:
        sys.path.insert(0, os.path.join(ROOT, "scripts"))

    from box.wheel import dealt_items, knife

    if null_name == "DEALT_MATCHED":
        dealt_items.install_at_source(
            seed, rings=(1, 3, 4), kept=knife.SPECIAL, pooled=False, matched=True
        )
    elif null_name == "DEALT_POOLED_MATCHED":
        dealt_items.install_at_source(
            seed, rings=(1, 3, 4), kept=knife.SPECIAL, pooled=True, matched=True
        )
    elif null_name == "RING_ROT":
        install_ring_rot_at_source(seed)
    else:
        raise ValueError(null_name)

    masks = compute_all_masks_current_wheel(all_types)
    res = {}
    for key, counter in counters_map.items():
        res[key] = eval_class_metrics(counter, masks)
    return null_name, idx, res


def _verify_null_invariants_worker(args):
    """
    Fresh-process sanity check verifying structural invariants of all 3 nulls.
    """
    null_name, seed = args
    if ROOT not in sys.path:
        sys.path.insert(0, os.path.join(ROOT, "scripts"))

    from box.sources import wheel as wdata
    from box.wheel import cut, dealt_items, knife

    drawn_items = {r: tuple(wdata.glyphs(r)) for r in (0, 1, 2, 3, 4, 5)}

    if null_name == "DEALT_MATCHED":
        dealt_items.install_at_source(
            seed, rings=(1, 3, 4), kept=knife.SPECIAL, pooled=False, matched=True
        )
        moved = 0
        for r in (1, 3, 4):
            orig = drawn_items[r]
            new = tuple(wdata.glyphs(r))
            assert len(orig) == len(new), f"ring {r} count mismatch"
            assert sorted(it.text for it in orig) == sorted(it.text for it in new)
            for a, b in zip(orig, new):
                if dealt_items.holds_mark(a, knife.SPECIAL):
                    assert a.text == b.text and abs(a.start - b.start) < 1e-9
                else:
                    assert len(cut.atoms_of(a, cut.SIGN)) == len(cut.atoms_of(b, cut.SIGN))
                    if a.text != b.text:
                        moved += 1
        assert moved > 0, "DEALT_MATCHED did not move any items"
        assert tuple(wdata.glyphs(2)) == drawn_items[2]
        return f"DEALT_MATCHED OK (moved={moved})"

    if null_name == "DEALT_POOLED_MATCHED":
        dealt_items.install_at_source(
            seed, rings=(1, 3, 4), kept=knife.SPECIAL, pooled=True, matched=True
        )
        orig_all = [it for r in (1, 3, 4) for it in drawn_items[r]]
        new_all = [it for r in (1, 3, 4) for it in wdata.glyphs(r)]
        assert sorted(it.text for it in orig_all) == sorted(it.text for it in new_all)
        cross_ring = 0
        for r in (1, 3, 4):
            orig_texts = Counter(it.text for it in drawn_items[r])
            new_texts = Counter(it.text for it in wdata.glyphs(r))
            if orig_texts != new_texts:
                cross_ring += 1
            for a, b in zip(drawn_items[r], wdata.glyphs(r)):
                if dealt_items.holds_mark(a, knife.SPECIAL):
                    assert a.text == b.text and abs(a.start - b.start) < 1e-9
                else:
                    assert len(cut.atoms_of(a, cut.SIGN)) == len(cut.atoms_of(b, cut.SIGN))
        assert cross_ring > 0, "DEALT_POOLED_MATCHED did not swap across rings"
        assert tuple(wdata.glyphs(2)) == drawn_items[2]
        return f"DEALT_POOLED_MATCHED OK (rings_changed={cross_ring})"

    if null_name == "RING_ROT":
        shifts = install_ring_rot_at_source(seed)
        assert shifts[2] == 0.0
        for r in (0, 1, 2, 3, 4, 5):
            orig = drawn_items[r]
            new = tuple(wdata.glyphs(r))
            assert len(orig) == len(new)
            phi = shifts[r]
            for a, b in zip(orig, new):
                assert a.text == b.text
                orig_span = (a.end - a.start) % 360.0
                new_span = (b.end - b.start) % 360.0
                assert abs(orig_span - new_span) < 1e-9
                diff = ((b.start - a.start) - phi) % 360.0
                assert min(diff, 360.0 - diff) < 1e-9
        return f"RING_ROT OK (phi1={shifts[1]:.1f}, phi3={shifts[3]:.1f}, phi4={shifts[4]:.1f})"

    raise ValueError(null_name)


def load_tokens(reading, kind):
    """
    Exact I637/I638 canonical token extraction (excluding f57v, f66r, f49v,
    f76r; certain len>=2 words; interior j>=1 for kind='P').
    """
    from box import sources

    out = []
    for p in sources.pages(reading, kind=kind):
        if p.name in EXCLUDED_PAGES:
            continue
        for ln in p.lines():
            for j, w in enumerate(ln):
                if kind == "P" and j == 0:
                    continue
                if w.uncertain or not w.written or len(w.written) < 2:
                    continue
                out.append((p.name, p.hand, w.written))
    return out


def nono_prefix_bucket(word):
    """
    Map a non-o- word to its Group D initial unit bucket (ch/sh take precedence).
    """
    if word.startswith("ch"):
        return "ch_prose"
    if word.startswith("sh"):
        return "sh_prose"
    c0 = word[0]
    if c0 in ("q", "k", "t", "d", "s", "l", "y"):
        return f"{c0}_prose"
    return "other_nono_prose"


def build_corpus_counters(reading):
    """
    Build all 12 primary Counters and 16 diagnostic prefix Counters for reading.
    """
    lbl = load_tokens(reading, "L")
    prose = load_tokens(reading, "P")

    out = {c: Counter() for c in PRIMARY_CLASSES + PREFIX_CLASSES}

    for _, h, w in lbl:
        if w[0] == "o":
            rest = w[1:]
            out["o_lbl_rest_ALL"][rest] += 1
            out["o_lbl_whole_ALL"][w] += 1
            if h in ("1", "2"):
                out["o_lbl_rest_H12"][rest] += 1
            elif h == "4":
                out["o_lbl_rest_H4"][rest] += 1
            if rest[0] == "k":
                out["ok_lbl_rest"][rest] += 1
            elif rest[0] == "t":
                out["ot_lbl_rest"][rest] += 1
            else:
                out["o_other_lbl_rest"][rest] += 1
        else:
            out["nono_lbl_whole_ALL"][w] += 1

    for _, h, w in prose:
        out["all_prose_whole_ALL"][w] += 1
        if w[0] == "o":
            rest = w[1:]
            out["o_prose_rest_ALL"][rest] += 1
            out["o_prose_whole_ALL"][w] += 1
            if h in ("1", "2"):
                out["o_prose_rest_H12"][rest] += 1
            if rest[0] == "k":
                out["ok_prose_rest"][rest] += 1
            elif rest[0] == "t":
                out["ot_prose_rest"][rest] += 1
            else:
                out["o_other_prose_rest"][rest] += 1
        else:
            out["nono_prose_whole_ALL"][w] += 1
            if h == "1":
                out["nono_prose_whole_H1"][w] += 1
            elif h == "2":
                out["nono_prose_whole_H2"][w] += 1
            out[nono_prefix_bucket(w)][w] += 1

    return out


def build_planted_counters(zl_counters, drawn_masks):
    """
    Build exact real-density PLANT_100, PLANT_50, and PLANT_ALT_100 (137 deg)
    Counters for all 12 primary classes from ZL class sizes and drawn f57v.
    """
    planted = {}
    for cls in PRIMARY_CLASSES:
        cnt = zl_counters[cls]
        zeros = Counter()
        jokers = Counter()
        n_info_tok = 0
        info_types = []
        for w, c in cnt.items():
            s = int(drawn_masks[w].sum())
            if s == 0:
                zeros[w] = c
            elif s == G1:
                jokers[w] = c
            else:
                n_info_tok += c
                info_types.append(w)

        info_types.sort()
        hold0 = [w for w in info_types if drawn_masks[w][0] == 1]
        hold137 = [w for w in info_types if drawn_masks[w][137] == 1]
        assert len(hold0) >= 5, f"Too few hold0 types for {cls}: {len(hold0)}"
        assert len(hold137) >= 5, f"Too few hold137 types for {cls}: {len(hold137)}"

        rng100 = random.Random(det_seed("PLANT_100", cls))
        c100 = Counter(zeros) + Counter(jokers) + Counter(rng100.choices(hold0, k=n_info_tok))
        planted[("PLANT_100", cls)] = c100

        rng50 = random.Random(det_seed("PLANT_50", cls))
        n_sig = n_info_tok // 2
        n_bg = n_info_tok - n_sig
        c50 = (
            Counter(zeros)
            + Counter(jokers)
            + Counter(rng50.choices(hold0, k=n_sig))
            + Counter(rng50.choices(info_types, k=n_bg))
        )
        planted[("PLANT_50", cls)] = c50

        rng_alt = random.Random(det_seed("PLANT_ALT_100", cls))
        calt = Counter(zeros) + Counter(jokers) + Counter(rng_alt.choices(hold137, k=n_info_tok))
        planted[("PLANT_ALT_100", cls)] = calt

    return planted


def verify_drawn_sanity(all_types, drawn_masks, zl_metrics, it_metrics):
    """
    Run Startup Sanity Checks 1 & 2 from plan.md on drawn f57v.
    """
    from box.wheel import envelope, thread

    # Check 1: Exact I638 anchor reproduction on o_lbl_rest_ALL
    zl_m = zl_metrics["o_lbl_rest_ALL"]
    it_m = it_metrics["o_lbl_rest_ALL"]
    assert zl_m["n_tot_tok"] == 621 and zl_m["n_info_tok"] == 325, zl_m
    assert zl_m["rank0_ty"] == 357 and abs(zl_m["ex0_ty"] - 10.29) < 0.02, zl_m
    assert it_m["n_tot_tok"] == 519 and it_m["n_info_tok"] == 279, it_m
    assert it_m["rank0_ty"] == 359 and abs(it_m["ex0_ty"] - 13.58) < 0.02, it_m
    print(
        f"[SANITY 1 OK] I638 anchor matched: ZL o_lbl_rest_ALL n={zl_m['n_tot_tok']} "
        f"(info={zl_m['n_info_tok']}, rk0={zl_m['rank0_ty']}, ex0={zl_m['ex0_ty']:+.2f}); "
        f"IT n={it_m['n_tot_tok']} (info={it_m['n_info_tok']}, rk0={it_m['rank0_ty']}, ex0={it_m['ex0_ty']:+.2f})",
        flush=True,
    )

    # Check 2: 8,000 random (word, angle) rasterizer checks vs Region.holds + I290 anchor
    rng = random.Random(det_seed("SANITY_RASTER"))
    sample_words = rng.sample(all_types, min(400, len(all_types)))
    checks = 0
    bdry_hits = 0
    for w in sample_words:
        variants = envelope.decompose_spellings((w,), rings=thread.RINGS)
        regs = [
            c.region("12|34")
            for v in variants
            for c in thread.compositions(
                v, thread.PROTOTYPE_CUTS, rings=thread.RINGS, groupings=("12|34",), same=thread.CLEAN
            )
            if c.region("12|34") is not None
        ]
        m = drawn_masks[w]
        for deg in rng.sample(range(G1), 20):
            exact = any(r.holds((float(deg),)) for r in regs)
            got = bool(m[deg])
            if exact != got:
                near = any(
                    r.holds(((float(deg) + eps) % 360.0,)) != exact for r in regs for eps in (-1e-6, 1e-6)
                )
                assert near, f"Rasterizer mismatch for {w} @ {deg}: exact={exact}, got={got}"
                bdry_hits += 1
            checks += 1

    # I290 anchor: qokeeody & qokeody hold around -28 deg (= 332 deg) on 12|34
    for anchor_w in ("qokeeody", "qokeody"):
        vs = envelope.decompose_spellings((anchor_w,), rings=thread.RINGS)
        regs = [
            c.region("12|34")
            for v in vs
            for c in thread.compositions(
                v, thread.PROTOTYPE_CUTS, rings=thread.RINGS, groupings=("12|34",), same=thread.CLEAN
            )
            if c.region("12|34") is not None
        ]
        assert any(r.holds((332.0,)) for r in regs), f"I290 anchor failed for {anchor_w}"

    print(
        f"[SANITY 2 OK] {checks} rasterizer checks vs Region.holds (boundary 1e-6 hits={bdry_hits}) + I290 anchor",
        flush=True,
    )


def summarize_against_null(real_m, null_list):
    """
    Compare drawn f57v scalar metrics against list of N_NULL null metric dicts.
    Uses strict '<' so ties never inflate win counts.
    """
    n = len(null_list)
    wins = {}
    means = {}
    for k in ("rank0_ty", "ex0_ty", "raw0_ty", "cov0_all_ty", "z0_ty", "peak_ex_ty", "rank0_tok", "ex0_tok", "peak_ex_tok"):
        rv = real_m[k]
        vals = [nm[k] for nm in null_list]
        wins[k] = sum(1 for v in vals if v < rv)
        means[k] = float(np.mean(vals))
    return wins, means, n


def main():
    t0 = time.time()
    print(f"Starting I639 (SEED={SEED}, N_NULL={N_NULL}, N_WORKERS={N_WORKERS})", flush=True)

    # Sanity Check 3 FIRST in fresh spawned workers before parent cuts the wheel
    ctx = mp.get_context("spawn")
    with ctx.Pool(processes=3, maxtasksperchild=1) as pool:
        inv_res = pool.map(
            _verify_null_invariants_worker,
            [(nm, det_seed("SANITY_NULL", nm)) for nm in NULL_NAMES],
        )
    print("[SANITY 3 OK] " + " | ".join(inv_res), flush=True)

    # Load ZL and IT Counters
    zl_counters = build_corpus_counters("zl")
    it_counters = build_corpus_counters("it")

    all_types = sorted(
        set().union(*(c.keys() for c in zl_counters.values()), *(c.keys() for c in it_counters.values()))
    )
    print(f"Loaded ZL & IT counters; total union unique types = {len(all_types)}", flush=True)

    # Evaluate drawn f57v in parent process
    t_drawn = time.time()
    drawn_masks = compute_all_masks_current_wheel(all_types)
    print(f"Computed drawn f57v 12|34 masks in {time.time() - t_drawn:.1f}s", flush=True)

    zl_drawn = {cls: eval_class_metrics(zl_counters[cls], drawn_masks) for cls in PRIMARY_CLASSES + PREFIX_CLASSES}
    it_drawn = {cls: eval_class_metrics(it_counters[cls], drawn_masks) for cls in PRIMARY_CLASSES + PREFIX_CLASSES}

    # Startup Sanity Checks 1 & 2
    verify_drawn_sanity(all_types, drawn_masks, zl_drawn, it_drawn)

    # Build exact real-density planted controls from ZL + drawn f57v
    planted_counters = build_planted_counters(zl_counters, drawn_masks)
    planted_drawn = {k: eval_class_metrics(cnt, drawn_masks) for k, cnt in planted_counters.items()}

    # Assemble single counters_map for all null wheel workers
    counters_map = {}
    for cls in PRIMARY_CLASSES + PREFIX_CLASSES:
        counters_map[("ZL", cls)] = dict(zl_counters[cls])
        counters_map[("IT", cls)] = dict(it_counters[cls])
    for (pkind, cls), cnt in planted_counters.items():
        counters_map[(pkind, cls)] = dict(cnt)
    print(f"Prepared {len(counters_map)} dataset counters per null wheel", flush=True)

    # Run all 3 nulls x N_NULL wheels in fresh spawned workers
    tasks = []
    for null_name in NULL_NAMES:
        for i in range(N_NULL):
            tasks.append((null_name, i, det_seed(null_name, i), all_types, counters_map))

    null_results = {nm: [None] * N_NULL for nm in NULL_NAMES}
    t_pool = time.time()
    done = 0
    total = len(tasks)
    with ctx.Pool(processes=N_WORKERS, maxtasksperchild=1) as pool:
        for null_name, idx, res in pool.imap_unordered(_null_wheel_worker, tasks):
            null_results[null_name][idx] = res
            done += 1
            if done % 25 == 0 or done == total:
                elapsed = time.time() - t_pool
                rate = done / elapsed if elapsed > 0 else 0.0
                eta = (total - done) / rate if rate > 0 else 0.0
                print(
                    f"[PROGRESS] {done}/{total} wheels ({elapsed:.1f}s elapsed, ETA {eta:.0f}s)",
                    flush=True,
                )

    # Write drawn_zero_main.tsv
    main_path = os.path.join(OUT_DIR, "drawn_zero_main.tsv")
    fields = [
        "class",
        "dataset",
        "null",
        "n_tot_ty",
        "n_tot_tok",
        "n_info_ty",
        "n_info_tok",
        "mean_w_ty",
        "raw0_ty",
        "cov0_all_ty",
        "ex0_ty",
        "rank0_ty",
        "z0_ty",
        "peak_ex_ty",
        "arg_ty",
        "ex0_tok",
        "rank0_tok",
        "peak_ex_tok",
        "arg_tok",
        "null_mean_rank0_ty",
        "wins_rank0_ty",
        "null_mean_ex0_ty",
        "wins_ex0_ty",
        "null_mean_raw0_ty",
        "wins_raw0_ty",
        "null_mean_cov0_all_ty",
        "wins_cov0_all_ty",
        "null_mean_z0_ty",
        "wins_z0_ty",
        "null_mean_peak_ex_ty",
        "wins_peak_ex_ty",
        "wins_rank0_tok",
        "wins_ex0_tok",
        "wins_peak_ex_tok",
    ]

    with open(main_path, "w", newline="", encoding="utf-8") as fh:
        wr = csv.DictWriter(fh, fieldnames=fields, delimiter="\t")
        wr.writeheader()
        for cls in PRIMARY_CLASSES:
            for ds in ("PLANT_100", "PLANT_50", "PLANT_ALT_100", "ZL", "IT"):
                if ds == "ZL":
                    rm = zl_drawn[cls]
                elif ds == "IT":
                    rm = it_drawn[cls]
                else:
                    rm = planted_drawn[(ds, cls)]
                for null_name in NULL_NAMES:
                    nlist = [wres[(ds, cls)] for wres in null_results[null_name]]
                    wins, means, _ = summarize_against_null(rm, nlist)
                    wr.writerow(
                        {
                            "class": cls,
                            "dataset": ds,
                            "null": null_name,
                            "n_tot_ty": rm["n_tot_ty"],
                            "n_tot_tok": rm["n_tot_tok"],
                            "n_info_ty": rm["n_info_ty"],
                            "n_info_tok": rm["n_info_tok"],
                            "mean_w_ty": f"{rm['mean_w_ty']:.2f}",
                            "raw0_ty": f"{rm['raw0_ty']:.2f}",
                            "cov0_all_ty": f"{rm['cov0_all_ty']:.2f}",
                            "ex0_ty": f"{rm['ex0_ty']:.2f}",
                            "rank0_ty": rm["rank0_ty"],
                            "z0_ty": f"{rm['z0_ty']:.2f}",
                            "peak_ex_ty": f"{rm['peak_ex_ty']:.2f}",
                            "arg_ty": rm["arg_ty"],
                            "ex0_tok": f"{rm['ex0_tok']:.2f}",
                            "rank0_tok": rm["rank0_tok"],
                            "peak_ex_tok": f"{rm['peak_ex_tok']:.2f}",
                            "arg_tok": rm["arg_tok"],
                            "null_mean_rank0_ty": f"{means['rank0_ty']:.1f}",
                            "wins_rank0_ty": wins["rank0_ty"],
                            "null_mean_ex0_ty": f"{means['ex0_ty']:.2f}",
                            "wins_ex0_ty": wins["ex0_ty"],
                            "null_mean_raw0_ty": f"{means['raw0_ty']:.2f}",
                            "wins_raw0_ty": wins["raw0_ty"],
                            "null_mean_cov0_all_ty": f"{means['cov0_all_ty']:.2f}",
                            "wins_cov0_all_ty": wins["cov0_all_ty"],
                            "null_mean_z0_ty": f"{means['z0_ty']:.2f}",
                            "wins_z0_ty": wins["z0_ty"],
                            "null_mean_peak_ex_ty": f"{means['peak_ex_ty']:.2f}",
                            "wins_peak_ex_ty": wins["peak_ex_ty"],
                            "wins_rank0_tok": wins["rank0_tok"],
                            "wins_ex0_tok": wins["ex0_tok"],
                            "wins_peak_ex_tok": wins["peak_ex_tok"],
                        }
                    )

    # Write drawn_zero_prefixes.tsv (Group D diagnostic breakdown)
    pref_path = os.path.join(OUT_DIR, "drawn_zero_prefixes.tsv")
    with open(pref_path, "w", newline="", encoding="utf-8") as fh:
        wr = csv.DictWriter(fh, fieldnames=fields, delimiter="\t")
        wr.writeheader()
        for cls in PREFIX_CLASSES:
            for ds in ("ZL", "IT"):
                rm = zl_drawn[cls] if ds == "ZL" else it_drawn[cls]
                for null_name in NULL_NAMES:
                    nlist = [wres[(ds, cls)] for wres in null_results[null_name]]
                    wins, means, _ = summarize_against_null(rm, nlist)
                    wr.writerow(
                        {
                            "class": cls,
                            "dataset": ds,
                            "null": null_name,
                            "n_tot_ty": rm["n_tot_ty"],
                            "n_tot_tok": rm["n_tot_tok"],
                            "n_info_ty": rm["n_info_ty"],
                            "n_info_tok": rm["n_info_tok"],
                            "mean_w_ty": f"{rm['mean_w_ty']:.2f}",
                            "raw0_ty": f"{rm['raw0_ty']:.2f}",
                            "cov0_all_ty": f"{rm['cov0_all_ty']:.2f}",
                            "ex0_ty": f"{rm['ex0_ty']:.2f}",
                            "rank0_ty": rm["rank0_ty"],
                            "z0_ty": f"{rm['z0_ty']:.2f}",
                            "peak_ex_ty": f"{rm['peak_ex_ty']:.2f}",
                            "arg_ty": rm["arg_ty"],
                            "ex0_tok": f"{rm['ex0_tok']:.2f}",
                            "rank0_tok": rm["rank0_tok"],
                            "peak_ex_tok": f"{rm['peak_ex_tok']:.2f}",
                            "arg_tok": rm["arg_tok"],
                            "null_mean_rank0_ty": f"{means['rank0_ty']:.1f}",
                            "wins_rank0_ty": wins["rank0_ty"],
                            "null_mean_ex0_ty": f"{means['ex0_ty']:.2f}",
                            "wins_ex0_ty": wins["ex0_ty"],
                            "null_mean_raw0_ty": f"{means['raw0_ty']:.2f}",
                            "wins_raw0_ty": wins["raw0_ty"],
                            "null_mean_cov0_all_ty": f"{means['cov0_all_ty']:.2f}",
                            "wins_cov0_all_ty": wins["cov0_all_ty"],
                            "null_mean_z0_ty": f"{means['z0_ty']:.2f}",
                            "wins_z0_ty": wins["z0_ty"],
                            "null_mean_peak_ex_ty": f"{means['peak_ex_ty']:.2f}",
                            "wins_peak_ex_ty": wins["peak_ex_ty"],
                            "wins_rank0_tok": wins["rank0_tok"],
                            "wins_ex0_tok": wins["ex0_tok"],
                            "wins_peak_ex_tok": wins["peak_ex_tok"],
                        }
                    )

    print(
        f"DONE in {time.time() - t0:.1f}s -> wrote {main_path} and {pref_path}",
        flush=True,
    )


if __name__ == "__main__":
    main()
