#!/usr/bin/env python3
"""
M110: Within-Line Family Choice (`fable` `margin_form` follow-up) & Blind Deciphering Over
RemoteFox's Canonical Reduced Alphabet (`remotefox_abeceda.md`) Under `probes.score`.

Part 1 — Within-Line Family Packaging Audit (`A`, `Y`, `O` families on `ZL` & `IT`):
  Directly tests `fable_astrolab`'s hypothesis from `margin_form`: inside the line (`MID`,
  excluding margins and `FIRST_LINE`), is the choice of member within:
    - Family `A` (`aiin, ain, air, ar, al, am`),
    - Family `Y` (`y, ey, eey, dy, edy, eedy`),
    - Family `O` (`o, ol, or, os, om`)
  driven by the surrounding context (same-word stem, previous word `w_{t-1}`, NEXT word's
  prefix `P_{t+1}` / seam forward, and line position `W0/MID/END`)?
  Quantifies exact blind `ODD -> EVEN` bits/word carried inside each family vs explained by
  stem + seam + position.

Part 2 — Blind Character-Level Deciphering on RemoteFox's Canonical Reduced Alphabet:
  Rewrites every Currier B word into `remotefox_abeceda.md`'s reduced 16-sign alphabet
  (`g->m, j->d, b->in, u->an`, whole `A`-family -> single sign `A`, `ckh/cth/cph/cfh -> k/t/p/f`
  or `eGe`, `ch -> C`, `sh -> S`, `e+ -> e`), optionally stripping seam `q-`, and tests:
    - `RF_CHAR_DIRECT` (1 reduced sign = 1 letter, static 16-sign key, `LAT` / `ITA` / `GER`)
    - `RF_CHAR_WHEEL`  (1 reduced sign = 1 letter + word-stepped rotating wheel within line,
                        2-phase warm-start solver on `i=0` + independent `sh` on `i=1`)
  Calibrated first on 100%-RT planted B-length Latin ciphertexts (verifying key recovery & bit drop).

Part 3 — Unsupervised 17-Class Clustering of Reduced Bodies (`Reduced_noP`, `ODD -> EVEN`):
  After merging `A`-family, `e+` runs, and stripping seam prefix `P`, tests whether an
  unsupervised exchange algorithm on `ODD` discovers a 17-class Markov structure over the
  reduced bodies that beats the empirical unigram / seam baseline on blind `EVEN` (calibrated
  first on a 100%-RT Latin plant at the EXACT reduced-body density of Currier B!).
"""

from __future__ import annotations

import math
import os
import random
import re
import sys
from collections import Counter, defaultdict

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "2026-12-24_astrolab_lab"))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
import harness
import probes

LANG_FILES = {
    "LAT": ("latin_herbarium_egerton747.txt", "latin_trotula.txt", "latin_viterbo_de_balneis.txt"),
    "ITA": (
        "italianmed_aldobrandino_libro_cura_malattie.txt",
        "italianmed_crescenzi_libro_sesto_orti_erbe_volgarizzamento.txt",
        "italianmed_bagni_di_pozzuoli_trattato_napoletano_sec15.txt",
    ),
    "GER": (
        "mhg_bartholomaus_m1.txt",
        "enhg_naturlehre_mainau_mainauer_deutschherr.txt",
        "mhg_das_buch_von_guter_speise.txt",
    ),
}
FOLD17_LETTERS = "abcdefgilmnoprstu"


def load_lang_16(lang: str, n_chars: int = 120000) -> tuple[list[int], str]:
    """Load 16-letter folded period language stream (merging rarest letter 'f' into 'p' -> 0..15)."""
    fmap = dict(probes.FOLD17_MAP)
    # Remap 17 -> 16 by merging rarest Latin/Italian/German 'f'(5) -> 'p'(12), then compacting 0..15
    raw_idx = []
    for name in LANG_FILES[lang]:
        txt = (probes.PERIOD_DIR / name).read_text(encoding="utf-8", errors="ignore").lower()
        for ch in txt:
            v = fmap.get(ch)
            if v is not None:
                if v == 5:
                    v = 12  # merge f -> p
                if v > 5:
                    v -= 1
                raw_idx.append(v)
                if len(raw_idx) >= n_chars:
                    return raw_idx, "abcdegilmnoprstu"
    return raw_idx, "abcdegilmnoprstu"


class FastLM16:
    def __init__(self, stream: list[int]) -> None:
        K = 16
        c1 = [0] * K
        c2 = [[0] * K for _ in range(K)]
        t2 = [0] * K
        c3 = [[[0] * K for _ in range(K)] for _ in range(K)]
        t3 = [[0] * K for _ in range(K)]
        tot = len(stream)
        for i, ch in enumerate(stream):
            c1[ch] += 1
            if i >= 1:
                p1 = stream[i - 1]
                c2[p1][ch] += 1
                t2[p1] += 1
            if i >= 2:
                p2, p1 = stream[i - 2], stream[i - 1]
                c3[p2][p1][ch] += 1
                t3[p2][p1] += 1
        self.p1 = [(c1[a] + 0.5) / (tot + 0.5 * K) for a in range(K)]
        self.lp1 = [math.log2(p) for p in self.p1]
        self.p2 = [[(c2[a][b] + 2.0 * self.p1[b]) / (t2[a] + 2.0) for b in range(K)] for a in range(K)]
        self.lp2 = [[math.log2(p) for p in row] for row in self.p2]
        self.p3 = [
            [[(c3[a][b][c] + 4.0 * self.p2[b][c]) / (t3[a][b] + 4.0) for c in range(K)] for b in range(K)]
            for a in range(K)
        ]
        self.lp3 = [[[math.log2(p) for p in col] for col in mat] for mat in self.p3]


