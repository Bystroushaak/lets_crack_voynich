#!/usr/bin/env python3
"""
Two-part zero-SAT forensic & constructive study on Currier B (`ZL`, `IT`) and authentic
15th-century Latin (`Egerton 747`, `Trotula`, `De Balneis`):

Part 1: Vertical Directionality & Spatial Scale Ladder of `core-demasking-raises-paraburst`
  1.1 Top-to-bottom vertical drift forensics on `LAG >= 3` `BODY_ONLY pl[1:]` same-core (`V4`) pairs:
      - Directional asymmetry of `E` (`-y/-dy` top -> `-aiin/-ain/-al/-ar/-ol` bottom; general
        `P(E1 -> E2)` vs `P(E2 -> E1)` exact 500x sign-flip skew test), `P` (`qo` vs `o/""` and
        general `P(P1 -> P2)` skew), and `e`-run (`ee -> e` vs `e -> ee`).
      - Vertical-height-preserving within-folio null (`VERT_3BIN_WFOL`, 60x): shuffles words
        strictly inside matched normalized vertical bins `(TOP, MID, BOT)` across paragraphs of
        the same folio, preserving vertical paragraph drift 100%, compared side-by-side against
        uniform within-folio shuffling (`UNIF_WFOL`, 60x) on `ZL` & `IT`.
  1.2 Exact 6-level spatial scale ladder (`BODY_ONLY pl[1:]` & `ALL`, using exact `$Q`/`$B`
      codicological bifolio tags from `ZL3b-n.txt` on `ZL` & `IT`):
      - `S1_SAME_PARA_LAG3` (same paragraph, `|r1-r2| >= 3`)
      - `S2_SAME_FOL_DIFF_PARA` (same folio, different paragraphs)
      - `S3_SAME_LEAF_RV` (same physical leaf `r <-> v`, different side)
      - `S4_SAME_BIFOLIO_DIFF_LEAF` (same physical parchment bifolio `(Q, B)`, different leaf)
      - `S5_DIFF_BIF_SAME_SEC` (different bifolio, same section — baseline = `1.000x`)
      - `S6_DIFF_SECTION` (different section)
      Evaluated for `V0_EXACT`, `V4_CORE_ONLY`, `V5_STRIP_PE_RARE` and exact 4-way
      (`EXACT, DIFF_P, DIFF_E, DIFF_PE`), both pooled across Currier B (with section-matched
      baseline) and purely within single-hand sections `BALNEO (H2)` and `STARS (H3)`, plus
      60x matched within-section permutation tests.

Part 2: Four Strictly Reversible (`200/200` RT, ZERO SAT) 15th-Century Latin Re-Keyed Wheel Encoders
  All 4 encode authentic 15th-century Latin (`Egerton 747`, `Trotula`, `De Balneis`) into canonical
  Currier B `P8 x core_pool x FINE_ENDS` (0% boundary leak on `morph_pme_split`), storing the wheel
  key `(k1, k2)` reversibly inside the paragraph/folio header token `pl[0][0]` (no side channel!):
  1. `PARA_REKEY_CORE_SEAM` (`200/200` RT): per-paragraph 17-slot band shift `(k1, k2)` on `M`
     cores + reversible `P(func)` + `E(infl)` + `E_{t-1} -> P_t` seam gating.
  2. `PARA_REKEY_CYCLE_PE` (`200/200` RT): per-paragraph `(k1, k2)` on `M` + active cyclic
     rotation of BOTH `P` and `E` on every recurrence of the same stem inside a paragraph
     (strictly reversible via decoder stem-count tracking!).
  3. `FOLIO_REKEY_CORE_SEAM` (`200/200` RT): identical to (1), but holds `(k1, k2)` constant
     across all paragraphs of the same folio (direct test against the Part 1 spatial scale ladder).
  4. `PARA_REKEY_SUBWORD_PME` (`200/200` RT): per-paragraph re-keyed variable 2-4 char Latin
     sub-word chunk/morpheme encoder (`P` = word-start + 4 prefixes, `M` = 510 re-keyed chunks,
     `E` = 18 frequent 0-2 char Latin tails).

  Evaluates ALL 4 on:
    - All 9 Currier B walls (`h2, TTR1k, Hapax, H(W), inMI, R3, XFolComp, PB_ex, PB_bd, IB`),
    - `V0..V5` & `LAG >= 3` `BODY_ONLY` 4-way (`EXACT / DIFF_P / DIFF_E / DIFF_PE`) profile,
    - The exact Part 1 spatial scale ladder (`S1 -> S2 -> S3 -> S4 -> S5`).

Run from worktree or lab root:
  timeout --foreground -s KILL 90 ~/astrolab_lab/.venv/bin/python3 -u \\
    runs/neon_astrolab/2027-01-01_para_rekey_and_scale_ladder/machine.py
"""

from __future__ import annotations

import collections
import math
import random
import re
import statistics
import sys
import time
from pathlib import Path

LAB = Path(__file__).resolve().parents[3]
if str(LAB) not in sys.path:
    sys.path.insert(0, str(LAB))

import harness
import probes

SEED = 20270101 + 37
ZL_PATH = Path("~/public/tmp/voynich/data/ZL3b-n.txt").expanduser()

FINE_ENDS = (
    "eedy", "edy", "ody", "dy", "ey", "y",
    "aiin", "ain", "iin", "in",
    "ol", "al", "l",
    "or", "ar", "r",
    "am", "om", "s",
)
Y_ENDS = {"eedy", "edy", "ody", "dy", "ey", "y"}
NONY_RISING_ENDS = {"aiin", "ain", "iin", "in", "al", "ar", "ol", "or"}
NARROW_Y_ENDS = {"eedy", "edy", "ody", "dy", "y"}
NARROW_RISE_ENDS = {"aiin", "ain", "al", "ar", "ol"}

P8 = ("", "qo", "o", "y", "ol", "d", "s", "l")

FUNC_15 = (
    "et", "in", "est", "cum", "de", "ad", "contra",
    "ex", "vel", "quod", "si", "per", "non", "autem", "ut",
)
LATIN_ENDS_9 = ("um", "is", "em", "us", "a", "e", "o", "i")
LATIN_END_LIST_9 = ("", "a", "e", "um", "o", "i", "is", "em", "us")

ENDS_TIER0_9 = ("edy", "eedy", "ey", "aiin", "ain", "ol", "ar", "al", "or")
ENDS_TIER1_9 = ("ody", "dy", "y", "iin", "in", "am", "om", "l", "r")
ENDS_18 = ENDS_TIER0_9 + ENDS_TIER1_9

# Sub-word encoder fixed prefix & tail alphabets (2 * 4 = 8 P-slots, 18 E-slots)
SUB_PREFS_4 = ("", "co", "de", "in")
SUB_TAILS_18 = (
    "", "a", "e", "i", "o", "u",
    "s", "m", "t", "r", "n", "l",
    "is", "um", "us", "em", "er", "it",
)
SUB_TAILS_MATCH = tuple(sorted((t for t in SUB_TAILS_18 if t), key=lambda x: (-len(x), x)))


def fine_end(w: str) -> str:
    for e in FINE_ENDS:
        if w.endswith(e):
            return e
    return "oth"


def body_key(w: str) -> str:
    for p in ("qo", "ol", "ok", "ot", "o", "y", "d", "s", "l"):
        if w.startswith(p) and len(w) - len(p) >= 3:
            return w[len(p):]
    return w


def stem_and_end_b(w: str) -> tuple[str, str]:
    fe = fine_end(w)
    bd = body_key(w)
    if fe != "oth" and len(bd) > len(fe) and bd.endswith(fe):
        return bd[:-len(fe)], fe
    return bd, fe


def unpack_bench_state(w: str) -> str:
    """Undo forced `gallows-into-bench-after-bench`: `(ch|sh)c([ktpf])h -> \\1\\2ch`."""
    return re.sub(r"(ch|sh)c([ktpf])h", r"\1\2ch", w)


def morph_pme_split(w: str) -> tuple[str, str, str]:
    """Exact W1/W2 `P | M | E` morphological splitter (unpacked `bench_state` first)."""
    u = unpack_bench_state(w)
    p = ""
    rem = u
    for pref in ("qo", "ol", "o", "y", "d", "s", "l"):
        if rem.startswith(pref) and len(rem) - len(pref) >= 2:
            tail = rem[len(pref):]
            if tail[0] in "ktpfcs" or len(tail) >= 3:
                p = pref
                rem = tail
                break
    e = ""
    for end in FINE_ENDS:
        if rem.endswith(end) and len(rem) > len(end):
            e = end
            rem = rem[: -len(end)]
            break
    return p, rem, e


def view_transform(w: str, view: str) -> str:
    if view == "V0_EXACT":
        return w
    p, m, e = morph_pme_split(w)
    if view == "V1_COLLAPSE_OQOY":
        p_col = "O" if p in ("qo", "o", "y") else p
        s = p_col + m + e
        s = re.sub(r"e+", "e", s)
        s = re.sub(r"i+", "i", s)
        return s
    if view == "V2_STRIP_P":
        return (m + e) if (m or e) else unpack_bench_state(w)
    if view == "V3_STRIP_E":
        return (p + m) if (p or m) else unpack_bench_state(w)
    if view in ("V4_CORE_ONLY", "V5_STRIP_PE_RARE"):
        mc = re.sub(r"e+", "e", m)
        return mc if mc else ""
    raise ValueError(view)


def detailed_section(fname: str) -> str:
    m = re.match(r"f(\d+)", fname)
    if not m:
        return "OTHER"
    num = int(m.group(1))
    if num <= 66:
        return "HERBAL_B"
    if 75 <= num <= 84:
        return "BALNEO"
    if 85 <= num <= 102:
        return "PHARMA_COSMO"
    if 103 <= num <= 116:
        return "STARS"
    return "OTHER"


