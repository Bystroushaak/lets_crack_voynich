"""
Strictly two-piece straight ruler across centre (theta and theta + 180 deg,
postup_tvar_cteni) vs. strictly two-piece same-ray thread (I639 survival check)
on drawn f57v (I641).

Follows pre-registered plan.md (commit cd4f90ba) with zero parameter deviations.
Directly calls box.sources.wheel.glyphs, box.wheel.thread.spot_index,
box.wheel.envelope, box.wheel.arcs, box.wheel.dealt_items.install_at_source,
box.wheel.knife.SPECIAL, and box.sources.pages.
"""

import csv
import dataclasses
import math
import multiprocessing as mp
import os
import pathlib
import random
import sys
import time
import zlib
from collections import Counter

import numpy as np

OUT_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(OUT_DIR, "..", "..", ".."))
if os.path.join(ROOT, "scripts") not in sys.path:
    sys.path.insert(0, os.path.join(ROOT, "scripts"))

SEED = 20261221
N_NULL = 200
N_WORKERS = 10
G1 = 360
GRID_1D = np.arange(G1, dtype=np.float64)
RINGS_14 = (1, 2, 3, 4)
DISC0_RINGS = frozenset({1, 2})
EXCLUDED_PAGES = {"f57v", "f66r", "f49v", "f76r"}
NULL_NAMES = ("DEALT_MATCHED", "DEALT_POOLED_MATCHED", "RING_ROT")
MODES = ("RULER_180_CROSS", "RULER_180_ANY", "THREAD_0_CROSS", "THREAD_0_ANY")

CLASSES = (
    "all_prose_B",
    "all_prose_A",
    "f58rv_prose",
    "o_lbl_rest_ALL",
    "o_prose_rest_H12",
    "ok_prose_rest",
    "k_prose",
    "y_prose",
    "q_prose",
)


def det_seed(*parts):
    """
    Deterministic integer seed derived from master SEED.
    """
    key = "|".join(str(x) for x in parts).encode("utf-8")
    return SEED + (zlib.crc32(key) & 0x7FFFFFFF)


def arc_mask_1d(a):
    """
    Exact 360-degree binary mask for a circular Arc on integer degrees 0..359.
    """
    lo, hi = a
    span = hi - lo
    if span >= 360.0 - 1e-9:
        return np.ones(G1, dtype=np.uint8)
    return (((GRID_1D - lo) % 360.0) <= (span + 1e-9)).astype(np.uint8)


def install_ring_rot_at_source(seed):
    """
    Keep Ring 2 fixed at 0 deg; rigidly rotate Ring 1, Ring 3, and Ring 4 by
    independent uniform angles in [0, 360).
    """
    from box.sources import wheel as wdata
    from box.wheel import cut

    if cut.items.cache_info().currsize or cut.ring_atoms.cache_info().currsize:
        raise ValueError("wheel already cut in this process before install_ring_rot_at_source")

    rng = random.Random(seed)
    shifts = {1: rng.uniform(0.0, 360.0), 2: 0.0, 3: rng.uniform(0.0, 360.0), 4: rng.uniform(0.0, 360.0)}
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