# ---------------------------------------------------------------------------
# PART 1: Within-Line Family Choice Audit (`A`, `Y`, `O`)
# ---------------------------------------------------------------------------

A_SUFS = ("aiin", "aiir", "ain", "air", "am", "ar", "al")
Y_SUFS = ("eedy", "edy", "dy", "eey", "ey", "y")
O_SUFS = ("ol", "or", "os", "om", "o")


def parse_family_member(w: str) -> tuple[str, str, str] | None:
    """Return `(family, member, stem)` for words ending in `A`, `Y`, or `O` family."""
    for sf in A_SUFS:
        if w.endswith(sf):
            m = "aiin" if sf in ("aiin", "aiir") else ("ain" if sf in ("ain", "air") else sf)
            return ("A", m, w[: -len(sf)])
    for sf in Y_SUFS:
        if w.endswith(sf):
            return ("Y", sf, w[: -len(sf)])
    for sf in O_SUFS:
        if w.endswith(sf):
            return ("O", sf, w[: -len(sf)])
    return None


def prefix_cls(w: str) -> str:
    if not w:
        return "NONE"
    if w.startswith("qo"):
        return "qo"
    if w.startswith("ch"):
        return "ch"
    if w.startswith("sh"):
        return "sh"
    c = w[0]
    return c if c in ("q", "o", "d", "y", "s", "l", "k", "t", "p", "f") else "oth"


def end_cls_short(w: str) -> str:
    if not w:
        return "START"
    if w.endswith("dy"):
        return "dy"
    if w.endswith("y"):
        return "y"
    if w.endswith("aiin") or w.endswith("ain"):
        return "ain"
    if w.endswith("l"):
        return "l"
    if w.endswith("r"):
        return "r"
    if w.endswith("m"):
        return "m"
    return "oth"


def blind_cond_entropy(train_pairs: list[tuple[object, str]], test_pairs: list[tuple[object, str]], alpha: float = 2.0) -> float:
    """Strictly blind ODD -> EVEN conditional cross-entropy H(member | ctx) in bits."""
    base_c = Counter(m for _, m in train_pairs)
    tot = len(train_pairs)
    V = max(1, len(base_c))
    by_ctx: dict[object, Counter] = defaultdict(Counter)
    ctx_t: Counter = Counter()
    for ctx, m in train_pairs:
        by_ctx[ctx][m] += 1
        ctx_t[ctx] += 1
    bits = 0.0
    for ctx, m in test_pairs:
        p0 = (base_c[m] + 0.5) / (tot + 0.5 * V)
        p = (by_ctx[ctx][m] + alpha * p0) / (ctx_t[ctx] + alpha)
        bits -= math.log2(max(p, 1e-12))
    return bits / max(1, len(test_pairs))


