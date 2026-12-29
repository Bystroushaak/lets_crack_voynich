#!/usr/bin/env python3
"""
M113: Low-Rate Stego Channels (`<= 2 bits/word`, M93 Ceiling) & Subset-Carrier Ciphers
(Rest of Words = Filler/Padding) — Blind Deciphering Across `LAT`, `ITA`, `GER` on `ZL` + `IT`.

Addresses Branch 3 (the remaining untargeted class after M108-M112):
  Part A — Low-Rate Stego Channels Inside Free Morphological Choices (`16-symbol` streams, all phases):
    1. `STEGO_A4x4` : pairs of consecutive A-family members (`{aiin, ain, ar, al}^2 -> 0..15`,
                      2 bits per A-word; M110 showed ~2.0 bits inside A-family are unexplained
                      by stem/seam!). Tested at phase offsets `0` and `1`.
    2. `STEGO_Y4x4` : pairs of consecutive Y-family members (`{y, ey/eey, dy, edy/eedy}^2 -> 0..15`).
                      Tested at phase offsets `0` and `1`.
    3. `STEGO_KT16` : quadruples of consecutive `k/t` gallows (`{k, t}^4 -> 0..15`, 1 bit per
                      gallows word; M112 showed `k/t` has the only surviving `DIFF_W` wave!).
                      Tested at all 4 phase offsets `0, 1, 2, 3`.

  Part B — Subset-Carrier Ciphers (Only a Subset of Words Carries Plaintext; Rest = Filler):
    4. `SUB_GALLOWS`   : ONLY words containing a gallows `k/t/p/f` (~46% of B), 17 gallows classes.
    5. `SUB_NON_TOP30` : ONLY words outside the 30 most frequent filler words (~63% of B), `HEAD17`.
    6. `SUB_Q_ONLY`    : ONLY words starting with `q-`/`qo-` (~18% of B), 17 post-`q` stem classes.
    7. `SUB_MARGINS`   : ONLY line-initial (`w0`) and line-final (`w_{-1}`) anchor words (~22% of B).

Calibration gate:
  - Every single channel is calibrated FIRST on a 100%-RT planted 15th-century Latin stream of the
    EXACT same token count and paragraph/folio structure as Currier B, verifying that our blind
    SA + 2-opt solver recovers the key (16/16 or 17/17) and drops blind `EVEN` entropy from ~4.0
    down to true period Latin (~3.1-3.3 bits/letter).
"""

from __future__ import annotations

import importlib.util
import math
import random
import re
import sys
from collections import Counter
from pathlib import Path

LAB = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
RESULTS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(LAB))
import harness
import probes

_spec_109 = importlib.util.spec_from_file_location(
    "m109", RESULTS / "2026-12-26_lab_m109_digram_multilang/machine.py"
)
m109 = importlib.util.module_from_spec(_spec_109)
_spec_109.loader.exec_module(m109)

_spec_110 = importlib.util.spec_from_file_location(
    "m110", RESULTS / "2026-12-26_lab_m110_rings_and_families/machine.py"
)
m110 = importlib.util.module_from_spec(_spec_110)
_spec_110.loader.exec_module(m110)


# ---------------------------------------------------------------------------
# Generic Fast K-Symbol (K=16 or K=17) Blind Substitution Solver
# ---------------------------------------------------------------------------

def fast_ll_seqs(seqs: list[list[int]], perm: list[int], lm) -> float:
    lp1, lp2, lp3 = lm.lp1, lm.lp2, lm.lp3
    tot = 0.0
    for seq in seqs:
        n = len(seq)
        if n == 0:
            continue
        l0 = perm[seq[0]]
        tot += lp1[l0]
        if n >= 2:
            l1 = perm[seq[1]]
            tot += lp2[l0][l1]
            p2, p1 = l0, l1
            for i in range(2, n):
                li = perm[seq[i]]
                tot += lp3[p2][p1][li]
                p2, p1 = p1, li
    return tot


