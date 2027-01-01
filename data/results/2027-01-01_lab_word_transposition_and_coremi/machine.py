#!/usr/bin/env python3
"""
W8 forensic decomposition + zero-SAT constructive test on authentic 15th-century Latin
(`Egerton 747`, `Trotula`, `De Balneis`) vs Currier B (`ZL`, `IT`, `CANON_A` `sh`-intact):

Part 1 — Forensic Decomposition & 2D / Multi-Lag Word-Transposition Scan:
  1. Decomposes Currier B's plug-in `coreMI1` (`+109/+102 mb`) vs blind `ODD -> EVEN core_dH`
     (`-64.4/-65.2 mb`) into:
       (a) exact finite-sample Miller-Madow plug-in bias via within-line & within-folio shuffles,
       (b) 8-state surface-seam `CHAIN_WORDS` mediation (`E_{t-1} -> P_t -> M_t`) and direct
           conditional MI `I(M_{t-1}; M_t | E_{t-1})`,
       (c) blind `ODD -> EVEN` core cross-entropy with BOTH W7 fixed `D=0.75` AND optimally-tuned
           backoff (`KN` interpolation + Dirichlet `(c + beta*p_uni)/(tot + beta)`, tuned strictly
           by 5-fold CV on `ODD` folios and evaluated blind on `EVEN`), PLUS blind above-seam gain
           `H(M_t | E_{t-1}) - H(M_t | M_{t-1}, E_{t-1})`, calibrated against authentic Latin prose.
  2. Scans bias-corrected `coreMI_net` (top-60+`_R`, vs within-paragraph shuffles) AND blind
     optimally-interpolated `ODD -> EVEN core_dH_opt` across:
       - horizontal word lags `k = 1, 2, 3, 4, 5, 6, 7, 8, 10, 12` inside paragraphs,
       - 2D vertical column neighbor `(line r, col c) -> (line r+1, col c)` (left-aligned,
         right-aligned, normalized fractional `c / len`),
       - half-paragraph stride `k = L_para // 2`,
       - boustrophedon alternating line reading (and boustrophedon + 3-word block unwind),
     on BOTH `BODY_ONLY` and `ALL` lines of `ZL` & `IT`, calibrated on `200/200` RT planted
     word-level transpositions (`WORD_COL_GRID_SEAM`, `WORD_STRIDE_INTERLEAVE_SEAM`,
     `HALF_STRIDE_CALIB`, `WORD_BOUSTRO_BLOCK_SEAM`).

Part 2 — 4 Strictly Reversible (`200/200` RT, ZERO SAT) Word-Transposition & Catalog-List Latin
Encoders with stable `CANON_A` `M` cores, empirical `P <-> E | M`, gentle AR(1) bifolio drift on
`P`, and reversible surface `E_{t-1} -> P_t` seam layered on the output word order:
  1. `WORD_COL_GRID_SEAM`: 2D columnar word transposition matching Currier B line lengths.
  2. `WORD_STRIDE_INTERLEAVE_SEAM`: intra-paragraph half-paragraph interleave `(0, H, 1, H+1, ...)`.
  3. `WORD_BOUSTRO_BLOCK_SEAM`: boustrophedon alternating line direction + 3-word block reversal.
  4. `LATIN_CATALOG_LIST_SEAM`: authentic 15th-c herbal/recipe non-sequential content-word
     bag-of-ingredients / catalog list (plus diagnostic alphabetical-order check).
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

SEED = 20270101 + 88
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
END_TO_IDX = {e: i for i, e in enumerate(CANON_ENDS_STR)}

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

LATIN_STOPWORDS = frozenset({
    "et", "in", "de", "ad", "cum", "est", "non", "ut", "si", "que", "quod", "qui",
    "quae", "que", "vel", "aut", "per", "ex", "pro", "sub", "ab", "sed", "enim",
    "nam", "hoc", "haec", "hic", "sunt", "erat", "fuit", "super", "contra", "inter",
    "sicut", "autem", "vero", "etiam", "item", "eius", "eiusdem", "tamen", "velut",
    "atque", "ac", "nec", "neque", "nisi", "quia", "quoniam", "dum", "quam", "tam",
    "sic", "ita", "ubi", "inde", "unde", "tunc", "post", "ante", "sine", "circa",
    "uel", "a", "e", "o", "id", "ea", "eo", "ei", "is", "se", "te", "me", "nos",
    "vos", "sua", "suo", "sui", "suis", "suum", "suam", "illa", "ille", "illud",
    "ista", "iste", "istud", "ipso", "ipsa", "ipse", "ipsum", "quidem", "ergo",
    "igitur", "ideo", "propter", "secundum", "usque", "valde", "multum", "magis",
})

LATIN_TOP21_SUFS = (
    "atur", "itur", "ibus", "orum", "unt",
    "um", "is", "em", "us", "am", "at", "es", "et", "it", "er", "os", "as",
    "a", "e", "o", "i",
)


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


def split_latin_stem_suf(w: str) -> tuple[str, str]:
    for s in LATIN_TOP21_SUFS:
        if w.endswith(s) and len(w) - len(s) >= 2:
            return w[: -len(s)], s
    return w, ""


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


class EmpiricalPEMTemplates:
    """
    Empirical Currier B per-core `P <-> E | M` template bank learned purely from Currier B (`ZL`).
    """

    def __init__(self, b_by_fol: dict[str, list[list[list[str]]]]) -> None:
        self.p_by_st: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
        self.e_global: collections.Counter[str] = collections.Counter()
        self.p_global: collections.Counter[str] = collections.Counter()
        m_e: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
        m_p: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
        me_p: dict[tuple[str, str], collections.Counter[str]] = collections.defaultdict(collections.Counter)
        m_tot: collections.Counter[str] = collections.Counter()

        for ps in b_by_fol.values():
            for p in ps:
                for ln in p:
                    st = "START"
                    for w in ln:
                        pr, m, en = canon_pme_split(w, "CANON_A")
                        if pr in P_POOL_A:
                            self.p_by_st[st][pr] += 1
                            self.p_global[pr] += 1
                        if en in CANON_ENDS_STR:
                            self.e_global[en] += 1
                            if m:
                                m_e[m][en] += 1
                                if pr in P_POOL_A:
                                    me_p[(m, en)][pr] += 1
                        if m:
                            m_tot[m] += 1
                            if pr in P_POOL_A:
                                m_p[m][pr] += 1
                        st = seam_state_8(w)

        e_glob_tot = sum(self.e_global.values())
        p_glob_tot = sum(self.p_global.values())
        self.p_glob_prob = {pr: (self.p_global[pr] + 0.5) / (p_glob_tot + 4.0) for pr in P_POOL_A}
        self.e_glob_prob = {en: (self.e_global[en] + 0.5) / (e_glob_tot + 11.0) for en in CANON_ENDS_STR}

        self.seam_prob: dict[str, dict[str, float]] = {}
        for st, cnt in self.p_by_st.items():
            tot = sum(cnt.values())
            self.seam_prob[st] = {
                pr: (cnt.get(pr, 0) + 0.5 * self.p_glob_prob[pr]) / (tot + 0.5) for pr in P_POOL_A
            }
        self.seam_prob.setdefault("START", dict(self.p_glob_prob))

        top_ms = [m for m, _c in m_tot.most_common(220) if sum(m_e[m].values()) >= 5]
        self.templates: list[dict] = []
        rng = random.Random(SEED + 777)
        for m in top_ms:
            ec = m_e[m]
            ec_tot = max(1, sum(ec.values()))
            e_scored = sorted(
                CANON_ENDS_STR,
                key=lambda en: (
                    ec.get(en, 0) / ec_tot,
                    0.05 * self.e_glob_prob[en] + 1e-4 * rng.random(),
                ),
                reverse=True,
            )
            mp_tot = sum(m_p[m].values())
            p_m_prob = {
                pr: (m_p[m].get(pr, 0) + 1.0 * self.p_glob_prob[pr]) / (mp_tot + 1.0) for pr in P_POOL_A
            }
            p_given_e: dict[str, dict[str, float]] = {}
            for en in CANON_ENDS_STR:
                c_mep = me_p.get((m, en))
                tot_mep = sum(c_mep.values()) if c_mep else 0
                if tot_mep >= 2:
                    p_given_e[en] = {
                        pr: (c_mep.get(pr, 0) + 1.2 * p_m_prob[pr] + 0.15 * self.p_glob_prob[pr])
                        / (tot_mep + 1.35)
                        for pr in P_POOL_A
                    }
                else:
                    p_given_e[en] = {
                        pr: (0.85 * p_m_prob[pr] + 0.15 * self.p_glob_prob[pr]) for pr in P_POOL_A
                    }
            self.templates.append(
                {
                    "b_core": m,
                    "e_order": tuple(e_scored),
                    "p_given_e": p_given_e,
                }
            )
        self._p_w_cache: dict[tuple[str, int, str], tuple[float, ...]] = {}

    def assign_template_idx(self, core_rank: int) -> int:
        return core_rank % len(self.templates)

    def e_order_for(self, tpl_idx: int) -> tuple[str, ...]:
        return self.templates[tpl_idx]["e_order"]

    def _base_p_weights(self, st: str, tpl_idx: int, en: str) -> tuple[float, ...]:
        key = (st, tpl_idx, en)
        ws = self._p_w_cache.get(key)
        if ws is None:
            sp = self.seam_prob.get(st, self.seam_prob["START"])
            pe = self.templates[tpl_idx]["p_given_e"][en]
            ws = tuple(
                max(1e-6, (sp[pr] ** 1.15) * ((pe[pr] / max(1e-4, self.p_glob_prob[pr])) ** 0.95))
                for pr in P_POOL_A
            )
            self._p_w_cache[key] = ws
        return ws

    def pick_p(
        self,
        st: str,
        tpl_idx: int,
        en: str,
        rng: random.Random,
        p_bias: tuple[float, ...] | None = None,
    ) -> str:
        base = self._base_p_weights(st, tpl_idx, en)
        ws = base if p_bias is None else tuple(a * b for a, b in zip(base, p_bias))
        tot = sum(ws)
        r = rng.random() * tot
        acc = 0.0
        for i, w in enumerate(ws):
            acc += w
            if r <= acc:
                return P_POOL_A[i]
        return P_POOL_A[-1]


class GentleBifolioSecondaryDrift:
    """
    Gentle AR(1) Gaussian bifolio + leaf + folio drift on secondary realization (`P`),
    preserving 100% deterministic reversibility without hidden state.
    """

    def __init__(
        self,
        b_by_fol: dict[str, list[list[list[str]]]],
        meta_b: dict[str, dict[str, str]],
        phi: float = 0.86,
        beta_p: float = 0.55,
        seed: int = SEED + 4040,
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

        bif_p: dict[str, list[list[float]]] = {}
        cur_p = [[rng.gauss(0.0, 1.0) for _ in range(8)] for _ in range(17)]
        for bf in bifolios_ordered:
            cur_p = [
                [phi * cur_p[g][k] + innov * rng.gauss(0.0, 1.0) for k in range(8)]
                for g in range(17)
            ]
            bif_p[bf] = [list(row) for row in cur_p]

        self.fol_p_mult: dict[str, list[tuple[float, ...]]] = {}
        leaf_p: dict[str, list[list[float]]] = {}
        for fol in sorted(b_by_fol):
            bf = meta_b[fol]["bifolio"]
            lf = meta_b[fol]["leaf"]
            if lf not in leaf_p:
                leaf_p[lf] = [[rng.gauss(0.0, 0.30) for _ in range(8)] for _ in range(17)]
            pm_list = []
            for g in range(17):
                pm_list.append(
                    tuple(
                        math.exp(beta_p * (bif_p[bf][g][k] + leaf_p[lf][g][k] + rng.gauss(0.0, 0.20)))
                        for k in range(8)
                    )
                )
            self.fol_p_mult[fol] = pm_list
        self.default_fol = sorted(b_by_fol)[0]

    def p_mult(self, fol: str | None, band: int) -> tuple[float, ...]:
        fk = fol if (fol in self.fol_p_mult) else self.default_fol
        return self.fol_p_mult[fk][band]


# ======================================================================================
# STABLE-M LATIN ENCODER + 4 REVERSIBLE TRANSPOSITION / CATALOG-LIST ARCHITECTURES
# ======================================================================================

class W8TranspositionCatalogLab:
    """
    Stable-M `CANON_A` `P|M|E` encoder over authentic 15th-c Latin (`Egerton 747`, `Trotula`,
    `De Balneis`), supporting 4 primary reversible (`200/200` EXACT RT, ZERO SAT) models plus
    two calibration baselines (`LATIN_PROSE_SEAM`, `HALF_STRIDE_CALIB`) and an alphabetical
    catalog check (`LATIN_CATALOG_ALPHA_CHECK`).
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
        self.pem = EmpiricalPEMTemplates(b_by_fol)
        self.bif = GentleBifolioSecondaryDrift(b_by_fol, meta_b)

        stem_c: collections.Counter[str] = collections.Counter()
        suf_c: collections.Counter[str] = collections.Counter()
        for w in self.all_lat_words:
            st, sf = split_latin_stem_suf(w)
            stem_c[st] += 1
            suf_c[sf] += 1

        self.suf_rank_list = [sf for sf, _ in suf_c.most_common()]
        for sf in ("",) + LATIN_TOP21_SUFS:
            if sf not in self.suf_rank_list:
                self.suf_rank_list.append(sf)
        assert len(self.suf_rank_list) == 22, f"Expected 22 suffixes, got {len(self.suf_rank_list)}"
        self.suf2slot = {sf: idx for idx, sf in enumerate(self.suf_rank_list)}

        ranked_stems = [st for st, _ in stem_c.most_common()]
        assert len(clean_m_pool) >= len(ranked_stems), f"Pool {len(clean_m_pool)} < stems {len(ranked_stems)}"

        self.stem2m: dict[str, str] = {}
        self.m2stem: dict[str, str] = {}
        self.m2tpl: dict[str, int] = {}
        self.m2band: dict[str, int] = {}
        for rank, st in enumerate(ranked_stems):
            m = clean_m_pool[rank]
            self.stem2m[st] = m
            self.m2stem[m] = st
            self.m2tpl[m] = self.pem.assign_template_idx(rank)
            self.m2band[m] = rank % 17

        self.tpl_slot2e: list[tuple[str, ...]] = []
        self.tpl_e2suf: list[dict[str, str]] = []
        for tpl_idx in range(len(self.pem.templates)):
            eo = self.pem.e_order_for(tpl_idx)
            assert len(eo) == 22
            self.tpl_slot2e.append(eo)
            self.tpl_e2suf.append({eo[i]: self.suf_rank_list[i] for i in range(22)})

        self.n_cores = len(self.stem2m)

    def _encode_lines_with_seam(
        self,
        lat_lines: list[list[str]],
        fol: str,
        seed_offset: int,
    ) -> list[list[str]]:
        rng = random.Random(SEED + seed_offset * 131 + (hash(fol) & 0xFFFF))
        out_lines: list[list[str]] = []
        for ln in lat_lines:
            st = "START"
            row: list[str] = []
            for w in ln:
                stem, suf = split_latin_stem_suf(w)
                m = self.stem2m[stem]
                tpl_idx = self.m2tpl[m]
                en = self.tpl_slot2e[tpl_idx][self.suf2slot[suf]]
                pb = self.bif.p_mult(fol, self.m2band[m])
                pr = self.pem.pick_p(st, tpl_idx, en, rng, p_bias=pb)
                tok = pr + m + en
                row.append(tok)
                st = seam_state_8(tok)
            out_lines.append(row)
        return out_lines

    def _decode_lines_strip_seam(self, voy_lines: list[list[str]]) -> list[list[str]]:
        out_lines: list[list[str]] = []
        for ln in voy_lines:
            row: list[str] = []
            for tok in ln:
                _pr, m, en = canon_pme_split(tok, "CANON_A")
                stem = self.m2stem[m]
                suf = self.tpl_e2suf[self.m2tpl[m]][en]
                row.append(stem + suf)
            out_lines.append(row)
        return out_lines

    @staticmethod
    def _refold(flat: list[str], lengths: list[int]) -> list[list[str]]:
        out = []
        idx = 0
        for L in lengths:
            out.append(flat[idx : idx + L])
            idx += L
        return out

    # --- Baseline 0: Untransposed Latin Prose ---
    def enc_prose(self, para_lines: list[list[str]], fol: str, seed_offset: int) -> list[list[str]]:
        return self._encode_lines_with_seam(para_lines, fol, seed_offset)

    def dec_prose(self, voy_lines: list[list[str]]) -> list[list[str]]:
        return self._decode_lines_strip_seam(voy_lines)

    # --- Model 1: WORD_COL_GRID_SEAM (2D Columnar Transposition) ---
    def enc_col_grid(self, para_lines: list[list[str]], fol: str, seed_offset: int) -> list[list[str]]:
        lengths = [len(ln) for ln in para_lines]
        flat = [w for ln in para_lines for w in ln]
        R = len(lengths)
        max_c = max(lengths) if lengths else 0
        grid: list[list[str]] = [[""] * L for L in lengths]
        pos = 0
        for c in range(max_c):
            for r in range(R):
                if c < lengths[r]:
                    grid[r][c] = flat[pos]
                    pos += 1
        return self._encode_lines_with_seam(grid, fol, seed_offset)

    def dec_col_grid(self, voy_lines: list[list[str]]) -> list[list[str]]:
        grid = self._decode_lines_strip_seam(voy_lines)
        lengths = [len(ln) for ln in grid]
        R = len(lengths)
        max_c = max(lengths) if lengths else 0
        flat: list[str] = []
        for c in range(max_c):
            for r in range(R):
                if c < lengths[r]:
                    flat.append(grid[r][c])
        return self._refold(flat, lengths)

    # --- Model 2: WORD_STRIDE_INTERLEAVE_SEAM (0, H, 1, H+1, ...) ---
    def enc_stride_interleave(self, para_lines: list[list[str]], fol: str, seed_offset: int) -> list[list[str]]:
        lengths = [len(ln) for ln in para_lines]
        flat = [w for ln in para_lines for w in ln]
        n = len(flat)
        h = (n + 1) // 2
        inter: list[str] = []
        for i in range(h):
            inter.append(flat[i])
            if i + h < n:
                inter.append(flat[i + h])
        return self._encode_lines_with_seam(self._refold(inter, lengths), fol, seed_offset)

    def dec_stride_interleave(self, voy_lines: list[list[str]]) -> list[list[str]]:
        dec_lines = self._decode_lines_strip_seam(voy_lines)
        lengths = [len(ln) for ln in dec_lines]
        inter = [w for ln in dec_lines for w in ln]
        orig = inter[0::2] + inter[1::2]
        return self._refold(orig, lengths)

    # --- Calibration Plant: HALF_STRIDE_CALIB (inverse interleave: evens then odds -> lag = ceil(N/2)) ---
    def enc_half_stride_calib(self, para_lines: list[list[str]], fol: str, seed_offset: int) -> list[list[str]]:
        lengths = [len(ln) for ln in para_lines]
        flat = [w for ln in para_lines for w in ln]
        dealt = flat[0::2] + flat[1::2]
        return self._encode_lines_with_seam(self._refold(dealt, lengths), fol, seed_offset)

    def dec_half_stride_calib(self, voy_lines: list[list[str]]) -> list[list[str]]:
        dec_lines = self._decode_lines_strip_seam(voy_lines)
        lengths = [len(ln) for ln in dec_lines]
        dealt = [w for ln in dec_lines for w in ln]
        n = len(dealt)
        h = (n + 1) // 2
        evens = dealt[:h]
        odds = dealt[h:]
        orig: list[str] = []
        for i in range(h):
            orig.append(evens[i])
            if i < len(odds):
                orig.append(odds[i])
        return self._refold(orig, lengths)

    # --- Model 3: WORD_BOUSTRO_BLOCK_SEAM (3-word block reversal + boustrophedon alternating lines) ---
    def enc_boustro_block(self, para_lines: list[list[str]], fol: str, seed_offset: int) -> list[list[str]]:
        lengths = [len(ln) for ln in para_lines]
        flat = [w for ln in para_lines for w in ln]
        blk: list[str] = []
        for i in range(0, len(flat), 3):
            blk.extend(reversed(flat[i : i + 3]))
        lines = self._refold(blk, lengths)
        boustro = [list(reversed(ln)) if (r % 2 == 1) else ln for r, ln in enumerate(lines)]
        return self._encode_lines_with_seam(boustro, fol, seed_offset)

    def dec_boustro_block(self, voy_lines: list[list[str]]) -> list[list[str]]:
        boustro = self._decode_lines_strip_seam(voy_lines)
        lengths = [len(ln) for ln in boustro]
        lines = [list(reversed(ln)) if (r % 2 == 1) else ln for r, ln in enumerate(boustro)]
        blk = [w for ln in lines for w in ln]
        orig: list[str] = []
        for i in range(0, len(blk), 3):
            orig.extend(reversed(blk[i : i + 3]))
        return self._refold(orig, lengths)

    # --- Model 4: LATIN_CATALOG_LIST_SEAM (non-sequential authentic content-word bag-of-ingredients) ---
    def enc_catalog_list(self, catalog_para_lines: list[list[str]], fol: str, seed_offset: int) -> list[list[str]]:
        return self._encode_lines_with_seam(catalog_para_lines, fol, seed_offset)

    def dec_catalog_list(self, voy_lines: list[list[str]]) -> list[list[str]]:
        return self._decode_lines_strip_seam(voy_lines)

    def verify_rt(self, n_msg: int = 200) -> None:
        print("\n=== PART 0: ROUND-TRIP VERIFICATION (200/200 AUTHENTIC 15th-c LATIN PARAGRAPHS EACH) ===")
        fol_list = sorted(self.b_by_fol)
        content_lat = [w for w in self.all_lat_words if w not in LATIN_STOPWORDS and len(w) >= 3]
        msgs_prose: list[list[list[str]]] = []
        msgs_cat: list[list[list[str]]] = []
        rng_cat = random.Random(SEED + 31337)
        for i in range(n_msg):
            base = self.all_lat_words[i * 36 : i * 36 + 36]
            msgs_prose.append([base[0:8], base[8:17], base[17:24], base[24:31], base[31:36]])
            cbase = list(content_lat[(i * 36) % (len(content_lat) - 40) : (i * 36) % (len(content_lat) - 40) + 36])
            rng_cat.shuffle(cbase)
            msgs_cat.append([cbase[0:8], cbase[8:17], cbase[17:24], cbase[24:31], cbase[31:36]])

        for name, enc_fn, dec_fn, msgs in (
            ("WORD_COL_GRID_SEAM", lambda m: self.enc_col_grid(m, fol_list[0], 11), self.dec_col_grid, msgs_prose),
            ("WORD_STRIDE_INTERLEAVE_SEAM", lambda m: self.enc_stride_interleave(m, fol_list[0], 12), self.dec_stride_interleave, msgs_prose),
            ("WORD_BOUSTRO_BLOCK_SEAM", lambda m: self.enc_boustro_block(m, fol_list[0], 13), self.dec_boustro_block, msgs_prose),
            ("LATIN_CATALOG_LIST_SEAM", lambda m: self.enc_catalog_list(m, fol_list[0], 14), self.dec_catalog_list, msgs_cat),
            ("LATIN_PROSE_SEAM (calib)", lambda m: self.enc_prose(m, fol_list[0], 15), self.dec_prose, msgs_prose),
            ("HALF_STRIDE_CALIB (calib)", lambda m: self.enc_half_stride_calib(m, fol_list[0], 16), self.dec_half_stride_calib, msgs_prose),
        ):
            ok, tot = harness.verify_round_trip(enc_fn, dec_fn, msgs)
            assert ok == tot, f"RT failed for {name}: {ok}/{tot}"
            samp_lines = enc_fn(msgs[0])
            for ln in samp_lines:
                for tok in ln:
                    pr, m, en = canon_pme_split(tok, "CANON_A")
                    assert pr + m + en == unpack_bench_state(tok), f"Boundary leak on {tok}"
            print(f"  {name:<30}: {ok}/{tot} EXACT RT | 0% CANON_A leak | sample={samp_lines[0][:5]}")

    def generate_corpora(
        self,
    ) -> tuple[
        dict[str, dict[str, list[list[list[str]]]]],
        dict[str, list[list[list[str]]]],
        dict[str, list[list[list[str]]]],
        dict[str, dict[str, float]],
    ]:
        sec_streams = {
            "BALNEO": self.lat_by_tr["balneis"] + self.lat_by_tr["trotula"],
            "HERBAL_B": self.lat_by_tr["egerton"][:42000],
            "PHARMA_COSMO": self.lat_by_tr["egerton"][25000:45000],
            "STARS": self.lat_by_tr["egerton"][42000:] + self.lat_by_tr["trotula"],
            "OTHER": self.lat_by_tr["trotula"] + self.lat_by_tr["egerton"],
        }
        sec_content_streams = {
            sec: [w for w in ws if w not in LATIN_STOPWORDS and len(w) >= 3]
            for sec, ws in sec_streams.items()
        }

        # Build aligned raw Latin prose corpus & raw Latin stem corpus in exact Currier B shapes
        raw_lat_words_corp: dict[str, list[list[list[str]]]] = {}
        raw_lat_stems_corp: dict[str, list[list[list[str]]]] = {}
        cat_bag_lat_corp: dict[str, list[list[list[str]]]] = {}
        cat_alpha_lat_corp: dict[str, list[list[list[str]]]] = {}

        sec_pos = {k: 0 for k in sec_streams}
        sec_cpos = {k: 0 for k in sec_content_streams}
        rng_cat = random.Random(SEED + 9901)

        for fol in sorted(self.b_by_fol):
            sec = self.meta_b[fol]["section"]
            sw = sec_streams[sec]
            nw = len(sw)
            cw = sec_content_streams[sec]
            ncw = len(cw)

            f_lw = []
            f_ls = []
            f_cb = []
            f_ca = []
            for p in self.b_by_fol[fol]:
                lengths = [len(ln) for ln in p]
                p_need = sum(lengths)

                pos = sec_pos[sec]
                chunk: list[str] = []
                while len(chunk) < p_need:
                    take = min(p_need - len(chunk), nw - pos)
                    chunk.extend(sw[pos : pos + take])
                    pos = (pos + take) % nw
                sec_pos[sec] = pos
                f_lw.append(self._refold(chunk, lengths))
                f_ls.append(self._refold([split_latin_stem_suf(w)[0] for w in chunk], lengths))

                cpos = sec_cpos[sec]
                cchunk: list[str] = []
                while len(cchunk) < p_need:
                    take = min(p_need - len(cchunk), ncw - cpos)
                    cchunk.extend(cw[cpos : cpos + take])
                    cpos = (cpos + take) % ncw
                sec_cpos[sec] = cpos
                cbag = list(cchunk)
                rng_cat.shuffle(cbag)
                calpha = sorted(cchunk)
                f_cb.append(self._refold(cbag, lengths))
                f_ca.append(self._refold(calpha, lengths))

            raw_lat_words_corp[fol] = f_lw
            raw_lat_stems_corp[fol] = f_ls
            cat_bag_lat_corp[fol] = f_cb
            cat_alpha_lat_corp[fol] = f_ca

        modes = (
            "WORD_COL_GRID_SEAM",
            "WORD_STRIDE_INTERLEAVE_SEAM",
            "WORD_BOUSTRO_BLOCK_SEAM",
            "LATIN_CATALOG_LIST_SEAM",
            "LATIN_CATALOG_ALPHA_CHECK",
            "LATIN_PROSE_SEAM",
            "HALF_STRIDE_CALIB",
        )
        corps: dict[str, dict[str, list[list[list[str]]]]] = {}
        stats: dict[str, dict[str, float]] = {}

        for m_idx, mode in enumerate(modes):
            corp: dict[str, list[list[list[str]]]] = {}
            seed_c = 1000 * (m_idx + 1)
            for fol in sorted(self.b_by_fol):
                f_ps = []
                if mode == "LATIN_CATALOG_LIST_SEAM":
                    src_ps = cat_bag_lat_corp[fol]
                elif mode == "LATIN_CATALOG_ALPHA_CHECK":
                    src_ps = cat_alpha_lat_corp[fol]
                else:
                    src_ps = raw_lat_words_corp[fol]

                for p_lines in src_ps:
                    if mode == "WORD_COL_GRID_SEAM":
                        f_ps.append(self.enc_col_grid(p_lines, fol, seed_c))
                    elif mode == "WORD_STRIDE_INTERLEAVE_SEAM":
                        f_ps.append(self.enc_stride_interleave(p_lines, fol, seed_c))
                    elif mode == "WORD_BOUSTRO_BLOCK_SEAM":
                        f_ps.append(self.enc_boustro_block(p_lines, fol, seed_c))
                    elif mode in ("LATIN_CATALOG_LIST_SEAM", "LATIN_CATALOG_ALPHA_CHECK"):
                        f_ps.append(self.enc_catalog_list(p_lines, fol, seed_c))
                    elif mode == "HALF_STRIDE_CALIB":
                        f_ps.append(self.enc_half_stride_calib(p_lines, fol, seed_c))
                    else:
                        f_ps.append(self.enc_prose(p_lines, fol, seed_c))
                    seed_c += 1
                corp[fol] = f_ps
            corps[mode] = corp
            all_ws = [w for ps in corp.values() for p in ps for ln in p for w in ln]
            all_ms = {canon_pme_split(w, "CANON_A")[1] for w in all_ws}
            stats[mode] = {
                "tokens": len(all_ws),
                "vocab_types": len(set(all_ws)),
                "M_types": len(all_ms),
            }
        return corps, raw_lat_words_corp, raw_lat_stems_corp, stats