def part1_family_audit() -> None:
    print("\n--- PART 1: Within-Line Family Member Choice (`A`, `Y`, `O`, Blind `ODD -> EVEN` Bits) ---")
    for rd in ("zl", "it"):
        folios = probes._as_folio_dict(harness.load_b(rd))
        odd_n, even_n = harness.odd_even_split(folios)

        def collect(fnames: set[str], mid_only: bool) -> dict[str, list[dict]]:
            res: dict[str, list[dict]] = {"A": [], "Y": [], "O": []}
            for fn in sorted(fnames):
                for par in folios[fn]:
                    for li, ln in enumerate(par):
                        if li == 0 and len(par) > 1:
                            continue  # skip FIRST_LINE
                        n = len(ln)
                        for i, w in enumerate(ln):
                            if mid_only and (i == 0 or i == n - 1):
                                continue
                            parsed = parse_family_member(w)
                            if parsed is None:
                                continue
                            fam, mem, stem = parsed
                            pos = "W0" if i == 0 else ("END" if i == n - 1 else "MID")
                            prev_e = end_cls_short(ln[i - 1]) if i > 0 else "START"
                            next_p = prefix_cls(ln[i + 1]) if i + 1 < n else "LINE_END"
                            res[fam].append({
                                "m": mem,
                                "stem": stem,
                                "pos": pos,
                                "prev_e": prev_e,
                                "next_p": next_p,
                                "stem_next": (stem, next_p),
                                "stem_pos": (stem, pos),
                                "all": (stem, pos, next_p),
                            })
            return res

        tr_all = collect(odd_n, mid_only=False)
        te_all = collect(even_n, mid_only=False)
        tr_mid = collect(odd_n, mid_only=True)
        te_mid = collect(even_n, mid_only=True)
        tot_ev = sum(len(ln) for fn in even_n for par in folios[fn] for li, ln in enumerate(par) if not (li == 0 and len(par) > 1))

        print(f"  [{rd.upper()}] Body lines EVEN tokens={tot_ev}:")
        for fam in ("A", "Y", "O"):
            # All positions (shows line-end -am effect)
            h_u_all = blind_cond_entropy([(0, r["m"]) for r in tr_all[fam]], [(0, r["m"]) for r in te_all[fam]], alpha=0.0)
            h_pos = blind_cond_entropy([(r["pos"], r["m"]) for r in tr_all[fam]], [(r["pos"], r["m"]) for r in te_all[fam]], alpha=2.0)
            # Strictly interior MID only (tests fable's within-line hypothesis!)
            h_u = blind_cond_entropy([(0, r["m"]) for r in tr_mid[fam]], [(0, r["m"]) for r in te_mid[fam]], alpha=0.0)
            h_st = blind_cond_entropy([(r["stem"], r["m"]) for r in tr_mid[fam]], [(r["stem"], r["m"]) for r in te_mid[fam]], alpha=2.0)
            h_pr = blind_cond_entropy([(r["prev_e"], r["m"]) for r in tr_mid[fam]], [(r["prev_e"], r["m"]) for r in te_mid[fam]], alpha=2.0)
            h_nx = blind_cond_entropy([(r["next_p"], r["m"]) for r in tr_mid[fam]], [(r["next_p"], r["m"]) for r in te_mid[fam]], alpha=2.0)
            h_sn = blind_cond_entropy([(r["stem_next"], r["m"]) for r in tr_mid[fam]], [(r["stem_next"], r["m"]) for r in te_mid[fam]], alpha=2.0)
            share = len(te_all[fam]) / max(1, tot_ev)
            print(
                f"    Fam {fam} (share={100*share:4.1f}%, n_mid={len(te_mid[fam]):4d}) | "
                f"ALL: H0={h_u_all:.3f} -> |pos={h_pos:.3f} ({h_pos-h_u_all:+.3f}b) || "
                f"MID: H0={h_u:.3f} | |prev={h_pr:.3f}({h_pr-h_u:+.3f}) | |next_P={h_nx:.3f}({h_nx-h_u:+.3f}) | "
                f"|stem={h_st:.3f}({h_st-h_u:+.3f}) | |stem+next={h_sn:.3f}({h_sn-h_st:+.3f}) "
                f"[residual={h_sn*share:.3f} b/word]"
            )
            # Show concrete next_P split for A-family (`q-` after `-y` vs `aiin/ar/al`!)
            if rd == "zl" and fam == "A":
                by_m = defaultdict(Counter)
                for r in tr_mid[fam] + te_mid[fam]:
                    by_m[r["m"]][r["next_p"]] += 1
                parts = []
                for m in ("aiin", "ain", "ar", "al", "am"):
                    cnt = by_m[m]
                    n_m = sum(cnt.values())
                    if n_m < 20:
                        continue
                    q_pct = 100.0 * (cnt["q"] + cnt["qo"]) / n_m
                    o_pct = 100.0 * cnt["o"] / n_m
                    ch_pct = 100.0 * (cnt["ch"] + cnt["sh"]) / n_m
                    parts.append(f"{m}(n={n_m}): q={q_pct:.1f}% o={o_pct:.1f}% ch/sh={ch_pct:.1f}%")
                print("      A-family MID -> next word prefix: " + " | ".join(parts))


# ---------------------------------------------------------------------------
# PART 2: Character-Level Blind Deciphering on RemoteFox's Reduced Alphabet
# ---------------------------------------------------------------------------

RF16_SIGNS = ("e", "o", "y", "A", "d", "k", "l", "q", "t", "S", "C", "r", "s", "p", "f", "X")
RF16_IDX = {ch: i for i, ch in enumerate(RF16_SIGNS)}
_RF_CACHE: dict[tuple[str, bool], list[int]] = {}


def reduce_rf16(w: str, strip_q: bool = False) -> list[int]:
    """Canonical reduction from `remotefox_abeceda.md` into 16 sign indices (`0..15`)."""
    key = (w, strip_q)
    hit = _RF_CACHE.get(key)
    if hit is not None:
        return hit
    s = w.replace("g", "m").replace("j", "d")
    s = re.sub(r"b$", "in", s)
    s = re.sub(r"u$", "an", s)
    # Whole a-family -> single sign 'A'
    s = re.sub(r"ai+[nrml]", "A", s)
    s = re.sub(r"a[rlmn]", "A", s)
    # Gallows in bench -> bare gallows (or e+G+e); keep ch=C, sh=S
    s = s.replace("ckh", "k").replace("cth", "t").replace("cph", "p").replace("cfh", "f")
    s = s.replace("ch", "C").replace("sh", "S")
    s = re.sub(r"e+", "e", s)
    if strip_q:
        s = re.sub(r"^qo?", "", s)
    out = [RF16_IDX.get(ch, 15) for ch in s]
    if not out:
        out = [15]
    _RF_CACHE[key] = out
    return out