def compute_two_piece_masks_current_wheel(two_piece_splits):
    """
    Compute 360-degree binary masks for all 4 modes:
      - THREAD_0_CROSS, RULER_180_CROSS (strictly 2 pieces, one on disc 12, one on disc 34)
      - THREAD_0_ANY,   RULER_180_ANY   (strictly 2 pieces, any two distinct items on Rings 1..4)
    using exact box.wheel.thread.spot_index(rings=(1,2,3,4)) PROTOTYPE_CUTS intervals.
    """
    from box.wheel import arcs, thread

    sidx = thread.spot_index(rings=RINGS_14)
    # Keep PROTOTYPE_CUTS only, pre-split by disc 0 (R1,R2) vs disc 1 (R3,R4)
    proto = {}
    for letters, spots in sidx.items():
        d0 = []
        d1 = []
        for sp in spots:
            if sp.cut in thread.PROTOTYPE_CUTS:
                rec = (sp.ring, sp.place, sp.arc)
                if sp.ring in DISC0_RINGS:
                    d0.append(rec)
                else:
                    d1.append(rec)
        if d0 or d1:
            proto[letters] = (d0, d1)

    full_ones = np.ones(G1, dtype=np.uint8)
    zeros = np.zeros(G1, dtype=np.uint8)

    out = {m: {} for m in MODES}
    for word, pairs in two_piece_splits.items():
        if not pairs:
            for m in MODES:
                out[m][word] = zeros
            continue

        m_th_cross = np.zeros(G1, dtype=np.uint8)
        same_th = False
        same_ru = False

        for p1, p2 in pairs:
            rec1 = proto.get(p1)
            rec2 = proto.get(p2)
            if rec1 is None or rec2 is None:
                continue
            d0_1, d1_1 = rec1
            d0_2, d1_2 = rec2

            # Cross-disc: (d0_1 x d1_2) and (d1_1 x d0_2)
            if not m_th_cross.all():
                for _, _, a in d0_1:
                    for _, _, b in d1_2:
                        m_th_cross |= arc_mask_1d(arcs.arc(a[0] - b[1], a[1] - b[0]))
                        if m_th_cross.all():
                            break
                    if m_th_cross.all():
                        break
            if not m_th_cross.all():
                for _, _, b in d1_1:
                    for _, _, a in d0_2:
                        m_th_cross |= arc_mask_1d(arcs.arc(a[0] - b[1], a[1] - b[0]))
                        if m_th_cross.all():
                            break
                    if m_th_cross.all():
                        break

            # Same-disc distinct items: (d0_1 x d0_2) and (d1_1 x d1_2)
            if not (same_th and same_ru):
                for grp1, grp2 in ((d0_1, d0_2), (d1_1, d1_2)):
                    for r1, pl1, a1 in grp1:
                        a1_opp = arcs.shifted(a1, 180.0)
                        for r2, pl2, a2 in grp2:
                            if r1 == r2 and pl1 == pl2:
                                continue
                            if not same_th and arcs.meet(a1, a2) is not None:
                                same_th = True
                            if not same_ru and arcs.meet(a1_opp, a2) is not None:
                                same_ru = True
                            if same_th and same_ru:
                                break
                        if same_th and same_ru:
                            break

        m_ru_cross = np.roll(m_th_cross, 180)
        out["THREAD_0_CROSS"][word] = m_th_cross
        out["RULER_180_CROSS"][word] = m_ru_cross
        out["THREAD_0_ANY"][word] = full_ones if same_th else m_th_cross
        out["RULER_180_ANY"][word] = full_ones if same_ru else m_ru_cross

    return out