def solve_perm(seqs: list[list[int]], lm, K: int, restarts: int = 8, steps: int = 700, seed: int = 11300) -> tuple[list[int], float]:
    rng = random.Random(seed)
    # Frequency-matched smart start
    cf = Counter(c for seq in seqs for c in seq)
    c_ord = [i for i, _ in sorted(((i, cf[i]) for i in range(K)), key=lambda z: -z[1])]
    l_ord = sorted(range(K), key=lambda a: -lm.p1[a])
    f_perm = [0] * K
    for ci, li in zip(c_ord, l_ord):
        f_perm[ci] = li

    best_p, best_sc = list(f_perm), -1e18
    for r in range(restarts):
        perm = list(f_perm) if r == 0 else rng.sample(range(K), K)
        cur = fast_ll_seqs(seqs, perm, lm)
        for st in range(steps):
            temp = max(0.2, 25.0 * (1.0 - st / steps))
            i, j = rng.sample(range(K), 2)
            perm[i], perm[j] = perm[j], perm[i]
            sc = fast_ll_seqs(seqs, perm, lm)
            if sc >= cur or rng.random() < math.exp((sc - cur) / temp):
                cur = sc
            else:
                perm[i], perm[j] = perm[j], perm[i]
        for _ in range(3):
            imp = False
            for i in range(K):
                for j in range(i + 1, K):
                    perm[i], perm[j] = perm[j], perm[i]
                    sc = fast_ll_seqs(seqs, perm, lm)
                    if sc > cur + 1e-6:
                        cur, imp = sc, True
                    else:
                        perm[i], perm[j] = perm[j], perm[i]
            if not imp:
                break
        if cur > best_sc:
            best_sc, best_p = cur, list(perm)
    nt = sum(len(s) for s in seqs)
    return best_p, -best_sc / max(1, nt)


def rand_key_mean(seqs: list[list[int]], lm, K: int, n_draws: int = 20) -> float:
    rng = random.Random(11399)
    nt = sum(len(s) for s in seqs)
    vals = []
    for _ in range(n_draws):
        p = rng.sample(range(K), K)
        vals.append(-fast_ll_seqs(seqs, p, lm) / max(1, nt))
    return sum(vals) / len(vals)


# ---------------------------------------------------------------------------
# Stream Extractors for All 7 Channels (Per Paragraph, Clean Prose B)
# ---------------------------------------------------------------------------

def a_member4(w: str) -> int | None:
    if w.endswith(("aiin", "aiir")):
        return 0
    if w.endswith(("ain", "air")):
        return 1
    if w.endswith("ar"):
        return 2
    if w.endswith("al"):
        return 3
    return None


def y_member4(w: str) -> int | None:
    if w.endswith(("eedy", "edy")):
        return 3
    if w.endswith("dy"):
        return 2
    if w.endswith(("eey", "ey")):
        return 1
    if w.endswith("y"):
        return 0
    return None


def extract_stego_streams(folios: dict, kind: str, offset: int = 0) -> list[list[int]]:
    """Extract paragraph-level 16-symbol streams from low-rate stego bits."""
    seqs: list[list[int]] = []
    for fn in sorted(folios.keys()):
        for par in folios[fn]:
            ws = [w for ln in par for w in ln]
            if kind == "STEGO_A4x4":
                bits = [v for w in ws if (v := a_member4(w)) is not None]
                b = bits[offset:]
                s = [4 * b[i] + b[i + 1] for i in range(0, len(b) - 1, 2)]
            elif kind == "STEGO_Y4x4":
                bits = [v for w in ws if (v := y_member4(w)) is not None]
                b = bits[offset:]
                s = [4 * b[i] + b[i + 1] for i in range(0, len(b) - 1, 2)]
            elif kind == "STEGO_KT16":
                bits = [0 if g == "k" else 1 for w in ws for g in re.findall(r"(?<!c)[kt]", w)]
                b = bits[offset:]
                s = [8 * b[i] + 4 * b[i + 1] + 2 * b[i + 2] + b[i + 3] for i in range(0, len(b) - 3, 4)]
            else:
                raise ValueError(kind)
            if len(s) >= 3:
                seqs.append(s)
    return seqs