# ======================================================================================
# INFORMATION-THEORETIC & PART 1 FORENSIC UTILITIES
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


def cond_mi_bits(triples: list[tuple]) -> float:
    """Compute I(X; Y | Z) in bits from list of (x, y, z) triples."""
    n = len(triples)
    if n < 2:
        return 0.0
    by_z: dict = collections.defaultdict(list)
    for x, y, z in triples:
        by_z[z].append((x, y))
    return sum((len(ps) / n) * mi_bits(ps) for ps in by_z.values())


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


def eval_part1_coremi_decomposition(
    by_fol: dict[str, list[list[list[str]]]],
    label: str,
    is_raw_latin: bool = False,
    n_shuf: int = 6,
    n_chain: int = 4,
) -> dict[str, float]:
    """
    Forensic decomposition of plug-in `coreMI1` (both `top-60+_R` and `full` core vocab):
      - `raw`: observed within-line plug-in I(M_{t-1}; M_t)
      - `null_line`: within-line shuffled M (exact Miller-Madow + line-topic bias)
      - `null_fol`: within-folio shuffled M (W7 baseline)
      - `chain_raw` / `chain_net_line`: 8-state surface-seam Markov chain (`CHAIN_WORDS`)
      - `cMI_given_E`: direct I(M_{t-1}; M_t | E_{t-1}) vs within-line shuffle
    """
    rng = random.Random(SEED + 101 + (hash(label) & 0xFFFF))
    all_raw = {w for ps in by_fol.values() for p in ps for ln in p for w in ln}
    w2c = {w: (w if is_raw_latin else core_canon(w)) for w in all_raw}
    w2st = {w: ("oth" if is_raw_latin else seam_state_8(w)) for w in all_raw}

    core_c: collections.Counter[str] = collections.Counter()
    for ps in by_fol.values():
        for p in ps:
            for ln in p:
                for w in ln:
                    core_c[w2c[w]] += 1
    top60 = {c for c, _ in core_c.most_common(60)}
    w2b = {w: (w2c[w] if w2c[w] in top60 else "_R") for w in all_raw}

    def measure_corp(corp, use_bin: bool) -> tuple[float, float, int, int, int]:
        mapper = w2b if use_bin else w2c
        pairs = []
        triples = []
        xs_s, ys_s = set(), set()
        for ps in corp.values():
            for p in ps:
                for ln in p:
                    ms = [mapper[w] for w in ln]
                    sts = [w2st[w] for w in ln]
                    for i in range(len(ms) - 1):
                        a, b = ms[i], ms[i + 1]
                        pairs.append((a, b))
                        triples.append((a, b, sts[i]))
                        xs_s.add(a)
                        ys_s.add(b)
        return 1000.0 * mi_bits(pairs), 1000.0 * cond_mi_bits(triples), len(pairs), len(xs_s), len(ys_s)

    def shuf_line_corp(corp):
        out = {}
        for fol, ps in corp.items():
            nps = []
            for p in ps:
                nlns = []
                for ln in p:
                    cp = list(ln)
                    rng.shuffle(cp)
                    nlns.append(cp)
                nps.append(nlns)
            out[fol] = nps
        return out

    def shuf_fol_corp(corp):
        out = {}
        for fol, ps in corp.items():
            fw = [w for p in ps for ln in p for w in ln]
            rng.shuffle(fw)
            idx = 0
            nps = []
            for p in ps:
                nlns = []
                for ln in p:
                    nlns.append(fw[idx : idx + len(ln)])
                    idx += len(ln)
                nps.append(nlns)
            out[fol] = nps
        return out

    shuf_lns_list = [shuf_line_corp(by_fol) for _ in range(n_shuf)]
    shuf_fols_list = [shuf_fol_corp(by_fol) for _ in range(n_shuf)]
    chains_list = (
        [generate_chain_words_baseline(by_fol, SEED + 7000 + k + (hash(label) & 0xFF)) for k in range(n_chain)]
        if not is_raw_latin
        else []
    )
    chains_shuf_list = [shuf_line_corp(ch) for ch in chains_list]

    res_out: dict[str, float] = {}
    for tag, use_bin in (("TOP60", True), ("FULL", False)):
        raw_mi, raw_cmi, n_p, kx, ky = measure_corp(by_fol, use_bin)
        mm_mb = 1000.0 * ((kx - 1) * (ky - 1)) / (2.0 * max(1, n_p) * math.log(2.0))

        ln_mis, ln_cmis, fl_mis = [], [], []
        for sl, sf in zip(shuf_lns_list, shuf_fols_list):
            a, b, _, _, _ = measure_corp(sl, use_bin)
            ln_mis.append(a)
            ln_cmis.append(b)
            c, _, _, _, _ = measure_corp(sf, use_bin)
            fl_mis.append(c)

        null_line = statistics.fmean(ln_mis)
        null_fol = statistics.fmean(fl_mis)
        cmi_null_line = statistics.fmean(ln_cmis)

        net_line = raw_mi - null_line
        net_fol = raw_mi - null_fol
        cmi_net = raw_cmi - cmi_null_line

        if not is_raw_latin:
            ch_raws, ch_ln_nulls = [], []
            for ch, ch_sh in zip(chains_list, chains_shuf_list):
                cm, _, _, _, _ = measure_corp(ch, use_bin)
                cm_sh, _, _, _, _ = measure_corp(ch_sh, use_bin)
                ch_raws.append(cm)
                ch_ln_nulls.append(cm_sh)
            ch_raw = statistics.fmean(ch_raws)
            ch_net_line = ch_raw - statistics.fmean(ch_ln_nulls)
            above_seam = raw_mi - ch_raw
            net_above_seam = net_line - ch_net_line
        else:
            ch_raw = ch_net_line = above_seam = net_above_seam = float("nan")

        if tag == "TOP60":
            res_out.update({
                "raw": raw_mi, "null_line": null_line, "null_fol": null_fol,
                "net_line": net_line, "net_fol": net_fol, "chain_raw": ch_raw,
                "chain_net_line": ch_net_line, "above_seam": above_seam,
                "net_above_seam": net_above_seam, "cmi_net": cmi_net,
            })
        ch_str = (
            f"chain={ch_raw:5.1f}(net {ch_net_line:+5.1f}) raw-ch={above_seam:+5.1f} net-ch={net_above_seam:+5.1f}"
            if not is_raw_latin
            else "chain=n/a"
        )
        print(
            f"  {label:<26} [{tag:<5}] | raw={raw_mi:6.1f} | shufLn={null_line:6.1f}(net={net_line:+6.1f}) "
            f"shufFol={null_fol:6.1f}(net={net_fol:+6.1f}) MM={mm_mb:6.1f} | {ch_str} | cMI|E_net={cmi_net:+5.1f}"
        )
    return res_out