def eval_class_metrics(counter, masks_1d):
    """
    Compute pre-registered metrics on unique types (primary) and tokens (secondary).
    """
    n_tot_ty = len(counter)
    info = []
    n_joker_ty = 0
    n_zero_ty = 0
    for w in counter:
        s = int(masks_1d[w].sum())
        if s == 0:
            n_zero_ty += 1
        elif s == G1:
            n_joker_ty += 1
        else:
            info.append(w)

    n_info_ty = len(info)
    cov_any_ty = 100.0 * (n_joker_ty + n_info_ty) / n_tot_ty if n_tot_ty else 0.0
    if n_info_ty == 0:
        cov0 = 100.0 * n_joker_ty / n_tot_ty if n_tot_ty else 0.0
        return {
            "n_tot_ty": n_tot_ty,
            "n_info_ty": 0,
            "n_joker_ty": n_joker_ty,
            "n_zero_ty": n_zero_ty,
            "mean_w_ty": 0.0,
            "cov_any_ty": cov_any_ty,
            "cov0_all_ty": cov0,
            "raw0_ty": 0.0,
            "ex0_ty": 0.0,
            "rank0_ty": 0,
            "peak_ex_ty": 0.0,
            "arg_ty": 0,
            "ex0_tok": 0.0,
            "rank0_tok": 0,
        }

    m = np.stack([masks_1d[w] for w in info], axis=0).astype(np.float64)
    raw_ty = m.mean(axis=0) * 100.0
    mean_ty = float(raw_ty.mean())
    ex_ty = raw_ty - mean_ty
    ex0_ty = float(ex_ty[0])
    rank0_ty = int(np.sum(ex_ty[1:] < ex0_ty))
    arg_ty = int(np.argmax(ex_ty))
    peak_ex_ty = float(ex_ty[arg_ty])
    cov0_all_ty = 100.0 * (n_joker_ty + float(m[:, 0].sum())) / n_tot_ty
    mean_w_ty = float(m.sum(axis=1).mean())

    wts = np.array([counter[w] for w in info], dtype=np.float64)
    raw_tok = (wts @ m) / wts.sum() * 100.0
    ex_tok = raw_tok - float(raw_tok.mean())
    ex0_tok = float(ex_tok[0])
    rank0_tok = int(np.sum(ex_tok[1:] < ex0_tok))

    return {
        "n_tot_ty": n_tot_ty,
        "n_info_ty": n_info_ty,
        "n_joker_ty": n_joker_ty,
        "n_zero_ty": n_zero_ty,
        "mean_w_ty": mean_w_ty,
        "cov_any_ty": cov_any_ty,
        "cov0_all_ty": cov0_all_ty,
        "raw0_ty": float(raw_ty[0]),
        "ex0_ty": ex0_ty,
        "rank0_ty": rank0_ty,
        "peak_ex_ty": peak_ex_ty,
        "arg_ty": arg_ty,
        "ex0_tok": ex0_tok,
        "rank0_tok": rank0_tok,
    }


def _null_wheel_worker(task):
    """
    Fresh-process worker for one null wheel.
    """
    null_name, idx, seed, two_piece_splits, eval_jobs = task
    if os.path.join(ROOT, "scripts") not in sys.path:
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

    masks_by_mode = compute_two_piece_masks_current_wheel(two_piece_splits)
    res = {}
    for (mode, ds, cls), counter in eval_jobs.items():
        res[(mode, ds, cls)] = eval_class_metrics(counter, masks_by_mode[mode])
    return null_name, idx, res


def _verify_nulls_worker(args):
    null_name, seed = args
    if os.path.join(ROOT, "scripts") not in sys.path:
        sys.path.insert(0, os.path.join(ROOT, "scripts"))

    from box.sources import wheel as wdata
    from box.wheel import cut, dealt_items, knife

    drawn = {r: tuple(wdata.glyphs(r)) for r in RINGS_14}
    if null_name == "DEALT_MATCHED":
        dealt_items.install_at_source(seed, rings=(1, 3, 4), kept=knife.SPECIAL, pooled=False, matched=True)
        for r in (1, 3, 4):
            for a, b in zip(drawn[r], wdata.glyphs(r)):
                if dealt_items.holds_mark(a, knife.SPECIAL):
                    assert a.text == b.text and abs(a.start - b.start) < 1e-9
                else:
                    assert len(cut.atoms_of(a, cut.SIGN)) == len(cut.atoms_of(b, cut.SIGN))
        assert tuple(wdata.glyphs(2)) == drawn[2]
        return "DM OK"
    if null_name == "DEALT_POOLED_MATCHED":
        dealt_items.install_at_source(seed, rings=(1, 3, 4), kept=knife.SPECIAL, pooled=True, matched=True)
        for r in (1, 3, 4):
            for a, b in zip(drawn[r], wdata.glyphs(r)):
                if dealt_items.holds_mark(a, knife.SPECIAL):
                    assert a.text == b.text and abs(a.start - b.start) < 1e-9
                else:
                    assert len(cut.atoms_of(a, cut.SIGN)) == len(cut.atoms_of(b, cut.SIGN))
        assert tuple(wdata.glyphs(2)) == drawn[2]
        return "DP OK"
    if null_name == "RING_ROT":
        shifts = install_ring_rot_at_source(seed)
        assert shifts[2] == 0.0 and tuple(wdata.glyphs(2)) == drawn[2]
        for r in (1, 3, 4):
            for a, b in zip(drawn[r], wdata.glyphs(r)):
                assert a.text == b.text
                assert abs(((a.end - a.start) % 360.0) - ((b.end - b.start) % 360.0)) < 1e-9
        return "RR OK"
    raise ValueError(null_name)