def load_codex_meta() -> dict[str, dict[str, str]]:
    """Parse exact `$Q` (quire) and `$B` (bifolio) tags from `ZL3b-n.txt` for Currier B."""
    meta: dict[str, dict[str, str]] = {}
    with ZL_PATH.open("r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            m = re.match(r"^<([^>.]+)>\s+<!([^>]+)>", line)
            if not m:
                continue
            fol, tags = m.group(1), m.group(2)
            td = dict(re.findall(r"\$([A-Z])=([A-Za-z0-9-]+)", tags))
            if td.get("L") != "B" or fol == "f57v":
                continue
            lm = re.match(r"^(f\d+|fRos)", fol)
            leaf = lm.group(1) if lm else fol
            q = td.get("Q", "?")
            b = td.get("B", "?")
            meta[fol] = {
                "folio": fol,
                "quire": q,
                "bifolio": f"{q}:{b}",
                "leaf": leaf,
                "section": detailed_section(fol),
                "hand": f"H{td.get('H', '-')}",
            }
    return meta


def load_b_paras_and_meta(reading: str) -> tuple[dict[str, list[list[list[str]]]], dict[str, dict[str, str]]]:
    codex = load_codex_meta()
    b = harness.load_b(reading)
    out: dict[str, list[list[list[str]]]] = {}
    for fol in sorted(b):
        if fol == "f57v":
            continue
        paras = []
        for para in b[fol]:
            pl_lines = []
            for pl in para:
                ws = [w for w in pl.words if w and "?" not in w]
                if ws:
                    pl_lines.append(ws)
            if pl_lines:
                paras.append(pl_lines)
        if paras:
            out[fol] = paras
    meta = {}
    for fol in sorted(out):
        if fol in codex:
            meta[fol] = codex[fol]
        else:
            lm = re.match(r"^(f\d+)", fol)
            meta[fol] = {
                "folio": fol,
                "quire": "?",
                "bifolio": f"?:{fol}",
                "leaf": lm.group(1) if lm else fol,
                "section": detailed_section(fol),
                "hand": "H-",
            }
    return out, meta


def load_latin_words_authentic() -> list[str]:
    words: list[str] = []
    for name in (
        "latin_herbarium_egerton747.txt",
        "latin_trotula.txt",
        "latin_viterbo_de_balneis.txt",
    ):
        txt = (probes.PERIOD_DIR / name).read_text(encoding="utf-8", errors="ignore").lower()
        words.extend(re.findall(r"[a-z]+", txt))
    return words


def split_latin_end(w: str, end_tuple: tuple[str, ...]) -> tuple[str, str]:
    for e in end_tuple:
        if len(w) > len(e) + 1 and w.endswith(e):
            return w[: -len(e)], e
    return w, ""


def build_global_keep_sets(
    by_fol: dict[str, list[list[list[str]]]],
    views: tuple[str, ...],
) -> tuple[dict[str, dict[str, str]], dict[str, set[str]]]:
    all_raw = {w for ps in by_fol.values() for p in ps for ln in p for w in ln}
    vmap = {v: {w: view_transform(w, v) for w in all_raw} for v in views}
    keep_sets: dict[str, set[str]] = {}
    for v in views:
        c = collections.Counter()
        for ps in by_fol.values():
            for p in ps:
                for ln in p:
                    for w in ln:
                        t = vmap[v][w]
                        if t:
                            c[t] += 1
        if v == "V5_STRIP_PE_RARE":
            top_ex = {k for k, _ in c.most_common(40)}
            keep_sets[v] = {k for k, cnt in c.items() if k not in top_ex and len(k) >= 2 and 2 <= cnt <= 80}
        else:
            top_ex = {k for k, _ in c.most_common(30)}
            keep_sets[v] = {k for k, cnt in c.items() if k not in top_ex and cnt >= 2}
    return vmap, keep_sets


def binom_two_sided_p(k: int, n: int) -> float:
    """Exact two-sided binomial p-value for `k` successes in `n` fair coin flips."""
    if n <= 0:
        return 1.0
    m = min(k, n - k)
    tot = 0.0
    log2n = n * math.log(2.0)
    for i in range(m + 1):
        tot += math.exp(math.lgamma(n + 1) - math.lgamma(i + 1) - math.lgamma(n - i + 1) - log2n)
    return min(1.0, 2.0 * tot)


# ======================================================================================
# PART 1.1: TOP-TO-BOTTOM VERTICAL DIRECTIONALITY & VERTICAL-BIN-PRESERVING NULL
# ======================================================================================

def audit_vertical_directionality(
    by_fol: dict[str, list[list[list[str]]]],
    keep_v4: set[str],
    label: str,
    n_flip: int = 500,
    seed: int = SEED + 11,
) -> dict:
    """
    Test top-to-bottom directional asymmetry of `E`, `P`, and `ee->e` on `LAG >= 3`
    same-`V4`-core pairs inside `BODY_ONLY pl[1:]`.
    """
    rng = random.Random(seed)
    diff_e_pairs: list[tuple[str, str]] = []
    diff_p_pairs: list[tuple[str, str]] = []
    diff_pe_only_e: list[tuple[str, str]] = []
    diff_pe_only_p: list[tuple[str, str]] = []
    ee_pairs: list[tuple[int, int]] = []  # (has_ee_top, has_ee_bot)
    n_cat = collections.Counter()

    for fol in sorted(by_fol):
        ps = [p[1:] for p in by_fol[fol] if len(p) > 1]
        ps = [p for p in ps if p]
        if len(ps) < 2:
            continue
        for p in ps:
            occ: dict[str, list[tuple[int, str, str, str, int]]] = collections.defaultdict(list)
            for li, ln in enumerate(p):
                for w in ln:
                    pr, m, en = morph_pme_split(w)
                    mc = re.sub(r"e+", "e", m)
                    if mc in keep_v4:
                        has_ee = 1 if "ee" in unpack_bench_state(w) else 0
                        occ[mc].append((li, w, pr, en, has_ee))
            for lst in occ.values():
                k = len(lst)
                if k < 2:
                    continue
                for i in range(k):
                    li1, w1, p1, e1, ee1 = lst[i]
                    for j in range(i + 1, k):
                        li2, w2, p2, e2, ee2 = lst[j]
                        if li2 - li1 < 3:
                            continue
                        if w1 == w2:
                            n_cat["EXACT"] += 1
                        elif p1 != p2 and e1 == e2:
                            n_cat["DIFF_P"] += 1
                        elif p1 == p2 and e1 != e2:
                            n_cat["DIFF_E"] += 1
                        else:
                            n_cat["DIFF_PE"] += 1
                        if e1 != e2:
                            diff_e_pairs.append((e1, e2))
                            if p1 != p2:
                                diff_pe_only_e.append((e1, e2))
                        if p1 != p2:
                            diff_p_pairs.append((p1, p2))
                            if e1 != e2:
                                diff_pe_only_p.append((p1, p2))
                        if ee1 != ee2:
                            ee_pairs.append((ee1, ee2))

    def skew_test(pairs: list[tuple[str, str]]) -> tuple[float, float, int, list[tuple[str, str, int, int]]]:
        """General `P(a -> b)` vs `P(b -> a)` chi2-skew stat calibrated by 500x sign-flips."""
        def stat(ps_list):
            c = collections.Counter(ps_list)
            seen = set()
            chi2 = 0.0
            for (a, b), n_ab in c.items():
                key = (a, b) if a < b else (b, a)
                if key in seen:
                    continue
                seen.add(key)
                n1 = c[(key[0], key[1])]
                n2 = c[(key[1], key[0])]
                chi2 += ((n1 - n2) ** 2) / (n1 + n2)
            return chi2, c

        obs_chi, obs_c = stat(pairs)
        null_chis = []
        for _ in range(n_flip):
            fl = [(b, a) if rng.random() < 0.5 else (a, b) for a, b in pairs]
            sc, _ = stat(fl)
            null_chis.append(sc)
        mu = statistics.fmean(null_chis) if null_chis else 0.0
        sd = statistics.stdev(null_chis) if len(null_chis) > 1 else 1e-9
        z = (obs_chi - mu) / max(1e-9, sd)
        p_hi = sum(1 for x in null_chis if x >= obs_chi)

        # Collect top asymmetric ordered pairs
        rows = []
        seen = set()
        for a, b in obs_c:
            key = (a, b) if a < b else (b, a)
            if key in seen:
                continue
            seen.add(key)
            n1 = obs_c[(key[0], key[1])]
            n2 = obs_c[(key[1], key[0])]
            if n1 + n2 >= 4:
                if n1 >= n2:
                    rows.append((key[0], key[1], n1, n2))
                else:
                    rows.append((key[1], key[0], n2, n1))
        rows.sort(key=lambda r: (-(r[2] - r[3]), -(r[2] + r[3])))
        return obs_chi, z, p_hi, rows[:6]

    # Targeted E contrasts
    y_to_nony = sum(1 for a, b in diff_e_pairs if a in Y_ENDS and b in NONY_RISING_ENDS)
    nony_to_y = sum(1 for a, b in diff_e_pairs if a in NONY_RISING_ENDS and b in Y_ENDS)
    p_y_broad = binom_two_sided_p(y_to_nony, y_to_nony + nony_to_y)

    ny_to_nr = sum(1 for a, b in diff_e_pairs if a in NARROW_Y_ENDS and b in NARROW_RISE_ENDS)
    nr_to_ny = sum(1 for a, b in diff_e_pairs if a in NARROW_RISE_ENDS and b in NARROW_Y_ENDS)
    p_y_narrow = binom_two_sided_p(ny_to_nr, ny_to_nr + nr_to_ny)

    # Targeted E contrast strictly inside DIFF_PE
    pe_y_dn = sum(1 for a, b in diff_pe_only_e if a in Y_ENDS and b in NONY_RISING_ENDS)
    pe_y_up = sum(1 for a, b in diff_pe_only_e if a in NONY_RISING_ENDS and b in Y_ENDS)
    p_pe_y = binom_two_sided_p(pe_y_dn, pe_y_dn + pe_y_up)

    # Targeted P contrasts (`qo` at top vs non-`qo` / `o` / bare at bottom)
    qo_dn = sum(1 for a, b in diff_p_pairs if a == "qo" and b != "qo")
    qo_up = sum(1 for a, b in diff_p_pairs if a != "qo" and b == "qo")
    p_qo = binom_two_sided_p(qo_dn, qo_dn + qo_up)

    qo_to_o = sum(1 for a, b in diff_p_pairs if a == "qo" and b in ("o", ""))
    o_to_qo = sum(1 for a, b in diff_p_pairs if a in ("o", "") and b == "qo")
    p_qo_o = binom_two_sided_p(qo_to_o, qo_to_o + o_to_qo)

    # ee -> e decay contrast
    ee_dn = sum(1 for a, b in ee_pairs if a == 1 and b == 0)
    ee_up = sum(1 for a, b in ee_pairs if a == 0 and b == 1)
    p_ee = binom_two_sided_p(ee_dn, ee_dn + ee_up)

    chi_e, z_e, pe_hi, top_e = skew_test(diff_e_pairs)
    chi_p, z_p, pp_hi, top_p = skew_test(diff_p_pairs)

    print(
        f"\n  [VERTICAL DIRECTIONALITY LAG>=3 BODY_ONLY: {label}] "
        f"counts: EXACT={n_cat['EXACT']} DIFF_P={n_cat['DIFF_P']} DIFF_E={n_cat['DIFF_E']} DIFF_PE={n_cat['DIFF_PE']}"
    )
    print(
        f"    E broad (y-fam -> nony-rise): {y_to_nony:3d} down vs {nony_to_y:3d} up "
        f"({100*y_to_nony/max(1,y_to_nony+nony_to_y):5.1f}% down, binom p={p_y_broad:.4g})"
    )
    print(
        f"    E narrow (-y/-dy -> -aiin/ain/al/ar/ol): {ny_to_nr:3d} down vs {nr_to_ny:3d} up "
        f"({100*ny_to_nr/max(1,ny_to_nr+nr_to_ny):5.1f}% down, binom p={p_y_narrow:.4g}) "
        f"| DIFF_PE-only broad: {pe_y_dn:3d} vs {pe_y_up:3d} (p={p_pe_y:.4g})"
    )
    print(
        f"    E general skew (n={len(diff_e_pairs)}): chi2={chi_e:.1f} (z={z_e:+.2f}, p={pe_hi}/{n_flip}) | "
        f"top: " + ", ".join(f"{a or '0'}->{b or '0'}({n1}:{n2})" for a, b, n1, n2 in top_e)
    )
    print(
        f"    P qo -> non-qo: {qo_dn:3d} down vs {qo_up:3d} up ({100*qo_dn/max(1,qo_dn+qo_up):5.1f}% down, p={p_qo:.4g}) "
        f"| qo -> o/bare: {qo_to_o:3d} vs {o_to_qo:3d} (p={p_qo_o:.4g})"
    )
    print(
        f"    P general skew (n={len(diff_p_pairs)}): chi2={chi_p:.1f} (z={z_p:+.2f}, p={pp_hi}/{n_flip}) | "
        f"top: " + ", ".join(f"{a or '0'}->{b or '0'}({n1}:{n2})" for a, b, n1, n2 in top_p)
    )
    print(
        f"    ee -> e decay (same V4 core): {ee_dn:3d} down vs {ee_up:3d} up "
        f"({100*ee_dn/max(1,ee_dn+ee_up):5.1f}% down, binom p={p_ee:.4g})"
    )
    return {
        "y_dn": y_to_nony, "y_up": nony_to_y, "p_y": p_y_broad,
        "z_e": z_e, "p_e_skew": pe_hi / n_flip,
        "qo_dn": qo_dn, "qo_up": qo_up, "p_qo": p_qo,
        "z_p": z_p, "p_p_skew": pp_hi / n_flip,
        "ee_dn": ee_dn, "ee_up": ee_up, "p_ee": p_ee,
    }


def eval_vertical_bin_null_lag3(
    by_fol: dict[str, list[list[list[str]]]],
    vmap: dict[str, dict[str, str]],
    keep_sets: dict[str, set[str]],
    label: str,
    n_perm: int = 60,
    seed: int = SEED + 22,
) -> dict[str, dict]:
    """
    Compare `UNIF_WFOL` (standard within-folio shuffle across paragraphs) vs `VERT_3BIN_WFOL`
    (shuffles words strictly inside matched normalized vertical bins `TOP / MID / BOT` across
    paragraphs of the same folio!) on `BODY_ONLY pl[1:]` at `ALL`, `LAG>=2`, and `LAG>=3`.
    Also verifies that `VERT_3BIN_WFOL` matches empirical `TOP vs BOT` `-y` decay to 0.0 pp.
    """
    rng_u = random.Random(seed)
    rng_v = random.Random(seed + 1000)

    all_raw = {w for ps in by_fol.values() for p in ps for ln in p for w in ln}
    pme_map = {w: morph_pme_split(w) for w in all_raw}
    v0_id: dict[str, int] = {}
    v4_id: dict[str, int] = {}
    v5_id: dict[str, int] = {}
    w_id: dict[str, int] = {}
    p_id: dict[str, int] = {}
    e_id: dict[str, int] = {}

    def gid(d: dict[str, int], k: str) -> int:
        v = d.get(k)
        if v is None:
            v = len(d) + 1
            d[k] = v
        return v

    k0, k4, k5 = keep_sets["V0_EXACT"], keep_sets["V4_CORE_ONLY"], keep_sets["V5_STRIP_PE_RARE"]
    m0, m4, m5 = vmap["V0_EXACT"], vmap["V4_CORE_ONLY"], vmap["V5_STRIP_PE_RARE"]
    tok_pack: dict[str, tuple[int, int, int, int, int, int, int]] = {}
    for w in all_raw:
        t0, t4, t5 = m0[w], m4[w], m5[w]
        pr, _, en = pme_map[w]
        is_y = 1 if en in Y_ENDS else 0
        tok_pack[w] = (
            gid(v0_id, t0) if t0 in k0 else 0,
            gid(v4_id, t4) if t4 in k4 else 0,
            gid(v5_id, t5) if t5 in k5 else 0,
            gid(w_id, w),
            gid(p_id, pr),
            gid(e_id, en),
            is_y,
        )

    # Precompute folio layouts on `BODY_ONLY pl[1:]` with exact vertical bin per token (`0=TOP, 1=MID, 2=BOT`)
    fol_data = []
    for fol in sorted(by_fol):
        ps = [p[1:] for p in by_fol[fol] if len(p) > 1]
        ps = [p for p in ps if p]
        if len(ps) < 2:
            continue
        shapes = [[len(ln) for ln in p] for p in ps]
        flat = []
        bins = []
        for p in ps:
            L = len(p)
            for li, ln in enumerate(p):
                vb = 1 if L == 1 else min(2, int(3 * (li + 0.5) / L))
                for w in ln:
                    flat.append(tok_pack[w])
                    bins.append(vb)
        bin_pos = [[i for i, b in enumerate(bins) if b == bv] for bv in range(3)]
        fol_data.append((fol, shapes, flat, bin_pos))

    # Measure `ALL`, `LAG>=2`, `LAG>=3` (buckets 0, 1, 2) + TOP/BOT `-y` check
    def measure_once(items):
        c0 = [0, 0, 0]
        c4 = [0, 0, 0]
        c5 = [0, 0, 0]
        s4 = [[0, 0, 0, 0] for _ in range(3)]
        y_top_n = y_top_hit = y_bot_n = y_bot_hit = 0
        for shapes, flat, bin_pos in items:
            for idx in bin_pos[0]:
                y_top_n += 1
                y_top_hit += flat[idx][6]
            for idx in bin_pos[2]:
                y_bot_n += 1
                y_bot_hit += flat[idx][6]
            pos = 0
            for l_lens in shapes:
                g0: dict[int, list[int]] = {}
                g4: dict[int, list[tuple[int, int, int, int]]] = {}
                g5: dict[int, list[int]] = {}
                for li, L in enumerate(l_lens):
                    for _ in range(L):
                        a0, a4, a5, aw, ap, ae, _ = flat[pos]
                        pos += 1
                        if a0:
                            g0.setdefault(a0, []).append(li)
                        if a4:
                            g4.setdefault(a4, []).append((li, aw, ap, ae))
                        if a5:
                            g5.setdefault(a5, []).append(li)
                for lst in g0.values():
                    k = len(lst)
                    if k < 2:
                        continue
                    for i in range(k):
                        li1 = lst[i]
                        for j in range(i + 1, k):
                            lag = lst[j] - li1
                            c0[0] += 1
                            if lag >= 2:
                                c0[1] += 1
                                if lag >= 3:
                                    c0[2] += 1
                for lst4 in g4.values():
                    k = len(lst4)
                    if k < 2:
                        continue
                    for i in range(k):
                        li1, aw1, ap1, ae1 = lst4[i]
                        for j in range(i + 1, k):
                            li2, aw2, ap2, ae2 = lst4[j]
                            lag = li2 - li1
                            if aw1 == aw2:
                                q = 0
                            elif ap1 != ap2 and ae1 == ae2:
                                q = 1
                            elif ap1 == ap2 and ae1 != ae2:
                                q = 2
                            else:
                                q = 3
                            c4[0] += 1
                            s4[0][q] += 1
                            if lag >= 2:
                                c4[1] += 1
                                s4[1][q] += 1
                                if lag >= 3:
                                    c4[2] += 1
                                    s4[2][q] += 1
                for lst5 in g5.values():
                    k = len(lst5)
                    if k < 2:
                        continue
                    for i in range(k):
                        li1 = lst5[i]
                        for j in range(i + 1, k):
                            lag = lst5[j] - li1
                            c5[0] += 1
                            if lag >= 2:
                                c5[1] += 1
                                if lag >= 3:
                                    c5[2] += 1
        y_rates = (100.0 * y_top_hit / max(1, y_top_n), 100.0 * y_bot_hit / max(1, y_bot_n))
        return {"V0": c0, "V4": c4, "V5": c5}, s4, y_rates

    obs_items = [(sh, fl, bp) for _, sh, fl, bp in fol_data]
    obs_c, obs_s4, obs_y = measure_once(obs_items)

    def run_null(vertical_matched: bool, rng_obj: random.Random):
        nc_all = {vk: [[] for _ in range(3)] for vk in ("V0", "V4", "V5")}
        ns4_all = [[[] for _ in range(4)] for _ in range(3)]
        y_diffs = []
        for _ in range(n_perm):
            sh_items = []
            for _, shapes, flat, bin_pos in fol_data:
                fl = list(flat)
                if not vertical_matched:
                    rng_obj.shuffle(fl)
                else:
                    for idxs in bin_pos:
                        if len(idxs) > 1:
                            vals = [fl[i] for i in idxs]
                            rng_obj.shuffle(vals)
                            for i, v in zip(idxs, vals):
                                fl[i] = v
                sh_items.append((shapes, fl, bin_pos))
            nc, ns4, yr = measure_once(sh_items)
            y_diffs.append(yr[0] - yr[1])
            for vk in ("V0", "V4", "V5"):
                for bi in range(3):
                    nc_all[vk][bi].append(nc[vk][bi])
            for bi in range(3):
                for q in range(4):
                    ns4_all[bi][q].append(ns4[bi][q])

        out = {"y_drop_null": statistics.fmean(y_diffs)}
        bnames = ("ALL", "LAG_GE2", "LAG_GE3")
        for bi, bn in enumerate(bnames):
            mu0 = statistics.fmean(nc_all["V0"][bi])
            pb0 = obs_c["V0"][bi] / max(1e-9, mu0)
            r0s = [x / max(1e-9, mu0) for x in nc_all["V0"][bi]]
            b_res = {}
            for vk in ("V0", "V4", "V5"):
                ns = nc_all[vk][bi]
                mu = statistics.fmean(ns)
                sd = statistics.stdev(ns) if len(ns) > 1 else 0.0
                obs = obs_c[vk][bi]
                pb = obs / max(1e-9, mu)
                z = (obs - mu) / sd if sd > 0 else 0.0
                d = pb - pb0
                dns = [ns[j] / max(1e-9, mu) - r0s[j] for j in range(n_perm)]
                p_hi = sum(1 for x in dns if x >= d)
                p_pb = sum(1 for x in ns if x >= obs)
                b_res[vk] = {"obs": obs, "mu": mu, "pb": pb, "z": z, "d": d, "p_hi": p_hi, "p_pb": p_pb}
            s4_res = {}
            for q, nm in enumerate(("EXACT", "DIFF_P", "DIFF_E", "DIFF_PE")):
                ns = ns4_all[bi][q]
                mu = statistics.fmean(ns)
                sd = statistics.stdev(ns) if len(ns) > 1 else 0.0
                obs = obs_s4[bi][q]
                s4_res[nm] = {"obs": obs, "mu": mu, "pb": obs / max(1e-9, mu), "z": (obs - mu) / sd if sd > 0 else 0.0}
            b_res["S4"] = s4_res
            out[bn] = b_res
        return out

    res_u = run_null(False, rng_u)
    res_v = run_null(True, rng_v)

    print(
        f"\n  [VERTICAL-BIN NULL CHECK (60x, BODY_ONLY pl[1:]): {label}] "
        f"obs end_y TOP={obs_y[0]:.1f}% BOT={obs_y[1]:.1f}% (drop={obs_y[0]-obs_y[1]:+.1f}pp) | "
        f"UNIF null drop={res_u['y_drop_null']:+.2f}pp | VERT_3BIN null drop={res_v['y_drop_null']:+.1f}pp"
    )
    for null_nm, res in (("UNIF_WFOL    ", res_u), ("VERT_3BIN_WFL", res_v)):
        for bn in ("LAG_GE2", "LAG_GE3"):
            b = res[bn]
            v0, v4, v5, s4 = b["V0"], b["V4"], b["V5"], b["S4"]
            print(
                f"    {null_nm} {bn:<7} | V0={v0['pb']:.3f}x(z={v0['z']:+4.1f}) "
                f"| V4={v4['pb']:.3f}x(z={v4['z']:+4.1f},d={v4['d']:+.3f}x,p={v4['p_hi']:2d}/{n_perm}) "
                f"| V5={v5['pb']:.3f}x(z={v5['z']:+4.1f},d={v5['d']:+.3f}x,p={v5['p_hi']:2d}/{n_perm}) "
                f"| 4w: EX={s4['EXACT']['pb']:.2f} DP={s4['DIFF_P']['pb']:.2f} DE={s4['DIFF_E']['pb']:.2f} DPE={s4['DIFF_PE']['pb']:.2f}"
            )
    return {"unif": res_u, "vert": res_v, "obs_y": obs_y}


# ======================================================================================
# PART 1.2: EXACT 6-LEVEL SPATIAL SCALE LADDER (S1..S6)
# ======================================================================================

SCALES = (
    "S1_SAME_PARA_LAG3",
    "S2_SAME_FOL_DIFF_PARA",
    "S3_SAME_LEAF_RV",
    "S4_SAME_BIFOLIO_DIFF_LEAF",
    "S5_DIFF_BIF_SAME_SEC",
    "S6_DIFF_SECTION",
)


def compute_spatial_scale_ladder(
    by_fol: dict[str, list[list[list[str]]]],
    meta: dict[str, dict[str, str]],
    vmap: dict[str, dict[str, str]],
    keep_sets: dict[str, set[str]],
    body_only: bool = True,
    section_filter: str | None = None,
) -> dict[str, dict[str, float]]:
    """
    Exact O(N) inclusion-exclusion pairwise match probability `P(match | scale)` across all
    6 spatial scales (`S1..S6`) for `V0_EXACT`, `V4_CORE_ONLY`, `V5_STRIP_PE_RARE`, and
    the exact 4-way split (`EXACT`, `DIFF_P`, `DIFF_E`, `DIFF_PE`) on `V4_CORE_ONLY`.
    """
    all_raw = {w for ps in by_fol.values() for p in ps for ln in p for w in ln}
    pme_map = {w: morph_pme_split(w) for w in all_raw}
    k0, k4, k5 = keep_sets["V0_EXACT"], keep_sets["V4_CORE_ONLY"], keep_sets["V5_STRIP_PE_RARE"]
    m0, m4, m5 = vmap["V0_EXACT"], vmap["V4_CORE_ONLY"], vmap["V5_STRIP_PE_RARE"]

    # Helper accumulating exact pairwise match counts inside any bag of words
    def bag_stats(words: list[str]) -> tuple[int, int, int, int, int, int, int, int]:
        n = len(words)
        tot_pairs = n * (n - 1) // 2
        c0 = collections.Counter()
        c4 = collections.Counter()
        c5 = collections.Counter()
        # For exact 4-way decomposition on V4
        c4_w = collections.Counter()
        c4_p = collections.Counter()
        c4_e = collections.Counter()
        c4_pe = collections.Counter()
        for w in words:
            t0 = m0[w]
            if t0 in k0:
                c0[t0] += 1
            t4 = m4[w]
            if t4 in k4:
                c4[t4] += 1
                pr, _, en = pme_map[w]
                c4_w[(t4, w)] += 1
                c4_p[(t4, pr)] += 1
                c4_e[(t4, en)] += 1
                c4_pe[(t4, pr, en)] += 1
            t5 = m5[w]
            if t5 in k5:
                c5[t5] += 1

        def c2(cnt: collections.Counter) -> int:
            return sum(v * (v - 1) // 2 for v in cnt.values() if v >= 2)

        m_v0 = c2(c0)
        m_v4 = c2(c4)
        m_v5 = c2(c5)
        m_ex = c2(c4_w)
        m_spe = c2(c4_pe)
        m_sp = c2(c4_p)
        m_se = c2(c4_e)
        m_dp = m_se - m_spe
        m_de = m_sp - m_spe
        m_dpe = m_v4 - m_ex - m_dp - m_de
        return tot_pairs, m_v0, m_v4, m_v5, m_ex, m_dp, m_de, m_dpe

    def add_t(a: tuple[int, ...], b: tuple[int, ...]) -> tuple[int, ...]:
        return tuple(x + y for x, y in zip(a, b))

    def sub_t(a: tuple[int, ...], b: tuple[int, ...]) -> tuple[int, ...]:
        return tuple(x - y for x, y in zip(a, b))

    zero = (0, 0, 0, 0, 0, 0, 0, 0)

    # Filter folios & collect bags at each hierarchy level
    para_sum = zero
    fol_sum = zero
    leaf_bags: dict[str, list[str]] = collections.defaultdict(list)
    bif_bags: dict[str, list[str]] = collections.defaultdict(list)
    sec_bags: dict[str, list[str]] = collections.defaultdict(list)
    all_bag: list[str] = []

    # Direct exact computation for S1_SAME_PARA_LAG3
    s1_tot = s1_v0 = s1_v4 = s1_v5 = s1_ex = s1_dp = s1_de = s1_dpe = 0

    for fol in sorted(by_fol):
        fm = meta[fol]
        if section_filter is not None and fm["section"] != section_filter:
            continue
        raw_ps = by_fol[fol]
        ps = [p[1:] for p in raw_ps if len(p) > 1] if body_only else raw_ps
        ps = [p for p in ps if p]
        if not ps:
            continue
        fol_words: list[str] = []
        for p in ps:
            p_words = [w for ln in p for w in ln]
            fol_words.extend(p_words)
            para_sum = add_t(para_sum, bag_stats(p_words))

            # Direct LAG >= 3 inside paragraph p
            L = len(p)
            if L >= 4:
                l_lens = [len(ln) for ln in p]
                for i in range(L):
                    for j in range(i + 3, L):
                        s1_tot += l_lens[i] * l_lens[j]
                g0: dict[str, list[int]] = {}
                g4: dict[str, list[tuple[int, str, str, str]]] = {}
                g5: dict[str, list[int]] = {}
                for li, ln in enumerate(p):
                    for w in ln:
                        t0 = m0[w]
                        if t0 in k0:
                            g0.setdefault(t0, []).append(li)
                        t4 = m4[w]
                        if t4 in k4:
                            pr, _, en = pme_map[w]
                            g4.setdefault(t4, []).append((li, w, pr, en))
                        t5 = m5[w]
                        if t5 in k5:
                            g5.setdefault(t5, []).append(li)
                for lst in g0.values():
                    k = len(lst)
                    for i in range(k):
                        li1 = lst[i]
                        for j in range(i + 1, k):
                            if lst[j] - li1 >= 3:
                                s1_v0 += 1
                for lst4 in g4.values():
                    k = len(lst4)
                    for i in range(k):
                        li1, w1, pr1, en1 = lst4[i]
                        for j in range(i + 1, k):
                            li2, w2, pr2, en2 = lst4[j]
                            if li2 - li1 >= 3:
                                s1_v4 += 1
                                if w1 == w2:
                                    s1_ex += 1
                                elif pr1 != pr2 and en1 == en2:
                                    s1_dp += 1
                                elif pr1 == pr2 and en1 != en2:
                                    s1_de += 1
                                else:
                                    s1_dpe += 1
                for lst5 in g5.values():
                    k = len(lst5)
                    for i in range(k):
                        li1 = lst5[i]
                        for j in range(i + 1, k):
                            if lst5[j] - li1 >= 3:
                                s1_v5 += 1

        fol_sum = add_t(fol_sum, bag_stats(fol_words))
        leaf_bags[fm["leaf"]].extend(fol_words)
        bif_bags[fm["bifolio"]].extend(fol_words)
        sec_bags[fm["section"]].extend(fol_words)
        all_bag.extend(fol_words)

    leaf_sum = zero
    for ws in leaf_bags.values():
        leaf_sum = add_t(leaf_sum, bag_stats(ws))
    bif_sum = zero
    for ws in bif_bags.values():
        bif_sum = add_t(bif_sum, bag_stats(ws))
    sec_sum = zero
    for ws in sec_bags.values():
        sec_sum = add_t(sec_sum, bag_stats(ws))
    all_sum = bag_stats(all_bag)

    raw_scales = {
        "S1_SAME_PARA_LAG3": (s1_tot, s1_v0, s1_v4, s1_v5, s1_ex, s1_dp, s1_de, s1_dpe),
        "S2_SAME_FOL_DIFF_PARA": sub_t(fol_sum, para_sum),
        "S3_SAME_LEAF_RV": sub_t(leaf_sum, fol_sum),
        "S4_SAME_BIFOLIO_DIFF_LEAF": sub_t(bif_sum, leaf_sum),
        "S5_DIFF_BIF_SAME_SEC": sub_t(sec_sum, bif_sum),
        "S6_DIFF_SECTION": sub_t(all_sum, sec_sum),
    }

    keys = ("tot", "V0", "V4", "V5", "EXACT", "DIFF_P", "DIFF_E", "DIFF_PE")
    out: dict[str, dict[str, float]] = {}
    for sc, tup in raw_scales.items():
        tot = tup[0]
        d: dict[str, float] = {"tot": float(tot)}
        for idx, k in enumerate(keys[1:], start=1):
            d[f"{k}_cnt"] = float(tup[idx])
            d[f"{k}_rate"] = (tup[idx] / tot) if tot > 0 else 0.0
        out[sc] = d
    return out


def print_spatial_ladder(
    title: str,
    lad: dict[str, dict[str, float]],
    base_scale: str = "S5_DIFF_BIF_SAME_SEC",
    show_s6: bool = True,
) -> None:
    print(f"\n  [SPATIAL SCALE LADDER: {title}] (rates x1e4; ratios normalized to {base_scale} = 1.000x)")
    b = lad[base_scale]
    sc_list = SCALES if show_s6 else SCALES[:-1]
    for sc in sc_list:
        d = lad[sc]
        if d["tot"] <= 0:
            continue

        def rr(k: str) -> float:
            br = b[f"{k}_rate"]
            return d[f"{k}_rate"] / br if br > 0 else 0.0

        dpe_vs_ex = rr("DIFF_PE") / max(1e-9, rr("EXACT"))
        v4_vs_v0 = rr("V4") / max(1e-9, rr("V0"))
        print(
            f"    {sc:<25} (N={int(d['tot']):8d}) | "
            f"V0={rr('V0'):.3f}x({int(d['V0_cnt']):5d}) "
            f"V4={rr('V4'):.3f}x({int(d['V4_cnt']):5d}) "
            f"V5={rr('V5'):.3f}x({int(d['V5_cnt']):5d}) [V4/V0={v4_vs_v0:.3f}] | "
            f"4w: EX={rr('EXACT'):.2f}x DP={rr('DIFF_P'):.2f}x DE={rr('DIFF_E'):.2f}x DPE={rr('DIFF_PE'):.2f}x [DPE/EX={dpe_vs_ex:.2f}]"
        )


def eval_spatial_ladder_nulls(
    by_fol: dict[str, list[list[list[str]]]],
    meta: dict[str, dict[str, str]],
    vmap: dict[str, dict[str, str]],
    keep_sets: dict[str, set[str]],
    label: str,
    n_perm: int = 60,
    seed: int = SEED + 44,
) -> None:
    """
    60x matched within-section permutation tests for the spatial ladder steps:
      - `S2_SAME_FOL_DIFF_PARA` vs `S5`: shuffle whole paragraphs across folios of the same section!
      - `S3_SAME_LEAF_RV` vs `S5`: shuffle whole folios across leaves of the same section!
      - `S4_SAME_BIFOLIO_DIFF_LEAF` vs `S5`: shuffle whole leaves across bifolios of the same section!
    """
    rng = random.Random(seed)
    obs = compute_spatial_scale_ladder(by_fol, meta, vmap, keep_sets, body_only=True)

    # Pre-group folios by section
    sec_fols: dict[str, list[str]] = collections.defaultdict(list)
    for f in sorted(by_fol):
        sec_fols[meta[f]["section"]].append(f)

    # Test 1: S2_SAME_FOL_DIFF_PARA — permute whole paragraphs across folios within each section
    s2_v0_n, s2_v4_n, s2_v5_n = [], [], []
    for _ in range(n_perm):
        sh_fol: dict[str, list[list[list[str]]]] = {}
        for sec, fs in sec_fols.items():
            pool = [p for f in fs for p in by_fol[f]]
            rng.shuffle(pool)
            idx = 0
            for f in fs:
                k = len(by_fol[f])
                sh_fol[f] = pool[idx : idx + k]
                idx += k
        lad = compute_spatial_scale_ladder(sh_fol, meta, vmap, keep_sets, body_only=True)
        b = lad["S5_DIFF_BIF_SAME_SEC"]
        s2 = lad["S2_SAME_FOL_DIFF_PARA"]
        s2_v0_n.append(s2["V0_rate"] / max(1e-12, b["V0_rate"]))
        s2_v4_n.append(s2["V4_rate"] / max(1e-12, b["V4_rate"]))
        s2_v5_n.append(s2["V5_rate"] / max(1e-12, b["V5_rate"]))

    # Test 2: S3_SAME_LEAF_RV & S4_SAME_BIFOLIO_DIFF_LEAF — permute folio labels within each section
    s3_v0_n, s3_v4_n, s3_v5_n = [], [], []
    s4_v0_n, s4_v4_n, s4_v5_n = [], [], []
    for _ in range(n_perm):
        sh_meta = dict(meta)
        for sec, fs in sec_fols.items():
            perm_fs = list(fs)
            rng.shuffle(perm_fs)
            for f_orig, f_new in zip(fs, perm_fs):
                sh_meta[f_orig] = meta[f_new]
        lad = compute_spatial_scale_ladder(by_fol, sh_meta, vmap, keep_sets, body_only=True)
        b = lad["S5_DIFF_BIF_SAME_SEC"]
        s3 = lad["S3_SAME_LEAF_RV"]
        s4 = lad["S4_SAME_BIFOLIO_DIFF_LEAF"]
        s3_v0_n.append(s3["V0_rate"] / max(1e-12, b["V0_rate"]))
        s3_v4_n.append(s3["V4_rate"] / max(1e-12, b["V4_rate"]))
        s3_v5_n.append(s3["V5_rate"] / max(1e-12, b["V5_rate"]))
        s4_v0_n.append(s4["V0_rate"] / max(1e-12, b["V0_rate"]))
        s4_v4_n.append(s4["V4_rate"] / max(1e-12, b["V4_rate"]))
        s4_v5_n.append(s4["V5_rate"] / max(1e-12, b["V5_rate"]))

    def fmt(obs_r: float, ns: list[float]) -> str:
        mu = statistics.fmean(ns)
        sd = statistics.stdev(ns) if len(ns) > 1 else 1e-9
        z = (obs_r - mu) / max(1e-9, sd)
        p = sum(1 for x in ns if x >= obs_r)
        return f"{obs_r:.3f}x vs {mu:.3f}x (z={z:+5.1f}, p={p:2d}/{n_perm})"

    ob = obs["S5_DIFF_BIF_SAME_SEC"]
    print(f"  [SPATIAL LADDER WITHIN-SECTION PERMUTATION NULLS (60x): {label}]")
    for nm, sc, n0, n4, n5 in (
        ("S2_SAME_FOL_DIFF_PARA (para-shuf)", "S2_SAME_FOL_DIFF_PARA", s2_v0_n, s2_v4_n, s2_v5_n),
        ("S3_SAME_LEAF_RV       (fol-shuf) ", "S3_SAME_LEAF_RV", s3_v0_n, s3_v4_n, s3_v5_n),
        ("S4_SAME_BIF_DIFF_LEAF (fol-shuf) ", "S4_SAME_BIFOLIO_DIFF_LEAF", s4_v0_n, s4_v4_n, s4_v5_n),
    ):
        o = obs[sc]
        print(
            f"    {nm} | V0: {fmt(o['V0_rate']/ob['V0_rate'], n0)} "
            f"| V4: {fmt(o['V4_rate']/ob['V4_rate'], n4)} "
            f"| V5: {fmt(o['V5_rate']/ob['V5_rate'], n5)}"
        )


# ======================================================================================
# PART 2: 4 REVERSIBLE (200/200 RT) 15th-CENTURY LATIN RE-KEYED WHEEL ENCODERS
# ======================================================================================

class LatinRekeyWheelLab:
    """
    Constructive lab implementing 4 strictly reversible (200/200 RT) per-paragraph and
    per-folio re-keyed wheel encoders on authentic 15th-century Latin (`Egerton 747`,
    `Trotula`, `De Balneis`), built cleanly on `P8 x core_pool x FINE_ENDS` (0% boundary
    leakage on `morph_pme_split`). Keys `(k1, k2)` are stored reversibly in the ciphertext
    header token `pl[0][0]` — ZERO side-channel information passed to decoders!
    """

    def __init__(self, b_by_fol: dict[str, list[list[list[str]]]], lat_words: list[str], band_size: int = 17):
        self.band_size = band_size  # 17 matches literal f57v 17-place ring circumference!

        # Build clean Currier B `M` core pool with 0% boundary leakage on `morph_pme_split`
        m_c = collections.Counter()
        for ps in b_by_fol.values():
            for p in ps:
                for ln in p:
                    for w in ln:
                        _, m, _ = morph_pme_split(w)
                        if m:
                            m_c[re.sub(r"e+", "e", m)] += 1

        starts = ("k", "t", "ch", "p", "f", "ckh", "cth")
        ends_ok = ("k", "t", "h", "p", "f")
        bad_bench = re.compile(r"(ch|sh)c[ktpf]h")

        def valid_core(c: str) -> bool:
            return (
                bool(c)
                and c.startswith(starts)
                and c[-1] in ends_ok
                and "ee" not in c
                and not bad_bench.search(c)
            )

        cores: list[str] = []
        seen: set[str] = set()
        for m, _ in m_c.most_common():
            if valid_core(m) and 1 <= len(m) <= 6 and m not in seen:
                seen.add(m)
                cores.append(m)

        m1s = ("k", "t", "ch", "ckh", "cth", "p", "f")
        vs = ("e", "o", "a", "eo", "oa", "ke", "te", "che", "ko", "to", "lo", "ro", "da", "do", "la", "ra", "sh")
        m2s = ("k", "t", "ch", "sh", "ckh", "cth", "kch", "tch", "f", "p", "dk", "dt", "dch", "dsh")
        for m1 in m1s:
            for v in vs:
                for m2 in m2s:
                    c = re.sub(r"e+", "e", m1 + v + m2)
                    if valid_core(c) and 2 <= len(c) <= 9 and c not in seen:
                        seen.add(c)
                        cores.append(c)
        if len(cores) < 16000:
            for m1 in ("k", "t", "ch", "p", "f"):
                for v1 in ("e", "o", "a", "eo", "al", "ol", "ar", "or"):
                    for m2 in ("k", "t", "ch", "sh", "d", "l", "r"):
                        for v2 in ("e", "o", "a", "ke", "te", "ch"):
                            for m3 in ("k", "t", "ch", "sh", "f", "p"):
                                c = re.sub(r"e+", "e", m1 + v1 + m2 + v2 + m3)
                                if valid_core(c) and len(c) <= 11 and c not in seen:
                                    seen.add(c)
                                    cores.append(c)
                                    if len(cores) >= 18000:
                                        break
                            if len(cores) >= 18000:
                                break
                        if len(cores) >= 18000:
                            break
                    if len(cores) >= 18000:
                        break
                if len(cores) >= 18000:
                    break
        self.core_pool = cores

        # Sanity-verify 0% boundary leakage on `morph_pme_split`
        for p in P8:
            for c in self.core_pool[:40]:
                for e in ENDS_18:
                    assert morph_pme_split(p + c + e) == (p, c, e)

        # Slice authentic 15th-c Latin
        self.lat_slice = lat_words[:75000]
        self.func15_set = set(FUNC_15)
        self.func15_to_id = {w: i + 1 for i, w in enumerate(FUNC_15)}  # 1..15; 0 = NO_FUNC
        self.id_to_func15 = {i + 1: w for i, w in enumerate(FUNC_15)}

        # Reserve 17 header cores (`key_cores[0..16]`) to encode `k1 in 0..16` in `pl[0][0]`,
        # while `E` in `ENDS_18[0..16]` encodes `k2 in 0..16` (289 wheel keys, gallows-style header!).
        self.key_cores = self.core_pool[:17]
        self.key_core_inv = {c: i for i, c in enumerate(self.key_cores)}
        self.key_end_inv = {e: i for i, e in enumerate(ENDS_18[:17])}

        # Reserve next 15 cores for standalone function words
        self.func_solo_fwd = {fw: self.core_pool[17 + i] for i, fw in enumerate(FUNC_15)}
        self.func_solo_inv = {c: fw for fw, c in self.func_solo_fwd.items()}

        # Remaining core pool for stems (padded to multiple of `band_size`)
        self.stem_pool = self.core_pool[32:]
        self.stem_pool_inv = {c: i for i, c in enumerate(self.stem_pool)}

        # Stem frequency table for Models 1, 2, 3
        stems9_c = collections.Counter(
            split_latin_end(w, LATIN_ENDS_9)[0] for w in self.lat_slice if w not in self.func15_set
        )
        self.stem_list = [st for st, _ in stems9_c.most_common()]
        # Pad stem_list with dummy unreachable tokens to exact multiple of `band_size` so every band is full
        while len(self.stem_list) % self.band_size != 0:
            self.stem_list.append(f"__pad_{len(self.stem_list)}")
        self.stem_to_idx = {st: i for i, st in enumerate(self.stem_list)}
        assert len(self.stem_list) <= len(self.stem_pool)

        self.end9_to_idx = {e: i for i, e in enumerate(LATIN_END_LIST_9)}
        self.surf_to_tier_end9: dict[str, tuple[int, str]] = {}
        for i, le in enumerate(LATIN_END_LIST_9):
            self.surf_to_tier_end9[ENDS_TIER0_9[i]] = (0, le)
            self.surf_to_tier_end9[ENDS_TIER1_9[i]] = (1, le)

        # Seam-disciplined `P` bijections conditioned on `prev_y` (`E_{t-1} -> P_t`)
        self.p_after_y = ("qo", "o", "ol", "y", "", "d", "s", "l")
        self.p_after_nony = ("", "o", "d", "y", "s", "l", "ol", "qo")
        self.inv_p_after_y = {p: i for i, p in enumerate(self.p_after_y)}
        self.inv_p_after_nony = {p: i for i, p in enumerate(self.p_after_nony)}

        # --- Model 4 (`PARA_REKEY_SUBWORD_PME`) sub-word chunk dictionary ---
        # Build top-510 (= 30 * 17 exact bands!) variable 2-4 char Latin chunks + all 26 letters
        ng_c = collections.Counter()
        for w in self.lat_slice:
            Lw = len(w)
            for k in (2, 3, 4):
                for i in range(Lw - k + 1):
                    ng_c[w[i : i + k]] += 1
        sub_chunks = [chr(ord("a") + i) for i in range(26)]
        seen_ch = set(sub_chunks)
        for ch, _ in ng_c.most_common():
            if ch not in seen_ch:
                seen_ch.add(ch)
                sub_chunks.append(ch)
                if len(sub_chunks) >= 510:  # 30 * 17
                    break
        # Order sub-word chunks by frequency in Latin (so band-shifts preserve frequency tier!)
        sub_freq = collections.Counter()
        for ch in sub_chunks:
            sub_freq[ch] = ng_c.get(ch, 1)
        self.sub_chunk_list = [ch for ch, _ in sub_freq.most_common()]
        while len(self.sub_chunk_list) % self.band_size != 0:
            self.sub_chunk_list.append(f"__spad_{len(self.sub_chunk_list)}")
        self.sub_chunk_set = set(self.sub_chunk_list)
        self.sub_chunk_to_idx = {ch: i for i, ch in enumerate(self.sub_chunk_list)}
        self.sub_pref_to_id = {pr: i for i, pr in enumerate(SUB_PREFS_4)}
        self.sub_tail_to_id = {t: i for i, t in enumerate(SUB_TAILS_18)}
        self.end18_to_subtail = {ENDS_18[i]: SUB_TAILS_18[i] for i in range(18)}

    # --- Key header helpers (`pl[0][0]`) ---
    def _make_key_header(self, k1: int, k2: int) -> str:
        # Prefix `p` = `""` or `"o"` (fixed `"p"`/`"o"` style), core = `key_cores[k1]`, end = `ENDS_18[k2]`
        return "o" + self.key_cores[k1] + ENDS_18[k2]

    def _read_key_header(self, tok: str) -> tuple[int, int]:
        _, m, e = morph_pme_split(tok)
        return self.key_core_inv[m], self.key_end_inv[e]

    def _shift_idx(self, idx: int, k1: int, k2: int) -> int:
        B = self.band_size
        band = idx // B
        off = idx % B
        shift = (k1 + (band + 1) * k2) % B
        return band * B + ((off + shift) % B)

    def _unshift_idx(self, c_idx: int, k1: int, k2: int) -> int:
        B = self.band_size
        band = c_idx // B
        off = c_idx % B
        shift = (k1 + (band + 1) * k2) % B
        return band * B + ((off - shift) % B)

    # --- Model 1 (`PARA_REKEY_CORE_SEAM`) & Model 3 (`FOLIO_REKEY_CORE_SEAM`) core encoder/decoder ---
    def _enc_block_core_seam(
        self,
        lines_lat: list[list[str]],
        k1: int,
        k2: int,
        include_header: bool,
        cycle_pe: bool,
    ) -> list[list[str]]:
        out = []
        occ_cnt: collections.Counter[str] = collections.Counter()
        for li, ln in enumerate(lines_lat):
            row: list[str] = []
            prev_y = False
            if include_header and li == 0:
                hdr = self._make_key_header(k1, k2)
                row.append(hdr)
                prev_y = hdr.endswith("y")
            i = 0
            n = len(ln)
            while i < n:
                w = ln[i]
                ptbl = self.p_after_y if prev_y else self.p_after_nony
                if w in self.func15_set:
                    if i + 1 < n and ln[i + 1] not in self.func15_set:
                        fid = self.func15_to_id[w]  # 1..15
                        cw = ln[i + 1]
                        st, le = split_latin_end(cw, LATIN_ENDS_9)
                        tier_raw = fid // 8
                        p_raw = fid % 8
                        e_raw = self.end9_to_idx[le]
                        if cycle_pe:
                            c = occ_cnt[st]
                            occ_cnt[st] = c + 1
                            p_eff = (p_raw + c * 3) % 8
                            e_eff = (e_raw + c * 5) % 9
                            tier_eff = tier_raw ^ (c & 1)
                        else:
                            p_eff, e_eff, tier_eff = p_raw, e_raw, tier_raw
                        c_idx = self._shift_idx(self.stem_to_idx[st], k1, k2)
                        p = ptbl[p_eff]
                        e = (ENDS_TIER0_9 if tier_eff == 0 else ENDS_TIER1_9)[e_eff]
                        tok = p + self.stem_pool[c_idx] + e
                        row.append(tok)
                        prev_y = tok.endswith("y")
                        i += 2
                    else:
                        p_solo = "qo" if prev_y else ""
                        tok = p_solo + self.func_solo_fwd[w] + "y"
                        row.append(tok)
                        prev_y = True
                        i += 1
                else:
                    st, le = split_latin_end(w, LATIN_ENDS_9)
                    tier_raw = 0
                    p_raw = 0
                    e_raw = self.end9_to_idx[le]
                    if cycle_pe:
                        c = occ_cnt[st]
                        occ_cnt[st] = c + 1
                        p_eff = (p_raw + c * 3) % 8
                        e_eff = (e_raw + c * 5) % 9
                        tier_eff = tier_raw ^ (c & 1)
                    else:
                        p_eff, e_eff, tier_eff = p_raw, e_raw, tier_raw
                    c_idx = self._shift_idx(self.stem_to_idx[st], k1, k2)
                    p = ptbl[p_eff]
                    e = (ENDS_TIER0_9 if tier_eff == 0 else ENDS_TIER1_9)[e_eff]
                    tok = p + self.stem_pool[c_idx] + e
                    row.append(tok)
                    prev_y = tok.endswith("y")
                    i += 1
            out.append(row)
        return out

    def _dec_block_core_seam(
        self,
        lines_ct: list[list[str]],
        k1_ext: int | None,
        k2_ext: int | None,
        has_header: bool,
        cycle_pe: bool,
    ) -> list[list[str]]:
        if has_header:
            k1, k2 = self._read_key_header(lines_ct[0][0])
        else:
            assert k1_ext is not None and k2_ext is not None
            k1, k2 = k1_ext, k2_ext
        out = []
        occ_cnt: collections.Counter[str] = collections.Counter()
        for li, ln in enumerate(lines_ct):
            row: list[str] = []
            prev_y = False
            start_j = 0
            if has_header and li == 0:
                prev_y = ln[0].endswith("y")
                start_j = 1
            for w in ln[start_j:]:
                p, m, e = morph_pme_split(w)
                if m in self.func_solo_inv:
                    row.append(self.func_solo_inv[m])
                else:
                    inv_p = self.inv_p_after_y if prev_y else self.inv_p_after_nony
                    st_idx = self._unshift_idx(self.stem_pool_inv[m], k1, k2)
                    st = self.stem_list[st_idx]
                    tier_eff, le_eff = self.surf_to_tier_end9[e]
                    e_eff = self.end9_to_idx[le_eff]
                    p_eff = inv_p[p]
                    if cycle_pe:
                        c = occ_cnt[st]
                        occ_cnt[st] = c + 1
                        p_raw = (p_eff - c * 3) % 8
                        e_raw = (e_eff - c * 5) % 9
                        tier_raw = tier_eff ^ (c & 1)
                    else:
                        p_raw, e_raw, tier_raw = p_eff, e_eff, tier_eff
                    fid = tier_raw * 8 + p_raw
                    if fid > 0:
                        row.append(self.id_to_func15[fid])
                    row.append(st + LATIN_END_LIST_9[e_raw])
                prev_y = w.endswith("y")
            out.append(row)
        return out

    # --- Public paragraph/folio APIs for Models 1, 2, 3 ---
    def enc_para_core_seam(self, lines_lat: list[list[str]], k1: int, k2: int) -> list[list[str]]:
        return self._enc_block_core_seam(lines_lat, k1, k2, include_header=True, cycle_pe=False)

    def dec_para_core_seam(self, lines_ct: list[list[str]]) -> list[list[str]]:
        return self._dec_block_core_seam(lines_ct, None, None, has_header=True, cycle_pe=False)

    def enc_para_cycle_pe(self, lines_lat: list[list[str]], k1: int, k2: int) -> list[list[str]]:
        return self._enc_block_core_seam(lines_lat, k1, k2, include_header=True, cycle_pe=True)

    def dec_para_cycle_pe(self, lines_ct: list[list[str]]) -> list[list[str]]:
        return self._dec_block_core_seam(lines_ct, None, None, has_header=True, cycle_pe=True)

    def enc_folio_core_seam(self, paras_lat: list[list[list[str]]], k1: int, k2: int) -> list[list[list[str]]]:
        out = []
        for pi, p in enumerate(paras_lat):
            out.append(self._enc_block_core_seam(p, k1, k2, include_header=(pi == 0), cycle_pe=False))
        return out

    def dec_folio_core_seam(self, paras_ct: list[list[list[str]]]) -> list[list[list[str]]]:
        k1, k2 = self._read_key_header(paras_ct[0][0][0])
        out = []
        for pi, p in enumerate(paras_ct):
            out.append(self._dec_block_core_seam(p, k1, k2, has_header=(pi == 0), cycle_pe=False))
        return out

    # --- Model 4 (`PARA_REKEY_SUBWORD_PME`, 200/200 RT) ---
    def _segment_word_sub(self, w: str) -> list[tuple[int, str, str, str]]:
        """
        Deterministically segment any Latin word `w` into `>= 1` `(is_start, pref, mid_chunk, tail)`
        tuples whose concatenation is identically `w`, with `mid_chunk in sub_chunk_set`.
        """
        tuples: list[tuple[int, str, str, str]] = []
        pos = 0
        n = len(w)
        while pos < n:
            is_start = 1 if pos == 0 else 0
            rem = w[pos:]
            pref = ""
            for pr in ("co", "de", "in"):
                if rem.startswith(pr) and len(rem) > len(pr):
                    pref = pr
                    rem = rem[len(pr):]
                    break
            # Longest-match mid chunk in `sub_chunk_set` (4 -> 3 -> 2 -> 1; 1-char always matches)
            mid = rem[0]
            for clen in (4, 3, 2):
                if len(rem) >= clen and rem[:clen] in self.sub_chunk_set:
                    mid = rem[:clen]
                    break
            rem2 = rem[len(mid):]
            tail = ""
            for tl in SUB_TAILS_MATCH:
                if rem2.startswith(tl):
                    tail = tl
                    break
            tuples.append((is_start, pref, mid, tail))
            pos += len(pref) + len(mid) + len(tail)
        return tuples

    def enc_para_subword(self, lines_lat: list[list[str]], k1: int, k2: int) -> list[list[str]]:
        """Encode paragraph of Latin word lines into `P|M|E` sub-word tokens + header `pl[0][0]`."""
        out = []
        for li, ln in enumerate(lines_lat):
            row: list[str] = []
            prev_y = False
            if li == 0:
                hdr = self._make_key_header(k1, k2)
                row.append(hdr)
                prev_y = hdr.endswith("y")
            for w in ln:
                for is_start, pref, mid, tail in self._segment_word_sub(w):
                    ptbl = self.p_after_y if prev_y else self.p_after_nony
                    # Slot 0 = (is_start=1, pref="") — most frequent -> hits seam `qo` / `""`
                    p_slot = (0 if is_start else 4) + self.sub_pref_to_id[pref]
                    c_idx = self._shift_idx(self.sub_chunk_to_idx[mid], k1, k2)
                    e = ENDS_18[self.sub_tail_to_id[tail]]
                    tok = ptbl[p_slot] + self.stem_pool[c_idx] + e
                    row.append(tok)
                    prev_y = tok.endswith("y")
            out.append(row)
        return out

    def dec_para_subword(self, lines_ct: list[list[str]]) -> list[list[str]]:
        k1, k2 = self._read_key_header(lines_ct[0][0])
        out = []
        for li, ln in enumerate(lines_ct):
            words: list[str] = []
            prev_y = False
            start_j = 0
            if li == 0:
                prev_y = ln[0].endswith("y")
                start_j = 1
            for tok in ln[start_j:]:
                p, m, e = morph_pme_split(tok)
                inv_p = self.inv_p_after_y if prev_y else self.inv_p_after_nony
                p_slot = inv_p[p]
                is_start = 1 if p_slot < 4 else 0
                pref = SUB_PREFS_4[p_slot % 4]
                mid_idx = self._unshift_idx(self.stem_pool_inv[m], k1, k2)
                mid = self.sub_chunk_list[mid_idx]
                tail = self.end18_to_subtail[e]
                piece = pref + mid + tail
                if is_start or not words:
                    words.append(piece)
                else:
                    words[-1] += piece
                prev_y = tok.endswith("y")
            out.append(words)
        return out

    def verify_rt(self, n_msg: int = 200) -> None:
        print("\n=== PART 2.1: ROUND-TRIP VERIFICATION (200 AUTHENTIC 15th-c LATIN MESSAGES EACH) ===")
        rng = random.Random(SEED + 77)
        msgs = []
        pos = 0
        for _ in range(n_msg):
            msgs.append([self.lat_slice[pos : pos + 7], self.lat_slice[pos + 7 : pos + 14]])
            pos += 14

        for name, enc_fn, dec_fn in (
            (
                "PARA_REKEY_CORE_SEAM",
                lambda m: self.enc_para_core_seam(m, rng.randrange(17), rng.randrange(17)),
                self.dec_para_core_seam,
            ),
            (
                "PARA_REKEY_CYCLE_PE",
                lambda m: self.enc_para_cycle_pe(m, rng.randrange(17), rng.randrange(17)),
                self.dec_para_cycle_pe,
            ),
            (
                "PARA_REKEY_SUBWORD_PME",
                lambda m: self.enc_para_subword(m, rng.randrange(17), rng.randrange(17)),
                self.dec_para_subword,
            ),
        ):
            ok, tot = harness.verify_round_trip(enc_fn, dec_fn, msgs)
            ex = enc_fn(msgs[0])[0][:5]
            print(f"  {name:<24}: {ok}/{tot} EXACT RT | sample={ex}")

        # Verify `FOLIO_REKEY_CORE_SEAM` on 200 multi-paragraph folios (2 paras x 2 lines each)
        fol_msgs = [[msgs[i], msgs[(i + 1) % n_msg]] for i in range(n_msg)]
        ok_f, tot_f = harness.verify_round_trip(
            lambda fm: self.enc_folio_core_seam(fm, rng.randrange(17), rng.randrange(17)),
            self.dec_folio_core_seam,
            fol_msgs,
        )
        ex_f = self.enc_folio_core_seam(fol_msgs[0], 5, 11)[0][0][:5]
        print(f"  {'FOLIO_REKEY_CORE_SEAM':<24}: {ok_f}/{tot_f} EXACT RT (multi-para folios) | sample={ex_f}")

    def generate_corpus(
        self,
        b_by_fol: dict[str, list[list[list[str]]]],
        mode: str,
        seed: int = SEED + 505,
    ) -> tuple[dict[str, list[list[list[str]]]], float]:
        """
        Encode authentic 15th-century Latin sequentially into Currier B's exact
        `(folio, paragraph, line_len)` geometry. Every generated paragraph/folio is
        strictly reversible back to the consumed Latin stream.
        """
        rng = random.Random(seed)
        n_lat = len(self.lat_slice)
        wpos = 0
        lat_consumed = 0
        ct_emitted = 0

        def next_w() -> str:
            nonlocal wpos, lat_consumed
            if wpos >= n_lat:
                wpos = 0
            w = self.lat_slice[wpos]
            wpos += 1
            lat_consumed += 1
            return w

        def take_line_core(target_ct: int) -> list[str]:
            buf: list[str] = []
            emitted = 0
            while emitted < target_ct:
                w = next_w()
                buf.append(w)
                if w in self.func15_set:
                    if wpos < n_lat and self.lat_slice[wpos] not in self.func15_set:
                        buf.append(next_w())
                emitted += 1
            return buf

        out: dict[str, list[list[list[str]]]] = {}
        if mode in ("PARA_REKEY_CORE_SEAM", "PARA_REKEY_CYCLE_PE"):
            cycle_pe = mode == "PARA_REKEY_CYCLE_PE"
            for fol, paras in sorted(b_by_fol.items()):
                f_paras = []
                for para in paras:
                    k1, k2 = rng.randrange(17), rng.randrange(17)
                    lat_lines = []
                    for li, ln in enumerate(para):
                        need = max(0, len(ln) - (1 if li == 0 else 0))
                        lat_lines.append(take_line_core(need))
                    ct_lines = self._enc_block_core_seam(lat_lines, k1, k2, include_header=True, cycle_pe=cycle_pe)
                    for cl, rl in zip(ct_lines, para):
                        assert len(cl) == len(rl), f"{mode} len mismatch {len(cl)} != {len(rl)}"
                        ct_emitted += len(cl)
                    f_paras.append(ct_lines)
                out[fol] = f_paras
        elif mode == "FOLIO_REKEY_CORE_SEAM":
            for fol, paras in sorted(b_by_fol.items()):
                k1, k2 = rng.randrange(17), rng.randrange(17)
                f_paras_lat = []
                for pi, para in enumerate(paras):
                    lat_lines = []
                    for li, ln in enumerate(para):
                        need = max(0, len(ln) - (1 if (pi == 0 and li == 0) else 0))
                        lat_lines.append(take_line_core(need))
                    f_paras_lat.append(lat_lines)
                f_paras_ct = self.enc_folio_core_seam(f_paras_lat, k1, k2)
                for p_ct, p_rl in zip(f_paras_ct, paras):
                    for cl, rl in zip(p_ct, p_rl):
                        assert len(cl) == len(rl)
                        ct_emitted += len(cl)
                out[fol] = f_paras_ct
        elif mode == "PARA_REKEY_SUBWORD_PME":
            # Stream sub-word tuples into exact Currier B line lengths (reversible per paragraph!)
            tup_buf: collections.deque[tuple[int, str, str, str]] = collections.deque()

            def pop_sub_tuples(n_need: int) -> list[tuple[int, str, str, str]]:
                res = []
                while len(res) < n_need:
                    if not tup_buf:
                        w = next_w()
                        for t in self._segment_word_sub(w):
                            tup_buf.append(t)
                    res.append(tup_buf.popleft())
                return res

            for fol, paras in sorted(b_by_fol.items()):
                f_paras = []
                for para in paras:
                    k1, k2 = rng.randrange(17), rng.randrange(17)
                    ct_lines = []
                    for li, ln in enumerate(para):
                        row: list[str] = []
                        prev_y = False
                        need = len(ln)
                        if li == 0:
                            hdr = self._make_key_header(k1, k2)
                            row.append(hdr)
                            prev_y = hdr.endswith("y")
                            need = max(0, need - 1)
                        for is_start, pref, mid, tail in pop_sub_tuples(need):
                            ptbl = self.p_after_y if prev_y else self.p_after_nony
                            p_slot = (0 if is_start else 4) + self.sub_pref_to_id[pref]
                            c_idx = self._shift_idx(self.sub_chunk_to_idx[mid], k1, k2)
                            e = ENDS_18[self.sub_tail_to_id[tail]]
                            tok = ptbl[p_slot] + self.stem_pool[c_idx] + e
                            row.append(tok)
                            prev_y = tok.endswith("y")
                        assert len(row) == len(ln)
                        ct_emitted += len(row)
                        ct_lines.append(row)
                    f_paras.append(ct_lines)
                out[fol] = f_paras
        else:
            raise ValueError(mode)

        return out, lat_consumed / max(1, ct_emitted)


# ======================================================================================
# 9-WALL BENCHMARK & LAG/V0..V5 EVALUATORS (EXACT W2 DEFINITIONS)
# ======================================================================================

def mi_bits(pairs: list[tuple]) -> float:
    n = len(pairs)
    if n < 2:
        return 0.0
    cx = collections.Counter()
    cy = collections.Counter()
    cxy = collections.Counter()
    for x, y in pairs:
        cx[x] += 1
        cy[y] += 1
        cxy[(x, y)] += 1
    inv = 1.0 / n
    return sum((c * inv) * math.log2((c * n) / (cx[x] * cy[y])) for (x, y), c in cxy.items())


def char_h2(words: list[str]) -> float:
    c1 = collections.Counter()
    c2 = collections.Counter()
    tot = 0
    for w in words:
        s = "^" + w + "$"
        for a, b in zip(s, s[1:]):
            c1[a] += 1
            c2[(a, b)] += 1
            tot += 1
    return -sum((v / tot) * math.log2(v / c1[a]) for (a, b), v in c2.items()) if tot > 1 else 0.0


def eval_ep_asym(by_fol: dict[str, list[list[list[str]]]]) -> tuple[float, float, float]:
    ep_p, pe_p = [], []
    for ps in by_fol.values():
        for p in ps:
            for ln in p:
                for a, b in zip(ln, ln[1:]):
                    ep_p.append((a[-1], b[0]))
                    pe_p.append((a[0], b[-1]))
    ep = 1000.0 * mi_bits(ep_p)
    pe = 1000.0 * mi_bits(pe_p)
    return ep, pe, ep / max(0.5, pe)


def eval_9_walls(by_fol: dict[str, list[list[list[str]]]], label: str, n_perm: int = 20) -> dict[str, float]:
    rng = random.Random(SEED + (hash(label) & 0xFFFF))
    all_w = [w for ps in by_fol.values() for p in ps for ln in p for w in ln]
    n_tot = len(all_w)
    wc = collections.Counter(all_w)

    h2 = char_h2(all_w)
    ttr_chunks = [len(set(all_w[i : i + 1000])) / 1000.0 for i in range(0, n_tot - 1000, 1000)]
    ttr1k = statistics.fmean(ttr_chunks) if ttr_chunks else 0.0
    hapax = sum(1 for c in wc.values() if c == 1) / max(1, len(wc))
    H_w = -sum((c / n_tot) * math.log2(c / n_tot) for c in wc.values())
    in_mi = 1000.0 * mi_bits([((probes.pme_split(w)[1], probes.e_cls(w)), fine_end(w)) for w in all_w])
    ep_mb, pe_mb, ep_rat = eval_ep_asym(by_fol)

    bg_seen = collections.Counter()
    for ps in by_fol.values():
        for p in ps:
            for ln in p:
                for a, b in zip(ln, ln[1:]):
                    bg_seen[(a, b)] += 1
    tot_bg = sum(bg_seen.values())
    rep_bg = sum(c for c in bg_seen.values() if c >= 2) / max(1, tot_bg)
    sh_bg_c = collections.Counter()
    for ps in by_fol.values():
        fw = [w for p in ps for ln in p for w in ln]
        rng.shuffle(fw)
        idx = 0
        for p in ps:
            for ln in p:
                ln_s = fw[idx : idx + len(ln)]
                idx += len(ln)
                for a, b in zip(ln_s, ln_s[1:]):
                    sh_bg_c[(a, b)] += 1
    r3_exc = rep_bg - (sum(c for c in sh_bg_c.values() if c >= 2) / max(1, tot_bg))

    body_c = collections.Counter(body_key(w) for w in all_w)
    top30_b = {b for b, _ in body_c.most_common(30)}
    top30_w = {w for w, _ in wc.most_common(30)}

    def count_pb_ib(fp_dict):
        pb_ex = pb_bd = ib = 0
        for ps in fp_dict.values():
            if len(ps) < 2:
                continue
            for p in ps:
                ws = [w for ln in p for w in ln]
                ce = collections.Counter(w for w in ws if w not in top30_w)
                for c in ce.values():
                    if c >= 2:
                        pb_ex += c * (c - 1) // 2
                cb = collections.Counter(body_key(w) for w in ws if body_key(w) not in top30_b)
                for c in cb.values():
                    if c >= 2:
                        pb_bd += c * (c - 1) // 2
                st_ends = collections.defaultdict(collections.Counter)
                for w in ws:
                    st, fe = stem_and_end_b(w)
                    if len(st) >= 2 and st not in top30_b:
                        st_ends[st][fe] += 1
                for ec_d in st_ends.values():
                    if len(ec_d) >= 2:
                        vals = list(ec_d.values())
                        ts = sum(vals)
                        ib += (ts * (ts - 1) // 2) - sum(v * (v - 1) // 2 for v in vals)
        return pb_ex, pb_bd, ib

    obs_ex, obs_bd, obs_ib = count_pb_ib(by_fol)
    ex_n, bd_n, ib_n = [], [], []
    for _ in range(n_perm):
        sh_f = {}
        for fol, ps in by_fol.items():
            fw = [w for p in ps for ln in p for w in ln]
            rng.shuffle(fw)
            idx = 0
            nps = []
            for p in ps:
                np_ = sum(len(ln) for ln in p)
                nps.append([fw[idx : idx + np_]])
                idx += np_
            sh_f[fol] = nps
        a, b, c = count_pb_ib(sh_f)
        ex_n.append(a)
        bd_n.append(b)
        ib_n.append(c)
    pb_ex_r = obs_ex / max(1.0, statistics.fmean(ex_n))
    pb_ex_z = (obs_ex - statistics.fmean(ex_n)) / max(1e-9, statistics.stdev(ex_n))
    pb_bd_r = obs_bd / max(1.0, statistics.fmean(bd_n))
    pb_bd_z = (obs_bd - statistics.fmean(bd_n)) / max(1e-9, statistics.stdev(bd_n))
    ib_r = obs_ib / max(1.0, statistics.fmean(ib_n))
    ib_z = (obs_ib - statistics.fmean(ib_n)) / max(1e-9, statistics.stdev(ib_n))

    # XFolComp (body_key, 2-opt)
    para_bodies = []
    for fol, ps in sorted(by_fol.items()):
        for p in ps:
            body_lns = p[1:] if len(p) > 1 else p
            bs = {body_key(w) for ln in body_lns for w in ln if body_key(w) not in top30_b}
            para_bodies.append((fol, bs))
    pdf = collections.Counter()
    for _, bset in para_bodies:
        for b in bset:
            pdf[b] += 1
    rare_b = {b for b, c in pdf.items() if c >= 2}
    pf = [(fol, bset & rare_b) for fol, bset in para_bodies]

    def xfc(p_list):
        ss = 0
        np_ = len(p_list)
        for i in range(np_):
            fi, bi = p_list[i]
            if not bi:
                continue
            for j in range(i + 1, np_):
                fj, bj = p_list[j]
                if fi != fj and bj:
                    k = (bi & bj).bit_count()
                    if k >= 2:
                        ss += k * (k - 1) // 2
        return ss

    t_to_bit = {b: (1 << idx) for idx, b in enumerate(sorted(rare_b))}
    pf_bits = []
    for fol, bset in pf:
        m = 0
        for b in bset:
            m |= t_to_bit[b]
        pf_bits.append((fol, m))
    obs_xf = xfc(pf_bits)
    fol_idx = collections.defaultdict(list)
    for idx, (fol, _) in enumerate(pf):
        fol_idx[fol].append(idx)
    xf_null = []
    for _ in range(18):
        pf_sh = [(fol, set(bs)) for fol, bs in pf]
        for fol, idxs in fol_idx.items():
            if len(idxs) < 2:
                continue
            edges = [(i, b) for i in idxs for b in pf_sh[i][1]]
            ne = len(edges)
            if ne < 4:
                continue
            for _s in range(ne * 2):
                a = rng.randrange(ne)
                b = rng.randrange(ne)
                p1, w1 = edges[a]
                p2, w2 = edges[b]
                if p1 == p2 or w1 == w2 or w2 in pf_sh[p1][1] or w1 in pf_sh[p2][1]:
                    continue
                pf_sh[p1][1].remove(w1)
                pf_sh[p1][1].add(w2)
                pf_sh[p2][1].remove(w2)
                pf_sh[p2][1].add(w1)
                edges[a] = (p1, w2)
                edges[b] = (p2, w1)
        sh_bits = []
        for fol, bs in pf_sh:
            m = 0
            for t in bs:
                m |= t_to_bit[t]
            sh_bits.append((fol, m))
        xf_null.append(xfc(sh_bits))
    xf_z = (obs_xf - statistics.fmean(xf_null)) / max(1e-9, statistics.stdev(xf_null))

    print(
        f"  {label:<24} | h2={h2:.2f}b | TTR={ttr1k:.3f} Hap={100*hapax:4.1f}% H={H_w:5.2f} inMI={in_mi:4.0f} | "
        f"R3={100*r3_exc:+5.2f}pp | XFol={xf_z:+5.1f} | "
        f"PB_ex={pb_ex_r:.2f}x({pb_ex_z:+5.1f}) PB_bd={pb_bd_r:.2f}x({pb_bd_z:+5.1f}) | "
        f"IB={ib_r:.2f}x({ib_z:+5.1f}) | EP={ep_mb:4.0f}/{pe_mb:3.0f}({ep_rat:.1f}x)"
    )
    return {
        "h2": h2, "ttr1k": ttr1k, "hapax": hapax, "H_w": H_w, "in_mi": in_mi,
        "r3": r3_exc, "xfol_z": xf_z, "pb_ex": pb_ex_r, "pb_bd": pb_bd_r, "ib": ib_r,
        "ep": ep_mb, "pe": pe_mb, "ep_rat": ep_rat,
    }


def eval_model_lag_profile(
    by_fol: dict[str, list[list[list[str]]]],
    label: str,
    n_perm: int = 30,
    seed: int = SEED + 606,
) -> None:
    """Evaluate `V0/V4/V5` & 4-way (`EXACT, DIFF_P, DIFF_E, DIFF_PE`) at `ALL`, `LAG1`, `LAG>=2`, `LAG>=3` on `BODY_ONLY pl[1:]`."""
    rng = random.Random(seed)
    views = ("V0_EXACT", "V4_CORE_ONLY", "V5_STRIP_PE_RARE")
    vmap, ksets = build_global_keep_sets(by_fol, views)
    all_raw = {w for ps in by_fol.values() for p in ps for ln in p for w in ln}
    pme_map = {w: morph_pme_split(w) for w in all_raw}
    ids = [dict() for _ in range(6)]

    def gid(d: dict, k: str) -> int:
        v = d.get(k)
        if v is None:
            v = len(d) + 1
            d[k] = v
        return v

    k0, k4, k5 = ksets["V0_EXACT"], ksets["V4_CORE_ONLY"], ksets["V5_STRIP_PE_RARE"]
    m0, m4, m5 = vmap["V0_EXACT"], vmap["V4_CORE_ONLY"], vmap["V5_STRIP_PE_RARE"]
    tok_pack = {}
    for w in all_raw:
        pr, _, en = pme_map[w]
        tok_pack[w] = (
            gid(ids[0], m0[w]) if m0[w] in k0 else 0,
            gid(ids[1], m4[w]) if m4[w] in k4 else 0,
            gid(ids[2], m5[w]) if m5[w] in k5 else 0,
            gid(ids[3], w),
            gid(ids[4], pr),
            gid(ids[5], en),
        )

    fol_data = []
    for fol in sorted(by_fol):
        ps = [p[1:] for p in by_fol[fol] if len(p) > 1]
        ps = [p for p in ps if p]
        if len(ps) < 2:
            continue
        shapes = [[len(ln) for ln in p] for p in ps]
        flat = [tok_pack[w] for p in ps for ln in p for w in ln]
        fol_data.append((shapes, flat))

    def measure(items):
        # 0=ALL, 1=LAG1, 2=LAG>=2, 3=LAG>=3
        c0 = [0, 0, 0, 0]
        c4 = [0, 0, 0, 0]
        c5 = [0, 0, 0, 0]
        s4 = [[0, 0, 0, 0] for _ in range(4)]
        for shapes, flat in items:
            pos = 0
            for l_lens in shapes:
                g0: dict[int, list[int]] = {}
                g4: dict[int, list[tuple[int, int, int, int]]] = {}
                g5: dict[int, list[int]] = {}
                for li, L in enumerate(l_lens):
                    for _ in range(L):
                        a0, a4, a5, aw, ap, ae = flat[pos]
                        pos += 1
                        if a0:
                            g0.setdefault(a0, []).append(li)
                        if a4:
                            g4.setdefault(a4, []).append((li, aw, ap, ae))
                        if a5:
                            g5.setdefault(a5, []).append(li)
                for lst in g0.values():
                    k = len(lst)
                    for i in range(k):
                        li1 = lst[i]
                        for j in range(i + 1, k):
                            lag = lst[j] - li1
                            c0[0] += 1
                            if lag == 1:
                                c0[1] += 1
                            elif lag >= 2:
                                c0[2] += 1
                                if lag >= 3:
                                    c0[3] += 1
                for lst4 in g4.values():
                    k = len(lst4)
                    for i in range(k):
                        li1, aw1, ap1, ae1 = lst4[i]
                        for j in range(i + 1, k):
                            li2, aw2, ap2, ae2 = lst4[j]
                            lag = li2 - li1
                            q = 0 if aw1 == aw2 else (1 if (ap1 != ap2 and ae1 == ae2) else (2 if (ap1 == ap2 and ae1 != ae2) else 3))
                            c4[0] += 1
                            s4[0][q] += 1
                            if lag == 1:
                                c4[1] += 1
                                s4[1][q] += 1
                            elif lag >= 2:
                                c4[2] += 1
                                s4[2][q] += 1
                                if lag >= 3:
                                    c4[3] += 1
                                    s4[3][q] += 1
                for lst5 in g5.values():
                    k = len(lst5)
                    for i in range(k):
                        li1 = lst5[i]
                        for j in range(i + 1, k):
                            lag = lst5[j] - li1
                            c5[0] += 1
                            if lag == 1:
                                c5[1] += 1
                            elif lag >= 2:
                                c5[2] += 1
                                if lag >= 3:
                                    c5[3] += 1
        return c0, c4, c5, s4

    o0, o4, o5, os4 = measure(fol_data)
    n0 = [[] for _ in range(4)]
    n4 = [[] for _ in range(4)]
    n5 = [[] for _ in range(4)]
    ns4 = [[[] for _ in range(4)] for _ in range(4)]
    for _ in range(n_perm):
        sh = []
        for shapes, flat in fol_data:
            fl = list(flat)
            rng.shuffle(fl)
            sh.append((shapes, fl))
        a0, a4, a5, as4 = measure(sh)
        for bi in range(4):
            n0[bi].append(a0[bi])
            n4[bi].append(a4[bi])
            n5[bi].append(a5[bi])
            for q in range(4):
                ns4[bi][q].append(as4[bi][q])

    print(f"\n  [BODY_ONLY LAG PROFILE: {label}] (types: V0={len(k0)}, V4={len(k4)}, V5={len(k5)})")
    for bi, bn in enumerate(("ALL", "LAG1", "LAG>=2", "LAG>=3")):
        mu0 = statistics.fmean(n0[bi])
        mu4 = statistics.fmean(n4[bi])
        mu5 = statistics.fmean(n5[bi])
        pb0 = o0[bi] / max(1e-9, mu0)
        pb4 = o4[bi] / max(1e-9, mu4)
        pb5 = o5[bi] / max(1e-9, mu5)
        r0s = [x / max(1e-9, mu0) for x in n0[bi]]
        d4 = pb4 - pb0
        p4 = sum(1 for j in range(n_perm) if (n4[bi][j] / max(1e-9, mu4) - r0s[j]) >= d4)
        s4_r = [os4[bi][q] / max(1e-9, statistics.fmean(ns4[bi][q])) for q in range(4)]
        print(
            f"    {bn:<7} | V0={pb0:.3f}x({o0[bi]:4d}/{mu0:5.1f}) "
            f"| V4={pb4:.3f}x({o4[bi]:4d}/{mu4:5.1f},d={d4:+.3f}x,p={p4:2d}/{n_perm}) "
            f"| V5={pb5:.3f}x({o5[bi]:4d}/{mu5:5.1f}) "
            f"| 4w: EX={s4_r[0]:.2f} DP={s4_r[1]:.2f} DE={s4_r[2]:.2f} DPE={s4_r[3]:.2f}"
        )


# ======================================================================================
# MAIN
# ======================================================================================

def main() -> None:
    t0 = time.time()
    print("=== ASTROLAB LAB W3: VERTICAL DIRECTIONALITY, SPATIAL SCALE LADDER & RE-KEYED LATIN WHEELS ===")
    b_zl, meta_zl = load_b_paras_and_meta("zl")
    b_it, meta_it = load_b_paras_and_meta("it")
    lat_words = load_latin_words_authentic()
    print(
        f"Loaded B_ZL={len(b_zl)} fols, B_IT={len(b_it)} fols, "
        f"authentic 15th-c Latin={len(lat_words)} words (Egerton 747 + Trotula + De Balneis)"
    )

    views_core = ("V0_EXACT", "V4_CORE_ONLY", "V5_STRIP_PE_RARE")

    # ------------------------------------------------------------------
    # PART 1: VERTICAL DIRECTIONALITY & 6-LEVEL SPATIAL SCALE LADDER
    # ------------------------------------------------------------------
    print("\n" + "=" * 100)
    print("=== PART 1: VERTICAL DIRECTIONALITY, VERTICAL-BIN NULL & SPATIAL SCALE LADDER (`ZL` & `IT`) ===")
    for rname, corp, meta in (("CURRIER_B_ZL", b_zl, meta_zl), ("CURRIER_B_IT", b_it, meta_it)):
        vmap, ksets = build_global_keep_sets(corp, views_core)
        print(f"\n--- PART 1.1: TOP-TO-BOTTOM VERTICAL DRIFT & VERTICAL-BIN NULL ({rname}) ---")
        audit_vertical_directionality(corp, ksets["V4_CORE_ONLY"], rname, n_flip=500)
        eval_vertical_bin_null_lag3(corp, vmap, ksets, rname, n_perm=60)

        print(f"\n--- PART 1.2: 6-LEVEL SPATIAL SCALE LADDER ({rname}, BODY_ONLY pl[1:]) ---")
        lad_all = compute_spatial_scale_ladder(corp, meta, vmap, ksets, body_only=True)
        print_spatial_ladder(f"{rname} ALL_B BODY_ONLY", lad_all, show_s6=True)
        eval_spatial_ladder_nulls(corp, meta, vmap, ksets, rname, n_perm=60)

        # Single-hand pure sections (zero hand/section confounding!)
        for sec in ("BALNEO", "STARS"):
            lad_sec = compute_spatial_scale_ladder(corp, meta, vmap, ksets, body_only=True, section_filter=sec)
            print_spatial_ladder(f"{rname} {sec} ONLY (single-hand)", lad_sec, show_s6=False)

    # ------------------------------------------------------------------
    # PART 2: 4 REVERSIBLE (200/200 RT) RE-KEYED 15th-c LATIN ENCODERS
    # ------------------------------------------------------------------
    print("\n" + "=" * 100)
    print("=== PART 2: 4 REVERSIBLE (200/200 RT) 15th-c LATIN PER-PARA & PER-FOLIO RE-KEYED WHEELS ===")
    lab = LatinRekeyWheelLab(b_zl, lat_words, band_size=17)
    lab.verify_rt(n_msg=200)

    print("\n=== PART 2.2: 9-WALL ENVELOPE + E->P SEAM (REAL B vs 4 RE-KEYED LATIN MODELS) ===")
    eval_9_walls(b_zl, "REAL_CURRIER_B_ZL", n_perm=20)
    eval_9_walls(b_it, "REAL_CURRIER_B_IT", n_perm=20)

    modes = (
        "PARA_REKEY_CORE_SEAM",
        "PARA_REKEY_CYCLE_PE",
        "FOLIO_REKEY_CORE_SEAM",
        "PARA_REKEY_SUBWORD_PME",
    )
    syn_models: dict[str, dict[str, list[list[list[str]]]]] = {}
    for mode in modes:
        corp, ratio = lab.generate_corpus(b_zl, mode)
        syn_models[mode] = corp
        eval_9_walls(corp, mode, n_perm=20)
        print(f"    -> {mode}: Latin-words / Voynich-tokens = {ratio:.3f}x")

    print("\n=== PART 2.3: BODY_ONLY LAG>=3 V0/V4/V5 & 4-WAY PROFILE OF RE-KEYED LATIN MODELS ===")
    for mode in modes:
        eval_model_lag_profile(syn_models[mode], mode, n_perm=30)

    print("\n=== PART 2.4: SPATIAL SCALE LADDER COMPARISON (4 RE-KEYED LATIN MODELS, BODY_ONLY) ===")
    for mode in modes:
        corp = syn_models[mode]
        vm, ks = build_global_keep_sets(corp, views_core)
        lad_m = compute_spatial_scale_ladder(corp, meta_zl, vm, ks, body_only=True)
        print_spatial_ladder(f"{mode} ALL_B BODY_ONLY", lad_m, show_s6=True)

    print(f"\nDone in {time.time() - t0:.1f}s.")


if __name__ == "__main__":
    main()