def mi_bits_int(xs: list[int], ys: list[int], k: int = 61) -> float:
    n = len(xs)
    if n < 2:
        return 0.0
    xa = np.fromiter(xs, dtype=np.int64, count=n)
    ya = np.fromiter(ys, dtype=np.int64, count=n)
    mat = np.bincount(xa * k + ya, minlength=k * k).reshape(k, k).astype(np.float64)
    rx = mat.sum(axis=1, keepdims=True)
    cy = mat.sum(axis=0, keepdims=True)
    nz = mat > 0.0
    denom = rx @ cy
    return float(np.sum((mat[nz] / n) * np.log2((mat[nz] * n) / denom[nz])))


def eval_odd_even_dirichlet_and_kn(
    fol_pairs: list[tuple[str, list[tuple[str, str]]]],
    fol_seam_triples: list[tuple[str, list[tuple[str, str, str]]]] | None = None,
) -> dict[str, float]:
    """
    Evaluate blind `ODD -> EVEN` core cross-entropy gain (`H_uni - H_model`, in millibits) from
    folio-grouped pairs `(prev, next)`:
      - `dH_w7`: fixed W7 absolute discounting (`D=0.75`, un-tuned)
      - `dH_kn_opt`: `(D, lam)` Kneser-Ney interpolation tuned strictly via 5-fold CV on `ODD`
      - `dH_dir_opt`: Dirichlet backoff `(c + beta*p_uni)/(tot + beta)` tuned strictly on `ODD` CV
      - Optional above-seam gain (`dH_seam_on_M`, `dH_M_above_seam`) from `(prev_m, prev_e, next_m)`
    """
    tr_fols = [ps for idx, (_, ps) in enumerate(fol_pairs) if idx % 2 == 1]
    te_fols = [ps for idx, (_, ps) in enumerate(fol_pairs) if idx % 2 == 0]

    def build_pair_arrays(tr_lists, ev_lists):
        uni: collections.Counter[str] = collections.Counter()
        bg: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
        bg_tot: collections.Counter[str] = collections.Counter()
        for ps in tr_lists:
            for a, b in ps:
                uni[b] += 1
                bg[a][b] += 1
                bg_tot[a] += 1
        ev_flat = [pair for ps in ev_lists for pair in ps]
        n_ev = len(ev_flat)
        if n_ev == 0:
            z = np.zeros(1, dtype=np.float64)
            return z, z, z, np.ones(1, dtype=np.float64)
        n_tr = float(sum(uni.values()))
        v_tr = max(1, len(uni))
        te_vocab = {b for _, b in ev_flat}
        n_oov = max(1, len(te_vocab - set(uni.keys())))
        denom = n_tr + v_tr
        p_unk = (v_tr / denom) / n_oov

        c_arr = np.empty(n_ev, dtype=np.float64)
        bt_arr = np.empty(n_ev, dtype=np.float64)
        nu_arr = np.empty(n_ev, dtype=np.float64)
        pu_arr = np.empty(n_ev, dtype=np.float64)
        for i, (a, b) in enumerate(ev_flat):
            cu = uni.get(b, 0)
            pu_arr[i] = (cu / denom) if cu > 0 else p_unk
            bt = bg_tot.get(a, 0)
            bt_arr[i] = bt
            if bt > 0:
                ba = bg[a]
                c_arr[i] = ba.get(b, 0)
                nu_arr[i] = len(ba)
            else:
                c_arr[i] = 0.0
                nu_arr[i] = 0.0
        return c_arr, bt_arr, nu_arr, pu_arr

    n_folds = min(5, max(2, len(tr_fols)))
    folds = [[tr_fols[i] for i in range(len(tr_fols)) if i % n_folds == f] for f in range(n_folds)]
    fold_tr = [[tr_fols[i] for i in range(len(tr_fols)) if i % n_folds != f] for f in range(n_folds)]

    cv_c, cv_bt, cv_nu, cv_pu = [], [], [], []
    for f in range(n_folds):
        c_a, bt_a, nu_a, pu_a = build_pair_arrays(fold_tr[f], folds[f])
        cv_c.append(c_a)
        cv_bt.append(bt_a)
        cv_nu.append(nu_a)
        cv_pu.append(pu_a)
    all_c = np.concatenate(cv_c)
    all_bt = np.concatenate(cv_bt)
    all_nu = np.concatenate(cv_nu)
    all_pu = np.concatenate(cv_pu)
    has_bt = all_bt > 0.0
    safe_bt = np.where(has_bt, all_bt, 1.0)

    betas = (1.0, 2.0, 5.0, 10.0, 25.0, 60.0, 150.0, 400.0, 1200.0, 5000.0, 1e9)
    best_beta = 1e9
    best_dir_ll = float("inf")
    for beta in betas:
        if beta >= 1e8:
            pb = all_pu
        else:
            pb = np.where(has_bt, (all_c + beta * all_pu) / (all_bt + beta), all_pu)
        h = -float(np.mean(np.log2(pb)))
        if h < best_dir_ll:
            best_dir_ll = h
            best_beta = beta

    kn_grid = [(d, l) for d in (0.35, 0.65, 0.85) for l in (0.0, 0.25, 0.5, 0.75, 0.9, 1.0)]
    best_kn = (0.75, 1.0)
    best_kn_ll = float("inf")
    for disc, lam_u in kn_grid:
        if lam_u >= 1.0:
            pb = all_pu
        else:
            p_kn = np.where(has_bt, (np.maximum(0.0, all_c - disc) + disc * all_nu * all_pu) / safe_bt, all_pu)
            pb = (1.0 - lam_u) * p_kn + lam_u * all_pu
        h = -float(np.mean(np.log2(pb)))
        if h < best_kn_ll:
            best_kn_ll = h
            best_kn = (disc, lam_u)

    te_c, te_bt, te_nu, te_pu = build_pair_arrays(tr_fols, te_fols)
    te_has = te_bt > 0.0
    te_safe = np.where(te_has, te_bt, 1.0)

    h_uni = -float(np.mean(np.log2(te_pu)))
    p_w7 = np.where(te_has, (np.maximum(0.0, te_c - 0.75) + 0.75 * te_nu * te_pu) / te_safe, te_pu)
    h_w7 = -float(np.mean(np.log2(p_w7)))

    if best_kn[1] >= 1.0:
        h_kn_opt = h_uni
    else:
        d_k, l_k = best_kn
        p_kn = np.where(te_has, (np.maximum(0.0, te_c - d_k) + d_k * te_nu * te_pu) / te_safe, te_pu)
        h_kn_opt = -float(np.mean(np.log2((1.0 - l_k) * p_kn + l_k * te_pu)))

    if best_beta >= 1e8:
        h_dir_opt = h_uni
    else:
        p_dir = np.where(te_has, (te_c + best_beta * te_pu) / (te_bt + best_beta), te_pu)
        h_dir_opt = -float(np.mean(np.log2(p_dir)))

    out = {
        "h_uni": h_uni,
        "dH_w7": 1000.0 * (h_uni - h_w7),
        "dH_kn_opt": 1000.0 * (h_uni - h_kn_opt),
        "dH_dir_opt": 1000.0 * (h_uni - h_dir_opt),
        "best_beta": best_beta,
        "best_kn_d": best_kn[0],
        "best_kn_lam": best_kn[1],
    }

    if fol_seam_triples is not None:
        tr_t = [ts for idx, (_, ts) in enumerate(fol_seam_triples) if idx % 2 == 1]
        te_t = [ts for idx, (_, ts) in enumerate(fol_seam_triples) if idx % 2 == 0]

        def build_t_arrays(tr_lists, ev_lists):
            uni = collections.Counter()
            se_c = collections.defaultdict(collections.Counter)
            se_t = collections.Counter()
            jt_c = collections.defaultdict(collections.Counter)
            jt_t = collections.Counter()
            for ts in tr_lists:
                for m1, e1, m2 in ts:
                    uni[m2] += 1
                    se_c[e1][m2] += 1
                    se_t[e1] += 1
                    jt_c[(m1, e1)][m2] += 1
                    jt_t[(m1, e1)] += 1
            ev_flat = [x for ts in ev_lists for x in ts]
            n_ev = len(ev_flat)
            n_tr = float(sum(uni.values()))
            v_tr = max(1, len(uni))
            te_v = {m2 for _, _, m2 in ev_flat}
            n_oov = max(1, len(te_v - set(uni.keys())))
            denom = n_tr + v_tr
            p_unk = (v_tr / denom) / n_oov

            pu_a = np.empty(n_ev, dtype=np.float64)
            cs_a = np.empty(n_ev, dtype=np.float64)
            st_a = np.empty(n_ev, dtype=np.float64)
            cj_a = np.empty(n_ev, dtype=np.float64)
            jt_a = np.empty(n_ev, dtype=np.float64)
            for i, (m1, e1, m2) in enumerate(ev_flat):
                cu = uni.get(m2, 0)
                pu_a[i] = (cu / denom) if cu > 0 else p_unk
                st = se_t.get(e1, 0)
                st_a[i] = st
                cs_a[i] = se_c[e1].get(m2, 0) if st > 0 else 0.0
                jt = jt_t.get((m1, e1), 0)
                jt_a[i] = jt
                cj_a[i] = jt_c[(m1, e1)].get(m2, 0) if jt > 0 else 0.0
            return pu_a, cs_a, st_a, cj_a, jt_a

        t_folds = [[tr_t[i] for i in range(len(tr_t)) if i % n_folds == f] for f in range(n_folds)]
        t_f_tr = [[tr_t[i] for i in range(len(tr_t)) if i % n_folds != f] for f in range(n_folds)]
        t_pu, t_cs, t_st, t_cj, t_jt = [], [], [], [], []
        for f in range(n_folds):
            a, b, c, d, e = build_t_arrays(t_f_tr[f], t_folds[f])
            t_pu.append(a)
            t_cs.append(b)
            t_st.append(c)
            t_cj.append(d)
            t_jt.append(e)
        pu_cv = np.concatenate(t_pu)
        cs_cv = np.concatenate(t_cs)
        st_cv = np.concatenate(t_st)
        cj_cv = np.concatenate(t_cj)
        jt_cv = np.concatenate(t_jt)
        hs_cv = st_cv > 0.0
        hj_cv = jt_cv > 0.0

        best_bs = 1e9
        best_s_ll = float("inf")
        for bs in betas:
            ps = pu_cv if bs >= 1e8 else np.where(hs_cv, (cs_cv + bs * pu_cv) / (st_cv + bs), pu_cv)
            h = -float(np.mean(np.log2(ps)))
            if h < best_s_ll:
                best_s_ll = h
                best_bs = bs

        ps_best = pu_cv if best_bs >= 1e8 else np.where(hs_cv, (cs_cv + best_bs * pu_cv) / (st_cv + best_bs), pu_cv)
        best_bj = 1e9
        best_j_ll = float("inf")
        for bj in betas:
            pj = ps_best if bj >= 1e8 else np.where(hj_cv, (cj_cv + bj * ps_best) / (jt_cv + bj), ps_best)
            h = -float(np.mean(np.log2(pj)))
            if h < best_j_ll:
                best_j_ll = h
                best_bj = bj

        pu_te, cs_te, st_te, cj_te, jt_te = build_t_arrays(tr_t, te_t)
        ps_te = pu_te if best_bs >= 1e8 else np.where(st_te > 0.0, (cs_te + best_bs * pu_te) / (st_te + best_bs), pu_te)
        pj_te = ps_te if best_bj >= 1e8 else np.where(jt_te > 0.0, (cj_te + best_bj * ps_te) / (jt_te + best_bj), ps_te)
        hu = -float(np.mean(np.log2(pu_te)))
        hs = -float(np.mean(np.log2(ps_te)))
        hj = -float(np.mean(np.log2(pj_te)))
        out["dH_seam_on_M"] = 1000.0 * (hu - hs)
        out["dH_M_above_seam"] = 1000.0 * (hs - hj)
        out["best_bs"] = best_bs
        out["best_bj"] = best_bj
    return out