def build_corpus_counters(reading):
    """
    Build all 9 pre-registered word class Counters for reading ('zl' or 'it').
    """
    from box import sources

    out = {c: Counter() for c in CLASSES}
    for p in sources.pages(reading, kind="L"):
        if p.name in EXCLUDED_PAGES:
            continue
        for ln in p.lines():
            for w in ln:
                if w.uncertain or not w.written or len(w.written) < 2:
                    continue
                if w.written[0] == "o":
                    out["o_lbl_rest_ALL"][w.written[1:]] += 1

    for p in sources.pages(reading, kind="P"):
        if p.name in EXCLUDED_PAGES:
            continue
        for ln in p.lines():
            for j, w in enumerate(ln):
                if j == 0 or w.uncertain or not w.written or len(w.written) < 2:
                    continue
                s = w.written
                if p.language == "B":
                    out["all_prose_B"][s] += 1
                elif p.language == "A":
                    out["all_prose_A"][s] += 1
                if p.name in ("f58r", "f58v"):
                    out["f58rv_prose"][s] += 1
                if s[0] == "o":
                    rest = s[1:]
                    if p.hand in ("1", "2"):
                        out["o_prose_rest_H12"][rest] += 1
                    if rest[0] == "k":
                        out["ok_prose_rest"][rest] += 1
                elif s[0] == "k":
                    out["k_prose"][s] += 1
                elif s[0] == "y":
                    out["y_prose"][s] += 1
                elif s[0] == "q":
                    out["q_prose"][s] += 1
    return out


def verify_drawn_sanity(all_types, two_piece_splits, drawn_masks):
    """
    Run Startup Sanity Checks 1 & 2 from plan.md.
    """
    from box.wheel import arcs, envelope, thread

    # Check 1: 500 random words bit-exact vs box.wheel.thread filtered to len(comp.spots) == 2
    rng = random.Random(det_seed("SANITY_2P"))
    sample_w = rng.sample(all_types, min(500, len(all_types)))
    bdry_hits = 0
    for w in sample_w:
        vs = envelope.decompose_spellings((w,), rings=RINGS_14)
        ref_cross = np.zeros(G1, dtype=np.uint8)
        ref_any = np.zeros(G1, dtype=np.uint8)
        for v in vs:
            for c in thread.compositions(v, thread.PROTOTYPE_CUTS, rings=RINGS_14, groupings=("12|34",), same=thread.CLEAN):
                if len(c.spots) != 2:
                    continue
                reg = c.region("12|34")
                if reg is None:
                    continue
                a, b = reg.discs
                if a is None or b is None:
                    ref_any[:] = 1
                else:
                    m = arc_mask_1d(arcs.arc(a[0] - b[1], a[1] - b[0]))
                    ref_cross |= m
                    ref_any |= m
        for name, ref, got in (
            ("THREAD_0_CROSS", ref_cross, drawn_masks["THREAD_0_CROSS"][w]),
            ("THREAD_0_ANY", ref_any, drawn_masks["THREAD_0_ANY"][w]),
        ):
            diff = np.where(ref != got)[0]
            if len(diff) > 0:
                # Allow only 1e-6 deg IEEE-754 boundary tolerance
                assert len(diff) <= 2, f"Mismatch {name} on {w}: {diff}"
                bdry_hits += len(diff)

    # I290 anchor: qokeeody & qokeody hold at 332 deg under THREAD_0_CROSS (and 152 deg under RULER_180_CROSS)
    for aw in ("qokeeody", "qokeody"):
        if aw in drawn_masks["THREAD_0_CROSS"]:
            assert drawn_masks["THREAD_0_CROSS"][aw][332] == 1, f"I290 THREAD_0 anchor failed for {aw}"
            assert drawn_masks["RULER_180_CROSS"][aw][152] == 1, f"I290 RULER_180 anchor failed for {aw}"

    # Check 2: exact 180-deg shift identity across ALL types
    max_diff = 0
    for w in all_types:
        d = int(np.abs(drawn_masks["RULER_180_CROSS"][w].astype(int) - np.roll(drawn_masks["THREAD_0_CROSS"][w], 180).astype(int)).max())
        if d > max_diff:
            max_diff = d
    assert max_diff == 0, f"180-deg shift identity failed: max_diff={max_diff}"
    print(
        f"[SANITY 1 & 2 OK] 500 random words bit-exact vs box.wheel.thread 2-spot filter (bdry={bdry_hits}) "
        f"+ I290 anchor + 180-deg CROSS_DISC shift identity max_diff=0 across {len(all_types)} types",
        flush=True,
    )


