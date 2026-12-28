#!/usr/bin/env python3
"""
M146: Ring 4 (`R4`) Word-Start Inventory & Radial Outward Mapping (`R4 -> R3 / R2 / R1`) on Literal `f57v`.

Questions answered (from RemoteFox's hypothesis on `R4` word-starts):
  1. Inventory & repeat-count correlation: `R4` has 36 items (`l` 5x, `s` 4x, `d` 3x, `y` 3x,
     `o` 2x, `r` 2x, `x` 2x, plus `k, t, f, e, m, aiin, ar, as` 1x each and 4 Q3 words).
     Do `R4`'s repeat counts correlate with word-start frequencies (raw or `q`-stripped),
     word-end frequencies, or overall glyph frequencies in Currier B (`ZL`/`IT`), `f66r`,
     `f58r/v`, `Hand 4`, and Currier A?
  2. Complete physical radial map of EVERY `R4` word-start copy outward onto `R3`, `R2`, and `R1`
     (with fixed `0 deg` wrap on `R1:8` and `R4:7`), showing which real B words `c + rest` sit
     radially above each copy of `l, s, d, y, o, r, k, t, f, e, m`.
  3. Zero-parameter alignment test (`300x` full 360-deg circular rotation of `R4` + `60x` shuffled
     `R4` best-rotation + 100%-RT positive control `PLANT_R4_RADIAL`): does literal `f57v`'s `R4`
     (or ANY single fixed relative rotation of `R4` against `R3`/`R1`) align word-starts `c` on
     `R4` with their real continuations `rest` on `R3` or `R1` better than chance?
"""

from __future__ import annotations

import json
import math
import random
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

LAB = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
if str(LAB) not in sys.path:
    sys.path.insert(0, str(LAB))
import harness
import probes


def load_f57v() -> dict[int, list[tuple[int, float, str]]]:
    raw = json.loads((LAB / "data" / "f57v_wheel.json").read_text(encoding="utf-8"))
    out: dict[int, list[tuple[int, float, str]]] = {}
    for rk in ("1", "2", "3", "4"):
        arr = []
        for it in raw["rings"][rk]:
            s, e, mid = float(it["start"]), float(it["end"]), float(it["mid"])
            if abs(e - s) > 180.0:
                mid = ((s + e + 360.0) / 2.0) % 360.0
            arr.append((int(it["place"]), mid, str(it["text"])))
        out[int(rk)] = arr
    return out


def ang_dist(a: float, b: float) -> float:
    d = abs(a - b) % 360.0
    return min(d, 360.0 - d)


def clean_alpha(txt: str) -> str:
    if "@" in txt or txt in ("v", "vs", "vo"):
        return ""
    return re.sub(r"[^a-z]", "", txt)


def slices_of(s: str, min_l: int = 2, max_l: int = 4) -> set[str]:
    n = len(s)
    res = {s} if n >= 1 else set()
    for i in range(n):
        for j in range(i + min_l, min(n, i + max_l) + 1):
            res.add(s[i:j])
    return res


def pearson(xs: list[float], ys: list[float]) -> float:
    n = len(xs)
    if n < 2:
        return 0.0
    mx, my = sum(xs) / n, sum(ys) / n
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    dx = math.sqrt(sum((x - mx) ** 2 for x in xs))
    dy = math.sqrt(sum((y - my) ** 2 for y in ys))
    return num / max(1e-9, dx * dy)


def load_currier_a_words() -> list[str]:
    try:
        harness.attach_voynich_box()
        from box import sources
        lines = sources.load_lines(currier="A", reading="zl")
        return [w for ln in lines for w in ln.words]
    except Exception:
        return []


def prep_target_ring(target_ring: list[tuple[float, str]]) -> list[tuple[float, set[str], set[str]]]:
    out = []
    for ta, tt in target_ring:
        s2 = slices_of(tt, 2, 4)
        s3 = slices_of(tt, 3, 5)
        if len(tt) >= 2:
            s3.add(tt)
        out.append((ta, s2, s3))
    return out


def prep_corpus(word_counts: Counter[str], r4_c_set: set[str], strip_q: bool) -> tuple[dict[str, list[tuple[tuple[str, ...], tuple[str, ...], str, int]]], int]:
    by_c: dict[str, list[tuple[tuple[str, ...], tuple[str, ...], str, int]]] = defaultdict(list)
    tot = 0
    for w, cnt in word_counts.items():
        t = w[1:] if (strip_q and w.startswith("q") and len(w) > 2) else w
        if len(t) < 3 or t[0] not in r4_c_set:
            continue
        rest = t[1:]
        sub2 = tuple({rest[i:i + 2] for i in range(len(rest) - 1)})
        sub3 = tuple({rest[i:i + 3] for i in range(len(rest) - 2)}) if len(rest) >= 3 else ()
        by_c[t[0]].append((sub2, sub3, rest, cnt))
        tot += cnt
    return by_c, tot