def eval_part1_odd_even_audit(
    by_fol: dict[str, list[list[list[str]]]],
    label: str,
    is_raw_latin: bool = False,
) -> dict[str, float]:
    all_raw = {w for ps in by_fol.values() for p in ps for ln in p for w in ln}
    w2c = {w: (w if is_raw_latin else core_canon(w)) for w in all_raw}
    w2st = {w: ("oth" if is_raw_latin else seam_state_8(w)) for w in all_raw}

    core_c: collections.Counter[str] = collections.Counter()
    for ps in by_fol.values():
        for p in ps:
            for ln in p:
                for w in ln:
                    core_c[w2c[w]] += 1
    top60 = {c for c, _ in core_c.most_common(60)}
    w2b = {w: (w2c[w] if w2c[w] in top60 else "_R") for w in all_raw}

    out_full: dict[str, float] = {}
    for tag, mapper in (("FULL", w2c), ("TOP60", w2b)):
        fol_pairs = []
        fol_triples = []
        for fol in sorted(by_fol):
            ps_l = []
            ts_l = []
            for p in by_fol[fol]:
                for ln in p:
                    for i in range(len(ln) - 1):
                        m1, m2 = mapper[ln[i]], mapper[ln[i + 1]]
                        ps_l.append((m1, m2))
                        ts_l.append((m1, w2st[ln[i]], m2))
            fol_pairs.append((fol, ps_l))
            fol_triples.append((fol, ts_l))
        r = eval_odd_even_dirichlet_and_kn(fol_pairs, None if is_raw_latin else fol_triples)
        if tag == "FULL":
            out_full = r
        sm_str = (
            f"| dH(M|E)={r['dH_seam_on_M']:+5.1f}mb dH(M|M,E-E)={r['dH_M_above_seam']:+5.1f}mb"
            if not is_raw_latin
            else ""
        )
        print(
            f"  {label:<26} [{tag:<5}] | W7_dH={r['dH_w7']:+6.1f}mb | KN_opt={r['dH_kn_opt']:+6.1f}mb(d={r['best_kn_d']:.2f},l={r['best_kn_lam']:.2f}) "
            f"| Dir_opt={r['dH_dir_opt']:+6.1f}mb(b={r['best_beta']:.0f}) {sm_str}"
        )
    return out_full