def end4(w: str) -> int:
    c = w[-1]
    if c == "y":
        return 0
    if c in ("n", "m"):
        return 1
    if c in ("l", "r"):
        return 2
    return 3


def fast_ll_rf16(
    lines_rf: list[tuple[list[list[int]], list[int]]],
    perm: list[int],
    sh: tuple[int, int, int, int],
    lm: FastLM16,
    is_wheel: bool,
) -> float:
    lp1, lp2, lp3 = lm.lp1, lm.lp2, lm.lp3
    tot = 0.0
    for w_seqs, es in lines_rf:
        st = 0
        p2 = p1 = -1
        for wi, seq in enumerate(w_seqs):
            if is_wheel and wi > 0:
                st = (st + sh[es[wi - 1]]) & 15
            if st == 0:
                for ch in seq:
                    lt = perm[ch]
                    if p1 < 0:
                        tot += lp1[lt]
                    elif p2 < 0:
                        tot += lp2[p1][lt]
                    else:
                        tot += lp3[p2][p1][lt]
                    p2, p1 = p1, lt
            else:
                for ch in seq:
                    lt = (perm[ch] - st) & 15
                    if p1 < 0:
                        tot += lp1[lt]
                    elif p2 < 0:
                        tot += lp2[p1][lt]
                    else:
                        tot += lp3[p2][p1][lt]
                    p2, p1 = p1, lt
    return tot


def solve_rf16(
    lines_rf: list[tuple[list[list[int]], list[int]]],
    lm: FastLM16,
    is_wheel: bool,
    restarts: int = 8,
    steps: int = 700,
    seed: int = 11000,
) -> tuple[list[int], tuple[int, int, int, int], float]:
    rng = random.Random(seed)
    sub = lines_rf if len(lines_rf) <= 220 else rng.sample(lines_rf, 220)
    # Frequency start
    cf = Counter(ch for ws, _ in sub for seq in ws for ch in seq)
    c_ord = [i for i, _ in sorted(((i, cf[i]) for i in range(16)), key=lambda z: -z[1])]
    l_ord = sorted(range(16), key=lambda a: -lm.p1[a])
    f_perm = [0] * 16
    for c_i, l_i in zip(c_ord, l_ord):
        f_perm[c_i] = l_i

    best_p, best_s, best_sc = list(f_perm), (0, 0, 0, 0), -1e18

    if is_wheel:
        # Two-phase warm start: solve perm on line-initial words (wi==0, st==0!), then independent sh[1..3] on wi==1!
        w0_only = [([ws[0]], [es[0]]) for ws, es in lines_rf if ws]
        w1_by_e: dict[int, list[tuple[list[int], list[int]]]] = defaultdict(list)
        for ws, es in lines_rf:
            if len(ws) >= 2:
                w1_by_e[es[0]].append((ws[0], ws[1]))
        lp1, lp2, lp3 = lm.lp1, lm.lp2, lm.lp3

        for r in range(restarts):
            perm = list(f_perm) if r == 0 else rng.sample(range(16), 16)
            cur0 = fast_ll_rf16(w0_only, perm, (0, 0, 0, 0), lm, False)
            for st in range(400):
                temp = max(0.2, 20.0 * (1.0 - st / 400.0))
                i, j = rng.sample(range(16), 2)
                perm[i], perm[j] = perm[j], perm[i]
                sc = fast_ll_rf16(w0_only, perm, (0, 0, 0, 0), lm, False)
                if sc >= cur0 or rng.random() < math.exp((sc - cur0) / temp):
                    cur0 = sc
                else:
                    perm[i], perm[j] = perm[j], perm[i]
            # Solve sh[1..3] independently on word 1
            sh_l = [0, 0, 0, 0]
            for k in (1, 2, 3):
                pts = w1_by_e[k]
                if not pts:
                    continue
                bv, bs = 0, -1e18
                for nv in range(16):
                    sc = 0.0
                    for s0, s1 in pts:
                        p2 = p1 = -1
                        for ch in s0:
                            lt = perm[ch]
                            p2, p1 = p1, lt
                        for ch in s1:
                            lt = (perm[ch] - nv) & 15
                            if p1 < 0:
                                sc += lp1[lt]
                            elif p2 < 0:
                                sc += lp2[p1][lt]
                            else:
                                sc += lp3[p2][p1][lt]
                            p2, p1 = p1, lt
                    if sc > bs:
                        bv, bs = nv, sc
                sh_l[k] = bv
            sh = (sh_l[0], sh_l[1], sh_l[2], sh_l[3])
            cur = fast_ll_rf16(sub, perm, sh, lm, True)
            # Joint polish
            for _ in range(3):
                imp = False
                for k in (1, 2, 3):
                    bv, bs = sh[k], cur
                    for nv in range(16):
                        if nv == sh[k]:
                            continue
                        cs = list(sh); cs[k] = nv
                        cand = (cs[0], cs[1], cs[2], cs[3])
                        sc = fast_ll_rf16(sub, perm, cand, lm, True)
                        if sc > bs + 1e-6:
                            bv, bs = nv, sc
                    if bv != sh[k]:
                        cs = list(sh); cs[k] = bv
                        sh, cur, imp = (cs[0], cs[1], cs[2], cs[3]), bs, True
                for i in range(16):
                    for j in range(i + 1, 16):
                        perm[i], perm[j] = perm[j], perm[i]
                        sc = fast_ll_rf16(sub, perm, sh, lm, True)
                        if sc > cur + 1e-6:
                            cur, imp = sc, True
                        else:
                            perm[i], perm[j] = perm[j], perm[i]
                if not imp:
                    break
            fsc = fast_ll_rf16(lines_rf, perm, sh, lm, True)
            if fsc > best_sc:
                best_sc, best_p, best_s = fsc, list(perm), sh
    else:
        for r in range(restarts):
            perm = list(f_perm) if r == 0 else rng.sample(range(16), 16)
            cur = fast_ll_rf16(sub, perm, (0, 0, 0, 0), lm, False)
            for st in range(steps):
                temp = max(0.3, 40.0 * (1.0 - st / steps))
                i, j = rng.sample(range(16), 2)
                perm[i], perm[j] = perm[j], perm[i]
                sc = fast_ll_rf16(sub, perm, (0, 0, 0, 0), lm, False)
                if sc >= cur or rng.random() < math.exp((sc - cur) / temp):
                    cur = sc
                else:
                    perm[i], perm[j] = perm[j], perm[i]
            for _ in range(2):
                imp = False
                for i in range(16):
                    for j in range(i + 1, 16):
                        perm[i], perm[j] = perm[j], perm[i]
                        sc = fast_ll_rf16(sub, perm, (0, 0, 0, 0), lm, False)
                        if sc > cur + 1e-6:
                            cur, imp = sc, True
                        else:
                            perm[i], perm[j] = perm[j], perm[i]
                if not imp:
                    break
            fsc = fast_ll_rf16(lines_rf, perm, (0, 0, 0, 0), lm, False)
            if fsc > best_sc:
                best_sc, best_p = fsc, list(perm)

    nch = sum(len(seq) for ws, _ in lines_rf for seq in ws)
    return best_p, best_s, -best_sc / max(1, nch)


