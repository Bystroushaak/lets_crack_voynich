#!/usr/bin/env python3
"""
W9 forensic dissection of Currier B's `E_{t-1} -> M_t` seam (`+77.2/+69.0 mbit`)
and 4 strictly reversible (`200/200` RT, ZERO SAT) Markov-screened compositional
`(P|M|E)` continuous-stream 15th-century Latin encoders (`Egerton 747`, `Trotula`,
`De Balneis`) evaluated on `ZL` & `IT` (`CANON_A` `sh`-intact).

Part 1 — Forensic Dissection of Real Currier B's `dH(M_t | E_{t-1})`:
  1. Bare-prefix (`P_t == ""`) vs Through-prefix (`P_t != ""`) decomposition:
       (a) ALL transitions (`dH(M|E)`, `dH(M|M,E-E)`, `dH(M|P,E-P)`),
       (b) `P_t == ""` (where `head(M_t)` IS the word's first glyph),
       (c) `P_t != ""` unconditioned AND conditioned on exact `P_t`, plus per-`P_t`
           breakdown across `qo, o, y, d, l, r, s` (both 8-state `E` and 22-state `fine_end`),
       (d) `head(M_t)` (first atomic glyph of `M_t`) vs interior `M_t | head(M_t)`
           conditioned on `P_t` across `ALL`, `P_t == ""`, and `P_t != ""`.
       Calibrated against `CHAIN_WORDS` (8-state surface word chain) and `E_TO_P_ONLY_NULL`
       (synthetic null where `E_{t-1}` only drives `P_t` and `M_t ~ P(M | P_t)`).
  2. Top-20 `(E_{t-1}, M_t)` MI/PMI drivers on `ZL` & `IT` separately for `P_t == ""`
     and `P_t != ""` (including `P`-conditioned excess).
  3. Forward vs Backward CV-tuned blind `ODD -> EVEN` screening asymmetry:
       `dH(M_t|E_{t-1})`, `dH(P_t|E_{t-1})`, `dH(P_t|M_{t-1})`, `dH(P_t|M_{t-1},E_{t-1})-dH(P_t|E_{t-1})`
       vs `dH(M_{t-1}|P_t)`, `dH(E_{t-1}|P_t)`, `dH(E_{t-1}|M_t)`,
       `dH(M_{t-1}|M_t,P_t)-dH(M_{t-1}|P_t)`, `dH(M_{t-1}|M_t,E_{t-1})-dH(M_{t-1}|E_{t-1})`.

Part 2 — 4 Strictly Reversible (`200/200` EXACT RT, ZERO SAT, 0% `CANON_A` leak)
Markov-Screened Compositional `(P|M|E)` Continuous-Stream 15th-c Latin Encoders:
  1. `CHAIN_3CHAR_PME`: continuous folded 17-char `R2` Latin letter stream (+ space)
     packed into compositional 3-4 char `(P_t, M_t, E_t)` slices.
  2. `CHAIN_VAR_BOUNDARY_PME`: variable-length `(P|M|E)` cutting continuous Latin at
     natural vowel/space/consonant boundaries (`leading vowel/space -> P`,
     `consonant cluster/nucleus -> M`, `trailing vowel/coda -> E`).
  3. `CHAIN_2PART_STEM_BRIDGE`: bridges Latin word boundaries by fusing frequent
     prepositions/conjunctions into `P_t`, globally consistent inflectional endings into
     `E_t`, and 2-part split bridges for long stems via 4 dedicated bridge endings.
  4. `CHAIN_VAR_BIFDRIFT_E`: same variable-length Markov-screened `(P|M|E)` stream as #2
     over 11 ending classes PLUS smooth AR(1) bifolio drift on `K=2` `E`-slot ending
     variants (NO `M` core homophones!).
"""

from __future__ import annotations

import bisect
import collections
import math
import random
import re
import statistics
import sys
import time
from pathlib import Path

import numpy as np

LAB = Path(__file__).resolve().parents[3]
if str(LAB) not in sys.path:
    sys.path.insert(0, str(LAB))

import harness
import probes
from box.plaintext import folded17

SEED = 20270101 + 99
ZL_PATH = Path("~/public/tmp/voynich/data/ZL3b-n.txt").expanduser()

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
P_POOL_A = ("", "qo", "o", "y", "d", "l", "r", "s")
VOWEL_TOKS = frozenset({"e", "o", "a", "i"})

SCALES = (
    "S1_SAME_PARA_LAG3",
    "S2_SAME_FOL_DIFF_PARA",
    "S3_SAME_LEAF_RV",
    "S4_SAME_BIFOLIO_DIFF_LEAF",
    "S5_DIFF_BIF_SAME_SEC",
    "S6_DIFF_SECTION",
)

LATIN_18_CHARS = tuple(folded17.LETTERS) + (" ",)
LATIN_VOWELS = frozenset("aeiou")
LATIN_CONSONANTS = frozenset(c for c in folded17.LETTERS if c not in LATIN_VOWELS)

LATIN_TOP17_SUFS = (
    "atur", "itur", "ibus", "orum", "unt",
    "um", "is", "em", "us", "am", "at", "es", "et", "it",
    "a", "e", "i",
)
FUNC7_LATIN = ("et", "in", "de", "ad", "cum", "non", "ut")


def unpack_bench_state(w: str) -> str:
    return re.sub(r"(ch|sh)c([ktpf])h", r"\1\2ch", w)


def tokenize_canon(w: str) -> list[str]:
    return ATOMIC_RE.findall(unpack_bench_state(w))


def canon_pme_split(w: str, mode: str = "CANON_A") -> tuple[str, str, str]:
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
    if len(rem) >= 2 and rem[0] in P_CANON_A:
        if rem[0] == "qo" or any(t not in VOWEL_TOKS for t in rem[1:]):
            p = rem[0]
            rem = rem[1:]
    return p, "".join(rem), "".join(e_toks)


def run_canonical_unit_tests() -> None:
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
    for w, exp in expected_a.items():
        got = canon_pme_split(w, "CANON_A")
        assert got == exp, f"CANON_A mismatch on {w}: {got} vs {exp}"
        assert got[0] + got[1] + got[2] == unpack_bench_state(w)
    print("  [UNIT TESTS PASSED] 11/11 CANON_A sh-intact assertions green.")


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


def core_canon(w: str) -> str:
    _, m, _ = canon_pme_split(w, "CANON_A")
    return re.sub(r"e+", "e", m)


def core_head_canon(m: str) -> str:
    toks = ATOMIC_RE.findall(m)
    return toks[0] if toks else ""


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


def fold_latin_word_17(w: str) -> str:
    arr = folded17.fold(w)
    return folded17.unfold(arr)


def load_authentic_latin_by_treatise() -> dict[str, list[str]]:
    out: dict[str, list[str]] = {}
    for key, name in (
        ("egerton", "latin_herbarium_egerton747.txt"),
        ("trotula", "latin_trotula.txt"),
        ("balneis", "latin_viterbo_de_balneis.txt"),
    ):
        txt = (probes.PERIOD_DIR / name).read_text(encoding="utf-8", errors="ignore").lower()
        ws = [fold_latin_word_17(w) for w in re.findall(r"[a-z]+", txt)]
        out[key] = [w for w in ws if w]
    return out


def build_pme_and_keep_sets(
    by_fol: dict[str, list[list[list[str]]]],
) -> tuple[dict[str, tuple[str, str, str]], dict[str, dict[str, str]], dict[str, set[str]]]:
    all_raw = {w for ps in by_fol.values() for p in ps for ln in p for w in ln}
    pme_map = {w: canon_pme_split(w, "CANON_A") for w in all_raw}
    vmap: dict[str, dict[str, str]] = {"V0_EXACT": {}, "V4_CORE_ONLY": {}}
    for w in all_raw:
        _, m, _ = pme_map[w]
        mc = re.sub(r"e+", "e", m)
        vmap["V0_EXACT"][w] = w
        vmap["V4_CORE_ONLY"][w] = mc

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
    keep_sets = {
        "V0_EXACT": {k for k, cnt in c0.items() if k not in top30_0 and cnt >= 2},
        "V4_CORE_ONLY": {k for k, cnt in c4.items() if k not in top30_4 and cnt >= 2},
    }
    return pme_map, vmap, keep_sets