def gallows_cls17(w: str) -> int:
    """17 natural classes over gallows-bearing words."""
    # Combine gallows type (k/t/pf) x bench (none/ch/sh/cXh) x ending family (dy/y/A/o/oth)
    g = "k" if "k" in w else ("t" if "t" in w else "pf")
    b = "cX" if any(x in w for x in ("ckh", "cth", "cph", "cfh")) else ("ch" if "ch" in w else ("sh" if "sh" in w else "no"))
    e = "dy" if w.endswith("dy") else ("y" if w.endswith("y") else ("A" if a_member4(w) is not None or w.endswith("am") else "O"))
    if g == "pf":
        return 16 if e in ("dy", "y") else 15
    if b == "cX":
        return 14 if g == "k" else 13
    if b in ("ch", "sh"):
        return (12 if b == "sh" else (11 if e in ("dy", "y") else 10)) if g == "k" else (9 if b == "sh" else 8)
    # Bare k or t: split by (e x ee)
    ee = 1 if "ee" in w else 0
    if g == "k":
        if e == "dy": return 0 if ee else 1
        if e == "y": return 2 if ee else 3
        return 4 if e == "A" else 5
    else:
        return 6 if e in ("dy", "y") else 7


def q_stem17(w: str, top16_map: dict[str, int]) -> int:
    s = re.sub(r"^qo?", "", w)
    return top16_map.get(s, 16)


def extract_subset_streams(folios: dict, kind: str, top30: set[str], q16_map: dict[str, int]) -> list[list[int]]:
    seqs: list[list[int]] = []
    for fn in sorted(folios.keys()):
        for par in folios[fn]:
            s: list[int] = []
            for ln in par:
                n = len(ln)
                for i, w in enumerate(ln):
                    if kind == "SUB_GALLOWS":
                        if any(g in w for g in ("k", "t", "p", "f")):
                            s.append(gallows_cls17(w))
                    elif kind == "SUB_NON_TOP30":
                        if w not in top30:
                            s.append(m109.split_ht17(w)[0])
                    elif kind == "SUB_Q_ONLY":
                        if w.startswith("q"):
                            s.append(q_stem17(w, q16_map))
                    elif kind == "SUB_MARGINS":
                        if i == 0 or i == n - 1:
                            s.append(m109.split_ht17(w)[0])
                    else:
                        raise ValueError(kind)
            if len(s) >= 3:
                seqs.append(s)
    return seqs


def make_100rt_plant_seqs(template_seqs: list[list[int]], stream: list[int], K: int, seed: int) -> tuple[list[list[int]], list[int]]:
    """Build a 100%-RT encrypted copy matching the exact sequence lengths of `template_seqs`."""
    rng = random.Random(seed)
    perm = list(range(K))
    rng.shuffle(perm)
    inv_p = [0] * K
    for c, lt in enumerate(perm):
        inv_p[lt] = c
    ptr = 0
    out = []
    for s in template_seqs:
        n = len(s)
        lts = stream[ptr : ptr + n]
        ptr += n
        enc = [inv_p[lt] for lt in lts]
        assert [perm[c] for c in enc] == lts, "100% RT FAIL"
        out.append(enc)
    return out, perm