def part2_rf_char_decipher(lms: dict[str, FastLM16], streams: dict[str, list[int]], alpha_str: str) -> None:
    print("\n--- PART 2: Blind Character-Level Deciphering on RemoteFox's 16-Sign Reduced Alphabet (`LAT`/`ITA`/`GER`) ---")
    real_b = probes._as_folio_dict(harness.load_b("zl"))
    odd_n, even_n = harness.odd_even_split(real_b)
    odd_lns = [ln for fn in sorted(odd_n) for par in real_b[fn] for ln in par if fn not in ("f66r", "f85r1")]
    ev_lns = [ln for fn in sorted(even_n) for par in real_b[fn] for ln in par]

    # 100%-RT Plant Calibration (Direct & Word-Stepped Wheel) matching exact reduced-word lengths of B!
    rng = random.Random(11011)
    true_p = list(range(16)); rng.shuffle(true_p)
    inv_p = [0] * 16
    for i, v in enumerate(true_p):
        inv_p[v] = i
    true_sh = (0, 5, 11, 14)

    for is_wh, lbl in ((False, "PLANT RF16_DIRECT"), (True, "PLANT RF16_WHEEL ")):
        ptr = 0
        lat = streams["LAT"]
        def make_pl(lns):
            nonlocal ptr
            out = []
            for ln in lns:
                ws, es = [], []
                st = 0
                for wi, w in enumerate(ln):
                    rlen = len(reduce_rf16(w))
                    lts = lat[ptr : ptr + rlen]
                    ptr += rlen
                    if is_wh and wi > 0:
                        st = (st + true_sh[es[-1]]) & 15
                    enc = [inv_p[(lt + st) & 15] for lt in lts]
                    # Verify strict 100% RT
                    dec = [(true_p[c] - st) & 15 for c in enc]
                    assert dec == lts, "PLANT RF16 RT FAIL"
                    ws.append(enc)
                    es.append(end4(w))
                out.append((ws, es))
            return out

        tr_pl = make_pl(odd_lns)
        ev_pl = make_pl(ev_lns)
        rp, rsh, tr_h = solve_rf16(tr_pl, lms["LAT"], is_wh, restarts=6, steps=600, seed=11020)
        nch = sum(len(s) for ws, _ in ev_pl for s in ws)
        ev_h = -fast_ll_rf16(ev_pl, rp, rsh, lms["LAT"], is_wh) / nch
        pm = max(sum((rp[i] - true_p[i]) & 15 == off for i in range(16)) for off in range(16))
        print(f"  {lbl} | match={pm:2d}/16 sh={rsh} (true={true_sh if is_wh else (0,0,0,0)}) | H_char tr={tr_h:.3f} ev={ev_h:.3f} (true LAT ~3.18)")

    # Real Currier B (`ZL` & `IT`, both full RF16 and `NO_Q` stripping seam `q-`)
    clean_67 = probes.load_clean_prose_67()
    sample_ln = clean_67["f66r"][0][0]
    for rd in ("zl", "it"):
        folios = probes._as_folio_dict(harness.load_b(rd))
        odd_n, even_n = harness.odd_even_split(folios)
        for strip_q, sq_lbl in ((False, "RF16"), (True, "RF16_NOQ")):
            tr_rf = [([reduce_rf16(w, strip_q) for w in ln], [end4(w) for w in ln]) for fn in sorted(odd_n) if fn not in ("f66r", "f85r1") for par in folios[fn] for ln in par]
            ev_rf = [([reduce_rf16(w, strip_q) for w in ln], [end4(w) for w in ln]) for fn in sorted(even_n) for par in folios[fn] for ln in par]
            nch_ev = sum(len(s) for ws, _ in ev_rf for s in ws)
            # Empirical character 3-gram entropy of the reduced stream itself (no cipher!)
            emp_lm = FastLM16([ch for ws, _ in tr_rf for s in ws for ch in s])
            emp_h = -fast_ll_rf16(ev_rf, list(range(16)), (0, 0, 0, 0), emp_lm, False) / nch_ev
            print(f"\n  [{rd.upper()} {sq_lbl}] Empirical reduced-B char 3-gram H={emp_h:.3f} b/sign (n_ev_signs={nch_ev})")
            for lang in ("LAT", "ITA", "GER"):
                for is_wh, mlbl in ((False, "DIRECT"), (True, "WHEEL ")):
                    rp, rsh, tr_h = solve_rf16(tr_rf, lms[lang], is_wh, restarts=6, steps=600, seed=11050)
                    ev_h = -fast_ll_rf16(ev_rf, rp, rsh, lms[lang], is_wh) / nch_ev
                    extra = ""
                    if rd == "zl" and not strip_q and not is_wh:
                        dec_ws = ["".join(alpha_str[rp[c]] for c in reduce_rf16(w, False)) for w in sample_ln[:6]]
                        extra = f" | f66r.50: {' '.join(dec_ws)}"
                    print(f"    {lang} {mlbl} | H_char tr={tr_h:.3f} ev={ev_h:.3f} (vs emp {ev_h-emp_h:+.3f}) sh={rsh}{extra}")


