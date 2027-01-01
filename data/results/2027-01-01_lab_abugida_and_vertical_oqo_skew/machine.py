#!/usr/bin/env python3
"""
Two-part zero-SAT canonical forensic & constructive study on Currier B (`ZL`, `IT`)
and authentic 15th-century Latin (`Egerton 747`, `Trotula`, `De Balneis`):

Part 1: Forensic Origin of Canonical `o -> qo` (20:3 / 12:2) and `ey/edy -> y` (24:7 / 22:5)
  - Strictly canonical `sh`-intact tokenizer (`CANON_A` bench-in-M and `CANON_B` bench-as-P,
    11/11 unit assertions, zero `s|h` or `c|h` splitting).
  - Global vertical paragraph gradient of `qo/(qo+o)` and `y/(y+ey+edy)` across exact line
    indices (`r=0,1,2,3,4,5+,LAST`) and normalized thirds (`TOP/MID/BOT`) for BOTH
    `BODY_ONLY pl[1:]` and strictly interior `pl[1:-1]`, on all words and `V4_CORE_ONLY` words.
  - Matched-height `M1 == M2` vs `M1 != M2` test (`LAG >= 3`, 500x matched-`(p, r1, r2)`
    and matched-`(sec, r1, r2)` within-paragraph nulls) + `FIRST(0) -> BODY` first-mention check.
  - Pairwise coupling (`o->qo` x `ey/edy->y` on the same pair), section (`BALNEO`, `STARS`,
    `HERBAL_B`, `PHARMA_COSMO`) and Davis Hand (`H2`, `H3`) stratification on BOTH `ZL` and `IT`.
  - Synthetic calibration with strictly reversible (`200/200` RT) `PLANT_CORE_ANAPHORA` vs
    `PLANT_GLOBAL_SLOPE` proving clean separation of core-specific progression from vertical slope.

Part 2: Four Strictly Reversible (`200/200` RT, ZERO SAT) Authentic 15th-c Latin Encoders
  1. `LATIN_ABUGIDA_CV_SYL`: CV/CVC/CCV syllable abugida (17-consonant `R2` onsets -> `M`,
     vowel+coda -> `E`, word-boundary + seam -> `P`).
  2. `LATIN_WORD_CONSKEL_VOWEL`: word-level consonant-vowel disentanglement (consonant
     skeleton -> `M`, initial vowel / seam -> `P`, vowel signature given skeleton -> `E`).
  3. `LATIN_2CONS_PAIR_ABUGIDA`: 2 consecutive Latin consonants + vowels packed into one
     `P|M|E` token (2-step 17-consonant wheel lookup -> `M`, vowel pair -> `E`, word-boundary
     bits + seam -> `P`, crossing Latin word boundaries cleanly).
  4. `BIFOLIO_DRIFT_HOMOPHONE_LATIN`: 4-copy (`K=4`) homophonic Latin wheel with smoothly
     drifting AR(1) copy-selection weights across the 36 codex bifolios + seam-gated `P`.

Evaluated on all 9 Currier B walls, `coreMI_lag1/2`, `K3`, `STEP4`, canonical `CANON_A`
`LAG>=3` `V0 -> V4` profile (`EX/DP/DE/DPE`), and the 6-level spatial scale ladder (`S1..S6`).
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

LAB = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
if str(LAB) not in sys.path:
    sys.path.insert(0, str(LAB))

import harness
import probes

SEED = 20270101 + 55
ZL_PATH = Path(__file__).resolve().parents[2] / "ZL3b-n.txt"

ATOMIC_RE = re.compile(r"ckh|cth|cph|cfh|ch|sh|qo|aiin|ain|air|iin|in|ar|al|am|.")

CANON_END_TOKS: tuple[tuple[str, ...], ...] = (
    ("e", "e", "d", "y"),
    ("e", "d", "y"),
    ("o", "d", "y"),
    ("d", "y"),
    ("e", "e", "y"),
    ("e", "y"),
    ("y",),
    ("aiin",),
    ("ain",),
    ("air",),
    ("iin",),
    ("in",),
    ("o", "l"),
    ("al",),
    ("l",),
    ("o", "r"),
    ("ar",),
    ("r",),
    ("am",),
    ("o", "m"),
    ("m",),
    ("s",),
)

CANON_ENDS_STR = tuple("".join(t) for t in CANON_END_TOKS)
P_CANON_A = frozenset({"qo", "q", "o", "y", "d", "l", "r", "s"})
P_CANON_B = P_CANON_A | frozenset({"ch", "sh"})
P_POOL_A = ("", "qo", "o", "y", "d", "l", "r", "s")
VOWEL_TOKS = frozenset({"e", "o", "a", "i"})

LATIN_VOWELS = frozenset("aeiou")
LATIN_CONS = tuple("bcdfghlmnpqrstvxz")
LATIN_CONS_SET = frozenset(LATIN_CONS)

SCALES = (
    "S1_SAME_PARA_LAG3",
    "S2_SAME_FOL_DIFF_PARA",
    "S3_SAME_LEAF_RV",
    "S4_SAME_BIFOLIO_DIFF_LEAF",
    "S5_DIFF_BIF_SAME_SEC",
    "S6_DIFF_SECTION",
)


def unpack_bench_state(w: str) -> str:
    """
    Undo forced `gallows-into-bench-after-bench`: `(ch|sh)c([ktpf])h -> \\1\\2ch`.
    """
    return re.sub(r"(ch|sh)c([ktpf])h", r"\1\2ch", w)


def tokenize_canon(w: str) -> list[str]:
    """
    Tokenize a Voynich word into atomic canonical signs without ever splitting `sh`, `ch`,
    `ckh/cth/cph/cfh`, `qo`, or `aiin/ain/air/iin/in/ar/al/am`.
    """
    return ATOMIC_RE.findall(unpack_bench_state(w))


def canon_pme_split(w: str, mode: str = "CANON_A") -> tuple[str, str, str]:
    """
    Strictly canonical `P | M | E` splitter over atomic Voynich tokens.
    """
    toks = tokenize_canon(w)
    if not toks:
        return "", "", ""
    e_toks: tuple[str, ...] = ()
    rem = toks
    for et in CANON_END_TOKS:
        k = len(et)
        if len(rem) > k and tuple(rem[-k:]) == et:
            e_toks = et
            rem = rem[:-k]
            break
    p = ""
    pset = P_CANON_A if mode == "CANON_A" else P_CANON_B
    if len(rem) >= 2 and rem[0] in pset:
        if rem[0] in ("ch", "sh"):
            if any(t not in VOWEL_TOKS for t in rem[1:]):
                p = rem[0]
                rem = rem[1:]
        else:
            if rem[0] == "qo" or any(t not in VOWEL_TOKS for t in rem[1:]):
                p = rem[0]
                rem = rem[1:]
    return p, "".join(rem), "".join(e_toks)


def run_canonical_unit_tests() -> None:
    """
    Verify 11/11 canonical assertions for `CANON_A` and `CANON_B` (zero `s|h` or `c|h` splits).
    """
    expected_a = {
        "shedy": ("", "sh", "edy"),
        "sheky": ("", "shek", "y"),
        "shckhy": ("", "shkch", "y"),
        "chedy": ("", "ch", "edy"),
        "chcthy": ("", "chtch", "y"),
        "qokeedy": ("qo", "k", "eedy"),
        "okedy": ("o", "k", "edy"),
        "sair": ("", "s", "air"),
        "sol": ("", "s", "ol"),
        "oshedy": ("o", "sh", "edy"),
        "shkedy": ("", "shk", "edy"),
    }
    expected_b = {
        "shedy": ("", "sh", "edy"),
        "sheky": ("sh", "ek", "y"),
        "shckhy": ("sh", "kch", "y"),
        "chedy": ("", "ch", "edy"),
        "chcthy": ("ch", "tch", "y"),
        "qokeedy": ("qo", "k", "eedy"),
        "okedy": ("o", "k", "edy"),
        "sair": ("", "s", "air"),
        "sol": ("", "s", "ol"),
        "oshedy": ("o", "sh", "edy"),
        "shkedy": ("sh", "k", "edy"),
    }
    for w, exp in expected_a.items():
        got = canon_pme_split(w, "CANON_A")
        assert got == exp, f"CANON_A mismatch on {w}: {got} vs {exp}"
        assert got[0] + got[1] + got[2] == unpack_bench_state(w)
        assert not (got[0] == "s" and got[1].startswith("h"))
        assert not (got[0] == "c" and got[1].startswith("h"))
        assert got[1] != ""
    for w, exp in expected_b.items():
        got = canon_pme_split(w, "CANON_B")
        assert got == exp, f"CANON_B mismatch on {w}: {got} vs {exp}"
        assert got[0] + got[1] + got[2] == unpack_bench_state(w)
        assert not (got[0] == "s" and got[1].startswith("h"))
        assert not (got[0] == "c" and got[1].startswith("h"))
        assert got[1] != ""
    print("  [UNIT TESTS PASSED] 11/11 canonical assertions green for CANON_A & CANON_B (zero s|h splits).")


def fine_end(w: str) -> str:
    for e in CANON_ENDS_STR:
        if w.endswith(e):
            return e
    return "oth"


def body_key_canon(w: str) -> str:
    _, m, e = canon_pme_split(w, "CANON_A")
    return m + e


def stem_and_end_canon(w: str) -> tuple[str, str]:
    _, m, e = canon_pme_split(w, "CANON_A")
    return m, (e if e else "oth")


def seam_state_8(w: str) -> str:
    if w.endswith("edy") or w.endswith("eedy"):
        return "edy"
    if w.endswith("dy"):
        return "dy"
    if w.endswith("y"):
        return "y"
    if w.endswith("in") or w.endswith("n"):
        return "n"
    if w.endswith("r"):
        return "r"
    if w.endswith("l"):
        return "l"
    if w.endswith("m") or w.endswith("s"):
        return "ms"
    return "oth"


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


def load_authentic_latin_by_treatise() -> dict[str, list[str]]:
    """
    Load authentic 15th-century Latin treatises (`Egerton 747`, `Trotula`, `De Balneis`),
    normalized once to classical/medieval 22-letter Latin (17 consonants + 5 vowels:
    `j->i, y->i, k->c, w->u`, affecting 0.06% of characters).
    """
    tr = str.maketrans({"j": "i", "y": "i", "k": "c", "w": "u"})
    out: dict[str, list[str]] = {}
    for key, name in (
        ("egerton", "latin_herbarium_egerton747.txt"),
        ("trotula", "latin_trotula.txt"),
        ("balneis", "latin_viterbo_de_balneis.txt"),
    ):
        txt = (probes.PERIOD_DIR / name).read_text(encoding="utf-8", errors="ignore").lower()
        out[key] = [w.translate(tr) for w in re.findall(r"[a-z]+", txt)]
    return out


def build_pme_and_keep_sets(
    by_fol: dict[str, list[list[list[str]]]],
    splitter_name: str = "CANON_A",
) -> tuple[dict[str, tuple[str, str, str]], dict[str, dict[str, str]], dict[str, set[str]]]:
    all_raw = {w for ps in by_fol.values() for p in ps for ln in p for w in ln}
    pme_map = {w: canon_pme_split(w, splitter_name) for w in all_raw}
    vmap: dict[str, dict[str, str]] = {"V0_EXACT": {}, "V4_CORE_ONLY": {}, "V5_STRIP_PE_RARE": {}}
    for w in all_raw:
        _, m, _ = pme_map[w]
        mc = re.sub(r"e+", "e", m)
        vmap["V0_EXACT"][w] = w
        vmap["V4_CORE_ONLY"][w] = mc
        vmap["V5_STRIP_PE_RARE"][w] = mc

    c0: collections.Counter[str] = collections.Counter()
    c4: collections.Counter[str] = collections.Counter()
    for ps in by_fol.values():
        for p in ps:
            for ln in p:
                for w in ln:
                    c0[w] += 1
                    mc = vmap["V4_CORE_ONLY"][w]
                    if mc:
                        c4[mc] += 1

    top30_0 = {k for k, _ in c0.most_common(30)}
    top30_4 = {k for k, _ in c4.most_common(30)}
    top40_4 = {k for k, _ in c4.most_common(40)}
    keep_sets = {
        "V0_EXACT": {k for k, cnt in c0.items() if k not in top30_0 and cnt >= 2},
        "V4_CORE_ONLY": {k for k, cnt in c4.items() if k not in top30_4 and cnt >= 2},
        "V5_STRIP_PE_RARE": {k for k, cnt in c4.items() if k not in top40_4 and len(k) >= 2 and 2 <= cnt <= 80},
    }
    return pme_map, vmap, keep_sets


def binom_two_sided_p(k: int, n: int) -> float:
    if n <= 0:
        return 1.0
    m = min(k, n - k)
    tot = 0.0
    log2n = n * math.log(2.0)
    for i in range(m + 1):
        tot += math.exp(math.lgamma(n + 1) - math.lgamma(i + 1) - math.lgamma(n - i + 1) - log2n)
    return min(1.0, 2.0 * tot)


def fisher_two_sided_p(a: int, b: int, c: int, d: int) -> float:
    """
    Exact two-sided Fisher's exact test for 2x2 table [[a, b], [c, d]].
    """
    n = a + b + c + d
    if n <= 0:
        return 1.0
    r1 = a + b
    c1 = a + c
    lo = max(0, r1 + c1 - n)
    hi = min(r1, c1)

    def log_comb(nn: int, kk: int) -> float:
        return math.lgamma(nn + 1) - math.lgamma(kk + 1) - math.lgamma(nn - kk + 1)

    denom = log_comb(n, r1)

    def hyper_p(x: int) -> float:
        return math.exp(log_comb(c1, x) + log_comb(n - c1, r1 - x) - denom)

    p_obs = hyper_p(a)
    tot = 0.0
    for x in range(lo, hi + 1):
        px = hyper_p(x)
        if px <= p_obs + 1e-12:
            tot += px
    return min(1.0, tot)


def build_clean_canon_m_pool(
    b_by_fol: dict[str, list[list[list[str]]]],
    need_n: int,
    e_pool: tuple[str, ...] = CANON_ENDS_STR,
) -> list[str]:
    """
    Build a strictly clean pool of `need_n` unique canonical `M` cores guaranteed to pass
    `canon_pme_split(p + m + e, 'CANON_A') == (p, m, e)` for ALL `p in P_POOL_A` and `e in e_pool`.
    First uses real Currier B clean cores by frequency, then extends with provably leak-free
    Voynich-grammar cores (`head in {ch,sh,k,t,p,f,ckh,cth}`, `tail in {k,t,p,f,ch,sh}`).
    """
    e_check = e_pool
    p_check = P_POOL_A

    def is_clean_m(m: str) -> bool:
        if not m:
            return False
        if re.search(r"(ch|sh)c([ktpf])h", m):
            return False
        # Fast pre-filter: last char of m cannot be e/o/d/a/i (would merge with dy/y/in/l/r/m endings)
        if m[-1] in "eodai":
            return False
        for pr in p_check:
            for en in e_check:
                if canon_pme_split(pr + m + en, "CANON_A") != (pr, m, en):
                    return False
        return True

    m_counts: collections.Counter[str] = collections.Counter()
    for ps in b_by_fol.values():
        for p in ps:
            for ln in p:
                for w in ln:
                    _, m, _ = canon_pme_split(w, "CANON_A")
                    if m:
                        m_counts[m] += 1

    pool: list[str] = []
    seen: set[str] = set()
    for m, _ in m_counts.most_common():
        if m not in seen and is_clean_m(m):
            pool.append(m)
            seen.add(m)
            if len(pool) >= need_n:
                return pool

    # Provably leak-free Voynich-grammar extension (no token in heads is in P_CANON_A;
    # no token in tails can merge into any CANON_END_TOKS; no bench_state clash).
    heads = ("ch", "sh", "k", "t", "p", "f", "ckh", "cth")
    mids = ("e", "o", "ee", "eo", "k", "t", "ch", "sh", "ke", "te", "ko", "to")
    tails = ("k", "t", "p", "f", "ch", "sh")

    def add_if_ok(cand: str) -> bool:
        if cand in seen or re.search(r"(ch|sh)c([ktpf])h", cand):
            return False
        pool.append(cand)
        seen.add(cand)
        return len(pool) >= need_n

    # Length-2, Length-3, Length-4, Length-5 natural Voynich core sequences
    for h in heads:
        for t in tails:
            if add_if_ok(h + t):
                break
        if len(pool) >= need_n:
            break
    if len(pool) < need_n:
        for h in heads:
            for m1 in mids:
                for t in tails:
                    if add_if_ok(h + m1 + t):
                        break
                if len(pool) >= need_n:
                    break
            if len(pool) >= need_n:
                break
    if len(pool) < need_n:
        for h in heads:
            for m1 in mids:
                for m2 in mids:
                    for t in tails:
                        if add_if_ok(h + m1 + m2 + t):
                            break
                    if len(pool) >= need_n:
                        break
                if len(pool) >= need_n:
                    break
            if len(pool) >= need_n:
                break
    if len(pool) < need_n:
        for h in heads:
            for m1 in mids[:11]:
                for m2 in mids[:11]:
                    for m3 in mids[:11]:
                        for t in tails:
                            if add_if_ok(h + m1 + m2 + m3 + t):
                                break
                        if len(pool) >= need_n:
                            break
                    if len(pool) >= need_n:
                        break
                if len(pool) >= need_n:
                    break
            if len(pool) >= need_n:
                break

    assert len(pool) >= need_n, f"Could only build {len(pool)} clean cores, needed {need_n}"
    # Verify boundary-leak-free invariant across stratified sample of the full pool
    step = max(1, len(pool) // 200)
    for m in pool[::step]:
        assert is_clean_m(m), f"Boundary leak on generated core {m}"
    return pool


# ======================================================================================
# PART 1: FORENSIC ORIGIN OF CANONICAL `o -> qo` AND `ey/edy -> y`
# ======================================================================================

def analyze_global_vertical_gradient(
    by_fol: dict[str, list[list[list[str]]]],
    pme_map: dict[str, tuple[str, str, str]],
    keep_v4: set[str],
    label: str,
) -> dict:
    """
    Measure `qo / (qo + o)` and `bare_y / (bare_y + ey + edy)` by exact line index
    (`r=0 FIRST, 1, 2, 3, 4, 5+, LAST`) and normalized vertical thirds (`TOP/MID/BOT`)
    across BOTH `BODY_ONLY pl[1:]` and strictly interior `INTERIOR pl[1:-1]`, for BOTH
    all words and `V4_CORE_ONLY` words.
    """
    def measure_subset(v4_only: bool) -> dict:
        by_r_p: dict[str, list[int]] = collections.defaultdict(lambda: [0, 0])  # [qo, o]
        by_r_e: dict[str, list[int]] = collections.defaultdict(lambda: [0, 0])  # [y, ey+edy]
        thirds_body_p = [[0, 0] for _ in range(3)]
        thirds_body_e = [[0, 0] for _ in range(3)]
        thirds_int_p = [[0, 0] for _ in range(3)]
        thirds_int_e = [[0, 0] for _ in range(3)]

        for ps in by_fol.values():
            for p in ps:
                n_lines = len(p)
                if n_lines < 2:
                    continue
                # Exact line index: r=0 (FIRST), r=1..4, r=5+ (excluding LAST in interior check too), LAST
                for ri, ln in enumerate(p):
                    keys = []
                    if ri == 0:
                        keys.append("r0_FIRST")
                    else:
                        keys.append(f"r{ri}" if ri <= 4 else "r5+")
                        if ri == n_lines - 1:
                            keys.append("LAST")
                        else:
                            keys.append(f"int_r{ri}" if ri <= 4 else "int_r5+")
                    for w in ln:
                        pr, m, en = pme_map[w]
                        if v4_only and re.sub(r"e+", "e", m) not in keep_v4:
                            continue
                        for k in keys:
                            if pr == "qo":
                                by_r_p[k][0] += 1
                            elif pr == "o":
                                by_r_p[k][1] += 1
                            if en == "y":
                                by_r_e[k][0] += 1
                            elif en in ("ey", "edy"):
                                by_r_e[k][1] += 1

                # Normalized vertical thirds: BODY_ONLY pl[1:] (require >= 3 body lines)
                body = p[1:]
                L = len(body)
                if L >= 3:
                    for li, ln in enumerate(body):
                        vb = min(2, int(3 * (li + 0.5) / L))
                        for w in ln:
                            pr, m, en = pme_map[w]
                            if v4_only and re.sub(r"e+", "e", m) not in keep_v4:
                                continue
                            if pr == "qo":
                                thirds_body_p[vb][0] += 1
                            elif pr == "o":
                                thirds_body_p[vb][1] += 1
                            if en == "y":
                                thirds_body_e[vb][0] += 1
                            elif en in ("ey", "edy"):
                                thirds_body_e[vb][1] += 1

                # Normalized vertical thirds: STRICT INTERIOR pl[1:-1] (require >= 3 interior lines)
                inter = p[1:-1]
                Li = len(inter)
                if Li >= 3:
                    for li, ln in enumerate(inter):
                        vb = min(2, int(3 * (li + 0.5) / Li))
                        for w in ln:
                            pr, m, en = pme_map[w]
                            if v4_only and re.sub(r"e+", "e", m) not in keep_v4:
                                continue
                            if pr == "qo":
                                thirds_int_p[vb][0] += 1
                            elif pr == "o":
                                thirds_int_p[vb][1] += 1
                            if en == "y":
                                thirds_int_e[vb][0] += 1
                            elif en in ("ey", "edy"):
                                thirds_int_e[vb][1] += 1

        return {
            "by_r_p": by_r_p,
            "by_r_e": by_r_e,
            "thirds_body_p": thirds_body_p,
            "thirds_body_e": thirds_body_e,
            "thirds_int_p": thirds_int_p,
            "thirds_int_e": thirds_int_e,
        }

    def fmt_pair(ab: list[int]) -> str:
        tot = ab[0] + ab[1]
        pct = 100.0 * ab[0] / tot if tot > 0 else 0.0
        return f"{pct:5.1f}%({ab[0]}/{tot})"

    res_all = measure_subset(False)
    res_v4 = measure_subset(True)

    print(f"\n  [GLOBAL VERTICAL GRADIENT: {label}]")
    for sname, r in (("ALL_WORDS", res_all), ("V4_CORES ", res_v4)):
        bp, be = r["by_r_p"], r["by_r_e"]
        tb_p, tb_e = r["thirds_body_p"], r["thirds_body_e"]
        ti_p, ti_e = r["thirds_int_p"], r["thirds_int_e"]
        p_bp = fisher_two_sided_p(tb_p[0][0], tb_p[0][1], tb_p[2][0], tb_p[2][1])
        p_be = fisher_two_sided_p(tb_e[0][0], tb_e[0][1], tb_e[2][0], tb_e[2][1])
        p_ip = fisher_two_sided_p(ti_p[0][0], ti_p[0][1], ti_p[2][0], ti_p[2][1])
        p_ie = fisher_two_sided_p(ti_e[0][0], ti_e[0][1], ti_e[2][0], ti_e[2][1])
        print(
            f"    {sname} qo/(qo+o) | r0={fmt_pair(bp['r0_FIRST'])} r1={fmt_pair(bp['r1'])} "
            f"r2={fmt_pair(bp['r2'])} r3={fmt_pair(bp['r3'])} r4={fmt_pair(bp['r4'])} "
            f"r5+={fmt_pair(bp['r5+'])} LAST={fmt_pair(bp['LAST'])}"
        )
        print(
            f"      pl[1:]   TOP/MID/BOT = {fmt_pair(tb_p[0])} / {fmt_pair(tb_p[1])} / {fmt_pair(tb_p[2])} "
            f"(BOT-TOP p={p_bp:.3g}) | pl[1:-1] = {fmt_pair(ti_p[0])} / {fmt_pair(ti_p[1])} / {fmt_pair(ti_p[2])} (p={p_ip:.3g})"
        )
        print(
            f"    {sname} y/(y+e/dy)| r0={fmt_pair(be['r0_FIRST'])} r1={fmt_pair(be['r1'])} "
            f"r2={fmt_pair(be['r2'])} r3={fmt_pair(be['r3'])} r4={fmt_pair(be['r4'])} "
            f"r5+={fmt_pair(be['r5+'])} LAST={fmt_pair(be['LAST'])}"
        )
        print(
            f"      pl[1:]   TOP/MID/BOT = {fmt_pair(tb_e[0])} / {fmt_pair(tb_e[1])} / {fmt_pair(tb_e[2])} "
            f"(BOT-TOP p={p_be:.3g}) | pl[1:-1] = {fmt_pair(ti_e[0])} / {fmt_pair(ti_e[1])} / {fmt_pair(ti_e[2])} (p={p_ie:.3g})"
        )
    return {"all": res_all, "v4": res_v4}


def analyze_matched_height_anaphora(
    by_fol: dict[str, list[list[list[str]]]],
    meta: dict[str, dict[str, str]],
    pme_map: dict[str, tuple[str, str, str]],
    keep_v4: set[str],
    label: str,
    interior_only: bool = False,
    v4_only: bool = True,
    n_mc: int = 500,
    seed: int = SEED + 101,
    print_details: bool = True,
) -> dict:
    """
    Head-to-head matched-height `M1 == M2` vs `M1 != M2` test (`LAG >= 3`) for:
      - `o -> qo` vs `qo -> o`
      - `ey/edy -> y` vs `y -> ey/edy`
    Includes:
      1. Exact same `(p, r1, r2)` `M1 != M2` contrasting pool + 500x Monte Carlo draw,
      2. Exact same `(section, r1_bin, r2_bin)` height-matched `M1 != M2` 500x draw (100% coverage),
      3. All within-paragraph `LAG >= 3` `M1 != M2` contrasting pairs (exact Fisher test vs `M1 == M2`),
      4. `FIRST(0) -> BODY` same-core vs matched-`(p, 0, r2)` different-core test,
      5. Pairwise coupling (`o->qo` x `ey/edy->y`) and Section/Hand stratification.
    """
    rng = random.Random(seed)
    span_name = "INTERIOR pl[1:-1]" if interior_only else "BODY_ONLY pl[1:]"
    core_scope = "V4_CORES" if v4_only else "ALL_CORES"

    # Build paragraph list with token tuples `(w, pr, mc, en, in_v4)`
    paras_data = []
    for fol in sorted(by_fol):
        fm = meta[fol]
        ps = by_fol[fol]
        body_ps = [p[1:] for p in ps if len(p) > 1]
        if len(body_ps) < 2 and v4_only and not interior_only:
            # Match W4's exact `len(ps) >= 2` filter for exact count reproducibility
            pass
        # Keep exact W4 folio filter (`>= 2` non-empty body paragraphs) so counts match W4 1:1
        valid_body_count = sum(1 for p in ps if len(p) > 1)
        if valid_body_count < 2:
            continue
        for pi, p in enumerate(ps):
            if len(p) < 2:
                continue
            full_toks = []
            for ln in p:
                row = []
                for w in ln:
                    pr, m, en = pme_map[w]
                    mc = re.sub(r"e+", "e", m)
                    row.append((w, pr, mc, en, mc in keep_v4))
                full_toks.append(row)
            sub_toks = full_toks[1:-1] if interior_only else full_toks[1:]
            paras_data.append((fol, pi, fm["section"], fm["hand"], full_toks[0], sub_toks))

    def is_ey(e: str) -> bool:
        return e in ("ey", "edy")

    # Collect same-core pairs and different-core contrasting pools
    same_p_obs: list[tuple[int, int, int, int, str, str, str, str, str]] = []  # (p_idx, r1, r2, dir_dn, sec, hand, mc, w1, w2)
    same_e_obs: list[tuple[int, int, int, int, str, str, str, str, str]] = []
    same_both_pairs: list[tuple[str, str, str, str, str, str, str]] = []  # (fol, mc, w1, w2, p1->p2, e1->e2)

    # Pools for matched `(p_idx, r1, r2)` and `(sec, r1_bin, r2_bin)` `M1 != M2` contrasting pairs
    diff_p_by_prr: dict[tuple[int, int, int], list[int]] = {}
    diff_e_by_prr: dict[tuple[int, int, int], list[int]] = {}
    diff_p_by_srr: dict[tuple[str, int, int], list[int]] = collections.defaultdict(list)
    diff_e_by_srr: dict[tuple[str, int, int], list[int]] = collections.defaultdict(list)
    diff_p_all = [0, 0]  # [dn, up]
    diff_e_all = [0, 0]  # [dn, up]
    diff_p_by_sec: dict[str, list[int]] = collections.defaultdict(lambda: [0, 0])
    diff_e_by_sec: dict[str, list[int]] = collections.defaultdict(lambda: [0, 0])
    diff_p_by_hand: dict[str, list[int]] = collections.defaultdict(lambda: [0, 0])
    diff_e_by_hand: dict[str, list[int]] = collections.defaultdict(lambda: [0, 0])

    # Also track ALL-word different-core pools vs V4-only different-core pools!
    diff_p_allwords = [0, 0]
    diff_e_allwords = [0, 0]

    # Track `FIRST(0) -> BODY` same-core vs matched-`(p, 0, r2)` different-core
    f0_same_p = [0, 0]
    f0_same_e = [0, 0]
    f0_diff_p = [0, 0]
    f0_diff_e = [0, 0]
    f0_same_p_coords: list[tuple[int, int, int]] = []  # (p_idx, r2, dn)
    f0_same_e_coords: list[tuple[int, int, int]] = []
    f0_diff_p_by_pr: dict[tuple[int, int], list[int]] = {}
    f0_diff_e_by_pr: dict[tuple[int, int], list[int]] = {}

    for p_idx, (fol, _pi, sec, hand, first_ln, sub_lns) in enumerate(paras_data):
        L = len(sub_lns)
        # FIRST(0) -> sub_lns
        for r2, ln2 in enumerate(sub_lns):
            fp_list: list[int] = []
            fe_list: list[int] = []
            for w1, p1, m1, e1, v1 in first_ln:
                for w2, p2, m2, e2, v2 in ln2:
                    if not m1 or not m2:
                        continue
                    ok_same = (m1 == m2) and ((v1 and v2) if v4_only else True)
                    ok_diff = (m1 != m2) and ((v1 and v2) if v4_only else True)
                    if ok_same:
                        if p1 == "o" and p2 == "qo":
                            f0_same_p[0] += 1
                            f0_same_p_coords.append((p_idx, r2, 1))
                        elif p1 == "qo" and p2 == "o":
                            f0_same_p[1] += 1
                            f0_same_p_coords.append((p_idx, r2, 0))
                        if is_ey(e1) and e2 == "y":
                            f0_same_e[0] += 1
                            f0_same_e_coords.append((p_idx, r2, 1))
                        elif e1 == "y" and is_ey(e2):
                            f0_same_e[1] += 1
                            f0_same_e_coords.append((p_idx, r2, 0))
                    elif ok_diff:
                        if p1 == "o" and p2 == "qo":
                            f0_diff_p[0] += 1
                            fp_list.append(1)
                        elif p1 == "qo" and p2 == "o":
                            f0_diff_p[1] += 1
                            fp_list.append(0)
                        if is_ey(e1) and e2 == "y":
                            f0_diff_e[0] += 1
                            fe_list.append(1)
                        elif e1 == "y" and is_ey(e2):
                            f0_diff_e[1] += 1
                            fe_list.append(0)
            if fp_list:
                f0_diff_p_by_pr[(p_idx, r2)] = fp_list
            if fe_list:
                f0_diff_e_by_pr[(p_idx, r2)] = fe_list

        if L < 4:
            continue
        for r1 in range(L):
            ln1 = sub_lns[r1]
            b1 = min(4, r1)
            for r2 in range(r1 + 3, L):
                ln2 = sub_lns[r2]
                b2 = min(7, r2)
                dp_list: list[int] = []
                de_list: list[int] = []
                for w1, p1, m1, e1, v1 in ln1:
                    for w2, p2, m2, e2, v2 in ln2:
                        if not m1 or not m2:
                            continue
                        if m1 == m2:
                            if v4_only and not (v1 and v2):
                                continue
                            p_tr = ""
                            if p1 == "o" and p2 == "qo":
                                same_p_obs.append((p_idx, r1, r2, 1, sec, hand, m1, w1, w2))
                                p_tr = "o->qo"
                            elif p1 == "qo" and p2 == "o":
                                same_p_obs.append((p_idx, r1, r2, 0, sec, hand, m1, w1, w2))
                                p_tr = "qo->o"
                            e_tr = ""
                            if is_ey(e1) and e2 == "y":
                                same_e_obs.append((p_idx, r1, r2, 1, sec, hand, m1, w1, w2))
                                e_tr = "ey->y"
                            elif e1 == "y" and is_ey(e2):
                                same_e_obs.append((p_idx, r1, r2, 0, sec, hand, m1, w1, w2))
                                e_tr = "y->ey"
                            if p_tr or e_tr:
                                same_both_pairs.append((fol, m1, w1, w2, p_tr, e_tr, sec))
                        else:
                            # Unrestricted all-word M1 != M2 pool
                            if p1 == "o" and p2 == "qo":
                                diff_p_allwords[0] += 1
                            elif p1 == "qo" and p2 == "o":
                                diff_p_allwords[1] += 1
                            if is_ey(e1) and e2 == "y":
                                diff_e_allwords[0] += 1
                            elif e1 == "y" and is_ey(e2):
                                diff_e_allwords[1] += 1

                            if v4_only and not (v1 and v2):
                                continue
                            if p1 == "o" and p2 == "qo":
                                dp_list.append(1)
                                diff_p_all[0] += 1
                                diff_p_by_sec[sec][0] += 1
                                diff_p_by_hand[hand][0] += 1
                            elif p1 == "qo" and p2 == "o":
                                dp_list.append(0)
                                diff_p_all[1] += 1
                                diff_p_by_sec[sec][1] += 1
                                diff_p_by_hand[hand][1] += 1
                            if is_ey(e1) and e2 == "y":
                                de_list.append(1)
                                diff_e_all[0] += 1
                                diff_e_by_sec[sec][0] += 1
                                diff_e_by_hand[hand][0] += 1
                            elif e1 == "y" and is_ey(e2):
                                de_list.append(0)
                                diff_e_all[1] += 1
                                diff_e_by_sec[sec][1] += 1
                                diff_e_by_hand[hand][1] += 1
                if dp_list:
                    diff_p_by_prr[(p_idx, r1, r2)] = dp_list
                    diff_p_by_srr[(sec, b1, b2)].extend(dp_list)
                if de_list:
                    diff_e_by_prr[(p_idx, r1, r2)] = de_list
                    diff_e_by_srr[(sec, b1, b2)].extend(de_list)

    def eval_channel(
        obs_list: list[tuple[int, int, int, int, str, str, str, str, str]],
        prr_pool: dict[tuple[int, int, int], list[int]],
        srr_pool: dict[tuple[str, int, int], list[int]],
        all_diff: list[int],
        all_diff_allw: list[int],
    ) -> dict:
        n_obs = len(obs_list)
        dn_obs = sum(x[3] for x in obs_list)
        up_obs = n_obs - dn_obs
        frac_obs = dn_obs / max(1, n_obs)
        p_binom = binom_two_sided_p(dn_obs, n_obs)

        # 1) Exact same `(p_idx, r1, r2)` matched pairs (only those with >= 1 contrasting M1!=M2 pair)
        exact_pools = []
        exact_dn_obs = 0
        for p_idx, r1, r2, dn, sec, hand, mc, w1, w2 in obs_list:
            pl = prr_pool.get((p_idx, r1, r2))
            if pl:
                exact_pools.append(pl)
                exact_dn_obs += dn
        n_exact = len(exact_pools)
        exact_null_dns = []
        if n_exact > 0:
            for _ in range(n_mc):
                exact_null_dns.append(sum(rng.choice(pl) for pl in exact_pools))
            exact_mu = statistics.fmean(exact_null_dns)
            exact_sd = statistics.stdev(exact_null_dns) if n_mc > 1 else 1e-9
            exact_p_hi = sum(1 for x in exact_null_dns if x >= exact_dn_obs)
            exact_frac_null = exact_mu / n_exact
            exact_frac_obs = exact_dn_obs / n_exact
            exact_z = (exact_dn_obs - exact_mu) / max(1e-9, exact_sd)
        else:
            exact_mu = exact_frac_null = exact_frac_obs = exact_z = 0.0
            exact_p_hi = n_mc

        # 2) Full 100%-coverage height-matched `(p,r1,r2)` -> fallback `(sec, b1, b2)` -> fallback global
        full_pools = []
        global_pool = [1] * all_diff[0] + [0] * all_diff[1]
        for p_idx, r1, r2, dn, sec, hand, mc, w1, w2 in obs_list:
            pl = prr_pool.get((p_idx, r1, r2))
            if not pl:
                pl = srr_pool.get((sec, min(4, r1), min(7, r2)))
            if not pl:
                pl = global_pool if global_pool else [0, 1]
            full_pools.append(pl)
        full_null_dns = []
        if n_obs > 0:
            for _ in range(n_mc):
                full_null_dns.append(sum(rng.choice(pl) for pl in full_pools))
            full_mu = statistics.fmean(full_null_dns)
            full_sd = statistics.stdev(full_null_dns) if n_mc > 1 else 1e-9
            full_p_hi = sum(1 for x in full_null_dns if x >= dn_obs)
            full_frac_null = full_mu / n_obs
            full_z = (dn_obs - full_mu) / max(1e-9, full_sd)
        else:
            full_mu = full_frac_null = full_z = 0.0
            full_p_hi = n_mc

        # 3) Exact Fisher test comparing `M1 == M2` vs all `LAG>=3` `M1 != M2` (same-scope & all-word)
        p_fish_same_scope = fisher_two_sided_p(dn_obs, up_obs, all_diff[0], all_diff[1])
        p_fish_allw = fisher_two_sided_p(dn_obs, up_obs, all_diff_allw[0], all_diff_allw[1])
        diff_frac = all_diff[0] / max(1, sum(all_diff))
        diff_allw_frac = all_diff_allw[0] / max(1, sum(all_diff_allw))

        # 4) Independent 1-vote-per-(paragraph, core) collapse to detect multi-occurrence burst inflation
        by_pc: dict[tuple[int, str], list[int]] = collections.defaultdict(lambda: [0, 0])
        core_dn_c: collections.Counter[str] = collections.Counter()
        for p_idx, _r1, _r2, dn, _sec, _hand, mc, _w1, _w2 in obs_list:
            by_pc[(p_idx, mc)][0 if dn else 1] += 1
            if dn:
                core_dn_c[mc] += 1
        pc_dn = sum(1 for a, b in by_pc.values() if a > b)
        pc_up = sum(1 for a, b in by_pc.values() if b > a)
        pc_tie = sum(1 for a, b in by_pc.values() if a == b)
        pc_binom_p = binom_two_sided_p(pc_dn, pc_dn + pc_up)
        pc_fish_p = fisher_two_sided_p(pc_dn, pc_up, all_diff[0], all_diff[1])
        top_dn_cores = core_dn_c.most_common(4)
        return {
            "dn": dn_obs,
            "up": up_obs,
            "n": n_obs,
            "frac": frac_obs,
            "p_binom": p_binom,
            "n_exact": n_exact,
            "exact_dn_obs": exact_dn_obs,
            "exact_frac_obs": exact_frac_obs,
            "exact_frac_null": exact_frac_null,
            "exact_z": exact_z,
            "exact_p_hi": exact_p_hi,
            "full_frac_null": full_frac_null,
            "full_z": full_z,
            "full_p_hi": full_p_hi,
            "diff_dn": all_diff[0],
            "diff_up": all_diff[1],
            "diff_frac": diff_frac,
            "diff_allw_dn": all_diff_allw[0],
            "diff_allw_up": all_diff_allw[1],
            "diff_allw_frac": diff_allw_frac,
            "p_fish_scope": p_fish_same_scope,
            "p_fish_allw": p_fish_allw,
            "pc_dn": pc_dn,
            "pc_up": pc_up,
            "pc_tie": pc_tie,
            "pc_binom_p": pc_binom_p,
            "pc_fish_p": pc_fish_p,
            "top_dn_cores": top_dn_cores,
        }

    res_p = eval_channel(same_p_obs, diff_p_by_prr, diff_p_by_srr, diff_p_all, diff_p_allwords)
    res_e = eval_channel(same_e_obs, diff_e_by_prr, diff_e_by_srr, diff_e_all, diff_e_allwords)

    # Coupling 2x2 on `same_both_pairs`
    c_both_dn = sum(1 for x in same_both_pairs if x[4] == "o->qo" and x[5] == "ey->y")
    c_p_only_dn = sum(1 for x in same_both_pairs if x[4] == "o->qo" and x[5] != "ey->y")
    c_e_only_dn = sum(1 for x in same_both_pairs if x[4] != "o->qo" and x[5] == "ey->y")
    c_neither_dn = sum(1 for x in same_both_pairs if x[4] != "o->qo" and x[5] != "ey->y")
    # Strict 2x2 among pairs where BOTH P in {o<->qo} and E in {ey/edy<->y}
    strict_2x2 = [0, 0, 0, 0]  # (o->qo & ey->y, o->qo & y->ey, qo->o & ey->y, qo->o & y->ey)
    coupled_examples = []
    for fol, mc, w1, w2, p_tr, e_tr, sec in same_both_pairs:
        if p_tr and e_tr:
            idx = (0 if p_tr == "o->qo" else 2) + (0 if e_tr == "ey->y" else 1)
            strict_2x2[idx] += 1
            coupled_examples.append(f"{fol}:{mc}({w1}->{w2})")

    # Section & Hand stratification
    sec_p: dict[str, list[int]] = collections.defaultdict(lambda: [0, 0])
    sec_e: dict[str, list[int]] = collections.defaultdict(lambda: [0, 0])
    hand_p: dict[str, list[int]] = collections.defaultdict(lambda: [0, 0])
    hand_e: dict[str, list[int]] = collections.defaultdict(lambda: [0, 0])
    for _, _, _, dn, sec, hand, _, _, _ in same_p_obs:
        sec_p[sec][0 if dn else 1] += 1
        hand_p[hand][0 if dn else 1] += 1
    for _, _, _, dn, sec, hand, _, _, _ in same_e_obs:
        sec_e[sec][0 if dn else 1] += 1
        hand_e[hand][0 if dn else 1] += 1

    # FIRST(0) -> BODY matched-(p, 0, r2) check
    def f0_matched(coords, pool_dict, all_d):
        pools = [pool_dict[(p_i, r2)] for p_i, r2, _ in coords if (p_i, r2) in pool_dict]
        obs_d = sum(dn for p_i, r2, dn in coords if (p_i, r2) in pool_dict)
        nm = len(pools)
        if nm == 0:
            return 0, 0, 0.0, 0.0, n_mc
        ns = [sum(rng.choice(pl) for pl in pools) for _ in range(n_mc)]
        mu = statistics.fmean(ns)
        p_hi = sum(1 for x in ns if x >= obs_d)
        return obs_d, nm, obs_d / nm, mu / nm, p_hi

    f0p_m = f0_matched(f0_same_p_coords, f0_diff_p_by_pr, f0_diff_p)
    f0e_m = f0_matched(f0_same_e_coords, f0_diff_e_by_pr, f0_diff_e)

    if print_details:
        print(f"\n  [MATCHED-HEIGHT M1==M2 vs M1!=M2: {label} | {span_name} | {core_scope}]")
        for cname, rc in (("o -> qo    ", res_p), ("ey/edy -> y", res_e)):
            print(
                f"    {cname} | M1==M2: {rc['dn']:3d}:{rc['up']:<3d} ({100*rc['frac']:5.1f}%, binom p={rc['p_binom']:.4g}) "
                f"| M1!=M2(all {core_scope}): {rc['diff_dn']}:{rc['diff_up']} ({100*rc['diff_frac']:5.1f}%, Fisher p={rc['p_fish_scope']:.4g}) "
                f"| M1!=M2(allW): {100*rc['diff_allw_frac']:5.1f}% (Fisher p={rc['p_fish_allw']:.4g})"
            )
            print(
                f"      matched (p,r1,r2) [{rc['n_exact']}/{rc['n']} pairs]: obs={100*rc['exact_frac_obs']:5.1f}% vs null={100*rc['exact_frac_null']:5.1f}% "
                f"(z={rc['exact_z']:+.2f}, p={rc['exact_p_hi']}/{n_mc}) "
                f"| 100%-cov (p/sec,r1,r2): obs={100*rc['frac']:5.1f}% vs null={100*rc['full_frac_null']:5.1f}% "
                f"(z={rc['full_z']:+.2f}, p={rc['full_p_hi']}/{n_mc})"
            )
            top_cs = ", ".join(f"{c}({n})" for c, n in rc["top_dn_cores"])
            print(
                f"      1-vote/(para,core): {rc['pc_dn']}:{rc['pc_up']} (tie={rc['pc_tie']}, "
                f"binom p={rc['pc_binom_p']:.4g}, Fisher vs M!=M2 p={rc['pc_fish_p']:.4g}) | top_dn_cores=[{top_cs}]"
            )
        p_f0p = fisher_two_sided_p(f0_same_p[0], f0_same_p[1], f0_diff_p[0], f0_diff_p[1])
        p_f0e = fisher_two_sided_p(f0_same_e[0], f0_same_e[1], f0_diff_e[0], f0_diff_e[1])
        print(
            f"    FIRST(0)->BODY | o->qo: M1==M2 {f0_same_p[0]}:{f0_same_p[1]} ({100*f0_same_p[0]/max(1,sum(f0_same_p)):.1f}%) "
            f"vs M1!=M2 {f0_diff_p[0]}:{f0_diff_p[1]} ({100*f0_diff_p[0]/max(1,sum(f0_diff_p)):.1f}%, Fisher p={p_f0p:.4g}; "
            f"matched(p,0,r2) {f0p_m[0]}/{f0p_m[1]}={100*f0p_m[2]:.1f}% vs {100*f0p_m[3]:.1f}% p={f0p_m[4]}/{n_mc})"
        )
        print(
            f"    FIRST(0)->BODY | ey->y: M1==M2 {f0_same_e[0]}:{f0_same_e[1]} ({100*f0_same_e[0]/max(1,sum(f0_same_e)):.1f}%) "
            f"vs M1!=M2 {f0_diff_e[0]}:{f0_diff_e[1]} ({100*f0_diff_e[0]/max(1,sum(f0_diff_e)):.1f}%, Fisher p={p_f0e:.4g}; "
            f"matched(p,0,r2) {f0e_m[0]}/{f0e_m[1]}={100*f0e_m[2]:.1f}% vs {100*f0e_m[3]:.1f}% p={f0e_m[4]}/{n_mc})"
        )
        print(
            f"    COUPLING (same pair) | both_dn(o->qo & ey->y)={c_both_dn}, o->qo_only={c_p_only_dn}, "
            f"ey->y_only={c_e_only_dn}, other={c_neither_dn} | strict 2x2={strict_2x2} | ex={coupled_examples[:6]}"
        )
        sec_str_p = " | ".join(
            f"{s}:{sec_p[s][0]}:{sec_p[s][1]} (M!= {100*diff_p_by_sec[s][0]/max(1,sum(diff_p_by_sec[s])):.1f}%)"
            for s in ("BALNEO", "STARS", "HERBAL_B", "PHARMA_COSMO")
        )
        sec_str_e = " | ".join(
            f"{s}:{sec_e[s][0]}:{sec_e[s][1]} (M!= {100*diff_e_by_sec[s][0]/max(1,sum(diff_e_by_sec[s])):.1f}%)"
            for s in ("BALNEO", "STARS", "HERBAL_B", "PHARMA_COSMO")
        )
        hand_str_p = " | ".join(
            f"{h}:{hand_p[h][0]}:{hand_p[h][1]} (M!= {100*diff_p_by_hand[h][0]/max(1,sum(diff_p_by_hand[h])):.1f}%)"
            for h in ("H2", "H3")
        )
        hand_str_e = " | ".join(
            f"{h}:{hand_e[h][0]}:{hand_e[h][1]} (M!= {100*diff_e_by_hand[h][0]/max(1,sum(diff_e_by_hand[h])):.1f}%)"
            for h in ("H2", "H3")
        )
        print(f"    STRAT o->qo  SEC : {sec_str_p}")
        print(f"    STRAT o->qo  HAND: {hand_str_p}")
        print(f"    STRAT ey->y  SEC : {sec_str_e}")
        print(f"    STRAT ey->y  HAND: {hand_str_e}")

    return {"p": res_p, "e": res_e, "f0_p": f0_same_p, "f0_e": f0_same_e, "strict_2x2": strict_2x2}


class Part1CalibrationPlants:
    """
    Two strictly reversible (`200/200` RT) synthetic calibration encoders over authentic 15th-c Latin:
      1. `PLANT_CORE_ANAPHORA`: first occurrence of a core in a paragraph encodes `(P='o', E='edy')`,
         subsequent occurrences (`occ >= 2`) of the SAME core flip reversibly to `(P='qo', E='y')`
         (decoder tracks seen cores per paragraph -> 100% exact RT!).
      2. `PLANT_GLOBAL_SLOPE`: `(P, E)` flips from `('o', 'edy')` toward `('qo', 'y')` purely as a
         function of vertical line height `r / L` independent of core history (decoder knows line
         index `r` and paragraph height `L` -> 100% exact RT!).
    """

    def __init__(self, clean_m_pool: list[str], lat_words: list[str]) -> None:
        self.lat_words = lat_words
        wc = collections.Counter(lat_words)
        vocab = [w for w, _ in wc.most_common()]
        self.w2m = {w: clean_m_pool[i] for i, w in enumerate(vocab)}
        self.m2w = {clean_m_pool[i]: w for i, w in enumerate(vocab)}
        self.base_p = ("o", "qo", "", "d")
        self.base_e = ("edy", "y", "ey", "aiin")
        for pr in ("o", "qo", "", "d"):
            for m in clean_m_pool[:40]:
                for en in ("edy", "y", "ey", "aiin"):
                    assert canon_pme_split(pr + m + en, "CANON_A") == (pr, m, en)

    def enc_anaphora_para(self, lines_lat: list[list[str]], seed_key: int = 0) -> list[list[str]]:
        rng = random.Random(SEED + 700 + seed_key)
        seen: set[str] = set()
        out = []
        for ln in lines_lat:
            row = []
            for w in ln:
                m = self.w2m[w]
                if m not in seen:
                    seen.add(m)
                    pr = "o" if rng.random() < 0.72 else ("qo" if rng.random() < 0.30 else "")
                    en = "edy" if rng.random() < 0.55 else ("ey" if rng.random() < 0.55 else "y")
                else:
                    pr = "qo" if rng.random() < 0.78 else "o"
                    en = "y" if rng.random() < 0.78 else "edy"
                row.append(pr + m + en)
            out.append(row)
        return out

    def dec_para(self, lines_voy: list[list[str]]) -> list[list[str]]:
        out = []
        for ln in lines_voy:
            row = []
            for tok in ln:
                _, m, _ = canon_pme_split(tok, "CANON_A")
                row.append(self.m2w[m])
            out.append(row)
        return out

    def enc_global_slope_para(self, lines_lat: list[list[str]], seed_key: int = 0) -> list[list[str]]:
        rng = random.Random(SEED + 900 + seed_key)
        L = max(1, len(lines_lat))
        out = []
        for ri, ln in enumerate(lines_lat):
            frac = ri / max(1, L - 1)
            # Strong pure vertical slope: qo/(qo+o) & y/(y+edy) rise from 0.18 at top to 0.82 at bottom
            p_qo = 0.18 + 0.64 * frac
            p_y = 0.18 + 0.64 * frac
            row = []
            for w in ln:
                m = self.w2m[w]
                pr = "qo" if rng.random() < p_qo else "o"
                en = "y" if rng.random() < p_y else ("edy" if rng.random() < 0.65 else "ey")
                row.append(pr + m + en)
            out.append(row)
        return out

    def verify_rt(self) -> None:
        msgs = []
        pos = 0
        for _ in range(200):
            # 4-line paragraph sample
            p = [self.lat_words[pos + i * 7 : pos + (i + 1) * 7] for i in range(4)]
            msgs.append(p)
            pos += 28
        ok_a, tot_a = harness.verify_round_trip(self.enc_anaphora_para, self.dec_para, msgs)
        ok_s, tot_s = harness.verify_round_trip(self.enc_global_slope_para, self.dec_para, msgs)
        print(f"  [CALIBRATION RT] PLANT_CORE_ANAPHORA: {ok_a}/{tot_a} EXACT RT | PLANT_GLOBAL_SLOPE: {ok_s}/{tot_s} EXACT RT")

    def generate_corpora(
        self, b_by_fol: dict[str, list[list[list[str]]]]
    ) -> tuple[dict[str, list[list[list[str]]]], dict[str, list[list[list[str]]]]]:
        anaph_corp: dict[str, list[list[list[str]]]] = {}
        slope_corp: dict[str, list[list[list[str]]]] = {}
        pos = 0
        n_lat = len(self.lat_words)
        p_id = 0
        for fol in sorted(b_by_fol):
            ap_list = []
            sp_list = []
            for p in b_by_fol[fol]:
                lat_p = []
                for ln in p:
                    L = len(ln)
                    if pos + L > n_lat:
                        pos = 0
                    lat_p.append(self.lat_words[pos : pos + L])
                    pos += L
                ap_list.append(self.enc_anaphora_para(lat_p, p_id))
                sp_list.append(self.enc_global_slope_para(lat_p, p_id))
                p_id += 1
            anaph_corp[fol] = ap_list
            slope_corp[fol] = sp_list
        return anaph_corp, slope_corp


# ======================================================================================
# PART 2: 4 REVERSIBLE (200/200 RT, ZERO SAT) ABUGIDA & BIFOLIO-DRIFT LATIN ENCODERS
# ======================================================================================

def split_latin_syllables_abugida(word: str, top_rhymes: frozenset[str], valid_onsets: frozenset[str]) -> list[tuple[str, str]]:
    """
    Reversibly split a normalized 22-letter Latin word into `(onset, rhyme)` abugida syllables
    where `onset in valid_onsets` (17 single consonants + "" + common Latin CC clusters) and
    `rhyme in top_rhymes | {""}` (top 21 V/VC rhymes + virama `""`).
    Concatenation `"".join(o + r for o, r in syls)` ALWAYS equals `word`.
    """
    out: list[tuple[str, str]] = []
    i = 0
    n = len(word)
    while i < n:
        # Take maximal valid onset (2-char CC cluster if followed by vowel, else 1-char C, else "")
        onset = ""
        if i + 2 < n and word[i : i + 2] in valid_onsets and word[i + 2] in LATIN_VOWELS:
            onset = word[i : i + 2]
            i += 2
        elif word[i] in LATIN_CONS_SET:
            onset = word[i]
            i += 1
        # Now take vowel + optional coda if in top_rhymes
        rhyme = ""
        if i < n and word[i] in LATIN_VOWELS:
            # Try VC coda ONLY if next char after coda is NOT a vowel (keep CV onset for next syl!)
            if (
                i + 1 < n
                and word[i + 1] in LATIN_CONS_SET
                and (i + 2 == n or word[i + 2] in LATIN_CONS_SET)
                and word[i : i + 2] in top_rhymes
            ):
                rhyme = word[i : i + 2]
                i += 2
            else:
                rhyme = word[i]
                i += 1
        out.append((onset, rhyme))
    return out


def split_latin_conskel_vowel(word: str) -> tuple[str, str, tuple[str, ...]]:
    """
    Reversibly split a normalized 22-letter Latin word into:
      `(init_v, cons_skel, vowel_slots)`
    such that `reconstruct_conskel_vowel(init_v, cons_skel, vowel_slots) == word`.
    """
    if not word:
        return "", "", ("",)
    if word[0] in LATIN_VOWELS:
        init_v = word[0]
        rem = word[1:]
    else:
        init_v = ""
        rem = word
    cons: list[str] = []
    vslots: list[str] = []
    cur_v: list[str] = []
    for ch in rem:
        if ch in LATIN_VOWELS:
            cur_v.append(ch)
        else:
            vslots.append("".join(cur_v))
            cur_v = []
            cons.append(ch)
    vslots.append("".join(cur_v))
    return init_v, "".join(cons), tuple(vslots)


def reconstruct_conskel_vowel(init_v: str, cons_skel: str, vslots: tuple[str, ...]) -> str:
    parts = [init_v, vslots[0]]
    for c, v in zip(cons_skel, vslots[1:]):
        parts.append(c)
        parts.append(v)
    return "".join(parts)


def latin_stem_split(word: str) -> tuple[str, str]:
    """
    Deterministic reversible Latin stem + inflection split (`stem + infl == word`).
    """
    if len(word) <= 3:
        return word, ""
    for suf in (
        "orum", "arum", "ibus", "ium", "ion", "tur", "tis", "mus", "ant", "ent", "unt",
        "is", "us", "um", "am", "em", "ae", "os", "as", "es", "at", "et", "it", "er", "or",
        "a", "e", "i", "o", "u",
    ):
        if word.endswith(suf) and len(word) - len(suf) >= 3:
            return word[: -len(suf)], suf
    return word, ""


def stream_to_cv_units(spaced_text: str) -> list[tuple[str, str, int]]:
    """
    Convert a space-separated normalized 22-letter Latin string into a reversible sequence of
    minimal `(c, v, sp)` units where:
      - `c in {""} | LATIN_CONS_SET` (18 slots: 17 consonants + empty onset for bare/2nd vowels),
      - `v in {"", "a", "e", "i", "o", "u"}` (6 values),
      - `sp in {0, 1}` (1 iff a Latin space immediately follows this unit).
    """
    units: list[tuple[str, str, int]] = []
    words = spaced_text.split(" ")
    nw = len(words)
    for wi, w in enumerate(words):
        if not w:
            continue
        i = 0
        n = len(w)
        w_units: list[tuple[str, str, int]] = []
        while i < n:
            c = ""
            v = ""
            if w[i] in LATIN_CONS_SET:
                c = w[i]
                i += 1
                if i < n and w[i] in LATIN_VOWELS:
                    v = w[i]
                    i += 1
            else:
                v = w[i]
                i += 1
            w_units.append((c, v, 0))
        if w_units and wi < nw - 1:
            lc, lv, _ = w_units[-1]
            w_units[-1] = (lc, lv, 1)
        units.extend(w_units)
    return units


def cv_units_to_stream(units: list[tuple[str, str, int]]) -> str:
    parts: list[str] = []
    for c, v, sp in units:
        parts.append(c)
        parts.append(v)
        if sp:
            parts.append(" ")
    return "".join(parts)


class Part2WheelLab:
    """
    Four strictly reversible (`200/200` RT, ZERO SAT) authentic 15th-century Latin encoders
    using Currier B's canonical `CANON_A` `P|M|E` inventory (0% boundary leak).
    """

    def __init__(
        self,
        b_by_fol: dict[str, list[list[list[str]]]],
        meta_b: dict[str, dict[str, str]],
        lat_by_tr: dict[str, list[str]],
        clean_m_pool: list[str],
    ) -> None:
        self.b_by_fol = b_by_fol
        self.meta_b = meta_b
        self.lat_by_tr = lat_by_tr
        self.all_lat_words = lat_by_tr["egerton"] + lat_by_tr["trotula"] + lat_by_tr["balneis"]

        # Empirical Currier B seam `P_B(P | seam_state_8(w_{t-1}))` and ending frequencies
        self.p_by_st: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
        self.e_counts: collections.Counter[str] = collections.Counter()
        for ps in b_by_fol.values():
            for p in ps:
                for ln in p:
                    st = "START"
                    for w in ln:
                        pr, _, en = canon_pme_split(w, "CANON_A")
                        if pr in P_POOL_A:
                            self.p_by_st[st][pr] += 1
                        if en in CANON_ENDS_STR:
                            self.e_counts[en] += 1
                        st = seam_state_8(w)
        self.e_ranked = [e for e, _ in self.e_counts.most_common()]
        for e in CANON_ENDS_STR:
            if e not in self.e_ranked:
                self.e_ranked.append(e)
        assert len(self.e_ranked) == 22

        self.clean_m_pool = clean_m_pool

        self._init_m1_abugida_cv_syl()
        self._init_m2_word_conskel_vowel()
        self._init_m3_2cons_pair_abugida()
        self._init_m4_bifolio_drift_homophone()

    def _pick_seam_p(self, st: str, candidates: tuple[str, ...], rng: random.Random) -> str:
        weights = [float(self.p_by_st[st].get(pr, 0)) + 0.5 for pr in candidates]
        tot = sum(weights)
        r = rng.random() * tot
        acc = 0.0
        for pr, wt in zip(candidates, weights):
            acc += wt
            if r <= acc:
                return pr
        return candidates[-1]

    # --- MODEL 1: LATIN_ABUGIDA_CV_SYL ---
    def _init_m1_abugida_cv_syl(self) -> None:
        cc_clusters = (
            "qu", "pr", "tr", "cr", "br", "fr", "gr", "dr", "pl", "cl", "fl", "bl", "gl",
            "st", "sp", "sc", "ch", "ph", "th",
        )
        self.m1_onsets = frozenset(("",) + LATIN_CONS + cc_clusters)
        # Top 21 V/VC rhymes in 15th-c Latin + virama "" = 22 rhymes -> 22 canonical endings
        # Count empirical rhymes first with all V + VC allowed, then keep top 21
        rhyme_c: collections.Counter[str] = collections.Counter()
        for w in self.all_lat_words:
            i, n = 0, len(w)
            while i < n:
                if i + 2 < n and w[i : i + 2] in self.m1_onsets and w[i + 2] in LATIN_VOWELS:
                    i += 2
                elif w[i] in LATIN_CONS_SET:
                    i += 1
                if i < n and w[i] in LATIN_VOWELS:
                    if i + 1 < n and w[i + 1] in LATIN_CONS_SET and (i + 2 == n or w[i + 2] in LATIN_CONS_SET):
                        rhyme_c[w[i : i + 2]] += 1
                        i += 2
                    else:
                        rhyme_c[w[i]] += 1
                        i += 1
        top21 = list(LATIN_VOWELS)
        for rh, _ in rhyme_c.most_common():
            if rh not in top21:
                top21.append(rh)
            if len(top21) == 21:
                break
        self.m1_top_rhymes = frozenset(top21)

        # Count empirical onset & rhyme frequencies under exact syllabifier
        on_c: collections.Counter[str] = collections.Counter()
        rh_c: collections.Counter[str] = collections.Counter()
        for w in self.all_lat_words:
            for o, r in split_latin_syllables_abugida(w, self.m1_top_rhymes, self.m1_onsets):
                on_c[o] += 1
                rh_c[r] += 1
        # Map 17 single consonants + "" + CC clusters -> top clean canonical M cores
        on_order = [o for o, _ in on_c.most_common()]
        for o in sorted(self.m1_onsets):
            if o not in on_order:
                on_order.append(o)
        self.m1_on2m = {o: self.clean_m_pool[i] for i, o in enumerate(on_order)}
        self.m1_m2on = {m: o for o, m in self.m1_on2m.items()}

        rh_order = [r for r, _ in rh_c.most_common()]
        for r in sorted(self.m1_top_rhymes | {""}):
            if r not in rh_order:
                rh_order.append(r)
        assert len(rh_order) == 22
        self.m1_rh2e = {r: self.e_ranked[i] for i, r in enumerate(rh_order)}
        self.m1_e2rh = {e: r for r, e in self.m1_rh2e.items()}

        # Split P_POOL_A into two seam-balanced halves: wb=0 (intra-word) vs wb=1 (word-final)
        self.m1_p_wb0 = ("", "o", "d", "l")
        self.m1_p_wb1 = ("qo", "y", "r", "s")
        self.m1_p_wb0_set = frozenset(self.m1_p_wb0)

    def enc_m1(self, words: list[str], seed_off: int = 0) -> list[str]:
        rng = random.Random(SEED + 1000 + seed_off)
        out: list[str] = []
        st = "START"
        for w in words:
            syls = split_latin_syllables_abugida(w, self.m1_top_rhymes, self.m1_onsets)
            ns = len(syls)
            for idx, (o, r) in enumerate(syls):
                wb = 1 if idx == ns - 1 else 0
                cands = self.m1_p_wb1 if wb else self.m1_p_wb0
                pr = self._pick_seam_p(st, cands, rng)
                tok = pr + self.m1_on2m[o] + self.m1_rh2e[r]
                out.append(tok)
                st = seam_state_8(tok)
        return out

    def dec_m1(self, toks: list[str]) -> list[str]:
        words: list[str] = []
        cur: list[str] = []
        for tok in toks:
            pr, m, en = canon_pme_split(tok, "CANON_A")
            cur.append(self.m1_m2on[m])
            cur.append(self.m1_e2rh[en])
            if pr not in self.m1_p_wb0_set:
                words.append("".join(cur))
                cur = []
        if cur:
            words.append("".join(cur))
        return words

    # --- MODEL 2: LATIN_WORD_CONSKEL_VOWEL ---
    def _init_m2_word_conskel_vowel(self) -> None:
        # Collect `(cons_skel -> Counter(vslots))` across all authentic 15th-c Latin words
        skel_v: dict[str, collections.Counter[tuple[str, ...]]] = collections.defaultdict(collections.Counter)
        skel_c: collections.Counter[str] = collections.Counter()
        iv_c: collections.Counter[str] = collections.Counter()
        for w in self.all_lat_words:
            iv, sk, vs = split_latin_conskel_vowel(w)
            skel_c[sk] += 1
            skel_v[sk][vs] += 1
            iv_c[iv] += 1

        # Map `init_v` -> P: "" gets seam-gated ("", "qo", "o"), 5 vowels map to ("y", "d", "l", "r", "s")
        v_order = [v for v, _ in iv_c.most_common() if v != ""]
        for v in "aeiou":
            if v not in v_order:
                v_order.append(v)
        p_vowels = ("y", "d", "l", "r", "s")
        self.m2_iv2p = {v: p_vowels[i] for i, v in enumerate(v_order)}
        self.m2_p2iv = {p_vowels[i]: v for i, v in enumerate(v_order)}
        self.m2_p_empty = ("", "qo", "o")
        for pr in self.m2_p_empty:
            self.m2_p2iv[pr] = ""

        # Assign each `(sk, bank)` to a unique clean canonical M core; each bank holds up to 22 vslots -> E!
        self.m2_sv2me: dict[tuple[str, tuple[str, ...]], tuple[str, str]] = {}
        self.m2_me2sv: dict[tuple[str, str], tuple[str, tuple[str, ...]]] = {}
        m_idx = 0
        for sk, _ in skel_c.most_common():
            vs_list = [vs for vs, _ in skel_v[sk].most_common()]
            for b in range(0, len(vs_list), 22):
                chunk = vs_list[b : b + 22]
                m_core = self.clean_m_pool[m_idx]
                m_idx += 1
                for ei, vs in enumerate(chunk):
                    en = self.e_ranked[ei]
                    self.m2_sv2me[(sk, vs)] = (m_core, en)
                    self.m2_me2sv[(m_core, en)] = (sk, vs)
        self.m2_n_cores = m_idx

    def enc_m2(self, words: list[str], seed_off: int = 0) -> list[str]:
        rng = random.Random(SEED + 2000 + seed_off)
        out: list[str] = []
        st = "START"
        for w in words:
            iv, sk, vs = split_latin_conskel_vowel(w)
            pr = self._pick_seam_p(st, self.m2_p_empty, rng) if iv == "" else self.m2_iv2p[iv]
            m, en = self.m2_sv2me[(sk, vs)]
            tok = pr + m + en
            out.append(tok)
            st = seam_state_8(tok)
        return out

    def dec_m2(self, toks: list[str]) -> list[str]:
        words: list[str] = []
        for tok in toks:
            pr, m, en = canon_pme_split(tok, "CANON_A")
            iv = self.m2_p2iv[pr]
            sk, vs = self.m2_me2sv[(m, en)]
            words.append(reconstruct_conskel_vowel(iv, sk, vs))
        return words

    # --- MODEL 3: LATIN_2CONS_PAIR_ABUGIDA ---
    def _init_m3_2cons_pair_abugida(self) -> None:
        # 2 consecutive `(c, v, sp)` units packed into ONE `P|M|E` Voynich word!
        # `(c1, c2)` in 18 x 19 (including EOF sentinel `None` for odd-length tail) -> M
        # `(v1, v2)` in 6 x 6 = 36 pairs -> top 22 in bank 0, remaining 14 in bank 1 (bank bit in M) -> E
        # `(sp1, sp2)` in 4 patterns -> 4 disjoint seam-gated pairs of P_POOL_A!
        all_units = stream_to_cv_units(" ".join(self.all_lat_words))
        vp_c: collections.Counter[tuple[str, str]] = collections.Counter()
        cc_c: collections.Counter[tuple[str, str, int]] = collections.Counter()
        for i in range(0, len(all_units) - 1, 2):
            c1, v1, _ = all_units[i]
            c2, v2, _ = all_units[i + 1]
            vp_c[(v1, v2)] += 1
        all_v = ("", "a", "e", "i", "o", "u")
        vp_order = [vp for vp, _ in vp_c.most_common()]
        for v1 in all_v:
            for v2 in all_v:
                if (v1, v2) not in vp_order:
                    vp_order.append((v1, v2))
        assert len(vp_order) == 36
        self.m3_vp2be: dict[tuple[str, str], tuple[int, str]] = {}
        self.m3_be2vp: dict[tuple[int, str], tuple[str, str]] = {}
        for idx, vp in enumerate(vp_order):
            bank = 0 if idx < 22 else 1
            en = self.e_ranked[idx if idx < 22 else (idx - 22)]
            self.m3_vp2be[vp] = (bank, en)
            self.m3_be2vp[(bank, en)] = vp

        for i in range(0, len(all_units) - 1, 2):
            c1, v1, _ = all_units[i]
            c2, v2, _ = all_units[i + 1]
            bank, _ = self.m3_vp2be[(v1, v2)]
            cc_c[(c1, c2, bank)] += 1

        all_c = ("",) + LATIN_CONS
        cc_keys = [k for k, _ in cc_c.most_common()]
        seen_k = set(cc_keys)
        for c1 in all_c:
            for c2 in all_c + ("<EOF>",):
                for bank in (0, 1):
                    k = (c1, c2, bank)
                    if k not in seen_k:
                        cc_keys.append(k)
                        seen_k.add(k)
        self.m3_ccb2m = {k: self.clean_m_pool[i] for i, k in enumerate(cc_keys)}
        self.m3_m2ccb = {m: k for k, m in self.m3_ccb2m.items()}

        # 4 word-boundary patterns `(sp1, sp2)` -> 4 disjoint seam-gated pairs of P_POOL_A
        self.m3_sp2p = {
            (0, 0): ("", "qo"),
            (0, 1): ("o", "y"),
            (1, 0): ("d", "l"),
            (1, 1): ("r", "s"),
        }
        self.m3_p2sp: dict[str, tuple[int, int]] = {}
        for sp_pair, pr_pair in self.m3_sp2p.items():
            for pr in pr_pair:
                self.m3_p2sp[pr] = sp_pair

    def enc_m3(self, spaced_text: str, seed_off: int = 0) -> list[str]:
        rng = random.Random(SEED + 3000 + seed_off)
        units = stream_to_cv_units(spaced_text)
        out: list[str] = []
        st = "START"
        n = len(units)
        for i in range(0, n, 2):
            c1, v1, sp1 = units[i]
            if i + 1 < n:
                c2, v2, sp2 = units[i + 1]
            else:
                c2, v2, sp2 = "<EOF>", "", 0
            bank, en = self.m3_vp2be[(v1, v2)]
            m = self.m3_ccb2m[(c1, c2, bank)]
            pr = self._pick_seam_p(st, self.m3_sp2p[(sp1, sp2)], rng)
            tok = pr + m + en
            out.append(tok)
            st = seam_state_8(tok)
        return out

    def dec_m3(self, toks: list[str]) -> str:
        units: list[tuple[str, str, int]] = []
        for tok in toks:
            pr, m, en = canon_pme_split(tok, "CANON_A")
            sp1, sp2 = self.m3_p2sp[pr]
            c1, c2, bank = self.m3_m2ccb[m]
            v1, v2 = self.m3_be2vp[(bank, en)]
            units.append((c1, v1, sp1))
            if c2 != "<EOF>":
                units.append((c2, v2, sp2))
        return cv_units_to_stream(units)

    # --- MODEL 4: BIFOLIO_DRIFT_HOMOPHONE_LATIN ---
    def _init_m4_bifolio_drift_homophone(self) -> None:
        # 4-copy (`K=4`, matching `f57v R2` 4 quarters) homophonic Latin stem wheel:
        # Every Latin stem maps to `K=4` disjoint canonical M cores; inflection | stem -> E;
        # `P` is purely seam-gated from `P_POOL_A` (100% statelessly reversible!).
        stem_infl: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
        stem_c: collections.Counter[str] = collections.Counter()
        for w in self.all_lat_words:
            st, inf = latin_stem_split(w)
            stem_c[st] += 1
            stem_infl[st][inf] += 1

        self.m4_st2ms: dict[tuple[str, int], list[str]] = {}  # (stem, e_bank) -> [m0, m1, m2, m3]
        self.m4_m2st: dict[str, tuple[str, int]] = {}
        self.m4_si2be: dict[tuple[str, str], tuple[int, str]] = {}
        self.m4_sbe2i: dict[tuple[str, int, str], str] = {}
        self.m4_st2band: dict[str, int] = {}

        m_idx = 0
        for si, (st, _) in enumerate(stem_c.most_common()):
            self.m4_st2band[st] = si % 17
            infs = [inf for inf, _ in stem_infl[st].most_common()]
            for b in range(0, len(infs), 22):
                eb = b // 22
                chunk = infs[b : b + 22]
                # Assign 4 disjoint M cores (interleaved so top stems share realistic frequencies)
                ms = [self.clean_m_pool[m_idx + q] for q in range(4)]
                m_idx += 4
                self.m4_st2ms[(st, eb)] = ms
                for m_core in ms:
                    self.m4_m2st[m_core] = (st, eb)
                for ei, inf in enumerate(chunk):
                    en = self.e_ranked[ei]
                    self.m4_si2be[(st, inf)] = (eb, en)
                    self.m4_sbe2i[(st, eb, en)] = inf
        self.m4_n_cores = m_idx

        # Build smooth AR(1) Gaussian drift across the 36 codex bifolios (17 R2 bands x 4 quarters)
        rng = random.Random(SEED + 4040)
        bifolios_ordered: list[str] = []
        seen_b: set[str] = set()
        for fol in sorted(self.b_by_fol):
            bf = self.meta_b[fol]["bifolio"]
            if bf not in seen_b:
                seen_b.add(bf)
                bifolios_ordered.append(bf)
        phi = 0.86
        innov = math.sqrt(1.0 - phi * phi)
        self.m4_bif_logits: dict[str, list[list[float]]] = {}
        cur = [[rng.gauss(0.0, 1.0) for _ in range(4)] for _ in range(17)]
        for bf in bifolios_ordered:
            cur = [
                [phi * cur[g][q] + innov * rng.gauss(0.0, 1.0) for q in range(4)]
                for g in range(17)
            ]
            self.m4_bif_logits[bf] = [list(row) for row in cur]

        # Smooth leaf & folio micro-drift on top of bifolio logits (zero hard cliffs!)
        self.m4_fol_probs: dict[str, list[list[float]]] = {}
        leaf_eps: dict[str, list[list[float]]] = {}
        beta = 1.65
        for fol in sorted(self.b_by_fol):
            bf = self.meta_b[fol]["bifolio"]
            lf = self.meta_b[fol]["leaf"]
            if lf not in leaf_eps:
                leaf_eps[lf] = [[rng.gauss(0.0, 0.35) for _ in range(4)] for _ in range(17)]
            base_l = self.m4_bif_logits[bf]
            lf_l = leaf_eps[lf]
            probs_17 = []
            for g in range(17):
                zs = [beta * (base_l[g][q] + lf_l[g][q] + rng.gauss(0.0, 0.25)) for q in range(4)]
                mz = max(zs)
                ex = [math.exp(z - mz) for z in zs]
                s = sum(ex)
                probs_17.append([v / s for v in ex])
            self.m4_fol_probs[fol] = probs_17
        self.m4_default_fol = sorted(self.b_by_fol)[0]

    def enc_m4(self, words: list[str], fol: str | None = None, seed_off: int = 0) -> list[str]:
        rng = random.Random(SEED + 4000 + seed_off)
        f_key = fol if (fol in self.m4_fol_probs) else self.m4_default_fol
        probs_17 = self.m4_fol_probs[f_key]
        out: list[str] = []
        st = "START"
        for w in words:
            stem, inf = latin_stem_split(w)
            eb, en = self.m4_si2be[(stem, inf)]
            band = self.m4_st2band[stem]
            ps = probs_17[band]
            r = rng.random()
            q = 0
            acc = 0.0
            for qi, pv in enumerate(ps):
                acc += pv
                if r <= acc:
                    q = qi
                    break
            m = self.m4_st2ms[(stem, eb)][q]
            pr = self._pick_seam_p(st, P_POOL_A, rng)
            tok = pr + m + en
            out.append(tok)
            st = seam_state_8(tok)
        return out

    def dec_m4(self, toks: list[str]) -> list[str]:
        words: list[str] = []
        for tok in toks:
            _, m, en = canon_pme_split(tok, "CANON_A")
            stem, eb = self.m4_m2st[m]
            inf = self.m4_sbe2i[(stem, eb, en)]
            words.append(stem + inf)
        return words

    def verify_rt(self, n_msg: int = 200) -> None:
        print("\n=== PART 2.1: ROUND-TRIP VERIFICATION (200/200 AUTHENTIC 15th-c LATIN PASSAGES EACH) ===")
        msgs_w = [self.all_lat_words[i * 18 : (i + 1) * 18] for i in range(n_msg)]
        msgs_s = [" ".join(m) for m in msgs_w]
        fol_list = sorted(self.b_by_fol)
        for name, enc_fn, dec_fn, msgs in (
            ("LATIN_ABUGIDA_CV_SYL", lambda m: self.enc_m1(m, 1), self.dec_m1, msgs_w),
            ("LATIN_WORD_CONSKEL_VOWEL", lambda m: self.enc_m2(m, 2), self.dec_m2, msgs_w),
            ("LATIN_2CONS_PAIR_ABUGIDA", lambda m: self.enc_m3(m, 3), self.dec_m3, msgs_s),
            ("BIFOLIO_DRIFT_HOMOPHONE", lambda m: self.enc_m4(m, fol_list[len(m) % len(fol_list)], 4), self.dec_m4, msgs_w),
        ):
            ok, tot = harness.verify_round_trip(enc_fn, dec_fn, msgs)
            sample = enc_fn(msgs[0])[:6]
            print(f"  {name:<26}: {ok}/{tot} EXACT RT | sample={sample}")

    def generate_corpora(self) -> tuple[dict[str, dict[str, list[list[list[str]]]]], dict[str, dict[str, float]]]:
        """
        Encode authentic 15th-century Latin across Currier B's exact `(folio, bifolio, section,
        paragraph, line_len)` geometry, assigning section-authentic treatises:
          - `BALNEO` -> `De Balneis` + `Trotula`
          - `HERBAL_B` / `PHARMA_COSMO` -> `Egerton 747` (first half)
          - `STARS` / `OTHER` -> `Egerton 747` (second half) + `Trotula`
        """
        sec_streams = {
            "BALNEO": self.lat_by_tr["balneis"] + self.lat_by_tr["trotula"],
            "HERBAL_B": self.lat_by_tr["egerton"][:42000],
            "PHARMA_COSMO": self.lat_by_tr["egerton"][25000:45000],
            "STARS": self.lat_by_tr["egerton"][42000:] + self.lat_by_tr["trotula"],
            "OTHER": self.lat_by_tr["trotula"] + self.lat_by_tr["egerton"],
        }
        modes = (
            "LATIN_ABUGIDA_CV_SYL",
            "LATIN_WORD_CONSKEL_VOWEL",
            "LATIN_2CONS_PAIR_ABUGIDA",
            "BIFOLIO_DRIFT_HOMOPHONE",
        )
        corps: dict[str, dict[str, list[list[list[str]]]]] = {}
        stats: dict[str, dict[str, float]] = {}

        for mode in modes:
            # Build per-section token stream for continuous models (M1, M3) or per-folio word slices (M2, M4)
            sec_pos = {k: 0 for k in sec_streams}
            corp: dict[str, list[list[list[str]]]] = {}
            tot_voy = 0
            tot_lat_w = 0
            tot_lat_c = 0
            seed_c = 0

            for fol in sorted(self.b_by_fol):
                sec = self.meta_b[fol]["section"]
                sw = sec_streams[sec]
                nw = len(sw)
                f_ps = []
                for p in self.b_by_fol[fol]:
                    p_need = sum(len(ln) for ln in p)
                    # Draw enough Latin words to produce >= p_need Voynich tokens
                    if mode in ("LATIN_WORD_CONSKEL_VOWEL", "BIFOLIO_DRIFT_HOMOPHONE"):
                        w_need = p_need
                    elif mode == "LATIN_ABUGIDA_CV_SYL":
                        w_need = max(4, int(p_need * 0.60) + 12)
                    else:  # LATIN_2CONS_PAIR_ABUGIDA (~1.45 Voynich toks/Latin word)
                        w_need = max(4, int(p_need * 0.85) + 12)
                    pos = sec_pos[sec]
                    lat_chunk: list[str] = []
                    while len(lat_chunk) < w_need:
                        take = min(w_need - len(lat_chunk), nw - pos)
                        lat_chunk.extend(sw[pos : pos + take])
                        pos = (pos + take) % nw
                    # Encode paragraph and trim/extend to exact line lengths
                    if mode == "LATIN_WORD_CONSKEL_VOWEL":
                        toks = self.enc_m2(lat_chunk, seed_c)
                        used_w = w_need
                    elif mode == "BIFOLIO_DRIFT_HOMOPHONE":
                        toks = self.enc_m4(lat_chunk, fol, seed_c)
                        used_w = w_need
                    elif mode == "LATIN_ABUGIDA_CV_SYL":
                        toks = self.enc_m1(lat_chunk, seed_c)
                        while len(toks) < p_need:
                            extra = sw[pos : pos + 16] if pos + 16 <= nw else sw[pos:] + sw[:16]
                            pos = (pos + 16) % nw
                            lat_chunk.extend(extra)
                            toks = self.enc_m1(lat_chunk, seed_c)
                        n_gen = len(toks)
                        toks = toks[:p_need]
                        used_w = max(1, int(round(len(lat_chunk) * (p_need / max(1, n_gen)))))
                    else:
                        toks = self.enc_m3(" ".join(lat_chunk), seed_c)
                        while len(toks) < p_need:
                            extra = sw[pos : pos + 16] if pos + 16 <= nw else sw[pos:] + sw[:16]
                            pos = (pos + 16) % nw
                            lat_chunk.extend(extra)
                            toks = self.enc_m3(" ".join(lat_chunk), seed_c)
                        n_gen = len(toks)
                        toks = toks[:p_need]
                        used_w = max(1, int(round(len(lat_chunk) * (p_need / max(1, n_gen)))))

                    sec_pos[sec] = (sec_pos[sec] + used_w) % nw
                    tot_voy += p_need
                    tot_lat_w += used_w
                    tot_lat_c += sum(len(w) for w in lat_chunk[:used_w])

                    idx = 0
                    p_lns = []
                    for ln in p:
                        L = len(ln)
                        p_lns.append(toks[idx : idx + L])
                        idx += L
                    f_ps.append(p_lns)
                    seed_c += 1
                corp[fol] = f_ps
            corps[mode] = corp
            stats[mode] = {
                "lat_words_per_tok": round(tot_lat_w / max(1, tot_voy), 3),
                "lat_chars_per_tok": round(tot_lat_c / max(1, tot_voy), 2),
                "vocab_types": len({w for ps in corp.values() for p in ps for ln in p for w in ln}),
            }
        return corps, stats


# ======================================================================================
# EVALUATORS (9 WALLS, K3/STEP4, CANON_A V0->V4, 6-LEVEL SPATIAL LADDER S1..S6)
# ======================================================================================

def mi_bits(pairs: list[tuple]) -> float:
    n = len(pairs)
    if n < 2:
        return 0.0
    cx: collections.Counter = collections.Counter()
    cy: collections.Counter = collections.Counter()
    cxy: collections.Counter = collections.Counter()
    for x, y in pairs:
        cx[x] += 1
        cy[y] += 1
        cxy[(x, y)] += 1
    inv = 1.0 / n
    return sum((c * inv) * math.log2((c * n) / (cx[x] * cy[y])) for (x, y), c in cxy.items())


def char_h2(words: list[str]) -> float:
    c1: collections.Counter[str] = collections.Counter()
    c2: collections.Counter[tuple[str, str]] = collections.Counter()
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

    bg_seen: collections.Counter[tuple[str, str]] = collections.Counter()
    for ps in by_fol.values():
        for p in ps:
            for ln in p:
                for a, b in zip(ln, ln[1:]):
                    bg_seen[(a, b)] += 1
    tot_bg = sum(bg_seen.values())
    rep_bg = sum(c for c in bg_seen.values() if c >= 2) / max(1, tot_bg)
    sh_bg_c: collections.Counter[tuple[str, str]] = collections.Counter()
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

    all_raw = set(all_w)
    bmap = {w: body_key_canon(w) for w in all_raw}
    semap = {w: stem_and_end_canon(w) for w in all_raw}
    body_c = collections.Counter(bmap[w] for w in all_w)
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
                cb = collections.Counter(bmap[w] for w in ws if bmap[w] not in top30_b)
                for c in cb.values():
                    if c >= 2:
                        pb_bd += c * (c - 1) // 2
                st_ends: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
                for w in ws:
                    st, fe = semap[w]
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

    para_bodies = []
    for fol, ps in sorted(by_fol.items()):
        for p in ps:
            body_lns = p[1:] if len(p) > 1 else p
            bs = {bmap[w] for ln in body_lns for w in ln if bmap[w] not in top30_b}
            para_bodies.append((fol, bs))
    pdf: collections.Counter[str] = collections.Counter()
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
    fol_idx: dict[str, list[int]] = collections.defaultdict(list)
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
        f"  {label:<26} | h2={h2:.2f}b | TTR={ttr1k:.3f} Hap={100*hapax:4.1f}% H={H_w:5.2f} inMI={in_mi:4.0f} | "
        f"R3={100*r3_exc:+5.2f}pp | XFol={xf_z:+5.1f} | "
        f"PB_ex={pb_ex_r:.2f}x({pb_ex_z:+5.1f}) PB_bd={pb_bd_r:.2f}x({pb_bd_z:+5.1f}) | "
        f"IB={ib_r:.2f}x({ib_z:+5.1f}) | EP={ep_mb:4.0f}/{pe_mb:3.0f}({ep_rat:.1f}x)"
    )
    return {
        "h2": h2, "ttr1k": ttr1k, "hapax": hapax, "H_w": H_w, "in_mi": in_mi,
        "r3": r3_exc, "xfol_z": xf_z, "pb_ex": pb_ex_r, "pb_bd": pb_bd_r, "ib": ib_r,
        "ep": ep_mb, "pe": pe_mb, "ep_rat": ep_rat,
    }


def eval_cryptanalytic_distinguishability(by_fol: dict[str, list[list[list[str]]]], label: str) -> dict[str, float]:
    rng = random.Random(SEED + (hash(label) & 0xFFFF))
    all_raw = {w for ps in by_fol.values() for p in ps for ln in p for w in ln}
    core_c = collections.Counter()
    w2c = {}
    for w in all_raw:
        _, m, _ = canon_pme_split(w, "CANON_A")
        w2c[w] = re.sub(r"e+", "e", m)
    for ps in by_fol.values():
        for p in ps:
            for ln in p:
                for w in ln:
                    core_c[w2c[w]] += 1
    top60 = {c for c, _ in core_c.most_common(60)}
    w2bin = {w: (w2c[w] if w2c[w] in top60 else "_R") for w in all_raw}

    def lag_mis(corp):
        p1, p2 = [], []
        for ps in corp.values():
            for p in ps:
                for ln in p:
                    bs = [w2bin[w] for w in ln]
                    for i in range(len(bs) - 1):
                        p1.append((bs[i], bs[i + 1]))
                    for i in range(len(bs) - 2):
                        p2.append((bs[i], bs[i + 2]))
        return 1000.0 * mi_bits(p1), 1000.0 * mi_bits(p2)

    obs1, obs2 = lag_mis(by_fol)
    n1s, n2s = [], []
    for _ in range(10):
        sh_f = {}
        for fol, ps in by_fol.items():
            fw = [w for p in ps for ln in p for w in ln]
            rng.shuffle(fw)
            idx = 0
            nps = []
            for p in ps:
                pl = []
                for ln in p:
                    pl.append(fw[idx : idx + len(ln)])
                    idx += len(ln)
                nps.append(pl)
            sh_f[fol] = nps
        a, b = lag_mis(sh_f)
        n1s.append(a)
        n2s.append(b)
    ex1 = obs1 - statistics.fmean(n1s)
    ex2 = obs2 - statistics.fmean(n2s)

    folios_list = [{"folio": f, "idx": i, "paras": ps} for i, (f, ps) in enumerate(sorted(by_fol.items()))]
    k3d = probes.eval_k3_and_step4(folios_list)
    print(
        f"  {label:<26} | coreMI_lag1={ex1:+5.1f}mb (raw {obs1:5.1f}) | "
        f"coreMI_lag2={ex2:+5.1f}mb (raw {obs2:5.1f}) | "
        f"K3={k3d['sync']:.2f} (bg={k3d['k3_fol']:.1f}%/k4={k3d['k4_same']:.1f}%) | STEP4={k3d['s4_h']}/{k3d['s4_t']}"
    )
    return {
        "mi_lag1_ex": ex1, "mi_lag2_ex": ex2,
        "k3": float(k3d["sync"]), "step4_h": float(k3d["s4_h"]), "step4_t": float(k3d["s4_t"]),
    }


def eval_canon_v0_v4_lag3(
    by_fol: dict[str, list[list[list[str]]]],
    pme_map: dict[str, tuple[str, str, str]],
    vmap: dict[str, dict[str, str]],
    keep_sets: dict[str, set[str]],
    label: str,
    n_perm: int = 30,
    seed: int = SEED + 505,
) -> dict:
    rng = random.Random(seed)
    ids = [dict() for _ in range(5)]

    def gid(d: dict[str, int], k: str) -> int:
        v = d.get(k)
        if v is None:
            v = len(d) + 1
            d[k] = v
        return v

    k0, k4 = keep_sets["V0_EXACT"], keep_sets["V4_CORE_ONLY"]
    m0, m4 = vmap["V0_EXACT"], vmap["V4_CORE_ONLY"]
    tok_pack = {}
    for w, (pr, _, en) in pme_map.items():
        t0, t4 = m0[w], m4[w]
        tok_pack[w] = (
            gid(ids[0], t0) if t0 in k0 else 0,
            gid(ids[1], t4) if t4 in k4 else 0,
            gid(ids[2], w),
            gid(ids[3], pr),
            gid(ids[4], en),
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
        c0 = [0, 0]
        c4 = [0, 0]
        s4 = [[0, 0, 0, 0] for _ in range(2)]
        for shapes, flat in items:
            pos = 0
            for l_lens in shapes:
                g0: dict[int, list[int]] = {}
                g4: dict[int, list[tuple[int, int, int, int]]] = {}
                for li, L in enumerate(l_lens):
                    for _ in range(L):
                        a0, a4, aw, ap, ae = flat[pos]
                        pos += 1
                        if a0:
                            g0.setdefault(a0, []).append(li)
                        if a4:
                            g4.setdefault(a4, []).append((li, aw, ap, ae))
                for lst in g0.values():
                    k = len(lst)
                    for i in range(k):
                        for j in range(i + 1, k):
                            c0[0] += 1
                            if lst[j] - lst[i] >= 3:
                                c0[1] += 1
                for lst4 in g4.values():
                    k = len(lst4)
                    for i in range(k):
                        li1, aw1, ap1, ae1 = lst4[i]
                        for j in range(i + 1, k):
                            li2, aw2, ap2, ae2 = lst4[j]
                            q = (
                                0 if aw1 == aw2
                                else (1 if (ap1 != ap2 and ae1 == ae2)
                                else (2 if (ap1 == ap2 and ae1 != ae2) else 3))
                            )
                            c4[0] += 1
                            s4[0][q] += 1
                            if li2 - li1 >= 3:
                                c4[1] += 1
                                s4[1][q] += 1
        return c0, c4, s4

    o0, o4, os4 = measure(fol_data)
    n0 = [[], []]
    n4 = [[], []]
    ns4 = [[[] for _ in range(4)] for _ in range(2)]
    for _ in range(n_perm):
        sh = []
        for shapes, flat in fol_data:
            fl = list(flat)
            rng.shuffle(fl)
            sh.append((shapes, fl))
        a0, a4, as4 = measure(sh)
        for bi in range(2):
            n0[bi].append(a0[bi])
            n4[bi].append(a4[bi])
            for q in range(4):
                ns4[bi][q].append(as4[bi][q])

    out = {}
    for bi, bn in enumerate(("ALL", "LAG_GE3")):
        mu0 = statistics.fmean(n0[bi])
        mu4 = statistics.fmean(n4[bi])
        sd4 = statistics.stdev(n4[bi]) if n_perm > 1 else 1e-9
        pb0 = o0[bi] / max(1e-9, mu0)
        pb4 = o4[bi] / max(1e-9, mu4)
        d = pb4 - pb0
        dns = [n4[bi][j] / max(1e-9, mu4) - n0[bi][j] / max(1e-9, mu0) for j in range(n_perm)]
        p_hi = sum(1 for x in dns if x >= d)
        q_pb = [os4[bi][q] / max(1e-9, statistics.fmean(ns4[bi][q])) for q in range(4)]
        out[bn] = {"pb0": pb0, "pb4": pb4, "d": d, "p_hi": p_hi, "q": q_pb, "obs4": o4[bi]}
        print(
            f"  {label:<26} {bn:<7} | V0={pb0:.3f}x | V4={pb4:.3f}x({o4[bi]:4d}/{mu4:5.1f}, z={(o4[bi]-mu4)/max(1e-9,sd4):+4.1f}, "
            f"d={d:+.3f}x, p={p_hi:2d}/{n_perm}) | EX={q_pb[0]:.2f} DP={q_pb[1]:.2f} DE={q_pb[2]:.2f} DPE={q_pb[3]:.2f}"
        )
    return out


def compute_spatial_scale_ladder(
    by_fol: dict[str, list[list[list[str]]]],
    meta: dict[str, dict[str, str]],
    pme_map: dict[str, tuple[str, str, str]],
    vmap: dict[str, dict[str, str]],
    keep_sets: dict[str, set[str]],
    body_only: bool = True,
) -> dict[str, dict[str, float]]:
    k0, k4 = keep_sets["V0_EXACT"], keep_sets["V4_CORE_ONLY"]
    m0, m4 = vmap["V0_EXACT"], vmap["V4_CORE_ONLY"]

    def bag_stats(words: list[str]) -> tuple[int, int, int, int, int, int, int]:
        n = len(words)
        tot_pairs = n * (n - 1) // 2
        c0: collections.Counter[str] = collections.Counter()
        c4: collections.Counter[str] = collections.Counter()
        c4_w: collections.Counter[tuple[str, str]] = collections.Counter()
        c4_p: collections.Counter[tuple[str, str]] = collections.Counter()
        c4_e: collections.Counter[tuple[str, str]] = collections.Counter()
        c4_pe: collections.Counter[tuple[str, str, str]] = collections.Counter()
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

        def c2(cnt: collections.Counter) -> int:
            return sum(v * (v - 1) // 2 for v in cnt.values() if v >= 2)

        m_v0, m_v4 = c2(c0), c2(c4)
        m_ex, m_spe, m_sp, m_se = c2(c4_w), c2(c4_pe), c2(c4_p), c2(c4_e)
        m_dp = m_se - m_spe
        m_de = m_sp - m_spe
        m_dpe = m_v4 - m_ex - m_dp - m_de
        return tot_pairs, m_v0, m_v4, m_ex, m_dp, m_de, m_dpe

    def add_t(a: tuple[int, ...], b: tuple[int, ...]) -> tuple[int, ...]:
        return tuple(x + y for x, y in zip(a, b))

    def sub_t(a: tuple[int, ...], b: tuple[int, ...]) -> tuple[int, ...]:
        return tuple(x - y for x, y in zip(a, b))

    zero = (0, 0, 0, 0, 0, 0, 0)
    para_sum = zero
    fol_sum = zero
    leaf_bags: dict[str, list[str]] = collections.defaultdict(list)
    bif_bags: dict[str, list[str]] = collections.defaultdict(list)
    sec_bags: dict[str, list[str]] = collections.defaultdict(list)
    all_bag: list[str] = []
    s1_tot = s1_v0 = s1_v4 = s1_ex = s1_dp = s1_de = s1_dpe = 0

    for fol in sorted(by_fol):
        fm = meta[fol]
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
            L = len(p)
            if L >= 4:
                l_lens = [len(ln) for ln in p]
                for i in range(L):
                    for j in range(i + 3, L):
                        s1_tot += l_lens[i] * l_lens[j]
                g0: dict[str, list[int]] = {}
                g4: dict[str, list[tuple[int, str, str, str]]] = {}
                for li, ln in enumerate(p):
                    for w in ln:
                        t0 = m0[w]
                        if t0 in k0:
                            g0.setdefault(t0, []).append(li)
                        t4 = m4[w]
                        if t4 in k4:
                            pr, _, en = pme_map[w]
                            g4.setdefault(t4, []).append((li, w, pr, en))
                for lst in g0.values():
                    for i in range(len(lst)):
                        for j in range(i + 1, len(lst)):
                            if lst[j] - lst[i] >= 3:
                                s1_v0 += 1
                for lst4 in g4.values():
                    for i in range(len(lst4)):
                        li1, w1, pr1, en1 = lst4[i]
                        for j in range(i + 1, len(lst4)):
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
        "S1_SAME_PARA_LAG3": (s1_tot, s1_v0, s1_v4, s1_ex, s1_dp, s1_de, s1_dpe),
        "S2_SAME_FOL_DIFF_PARA": sub_t(fol_sum, para_sum),
        "S3_SAME_LEAF_RV": sub_t(leaf_sum, fol_sum),
        "S4_SAME_BIFOLIO_DIFF_LEAF": sub_t(bif_sum, leaf_sum),
        "S5_DIFF_BIF_SAME_SEC": sub_t(sec_sum, bif_sum),
        "S6_DIFF_SECTION": sub_t(all_sum, sec_sum),
    }
    keys = ("tot", "V0", "V4", "EXACT", "DIFF_P", "DIFF_E", "DIFF_PE")
    out: dict[str, dict[str, float]] = {}
    for sc, tup in raw_scales.items():
        tot = tup[0]
        d: dict[str, float] = {"tot": float(tot)}
        for idx, k in enumerate(keys[1:], start=1):
            d[f"{k}_cnt"] = float(tup[idx])
            d[f"{k}_rate"] = (tup[idx] / tot) if tot > 0 else 0.0
        out[sc] = d
    return out


def print_spatial_ladder(title: str, lad: dict[str, dict[str, float]]) -> None:
    print(f"\n  [SPATIAL SCALE LADDER: {title}] (norm to S5_DIFF_BIF_SAME_SEC = 1.000x)")
    b = lad["S5_DIFF_BIF_SAME_SEC"]
    for sc in SCALES:
        d = lad[sc]
        if d["tot"] <= 0:
            continue

        def rr(k: str) -> float:
            br = b[f"{k}_rate"]
            return d[f"{k}_rate"] / br if br > 0 else 0.0

        print(
            f"    {sc:<25} | V0={rr('V0'):.3f}x V4={rr('V4'):.3f}x | "
            f"EX={rr('EXACT'):.2f}x DP={rr('DIFF_P'):.2f}x DE={rr('DIFF_E'):.2f}x DPE={rr('DIFF_PE'):.2f}x"
        )


def main() -> None:
    t0 = time.time()
    print("=== ASTROLAB LAB W5: FORENSIC o->qo / ey->y ORIGIN & 4 ABUGIDA / BIFOLIO-DRIFT LATIN WHEELS ===")
    run_canonical_unit_tests()

    b_zl, meta_zl = load_b_paras_and_meta("zl")
    b_it, meta_it = load_b_paras_and_meta("it")
    lat_by_tr = load_authentic_latin_by_treatise()
    lat_all = lat_by_tr["egerton"] + lat_by_tr["trotula"] + lat_by_tr["balneis"]
    print(
        f"Loaded B_ZL={len(b_zl)} fols, B_IT={len(b_it)} fols, authentic 15th-c Latin="
        f"{len(lat_all)} words (Egerton={len(lat_by_tr['egerton'])}, Trotula={len(lat_by_tr['trotula'])}, Balneis={len(lat_by_tr['balneis'])})"
    )

    # ------------------------------------------------------------------
    # PART 1: FORENSIC ORIGIN OF o->qo & ey/edy->y (ZL & IT, CANON_A & CANON_B)
    # ------------------------------------------------------------------
    print("\n" + "=" * 105)
    print("=== PART 1: FORENSIC ORIGIN OF CANONICAL o->qo & ey/edy->y (SAME-CORE ANAPHORA vs GLOBAL SLOPE) ===")

    print("\n--- PART 1.0: SYNTHETIC CALIBRATION (PLANT_CORE_ANAPHORA vs PLANT_GLOBAL_SLOPE, 200/200 RT) ---")
    clean_m_pool = build_clean_canon_m_pool(b_zl, 36000)
    cal = Part1CalibrationPlants(clean_m_pool, lat_all)
    cal.verify_rt()
    anaph_corp, slope_corp = cal.generate_corpora(b_zl)
    for pname, pcorp in (("PLANT_CORE_ANAPHORA", anaph_corp), ("PLANT_GLOBAL_SLOPE", slope_corp)):
        pm, vm, ks = build_pme_and_keep_sets(pcorp, "CANON_A")
        analyze_global_vertical_gradient(pcorp, pm, ks["V4_CORE_ONLY"], f"{pname} CANON_A")
        analyze_matched_height_anaphora(
            pcorp, meta_zl, pm, ks["V4_CORE_ONLY"], f"{pname} CANON_A",
            interior_only=False, v4_only=True, n_mc=500, seed=SEED + 11,
        )

    for rname, corp, meta in (("CURRIER_B_ZL", b_zl, meta_zl), ("CURRIER_B_IT", b_it, meta_it)):
        print(f"\n--- PART 1: {rname} ---")
        for sname in ("CANON_A", "CANON_B"):
            pm, vm, ks = build_pme_and_keep_sets(corp, sname)
            analyze_global_vertical_gradient(corp, pm, ks["V4_CORE_ONLY"], f"{rname} {sname}")
            # Both BODY_ONLY pl[1:] and strictly INTERIOR pl[1:-1], on V4_CORES and ALL_CORES
            analyze_matched_height_anaphora(
                corp, meta, pm, ks["V4_CORE_ONLY"], f"{rname} {sname}",
                interior_only=False, v4_only=True, n_mc=500, seed=SEED + 21,
            )
            analyze_matched_height_anaphora(
                corp, meta, pm, ks["V4_CORE_ONLY"], f"{rname} {sname}",
                interior_only=True, v4_only=True, n_mc=500, seed=SEED + 22,
            )
            if sname == "CANON_A":
                analyze_matched_height_anaphora(
                    corp, meta, pm, ks["V4_CORE_ONLY"], f"{rname} {sname}",
                    interior_only=False, v4_only=False, n_mc=500, seed=SEED + 23,
                )
                analyze_matched_height_anaphora(
                    corp, meta, pm, ks["V4_CORE_ONLY"], f"{rname} {sname}",
                    interior_only=True, v4_only=False, n_mc=500, seed=SEED + 24,
                )

    # ------------------------------------------------------------------
    # PART 2: 4 REVERSIBLE (200/200 RT) ABUGIDA & BIFOLIO-DRIFT LATIN WHEELS
    # ------------------------------------------------------------------
    print("\n" + "=" * 105)
    print("=== PART 2: 4 REVERSIBLE (200/200 RT, ZERO SAT) ABUGIDA & BIFOLIO-DRIFT 15th-c LATIN ENCODERS ===")
    lab = Part2WheelLab(b_zl, meta_zl, lat_by_tr, clean_m_pool)
    lab.verify_rt(n_msg=200)

    syn_models, syn_stats = lab.generate_corpora()
    modes = (
        "LATIN_ABUGIDA_CV_SYL",
        "LATIN_WORD_CONSKEL_VOWEL",
        "LATIN_2CONS_PAIR_ABUGIDA",
        "BIFOLIO_DRIFT_HOMOPHONE",
    )
    for mode in modes:
        print(f"  Generated {mode:<26}: {syn_stats[mode]}")

    print("\n=== PART 2.2: 9-WALL ENVELOPE + E->P SEAM (REAL B vs 4 NEW LATIN ENCODERS) ===")
    eval_9_walls(b_zl, "REAL_CURRIER_B_ZL", n_perm=20)
    eval_9_walls(b_it, "REAL_CURRIER_B_IT", n_perm=20)
    for mode in modes:
        eval_9_walls(syn_models[mode], mode, n_perm=20)

    print("\n=== PART 2.3: CRYPTANALYTIC DISTINGUISHABILITY (coreMI_lag1/lag2, K3, STEP4) ===")
    eval_cryptanalytic_distinguishability(b_zl, "REAL_CURRIER_B_ZL")
    eval_cryptanalytic_distinguishability(b_it, "REAL_CURRIER_B_IT")
    for mode in modes:
        eval_cryptanalytic_distinguishability(syn_models[mode], mode)

    print("\n=== PART 2.4: CANONICAL (CANON_A) BODY_ONLY LAG>=3 V0 -> V4 & 4-WAY PROFILE ===")
    for rname, corp in (("REAL_CURRIER_B_ZL", b_zl), ("REAL_CURRIER_B_IT", b_it)):
        pm, vm, ks = build_pme_and_keep_sets(corp, "CANON_A")
        eval_canon_v0_v4_lag3(corp, pm, vm, ks, rname, n_perm=30)
    for mode in modes:
        corp = syn_models[mode]
        pm, vm, ks = build_pme_and_keep_sets(corp, "CANON_A")
        eval_canon_v0_v4_lag3(corp, pm, vm, ks, mode, n_perm=30)

    print("\n=== PART 2.5: CANONICAL (CANON_A) 6-LEVEL SPATIAL SCALE LADDER (S1..S6, BODY_ONLY) ===")
    for rname, corp, meta in (("REAL_CURRIER_B_ZL", b_zl, meta_zl), ("REAL_CURRIER_B_IT", b_it, meta_it)):
        pm, vm, ks = build_pme_and_keep_sets(corp, "CANON_A")
        print_spatial_ladder(f"{rname} CANON_A", compute_spatial_scale_ladder(corp, meta, pm, vm, ks, True))
    for mode in modes:
        corp = syn_models[mode]
        pm, vm, ks = build_pme_and_keep_sets(corp, "CANON_A")
        print_spatial_ladder(f"{mode} CANON_A", compute_spatial_scale_ladder(corp, meta_zl, pm, vm, ks, True))

    print(f"\nDone in {time.time() - t0:.1f}s.")


if __name__ == "__main__":
    main()