def eval_r4_radial_fast(
    r4_signs: list[tuple[float, str]],
    target_prepped: list[tuple[float, set[str], set[str]]],
    corpus_by_c: dict[str, list[tuple[tuple[str, ...], tuple[str, ...], str, int]]],
    tot: int,
    shift_r4: float,
    win_deg: float,
    need_s2: bool = False,
) -> tuple[float, float]:
    by_c_s2: dict[str, set[str]] = defaultdict(set)
    by_c_s3: dict[str, set[str]] = defaultdict(set)
    for ang, c in r4_signs:
        a = (ang + shift_r4) % 360.0
        for ta, s2, s3 in target_prepped:
            d = abs(a - ta)
            if d > 180.0:
                d = 360.0 - d
            if d <= win_deg:
                if need_s2:
                    by_c_s2[c] |= s2
                by_c_s3[c] |= s3

    h2 = h3 = 0
    for c, items in corpus_by_c.items():
        s3 = by_c_s3.get(c)
        if s3:
            for _, sub3, rest, cnt in items:
                if rest in s3 or (sub3 and any(x in s3 for x in sub3)):
                    h3 += cnt
        if need_s2:
            s2 = by_c_s2.get(c)
            if s2:
                for sub2, _, _, cnt in items:
                    if any(x in s2 for x in sub2):
                        h2 += cnt
    return 100.0 * h2 / max(1, tot), 100.0 * h3 / max(1, tot)


def make_plant_r4_radial(
    r4_signs: list[tuple[float, str]],
    target_ring: list[tuple[float, str]],
    zl_wc: Counter[str],
    win_deg: float = 20.0,
    seed: int = 1460,
) -> Counter[str]:
    """
    100%-RT positive control: takes Currier B word frequencies and shifts 30% of eligible tokens
    to real B words whose continuation `rest` lies radially above their starting sign `c` on `R4`
    at `shift_r4 = 0 deg` (preserving reversible mapping of replaced tokens!).
    """
    rng = random.Random(seed)
    by_c_sub3: dict[str, set[str]] = defaultdict(set)
    for ang, c in r4_signs:
        for ta, tt in target_ring:
            if ang_dist(ang, ta) <= win_deg:
                by_c_sub3[c] |= slices_of(tt, 3, 5)
                if len(tt) >= 2:
                    by_c_sub3[c].add(tt)

    hit_by_c: dict[str, list[str]] = defaultdict(list)
    for w in zl_wc:
        if len(w) >= 3 and w[0] in by_c_sub3:
            rest = w[1:]
            s3 = by_c_sub3[w[0]]
            if rest in s3 or (len(rest) >= 3 and any(rest[i:i + 3] in s3 for i in range(len(rest) - 2))):
                hit_by_c[w[0]].append(w)

    out_wc: Counter[str] = Counter()
    for w, cnt in zl_wc.items():
        if len(w) >= 3 and w[0] in hit_by_c and hit_by_c[w[0]]:
            n_rep = int(round(cnt * 0.30))
            out_wc[w] += cnt - n_rep
            for _ in range(n_rep):
                out_wc[rng.choice(hit_by_c[w[0]])] += 1
        else:
            out_wc[w] += cnt
    assert sum(out_wc.values()) == sum(zl_wc.values()), "PLANT_R4_RADIAL token count mismatch"
    return out_wc