# ---------------------------------------------------------------------------
# PART 3: Unsupervised 17-Class Clustering of Reduced Bodies (`Reduced_noP`)
# ---------------------------------------------------------------------------

def reduced_body(w: str) -> str:
    """Strip seam prefix `P`, collapse `A`-family -> `A`, `e+` -> `e`, `cXh -> G`."""
    s = w.replace("g", "m").replace("j", "d")
    s = re.sub(r"b$", "in", s)
    s = re.sub(r"u$", "an", s)
    s = re.sub(r"ai+[nrml]", "A", s)
    s = re.sub(r"a[rlmn]", "A", s)
    s = s.replace("ckh", "k").replace("cth", "t").replace("cph", "p").replace("cfh", "f")
    s = s.replace("ch", "C").replace("sh", "S")
    s = re.sub(r"e+", "e", s)
    s = re.sub(r"^(qo|ol|or|al|ar|q|o|d|y|s|l|r)(?=[ktpfCS])", "", s)
    return s or "X"


def fit_exchange_17(train_lines: list[list[str]], K: int = 17, n_vocab: int = 200, iters: int = 12, seed: int = 11099) -> tuple[dict[str, int], list[list[float]], list[float], dict[tuple[int, str], float]]:
    """
    Brown/exchange clustering of the top `n_vocab` reduced bodies into `K=17` latent classes
    maximizing Markov bigram log-likelihood `sum log P(c_t | c_{t-1}) + log P(body_t | c_t)` on `ODD`.
    """
    cnt = Counter(w for ln in train_lines for w in ln)
    top_w = [w for w, _ in cnt.most_common(n_vocab)]
    top_set = set(top_w)
    w2id = {w: i for i, w in enumerate(top_w)}
    V = len(top_w) + 1  # last id = <OOV>
    oov_id = len(top_w)

    # Precompute word bigram counts and unigram counts
    uni = [0] * V
    bg_out: list[Counter] = [Counter() for _ in range(V)]
    bg_in: list[Counter] = [Counter() for _ in range(V)]
    self_bg = [0] * V
    for ln in train_lines:
        ids = [w2id.get(w, oov_id) for w in ln]
        for i, u in enumerate(ids):
            uni[u] += 1
            if i + 1 < len(ids):
                v = ids[i + 1]
                if u == v:
                    self_bg[u] += 1
                else:
                    bg_out[u][v] += 1
                    bg_in[v][u] += 1

    rng = random.Random(seed)
    cls = [rng.randrange(K) for _ in range(V)]
    # Maintain class unigram counts and KxK class bigram counts
    c_uni = [0] * K
    c_bg = [[0] * K for _ in range(K)]
    for u in range(V):
        cu = cls[u]
        c_uni[cu] += uni[u]
        c_bg[cu][cu] += self_bg[u]
        for v, n in bg_out[u].items():
            c_bg[cu][cls[v]] += n

    def objective() -> float:
        # Exact class-bigram log-likelihood (up to word-count constants):
        # sum_{a,b} c_bg[a][b] * log((c_bg[a][b] + 0.5) / (sum_b + 0.5*K)) - sum_a c_uni[a] * log(c_uni[a] + 1)
        tot = 0.0
        for a in range(K):
            sa = sum(c_bg[a]) + 0.5 * K
            for b in range(K):
                n = c_bg[a][b]
                if n > 0:
                    tot += n * math.log((n + 0.5) / sa)
            if c_uni[a] > 0:
                tot -= c_uni[a] * math.log(c_uni[a] + 1.0)
        return tot

    cur_obj = objective()
    for _ in range(iters):
        moved = 0
        order = list(range(V - 1))  # keep OOV fixed or movable; move all top_w
        rng.shuffle(order)
        for u in order:
            old_c = cls[u]
            # Remove u
            out_by_c = [0] * K
            in_by_c = [0] * K
            for v, n in bg_out[u].items():
                out_by_c[cls[v]] += n
            for v, n in bg_in[u].items():
                in_by_c[cls[v]] += n

            c_uni[old_c] -= uni[u]
            c_bg[old_c][old_c] -= self_bg[u]
            for c in range(K):
                c_bg[old_c][c] -= out_by_c[c]
                c_bg[c][old_c] -= in_by_c[c]

            best_c = old_c
            best_o = -1e18
            for cand in range(K):
                c_uni[cand] += uni[u]
                c_bg[cand][cand] += self_bg[u]
                for c in range(K):
                    c_bg[cand][c] += out_by_c[c]
                    c_bg[c][cand] += in_by_c[c]
                o = objective()
                if o > best_o:
                    best_o, best_c = o, cand
                c_uni[cand] -= uni[u]
                c_bg[cand][cand] -= self_bg[u]
                for c in range(K):
                    c_bg[cand][c] -= out_by_c[c]
                    c_bg[c][cand] -= in_by_c[c]

            cls[u] = best_c
            c_uni[best_c] += uni[u]
            c_bg[best_c][best_c] += self_bg[u]
            for c in range(K):
                c_bg[best_c][c] += out_by_c[c]
                c_bg[c][best_c] += in_by_c[c]
            if best_c != old_c:
                moved += 1
        cur_obj = objective()
        if moved == 0:
            break

    w_to_c = {w: cls[i] for i, w in enumerate(top_w)}
    w_to_c["<OOV>"] = cls[oov_id]
    tot_u = sum(c_uni)
    p_c1 = [(c_uni[c] + 1.0) / (tot_u + K) for c in range(K)]
    p_c2 = [
        [(c_bg[a][b] + 2.0 * p_c1[b]) / (sum(c_bg[a]) + 2.0) for b in range(K)]
        for a in range(K)
    ]
    # Emit P(body | class) smoothed
    p_emit: dict[tuple[int, str], float] = {}
    tot_all = sum(cnt.values())
    for c in range(K):
        ws_in_c = [w for w in top_w if w_to_c[w] == c]
        tc = sum(cnt[w] for w in ws_in_c)
        alpha = max(2.0, 0.05 * len(ws_in_c))
        for w in ws_in_c:
            p_emit[(c, w)] = (cnt[w] + 0.5) / (tc + 0.5 * len(ws_in_c) + alpha)
        p_emit[(c, "<OOV>")] = alpha / (tc + 0.5 * len(ws_in_c) + alpha)
    return w_to_c, p_c2, p_c1, p_emit