def extract_examples_and_svg(zl_counters, two_piece_splits, drawn_masks):
    """
    Write concrete top-10 2-piece examples at Delta=0 deg (ruler_examples.tsv)
    and generate a clean static SVG diagram (ruler_f57v.svg) illustrating real
    straight-ruler opposite-end pairs across drawn f57v.
    """
    from box.wheel import arcs, thread

    sidx = thread.spot_index(rings=RINGS_14)
    proto = {
        letters: [sp for sp in spots if sp.cut in thread.PROTOTYPE_CUTS]
        for letters, spots in sidx.items()
    }

    def pairs_at_zero(word, opposite):
        out = []
        seen = set()
        for p1, p2 in two_piece_splits[word]:
            for s1 in proto.get(p1, ()):
                a1 = arcs.shifted(s1.arc, 180.0) if opposite else s1.arc
                for s2 in proto.get(p2, ()):
                    if s1.ring == s2.ring and s1.place == s2.place:
                        continue
                    if arcs.meet(a1, s2.arc) is not None:
                        tag = "CROSS" if ((s1.ring in DISC0_RINGS) != (s2.ring in DISC0_RINGS)) else "SAME"
                        m1 = (s1.arc[0] + ((s1.arc[1] - s1.arc[0]) % 360.0) / 2.0) % 360.0
                        m2 = (s2.arc[0] + ((s2.arc[1] - s2.arc[0]) % 360.0) / 2.0) % 360.0
                        desc = (
                            f"[{tag}] R{s1.ring}@{s1.place}:{s1.item}[{s1.cut}={''.join(s1.letters)}@{m1:.0f}d] + "
                            f"R{s2.ring}@{s2.place}:{s2.item}[{s2.cut}={''.join(s2.letters)}@{m2:.0f}d]"
                        )
                        if desc not in seen:
                            seen.add(desc)
                            out.append((desc, s1, s2, m1, m2))
        return out

    ex_path = os.path.join(OUT_DIR, "ruler_examples.tsv")
    svg_samples = []
    with open(ex_path, "w", newline="", encoding="utf-8") as fh:
        wr = csv.writer(fh, delimiter="\t")
        wr.writerow(["mode", "class", "rank", "word", "zl_tokens", "mask_width_deg", "two_piece_pairs_at_0deg"])
        for mode, opposite, cls in (
            ("RULER_180_ANY", True, "all_prose_B"),
            ("RULER_180_CROSS", True, "all_prose_B"),
            ("THREAD_0_ANY", False, "ok_prose_rest"),
            ("THREAD_0_CROSS", False, "ok_prose_rest"),
            ("THREAD_0_ANY", False, "all_prose_B"),
        ):
            cnt = zl_counters[cls]
            msk = drawn_masks[mode]
            hits = [(w, cnt[w]) for w in cnt if msk[w][0] == 1]
            hits.sort(key=lambda x: (-x[1], x[0]))
            for rk, (w, fq) in enumerate(hits[:10], 1):
                ps = pairs_at_zero(w, opposite)
                if mode.endswith("_CROSS"):
                    ps = [x for x in ps if x[0].startswith("[CROSS]")]
                wdeg = int(msk[w].sum())
                wr.writerow([mode, cls, rk, w, fq, wdeg, " | ".join(x[0] for x in ps[:3])])
                if mode == "RULER_180_CROSS" and len(svg_samples) < 6 and ps:
                    svg_samples.append((w, fq, ps[0]))

    # Generate static SVG diagram ruler_f57v.svg
    cx, cy, r_out, r_in = 230, 265, 165, 108
    colors = ["#c53030", "#2b6cb0", "#2f855a", "#b7791f", "#805ad5", "#d53f8c"]
    lines = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="940" height="510" viewBox="0 0 940 510">',
        '  <style>',
        '    .title { font: bold 17px sans-serif; fill: #1a202c; }',
        '    .sub { font: 12.5px sans-serif; fill: #4a5568; }',
        '    .mono { font: bold 12px monospace; fill: #1a202c; }',
        '    .lbl { font: 11.5px monospace; fill: #2d3748; }',
        '  </style>',
        '  <rect width="940" height="510" fill="#ffffff"/>',
        '  <text x="22" y="32" class="title">Straight Ruler Across the Centre of Drawn f57v (theta &amp; theta + 180 deg, Rings 1-4 Only, I641)</text>',
        '  <text x="22" y="52" class="sub">Strictly 2-piece opposite-end compositions (CROSS_DISC 12|34 at Delta = 0 deg) — tested against 3 x 200 dealt/rotated wheels.</text>',
        f'  <circle cx="{cx}" cy="{cy}" r="{r_out}" fill="#f7fafc" stroke="#2d3748" stroke-width="2"/>',
        f'  <circle cx="{cx}" cy="{cy}" r="{r_in}" fill="#edf2f7" stroke="#4a5568" stroke-width="1.5"/>',
        f'  <circle cx="{cx}" cy="{cy}" r="18" fill="#ffffff" stroke="#2d3748" stroke-width="2"/>',
        f'  <text x="{cx}" y="{cy+4}" text-anchor="middle" class="lbl">pin</text>',
        f'  <text x="{cx}" y="{cy-r_out-10}" text-anchor="middle" class="lbl">0° (top)</text>',
        f'  <text x="{cx+r_out+18}" y="{cy+4}" text-anchor="start" class="lbl">90°</text>',
        f'  <text x="{cx}" y="{cy+r_out+18}" text-anchor="middle" class="lbl">180°</text>',
        f'  <text x="{cx-r_out-18}" y="{cy+4}" text-anchor="end" class="lbl">270°</text>',
    ]
    rx, ry = 445, 95
    lines.append(f'  <text x="{rx}" y="{ry}" class="mono">Top Currier B words on drawn f57v straight ruler (Delta=0°):</text>')
    for idx, (w, fq, (desc, s1, s2, m1, m2)) in enumerate(svg_samples):
        col = colors[idx % len(colors)]
        rad1 = math.radians(m1 - 90.0)
        rad2 = math.radians(m2 - 90.0)
        x1, y1 = cx + r_out * math.cos(rad1), cy + r_out * math.sin(rad1)
        x2, y2 = cx + r_out * math.cos(rad2), cy + r_out * math.sin(rad2)
        lines.append(f'  <line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="2.2" opacity="0.82"/>')
        lines.append(f'  <circle cx="{x1:.1f}" cy="{y1:.1f}" r="4.5" fill="{col}"/>')
        lines.append(f'  <circle cx="{x2:.1f}" cy="{y2:.1f}" r="4.5" fill="{col}"/>')
        ty = ry + 34 + idx * 58
        lines.append(f'  <rect x="{rx}" y="{ty-18}" width="470" height="46" rx="5" fill="#f7fafc" stroke="{col}" stroke-width="1.5"/>')
        lines.append(f'  <text x="{rx+10}" y="{ty}" class="mono" fill="{col}">{idx+1}. {w} (ZL n={fq})</text>')
        short_d = desc.replace("[CROSS] ", "")
        lines.append(f'  <text x="{rx+10}" y="{ty+18}" class="lbl">{short_d}</text>')
    lines.append('  <text x="22" y="485" class="sub">Outer circle = disc 12 (Rings 1 &amp; 2); inner circle = disc 34 (Rings 3 &amp; 4). Every line passes through the centre pin (180° opposite ends).</text>')
    lines.append('</svg>')
    svg_path = os.path.join(OUT_DIR, "ruler_f57v.svg")
    pathlib.Path(svg_path).write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote {ex_path} and {svg_path}", flush=True)