# ======================================================================================
# PART 1.2: 2D VERTICAL COLUMNAR & MULTI-LAG WORD-TRANSPOSITION SCAN
# ======================================================================================

SCAN_GEOMS = (
    "LAG_1", "LAG_2", "LAG_3", "LAG_4", "LAG_5", "LAG_6",
    "LAG_7", "LAG_8", "LAG_10", "LAG_12",
    "VERT_LEFT", "VERT_RIGHT", "VERT_FRAC",
    "HALF_STRIDE", "BOUSTRO_LAG1", "BOUSTRO_BLK3",
)


def extract_geom_pairs_from_para(para_cores: list[list[str]], geom: str) -> list[tuple[str, str]]:
    if geom.startswith("LAG_"):
        k = int(geom.split("_")[1])
        flat = [c for ln in para_cores for c in ln]
        return [(flat[i], flat[i + k]) for i in range(len(flat) - k)]
    if geom == "VERT_LEFT":
        out = []
        for r in range(len(para_cores) - 1):
            a, b = para_cores[r], para_cores[r + 1]
            for c in range(min(len(a), len(b))):
                out.append((a[c], b[c]))
        return out
    if geom == "VERT_RIGHT":
        out = []
        for r in range(len(para_cores) - 1):
            a, b = para_cores[r], para_cores[r + 1]
            for c in range(min(len(a), len(b))):
                out.append((a[-1 - c], b[-1 - c]))
        return out
    if geom == "VERT_FRAC":
        out = []
        for r in range(len(para_cores) - 1):
            a, b = para_cores[r], para_cores[r + 1]
            la, lb = len(a), len(b)
            if la == 0 or lb == 0:
                continue
            for c in range(la):
                c2 = round(c * (lb - 1) / (la - 1)) if la > 1 else 0
                out.append((a[c], b[c2]))
        return out
    if geom == "HALF_STRIDE":
        flat = [c for ln in para_cores for c in ln]
        n = len(flat)
        h = (n + 1) // 2
        if h < 1 or n < 4:
            return []
        return [(flat[i], flat[i + h]) for i in range(n - h)]
    if geom == "BOUSTRO_LAG1":
        b_lns = [list(reversed(ln)) if (r % 2 == 1) else ln for r, ln in enumerate(para_cores)]
        flat = [c for ln in b_lns for c in ln]
        return [(flat[i], flat[i + 1]) for i in range(len(flat) - 1)]
    if geom == "BOUSTRO_BLK3":
        b_lns = [list(reversed(ln)) if (r % 2 == 1) else ln for r, ln in enumerate(para_cores)]
        flat = [c for ln in b_lns for c in ln]
        unblk: list[str] = []
        for i in range(0, len(flat), 3):
            unblk.extend(reversed(flat[i : i + 3]))
        return [(unblk[i], unblk[i + 1]) for i in range(len(unblk) - 1)]
    raise ValueError(f"Unknown geom: {geom}")