def main() -> None:
    print("=" * 126)
    print("M113: LOW-RATE STEGO CHANNELS (`<= 2 b/w`) & SUBSET-CARRIER CIPHERS (REST = FILLER) ACROSS `LAT`/`ITA`/`GER` (`ZL`+`IT`)")
    print("=" * 126)

    # Load 16-letter (for stego) and 17-letter (for subset) period LMs
    lms16, st16 = {}, {}
    lms17, st17 = {}, {}
    for lang in ("LAT", "ITA", "GER"):
        s16, _ = m110.load_lang_16(lang, 120000)
        lms16[lang], st16[lang] = m110.FastLM16(s16[:45000]), s16[45000:]
        s17 = m109.load_lang_stream(lang, 120000)
        lms17[lang], st17[lang] = m109.FastLM(s17[:45000]), s17[45000:]

    folios_by_rd = {rd: probes._as_folio_dict(harness.load_b(rd)) for rd in ("zl", "it")}

    # --- PART A: Low-Rate Stego Channels (16-symbol) ---
    print("\n--- PART A: Low-Rate Stego Channels Inside Free Choices (`STEGO_A4x4`, `STEGO_Y4x4`, `STEGO_KT16`, 16-letter) ---")
    stego_specs = (("STEGO_A4x4", (0, 1)), ("STEGO_Y4x4", (0, 1)), ("STEGO_KT16", (0, 1, 2, 3)))
    for kind, offsets in stego_specs:
        # 100%-RT Plant calibration at exact Currier B (ZL) stream length!
        f_zl = folios_by_rd["zl"]
        on, en = harness.odd_even_split(f_zl)
        tr_tpl = extract_stego_streams({f: f_zl[f] for f in on}, kind, 0)
        ev_tpl = extract_stego_streams({f: f_zl[f] for f in en}, kind, 0)
        n_tr = sum(len(s) for s in tr_tpl)
        n_ev = sum(len(s) for s in ev_tpl)
        pl_tr, true_p = make_100rt_plant_seqs(tr_tpl, st16["LAT"], 16, seed=11310)
        pl_ev, _ = make_100rt_plant_seqs(ev_tpl, st16["LAT"][n_tr + 500 :], 16, seed=11310)
        # Ensure pl_ev uses exact SAME true_p!
        inv_tp = [0] * 16
        for c, lt in enumerate(true_p):
            inv_tp[lt] = c
        ptr = n_tr + 500
        pl_ev = [[inv_tp[lt] for lt in st16["LAT"][ptr + i : ptr + i + len(s)]] for i, s in enumerate(ev_tpl)]
        # Fix exact sequential slicing for pl_ev
        pl_ev = []
        for s in ev_tpl:
            lts = st16["LAT"][ptr : ptr + len(s)]; ptr += len(s)
            enc = [inv_tp[lt] for lt in lts]
            assert [true_p[c] for c in enc] == lts
            pl_ev.append(enc)

        rp, trh = solve_perm(pl_tr, lms16["LAT"], 16, restarts=8, steps=800, seed=11320)
        evh = -fast_ll_seqs(pl_ev, rp, lms16["LAT"]) / max(1, n_ev)
        r_rnd = rand_key_mean(pl_ev, lms16["LAT"], 16)
        pm = sum(rp[i] == true_p[i] for i in range(16))
        print(f"\n  [{kind}] n_ODD={n_tr}, n_EVEN={n_ev} | PLANT LAT: match={pm:2d}/16, H_tr={trh:.3f}, H_ev={evh:.3f} vs rnd_key={r_rnd:.3f} (gain={evh-r_rnd:+.3f})")

        for rd in ("zl", "it"):
            fols = folios_by_rd[rd]
            on, en = harness.odd_even_split(fols)
            tr_f = {f: fols[f] for f in on}
            ev_f = {f: fols[f] for f in en}
            for lang in ("LAT", "ITA", "GER"):
                best_off, best_tr, best_ev, best_rnd, best_emp = 0, 99.0, 99.0, 99.0, 99.0
                for off in offsets:
                    tr_s = extract_stego_streams(tr_f, kind, off)
                    ev_s = extract_stego_streams(ev_f, kind, off)
                    rp, trh = solve_perm(tr_s, lms16[lang], 16, restarts=6, steps=650, seed=11330 + off)
                    evh = -fast_ll_seqs(ev_s, rp, lms16[lang]) / max(1, sum(len(x) for x in ev_s))
                    if trh < best_tr:
                        best_off, best_tr, best_ev = off, trh, evh
                        best_rnd = rand_key_mean(ev_s, lms16[lang], 16)
                        emp_lm = m110.FastLM16([c for x in tr_s for c in x])
                        best_emp = -fast_ll_seqs(ev_s, list(range(16)), emp_lm) / max(1, sum(len(x) for x in ev_s))
                print(
                    f"    {rd.upper()} {lang} (best ph={best_off}) | H_tr={best_tr:.3f} H_ev={best_ev:.3f} "
                    f"| vs rnd_key={best_rnd:.3f} ({best_ev-best_rnd:+.3f}) | vs emp_B={best_emp:.3f} ({best_ev-best_emp:+.3f})"
                )

    # --- PART B: Subset-Carrier Ciphers (17-symbol, Rest of Words = Filler) ---
    print("\n--- PART B: Subset-Carrier Ciphers (Only Selected Carrier Words Carry 17-Letter Plaintext; Rest = Filler) ---")
    for kind in ("SUB_GALLOWS", "SUB_NON_TOP30", "SUB_Q_ONLY", "SUB_MARGINS"):
        f_zl = folios_by_rd["zl"]
        on, en = harness.odd_even_split(f_zl)
        tr_f0 = {f: f_zl[f] for f in on}
        ev_f0 = {f: f_zl[f] for f in en}
        wc0 = Counter(w for ps in tr_f0.values() for par in ps for ln in par for w in ln)
        top30_0 = {w for w, _ in wc0.most_common(30)}
        qs0 = Counter(re.sub(r"^qo?", "", w) for ps in tr_f0.values() for par in ps for ln in par for w in ln if w.startswith("q"))
        q16_0 = {s: i for i, (s, _) in enumerate(qs0.most_common(16))}

        tr_tpl = extract_subset_streams(tr_f0, kind, top30_0, q16_0)
        ev_tpl = extract_subset_streams(ev_f0, kind, top30_0, q16_0)
        n_tr = sum(len(s) for s in tr_tpl)
        n_ev = sum(len(s) for s in ev_tpl)
        pl_tr, true_p = make_100rt_plant_seqs(tr_tpl, st17["LAT"], 17, seed=11350)
        inv_tp = [0] * 17
        for c, lt in enumerate(true_p):
            inv_tp[lt] = c
        ptr = n_tr + 500
        pl_ev = []
        for s in ev_tpl:
            lts = st17["LAT"][ptr : ptr + len(s)]; ptr += len(s)
            enc = [inv_tp[lt] for lt in lts]
            assert [true_p[c] for c in enc] == lts
            pl_ev.append(enc)

        rp, trh = solve_perm(pl_tr, lms17["LAT"], 17, restarts=8, steps=800, seed=11360)
        evh = -fast_ll_seqs(pl_ev, rp, lms17["LAT"]) / max(1, n_ev)
        r_rnd = rand_key_mean(pl_ev, lms17["LAT"], 17)
        pm = sum(rp[i] == true_p[i] for i in range(17))
        print(f"\n  [{kind:13s}] n_ODD={n_tr:4d}, n_EVEN={n_ev:4d} | PLANT LAT: match={pm:2d}/17, H_tr={trh:.3f}, H_ev={evh:.3f} vs rnd_key={r_rnd:.3f} (gain={evh-r_rnd:+.3f})")

        for rd in ("zl", "it"):
            fols = folios_by_rd[rd]
            on, en = harness.odd_even_split(fols)
            tr_f = {f: fols[f] for f in on}
            ev_f = {f: fols[f] for f in en}
            wc = Counter(w for ps in tr_f.values() for par in ps for ln in par for w in ln)
            top30 = {w for w, _ in wc.most_common(30)}
            qs = Counter(re.sub(r"^qo?", "", w) for ps in tr_f.values() for par in ps for ln in par for w in ln if w.startswith("q"))
            q16 = {s: i for i, (s, _) in enumerate(qs.most_common(16))}
            tr_s = extract_subset_streams(tr_f, kind, top30, q16)
            ev_s = extract_subset_streams(ev_f, kind, top30, q16)
            emp_lm = m109.FastLM([c for x in tr_s for c in x])
            emp_h = -fast_ll_seqs(ev_s, list(range(17)), emp_lm) / max(1, sum(len(x) for x in ev_s))
            for lang in ("LAT", "ITA", "GER"):
                rp, trh = solve_perm(tr_s, lms17[lang], 17, restarts=6, steps=650, seed=11370)
                evh = -fast_ll_seqs(ev_s, rp, lms17[lang]) / max(1, sum(len(x) for x in ev_s))
                r_rnd = rand_key_mean(ev_s, lms17[lang], 17)
                print(
                    f"    {rd.upper()} {lang} | H_tr={trh:.3f} H_ev={evh:.3f} "
                    f"| vs rnd_key={r_rnd:.3f} ({evh-r_rnd:+.3f}) | vs emp_B={emp_h:.3f} ({evh-emp_h:+.3f})"
                )


if __name__ == "__main__":
    main()