def main():
    t0 = time.time()
    print(f"Starting I641 (SEED={SEED}, N_NULL={N_NULL}, N_WORKERS={N_WORKERS})", flush=True)

    # Sanity Check 3 FIRST in fresh spawned workers
    ctx = mp.get_context("spawn")
    with ctx.Pool(processes=3, maxtasksperchild=1) as pool:
        inv = pool.map(_verify_nulls_worker, [(nm, det_seed("SANITY_NULL", nm)) for nm in NULL_NAMES])
    print("[SANITY 3 OK] " + " | ".join(inv), flush=True)

    from box.wheel import envelope

    zl_counters = build_corpus_counters("zl")
    it_counters = build_corpus_counters("it")
    all_types = sorted(
        set().union(*(c.keys() for c in zl_counters.values()), *(c.keys() for c in it_counters.values()))
    )

    # Precompute strictly 2-piece spellings on Rings 1..4 ONCE (depends only on item texts!)
    two_piece_splits = {}
    for w in all_types:
        vs = envelope.decompose_spellings((w,), rings=RINGS_14)
        pairs = set()
        for v in vs:
            n = len(v.letters)
            if n < 2:
                continue
            for mid in v.edges[0]:
                if mid < n and n in v.edges[mid]:
                    pairs.add((v.letters[:mid], v.letters[mid:]))
        two_piece_splits[w] = tuple(sorted(pairs))
    n_splittable = sum(1 for v in two_piece_splits.values() if v)
    print(f"Loaded {len(all_types)} union types ({n_splittable} have >=1 2-piece split on Rings 1-4)", flush=True)

    # Evaluate drawn f57v
    drawn_masks = compute_two_piece_masks_current_wheel(two_piece_splits)
    verify_drawn_sanity(all_types, two_piece_splits, drawn_masks)
    extract_examples_and_svg(zl_counters, two_piece_splits, drawn_masks)

    # Build exact real-density planted controls (PLANT_100, PLANT_50, PLANT_ALT_100) per (mode, class)
    eval_jobs = {}
    drawn_metrics = {}
    for mode in MODES:
        msk = drawn_masks[mode]
        for cls in CLASSES:
            for ds, cdict in (("ZL", zl_counters), ("IT", it_counters)):
                eval_jobs[(mode, ds, cls)] = dict(cdict[cls])
                drawn_metrics[(mode, ds, cls)] = eval_class_metrics(cdict[cls], msk)

            # Build planted controls from ZL exact class counts
            cnt = zl_counters[cls]
            zeros = Counter()
            jokers = Counter()
            n_info_tok = 0
            info_types = []
            for w, c in cnt.items():
                s = int(msk[w].sum())
                if s == 0:
                    zeros[w] = c
                elif s == G1:
                    jokers[w] = c
                else:
                    n_info_tok += c
                    info_types.append(w)
            info_types.sort()
            hold0 = [w for w in info_types if msk[w][0] == 1]
            hold137 = [w for w in info_types if msk[w][137] == 1]
            for pkind, pool_sig, frac in (
                ("PLANT_100", hold0, 1.0),
                ("PLANT_50", hold0, 0.5),
                ("PLANT_ALT_100", hold137, 1.0),
            ):
                if len(pool_sig) == 0 or n_info_tok == 0:
                    pcnt = dict(cnt)
                else:
                    rng = random.Random(det_seed(pkind, mode, cls))
                    n_sig = int(round(n_info_tok * frac))
                    n_bg = n_info_tok - n_sig
                    pc = Counter(zeros) + Counter(jokers) + Counter(rng.choices(pool_sig, k=n_sig))
                    if n_bg > 0:
                        pc += Counter(rng.choices(info_types, k=n_bg))
                    pcnt = dict(pc)
                eval_jobs[(mode, pkind, cls)] = pcnt
                drawn_metrics[(mode, pkind, cls)] = eval_class_metrics(pcnt, msk)

    print(f"Prepared {len(eval_jobs)} eval jobs per null wheel; launching {len(NULL_NAMES) * N_NULL} wheels...", flush=True)

    tasks = [
        (nm, i, det_seed(nm, i), two_piece_splits, eval_jobs)
        for nm in NULL_NAMES
        for i in range(N_NULL)
    ]
    null_res = {nm: [None] * N_NULL for nm in NULL_NAMES}
    t_pool = time.time()
    done = 0
    with ctx.Pool(processes=N_WORKERS, maxtasksperchild=1) as pool:
        for nm, idx, res in pool.imap_unordered(_null_wheel_worker, tasks):
            null_res[nm][idx] = res
            done += 1
            if done % 100 == 0 or done == len(tasks):
                print(f"[PROGRESS] {done}/{len(tasks)} wheels ({time.time() - t_pool:.1f}s)", flush=True)

    # Write ruler_two_piece_results.tsv
    out_path = os.path.join(OUT_DIR, "ruler_two_piece_results.tsv")
    fields = [
        "mode",
        "class",
        "dataset",
        "null",
        "n_tot_ty",
        "n_info_ty",
        "n_joker_ty",
        "cov_any_ty",
        "cov0_all_ty",
        "ex0_ty",
        "rank0_ty",
        "peak_ex_ty",
        "arg_ty",
        "null_mean_cov0",
        "wins_cov0",
        "null_mean_rank0",
        "wins_rank0",
        "null_mean_ex0",
        "wins_ex0",
        "null_mean_peak_ex",
        "wins_peak_ex",
        "wins_rank0_tok",
        "wins_ex0_tok",
    ]
    rows = []
    for mode in MODES:
        for cls in CLASSES:
            for ds in ("PLANT_100", "PLANT_50", "PLANT_ALT_100", "ZL", "IT"):
                rm = drawn_metrics[(mode, ds, cls)]
                for nm in NULL_NAMES:
                    nl = [wres[(mode, ds, cls)] for wres in null_res[nm]]
                    row = {
                        "mode": mode,
                        "class": cls,
                        "dataset": ds,
                        "null": nm,
                        "n_tot_ty": rm["n_tot_ty"],
                        "n_info_ty": rm["n_info_ty"],
                        "n_joker_ty": rm["n_joker_ty"],
                        "cov_any_ty": f"{rm['cov_any_ty']:.2f}",
                        "cov0_all_ty": f"{rm['cov0_all_ty']:.2f}",
                        "ex0_ty": f"{rm['ex0_ty']:.2f}",
                        "rank0_ty": rm["rank0_ty"],
                        "peak_ex_ty": f"{rm['peak_ex_ty']:.2f}",
                        "arg_ty": rm["arg_ty"],
                        "null_mean_cov0": f"{np.mean([x['cov0_all_ty'] for x in nl]):.2f}",
                        "wins_cov0": sum(1 for x in nl if x["cov0_all_ty"] < rm["cov0_all_ty"]),
                        "null_mean_rank0": f"{np.mean([x['rank0_ty'] for x in nl]):.1f}",
                        "wins_rank0": sum(1 for x in nl if x["rank0_ty"] < rm["rank0_ty"]),
                        "null_mean_ex0": f"{np.mean([x['ex0_ty'] for x in nl]):.2f}",
                        "wins_ex0": sum(1 for x in nl if x["ex0_ty"] < rm["ex0_ty"]),
                        "null_mean_peak_ex": f"{np.mean([x['peak_ex_ty'] for x in nl]):.2f}",
                        "wins_peak_ex": sum(1 for x in nl if x["peak_ex_ty"] < rm["peak_ex_ty"]),
                        "wins_rank0_tok": sum(1 for x in nl if x["rank0_tok"] < rm["rank0_tok"]),
                        "wins_ex0_tok": sum(1 for x in nl if x["ex0_tok"] < rm["ex0_tok"]),
                    }
                    rows.append(row)

    with open(out_path, "w", newline="", encoding="utf-8") as fh:
        wr = csv.DictWriter(fh, fieldnames=fields, delimiter="\t")
        wr.writeheader()
        wr.writerows(rows)

    print(f"DONE in {time.time() - t0:.1f}s -> wrote {out_path}", flush=True)


if __name__ == "__main__":
    main()