def eval_2d_and_multilag_scan(
    by_fol: dict[str, list[list[list[str]]]],
    label: str,
    body_only: bool = True,
    n_shuf: int = 12,
    geoms: tuple[str, ...] = SCAN_GEOMS,
) -> dict[str, dict[str, float]]:
    rng = random.Random(SEED + 5555 + (hash(label) & 0xFFFF) + (1 if body_only else 0))
    all_raw = {w for ps in by_fol.values() for p in ps for ln in p for w in ln}
    w2c = {w: core_canon(w) for w in all_raw}
    core_c: collections.Counter[str] = collections.Counter()
    for ps in by_fol.values():
        for p in ps:
            for ln in p:
                for w in ln:
                    core_c[w2c[w]] += 1
    top60_list = [c for c, _ in core_c.most_common(60)]
    c2id = {c: idx for idx, c in enumerate(top60_list)}
    k_states = len(top60_list) + 1
    w2id = {w: c2id.get(w2c[w], k_states - 1) for w in all_raw}

    fol_list = sorted(by_fol)
    fol_paras_full: list[tuple[str, list[list[list[str]]]]] = []
    fol_paras_bin: list[tuple[str, list[list[list[int]]]]] = []
    for fol in fol_list:
        pf, pb = [], []
        for p in by_fol[fol]:
            sub = p[1:] if (body_only and len(p) > 1) else p
            if not sub:
                continue
            pf.append([[w2c[w] for w in ln] for ln in sub])
            pb.append([[w2id[w] for w in ln] for ln in sub])
        fol_paras_full.append((fol, pf))
        fol_paras_bin.append((fol, pb))

    shuf_bins = []
    for _ in range(n_shuf):
        sb = []
        for _, ps in fol_paras_bin:
            nps = []
            for p in ps:
                flat = [c for ln in p for c in ln]
                rng.shuffle(flat)
                idx = 0
                nlns = []
                for ln in p:
                    nlns.append(flat[idx : idx + len(ln)])
                    idx += len(ln)
                nps.append(nlns)
            sb.append(nps)
        shuf_bins.append(sb)

    scope = "BODY" if body_only else "ALL "
    print(f"\n  [2D + MULTI-LAG SCAN: {label} ({scope})]")
    out: dict[str, dict[str, float]] = {}
    for geom in geoms:
        ox, oy = [], []
        for _, ps in fol_paras_bin:
            for p in ps:
                for a, b in extract_geom_pairs_from_para(p, geom):
                    ox.append(a)
                    oy.append(b)
        obs_mi = 1000.0 * mi_bits_int(ox, oy, k_states)

        null_mis = []
        for sb in shuf_bins:
            nx, ny = [], []
            for ps in sb:
                for p in ps:
                    for a, b in extract_geom_pairs_from_para(p, geom):
                        nx.append(a)
                        ny.append(b)
            null_mis.append(1000.0 * mi_bits_int(nx, ny, k_states))
        mu_n = statistics.fmean(null_mis)
        sd_n = statistics.stdev(null_mis) if len(null_mis) > 1 else 1e-9
        net_mi = obs_mi - mu_n
        p_hi = sum(1 for x in null_mis if x >= obs_mi)
        z_mi = net_mi / max(1e-9, sd_n)

        fol_full_pairs = []
        for fol, ps in fol_paras_full:
            fp = []
            for p in ps:
                fp.extend(extract_geom_pairs_from_para(p, geom))
            fol_full_pairs.append((fol, fp))
        ce = eval_odd_even_dirichlet_and_kn(fol_full_pairs, None)
        out[geom] = {
            "n_pairs": float(len(ox)),
            "mi_raw": obs_mi,
            "mi_net": net_mi,
            "mi_z": z_mi,
            "mi_p": float(p_hi),
            "dh_dir_opt": ce["dH_dir_opt"],
            "dh_kn_opt": ce["dH_kn_opt"],
            "dh_w7": ce["dH_w7"],
            "best_beta": ce["best_beta"],
        }
        print(
            f"    {geom:<13} | n={len(ox):5d} | coreMI_net={net_mi:+6.1f}mb (raw {obs_mi:5.1f}, z={z_mi:+5.1f}, p={p_hi:2d}/{n_shuf}) "
            f"| ODD->EVEN Dir_opt={ce['dH_dir_opt']:+6.1f}mb (b={ce['best_beta']:4.0f}) KN_opt={ce['dH_kn_opt']:+6.1f}mb"
        )
    return out