def eval_body_bits(test_lines: list[list[str]], train_lines: list[list[str]], w_to_c, p_c2, p_c1, p_emit) -> tuple[float, float, float]:
    """Compare blind EVEN bits/body: Unigram vs Direct Body Bigram vs 17-Class Markov Model."""
    tr_cnt = Counter(w for ln in train_lines for w in ln)
    tr_tot = sum(tr_cnt.values())
    tr_bg: dict[str, Counter] = defaultdict(Counter)
    tr_bgt: Counter = Counter()
    for ln in train_lines:
        for a, b in zip(ln, ln[1:]):
            tr_bg[a][b] += 1
            tr_bgt[a] += 1
    cm = probes.CharTrigramModel()
    cm.fit_strings([w for ln in train_lines for w in ln])
    al_u = max(10.0, 0.08 * len(tr_cnt))

    b_uni = b_bg = b_c17 = 0.0
    n = 0
    for ln in test_lines:
        prev_w = None
        prev_c = None
        for w in ln:
            pcw = cm.prob(w)
            pu = (tr_cnt[w] + al_u * pcw) / (tr_tot + al_u)
            b_uni -= math.log2(max(pu, 1e-300))
            if prev_w is not None:
                pb = (tr_bg[prev_w][w] + 12.0 * pu) / (tr_bgt[prev_w] + 12.0)
            else:
                pb = pu
            b_bg -= math.log2(max(pb, 1e-300))

            c = w_to_c.get(w, w_to_c["<OOV>"])
            p_tr = p_c1[c] if prev_c is None else p_c2[prev_c][c]
            if w in w_to_c:
                p_em = p_emit[(c, w)]
            else:
                p_em = p_emit[(c, "<OOV>")] * pcw
            b_c17 -= math.log2(max(p_tr * p_em, 1e-300))
            prev_w, prev_c = w, c
            n += 1
    return b_uni / n, b_bg / n, b_c17 / n