def main() -> None:
    print("=" * 108)
    print("M146: RING 4 (`R4`) WORD-START INVENTORY & RADIAL OUTWARD MAPPING (`R4 -> R3 / R2 / R1`) ON LITERAL `f57v`")
    print("=" * 108)

    rings = load_f57v()
    r1_clean = [(a, clean_alpha(t)) for _, a, t in rings[1] if clean_alpha(t)]
    r3_clean = [(a, clean_alpha(t)) for _, a, t in rings[3] if clean_alpha(t)]
    r4_all = [(pl, a, t, clean_alpha(t)) for pl, a, t in rings[4]]
    # Single-letter signs on R4 (the 25 single-char marks)
    r4_1char = [(a, cl) for _, a, _, cl in r4_all if len(cl) == 1]

    zl_fol = probes._as_folio_dict(harness.load_b("zl"))
    it_fol = probes._as_folio_dict(harness.load_b("it"))
    zl_ws = [w for ps in zl_fol.values() for p in ps for ln in p for w in ln]
    it_ws = [w for ps in it_fol.values() for p in ps for ln in p for w in ln]
    f66_ws = [w for fn, ps in zl_fol.items() if fn.startswith("f66") for p in ps for ln in p for w in ln]
    f58_ws = [w for fn, ps in zl_fol.items() if fn.startswith("f58") for p in ps for ln in p for w in ln]
    h4_ws = [w for fn, ps in zl_fol.items() if re.match(r"f(67|68|69|70|71|72|73)", fn) for p in ps for ln in p for w in ln]
    a_ws = load_currier_a_words()

    # PART 1: R4 sign counts vs word-start, q-stripped start, word-end, and all-char frequencies!
    r4_cnt = Counter(cl for _, cl in r4_1char)
    letters = sorted(set(r4_cnt.keys()) | {"q", "c", "a", "p", "i", "n"})

    def profile(ws: list[str], strip_q: bool = False) -> tuple[Counter[str], Counter[str], Counter[str]]:
        st, en, al = Counter(), Counter(), Counter()
        for w in ws:
            t = w[1:] if (strip_q and w.startswith("q") and len(w) > 1) else w
            if t:
                st[t[0]] += 1
                en[t[-1]] += 1
                for ch in t:
                    al[ch] += 1
        return st, en, al

    b_st, b_en, b_al = profile(zl_ws, False)
    bq_st, _, _ = profile(zl_ws, True)
    a_st, a_en, _ = profile(a_ws, False) if a_ws else (Counter(), Counter(), Counter())
    f66_st, _, _ = profile(f66_ws, False)
    h4_st, _, _ = profile(h4_ws, False)

    print("\n--- PART 1: `R4` SINGLE-SIGN COPY COUNTS vs MANUSCRIPT WORD-START / WORD-END FREQUENCIES ---")
    print(f"{'Sign':<5} {'R4#':>4} | {'B_st%':>6} {'B-q_st%':>7} {'B_end%':>6} {'B_all%':>6} | {'A_st%':>6} {'f66_st%':>7} {'H4_st%':>7}")
    print("-" * 74)
    for ch in sorted(letters, key=lambda x: (-r4_cnt[x], -b_st[x])):
        def pct(c: Counter, k: str) -> float:
            return 100.0 * c[k] / max(1, sum(c.values()))
        print(
            f"{ch:<5} {r4_cnt[ch]:4d} | {pct(b_st, ch):5.1f}% {pct(bq_st, ch):6.1f}% "
            f"{pct(b_en, ch):5.1f}% {pct(b_al, ch):5.1f}% | {pct(a_st, ch):5.1f}% "
            f"{pct(f66_st, ch):6.1f}% {pct(h4_st, ch):6.1f}%"
        )

    # Pearson r over ALL 18 letters (including missing ones with R4=0) AND over the 12 signs ON R4!
    r4_v = [float(r4_cnt[c]) for c in letters]
    r4_only = sorted(r4_cnt.keys())
    r4_vo = [float(r4_cnt[c]) for c in r4_only]
    print("\n  Pearson r (`R4` copy count vs frequencies — all 18 signs / 12 signs on R4):")
    for lbl, c_obj in [
        ("B word-START", b_st),
        ("B word-START (q-stripped)", bq_st),
        ("B word-END", b_en),
        ("B all chars", b_al),
        ("Currier A word-START", a_st),
        ("Currier A word-END", a_en),
        ("f66r word-START", f66_st),
        ("Hand 4 word-START", h4_st),
    ]:
        if not c_obj:
            continue
        r_all = pearson(r4_v, [float(c_obj[c]) for c in letters])
        r_on = pearson(r4_vo, [float(c_obj[c]) for c in r4_only])
        print(f"    {lbl:<27}: r_all18 = {r_all:+.3f}  |  r_onR4(12) = {r_on:+.3f}")

    # PART 2: Complete radial map outward from EVERY copy of `l, s, d, y, o, r, k, t, f, e, m` on `R4`!
    print("\n--- PART 2: RADIAL OUTWARD MAP FROM EACH `R4` WORD-START COPY (`+-15 deg` ON `R3`, `R2`, `R1`) ---")
    print(f"{'R4[pl]':<7} {'Deg':>5} {'Sign':<6} | {'R3 (+-15d)':<28} | {'R2 (nearest)':<12} | {'R1 (+-15d)':<32}")
    print("-" * 104)
    for pl, ang, raw_t, cl in sorted(r4_all, key=lambda x: x[1]):
        if len(cl) != 1:
            continue
        r3_n = [t for _, a, t in rings[3] if ang_dist(ang, a) <= 15.0]
        r2_n = min(rings[2], key=lambda x: ang_dist(ang, x[1]))[2]
        r1_n = [t for _, a, t in rings[1] if ang_dist(ang, a) <= 15.0]
        print(f"R4:{pl:<4d} {ang:5.1f} {cl:<6} | {' '.join(r3_n)[:28]:<28} | {r2_n:<12} | {' '.join(r1_n)[:32]:<32}")

    # PART 3: Zero-parameter radial alignment test (`R4` start `c` -> `R3`/`R1` continuation `rest`)
    # against 300x pure circular rotation of `R4` and 60x item-shuffled `R4` best-rotation!
    print("\n--- PART 3: `R4` START -> `R3`/`R1` CONTINUATION ALIGNMENT (`0 deg` vs `300x` ROTATION & `60x` SHUFFLED) ---")
    print(f"{'Corpus / Target':<26} {'Win':>4} | {'Lit3+%':>6} {'RotMu%':>6} {'z(Rot)':>7} {'p/300':>6} | {'Best%':>6} {'ShufB%':>6} {'pShuf':>6} | {'Lit2+%':>6}")
    print("-" * 106)

    zl_wc = Counter(zl_ws)
    it_wc = Counter(it_ws)
    f66_wc = Counter(f66_ws)
    f58_wc = Counter(f58_ws)
    h4_wc = Counter(h4_ws)
    a_wc = Counter(a_ws)
    r13_clean = r1_clean + r3_clean
    plant_wc = make_plant_r4_radial(r4_1char, r13_clean, zl_wc, win_deg=20.0, seed=1460)

    rng = random.Random(1461)
    tests = [
        ("PLANT_R4_RADIAL -> R1+R3", plant_wc, r13_clean, False, 20.0),
        ("REAL_B_ZL -> R3",          zl_wc,    r3_clean,  False, 20.0),
        ("REAL_B_ZL -> R1",          zl_wc,    r1_clean,  False, 20.0),
        ("REAL_B_ZL -> R1+R3",       zl_wc,    r13_clean, False, 20.0),
        ("REAL_B_ZL(-q) -> R1+R3",   zl_wc,    r13_clean, True,  20.0),
        ("REAL_B_IT -> R1+R3",       it_wc,    r13_clean, False, 20.0),
        ("REAL_B_IT(-q) -> R1+R3",   it_wc,    r13_clean, True,  20.0),
        ("f66r -> R1+R3",            f66_wc,   r13_clean, False, 20.0),
        ("f58r/v -> R1+R3",          f58_wc,   r13_clean, False, 20.0),
        ("Hand 4 -> R1+R3",          h4_wc,    r13_clean, False, 20.0),
    ]
    if a_wc:
        tests.append(("Currier A -> R1+R3", a_wc, r13_clean, False, 20.0))

    angs_r4 = [a for a, _ in r4_1char]
    signs_r4 = [c for _, c in r4_1char]
    r4_c_set = set(signs_r4)
    prep_cache: dict[int, list] = {}

    for lbl, wc, tring, sq, win in tests:
        tid = id(tring)
        if tid not in prep_cache:
            prep_cache[tid] = prep_target_ring(tring)
        tp = prep_cache[tid]
        cbc, tot_c = prep_corpus(wc, r4_c_set, strip_q=sq)
        l2, l3 = eval_r4_radial_fast(r4_1char, tp, cbc, tot_c, 0.0, win, need_s2=True)
        rot3 = [eval_r4_radial_fast(r4_1char, tp, cbc, tot_c, k * 1.2, win, need_s2=False)[1] for k in range(300)]
        mu = sum(rot3) / len(rot3)
        sd = math.sqrt(sum((x - mu) ** 2 for x in rot3) / max(1, len(rot3) - 1))
        zr = (l3 - mu) / max(1e-9, sd)
        pr = sum(1 for x in rot3 if x >= l3)
        best_r = max(rot3)

        sb = []
        for _ in range(60):
            sh_s = list(signs_r4)
            rng.shuffle(sh_s)
            sh_r4 = list(zip(angs_r4, sh_s))
            sb.append(max(eval_r4_radial_fast(sh_r4, tp, cbc, tot_c, k * 10.0, win, need_s2=False)[1] for k in range(36)))
        mu_sb = sum(sb) / len(sb)
        p_sb = sum(1 for x in sb if x >= best_r)
        print(
            f"{lbl:<26} {win:4.0f} | {l3:5.2f}% {mu:5.2f}% {zr:+7.2f} {pr:3d}/300 | "
            f"{best_r:5.2f}% {mu_sb:5.2f}% {p_sb:2d}/60 | {l2:5.2f}%",
            flush=True,
        )


if __name__ == "__main__":
    main()