def build_clean_canon_m_pool(
    b_by_fol: dict[str, list[list[list[str]]]],
    need_n: int,
) -> list[str]:
    """
    Build `need_n` unique canonical `M` cores passing `canon_pme_split(p+m+e) == (p,m,e)`
    across all `p in P_POOL_A` and `e in CANON_ENDS_STR`, prioritizing real Currier B cores.
    """
    def is_clean_m(m: str) -> bool:
        if not m or re.search(r"(ch|sh)c([ktpf])h", m) or m[-1] in "eodai":
            return False
        for pr in P_POOL_A:
            for en in CANON_ENDS_STR:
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

    heads = ("ch", "sh", "k", "t", "p", "f", "ckh", "cth")
    mids = ("e", "o", "ee", "eo", "k", "t", "ch", "sh", "ke", "te", "ko", "to", "ckh", "cth", "pe", "fe")
    tails = ("k", "t", "p", "f", "ch", "sh")

    def add_if_ok(cand: str) -> bool:
        if cand in seen or re.search(r"(ch|sh)c([ktpf])h", cand):
            return False
        pool.append(cand)
        seen.add(cand)
        return len(pool) >= need_n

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

    assert len(pool) >= need_n, f"Built {len(pool)} < {need_n}"
    step = max(1, len(pool) // 300)
    for m in pool[::step]:
        assert is_clean_m(m), f"Boundary leak on core {m}"
    return pool


# ======================================================================================
# INFORMATION-THEORETIC & CV-TUNED BLIND ODD -> EVEN CONDITIONAL EVALUATOR
# ======================================================================================

BETAS_GRID = (0.5, 1.0, 2.0, 5.0, 10.0, 25.0, 60.0, 150.0, 400.0, 1200.0, 5000.0, 1e9)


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


def eval_odd_even_gain_1stage(
    fol_pairs: list[tuple[str, list[tuple[str, str]]]],
) -> dict[str, float]:
    """
    CV-tuned blind `ODD -> EVEN` gain `H(Y) - H(Y | X)` in millibits via Dirichlet backoff
    tuned strictly by 5-fold CV on `ODD` folios and evaluated blind on `EVEN` folios.
    """
    tr_fols = [ps for idx, (_, ps) in enumerate(fol_pairs) if idx % 2 == 1]
    te_fols = [ps for idx, (_, ps) in enumerate(fol_pairs) if idx % 2 == 0]

    def build_arrays(tr_lists, ev_lists):
        uni: collections.Counter = collections.Counter()
        bg: dict = collections.defaultdict(collections.Counter)
        bt_c: collections.Counter = collections.Counter()
        for ps in tr_lists:
            for x, y in ps:
                uni[y] += 1
                bg[x][y] += 1
                bt_c[x] += 1
        ev = [p for ps in ev_lists for p in ps]
        n_ev = len(ev)
        if n_ev == 0:
            z = np.zeros(1, dtype=np.float64)
            return z, z, np.ones(1, dtype=np.float64), 0
        n_tr = float(sum(uni.values()))
        v_tr = max(1, len(uni))
        n_oov = max(1, len({y for _, y in ev} - set(uni.keys())))
        denom = n_tr + v_tr
        p_unk = (v_tr / denom) / n_oov

        c_a = np.empty(n_ev, dtype=np.float64)
        bt_a = np.empty(n_ev, dtype=np.float64)
        pu_a = np.empty(n_ev, dtype=np.float64)
        for i, (x, y) in enumerate(ev):
            cu = uni.get(y, 0)
            pu_a[i] = (cu / denom) if cu > 0 else p_unk
            bt = bt_c.get(x, 0)
            bt_a[i] = bt
            c_a[i] = bg[x].get(y, 0) if bt > 0 else 0.0
        return c_a, bt_a, pu_a, n_ev

    n_folds = min(5, max(2, len(tr_fols)))
    folds = [[tr_fols[i] for i in range(len(tr_fols)) if i % n_folds == f] for f in range(n_folds)]
    fold_tr = [[tr_fols[i] for i in range(len(tr_fols)) if i % n_folds != f] for f in range(n_folds)]

    cv_c, cv_bt, cv_pu = [], [], []
    for f in range(n_folds):
        ca, bta, pua, nev = build_arrays(fold_tr[f], folds[f])
        if nev > 0:
            cv_c.append(ca)
            cv_bt.append(bta)
            cv_pu.append(pua)
    if not cv_c:
        return {"dH": 0.0, "h_uni": 0.0, "n_ev": 0.0, "beta": 1e9}

    all_c = np.concatenate(cv_c)
    all_bt = np.concatenate(cv_bt)
    all_pu = np.concatenate(cv_pu)
    has_bt = all_bt > 0.0

    best_beta = 1e9
    best_ll = float("inf")
    for beta in BETAS_GRID:
        pb = all_pu if beta >= 1e8 else np.where(has_bt, (all_c + beta * all_pu) / (all_bt + beta), all_pu)
        h = -float(np.mean(np.log2(pb)))
        if h < best_ll:
            best_ll = h
            best_beta = beta

    te_c, te_bt, te_pu, n_ev = build_arrays(tr_fols, te_fols)
    if n_ev == 0:
        return {"dH": 0.0, "h_uni": 0.0, "n_ev": 0.0, "beta": best_beta}
    h_uni = -float(np.mean(np.log2(te_pu)))
    pb_te = te_pu if best_beta >= 1e8 else np.where(te_bt > 0.0, (te_c + best_beta * te_pu) / (te_bt + best_beta), te_pu)
    h_m = -float(np.mean(np.log2(pb_te)))
    return {"dH": 1000.0 * (h_uni - h_m), "h_uni": h_uni, "h_cond": h_m, "n_ev": float(n_ev), "beta": best_beta}


def eval_odd_even_gain_2stage(
    fol_triples: list[tuple[str, list[tuple[str, str, str]]]],
) -> dict[str, float]:
    """
    CV-tuned blind `ODD -> EVEN` hierarchical gain from `(Z, X, Y)` triples:
      - `dH_z`: `H(Y) - H(Y | Z)` (mbit)
      - `dH_x_given_z`: `H(Y | Z) - H(Y | Z, X)` (mbit)
      - `dH_zx`: `H(Y) - H(Y | Z, X)` (mbit)
    """
    tr_t = [ts for idx, (_, ts) in enumerate(fol_triples) if idx % 2 == 1]
    te_t = [ts for idx, (_, ts) in enumerate(fol_triples) if idx % 2 == 0]

    def build_t_arrays(tr_lists, ev_lists):
        uni = collections.Counter()
        z_c = collections.defaultdict(collections.Counter)
        z_t = collections.Counter()
        zx_c = collections.defaultdict(collections.Counter)
        zx_t = collections.Counter()
        for ts in tr_lists:
            for z, x, y in ts:
                uni[y] += 1
                z_c[z][y] += 1
                z_t[z] += 1
                zx_c[(z, x)][y] += 1
                zx_t[(z, x)] += 1
        ev = [t for ts in ev_lists for t in ts]
        n_ev = len(ev)
        if n_ev == 0:
            z0 = np.zeros(1, dtype=np.float64)
            return np.ones(1, dtype=np.float64), z0, z0, z0, z0, 0
        n_tr = float(sum(uni.values()))
        v_tr = max(1, len(uni))
        n_oov = max(1, len({y for _, _, y in ev} - set(uni.keys())))
        denom = n_tr + v_tr
        p_unk = (v_tr / denom) / n_oov

        pu_a = np.empty(n_ev, dtype=np.float64)
        cz_a = np.empty(n_ev, dtype=np.float64)
        tz_a = np.empty(n_ev, dtype=np.float64)
        czx_a = np.empty(n_ev, dtype=np.float64)
        tzx_a = np.empty(n_ev, dtype=np.float64)
        for i, (z, x, y) in enumerate(ev):
            cu = uni.get(y, 0)
            pu_a[i] = (cu / denom) if cu > 0 else p_unk
            tz = z_t.get(z, 0)
            tz_a[i] = tz
            cz_a[i] = z_c[z].get(y, 0) if tz > 0 else 0.0
            tzx = zx_t.get((z, x), 0)
            tzx_a[i] = tzx
            czx_a[i] = zx_c[(z, x)].get(y, 0) if tzx > 0 else 0.0
        return pu_a, cz_a, tz_a, czx_a, tzx_a, n_ev

    n_folds = min(5, max(2, len(tr_t)))
    folds = [[tr_t[i] for i in range(len(tr_t)) if i % n_folds == f] for f in range(n_folds)]
    fold_tr = [[tr_t[i] for i in range(len(tr_t)) if i % n_folds != f] for f in range(n_folds)]

    pu_l, cz_l, tz_l, czx_l, tzx_l = [], [], [], [], []
    for f in range(n_folds):
        a, b, c, d, e, nev = build_t_arrays(fold_tr[f], folds[f])
        if nev > 0:
            pu_l.append(a)
            cz_l.append(b)
            tz_l.append(c)
            czx_l.append(d)
            tzx_l.append(e)
    if not pu_l:
        return {"dH_z": 0.0, "dH_x_given_z": 0.0, "dH_zx": 0.0, "n_ev": 0.0, "bz": 1e9, "bzx": 1e9}

    pu_cv = np.concatenate(pu_l)
    cz_cv = np.concatenate(cz_l)
    tz_cv = np.concatenate(tz_l)
    czx_cv = np.concatenate(czx_l)
    tzx_cv = np.concatenate(tzx_l)
    hz = tz_cv > 0.0
    hzx = tzx_cv > 0.0

    best_bz = 1e9
    best_z_ll = float("inf")
    for bz in BETAS_GRID:
        pz = pu_cv if bz >= 1e8 else np.where(hz, (cz_cv + bz * pu_cv) / (tz_cv + bz), pu_cv)
        h = -float(np.mean(np.log2(pz)))
        if h < best_z_ll:
            best_z_ll = h
            best_bz = bz

    pz_best = pu_cv if best_bz >= 1e8 else np.where(hz, (cz_cv + best_bz * pu_cv) / (tz_cv + best_bz), pu_cv)
    best_bzx = 1e9
    best_zx_ll = float("inf")
    for bzx in BETAS_GRID:
        pzx = pz_best if bzx >= 1e8 else np.where(hzx, (czx_cv + bzx * pz_best) / (tzx_cv + bzx), pz_best)
        h = -float(np.mean(np.log2(pzx)))
        if h < best_zx_ll:
            best_zx_ll = h
            best_bzx = bzx

    pu_te, cz_te, tz_te, czx_te, tzx_te, n_ev = build_t_arrays(tr_t, te_t)
    if n_ev == 0:
        return {"dH_z": 0.0, "dH_x_given_z": 0.0, "dH_zx": 0.0, "n_ev": 0.0, "bz": best_bz, "bzx": best_bzx}
    pz_te = pu_te if best_bz >= 1e8 else np.where(tz_te > 0.0, (cz_te + best_bz * pu_te) / (tz_te + best_bz), pu_te)
    pzx_te = pz_te if best_bzx >= 1e8 else np.where(tzx_te > 0.0, (czx_te + best_bzx * pz_te) / (tzx_te + best_bzx), pz_te)
    hu = -float(np.mean(np.log2(pu_te)))
    hz_val = -float(np.mean(np.log2(pz_te)))
    hzx_val = -float(np.mean(np.log2(pzx_te)))
    return {
        "dH_z": 1000.0 * (hu - hz_val),
        "dH_x_given_z": 1000.0 * (hz_val - hzx_val),
        "dH_zx": 1000.0 * (hu - hzx_val),
        "n_ev": float(n_ev),
        "bz": best_bz,
        "bzx": best_bzx,
    }


def generate_chain_words_baseline(
    by_fol: dict[str, list[list[list[str]]]],
    seed: int,
) -> dict[str, list[list[list[str]]]]:
    rng = random.Random(seed)
    by_st: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
    for ps in by_fol.values():
        for p in ps:
            for ln in p:
                st = "START"
                for w in ln:
                    by_st[st][w] += 1
                    st = seam_state_8(w)
    st_words: dict[str, list[str]] = {}
    st_cdf: dict[str, list[float]] = {}
    for st, cnt in by_st.items():
        ws = list(cnt.keys())
        tot = float(sum(cnt.values()))
        acc = 0.0
        cdf = []
        for w in ws:
            acc += cnt[w] / tot
            cdf.append(acc)
        cdf[-1] = 1.0
        st_words[st] = ws
        st_cdf[st] = cdf

    out: dict[str, list[list[list[str]]]] = {}
    for fol, ps in by_fol.items():
        nps = []
        for p in ps:
            nlns = []
            for ln in p:
                st = "START"
                row = []
                for _ in range(len(ln)):
                    ws = st_words.get(st, st_words["START"])
                    cdf = st_cdf.get(st, st_cdf["START"])
                    w = ws[bisect.bisect_left(cdf, rng.random())]
                    row.append(w)
                    st = seam_state_8(w)
                nlns.append(row)
            nps.append(nlns)
        out[fol] = nps
    return out


def generate_e_to_p_only_null(
    by_fol: dict[str, list[list[list[str]]]],
    seed: int,
) -> dict[str, list[list[list[str]]]]:
    """
    Null control where `E_{t-1}` ONLY controls `P_t`, and the exact word `(P_t, M_t, E_t)`
    is then sampled independently of `E_{t-1}` from empirical `P(w | P_t)`.
    Measures pure `E_{t-1} -> P_t -> M_t` mediation with ZERO direct `E_{t-1} -> M_t | P_t`.
    """
    rng = random.Random(seed)
    p_by_st: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
    w_by_p: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
    for ps in by_fol.values():
        for p in ps:
            for ln in p:
                st = "START"
                for w in ln:
                    pr, _, _ = canon_pme_split(w, "CANON_A")
                    p_by_st[st][pr] += 1
                    w_by_p[pr][w] += 1
                    st = seam_state_8(w)

    def make_sampler(d):
        keys_m, cdf_m = {}, {}
        for k, cnt in d.items():
            ks = list(cnt.keys())
            tot = float(sum(cnt.values()))
            acc = 0.0
            cdf = []
            for x in ks:
                acc += cnt[x] / tot
                cdf.append(acc)
            cdf[-1] = 1.0
            keys_m[k] = ks
            cdf_m[k] = cdf
        return keys_m, cdf_m

    pk, pc = make_sampler(p_by_st)
    wk, wc = make_sampler(w_by_p)

    out: dict[str, list[list[list[str]]]] = {}
    for fol, ps in by_fol.items():
        nps = []
        for p in ps:
            nlns = []
            for ln in p:
                st = "START"
                row = []
                for _ in range(len(ln)):
                    ks = pk.get(st, pk["START"])
                    cd = pc.get(st, pc["START"])
                    pr = ks[bisect.bisect_left(cd, rng.random())]
                    ws = wk[pr]
                    wcd = wc[pr]
                    w = ws[bisect.bisect_left(wcd, rng.random())]
                    row.append(w)
                    st = seam_state_8(w)
                nlns.append(row)
            nps.append(nlns)
        out[fol] = nps
    return out


# ======================================================================================
# PART 1: FORENSIC DISSECTION OF REAL CURRIER B's dH(M_t | E_{t-1})
# ======================================================================================

def dissect_em_seam_anatomy(
    by_fol: dict[str, list[list[list[str]]]],
    label: str,
    print_drivers: bool = True,
) -> dict[str, float]:
    """
    Full Part 1 forensic anatomy on `by_fol` (`CANON_A` `sh`-intact):
      - `ALL`, `P_t == ""`, `P_t != ""` uncond & cond on `P_t`, per-`P_t` breakdown
      - 8-state `E_{t-1}` vs 22-state `fine_end`
      - `head(M_t)` vs interior `M_t | head(M_t)` conditioned on `P_t`
      - Top-20 `(E_{t-1}, M_t)` MI/PMI drivers (`P == ""` & `P != ""`)
      - Forward vs Backward screening asymmetry
    """
    all_raw = {w for ps in by_fol.values() for p in ps for ln in p for w in ln}
    w_info = {}
    for w in all_raw:
        pr, m, en = canon_pme_split(w, "CANON_A")
        mc = re.sub(r"e+", "e", m)
        hd = core_head_canon(mc)
        w_info[w] = (pr, mc, hd, seam_state_8(w), fine_end(w))

    fols = sorted(by_fol)
    # Build folio-grouped transitions
    tr_all_me = []
    tr_all_me_fine = []
    tr_all_mme = []
    tr_all_pme = []
    tr_bare_me = []
    tr_bare_me_fine = []
    tr_bare_mme = []
    tr_pref_me = []
    tr_pref_pme = []
    tr_pref_pme_fine = []
    tr_pref_pmme = []
    per_p_me: dict[str, list[tuple[str, list[tuple[str, str]]]]] = {p: [] for p in P_POOL_A}

    # head(M_t) vs interior M_t | head(M_t)
    tr_all_phd = []
    tr_all_phdm = []
    tr_bare_hd = []
    tr_bare_hdm = []
    tr_pref_phd = []
    tr_pref_phdm = []

    # Forward vs Backward asymmetry
    tr_fwd_ep = []
    tr_fwd_mp = []
    tr_fwd_emp = []
    tr_bwd_pm = []
    tr_bwd_pe = []
    tr_bwd_me = []
    tr_bwd_mmp = []
    tr_bwd_mme = []

    n_all = n_bare = n_pref = 0
    for fol in fols:
        a_me, a_mef, a_mme, a_pme = [], [], [], []
        b_me, b_mef, b_mme = [], [], []
        f_me, f_pme, f_pmef, f_pmme = [], [], [], []
        pp_loc: dict[str, list[tuple[str, str]]] = {p: [] for p in P_POOL_A}

        a_phd, a_phdm = [], []
        b_hd, b_hdm = [], []
        f_phd, f_phdm = [], []

        fe_p, fm_p, fem_p = [], [], []
        bp_m, bp_e, bm_e, bmm_p, bmm_e = [], [], [], [], []

        for p in by_fol[fol]:
            for ln in p:
                for i in range(len(ln) - 1):
                    p1, m1, _h1, e1, fe1 = w_info[ln[i]]
                    p2, m2, h2, _e2, _fe2 = w_info[ln[i + 1]]
                    n_all += 1
                    a_me.append((e1, m2))
                    a_mef.append((fe1, m2))
                    a_mme.append((e1, m1, m2))
                    a_pme.append((p2, e1, m2))
                    a_phd.append((p2, e1, h2))
                    a_phdm.append(((p2, h2), e1, m2))

                    if p2 in pp_loc:
                        pp_loc[p2].append((e1, m2))
                    if p2 == "":
                        n_bare += 1
                        b_me.append((e1, m2))
                        b_mef.append((fe1, m2))
                        b_mme.append((e1, m1, m2))
                        b_hd.append((e1, h2))
                        b_hdm.append((h2, e1, m2))
                    else:
                        n_pref += 1
                        f_me.append((e1, m2))
                        f_pme.append((p2, e1, m2))
                        f_pmef.append((p2, fe1, m2))
                        f_pmme.append(((p2, e1), m1, m2))
                        f_phd.append((p2, e1, h2))
                        f_phdm.append(((p2, h2), e1, m2))

                    fe_p.append((e1, p2))
                    fm_p.append((m1, p2))
                    fem_p.append((e1, m1, p2))
                    bp_m.append((p2, m1))
                    bp_e.append((p2, e1))
                    bm_e.append((m2, e1))
                    bmm_p.append((p2, m2, m1))
                    bmm_e.append((e1, m2, m1))

        tr_all_me.append((fol, a_me))
        tr_all_me_fine.append((fol, a_mef))
        tr_all_mme.append((fol, a_mme))
        tr_all_pme.append((fol, a_pme))
        tr_bare_me.append((fol, b_me))
        tr_bare_me_fine.append((fol, b_mef))
        tr_bare_mme.append((fol, b_mme))
        tr_pref_me.append((fol, f_me))
        tr_pref_pme.append((fol, f_pme))
        tr_pref_pme_fine.append((fol, f_pmef))
        tr_pref_pmme.append((fol, f_pmme))
        for pk in P_POOL_A:
            per_p_me[pk].append((fol, pp_loc[pk]))

        tr_all_phd.append((fol, a_phd))
        tr_all_phdm.append((fol, a_phdm))
        tr_bare_hd.append((fol, b_hd))
        tr_bare_hdm.append((fol, b_hdm))
        tr_pref_phd.append((fol, f_phd))
        tr_pref_phdm.append((fol, f_phdm))

        tr_fwd_ep.append((fol, fe_p))
        tr_fwd_mp.append((fol, fm_p))
        tr_fwd_emp.append((fol, fem_p))
        tr_bwd_pm.append((fol, bp_m))
        tr_bwd_pe.append((fol, bp_e))
        tr_bwd_me.append((fol, bm_e))
        tr_bwd_mmp.append((fol, bmm_p))
        tr_bwd_mme.append((fol, bmm_e))

    r_all_me = eval_odd_even_gain_1stage(tr_all_me)
    r_all_mef = eval_odd_even_gain_1stage(tr_all_me_fine)
    r_all_mme = eval_odd_even_gain_2stage(tr_all_mme)
    r_all_pme = eval_odd_even_gain_2stage(tr_all_pme)

    r_bare_me = eval_odd_even_gain_1stage(tr_bare_me)
    r_bare_mef = eval_odd_even_gain_1stage(tr_bare_me_fine)
    r_bare_mme = eval_odd_even_gain_2stage(tr_bare_mme)

    r_pref_me = eval_odd_even_gain_1stage(tr_pref_me)
    r_pref_pme = eval_odd_even_gain_2stage(tr_pref_pme)
    r_pref_pmef = eval_odd_even_gain_2stage(tr_pref_pme_fine)
    r_pref_pmme = eval_odd_even_gain_2stage(tr_pref_pmme)

    r_all_phd = eval_odd_even_gain_2stage(tr_all_phd)
    r_all_phdm = eval_odd_even_gain_2stage(tr_all_phdm)
    r_bare_hd = eval_odd_even_gain_1stage(tr_bare_hd)
    r_bare_hdm = eval_odd_even_gain_2stage(tr_bare_hdm)
    r_pref_phd = eval_odd_even_gain_2stage(tr_pref_phd)
    r_pref_phdm = eval_odd_even_gain_2stage(tr_pref_phdm)

    r_fwd_ep = eval_odd_even_gain_1stage(tr_fwd_ep)
    r_fwd_mp = eval_odd_even_gain_1stage(tr_fwd_mp)
    r_fwd_emp = eval_odd_even_gain_2stage(tr_fwd_emp)
    r_bwd_pm = eval_odd_even_gain_1stage(tr_bwd_pm)
    r_bwd_pe = eval_odd_even_gain_1stage(tr_bwd_pe)
    r_bwd_me = eval_odd_even_gain_1stage(tr_bwd_me)
    r_bwd_mmp = eval_odd_even_gain_2stage(tr_bwd_mmp)
    r_bwd_mme = eval_odd_even_gain_2stage(tr_bwd_mme)

    f_bare = 100.0 * n_bare / max(1, n_all)
    f_pref = 100.0 * n_pref / max(1, n_all)

    print(f"\n  [SEAM ANATOMY: {label}] (n_all={n_all}, bare P=='' {n_bare} ({f_bare:.1f}%), pref P!='' {n_pref} ({f_pref:.1f}%))")
    print(
        f"    ALL       : dH(M|E8)={r_all_me['dH']:+6.1f}mb (fineE22={r_all_mef['dH']:+6.1f}mb) | "
        f"dH(M|M,E-E)={r_all_mme['dH_x_given_z']:+5.1f}mb | dH(M|P,E-P)={r_all_pme['dH_x_given_z']:+5.1f}mb (dH(M|P)={r_all_pme['dH_z']:+6.1f}mb)"
    )
    print(
        f"    P == ''   : dH(M|E8)={r_bare_me['dH']:+6.1f}mb (fineE22={r_bare_mef['dH']:+6.1f}mb) | "
        f"dH(M|M,E-E)={r_bare_mme['dH_x_given_z']:+5.1f}mb"
    )
    print(
        f"    P != ''   : uncond dH(M|E8)={r_pref_me['dH']:+6.1f}mb | "
        f"COND ON P dH(M|P,E8-P)={r_pref_pme['dH_x_given_z']:+5.1f}mb (fineE22={r_pref_pmef['dH_x_given_z']:+5.1f}mb, dH(M|P)={r_pref_pme['dH_z']:+6.1f}mb) | "
        f"dH(M|P,M,E-P,E)={r_pref_pmme['dH_x_given_z']:+5.1f}mb"
    )
    print(
        f"    HEAD vs IN: ALL  head|P,E-P={r_all_phd['dH_x_given_z']:+5.1f}mb | M|P,hd,E-P,hd={r_all_phdm['dH_x_given_z']:+5.1f}mb"
    )
    print(
        f"                P='' head|E    ={r_bare_hd['dH']:+5.1f}mb | M|hd,E-hd    ={r_bare_hdm['dH_x_given_z']:+5.1f}mb"
    )
    print(
        f"                P!='' head|P,E-P={r_pref_phd['dH_x_given_z']:+5.1f}mb | M|P,hd,E-P,hd={r_pref_phdm['dH_x_given_z']:+5.1f}mb"
    )

    per_p_strs = []
    for pk in P_POOL_A:
        rp = eval_odd_even_gain_1stage(per_p_me[pk])
        pn = sum(len(x) for _, x in per_p_me[pk])
        lbl = "BARE" if pk == "" else pk
        per_p_strs.append(f"{lbl}({pn}):{rp['dH']:+5.1f}")
    print("    PER-P dH(M|E8): " + " | ".join(per_p_strs))

    print(
        f"    FWD vs BWD: FWD dH(M_t|E_t-1)={r_all_me['dH']:+5.1f}  dH(P_t|E_t-1)={r_fwd_ep['dH']:+5.1f}  "
        f"dH(P_t|M_t-1)={r_fwd_mp['dH']:+5.1f}  dH(P_t|M,E-E)={r_fwd_emp['dH_x_given_z']:+5.1f}"
    )
    print(
        f"                BWD dH(M_t-1|P_t)={r_bwd_pm['dH']:+5.1f}  dH(E_t-1|P_t)={r_bwd_pe['dH']:+5.1f}  "
        f"dH(E_t-1|M_t)={r_bwd_me['dH']:+5.1f}  dH(M_t-1|M_t,P_t-P_t)={r_bwd_mmp['dH_x_given_z']:+5.1f}  "
        f"dH(M_t-1|M_t,E_t-1-E_t-1)={r_bwd_mme['dH_x_given_z']:+5.1f}"
    )

    if print_drivers:
        for subset_name, is_pref in (("P_t == '' (BARE)", False), ("P_t != '' (THROUGH-PREFIX, P-cond)", True)):
            print(f"    TOP-20 (E_{{t-1}}, M_t) DRIVERS [{label} | {subset_name}]:")
            if not is_pref:
                ce = collections.Counter()
                cm = collections.Counter()
                cem = collections.Counter()
                tot = 0
                for _, pairs in tr_bare_me:
                    for e1, m2 in pairs:
                        ce[e1] += 1
                        cm[m2] += 1
                        cem[(e1, m2)] += 1
                        tot += 1
                rows = []
                for (e1, m2), c in cem.items():
                    if c < 12:
                        continue
                    exp = (ce[e1] * cm[m2]) / max(1, tot)
                    pmi = math.log2(c / exp)
                    contrib_mb = 1000.0 * (c / tot) * pmi
                    rows.append((abs(contrib_mb), contrib_mb, pmi, c, exp, e1, m2))
                rows.sort(reverse=True)
                for rank, (_, cmb, pmi, c, exp, e1, m2) in enumerate(rows[:20], 1):
                    sign = "+" if pmi >= 0 else "-"
                    print(
                        f"      {rank:2d}. E={e1:<3} -> M={m2:<8} | obs={c:4d} exp={exp:5.1f} ({c/exp:4.2f}x) | "
                        f"PMI={pmi:+5.2f}b | MI_contrib={cmb:+6.2f}mb ({sign})"
                    )
            else:
                # Conditioned on exact P_t: expected count = sum_p c(p, e1) * c(p, m2) / c(p)
                cp = collections.Counter()
                cpe = collections.Counter()
                cpm = collections.Counter()
                cpem = collections.Counter()
                cem_obs = collections.Counter()
                tot = 0
                for _, trips in tr_pref_pme:
                    for p2, e1, m2 in trips:
                        cp[p2] += 1
                        cpe[(p2, e1)] += 1
                        cpm[(p2, m2)] += 1
                        cpem[(p2, e1, m2)] += 1
                        cem_obs[(e1, m2)] += 1
                        tot += 1
                # Compute exact conditional MI contributions summed across P_t for each (e1, m2)
                em_exp: dict[tuple[str, str], float] = collections.defaultdict(float)
                em_cmi_mb: dict[tuple[str, str], float] = collections.defaultdict(float)
                em_top_p: dict[tuple[str, str], tuple[str, int]] = {}
                for (p2, e1, m2), c in cpem.items():
                    exp_p = (cpe[(p2, e1)] * cpm[(p2, m2)]) / max(1, cp[p2])
                    em_exp[(e1, m2)] += exp_p
                    em_cmi_mb[(e1, m2)] += 1000.0 * (c / max(1, tot)) * math.log2(c / max(1e-9, exp_p))
                    prev = em_top_p.get((e1, m2))
                    if prev is None or c > prev[1]:
                        em_top_p[(e1, m2)] = (p2, c)
                rows = []
                for (e1, m2), c in cem_obs.items():
                    if c < 10:
                        continue
                    exp = max(1e-9, em_exp[(e1, m2)])
                    pmi = math.log2(c / exp)
                    cmb = em_cmi_mb[(e1, m2)]
                    tp, tc = em_top_p[(e1, m2)]
                    rows.append((abs(cmb), cmb, pmi, c, exp, e1, m2, tp, tc))
                rows.sort(reverse=True)
                for rank, (_, cmb, pmi, c, exp, e1, m2, tp, tc) in enumerate(rows[:20], 1):
                    print(
                        f"      {rank:2d}. E={e1:<3} -> M={m2:<8} (topP={tp:<2}:{tc:3d}) | obs={c:4d} exp|P={exp:5.1f} ({c/exp:4.2f}x) | "
                        f"PMI|P={pmi:+5.2f}b | cMI_contrib={cmb:+6.2f}mb"
                    )

    return {
        "dH_all_me": r_all_me["dH"],
        "dH_all_mef": r_all_mef["dH"],
        "dH_all_mme": r_all_mme["dH_x_given_z"],
        "dH_all_pme": r_all_pme["dH_x_given_z"],
        "dH_bare_me": r_bare_me["dH"],
        "dH_bare_mme": r_bare_mme["dH_x_given_z"],
        "dH_pref_me_uncond": r_pref_me["dH"],
        "dH_pref_pme": r_pref_pme["dH_x_given_z"],
        "dH_pref_pmef": r_pref_pmef["dH_x_given_z"],
        "dH_pref_hd": r_pref_phd["dH_x_given_z"],
        "dH_pref_in": r_pref_phdm["dH_x_given_z"],
        "dH_bare_hd": r_bare_hd["dH"],
        "dH_bare_in": r_bare_hdm["dH_x_given_z"],
        "dH_fwd_ep": r_fwd_ep["dH"],
        "dH_fwd_mp": r_fwd_mp["dH"],
        "dH_fwd_emp": r_fwd_emp["dH_x_given_z"],
        "dH_bwd_pm": r_bwd_pm["dH"],
        "dH_bwd_pe": r_bwd_pe["dH"],
        "dH_bwd_me": r_bwd_me["dH"],
        "dH_bwd_mmp": r_bwd_mmp["dH_x_given_z"],
        "dH_bwd_mme": r_bwd_mme["dH_x_given_z"],
    }


# ======================================================================================
# PART 2: 4 REVERSIBLE (200/200 RT, ZERO SAT) MARKOV-SCREENED COMPOSITIONAL (P|M|E)
# CONTINUOUS-STREAM 15TH-CENTURY LATIN ENCODERS
# ======================================================================================

def split_latin_17_stem_suf(w: str) -> tuple[str, str]:
    for s in LATIN_TOP17_SUFS:
        if w.endswith(s) and len(w) - len(s) >= 2:
            return w[: -len(s)], s
    return w, ""


class BifolioEndingDrift:
    """
    Smooth AR(1) Gaussian bifolio + leaf + folio drift on the `E`-slot K=2 ending realization
    for `CHAIN_VAR_BIFDRIFT_E` (NO `M` core homophones, 100% deterministic reversibility!).
    """

    def __init__(
        self,
        b_by_fol: dict[str, list[list[list[str]]]],
        meta_b: dict[str, dict[str, str]],
        n_slots: int = 11,
        phi: float = 0.88,
        beta_e: float = 1.35,
        seed: int = SEED + 4141,
    ) -> None:
        rng = random.Random(seed)
        bifolios_ordered: list[str] = []
        seen_b: set[str] = set()
        for fol in sorted(b_by_fol):
            bf = meta_b[fol]["bifolio"]
            if bf not in seen_b:
                seen_b.add(bf)
                bifolios_ordered.append(bf)
        innov = math.sqrt(1.0 - phi * phi)

        bif_z: dict[str, list[float]] = {}
        cur = [rng.gauss(0.0, 1.0) for _ in range(n_slots)]
        for bf in bifolios_ordered:
            cur = [phi * cur[s] + innov * rng.gauss(0.0, 1.0) for s in range(n_slots)]
            bif_z[bf] = list(cur)

        leaf_z: dict[str, list[float]] = {}
        self.fol_p0: dict[str, tuple[float, ...]] = {}
        for fol in sorted(b_by_fol):
            bf = meta_b[fol]["bifolio"]
            lf = meta_b[fol]["leaf"]
            if lf not in leaf_z:
                leaf_z[lf] = [rng.gauss(0.0, 0.35) for _ in range(n_slots)]
            probs = []
            for s in range(n_slots):
                z = beta_e * (bif_z[bf][s] + leaf_z[lf][s] + rng.gauss(0.0, 0.25))
                p0 = 1.0 / (1.0 + math.exp(-max(-10.0, min(10.0, z))))
                probs.append(p0)
            self.fol_p0[fol] = tuple(probs)
        self.default_fol = sorted(b_by_fol)[0]

    def pick_variant(self, fol: str, slot: int, rng: random.Random) -> int:
        fk = fol if fol in self.fol_p0 else self.default_fol
        return 0 if rng.random() < self.fol_p0[fk][slot] else 1


class W9ChainPMEEncoderLab:
    """
    4 strictly reversible (`200/200` RT, ZERO SAT, 0% `CANON_A` boundary leak) Markov-screened
    compositional `(P|M|E)` encoders over authentic 15th-century Latin (`Egerton 747`,
    `Trotula`, `De Balneis`).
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
        self.full_lat_stream = " ".join(self.all_lat_words) + " "
        self.clean_m_pool = clean_m_pool

        # Empirical B frequency order of CANON_ENDS_STR and non-empty P_POOL_A
        ec_b = collections.Counter()
        pc_b = collections.Counter()
        for ps in b_by_fol.values():
            for p in ps:
                for ln in p:
                    for w in ln:
                        pr, _, en = canon_pme_split(w, "CANON_A")
                        if en in CANON_ENDS_STR:
                            ec_b[en] += 1
                        if pr in P_POOL_A and pr != "":
                            pc_b[pr] += 1
        self.b_ends_ranked = [e for e, _ in ec_b.most_common()] + [e for e in CANON_ENDS_STR if e not in ec_b]
        self.b_p_nonempty_ranked = [p for p, _ in pc_b.most_common()] + [p for p in P_POOL_A[1:] if p not in pc_b]

        self._init_model1_chain_3char()
        self._init_model2_chain_var_boundary()
        self._init_model3_chain_2part_stem_bridge()
        self._init_model4_chain_var_bifdrift_e()

    # ------------------------------------------------------------------
    # MODEL 1: CHAIN_3CHAR_PME (3-4 char compositional slices of folded17 + ' ')
    # ------------------------------------------------------------------
    def _init_model1_chain_3char(self) -> None:
        s = self.full_lat_stream
        ch_c = collections.Counter(s)
        chars_ranked = [c for c, _ in ch_c.most_common()]
        for c in LATIN_18_CHARS:
            if c not in chars_ranked:
                chars_ranked.append(c)
        assert len(chars_ranked) == 18

        # Top-7 leading chars -> 7 non-empty P prefixes; remaining 11 chars -> P="" + folded into M
        self.m1_p_chars = tuple(chars_ranked[:7])
        self.m1_p2c = {self.b_p_nonempty_ranked[i]: self.m1_p_chars[i] for i in range(7)}
        self.m1_c2p = {c: p for p, c in self.m1_p2c.items()}

        # 18 chars -> top-18 B endings; 19th ending = EOF marker (for tail < 3 chars)
        self.m1_c2e = {chars_ranked[i]: self.b_ends_ranked[i] for i in range(18)}
        self.m1_e2c = {e: c for c, e in self.m1_c2e.items()}
        self.m1_eof_e = self.b_ends_ranked[18]

        # Top-110 frequent Latin 2-char mids for 4-char slices (so slice length is 3-4 chars, compact M!)
        bg_c = collections.Counter(s[i : i + 2] for i in range(len(s) - 1))
        self.m1_top_bg = {bg for bg, _ in bg_c.most_common(110)}

        # Collect all exact m_payloads needed by scanning Latin stream + all 1-char / 2-char fallbacks
        m_freq = collections.Counter()
        pos = 0
        n = len(s)
        while pos < n:
            if pos + 3 <= n:
                c1 = s[pos]
                if c1 in self.m1_c2p:
                    if pos + 4 <= n and s[pos + 1 : pos + 3] in self.m1_top_bg:
                        m_freq[s[pos + 1 : pos + 3]] += 1
                        pos += 4
                    else:
                        m_freq[s[pos + 1]] += 1
                        pos += 3
                else:
                    if pos + 4 <= n and s[pos + 1 : pos + 3] in self.m1_top_bg:
                        m_freq[c1 + s[pos + 1 : pos + 3]] += 1
                        pos += 4
                    else:
                        m_freq[c1 + s[pos + 1]] += 1
                        pos += 3
            else:
                m_freq[s[pos:]] += 1
                pos = n

        # Ensure complete coverage of all 1-char and 2-char combinations (for arbitrary RT strings)
        for a in LATIN_18_CHARS:
            m_freq.setdefault(a, 0)
            for b in LATIN_18_CHARS:
                m_freq.setdefault(a + b, 0)
        for c1 in LATIN_18_CHARS:
            if c1 not in self.m1_c2p:
                for bg in self.m1_top_bg:
                    m_freq.setdefault(c1 + bg, 0)

        ranked_m = [k for k, _ in m_freq.most_common()]
        assert len(self.clean_m_pool) >= len(ranked_m)
        self.m1_pay2m = {pay: self.clean_m_pool[i] for i, pay in enumerate(ranked_m)}
        self.m1_m2pay = {m: pay for pay, m in self.m1_pay2m.items()}

    def enc_chain_3char(self, text: str) -> list[str]:
        out: list[str] = []
        pos = 0
        n = len(text)
        while pos < n:
            if pos + 3 <= n:
                c1 = text[pos]
                pr = self.m1_c2p.get(c1, "")
                if pos + 4 <= n and text[pos + 1 : pos + 3] in self.m1_top_bg:
                    mid = text[pos + 1 : pos + 3]
                    c_end = text[pos + 3]
                    pos += 4
                else:
                    mid = text[pos + 1]
                    c_end = text[pos + 2]
                    pos += 3
                pay = mid if pr != "" else (c1 + mid)
                out.append(pr + self.m1_pay2m[pay] + self.m1_c2e[c_end])
            else:
                rem = text[pos:]
                out.append("" + self.m1_pay2m[rem] + self.m1_eof_e)
                pos = n
        return out

    def dec_chain_3char(self, toks: list[str]) -> str:
        parts: list[str] = []
        for tok in toks:
            pr, m, en = canon_pme_split(tok, "CANON_A")
            pay = self.m1_m2pay[m]
            if en == self.m1_eof_e:
                parts.append(pay)
            else:
                c1 = self.m1_p2c[pr] if pr != "" else ""
                parts.append(c1 + pay + self.m1_e2c[en])
        return "".join(parts)

    def enc_chain_3char_n_tokens(self, stream: str, start_pos: int, n_tok: int) -> tuple[list[str], int]:
        out: list[str] = []
        pos = start_pos
        n = len(stream)
        for _ in range(n_tok):
            if pos + 4 > n:
                pos = 0
            c1 = stream[pos]
            pr = self.m1_c2p.get(c1, "")
            if stream[pos + 1 : pos + 3] in self.m1_top_bg:
                mid = stream[pos + 1 : pos + 3]
                c_end = stream[pos + 3]
                pos += 4
            else:
                mid = stream[pos + 1]
                c_end = stream[pos + 2]
                pos += 3
            pay = mid if pr != "" else (c1 + mid)
            out.append(pr + self.m1_pay2m[pay] + self.m1_c2e[c_end])
        return out, pos

    # ------------------------------------------------------------------
    # MODEL 2: CHAIN_VAR_BOUNDARY_PME (vowel/space -> P, cons cluster -> M, vowel/coda -> E)
    # ------------------------------------------------------------------
    def _parse_var_boundary_step(
        self,
        text: str,
        pos: int,
        p_set: tuple[str, ...],
        e_list_sorted: tuple[str, ...],
    ) -> tuple[str, str, str, int]:
        n = len(text)
        # 1. Leading vowel / space boundary -> P
        p_piece = ""
        for cand in p_set:
            if cand and text.startswith(cand, pos) and pos + len(cand) < n:
                p_piece = cand
                pos += len(cand)
                break
        # 2. Consonant cluster / nucleus -> M (always >= 1 char)
        if text[pos] in LATIN_CONSONANTS:
            j = pos
            while j < n and j - pos < 3 and text[j] in LATIN_CONSONANTS:
                j += 1
            m_piece = text[pos:j]
            pos = j
        else:
            # Vowel or space nucleus: take 1 char (+ following single consonant if present)
            if pos + 1 < n and text[pos + 1] in LATIN_CONSONANTS:
                m_piece = text[pos : pos + 2]
                pos += 2
            else:
                m_piece = text[pos]
                pos += 1
        # 3. Trailing vowel / coda -> E
        e_piece = ""
        if pos < n:
            for cand in e_list_sorted:
                if cand and text.startswith(cand, pos):
                    e_piece = cand
                    pos += len(cand)
                    break
        return p_piece, m_piece, e_piece, pos

    def _init_model2_chain_var_boundary(self) -> None:
        # 7 non-empty leading vowel/space boundary pieces (sorted longest-first for greedy match)
        self.m2_p_pieces = (" e", " ", "a", "e", "i", "o", "u")
        # 21 non-empty trailing vowel/coda pieces + "" = 22 total -> exact CANON_ENDS_STR
        self.m2_e_pieces_21 = (
            "a ", "e ", "i ", "o ", "u ", "s ", "m ", "t ", "n ", "r ",
            "us", "um", "is", "em", "es", "at",
            "a", "e", "i", "o", "u",
        )
        e_sorted = tuple(sorted(self.m2_e_pieces_21, key=len, reverse=True))
        self.m2_e_sorted = e_sorted

        s = self.full_lat_stream
        p_c = collections.Counter()
        m_c = collections.Counter()
        e_c = collections.Counter()
        pos = 0
        n = len(s)
        while pos < n:
            pp, mp, ep, pos = self._parse_var_boundary_step(s, pos, self.m2_p_pieces, e_sorted)
            p_c[pp] += 1
            m_c[mp] += 1
            e_c[ep] += 1

        # Frequency-rank mapping onto empirical B inventories
        p_nonempty = [k for k, _ in p_c.most_common() if k != ""]
        for k in self.m2_p_pieces:
            if k not in p_nonempty:
                p_nonempty.append(k)
        self.m2_pp2p = {"": ""}
        for i, pp in enumerate(p_nonempty):
            self.m2_pp2p[pp] = self.b_p_nonempty_ranked[i]
        self.m2_p2pp = {p: pp for pp, p in self.m2_pp2p.items()}

        e_all = [k for k, _ in e_c.most_common()]
        for k in ("",) + self.m2_e_pieces_21:
            if k not in e_all:
                e_all.append(k)
        assert len(e_all) == 22
        self.m2_ep2e = {e_all[i]: self.b_ends_ranked[i] for i in range(22)}
        self.m2_e2ep = {e: ep for ep, e in self.m2_ep2e.items()}

        # Ensure all 1-char fallbacks exist in m_c
        for c in LATIN_18_CHARS:
            m_c.setdefault(c, 0)
        ranked_m = [k for k, _ in m_c.most_common()]
        assert len(self.clean_m_pool) >= len(ranked_m)
        self.m2_mp2m = {mp: self.clean_m_pool[i] for i, mp in enumerate(ranked_m)}
        self.m2_m2mp = {m: mp for mp, m in self.m2_mp2m.items()}

    def enc_chain_var_boundary(self, text: str) -> list[str]:
        out: list[str] = []
        pos = 0
        n = len(text)
        while pos < n:
            pp, mp, ep, pos = self._parse_var_boundary_step(text, pos, self.m2_p_pieces, self.m2_e_sorted)
            out.append(self.m2_pp2p[pp] + self.m2_mp2m[mp] + self.m2_ep2e[ep])
        return out

    def dec_chain_var_boundary(self, toks: list[str]) -> str:
        parts: list[str] = []
        for tok in toks:
            pr, m, en = canon_pme_split(tok, "CANON_A")
            parts.append(self.m2_p2pp[pr] + self.m2_m2mp[m] + self.m2_e2ep[en])
        return "".join(parts)

    def enc_chain_var_boundary_n_tokens(self, stream: str, start_pos: int, n_tok: int) -> tuple[list[str], int]:
        out: list[str] = []
        pos = start_pos
        n = len(stream)
        for _ in range(n_tok):
            if pos + 8 > n:
                pos = 0
            pp, mp, ep, pos = self._parse_var_boundary_step(stream, pos, self.m2_p_pieces, self.m2_e_sorted)
            out.append(self.m2_pp2p[pp] + self.m2_mp2m[mp] + self.m2_ep2e[ep])
        return out, pos

    # ------------------------------------------------------------------
    # MODEL 3: CHAIN_2PART_STEM_BRIDGE (func7 -> P, stem head/tail -> M, global suf + 4 bridge -> E)
    # ------------------------------------------------------------------
    def _init_model3_chain_2part_stem_bridge(self) -> None:
        # 7 frequent Latin function words fused into P_t of the following word!
        self.m3_f2p = {FUNC7_LATIN[i]: self.b_p_nonempty_ranked[i] for i in range(7)}
        self.m3_p2f = {p: f for f, p in self.m3_f2p.items()}
        self.m3_func_set = frozenset(FUNC7_LATIN)

        # Count stems and suffixes across all authentic Latin words
        stem_c = collections.Counter()
        suf_c = collections.Counter()
        for w in self.all_lat_words:
            st, sf = split_latin_17_stem_suf(w)
            stem_c[st] += 1
            suf_c[sf] += 1

        # Top-650 most frequent stems stay single-token; remaining long stems (len >= 5) split into 2 parts
        # using 4 dedicated bridge endings encoding tail onset class (0..3) so M inventory stays compact!
        self.m3_atomic_stems = {st for st, _ in stem_c.most_common(650)}
        suf_ranked = [sf for sf, _ in suf_c.most_common()]
        for sf in ("",) + LATIN_TOP17_SUFS:
            if sf not in suf_ranked:
                suf_ranked.append(sf)
        assert len(suf_ranked) == 18

        # 18 inflectional endings + 4 bridge endings = 22 CANON_ENDS_STR
        # Place bridge endings at ranks 12..15 (medium frequency) or 18..21; put top-18 sufs at top-18 ends
        self.m3_suf2e = {suf_ranked[i]: self.b_ends_ranked[i] for i in range(18)}
        self.m3_e2suf = {e: sf for sf, e in self.m3_suf2e.items()}
        self.m3_bridge_ends = tuple(self.b_ends_ranked[18:22])
        self.m3_bridge_set = frozenset(self.m3_bridge_ends)

        # Collect all M pieces (atomic stems + head/tail halves of split stems)
        piece_c = collections.Counter()
        for w in self.all_lat_words:
            st, _ = split_latin_17_stem_suf(w)
            if st in self.m3_atomic_stems or len(st) < 5:
                piece_c[st] += 1
            else:
                k = len(st) // 2
                piece_c[st[:k]] += 1
                piece_c[st[k:]] += 1

        ranked_pieces = [p for p, _ in piece_c.most_common()]
        assert len(self.clean_m_pool) >= len(ranked_pieces), f"{len(self.clean_m_pool)} < {len(ranked_pieces)}"
        self.m3_piece2m = {pc: self.clean_m_pool[i] for i, pc in enumerate(ranked_pieces)}
        self.m3_m2piece = {m: pc for pc, m in self.m3_piece2m.items()}

    def _bridge_end_for_tail(self, tail: str) -> str:
        c = tail[0]
        if c in LATIN_VOWELS:
            return self.m3_bridge_ends[0]
        if c in "lrnm":
            return self.m3_bridge_ends[1]
        if c in "stcd":
            return self.m3_bridge_ends[2]
        return self.m3_bridge_ends[3]

    def enc_chain_2part_stem_bridge(self, words: list[str]) -> list[str]:
        out: list[str] = []
        i = 0
        n = len(words)
        while i < n:
            pr = ""
            if words[i] in self.m3_func_set and i + 1 < n:
                pr = self.m3_f2p[words[i]]
                i += 1
            w = words[i]
            i += 1
            st, sf = split_latin_17_stem_suf(w)
            if st in self.m3_atomic_stems or len(st) < 5:
                out.append(pr + self.m3_piece2m[st] + self.m3_suf2e[sf])
            else:
                k = len(st) // 2
                h_part, t_part = st[:k], st[k:]
                be = self._bridge_end_for_tail(t_part)
                out.append(pr + self.m3_piece2m[h_part] + be)
                out.append("" + self.m3_piece2m[t_part] + self.m3_suf2e[sf])
        return out

    def dec_chain_2part_stem_bridge(self, toks: list[str]) -> list[str]:
        words: list[str] = []
        i = 0
        n = len(toks)
        while i < n:
            pr, m, en = canon_pme_split(toks[i], "CANON_A")
            if pr != "":
                words.append(self.m3_p2f[pr])
            if en in self.m3_bridge_set:
                assert i + 1 < n, "Dangling bridge token"
                pr2, m2, en2 = canon_pme_split(toks[i + 1], "CANON_A")
                assert pr2 == "", f"Unexpected prefix on bridge tail: {pr2}"
                words.append(self.m3_m2piece[m] + self.m3_m2piece[m2] + self.m3_e2suf[en2])
                i += 2
            else:
                words.append(self.m3_m2piece[m] + self.m3_e2suf[en])
                i += 1
        return words

    def enc_chain_2part_n_tokens(self, word_stream: list[str], start_pos: int, n_tok: int) -> tuple[list[str], int]:
        out: list[str] = []
        pos = start_pos
        nw = len(word_stream)
        while len(out) < n_tok:
            if pos + 2 >= nw:
                pos = 0
            pr = ""
            if word_stream[pos] in self.m3_func_set and pos + 1 < nw:
                pr = self.m3_f2p[word_stream[pos]]
                pos += 1
            w = word_stream[pos]
            pos += 1
            st, sf = split_latin_17_stem_suf(w)
            if st in self.m3_atomic_stems or len(st) < 5:
                out.append(pr + self.m3_piece2m[st] + self.m3_suf2e[sf])
            else:
                k = len(st) // 2
                h_part, t_part = st[:k], st[k:]
                be = self._bridge_end_for_tail(t_part)
                if len(out) + 2 <= n_tok:
                    out.append(pr + self.m3_piece2m[h_part] + be)
                    out.append("" + self.m3_piece2m[t_part] + self.m3_suf2e[sf])
                else:
                    # Pad exact length cleanly with an atomic word
                    while True:
                        if pos >= nw:
                            pos = 0
                        w_alt = word_stream[pos]
                        pos += 1
                        sa, sfa = split_latin_17_stem_suf(w_alt)
                        if sa in self.m3_atomic_stems or len(sa) < 5:
                            out.append("" + self.m3_piece2m[sa] + self.m3_suf2e[sfa])
                            break
        return out[:n_tok], pos

    # ------------------------------------------------------------------
    # MODEL 4: CHAIN_VAR_BIFDRIFT_E (var-boundary stream + smooth AR(1) bifolio drift on K=2 E variants)
    # ------------------------------------------------------------------
    def _init_model4_chain_var_bifdrift_e(self) -> None:
        self.m4_p_pieces = self.m2_p_pieces
        # 10 non-empty trailing vowel/coda pieces + "" = 11 classes -> 11 disjoint K=2 pairs across 22 CANON_ENDS_STR!
        self.m4_e_pieces_10 = ("a ", "e ", "i ", "s ", "m ", "a", "e", "i", "o", "u")
        self.m4_e_sorted = tuple(sorted(self.m4_e_pieces_10, key=len, reverse=True))

        s = self.full_lat_stream
        p_c = collections.Counter()
        m_c = collections.Counter()
        e_c = collections.Counter()
        pos = 0
        n = len(s)
        while pos < n:
            pp, mp, ep, pos = self._parse_var_boundary_step(s, pos, self.m4_p_pieces, self.m4_e_sorted)
            p_c[pp] += 1
            m_c[mp] += 1
            e_c[ep] += 1

        p_nonempty = [k for k, _ in p_c.most_common() if k != ""]
        for k in self.m4_p_pieces:
            if k not in p_nonempty:
                p_nonempty.append(k)
        self.m4_pp2p = {"": ""}
        for i, pp in enumerate(p_nonempty):
            self.m4_pp2p[pp] = self.b_p_nonempty_ranked[i]
        self.m4_p2pp = {p: pp for pp, p in self.m4_pp2p.items()}

        e_all = [k for k, _ in e_c.most_common()]
        for k in ("",) + self.m4_e_pieces_10:
            if k not in e_all:
                e_all.append(k)
        assert len(e_all) == 11
        self.m4_ep2slot = {ep: i for i, ep in enumerate(e_all)}
        # Pair ranked B endings into 11 disjoint K=2 ending pairs: (rank 2*i, rank 2*i + 1)
        self.m4_slot2pair = tuple((self.b_ends_ranked[2 * i], self.b_ends_ranked[2 * i + 1]) for i in range(11))
        self.m4_e2ep: dict[str, str] = {}
        for i, ep in enumerate(e_all):
            e0, e1 = self.m4_slot2pair[i]
            self.m4_e2ep[e0] = ep
            self.m4_e2ep[e1] = ep

        for c in LATIN_18_CHARS:
            m_c.setdefault(c, 0)
        ranked_m = [k for k, _ in m_c.most_common()]
        assert len(self.clean_m_pool) >= len(ranked_m)
        self.m4_mp2m = {mp: self.clean_m_pool[i] for i, mp in enumerate(ranked_m)}
        self.m4_m2mp = {m: mp for mp, m in self.m4_mp2m.items()}

        self.m4_bif_e = BifolioEndingDrift(self.b_by_fol, self.meta_b, n_slots=11, phi=0.88, beta_e=1.35)

    def enc_chain_var_bifdrift_e(self, text: str, fol: str, seed_offset: int) -> list[str]:
        rng = random.Random(SEED + 90000 + seed_offset * 17 + (hash(fol) & 0xFFFF))
        out: list[str] = []
        pos = 0
        n = len(text)
        while pos < n:
            pp, mp, ep, pos = self._parse_var_boundary_step(text, pos, self.m4_p_pieces, self.m4_e_sorted)
            slot = self.m4_ep2slot[ep]
            v = self.m4_bif_e.pick_variant(fol, slot, rng)
            out.append(self.m4_pp2p[pp] + self.m4_mp2m[mp] + self.m4_slot2pair[slot][v])
        return out

    def dec_chain_var_bifdrift_e(self, toks: list[str]) -> str:
        parts: list[str] = []
        for tok in toks:
            pr, m, en = canon_pme_split(tok, "CANON_A")
            parts.append(self.m4_p2pp[pr] + self.m4_m2mp[m] + self.m4_e2ep[en])
        return "".join(parts)

    def enc_chain_var_bifdrift_e_n_tokens(
        self,
        stream: str,
        start_pos: int,
        n_tok: int,
        fol: str,
        seed_offset: int,
    ) -> tuple[list[str], int]:
        rng = random.Random(SEED + 95000 + seed_offset * 19 + (hash(fol) & 0xFFFF))
        out: list[str] = []
        pos = start_pos
        n = len(stream)
        for _ in range(n_tok):
            if pos + 8 > n:
                pos = 0
            pp, mp, ep, pos = self._parse_var_boundary_step(stream, pos, self.m4_p_pieces, self.m4_e_sorted)
            slot = self.m4_ep2slot[ep]
            v = self.m4_bif_e.pick_variant(fol, slot, rng)
            out.append(self.m4_pp2p[pp] + self.m4_mp2m[mp] + self.m4_slot2pair[slot][v])
        return out, pos

    # ------------------------------------------------------------------
    # ROUND-TRIP VERIFICATION & CORPUS GENERATION
    # ------------------------------------------------------------------
    def verify_rt(self, n_msg: int = 200) -> None:
        print("\n=== PART 2.0: ROUND-TRIP VERIFICATION (200/200 AUTHENTIC 15th-c LATIN SAMPLES EACH) ===")
        fol_list = sorted(self.b_by_fol)
        str_msgs = []
        word_msgs = []
        for i in range(n_msg):
            ws = self.all_lat_words[i * 30 : i * 30 + 30]
            word_msgs.append(ws)
            str_msgs.append(" ".join(ws) + " ")

        specs = (
            ("CHAIN_3CHAR_PME", self.enc_chain_3char, self.dec_chain_3char, str_msgs),
            ("CHAIN_VAR_BOUNDARY_PME", self.enc_chain_var_boundary, self.dec_chain_var_boundary, str_msgs),
            ("CHAIN_2PART_STEM_BRIDGE", self.enc_chain_2part_stem_bridge, self.dec_chain_2part_stem_bridge, word_msgs),
            (
                "CHAIN_VAR_BIFDRIFT_E",
                lambda s: self.enc_chain_var_bifdrift_e(s, fol_list[0], 42),
                self.dec_chain_var_bifdrift_e,
                str_msgs,
            ),
        )
        for name, enc_fn, dec_fn, msgs in specs:
            ok, tot = harness.verify_round_trip(enc_fn, dec_fn, msgs)
            assert ok == tot, f"RT FAILED for {name}: {ok}/{tot}"
            samp = enc_fn(msgs[0])
            for tok in samp:
                pr, m, en = canon_pme_split(tok, "CANON_A")
                assert pr + m + en == unpack_bench_state(tok), f"CANON_A boundary leak on {tok}"
            avg_c = (len(msgs[0]) if isinstance(msgs[0], str) else sum(len(w) + 1 for w in msgs[0])) / max(1, len(samp))
            print(f"  {name:<26}: {ok}/{tot} EXACT RT | 0% CANON_A leak | {avg_c:.2f} chars/tok | sample={samp[:6]}")

    @staticmethod
    def _refold(flat: list[str], lengths: list[int]) -> list[list[str]]:
        out = []
        idx = 0
        for L in lengths:
            out.append(flat[idx : idx + L])
            idx += L
        return out

    def generate_corpora(self) -> tuple[dict[str, dict[str, list[list[list[str]]]]], dict[str, dict[str, float]]]:
        sec_words = {
            "BALNEO": self.lat_by_tr["balneis"] + self.lat_by_tr["trotula"],
            "HERBAL_B": self.lat_by_tr["egerton"][:42000],
            "PHARMA_COSMO": self.lat_by_tr["egerton"][25000:45000],
            "STARS": self.lat_by_tr["egerton"][42000:] + self.lat_by_tr["trotula"],
            "OTHER": self.lat_by_tr["trotula"] + self.lat_by_tr["egerton"],
        }
        sec_streams = {k: (" ".join(ws) + " ") for k, ws in sec_words.items()}

        modes = (
            "CHAIN_3CHAR_PME",
            "CHAIN_VAR_BOUNDARY_PME",
            "CHAIN_2PART_STEM_BRIDGE",
            "CHAIN_VAR_BIFDRIFT_E",
        )
        corps: dict[str, dict[str, list[list[list[str]]]]] = {}
        stats: dict[str, dict[str, float]] = {}

        for m_idx, mode in enumerate(modes):
            corp: dict[str, list[list[list[str]]]] = {}
            sec_pos = {k: 0 for k in sec_words}
            seed_c = 1000 * (m_idx + 1)
            for fol in sorted(self.b_by_fol):
                sec = self.meta_b[fol]["section"]
                f_ps = []
                for p in self.b_by_fol[fol]:
                    lengths = [len(ln) for ln in p]
                    n_tok = sum(lengths)
                    if mode == "CHAIN_3CHAR_PME":
                        toks, sec_pos[sec] = self.enc_chain_3char_n_tokens(sec_streams[sec], sec_pos[sec], n_tok)
                    elif mode == "CHAIN_VAR_BOUNDARY_PME":
                        toks, sec_pos[sec] = self.enc_chain_var_boundary_n_tokens(sec_streams[sec], sec_pos[sec], n_tok)
                    elif mode == "CHAIN_2PART_STEM_BRIDGE":
                        toks, sec_pos[sec] = self.enc_chain_2part_n_tokens(sec_words[sec], sec_pos[sec], n_tok)
                    elif mode == "CHAIN_VAR_BIFDRIFT_E":
                        toks, sec_pos[sec] = self.enc_chain_var_bifdrift_e_n_tokens(
                            sec_streams[sec], sec_pos[sec], n_tok, fol, seed_c
                        )
                    f_ps.append(self._refold(toks, lengths))
                    seed_c += 1
                corp[fol] = f_ps
            corps[mode] = corp

            all_ws = [w for ps in corp.values() for p in ps for ln in p for w in ln]
            all_ms = {canon_pme_split(w, "CANON_A")[1] for w in all_ws}
            bare_pct = 100.0 * sum(1 for w in all_ws if canon_pme_split(w, "CANON_A")[0] == "") / max(1, len(all_ws))
            stats[mode] = {
                "tokens": len(all_ws),
                "vocab_types": len(set(all_ws)),
                "M_types": len(all_ms),
                "bare_P_pct": round(bare_pct, 1),
            }
        return corps, stats


# ======================================================================================
# FULL W8 BENCHMARK EVALUATORS (13 WALLS, LAG>=3, S1..S6, SPLIT PPMI-SVD, ODD->EVEN)
# ======================================================================================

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


def eval_pem_coupling(by_fol: dict[str, list[list[list[str]]]], label: str) -> dict[str, float]:
    all_w = [w for ps in by_fol.values() for p in ps for ln in p for w in ln]
    pme = [canon_pme_split(w, "CANON_A") for w in all_w]
    n = len(pme)
    im_e = 1000.0 * mi_bits([(m, e) for _, m, e in pme])
    ip_m = 1000.0 * mi_bits([(p, m) for p, m, _ in pme])
    by_m: dict[str, list[tuple[str, str]]] = collections.defaultdict(list)
    for p, m, e in pme:
        by_m[m].append((p, e))
    ip_e_given_m = 1000.0 * sum((len(vs) / n) * mi_bits(vs) for vs in by_m.values())
    ec = collections.Counter(e for _, _, e in pme)
    h_e = -sum((c / n) * math.log2(c / n) for c in ec.values())
    print(
        f"  {label:<26} | H(E)={h_e:.2f}b | I(M;E)={im_e:6.1f}mb | I(P;M)={ip_m:5.1f}mb | I(P;E|M)={ip_e_given_m:5.1f}mb"
    )
    return {"h_e": h_e, "im_e": im_e, "ip_m": ip_m, "ip_e_given_m": ip_e_given_m}


def eval_9_walls(by_fol: dict[str, list[list[list[str]]]], label: str, n_perm: int = 15) -> dict[str, float]:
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
    for _ in range(12):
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
    w2c = {w: core_canon(w) for w in all_raw}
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
    n1s, n2s, ln1s = [], [], []
    for _ in range(8):
        sh_f, sh_l = {}, {}
        for fol, ps in by_fol.items():
            fw = [w for p in ps for ln in p for w in ln]
            rng.shuffle(fw)
            idx = 0
            nps_f, nps_l = [], []
            for p in ps:
                pl_f, pl_l = [], []
                for ln in p:
                    pl_f.append(fw[idx : idx + len(ln)])
                    idx += len(ln)
                    cp = list(ln)
                    rng.shuffle(cp)
                    pl_l.append(cp)
                nps_f.append(pl_f)
                nps_l.append(pl_l)
            sh_f[fol] = nps_f
            sh_l[fol] = nps_l
        a, b = lag_mis(sh_f)
        c, _ = lag_mis(sh_l)
        n1s.append(a)
        n2s.append(b)
        ln1s.append(c)
    ex1_fol = obs1 - statistics.fmean(n1s)
    ex1_ln = obs1 - statistics.fmean(ln1s)
    ex2 = obs2 - statistics.fmean(n2s)

    folios_list = [{"folio": f, "idx": i, "paras": ps} for i, (f, ps) in enumerate(sorted(by_fol.items()))]
    k3d = probes.eval_k3_and_step4(folios_list)
    print(
        f"  {label:<26} | coreMI1_fol={ex1_fol:+5.1f}mb (netLn={ex1_ln:+5.1f}, raw={obs1:5.1f}) | "
        f"coreMI2={ex2:+5.1f}mb | K3={k3d['sync']:.2f} | STEP4={k3d['s4_h']}/{k3d['s4_t']}"
    )
    return {
        "mi_lag1_fol": ex1_fol, "mi_lag1_ln": ex1_ln, "mi_lag2_ex": ex2,
        "k3": float(k3d["sync"]), "step4_h": float(k3d["s4_h"]), "step4_t": float(k3d["s4_t"]),
    }


def eval_canon_v0_v4_lag3(
    by_fol: dict[str, list[list[list[str]]]],
    pme_map: dict[str, tuple[str, str, str]],
    vmap: dict[str, dict[str, str]],
    keep_sets: dict[str, set[str]],
    label: str,
    n_perm: int = 25,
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
            f"  {label:<26} {bn:<7} | V0={pb0:.3f}x | V4={pb4:.3f}x({o4[bi]:5d}/{mu4:6.1f}, z={(o4[bi]-mu4)/max(1e-9,sd4):+4.1f}, "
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


def compute_split_ppmi_svd_metrics(
    by_fol: dict[str, list[list[list[str]]]],
    n_top: int = 200,
    n_ctx: int = 400,
    rank: int = 16,
) -> dict[str, dict[str, float]]:
    wc: collections.Counter[str] = collections.Counter()
    for ps in by_fol.values():
        for p in ps:
            for ln in p:
                for w in ln:
                    wc[w] += 1
    top_words = [w for w, _ in wc.most_common(n_top)]
    w2i = {w: i for i, w in enumerate(top_words)}
    ctx_words = [w for w, _ in wc.most_common(n_ctx)] + ["<BOS>", "<EOS>"]
    c2j = {w: j for j, w in enumerate(ctx_words)}
    nc = len(ctx_words)

    mat_full = np.zeros((len(top_words), 2 * nc), dtype=np.float64)
    for ps in by_fol.values():
        for p in ps:
            for ln in p:
                L = len(ln)
                for idx, w in enumerate(ln):
                    wi = w2i.get(w)
                    if wi is None:
                        continue
                    prev_w = ln[idx - 1] if idx > 0 else "<BOS>"
                    next_w = ln[idx + 1] if idx + 1 < L else "<EOS>"
                    jl = c2j.get(prev_w)
                    if jl is not None:
                        mat_full[wi, jl] += 1.0
                    jr = c2j.get(next_w)
                    if jr is not None:
                        mat_full[wi, nc + jr] += 1.0

    pme_top = [canon_pme_split(w, "CANON_A") for w in top_words]
    cores = [re.sub(r"e+", "e", x[1]) for x in pme_top]
    ps_top = [x[0] for x in pme_top]
    es_top = [x[2] for x in pme_top]

    def eval_mat(mat: np.ndarray) -> dict[str, float]:
        tot = float(mat.sum())
        if tot <= 0.0:
            return {}
        row_s = mat.sum(axis=1, keepdims=True)
        col_s = mat.sum(axis=0, keepdims=True)
        denom = row_s @ col_s
        with np.errstate(divide="ignore", invalid="ignore"):
            ratio = np.where((mat > 0) & (denom > 0), (mat * tot) / denom, 1.0)
            ppmi = np.maximum(0.0, np.log2(ratio))

        u, s, _vt = np.linalg.svd(ppmi, full_matrices=False)
        r = min(rank, len(s))
        emb = u[:, :r] * np.sqrt(np.maximum(s[:r], 0.0))
        norms = np.linalg.norm(emb, axis=1, keepdims=True)
        emb = np.where(norms > 1e-12, emb / np.maximum(norms, 1e-12), 0.0)
        sim = emb @ emb.T
        np.fill_diagonal(sim, -2.0)

        top1_all, top1_diffm, top1_diffpe = [], [], []
        for i in range(len(top_words)):
            row = sim[i]
            ord_j = np.argsort(row)[::-1]
            top1_all.append(float(row[ord_j[0]]))
            for j in ord_j:
                if j != i and cores[j] != cores[i]:
                    top1_diffm.append(float(row[j]))
                    break
            for j in ord_j:
                if j != i and ps_top[j] != ps_top[i] and es_top[j] != es_top[i]:
                    top1_diffpe.append(float(row[j]))
                    break

        return {
            "top1_all": float(np.mean(top1_all)),
            "top1_diffM": float(np.mean(top1_diffm)) if top1_diffm else 0.0,
            "top1_diffPE": float(np.mean(top1_diffpe)) if top1_diffpe else 0.0,
        }

    return {
        "BOTH": eval_mat(mat_full),
        "LEFT": eval_mat(mat_full[:, :nc]),
        "RIGHT": eval_mat(mat_full[:, nc:]),
    }


def eval_stress_a_split_ppmi_svd(
    by_fol: dict[str, list[list[list[str]]]],
    label: str,
    n_chain: int = 5,
) -> dict[str, dict[str, float]]:
    obs_all = compute_split_ppmi_svd_metrics(by_fol)
    ch_runs = [
        compute_split_ppmi_svd_metrics(
            generate_chain_words_baseline(by_fol, SEED + 8000 + k + (hash(label) & 0xFF))
        )
        for k in range(n_chain)
    ]
    out: dict[str, dict[str, float]] = {}
    for side in ("BOTH", "LEFT", "RIGHT"):
        obs = dict(obs_all[side])
        ch_top1 = statistics.fmean(r[side]["top1_all"] for r in ch_runs)
        ch_dm = statistics.fmean(r[side]["top1_diffM"] for r in ch_runs)
        ch_dpe = statistics.fmean(r[side]["top1_diffPE"] for r in ch_runs)
        d_top1 = obs["top1_all"] - ch_top1
        d_dm = obs["top1_diffM"] - ch_dm
        d_dpe = obs["top1_diffPE"] - ch_dpe
        print(
            f"  {label:<26} [{side:<5}] | top1={obs['top1_all']:.3f}(ch {ch_top1:.3f}, d={d_top1:+.3f}) "
            f"diffM={obs['top1_diffM']:.3f}(d={d_dm:+.3f}) diffPE={obs['top1_diffPE']:.3f}(d={d_dpe:+.3f})"
        )
        obs.update({"d_top1": d_top1, "d_diffM": d_dm, "d_diffPE": d_dpe})
        out[side] = obs
    return out


def eval_odd_even_w7_and_oov(
    by_fol: dict[str, list[list[list[str]]]],
    label: str,
) -> dict[str, float]:
    fols = sorted(by_fol)
    tr_lines: list[list[str]] = []
    te_lines: list[list[str]] = []
    for idx, f in enumerate(fols):
        dst = tr_lines if (idx % 2 == 1) else te_lines
        for p in by_fol[f]:
            for ln in p:
                if ln:
                    dst.append(ln)

    def score_w7(train_lns: list[list[str]], test_lns: list[list[str]], with_seam: bool) -> dict[str, float]:
        uni: collections.Counter[str] = collections.Counter()
        bg: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
        bg_tot: collections.Counter[str] = collections.Counter()
        sm: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
        sm_tot: collections.Counter[str] = collections.Counter()
        for ln in train_lns:
            prev = "<BOS>"
            st = "START"
            for w in ln:
                uni[w] += 1
                bg[prev][w] += 1
                bg_tot[prev] += 1
                if with_seam:
                    sm[st][w] += 1
                    sm_tot[st] += 1
                    st = seam_state_8(w)
                prev = w
        n_tr = float(sum(uni.values()))
        v_tr = len(uni)
        te_vocab = {w for ln in test_lns for w in ln}
        n_oov = max(1, len(te_vocab - set(uni.keys())))
        denom = n_tr + v_tr
        p_unk = (v_tr / denom) / n_oov
        D = 0.75
        ll_u = ll_b = ll_s = 0.0
        n_te = oov = 0
        for ln in test_lns:
            prev = "<BOS>"
            st = "START"
            for w in ln:
                n_te += 1
                if w not in uni:
                    oov += 1
                pu = (uni[w] / denom) if w in uni else p_unk
                ll_u -= math.log2(pu)
                bt = bg_tot.get(prev, 0)
                if bt > 0:
                    lam = (D * len(bg[prev])) / bt
                    pb = (max(0.0, bg[prev].get(w, 0) - D) / bt) + lam * pu
                else:
                    pb = pu
                ll_b -= math.log2(pb)
                if with_seam:
                    smt = sm_tot.get(st, 0)
                    if smt > 0:
                        ls = (D * len(sm[st])) / smt
                        ps = (max(0.0, sm[st].get(w, 0) - D) / smt) + ls * pu
                    else:
                        ps = pu
                    ll_s -= math.log2(ps)
                    st = seam_state_8(w)
                prev = w
        return {
            "h_uni": ll_u / max(1, n_te),
            "h_bg": ll_b / max(1, n_te),
            "h_seam": (ll_s / max(1, n_te)) if with_seam else 0.0,
            "oov_pct": 100.0 * oov / max(1, n_te),
        }

    w_res = score_w7(tr_lines, te_lines, with_seam=True)
    w2c = {w: core_canon(w) for ln in tr_lines + te_lines for w in ln}
    c_res = score_w7([[w2c[w] for w in ln] for ln in tr_lines], [[w2c[w] for w in ln] for ln in te_lines], False)

    fol_pairs = []
    for f in fols:
        pl = []
        for p in by_fol[f]:
            for ln in p:
                for i in range(len(ln) - 1):
                    pl.append((w2c[ln[i]], w2c[ln[i + 1]]))
        fol_pairs.append((f, pl))
    c_dir = eval_odd_even_gain_1stage(fol_pairs)

    dh_bg_uni = 1000.0 * (w_res["h_uni"] - w_res["h_bg"])
    dh_seam = 1000.0 * (w_res["h_uni"] - w_res["h_seam"])
    dh_core_w7 = 1000.0 * (c_res["h_uni"] - c_res["h_bg"])
    print(
        f"  {label:<26} | OOV={w_res['oov_pct']:4.1f}% | dH_w7(bg={dh_bg_uni:+6.1f}, sm={dh_seam:+5.1f}, core={dh_core_w7:+6.1f}) "
        f"| core_Dir_opt={c_dir['dH']:+6.1f}mb (b={c_dir['beta']:.0f})"
    )
    return {
        "oov_pct": w_res["oov_pct"],
        "dh_bg_uni": dh_bg_uni,
        "dh_seam": dh_seam,
        "dh_core_w7": dh_core_w7,
        "dh_core_dir_opt": c_dir["dH"],
    }


def main() -> None:
    t0 = time.time()
    print("=== ASTROLAB LAB W9: E_{t-1}->M_t SEAM ANATOMY & 4 MARKOV-SCREENED CONTINUOUS-STREAM (P|M|E) ENCODERS ===")
    run_canonical_unit_tests()

    b_zl, meta_zl = load_b_paras_and_meta("zl")
    b_it, meta_it = load_b_paras_and_meta("it")
    lat_by_tr = load_authentic_latin_by_treatise()
    lat_all = lat_by_tr["egerton"] + lat_by_tr["trotula"] + lat_by_tr["balneis"]
    print(f"Loaded B_ZL={len(b_zl)} fols, B_IT={len(b_it)} fols, authentic 15th-c Latin={len(lat_all)} words")

    # ==================================================================================
    # PART 1: FORENSIC DISSECTION OF REAL CURRIER B's dH(M_t | E_{t-1})
    # ==================================================================================
    print("\n=== PART 1: FORENSIC DISSECTION OF REAL CURRIER B dH(M_t | E_{t-1}) (ZL & IT, CANON_A) ===")
    dissect_em_seam_anatomy(b_zl, "REAL_CURRIER_B_ZL", print_drivers=True)
    dissect_em_seam_anatomy(b_it, "REAL_CURRIER_B_IT", print_drivers=True)
    dissect_em_seam_anatomy(generate_chain_words_baseline(b_zl, SEED + 111), "CHAIN_WORDS_ZL (ctrl)", print_drivers=False)
    dissect_em_seam_anatomy(generate_e_to_p_only_null(b_zl, SEED + 222), "E_TO_P_ONLY_NULL_ZL (ctrl)", print_drivers=False)

    # ==================================================================================
    # PART 2: 4 REVERSIBLE MARKOV-SCREENED COMPOSITIONAL (P|M|E) LATIN ENCODERS
    # ==================================================================================
    clean_m_pool = build_clean_canon_m_pool(b_zl, 7500)
    lab = W9ChainPMEEncoderLab(b_zl, meta_zl, lat_by_tr, clean_m_pool)
    lab.verify_rt(n_msg=200)

    syn_models, syn_stats = lab.generate_corpora()
    modes = (
        "CHAIN_3CHAR_PME",
        "CHAIN_VAR_BOUNDARY_PME",
        "CHAIN_2PART_STEM_BRIDGE",
        "CHAIN_VAR_BIFDRIFT_E",
    )
    for m in modes:
        print(f"  Generated {m:<26}: {syn_stats[m]}")

    print("\n=== PART 2.1: MARKOV-SCREENING & FORWARD/BACKWARD ANATOMY OF THE 4 CHAIN-(P|M|E) ENCODERS ===")
    for mode in modes:
        dissect_em_seam_anatomy(syn_models[mode], mode, print_drivers=False)

    print("\n=== PART 2.2: PER-CORE P <-> E | M COUPLING & ENDING ENTROPY ===")
    eval_pem_coupling(b_zl, "REAL_CURRIER_B_ZL")
    eval_pem_coupling(b_it, "REAL_CURRIER_B_IT")
    for mode in modes:
        eval_pem_coupling(syn_models[mode], mode)

    print("\n=== PART 2.3: 9-WALL ENVELOPE + E->P SEAM (REAL B vs 4 W9 MODELS) ===")
    eval_9_walls(b_zl, "REAL_CURRIER_B_ZL", n_perm=15)
    eval_9_walls(b_it, "REAL_CURRIER_B_IT", n_perm=15)
    for mode in modes:
        eval_9_walls(syn_models[mode], mode, n_perm=15)

    print("\n=== PART 2.4: CRYPTANALYTIC DISTINGUISHABILITY (coreMI1/2, K3, STEP4) ===")
    eval_cryptanalytic_distinguishability(b_zl, "REAL_CURRIER_B_ZL")
    eval_cryptanalytic_distinguishability(b_it, "REAL_CURRIER_B_IT")
    for mode in modes:
        eval_cryptanalytic_distinguishability(syn_models[mode], mode)

    print("\n=== PART 2.5: CANONICAL (CANON_A) BODY_ONLY LAG>=3 V0 -> V4 & 4-WAY PROFILE ===")
    for rname, corp in (("REAL_CURRIER_B_ZL", b_zl), ("REAL_CURRIER_B_IT", b_it)):
        pm, vm, ks = build_pme_and_keep_sets(corp)
        eval_canon_v0_v4_lag3(corp, pm, vm, ks, rname, n_perm=25)
    for mode in modes:
        corp = syn_models[mode]
        pm, vm, ks = build_pme_and_keep_sets(corp)
        eval_canon_v0_v4_lag3(corp, pm, vm, ks, mode, n_perm=25)

    print("\n=== PART 2.6: CANONICAL (CANON_A) 6-LEVEL SPATIAL SCALE LADDER (S1..S6, BODY_ONLY) ===")
    for rname, corp, meta in (("REAL_CURRIER_B_ZL", b_zl, meta_zl), ("REAL_CURRIER_B_IT", b_it, meta_it)):
        pm, vm, ks = build_pme_and_keep_sets(corp)
        print_spatial_ladder(f"{rname} CANON_A", compute_spatial_scale_ladder(corp, meta, pm, vm, ks, True))
    for mode in modes:
        corp = syn_models[mode]
        pm, vm, ks = build_pme_and_keep_sets(corp)
        print_spatial_ladder(f"{mode} CANON_A", compute_spatial_scale_ladder(corp, meta_zl, pm, vm, ks, True))

    print("\n=== PART 2.7: SPLIT PPMI-SVD (BOTH / LEFT / RIGHT, RANK 16 vs 5x CHAIN_WORDS) ===")
    eval_stress_a_split_ppmi_svd(b_zl, "REAL_CURRIER_B_ZL", n_chain=5)
    eval_stress_a_split_ppmi_svd(b_it, "REAL_CURRIER_B_IT", n_chain=5)
    for mode in modes:
        eval_stress_a_split_ppmi_svd(syn_models[mode], mode, n_chain=5)

    print("\n=== PART 2.8: BLIND ODD -> EVEN OOV & W7/DIRICHLET SUMMARY ===")
    eval_odd_even_w7_and_oov(b_zl, "REAL_CURRIER_B_ZL")
    eval_odd_even_w7_and_oov(b_it, "REAL_CURRIER_B_IT")
    for mode in modes:
        eval_odd_even_w7_and_oov(syn_models[mode], mode)

    print(f"\nDone in {time.time() - t0:.1f}s.")


if __name__ == "__main__":
    main()