# ======================================================================================
# PART 2 EVALUATORS (VERBATIM FROM W7: 13 WALLS, LAG>=3, S1..S6, SPLIT PPMI-SVD, ODD->EVEN)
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
        f"  {label:<28} | H(E)={h_e:.2f}b | I(M;E)={im_e:6.1f}mb | I(P;M)={ip_m:5.1f}mb | I(P;E|M)={ip_e_given_m:5.1f}mb"
    )
    return {"h_e": h_e, "im_e": im_e, "ip_m": ip_m, "ip_e_given_m": ip_e_given_m}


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
        f"  {label:<28} | h2={h2:.2f}b | TTR={ttr1k:.3f} Hap={100*hapax:4.1f}% H={H_w:5.2f} inMI={in_mi:4.0f} | "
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
    for _ in range(10):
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
        f"  {label:<28} | coreMI1_fol={ex1_fol:+5.1f}mb (netLn={ex1_ln:+5.1f}, raw={obs1:5.1f}) | "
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
            f"  {label:<28} {bn:<7} | V0={pb0:.3f}x | V4={pb4:.3f}x({o4[bi]:4d}/{mu4:5.1f}, z={(o4[bi]-mu4)/max(1e-9,sd4):+4.1f}, "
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
            f"  {label:<28} [{side:<5}] | top1={obs['top1_all']:.3f}(ch {ch_top1:.3f}, d={d_top1:+.3f}) "
            f"diffM={obs['top1_diffM']:.3f}(d={d_dm:+.3f}) diffPE={obs['top1_diffPE']:.3f}(d={d_dpe:+.3f})"
        )
        obs.update({"d_top1": d_top1, "d_diffM": d_dm, "d_diffPE": d_dpe})
        out[side] = obs
    return out