def part3_reduced_body_clustering(streams: dict[str, list[int]]) -> None:
    print("\n--- PART 3: Unsupervised 17-Class Exchange Clustering Over Reduced Bodies (`Reduced_noP`, `ODD -> EVEN`) ---")
    real_b = probes._as_folio_dict(harness.load_b("zl"))
    odd_n, even_n = harness.odd_even_split(real_b)
    tr_real = [[reduced_body(w) for w in ln] for fn in sorted(odd_n) for par in real_b[fn] for ln in par]
    ev_real = [[reduced_body(w) for w in ln] for fn in sorted(even_n) for par in real_b[fn] for ln in par]
    cnt_r = Counter(w for ln in tr_real for w in ln)
    top200_cov = 100.0 * sum(c for _, c in cnt_r.most_common(200)) / sum(cnt_r.values())
    print(f"  Reduced_noP vocab on ODD: {len(cnt_r)} types (top-200 cover {top200_cov:.1f}% of tokens!)")

    # 100%-RT Plant Calibration at EXACT reduced-body density (top 200 bodies partitioned into 17 Latin letters!)
    rng = random.Random(11088)
    top200 = [w for w, _ in cnt_r.most_common(200)]
    bins: dict[int, list[str]] = defaultdict(list)
    true_cls: dict[str, int] = {}
    for i, w in enumerate(top200):
        c = i % 17
        bins[c].append(w)
        true_cls[w] = c
    bin_wts = {c: [float(cnt_r[w]) for w in ws] for c, ws in bins.items()}
    lat = probes.load_latin_stream(60000)
    ptr = 0
    def make_body_plant(lns):
        nonlocal ptr
        out = []
        for ln in lns:
            n = len(ln)
            lts = lat[ptr : ptr + n]
            ptr += n
            ws = [rng.choices(bins[lt], weights=bin_wts[lt], k=1)[0] for lt in lts]
            assert [true_cls[w] for w in ws] == lts, "PLANT BODY17 RT FAIL"
            out.append(ws)
        return out

    tr_pl = make_body_plant(tr_real)
    ev_pl = make_body_plant(ev_real)
    w2c, pc2, pc1, pem = fit_exchange_17(tr_pl, K=17, n_vocab=200, iters=15, seed=11091)
    bu, bb, bc = eval_body_bits(ev_pl, tr_pl, w2c, pc2, pc1, pem)
    # Check purity of discovered classes on top 100 bodies
    pur_num = 0
    pur_den = 0
    for c in range(17):
        ws = [w for w in top200 if w2c.get(w) == c]
        if ws:
            maj = Counter(true_cls[w] for w in ws).most_common(1)[0][1]
            pur_num += maj
            pur_den += len(ws)
    print(f"  PLANT BODY17 (200 bodies, B-density) | purity={pur_num/max(1,pur_den):.2f} | EVEN bits: Uni={bu:.3f} WordBG={bb:.3f} Class17={bc:.3f} (dUni={bc-bu:+.3f}, dBG={bc-bb:+.3f})")

    # Real Currier B (`ZL` & `IT`)
    for rd in ("zl", "it"):
        folios = probes._as_folio_dict(harness.load_b(rd))
        o_n, e_n = harness.odd_even_split(folios)
        tr_l = [[reduced_body(w) for w in ln] for fn in sorted(o_n) for par in folios[fn] for ln in par]
        ev_l = [[reduced_body(w) for w in ln] for fn in sorted(e_n) for par in folios[fn] for ln in par]
        w2c, pc2, pc1, pem = fit_exchange_17(tr_l, K=17, n_vocab=200, iters=15, seed=11092)
        bu, bb, bc = eval_body_bits(ev_l, tr_l, w2c, pc2, pc1, pem)
        print(f"  REAL Currier B ({rd.upper()}) Reduced_noP    | EVEN bits: Uni={bu:.3f} WordBG={bb:.3f} Class17={bc:.3f} (dUni={bc-bu:+.3f}, dBG={bc-bb:+.3f})")


def main() -> None:
    print("=" * 124)
    print("M110: WITHIN-LINE FAMILY CHOICE (`A/Y/O`) + REMOTEFOX REDUCED ALPHABET CHAR DECIPHERING + REDUCED-BODY 17-CLUSTERING")
    print("=" * 124)
    part1_family_audit()

    lms: dict[str, FastLM16] = {}
    streams: dict[str, list[int]] = {}
    alpha_str = ""
    for lang in ("LAT", "ITA", "GER"):
        st, alpha_str = load_lang_16(lang, 120000)
        lms[lang] = FastLM16(st[:45000])
        streams[lang] = st[45000:]

    part2_rf_char_decipher(lms, streams, alpha_str)
    part3_reduced_body_clustering(streams)


if __name__ == "__main__":
    main()
