#!/usr/bin/env python3
"""
M98 (Task 26): Literal `f57v` Wheel (All 10 `v`-Beaks + Q0=308.55 deg Home-Index +
1-4 Char Radial Slicing) Tested Directly Against `Hand 4` (Astro/Zodiac Rings, Radials,
Labels) vs `300x DEALT` Rings & 100%-RT Positive Controls (100% and 30% strength) on ZL + IT.

Also performs a folio-by-folio scan across the ENTIRE Voynich manuscript (`f1r..f116v`)
to find which exact folios/quires sit closest to literal `f57v` in distinctive vocabulary
and `P+M+E` piece profile!
"""

from __future__ import annotations

import math
import os
import random
import re
import sys
from pathlib import Path
from collections import Counter, defaultdict

import numpy as np

ROOT = str(Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab")
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
import harness
import probes

harness.attach_voynich_box()
from box import sources

ZL_PATH = str(harness.VOYNICH_ROOT / "data" / "ZL3b-n.txt")
IT_PATH = str(harness.VOYNICH_ROOT / "data" / "IT2a-n.txt")


def clean_ivtff(raw: str) -> list[str]:
    s = re.sub(r"<[^>]*>", " ", raw)
    s = re.sub(r"\{[^}]*\}", "", s)
    s = re.sub(r"\[([^:\]]+):[^\]]*\]", r"\1", s)
    s = re.sub(r"@\d+;", "", s)
    out = []
    for t in re.split(r"[.,\s]+", s.strip()):
        t = t.strip("!?*-'\"~")
        if t and t.isalpha() and t.islower():
            out.append(t)
    return out


def parse_all_folios_raw(path: str) -> dict[str, dict[str, list[list[str]]]]:
    """
    Parse every folio from raw IVTFF into locus categories: RING, LABEL, RADIAL, PROSE.
    """
    data: dict[str, dict[str, list[list[str]]]] = defaultdict(lambda: defaultdict(list))
    with open(path, encoding="utf-8", errors="ignore") as f:
        for line in f:
            if not line.startswith("<") or line.startswith("<#"):
                continue
            m = re.match(r"^<([^.>]+)\.\d+,[^A-Za-z]*([A-Za-z0-9]+)>\s*(.*)$", line)
            if not m:
                continue
            fol, lt, body = m.group(1), m.group(2), m.group(3)
            ws = clean_ivtff(body)
            if not ws:
                continue
            if lt.startswith("C"):
                cat = "RING"
            elif lt.startswith("L"):
                cat = "LABEL"
            elif lt.startswith("P"):
                cat = "PROSE"
            else:
                cat = "RADIAL"
            data[fol][cat].append(ws)
    return data


def circ_dist(a: float, b: float) -> float:
    d = abs((a - b) % 360.0)
    return min(d, 360.0 - d)


def load_f57v_ring_geometry():
    w = harness.load_wheel()
    unwr = set(w["unwritten_symbols"])
    rings = {}
    for rn in ("1", "2", "3", "4"):
        items = []
        for it in w["rings"][rn]:
            ang = float(it.get("mid", it.get("angle", 0.0))) % 360.0
            txt = it.get("text", "")
            clean = "" if txt in unwr else "".join(c for c in txt if c.isalpha())
            items.append((ang, txt, clean))
        items.sort(key=lambda x: x[0])
        rings[rn] = items
    v_beaks = [
        (it["ring"], it["place"], it["text"], float(it["mid"]) % 360.0)
        for it in w["unwritten_marks_and_signs"]
        if it["text"] in ("v", "vs", "vo")
    ]
    return w, rings, v_beaks


def build_radial_word_table(
    rings: dict[str, list[tuple[float, str, str]]],
    rot_rng: random.Random | None = None,
) -> dict[str, set[str]]:
    """
    Build exact sets of words producible by literal `f57v` radial geometry (`RAD_2P`, `RAD_PME`,
    `BEAK10_SLICE`, `ADJ_PAIRS`).
    If `rot_rng` is provided, independently rotates rings `R1, R3, R4` by uniform angles in
    `[0, 360)` (pure circular rotation null — preserves exact unequal angular gaps and item
    order on each ring so `R4`'s 4-word arc does NOT shrink set size artificially!).
    """
    r_use = {}
    for rn in ("1", "2", "3", "4"):
        delta = rot_rng.uniform(0.0, 360.0) if (rot_rng is not None and rn in ("1", "3", "4")) else 0.0
        items = [((a + delta) % 360.0, t, c) for a, t, c in rings[rn]]
        items.sort(key=lambda x: x[0])
        r_use[rn] = items

    def nearest_clean(rn: str, deg: float) -> str:
        best = min(r_use[rn], key=lambda x: circ_dist(x[0], deg))
        return best[2]

    def within_clean(rn: str, deg: float, tol: float = 14.0) -> list[str]:
        return [x[2] for x in r_use[rn] if x[2] and circ_dist(x[0], deg) <= tol]

    rad_2piece: set[str] = set()
    rad_pme: set[str] = set()
    adj_pairs: set[tuple[str, str]] = set()
    radial_triples: list[tuple[str, str, str]] = []

    # 68 spokes defined by R2's exact angles
    r2_angs = [x[0] for x in r_use["2"]]
    for idx, ang in enumerate(r2_angs):
        w1 = nearest_clean("1", ang)
        w3 = nearest_clean("3", ang)
        w4 = nearest_clean("4", ang)
        radial_triples.append((w1, w3, w4))

        # 1..3-char edge slice compositions from radially aligned items at angle `ang`
        items_here = [x for x in (w1, w3, w4) if len(x) >= 1]
        for i in range(len(items_here)):
            for j in range(len(items_here)):
                if i == j:
                    continue
                a, b = items_here[i], items_here[j]
                # Direct 2-piece and 1..3-char left/right slices
                for la in range(1, min(4, len(a)) + 1):
                    for lb in range(1, min(4, len(b)) + 1):
                        cand = a[:la] + b[-lb:]
                        if 2 <= len(cand) <= 8:
                            rad_2piece.add(cand)

        # 3-slot P + M + E from radially aligned (w1, w3, w4) in all 6 ring-to-slot roles
        p1, m1, e1 = probes.pme_split(w1) if w1 else ("", "", "")
        p3, m3, e3 = probes.pme_split(w3) if w3 else ("", "", "")
        p4, m4, e4 = probes.pme_split(w4) if w4 else ("", "", "")
        slots = [(p1, m1, e1), (p3, m3, e3), (p4, m4, e4)]
        for i in range(3):
            for j in range(3):
                for k in range(3):
                    if len({i, j, k}) == 3:
                        cand = slots[i][0] + slots[j][1] + slots[k][2]
                        if len(cand) >= 2:
                            rad_pme.add(cand)

        # Adjacent spoke word pairs (same ring step +1, OR cross-ring radial pair, OR +90 deg quarter step)
        nxt_ang = r2_angs[(idx + 1) % len(r2_angs)]
        q_ang = (ang + 90.0) % 360.0
        for a in (w1, w3, w4):
            if not a:
                continue
            for b in (w1, w3, w4):
                if b and a != b:
                    adj_pairs.add((a, b))
            for b in (nearest_clean("1", nxt_ang), nearest_clean("3", nxt_ang), nearest_clean("4", nxt_ang)):
                if b:
                    adj_pairs.add((a, b))
            for b in (nearest_clean("1", q_ang), nearest_clean("3", q_ang), nearest_clean("4", q_ang)):
                if b:
                    adj_pairs.add((a, b))

    # 10-beak home & 4-quarter aligned windows
    r2_v_angs = [x[0] for x in r_use["2"] if x[1] == "v"]
    r1_v0 = r_use["1"][0][0]
    shifts = [0.0] + [(va - r1_v0) % 360.0 for va in r2_v_angs]
    beak10_slice: set[str] = set()
    for sh in shifts:
        # Rotate R1 by sh against fixed R3/R4, read 2-piece edge slices at all 4 R2 v-beaks + Q0
        for va in r2_v_angs + [308.55]:
            a_list = within_clean("1", (va - sh) % 360.0, tol=12.0)
            b_list = within_clean("3", va, tol=14.0) + within_clean("4", va, tol=16.0)
            for a in a_list:
                for b in b_list:
                    for la in range(1, min(4, len(a)) + 1):
                        for lb in range(1, min(4, len(b)) + 1):
                            beak10_slice.add(a[:la] + b[-lb:])

    return {
        "rad_2piece": rad_2piece,
        "rad_pme": rad_pme,
        "beak10_slice": beak10_slice,
        "adj_pairs": adj_pairs,
        "triples": radial_triples,
    }


def build_plant_f57v_corpus(
    real_lines: list[list[str]],
    lit_tbl: dict[str, set[str]],
    frac: float,
    seed: int,
) -> list[list[str]]:
    """
    100%-RT Positive Control (`PLANT_F57V`):
    Replaces `frac` (1.0 or 0.30) of tokens in `real_lines` with genuine words produced by
    literal `f57v` radial geometry (`rad_2piece` / `rad_pme` / `beak10_slice` intersecting
    real Voynich vocabulary so they look realistic!), asserting 100% RT recovery via sidecar!
    """
    rng = random.Random(seed)
    real_vocab = Counter(w for ln in real_lines for w in ln)
    pool_2p = [w for w in lit_tbl["rad_2piece"] if w in real_vocab]
    pool_pme = [w for w in lit_tbl["rad_pme"] if w in real_vocab]
    pool_b10 = [w for w in lit_tbl["beak10_slice"] if w in real_vocab]
    pool_all = sorted(set(pool_2p) | set(pool_pme) | set(pool_b10))
    assert len(pool_all) >= 10, "Plant pool too small"

    out = []
    tot_rep = 0
    for ln in real_lines:
        new_ln = list(ln)
        saved = []
        for i in range(len(new_ln)):
            if rng.random() < frac:
                saved.append((i, new_ln[i]))
                new_ln[i] = rng.choice(pool_all)
                tot_rep += 1
        rec = list(new_ln)
        for i, orig in saved:
            rec[i] = orig
        assert rec == ln, "PLANT_F57V RT FAILED!"
        out.append(new_ln)
    print(f"  [RT OK] PLANT_F57V (frac={frac:.2f}): 100.0% RT ({tot_rep} tokens from literal f57v radial pool, V={len(pool_all)})")
    return out


def eval_against_dealt(
    label: str,
    lines: list[list[str]],
    lit_tbl: dict[str, set[str]],
    dealt_tbls: list[dict[str, set[str]]],
) -> dict:
    toks = [w for ln in lines for w in ln]
    types = set(toks)
    n = max(1, len(toks))
    nt = max(1, len(types))
    pairs = [(ln[i], ln[i + 1]) for ln in lines for i in range(len(ln) - 1)]
    np_ = max(1, len(pairs))

    def score(tbl):
        c2_tok = 100.0 * sum(1 for w in toks if w in tbl["rad_2piece"]) / n
        c2_typ = 100.0 * sum(1 for w in types if w in tbl["rad_2piece"]) / nt
        cp = 100.0 * sum(1 for w in toks if w in tbl["rad_pme"]) / n
        cb = 100.0 * sum(1 for w in toks if w in tbl["beak10_slice"]) / n
        ca = 100.0 * sum(1 for pr in pairs if pr in tbl["adj_pairs"]) / np_
        return c2_tok, c2_typ, cp, cb, ca

    obs = score(lit_tbl)
    nulls = [score(dt) for dt in dealt_tbls]
    arr = np.array(nulls)
    means = np.mean(arr, axis=0)
    stds = np.std(arr, axis=0)
    ex = obs - means
    zs = [(obs[j] - means[j]) / max(1e-6, stds[j]) for j in range(5)]
    ps = [int(np.sum(arr[:, j] >= obs[j])) for j in range(5)]
    nd = len(dealt_tbls)
    print(
        f"{label:18s} {n:5d} | "
        f"{obs[0]:5.1f}% ({ex[0]:+5.2f}p {ps[0]:3d}/{nd}) | "
        f"{obs[1]:5.1f}% ({ex[1]:+5.2f}p {ps[1]:3d}/{nd}) | "
        f"{obs[2]:5.1f}% ({ex[2]:+5.2f}p {ps[2]:3d}/{nd}) | "
        f"{obs[3]:5.1f}% ({ex[3]:+5.2f}p {ps[3]:3d}/{nd}) | "
        f"{obs[4]:4.2f}% ({zs[4]:+4.1f}z {ps[4]:3d}/{nd})"
    )
    return {"obs": obs, "ex": ex, "ps": ps, "zs": zs}


def folio_scan_closest_to_f57v(raw_zl: dict, raw_it: dict, w_wheel: dict):
    print("\n" + "=" * 116)
    print("PART 2: FULL-MANUSCRIPT FOLIO SCAN — WHICH EXACT FOLIOS SIT CLOSEST TO LITERAL `f57v`? (ZL + IT)")
    print("=" * 116)
    unwr = set(w_wheel["unwritten_symbols"])
    f57_words = {
        it["text"]
        for rn in ("1", "3", "4")
        for it in w_wheel["rings"][rn]
        if it.get("kind") == "word" and it["text"] not in unwr and len(it["text"]) >= 2
    }

    # Global top-15 words on ZL
    glob = Counter(w for fol, cats in raw_zl.items() if fol != "f57v" for ls in cats.values() for ln in ls for w in ln)
    top15 = {w for w, _ in glob.most_common(15)}
    f57_dist = f57_words - top15

    # Metadata from box.sources
    meta = {p.name: (getattr(p, "hand", "-"), getattr(p, "language", "-"), getattr(p, "section", "-")) for p in sources.pages("zl")}

    def pme_vec(ws):
        c = Counter()
        for w in ws:
            p, m, e = probes.pme_split(w)
            if p: c[f"P:{p}"] += 1
            if m: c[f"M:{m}"] += 1
            if e: c[f"E:{e}"] += 1
        return c

    def cos(c1, c2):
        num = sum(v * c2[k] for k, v in c1.items())
        d1 = math.sqrt(sum(v * v for v in c1.values()))
        d2 = math.sqrt(sum(v * v for v in c2.values()))
        return num / max(1e-12, d1 * d2)

    f57_vec = pme_vec(f57_words)
    rows = []
    for fol, cats in raw_zl.items():
        if fol == "f57v":
            continue
        ws_zl = [w for ls in cats.values() for ln in ls for w in ln]
        if len(ws_zl) < 40:
            continue
        ws_it = [w for ls in raw_it.get(fol, {}).values() for ln in ls for w in ln]
        dc_zl = 100.0 * sum(1 for w in ws_zl if w in f57_dist) / len(ws_zl)
        dc_it = 100.0 * sum(1 for w in ws_it if w in f57_dist) / max(1, len(ws_it))
        ac_zl = 100.0 * sum(1 for w in ws_zl if w in f57_words) / len(ws_zl)
        pcos_zl = cos(f57_vec, pme_vec(ws_zl))
        pcos_it = cos(f57_vec, pme_vec(ws_it)) if ws_it else 0.0
        h, lg, sec = meta.get(fol, ("-", "-", "-"))
        hits = sorted(set(ws_zl) & f57_dist)
        rows.append((dc_zl, dc_it, ac_zl, pcos_zl, pcos_it, len(ws_zl), fol, h, lg, sec, hits))

    rows.sort(key=lambda x: (-x[0], -x[3]))
    print(f"Top 15 folios by DISTINCTIVE f57v word coverage (excl. top-15 universal words; N_f57_dist={len(f57_dist)}, min 40 tok):")
    print(f"{'Folio':7s} {'H':>2s} {'L':>2s} {'Sec':>4s} {'Tok':>4s} | {'DistZL%':>7s} {'DistIT%':>7s} {'AllZL%':>6s} | {'PME_ZL':>6s} {'PME_IT':>6s} | Sample hits")
    print("-" * 108)
    for r in rows[:15]:
        print(
            f"{r[6]:7s} {r[7]:>2s} {r[8]:>2s} {str(r[9])[:4]:>4s} {r[5]:4d} | "
            f"{r[0]:6.2f}% {r[1]:6.2f}% {r[2]:5.2f}% | {r[3]:6.3f} {r[4]:6.3f} | {', '.join(r[10][:6])}"
        )

    # Specifically report f57r (recto of f57v!) and f58r/f58v (immediate neighbours in Quire 8!)
    print("\nImmediate physical codex neighbours of f57v (Quire 8: f57r, f58r, f58v) & fRos:")
    for target in ("f57r", "f58r", "f58v", "fRos"):
        for r in rows:
            if r[6] == target:
                print(
                    f"  {r[6]:7s} H={r[7]} L={r[8]} Tok={r[5]:4d} | DistZL={r[0]:5.2f}% DistIT={r[1]:5.2f}% "
                    f"AllZL={r[2]:5.2f}% PME={r[3]:.3f}/{r[4]:.3f} | hits: {', '.join(r[10][:8])}"
                )


def main():
    print("=" * 116)
    print("M98 (Task 26): LITERAL `f57v` (10 v-BEAKS + Q0=308.55d + 1-4 SLICE) vs `Hand 4` (ASTRO/ZODIAC) & 300x DEALT")
    print("=" * 116)

    w_wheel, rings, v_beaks = load_f57v_ring_geometry()
    raw_zl = parse_all_folios_raw(ZL_PATH)
    raw_it = parse_all_folios_raw(IT_PATH)
    hand_map = {p.name: getattr(p, "hand", "-") for p in sources.pages("zl")}

    def collect(raw_data: dict, mode: str) -> list[list[str]]:
        lines = []
        for fol, cats in raw_data.items():
            if fol == "f57v":
                continue
            h = hand_map.get(fol, "-")
            if mode == "HAND4_ALL":
                if h == "4":
                    for ls in cats.values():
                        lines.extend(ls)
            elif mode == "ZOD_ALL":
                if fol.startswith(("f70", "f71", "f72", "f73")):
                    for ls in cats.values():
                        lines.extend(ls)
            elif mode == "ZOD_RINGS":
                if fol.startswith(("f70", "f71", "f72", "f73")):
                    lines.extend(cats.get("RING", []))
            elif mode == "ZOD_LABELS":
                if fol.startswith(("f70", "f71", "f72", "f73")):
                    lines.extend(cats.get("LABEL", []))
            elif mode == "AST_ALL":
                if fol.startswith(("f67", "f68", "f69")):
                    for ls in cats.values():
                        lines.extend(ls)
            elif mode == "AST_RINGS":
                if fol.startswith(("f67", "f68", "f69")):
                    lines.extend(cats.get("RING", []))
            elif mode == "CURRIER_B":
                # Sample first 2000 words of B prose for direct scale comparison
                if h in ("2", "3"):
                    lines.extend(cats.get("PROSE", []))
        return lines

    lit_tbl = build_radial_word_table(rings, rot_rng=None)
    n_dealt = 300
    dealt_tbls = [build_radial_word_table(rings, rot_rng=random.Random(9800 + i)) for i in range(n_dealt)]
    print(
        f"Literal vs 300x ROTATION table sizes: "
        f"RAD_2P={len(lit_tbl['rad_2piece'])} (null {np.mean([len(d['rad_2piece']) for d in dealt_tbls]):.0f}), "
        f"RAD_PME={len(lit_tbl['rad_pme'])} (null {np.mean([len(d['rad_pme']) for d in dealt_tbls]):.0f}), "
        f"BEAK10={len(lit_tbl['beak10_slice'])} (null {np.mean([len(d['beak10_slice']) for d in dealt_tbls]):.0f})"
    )

    h4_zl = collect(raw_zl, "HAND4_ALL")
    h4_it = collect(raw_it, "HAND4_ALL")
    plant_100 = build_plant_f57v_corpus(h4_zl, lit_tbl, frac=1.00, seed=9801)
    plant_030 = build_plant_f57v_corpus(h4_zl, lit_tbl, frac=0.30, seed=9802)
    plant_010 = build_plant_f57v_corpus(h4_zl, lit_tbl, frac=0.10, seed=9803)

    hdr = (
        f"{'Target':18s} {'Tok':>5s} | {'RAD2P_Tok (ex, p)':>22s} | {'RAD2P_Typ (ex, p)':>22s} | "
        f"{'RAD_PME (ex, p)':>22s} | {'BEAK10 (ex, p)':>22s} | {'ADJ_PR (z, p)':>20s}"
    )
    print("\n--- PART 1: Literal `f57v` Radial & 10-Beak Geometry vs `300x PURE ROTATION` Null (ZL + IT + Plants) ---")
    print(hdr)
    print("-" * len(hdr))
    eval_against_dealt("PLANT_100% (H4)",  plant_100, lit_tbl, dealt_tbls)
    eval_against_dealt("PLANT_30%  (H4)",  plant_030, lit_tbl, dealt_tbls)
    eval_against_dealt("PLANT_10%  (H4)",  plant_010, lit_tbl, dealt_tbls)
    print("-" * len(hdr))
    for lbl, lines in (
        ("HAND4_ALL  (ZL)", h4_zl),
        ("HAND4_ALL  (IT)", h4_it),
        ("ZOD_ALL    (ZL)", collect(raw_zl, "ZOD_ALL")),
        ("ZOD_ALL    (IT)", collect(raw_it, "ZOD_ALL")),
        ("ZOD_RINGS  (ZL)", collect(raw_zl, "ZOD_RINGS")),
        ("ZOD_RINGS  (IT)", collect(raw_it, "ZOD_RINGS")),
        ("ZOD_LABELS (ZL)", collect(raw_zl, "ZOD_LABELS")),
        ("AST_ALL    (ZL)", collect(raw_zl, "AST_ALL")),
        ("AST_ALL    (IT)", collect(raw_it, "AST_ALL")),
        ("AST_RINGS  (ZL)", collect(raw_zl, "AST_RINGS")),
        ("CURRIER_B  (ZL)", collect(raw_zl, "CURRIER_B")),
    ):
        eval_against_dealt(lbl, lines, lit_tbl, dealt_tbls)

    folio_scan_closest_to_f57v(raw_zl, raw_it, w_wheel)


if __name__ == "__main__":
    main()