def eval_stress_b_odd_even_full(
    by_fol: dict[str, list[list[list[str]]]],
    label: str,
    precomputed_opt: dict[str, float] | None = None,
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

    if precomputed_opt is not None:
        opt = precomputed_opt
    else:
        fol_pairs = []
        fol_triples = []
        for f in fols:
            pl, tl = [], []
            for p in by_fol[f]:
                for ln in p:
                    for i in range(len(ln) - 1):
                        pl.append((w2c[ln[i]], w2c[ln[i + 1]]))
                        tl.append((w2c[ln[i]], seam_state_8(ln[i]), w2c[ln[i + 1]]))
            fol_pairs.append((f, pl))
            fol_triples.append((f, tl))
        opt = eval_odd_even_dirichlet_and_kn(fol_pairs, fol_triples)

    dh_bg_uni = 1000.0 * (w_res["h_uni"] - w_res["h_bg"])
    dh_seam = 1000.0 * (w_res["h_uni"] - w_res["h_seam"])
    dh_core_w7 = 1000.0 * (c_res["h_uni"] - c_res["h_bg"])
    print(
        f"  {label:<28} | OOV={w_res['oov_pct']:4.1f}% | dH_w7(bg={dh_bg_uni:+6.1f}, sm={dh_seam:+5.1f}, core={dh_core_w7:+6.1f}) "
        f"| core_opt(Dir={opt['dH_dir_opt']:+5.1f}, KN={opt['dH_kn_opt']:+5.1f}, M|E={opt['dH_seam_on_M']:+5.1f}, M|M,E-E={opt['dH_M_above_seam']:+5.1f})"
    )
    return {
        "oov_pct": w_res["oov_pct"],
        "dh_bg_uni": dh_bg_uni,
        "dh_seam": dh_seam,
        "dh_core_w7": dh_core_w7,
        "dh_core_dir_opt": opt["dH_dir_opt"],
        "dh_core_kn_opt": opt["dH_kn_opt"],
        "dh_seam_on_M": opt["dH_seam_on_M"],
        "dh_M_above_seam": opt["dH_M_above_seam"],
    }


def main() -> None:
    t0 = time.time()
    print("=== ASTROLAB LAB W8: coreMI1 vs ODD->EVEN DECOMPOSITION, 2D/MULTI-LAG SCAN & TRANSPOSITION/CATALOG ENCODERS ===")
    run_canonical_unit_tests()

    b_zl, meta_zl = load_b_paras_and_meta("zl")
    b_it, meta_it = load_b_paras_and_meta("it")
    lat_by_tr = load_authentic_latin_by_treatise()
    lat_all = lat_by_tr["egerton"] + lat_by_tr["trotula"] + lat_by_tr["balneis"]
    print(f"Loaded B_ZL={len(b_zl)} fols, B_IT={len(b_it)} fols, authentic 15th-c Latin={len(lat_all)} words")

    clean_m_pool = build_clean_canon_m_pool(b_zl, 9200)
    lab = W8TranspositionCatalogLab(b_zl, meta_zl, lat_by_tr, clean_m_pool)
    lab.verify_rt(n_msg=200)

    syn_models, raw_lat_w, raw_lat_s, syn_stats = lab.generate_corpora()
    primary_modes = (
        "WORD_COL_GRID_SEAM",
        "WORD_STRIDE_INTERLEAVE_SEAM",
        "WORD_BOUSTRO_BLOCK_SEAM",
        "LATIN_CATALOG_LIST_SEAM",
    )
    for m, st in syn_stats.items():
        print(f"  Generated {m:<30}: {st}")

    # ==================================================================================
    # PART 1.1: FORENSIC DECOMPOSITION OF coreMI1 vs ODD->EVEN core_dH
    # ==================================================================================
    print("\n=== PART 1.1A: FORENSIC DECOMPOSITION OF PLUG-IN coreMI1 (SHUF_LINE vs SHUF_FOL vs CHAIN_WORDS vs cMI|E) ===")
    eval_part1_coremi_decomposition(b_zl, "REAL_CURRIER_B_ZL", is_raw_latin=False)
    eval_part1_coremi_decomposition(b_it, "REAL_CURRIER_B_IT", is_raw_latin=False)
    eval_part1_coremi_decomposition(raw_lat_w, "AUTH_LATIN_RAW_WORDS", is_raw_latin=True)
    eval_part1_coremi_decomposition(raw_lat_s, "AUTH_LATIN_RAW_STEMS", is_raw_latin=True)
    eval_part1_coremi_decomposition(syn_models["LATIN_PROSE_SEAM"], "LATIN_PROSE_SEAM", is_raw_latin=False)
    for mode in primary_modes:
        eval_part1_coremi_decomposition(syn_models[mode], mode, is_raw_latin=False)
    eval_part1_coremi_decomposition(syn_models["LATIN_CATALOG_ALPHA_CHECK"], "LATIN_CATALOG_ALPHA_CHECK", is_raw_latin=False)

    print("\n=== PART 1.1B: BLIND ODD -> EVEN CORE CROSS-ENTROPY AUDIT (W7 D=0.75 vs OPTIMAL KN / DIRICHLET & ABOVE-SEAM) ===")
    opt_cache: dict[str, dict[str, float]] = {}
    opt_cache["REAL_CURRIER_B_ZL"] = eval_part1_odd_even_audit(b_zl, "REAL_CURRIER_B_ZL", is_raw_latin=False)
    opt_cache["REAL_CURRIER_B_IT"] = eval_part1_odd_even_audit(b_it, "REAL_CURRIER_B_IT", is_raw_latin=False)
    eval_part1_odd_even_audit(generate_chain_words_baseline(b_zl, SEED + 909), "CHAIN_WORDS_ZL", is_raw_latin=False)
    eval_part1_odd_even_audit(raw_lat_w, "AUTH_LATIN_RAW_WORDS", is_raw_latin=True)
    eval_part1_odd_even_audit(raw_lat_s, "AUTH_LATIN_RAW_STEMS", is_raw_latin=True)
    eval_part1_odd_even_audit(syn_models["LATIN_PROSE_SEAM"], "LATIN_PROSE_SEAM", is_raw_latin=False)
    for mode in primary_modes:
        opt_cache[mode] = eval_part1_odd_even_audit(syn_models[mode], mode, is_raw_latin=False)
    opt_cache["LATIN_CATALOG_ALPHA_CHECK"] = eval_part1_odd_even_audit(
        syn_models["LATIN_CATALOG_ALPHA_CHECK"], "LATIN_CATALOG_ALPHA_CHECK", is_raw_latin=False
    )

    # ==================================================================================
    # PART 1.2: 2D VERTICAL COLUMNAR & MULTI-LAG WORD-TRANSPOSITION SCAN
    # ==================================================================================
    print("\n=== PART 1.2A: REAL CURRIER B (ZL & IT) 2D COLUMNAR & MULTI-LAG SCAN (BODY_ONLY & ALL) ===")
    eval_2d_and_multilag_scan(b_zl, "REAL_CURRIER_B_ZL", body_only=True, n_shuf=10)
    eval_2d_and_multilag_scan(b_zl, "REAL_CURRIER_B_ZL", body_only=False, n_shuf=10)
    eval_2d_and_multilag_scan(b_it, "REAL_CURRIER_B_IT", body_only=True, n_shuf=10)
    eval_2d_and_multilag_scan(b_it, "REAL_CURRIER_B_IT", body_only=False, n_shuf=10)

    print("\n=== PART 1.2B: CALIBRATION ON 200/200 RT PLANTED WORD-TRANSPOSITION & CATALOG LATIN (ALL) ===")
    calib_geoms = ("LAG_1", "LAG_2", "LAG_3", "LAG_5", "VERT_LEFT", "VERT_RIGHT", "VERT_FRAC", "HALF_STRIDE", "BOUSTRO_LAG1", "BOUSTRO_BLK3")
    for cname in (
        "LATIN_PROSE_SEAM",
        "WORD_COL_GRID_SEAM",
        "WORD_STRIDE_INTERLEAVE_SEAM",
        "HALF_STRIDE_CALIB",
        "WORD_BOUSTRO_BLOCK_SEAM",
        "LATIN_CATALOG_LIST_SEAM",
    ):
        eval_2d_and_multilag_scan(syn_models[cname], cname, body_only=False, n_shuf=10, geoms=calib_geoms)

    # ==================================================================================
    # PART 2: FULL W6+W7 VISE ON ALL 4 TRANSPOSITION & CATALOG-LIST ENCODERS
    # ==================================================================================
    print("\n=== PART 2.1: PER-CORE P <-> E | M COUPLING & ENDING ENTROPY ===")
    eval_pem_coupling(b_zl, "REAL_CURRIER_B_ZL")
    eval_pem_coupling(b_it, "REAL_CURRIER_B_IT")
    for mode in primary_modes:
        eval_pem_coupling(syn_models[mode], mode)

    print("\n=== PART 2.2: 9-WALL ENVELOPE + E->P SEAM (REAL B vs 4 W8 MODELS) ===")
    eval_9_walls(b_zl, "REAL_CURRIER_B_ZL", n_perm=15)
    eval_9_walls(b_it, "REAL_CURRIER_B_IT", n_perm=15)
    for mode in primary_modes:
        eval_9_walls(syn_models[mode], mode, n_perm=15)

    print("\n=== PART 2.3: CRYPTANALYTIC DISTINGUISHABILITY (coreMI1/2, K3, STEP4) ===")
    eval_cryptanalytic_distinguishability(b_zl, "REAL_CURRIER_B_ZL")
    eval_cryptanalytic_distinguishability(b_it, "REAL_CURRIER_B_IT")
    for mode in primary_modes:
        eval_cryptanalytic_distinguishability(syn_models[mode], mode)

    print("\n=== PART 2.4: CANONICAL (CANON_A) BODY_ONLY LAG>=3 V0 -> V4 & 4-WAY PROFILE ===")
    for rname, corp in (("REAL_CURRIER_B_ZL", b_zl), ("REAL_CURRIER_B_IT", b_it)):
        pm, vm, ks = build_pme_and_keep_sets(corp)
        eval_canon_v0_v4_lag3(corp, pm, vm, ks, rname, n_perm=25)
    for mode in primary_modes:
        corp = syn_models[mode]
        pm, vm, ks = build_pme_and_keep_sets(corp)
        eval_canon_v0_v4_lag3(corp, pm, vm, ks, mode, n_perm=25)

    print("\n=== PART 2.5: CANONICAL (CANON_A) 6-LEVEL SPATIAL SCALE LADDER (S1..S6, BODY_ONLY) ===")
    for rname, corp, meta in (("REAL_CURRIER_B_ZL", b_zl, meta_zl), ("REAL_CURRIER_B_IT", b_it, meta_it)):
        pm, vm, ks = build_pme_and_keep_sets(corp)
        print_spatial_ladder(f"{rname} CANON_A", compute_spatial_scale_ladder(corp, meta, pm, vm, ks, True))
    for mode in primary_modes:
        corp = syn_models[mode]
        pm, vm, ks = build_pme_and_keep_sets(corp)
        print_spatial_ladder(f"{mode} CANON_A", compute_spatial_scale_ladder(corp, meta_zl, pm, vm, ks, True))

    print("\n=== PART 2.6: SPLIT PPMI-SVD (BOTH / LEFT / RIGHT, RANK 16 vs 5x CHAIN_WORDS) ===")
    eval_stress_a_split_ppmi_svd(b_zl, "REAL_CURRIER_B_ZL", n_chain=5)
    eval_stress_a_split_ppmi_svd(b_it, "REAL_CURRIER_B_IT", n_chain=5)
    for mode in primary_modes:
        eval_stress_a_split_ppmi_svd(syn_models[mode], mode, n_chain=5)

    print("\n=== PART 2.7: BLIND ODD -> EVEN SUMMARY (W7 D=0.75 + OPTIMAL BACKOFF + ABOVE-SEAM) ===")
    eval_stress_b_odd_even_full(b_zl, "REAL_CURRIER_B_ZL", opt_cache["REAL_CURRIER_B_ZL"])
    eval_stress_b_odd_even_full(b_it, "REAL_CURRIER_B_IT", opt_cache["REAL_CURRIER_B_IT"])
    for mode in primary_modes:
        eval_stress_b_odd_even_full(syn_models[mode], mode, opt_cache[mode])
    eval_stress_b_odd_even_full(
        syn_models["LATIN_CATALOG_ALPHA_CHECK"], "LATIN_CATALOG_ALPHA_CHECK", opt_cache["LATIN_CATALOG_ALPHA_CHECK"]
    )

    print(f"\nDone in {time.time() - t0:.1f}s.")


if __name__ == "__main__":
    main()
