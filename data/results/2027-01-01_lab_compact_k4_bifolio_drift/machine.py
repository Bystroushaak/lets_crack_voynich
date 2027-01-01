#!/usr/bin/env python3
"""
W6 zero-SAT constructive test inside the W5 bracket on authentic 15th-century Latin
(`Egerton 747`, `Trotula`, `De Balneis`) vs Currier B (`ZL`, `IT`, `CANON_A` `sh`-intact):

Four strictly reversible (`200/200` EXACT RT, ZERO SAT) compact `K=4` smooth-bifolio-drifting
Latin wheels with empirical Currier B per-core `P <-> E | M` template coupling and `E_{t-1} -> P_t`
seam gating:
  1. `COMPACT_SYL_K4_BIFDRIFT`: compact Latin CV/CVC/CCV syllable abugida (`74` onset x wb items)
     x `K=4` smooth AR(1) bifolio-drifting quarter-copies + per-core `P <-> E | M` templates.
  2. `COMPACT_2CONS_K4_BIFDRIFT`: W5's 2-consonant cross-boundary abugida (`0.51` Latin words/tok,
     `sp1/sp2` packed inside per-`(c1,c2)` ending banks so `P` is free for seam + `P <-> E | M`)
     x `K=4` smooth AR(1) bifolio-drifting quarter-copies.
  3. `COMPACT_MORPHEME_K4_BIFDRIFT`: reversible Latin prefix / compact-root / inflectional-suffix
     morpheme encoder (`~1.4-1.6` tok/Latin word) x `K=4` smooth AR(1) bifolio-drifting copies +
     per-core `P <-> E | M` templates.
  4. `FREQ_WEIGHTED_K4_BIFDRIFT_PEM`: 15th-century frequency-proportional homophonic wheel
     (top 250 stems `K=4`, ranks 250..999 `K=2`, rare stems `K=1`) with smooth AR(1) bifolio drift
     + strict per-core `P <-> E | M` template coupling + seam `P`.

Full evaluation suite:
  - All 13 Currier B walls (`h2, TTR1k, Hapax, H(W), inMI, R3, XFol, PB_ex, PB_bd, IB, EP,
    coreMI1, coreMI2, K3, STEP4`) plus `I(M;E)` and `I(P;E|M)` coupling diagnostics.
  - Canonical `CANON_A` `LAG>=3` `V0 -> V4` profile (`EX/DP/DE/DPE`, 30x within-folio null).
  - 6-level spatial scale ladder (`S1..S6`).
  - Stress Test A: `PPMI-SVD` (rank 16) top-200 homophone context clustering vs matched `CHAIN_WORDS`
    seam-preserving Markov baseline + ground-truth same-plaintext homophone recall (`Recall@1/@3`).
  - Stress Test B: Held-out `ODD -> EVEN` bigram cross-entropy (`H_uni`, `H_seam`, `H_bg`,
    `dH_bg_over_seam`, and `dH_core_bg` on canonical cores `M`).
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

import numpy as np

LAB = Path(__file__).resolve().parents[3]
if str(LAB) not in sys.path:
    sys.path.insert(0, str(LAB))

import harness
import probes

SEED = 20270101 + 66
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
    mids = ("e", "o", "ee", "eo", "k", "t", "ch", "sh", "ke", "te", "ko", "to")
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
    if len(pool) < need_n:
        for h in heads:
            for m1 in mids[:10]:
                for m2 in mids[:10]:
                    for m3 in mids[:10]:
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

    assert len(pool) >= need_n, f"Built {len(pool)} < {need_n}"
    step = max(1, len(pool) // 200)
    for m in pool[::step]:
        assert is_clean_m(m), f"Boundary leak on core {m}"
    return pool


def split_latin_syllables_abugida(
    word: str,
    top_rhymes: frozenset[str],
    onsets: frozenset[str],
) -> list[tuple[str, str]]:
    out: list[tuple[str, str]] = []
    i = 0
    n = len(word)
    while i < n:
        onset = ""
        if i + 2 < n and word[i : i + 2] in onsets and word[i + 2] in LATIN_VOWELS:
            onset = word[i : i + 2]
            i += 2
        elif word[i] in LATIN_CONS_SET:
            onset = word[i]
            i += 1
        rhyme = ""
        if i < n and word[i] in LATIN_VOWELS:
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


def stream_to_cv_units(spaced_text: str) -> list[tuple[str, str, int]]:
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


def latin_stem_split(word: str) -> tuple[str, str]:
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


LATIN_PREFIXES = (
    "contra", "circum", "super", "inter", "trans", "prae",
    "con", "com", "pro", "per", "sub", "dis",
    "in", "im", "ex", "de", "re", "ad", "ab", "ob",
)

LATIN_MORPH_SUFFIXES = (
    "antur", "entur", "untur", "issim", "orum", "arum", "ibus",
    "atur", "etur", "itur", "tion", "ment", "abil", "ibil",
    "ium", "tur", "tis", "mus", "ant", "ent", "unt", "ate", "ete", "ite", "are", "ere", "ire",
    "is", "us", "um", "am", "em", "ae", "os", "as", "es", "at", "et", "it", "er", "or",
    "a", "e", "i", "o", "u",
)


def split_latin_morphemes(
    word: str,
    keep_roots: frozenset[str],
    top_rhymes: frozenset[str],
    onsets: frozenset[str],
) -> list[tuple[str, str, int]]:
    """
    Reversibly split a Latin word into compact `(base, tail, cont_flag)` morpheme/syllable
    tokens where `"".join(b + t for b, t, _ in toks) == word` and `cont_flag == 0` closes
    the word:
      - optional Latin prefix -> `(pref, "", 1)`
      - top-250 frequent Latin root + inflectional suffix -> `(root, suf, 0)`
      - rarer/OOV root -> compact CV/CVC syllables `(onset, rhyme, cont)` + optional suffix token
    """
    out: list[tuple[str, str, int]] = []
    rem = word
    for pref in LATIN_PREFIXES:
        if rem.startswith(pref) and len(rem) - len(pref) >= 3:
            out.append(("P:" + pref, "", 1))
            rem = rem[len(pref) :]
            break
    suf = ""
    if len(rem) > 3:
        for s in LATIN_MORPH_SUFFIXES:
            if rem.endswith(s) and len(rem) - len(s) >= 2:
                suf = s
                rem = rem[: -len(s)]
                break
    if rem in keep_roots:
        out.append(("R:" + rem, suf, 0))
        return out
    # Spell rarer root reversibly via compact CV/CVC syllables (+ separate inflectional suffix if present)
    syls = split_latin_syllables_abugida(rem, top_rhymes, onsets)
    ns = len(syls)
    for idx, (o, r) in enumerate(syls):
        is_last_syl = idx == ns - 1
        cont = 0 if (is_last_syl and suf == "") else 1
        out.append(("S:" + o, r, cont))
    if suf != "":
        out.append(("F:", suf, 0))
    return out


class EmpiricalPEMTemplates:
    """
    Empirical Currier B per-core `P <-> E | M` template bank learned purely from Currier B (`ZL`).
    Each template `t` stores:
      - `e_order`: all 22 canonical endings ordered by `P_B(E | M=t)` (with global `P_B(E)` tie-break),
      - `p_given_te[en]`: empirical distribution `P_B(P | M=t, E=en)` over `P_POOL_A`,
      - `p_given_st[st]`: empirical seam distribution `P_B(P | seam_state_8(w_{t-1}))`.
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

        self.seam_prob: dict[str, dict[str, float]] = {}
        for st, cnt in self.p_by_st.items():
            tot = sum(cnt.values())
            self.seam_prob[st] = {
                pr: (cnt.get(pr, 0) + 0.5 * self.p_glob_prob[pr]) / (tot + 0.5) for pr in P_POOL_A
            }
        self.seam_prob.setdefault("START", dict(self.p_glob_prob))

        # Collect empirical B core templates with >= 10 tokens (or top 220 real cores)
        top_ms = [m for m, c in m_tot.most_common(220) if sum(m_e[m].values()) >= 5]
        self.templates: list[dict] = []
        rng = random.Random(SEED + 777)
        for idx, m in enumerate(top_ms):
            ec = m_e[m]
            # Order 22 endings by core-specific preference (with small deterministic jitter among zeros)
            e_scored = sorted(
                CANON_ENDS_STR,
                key=lambda en: (
                    ec.get(en, 0) / max(1, sum(ec.values())),
                    0.05 * (self.e_global[en] / max(1, e_glob_tot)) + 1e-4 * rng.random(),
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
                    "weight": float(m_tot[m]),
                    "e_order": tuple(e_scored),
                    "p_given_e": p_given_e,
                }
            )

        # Precompute combined `(st, tpl_idx, en)` cumulative sampling tables for fast generation
        self._p_cdf_cache: dict[tuple[str, int, str], list[float]] = {}

    def assign_template_idx(self, core_rank: int) -> int:
        # Cycle smoothly over real B templates so frequent cores cover the full B template mixture
        return core_rank % len(self.templates)

    def e_order_for(self, tpl_idx: int) -> tuple[str, ...]:
        return self.templates[tpl_idx]["e_order"]

    def pick_p(self, st: str, tpl_idx: int, en: str, rng: random.Random) -> str:
        key = (st, tpl_idx, en)
        cdf = self._p_cdf_cache.get(key)
        if cdf is None:
            sp = self.seam_prob.get(st, self.seam_prob["START"])
            pe = self.templates[tpl_idx]["p_given_e"][en]
            # Seam x per-core P<->E|M template likelihood ratio (dividing by P_glob avoids double counting)
            ws = [
                max(1e-6, (sp[pr] ** 1.15) * ((pe[pr] / max(1e-4, self.p_glob_prob[pr])) ** 0.95))
                for pr in P_POOL_A
            ]
            tot = sum(ws)
            cdf = []
            acc = 0.0
            for w in ws:
                acc += w / tot
                cdf.append(acc)
            cdf[-1] = 1.0
            self._p_cdf_cache[key] = cdf
        r = rng.random()
        for pr, c in zip(P_POOL_A, cdf):
            if r <= c:
                return pr
        return P_POOL_A[-1]


class SmoothBifolioDrift:
    """
    Smooth AR(1) Gaussian bifolio + leaf + folio quarter-copy probability drift across Currier B's
    36 codex bifolios (17 R2 bands x 4 quarters, zero hard reset cliffs).
    """

    def __init__(
        self,
        b_by_fol: dict[str, list[list[list[str]]]],
        meta_b: dict[str, dict[str, str]],
        phi: float = 0.86,
        beta: float = 1.55,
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
        bif_logits: dict[str, list[list[float]]] = {}
        cur = [[rng.gauss(0.0, 1.0) for _ in range(4)] for _ in range(17)]
        for bf in bifolios_ordered:
            cur = [
                [phi * cur[g][q] + innov * rng.gauss(0.0, 1.0) for q in range(4)]
                for g in range(17)
            ]
            bif_logits[bf] = [list(row) for row in cur]

        self.fol_probs_k4: dict[str, list[list[float]]] = {}
        self.fol_probs_k2: dict[str, list[list[float]]] = {}
        leaf_eps: dict[str, list[list[float]]] = {}
        for fol in sorted(b_by_fol):
            bf = meta_b[fol]["bifolio"]
            lf = meta_b[fol]["leaf"]
            if lf not in leaf_eps:
                leaf_eps[lf] = [[rng.gauss(0.0, 0.35) for _ in range(4)] for _ in range(17)]
            base_l = bif_logits[bf]
            lf_l = leaf_eps[lf]
            p4_17 = []
            p2_17 = []
            for g in range(17):
                zs = [beta * (base_l[g][q] + lf_l[g][q] + rng.gauss(0.0, 0.25)) for q in range(4)]
                mz = max(zs)
                ex = [math.exp(z - mz) for z in zs]
                s = sum(ex)
                p4 = [v / s for v in ex]
                p4_17.append(p4)
                p2_17.append([p4[0] + p4[1], p4[2] + p4[3]])
            self.fol_probs_k4[fol] = p4_17
            self.fol_probs_k2[fol] = p2_17
        self.default_fol = sorted(b_by_fol)[0]

    def sample_q(self, fol: str | None, band: int, k: int, rng: random.Random) -> int:
        if k <= 1:
            return 0
        fk = fol if (fol in self.fol_probs_k4) else self.default_fol
        ps = self.fol_probs_k4[fk][band] if k == 4 else self.fol_probs_k2[fk][band]
        r = rng.random()
        acc = 0.0
        for qi, pv in enumerate(ps):
            acc += pv
            if r <= acc:
                return qi
        return len(ps) - 1


class W6CompactWheelLab:
    """
    Four strictly reversible (`200/200` EXACT RT, ZERO SAT) compact `K=4` smooth-bifolio-drifting
    15th-century Latin encoders with empirical Currier B `P <-> E | M` template coupling.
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
        self.clean_m_pool = clean_m_pool
        self.pem = EmpiricalPEMTemplates(b_by_fol)
        self.drift = SmoothBifolioDrift(b_by_fol, meta_b)

        self._init_m1_compact_syl_k4()
        self._init_m2_compact_2cons_k4()
        self._init_m3_compact_morpheme_k4()
        self._init_m4_freq_weighted_k4()

    # ------------------------------------------------------------------
    # MODEL 1: COMPACT_SYL_K4_BIFDRIFT
    # ------------------------------------------------------------------
    def _init_m1_compact_syl_k4(self) -> None:
        cc_clusters = (
            "qu", "pr", "tr", "cr", "br", "fr", "gr", "dr", "pl", "cl", "fl", "bl", "gl",
            "st", "sp", "sc", "ch", "ph", "th",
        )
        self.m1_onsets = frozenset(("",) + LATIN_CONS + cc_clusters)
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
        all_rhymes = sorted(self.m1_top_rhymes | {""})
        assert len(all_rhymes) == 22

        ow_c: collections.Counter[tuple[str, int]] = collections.Counter()
        ow_rh: dict[tuple[str, int], collections.Counter[str]] = collections.defaultdict(collections.Counter)
        for w in self.all_lat_words:
            syls = split_latin_syllables_abugida(w, self.m1_top_rhymes, self.m1_onsets)
            ns = len(syls)
            for idx, (o, r) in enumerate(syls):
                wb = 1 if idx == ns - 1 else 0
                ow_c[(o, wb)] += 1
                ow_rh[(o, wb)][r] += 1

        ow_list = [ow for ow, _ in ow_c.most_common()]
        for o in sorted(self.m1_onsets):
            for wb in (0, 1):
                if (o, wb) not in ow_c:
                    ow_list.append((o, wb))

        self.m1_ow2ms: dict[tuple[str, int], list[str]] = {}
        self.m1_m2ow: dict[str, tuple[str, int]] = {}
        self.m1_m2tpl: dict[str, int] = {}
        self.m1_m_rh2e: dict[tuple[str, str], str] = {}
        self.m1_m_e2rh: dict[tuple[str, str], str] = {}
        self.m1_ow2band: dict[tuple[str, int], int] = {}

        m_idx = 0
        for oi, ow in enumerate(ow_list):
            self.m1_ow2band[ow] = oi % 17
            rh_ranked = [r for r, _ in ow_rh[ow].most_common()]
            for r in all_rhymes:
                if r not in rh_ranked:
                    rh_ranked.append(r)
            ms = []
            for q in range(4):
                m_core = self.clean_m_pool[m_idx]
                tpl = self.pem.assign_template_idx(m_idx)
                m_idx += 1
                ms.append(m_core)
                self.m1_m2ow[m_core] = ow
                self.m1_m2tpl[m_core] = tpl
                e_ord = self.pem.e_order_for(tpl)
                for r_val, en in zip(rh_ranked, e_ord):
                    self.m1_m_rh2e[(m_core, r_val)] = en
                    self.m1_m_e2rh[(m_core, en)] = r_val
            self.m1_ow2ms[ow] = ms
        self.m1_n_cores = m_idx

    def enc_m1(self, words: list[str], fol: str | None = None, seed_off: int = 0) -> list[str]:
        rng = random.Random(SEED + 1000 + seed_off)
        out: list[str] = []
        st = "START"
        for w in words:
            syls = split_latin_syllables_abugida(w, self.m1_top_rhymes, self.m1_onsets)
            ns = len(syls)
            for idx, (o, r) in enumerate(syls):
                wb = 1 if idx == ns - 1 else 0
                ow = (o, wb)
                q = self.drift.sample_q(fol, self.m1_ow2band[ow], 4, rng)
                m = self.m1_ow2ms[ow][q]
                en = self.m1_m_rh2e[(m, r)]
                pr = self.pem.pick_p(st, self.m1_m2tpl[m], en, rng)
                tok = pr + m + en
                out.append(tok)
                st = seam_state_8(tok)
        return out

    def dec_m1(self, toks: list[str]) -> list[str]:
        words: list[str] = []
        cur: list[str] = []
        for tok in toks:
            _, m, en = canon_pme_split(tok, "CANON_A")
            o, wb = self.m1_m2ow[m]
            r = self.m1_m_e2rh[(m, en)]
            cur.append(o)
            cur.append(r)
            if wb == 1:
                words.append("".join(cur))
                cur = []
        if cur:
            words.append("".join(cur))
        return words

    def pt_key_m1(self, tok: str) -> str:
        _, m, en = canon_pme_split(tok, "CANON_A")
        o, wb = self.m1_m2ow[m]
        r = self.m1_m_e2rh[(m, en)]
        return f"{o}|{r}|{wb}"

    # ------------------------------------------------------------------
    # MODEL 2: COMPACT_2CONS_K4_BIFDRIFT
    # ------------------------------------------------------------------
    def _init_m2_compact_2cons_k4(self) -> None:
        all_units = stream_to_cv_units(" ".join(self.all_lat_words))
        cc_vsp: dict[tuple[str, str], collections.Counter[tuple[str, str, int, int]]] = collections.defaultdict(
            collections.Counter
        )
        cc_tot: collections.Counter[tuple[str, str]] = collections.Counter()
        for i in range(len(all_units) - 1):
            c1, v1, s1 = all_units[i]
            c2, v2, s2 = all_units[i + 1]
            cc_tot[(c1, c2)] += 1
            cc_vsp[(c1, c2)][(v1, v2, s1, s2)] += 1
            # Also allow `s2=0` at end of any passage
            if s2 == 1:
                cc_vsp[(c1, c2)][(v1, v2, s1, 0)] += 0
        # Also cover EOF tail if any
        for c1 in ("",) + LATIN_CONS:
            for v1 in ("", "a", "e", "i", "o", "u"):
                cc_vsp[(c1, "<EOF>")][(v1, "", 0, 0)] += 0
                cc_tot[(c1, "<EOF>")] += 0

        self.m2_ccb2ms: dict[tuple[str, str, int], list[str]] = {}
        self.m2_m2ccb: dict[str, tuple[str, str, int]] = {}
        self.m2_m2tpl: dict[str, int] = {}
        self.m2_ccvsp2be: dict[tuple[str, str, str, str, int, int], tuple[int, int]] = {}
        self.m2_m_slot2vsp: dict[tuple[str, str], tuple[str, str, int, int]] = {}
        self.m2_m_vsp2e: dict[tuple[str, tuple[str, str, int, int]], str] = {}
        self.m2_ccb2band: dict[tuple[str, str, int], int] = {}

        # Rank `(c1, c2, bank)` items by total token frequency across the corpus
        bank_items: list[tuple[int, tuple[str, str, int], list[tuple[str, str, int, int]]]] = []
        for cc_pair, cnt_dict in cc_vsp.items():
            ordered_vsps = [k for k, _ in cnt_dict.most_common()]
            for b in range(0, len(ordered_vsps), 22):
                eb = b // 22
                chunk = ordered_vsps[b : b + 22]
                c_sum = sum(cnt_dict[x] for x in chunk)
                bank_items.append((c_sum, (cc_pair[0], cc_pair[1], eb), chunk))
        bank_items.sort(key=lambda x: x[0], reverse=True)

        m_idx = 0
        for bi, (_csum, ccb, chunk) in enumerate(bank_items):
            self.m2_ccb2band[ccb] = bi % 17
            ms = []
            for q in range(4):
                m_core = self.clean_m_pool[m_idx]
                tpl = self.pem.assign_template_idx(m_idx)
                m_idx += 1
                ms.append(m_core)
                self.m2_m2ccb[m_core] = ccb
                self.m2_m2tpl[m_core] = tpl
                e_ord = self.pem.e_order_for(tpl)
                for ei, vsp in enumerate(chunk):
                    en = e_ord[ei]
                    self.m2_m_vsp2e[(m_core, vsp)] = en
                    self.m2_m_slot2vsp[(m_core, en)] = vsp
            self.m2_ccb2ms[ccb] = ms
            for ei, vsp in enumerate(chunk):
                self.m2_ccvsp2be[(ccb[0], ccb[1], vsp[0], vsp[1], vsp[2], vsp[3])] = (ccb[2], ei)
        self.m2_n_cores = m_idx

    def enc_m2(self, spaced_text: str, fol: str | None = None, seed_off: int = 0) -> list[str]:
        rng = random.Random(SEED + 2000 + seed_off)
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
            eb, _ = self.m2_ccvsp2be[(c1, c2, v1, v2, sp1, sp2)]
            ccb = (c1, c2, eb)
            q = self.drift.sample_q(fol, self.m2_ccb2band[ccb], 4, rng)
            m = self.m2_ccb2ms[ccb][q]
            en = self.m2_m_vsp2e[(m, (v1, v2, sp1, sp2))]
            pr = self.pem.pick_p(st, self.m2_m2tpl[m], en, rng)
            tok = pr + m + en
            out.append(tok)
            st = seam_state_8(tok)
        return out

    def dec_m2(self, toks: list[str]) -> str:
        units: list[tuple[str, str, int]] = []
        for tok in toks:
            _, m, en = canon_pme_split(tok, "CANON_A")
            c1, c2, _eb = self.m2_m2ccb[m]
            v1, v2, sp1, sp2 = self.m2_m_slot2vsp[(m, en)]
            units.append((c1, v1, sp1))
            if c2 != "<EOF>":
                units.append((c2, v2, sp2))
        return cv_units_to_stream(units)

    def pt_key_m2(self, tok: str) -> str:
        _, m, en = canon_pme_split(tok, "CANON_A")
        c1, c2, _ = self.m2_m2ccb[m]
        v1, v2, sp1, sp2 = self.m2_m_slot2vsp[(m, en)]
        return f"{c1}{v1}:{sp1}|{c2}{v2}:{sp2}"

    # ------------------------------------------------------------------
    # MODEL 3: COMPACT_MORPHEME_K4_BIFDRIFT
    # ------------------------------------------------------------------
    def _init_m3_compact_morpheme_k4(self) -> None:
        # First pass: identify top-250 frequent Latin roots after prefix/suffix stripping
        root_c: collections.Counter[str] = collections.Counter()
        for w in self.all_lat_words:
            rem = w
            for pref in LATIN_PREFIXES:
                if rem.startswith(pref) and len(rem) - len(pref) >= 3:
                    rem = rem[len(pref) :]
                    break
            if len(rem) > 3:
                for s in LATIN_MORPH_SUFFIXES:
                    if rem.endswith(s) and len(rem) - len(s) >= 2:
                        rem = rem[: -len(s)]
                        break
            root_c[rem] += 1
        self.m3_keep_roots = frozenset(r for r, _ in root_c.most_common(250))

        # Second pass: collect `(tagged_base, cont)` -> Counter(tail)
        bc_suf: dict[tuple[str, int], collections.Counter[str]] = collections.defaultdict(collections.Counter)
        for w in self.all_lat_words:
            for base, suf, cont in split_latin_morphemes(w, self.m3_keep_roots, self.m1_top_rhymes, self.m1_onsets):
                bc_suf[(base, cont)][suf] += 1

        bank_items: list[tuple[int, tuple[str, int, int], list[str]]] = []
        for (base, cont), sdict in bc_suf.items():
            s_ord = [s for s, _ in sdict.most_common()]
            for b in range(0, len(s_ord), 22):
                eb = b // 22
                chunk = s_ord[b : b + 22]
                bank_items.append((sum(sdict[s] for s in chunk), (base, cont, eb), chunk))
        bank_items.sort(key=lambda x: x[0], reverse=True)

        self.m3_bcb2ms: dict[tuple[str, int, int], list[str]] = {}
        self.m3_m2bcb: dict[str, tuple[str, int, int]] = {}
        self.m3_m2tpl: dict[str, int] = {}
        self.m3_bcs2eb: dict[tuple[str, int, str], int] = {}
        self.m3_m_s2e: dict[tuple[str, str], str] = {}
        self.m3_m_e2s: dict[tuple[str, str], str] = {}
        self.m3_bcb2band: dict[tuple[str, int, int], int] = {}

        m_idx = 0
        for bi, (_csum, bcb, chunk) in enumerate(bank_items):
            self.m3_bcb2band[bcb] = bi % 17
            ms = []
            for q in range(4):
                m_core = self.clean_m_pool[m_idx]
                tpl = self.pem.assign_template_idx(m_idx)
                m_idx += 1
                ms.append(m_core)
                self.m3_m2bcb[m_core] = bcb
                self.m3_m2tpl[m_core] = tpl
                e_ord = self.pem.e_order_for(tpl)
                for ei, suf in enumerate(chunk):
                    en = e_ord[ei]
                    self.m3_m_s2e[(m_core, suf)] = en
                    self.m3_m_e2s[(m_core, en)] = suf
            self.m3_bcb2ms[bcb] = ms
            for suf in chunk:
                self.m3_bcs2eb[(bcb[0], bcb[1], suf)] = bcb[2]
        self.m3_n_cores = m_idx

    def enc_m3(self, words: list[str], fol: str | None = None, seed_off: int = 0) -> list[str]:
        rng = random.Random(SEED + 3000 + seed_off)
        out: list[str] = []
        st = "START"
        for w in words:
            for base, suf, cont in split_latin_morphemes(w, self.m3_keep_roots, self.m1_top_rhymes, self.m1_onsets):
                eb = self.m3_bcs2eb[(base, cont, suf)]
                bcb = (base, cont, eb)
                q = self.drift.sample_q(fol, self.m3_bcb2band[bcb], 4, rng)
                m = self.m3_bcb2ms[bcb][q]
                en = self.m3_m_s2e[(m, suf)]
                pr = self.pem.pick_p(st, self.m3_m2tpl[m], en, rng)
                tok = pr + m + en
                out.append(tok)
                st = seam_state_8(tok)
        return out

    def dec_m3(self, toks: list[str]) -> list[str]:
        words: list[str] = []
        cur: list[str] = []
        for tok in toks:
            _, m, en = canon_pme_split(tok, "CANON_A")
            base, cont, _eb = self.m3_m2bcb[m]
            suf = self.m3_m_e2s[(m, en)]
            cur.append(base[2:])
            cur.append(suf)
            if cont == 0:
                words.append("".join(cur))
                cur = []
        if cur:
            words.append("".join(cur))
        return words

    def pt_key_m3(self, tok: str) -> str:
        _, m, en = canon_pme_split(tok, "CANON_A")
        base, cont, _ = self.m3_m2bcb[m]
        suf = self.m3_m_e2s[(m, en)]
        return f"{base}+{suf}|{cont}"

    # ------------------------------------------------------------------
    # MODEL 4: FREQ_WEIGHTED_K4_BIFDRIFT_PEM
    # ------------------------------------------------------------------
    def _init_m4_freq_weighted_k4(self) -> None:
        stem_infl: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
        stem_c: collections.Counter[str] = collections.Counter()
        for w in self.all_lat_words:
            st, inf = latin_stem_split(w)
            stem_c[st] += 1
            stem_infl[st][inf] += 1

        self.m4_st2ms: dict[tuple[str, int], list[str]] = {}
        self.m4_m2st: dict[str, tuple[str, int]] = {}
        self.m4_m2tpl: dict[str, int] = {}
        self.m4_si2eb: dict[tuple[str, str], int] = {}
        self.m4_m_i2e: dict[tuple[str, str], str] = {}
        self.m4_m_e2i: dict[tuple[str, str], str] = {}
        self.m4_st2band: dict[str, int] = {}
        self.m4_st2k: dict[str, int] = {}

        m_idx = 0
        for si, (st, _cnt) in enumerate(stem_c.most_common()):
            k_copies = 4 if si < 250 else (2 if si < 1000 else 1)
            self.m4_st2k[st] = k_copies
            self.m4_st2band[st] = si % 17
            infs = [inf for inf, _ in stem_infl[st].most_common()]
            for b in range(0, len(infs), 22):
                eb = b // 22
                chunk = infs[b : b + 22]
                ms = []
                for _q in range(k_copies):
                    m_core = self.clean_m_pool[m_idx]
                    tpl = self.pem.assign_template_idx(m_idx)
                    m_idx += 1
                    ms.append(m_core)
                    self.m4_m2st[m_core] = (st, eb)
                    self.m4_m2tpl[m_core] = tpl
                    e_ord = self.pem.e_order_for(tpl)
                    for ei, inf in enumerate(chunk):
                        en = e_ord[ei]
                        self.m4_m_i2e[(m_core, inf)] = en
                        self.m4_m_e2i[(m_core, en)] = inf
                self.m4_st2ms[(st, eb)] = ms
                for inf in chunk:
                    self.m4_si2eb[(st, inf)] = eb
        self.m4_n_cores = m_idx

    def enc_m4(self, words: list[str], fol: str | None = None, seed_off: int = 0) -> list[str]:
        rng = random.Random(SEED + 4000 + seed_off)
        out: list[str] = []
        st_seam = "START"
        for w in words:
            stem, inf = latin_stem_split(w)
            eb = self.m4_si2eb[(stem, inf)]
            k = self.m4_st2k[stem]
            q = self.drift.sample_q(fol, self.m4_st2band[stem], k, rng)
            m = self.m4_st2ms[(stem, eb)][q]
            en = self.m4_m_i2e[(m, inf)]
            pr = self.pem.pick_p(st_seam, self.m4_m2tpl[m], en, rng)
            tok = pr + m + en
            out.append(tok)
            st_seam = seam_state_8(tok)
        return out

    def dec_m4(self, toks: list[str]) -> list[str]:
        words: list[str] = []
        for tok in toks:
            _, m, en = canon_pme_split(tok, "CANON_A")
            stem, _eb = self.m4_m2st[m]
            inf = self.m4_m_e2i[(m, en)]
            words.append(stem + inf)
        return words

    def pt_key_m4(self, tok: str) -> str:
        _, m, en = canon_pme_split(tok, "CANON_A")
        stem, _ = self.m4_m2st[m]
        inf = self.m4_m_e2i[(m, en)]
        return stem + inf

    def verify_rt(self, n_msg: int = 200) -> None:
        print("\n=== PART 1: ROUND-TRIP VERIFICATION (200/200 AUTHENTIC 15th-c LATIN PASSAGES EACH) ===")
        msgs_w = [self.all_lat_words[i * 18 : (i + 1) * 18] for i in range(n_msg)]
        msgs_s = [" ".join(m) for m in msgs_w]
        fol_list = sorted(self.b_by_fol)
        for name, enc_fn, dec_fn, msgs, n_cores in (
            (
                "COMPACT_SYL_K4_BIFDRIFT",
                lambda m: self.enc_m1(m, fol_list[len(m) % len(fol_list)], 1),
                self.dec_m1,
                msgs_w,
                self.m1_n_cores,
            ),
            (
                "COMPACT_2CONS_K4_BIFDRIFT",
                lambda m: self.enc_m2(m, fol_list[len(m) % len(fol_list)], 2),
                self.dec_m2,
                msgs_s,
                self.m2_n_cores,
            ),
            (
                "COMPACT_MORPHEME_K4_BIFDRIFT",
                lambda m: self.enc_m3(m, fol_list[len(m) % len(fol_list)], 3),
                self.dec_m3,
                msgs_w,
                self.m3_n_cores,
            ),
            (
                "FREQ_WEIGHTED_K4_BIFDRIFT_PEM",
                lambda m: self.enc_m4(m, fol_list[len(m) % len(fol_list)], 4),
                self.dec_m4,
                msgs_w,
                self.m4_n_cores,
            ),
        ):
            ok, tot = harness.verify_round_trip(enc_fn, dec_fn, msgs)
            assert ok == tot, f"RT failed for {name}: {ok}/{tot}"
            sample = enc_fn(msgs[0])[:6]
            print(f"  {name:<30}: {ok}/{tot} EXACT RT | cores={n_cores:5d} | sample={sample}")

    def generate_corpora(
        self,
    ) -> tuple[dict[str, dict[str, list[list[list[str]]]]], dict[str, dict[str, float]]]:
        sec_streams = {
            "BALNEO": self.lat_by_tr["balneis"] + self.lat_by_tr["trotula"],
            "HERBAL_B": self.lat_by_tr["egerton"][:42000],
            "PHARMA_COSMO": self.lat_by_tr["egerton"][25000:45000],
            "STARS": self.lat_by_tr["egerton"][42000:] + self.lat_by_tr["trotula"],
            "OTHER": self.lat_by_tr["trotula"] + self.lat_by_tr["egerton"],
        }
        modes = (
            "COMPACT_SYL_K4_BIFDRIFT",
            "COMPACT_2CONS_K4_BIFDRIFT",
            "COMPACT_MORPHEME_K4_BIFDRIFT",
            "FREQ_WEIGHTED_K4_BIFDRIFT_PEM",
        )
        corps: dict[str, dict[str, list[list[list[str]]]]] = {}
        stats: dict[str, dict[str, float]] = {}

        for mode in modes:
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
                    if mode == "FREQ_WEIGHTED_K4_BIFDRIFT_PEM":
                        w_need = p_need
                    elif mode == "COMPACT_SYL_K4_BIFDRIFT":
                        w_need = max(4, int(p_need * 0.55) + 12)
                    elif mode == "COMPACT_2CONS_K4_BIFDRIFT":
                        w_need = max(4, int(p_need * 0.80) + 12)
                    else:
                        w_need = max(4, int(p_need * 0.90) + 12)

                    pos = sec_pos[sec]
                    lat_chunk: list[str] = []
                    while len(lat_chunk) < w_need:
                        take = min(w_need - len(lat_chunk), nw - pos)
                        lat_chunk.extend(sw[pos : pos + take])
                        pos = (pos + take) % nw

                    if mode == "FREQ_WEIGHTED_K4_BIFDRIFT_PEM":
                        toks = self.enc_m4(lat_chunk, fol, seed_c)
                        used_w = w_need
                    elif mode == "COMPACT_SYL_K4_BIFDRIFT":
                        toks = self.enc_m1(lat_chunk, fol, seed_c)
                        while len(toks) < p_need:
                            extra = sw[pos : pos + 16] if pos + 16 <= nw else sw[pos:] + sw[:16]
                            pos = (pos + 16) % nw
                            lat_chunk.extend(extra)
                            toks = self.enc_m1(lat_chunk, fol, seed_c)
                        n_gen = len(toks)
                        toks = toks[:p_need]
                        used_w = max(1, int(round(len(lat_chunk) * (p_need / max(1, n_gen)))))
                    elif mode == "COMPACT_2CONS_K4_BIFDRIFT":
                        toks = self.enc_m2(" ".join(lat_chunk), fol, seed_c)
                        while len(toks) < p_need:
                            extra = sw[pos : pos + 16] if pos + 16 <= nw else sw[pos:] + sw[:16]
                            pos = (pos + 16) % nw
                            lat_chunk.extend(extra)
                            toks = self.enc_m2(" ".join(lat_chunk), fol, seed_c)
                        n_gen = len(toks)
                        toks = toks[:p_need]
                        used_w = max(1, int(round(len(lat_chunk) * (p_need / max(1, n_gen)))))
                    else:
                        toks = self.enc_m3(lat_chunk, fol, seed_c)
                        while len(toks) < p_need:
                            extra = sw[pos : pos + 16] if pos + 16 <= nw else sw[pos:] + sw[:16]
                            pos = (pos + 16) % nw
                            lat_chunk.extend(extra)
                            toks = self.enc_m3(lat_chunk, fol, seed_c)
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
            all_ws = [w for ps in corp.values() for p in ps for ln in p for w in ln]
            all_ms = {canon_pme_split(w, "CANON_A")[1] for w in all_ws}
            stats[mode] = {
                "lat_words_per_tok": round(tot_lat_w / max(1, tot_voy), 3),
                "toks_per_lat_word": round(tot_voy / max(1, tot_lat_w), 2),
                "lat_chars_per_tok": round(tot_lat_c / max(1, tot_voy), 2),
                "vocab_types": len(set(all_ws)),
                "M_types": len(all_ms),
            }
        return corps, stats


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
        f"  {label:<30} | H(E)={h_e:.2f}b | I(M;E)={im_e:6.1f}mb | I(P;M)={ip_m:5.1f}mb | I(P;E|M)={ip_e_given_m:5.1f}mb"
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
        f"  {label:<30} | h2={h2:.2f}b | TTR={ttr1k:.3f} Hap={100*hapax:4.1f}% H={H_w:5.2f} inMI={in_mi:4.0f} | "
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
        f"  {label:<30} | coreMI_lag1={ex1:+5.1f}mb (raw {obs1:5.1f}) | "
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
            f"  {label:<30} {bn:<7} | V0={pb0:.3f}x | V4={pb4:.3f}x({o4[bi]:4d}/{mu4:5.1f}, z={(o4[bi]-mu4)/max(1e-9,sd4):+4.1f}, "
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


# ======================================================================================
# EXTRA STRESS TEST A: PPMI-SVD HOMOPHONE CONTEXT CLUSTERING (vs MATCHED CHAIN_WORDS)
# ======================================================================================

def generate_chain_words_baseline(
    by_fol: dict[str, list[list[list[str]]]],
    seed: int,
) -> dict[str, list[list[list[str]]]]:
    """
    Generate a matched seam-preserving 1st-order Markov baseline (`CHAIN_WORDS`) with the exact
    folio/paragraph/line geometry of `by_fol`, drawing each word from `P(w_t | seam_state_8(w_{t-1}))`.
    """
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

    import bisect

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


def compute_ppmi_svd_metrics(
    by_fol: dict[str, list[list[list[str]]]],
    pt_key_fn=None,
    n_top: int = 200,
    n_ctx: int = 400,
    rank: int = 16,
) -> dict[str, float]:
    wc: collections.Counter[str] = collections.Counter()
    for ps in by_fol.values():
        for p in ps:
            for ln in p:
                for w in ln:
                    wc[w] += 1
    top_words = [w for w, _ in wc.most_common(n_top)]
    w2i = {w: i for i, w in enumerate(top_words)}
    ctx_words = [w for w, _ in wc.most_common(n_ctx)] + ["<BOS>", "<EOS>"]
    c2j_l = {w: j for j, w in enumerate(ctx_words)}
    nc = len(ctx_words)

    mat = np.zeros((len(top_words), 2 * nc), dtype=np.float64)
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
                    jl = c2j_l.get(prev_w)
                    if jl is not None:
                        mat[wi, jl] += 1.0
                    jr = c2j_l.get(next_w)
                    if jr is not None:
                        mat[wi, nc + jr] += 1.0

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

    pme_top = [canon_pme_split(w, "CANON_A") for w in top_words]
    cores = [re.sub(r"e+", "e", x[1]) for x in pme_top]
    ps_top = [x[0] for x in pme_top]
    es_top = [x[2] for x in pme_top]

    top1_all = []
    top3_all = []
    top1_diffm = []
    top1_diffpe = []
    for i in range(len(top_words)):
        row = sim[i]
        ord_j = np.argsort(row)[::-1]
        top1_all.append(float(row[ord_j[0]]))
        top3_all.append(float(np.mean(row[ord_j[:3]])))
        for j in ord_j:
            if j != i and cores[j] != cores[i]:
                top1_diffm.append(float(row[j]))
                break
        for j in ord_j:
            if j != i and ps_top[j] != ps_top[i] and es_top[j] != es_top[i]:
                top1_diffpe.append(float(row[j]))
                break

    res = {
        "top1_all": float(np.mean(top1_all)),
        "top3_all": float(np.mean(top3_all)),
        "p90_top1": float(np.percentile(top1_all, 90)),
        "top1_diffM": float(np.mean(top1_diffm)) if top1_diffm else 0.0,
        "top1_diffPE": float(np.mean(top1_diffpe)) if top1_diffpe else 0.0,
    }

    if pt_key_fn is not None:
        pt_keys = [pt_key_fn(w) for w in top_words]
        pt_groups: dict[str, list[int]] = collections.defaultdict(list)
        for i, pk in enumerate(pt_keys):
            pt_groups[pk].append(i)
        n_elig_all = h1_all = h3_all = 0
        n_elig_dm = h1_dm = h3_dm = 0
        chance_dm = []
        for i, pk in enumerate(pt_keys):
            mates_all = [j for j in pt_groups[pk] if j != i]
            row = sim[i]
            ord_j = [int(j) for j in np.argsort(row)[::-1] if j != i]
            if mates_all:
                n_elig_all += 1
                if ord_j[0] in mates_all:
                    h1_all += 1
                if any(j in mates_all for j in ord_j[:3]):
                    h3_all += 1
            mates_dm = [j for j in mates_all if cores[j] != cores[i]]
            if mates_dm:
                n_elig_dm += 1
                dm_ord = [j for j in ord_j if cores[j] != cores[i]]
                chance_dm.append(len(mates_dm) / max(1, len(dm_ord)))
                if dm_ord and dm_ord[0] in mates_dm:
                    h1_dm += 1
                if any(j in mates_dm for j in dm_ord[:3]):
                    h3_dm += 1
        res["elig_all"] = float(n_elig_all)
        res["rec1_all"] = h1_all / max(1, n_elig_all)
        res["rec3_all"] = h3_all / max(1, n_elig_all)
        res["elig_dm"] = float(n_elig_dm)
        res["rec1_dm"] = h1_dm / max(1, n_elig_dm)
        res["rec3_dm"] = h3_dm / max(1, n_elig_dm)
        res["chance1_dm"] = float(np.mean(chance_dm)) if chance_dm else 0.0
    return res


def eval_stress_a_ppmi_svd(
    by_fol: dict[str, list[list[list[str]]]],
    label: str,
    pt_key_fn=None,
    n_chain: int = 5,
) -> dict[str, float]:
    obs = compute_ppmi_svd_metrics(by_fol, pt_key_fn=pt_key_fn)
    ch_runs = [
        compute_ppmi_svd_metrics(generate_chain_words_baseline(by_fol, SEED + 8000 + k + (hash(label) & 0xFF)))
        for k in range(n_chain)
    ]
    ch_top1 = statistics.fmean(r["top1_all"] for r in ch_runs)
    ch_top3 = statistics.fmean(r["top3_all"] for r in ch_runs)
    ch_p90 = statistics.fmean(r["p90_top1"] for r in ch_runs)
    ch_dm = statistics.fmean(r["top1_diffM"] for r in ch_runs)
    ch_dpe = statistics.fmean(r["top1_diffPE"] for r in ch_runs)

    d_top1 = obs["top1_all"] - ch_top1
    d_top3 = obs["top3_all"] - ch_top3
    d_p90 = obs["p90_top1"] - ch_p90
    d_dm = obs["top1_diffM"] - ch_dm
    d_dpe = obs["top1_diffPE"] - ch_dpe

    extra = ""
    if pt_key_fn is not None:
        extra = (
            f" | PT_rec@1={100*obs['rec1_all']:4.1f}%/@3={100*obs['rec3_all']:4.1f}%(n={int(obs['elig_all'])})"
            f" | diffM_hom@1={100*obs['rec1_dm']:4.1f}%/@3={100*obs['rec3_dm']:4.1f}%(ch={100*obs['chance1_dm']:.1f}%,n={int(obs['elig_dm'])})"
        )
    print(
        f"  {label:<30} | top1={obs['top1_all']:.3f}(ch {ch_top1:.3f}, d={d_top1:+.3f}) "
        f"top3={obs['top3_all']:.3f}(d={d_top3:+.3f}) p90={obs['p90_top1']:.3f}(d={d_p90:+.3f}) | "
        f"diffM={obs['top1_diffM']:.3f}(d={d_dm:+.3f}) diffPE={obs['top1_diffPE']:.3f}(d={d_dpe:+.3f}){extra}"
    )
    obs.update({"d_top1": d_top1, "d_top3": d_top3, "d_p90": d_p90, "d_diffM": d_dm, "d_diffPE": d_dpe})
    return obs


# ======================================================================================
# EXTRA STRESS TEST B: HELD-OUT ODD -> EVEN BIGRAM CROSS-ENTROPY
# ======================================================================================

def eval_stress_b_odd_even_ce(
    by_fol: dict[str, list[list[list[str]]]],
    label: str,
) -> dict[str, float]:
    """
    Strict blind `ODD -> EVEN` folio split. Measures held-out cross-entropy (bits/tok):
      - `H_uni`: Witten-Bell smoothed unigram CE + `OOV%`
      - `H_seam`: absolute-discounted (`D=0.75`) `P(w_t | seam_state_8(w_{t-1}))` backed off to `P_uni`
      - `H_bg`: absolute-discounted (`D=0.75`) `P(w_t | w_{t-1})` backed off to `P_uni`
      - `dH_bg_seam = H_seam - H_bg` (mbit/tok): lexical/syllabic bigram predictability ABOVE surface seam
      - `dH_core_bg = H_core_uni - H_core_bg` (mbit/tok): canonical `M`-core bigram predictability on `EVEN`
    """
    fols = sorted(by_fol)
    tr_lines: list[list[str]] = []
    te_lines: list[list[str]] = []
    for idx, f in enumerate(fols):
        dst = tr_lines if (idx % 2 == 1) else te_lines
        for p in by_fol[f]:
            for ln in p:
                if ln:
                    dst.append(ln)

    def score_stream(train_lns: list[list[str]], test_lns: list[list[str]], with_seam: bool) -> dict[str, float]:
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
        n_oov_types = max(1, len(te_vocab - set(uni.keys())))
        # Witten-Bell unigram fallback with exact mass allocation to unseen types
        p_unk_tot = v_tr / (n_tr + v_tr)
        p_unk_each = p_unk_tot / n_oov_types
        denom_uni = n_tr + v_tr

        def p_uni(w: str) -> float:
            c = uni.get(w, 0)
            return (c / denom_uni) if c > 0 else p_unk_each

        D = 0.75
        ll_uni = ll_bg = ll_sm = 0.0
        n_te = oov_tok = 0
        for ln in test_lns:
            prev = "<BOS>"
            st = "START"
            for w in ln:
                n_te += 1
                if w not in uni:
                    oov_tok += 1
                pu = p_uni(w)
                ll_uni -= math.log2(pu)

                bt = bg_tot.get(prev, 0)
                if bt > 0:
                    c_bg = bg[prev].get(w, 0)
                    lam = (D * len(bg[prev])) / bt
                    pb = (max(0.0, c_bg - D) / bt) + lam * pu
                else:
                    pb = pu
                ll_bg -= math.log2(pb)

                if with_seam:
                    smt = sm_tot.get(st, 0)
                    if smt > 0:
                        c_sm = sm[st].get(w, 0)
                        lam_s = (D * len(sm[st])) / smt
                        ps = (max(0.0, c_sm - D) / smt) + lam_s * pu
                    else:
                        ps = pu
                    ll_sm -= math.log2(ps)
                    st = seam_state_8(w)
                prev = w

        return {
            "h_uni": ll_uni / max(1, n_te),
            "h_bg": ll_bg / max(1, n_te),
            "h_seam": (ll_sm / max(1, n_te)) if with_seam else 0.0,
            "oov_pct": 100.0 * oov_tok / max(1, n_te),
        }

    w_res = score_stream(tr_lines, te_lines, with_seam=True)
    # Canonical core M stream (strips P & E completely to expose pure core-to-core bigram structure)
    w2c = {}
    for ln in tr_lines + te_lines:
        for w in ln:
            if w not in w2c:
                w2c[w] = re.sub(r"e+", "e", canon_pme_split(w, "CANON_A")[1])
    tr_cores = [[w2c[w] for w in ln] for ln in tr_lines]
    te_cores = [[w2c[w] for w in ln] for ln in te_lines]
    c_res = score_stream(tr_cores, te_cores, with_seam=False)

    dh_bg_uni = 1000.0 * (w_res["h_uni"] - w_res["h_bg"])
    dh_seam_uni = 1000.0 * (w_res["h_uni"] - w_res["h_seam"])
    dh_bg_seam = 1000.0 * (w_res["h_seam"] - w_res["h_bg"])
    dh_core = 1000.0 * (c_res["h_uni"] - c_res["h_bg"])

    print(
        f"  {label:<30} | OOV={w_res['oov_pct']:4.1f}% | H_uni={w_res['h_uni']:5.2f} H_seam={w_res['h_seam']:5.2f} "
        f"H_bg={w_res['h_bg']:5.2f} | dH(bg-uni)={dh_bg_uni:+6.1f}mb dH(seam)={dh_seam_uni:+5.1f}mb "
        f"dH(bg-seam)={dh_bg_seam:+6.1f}mb | core_dH={dh_core:+6.1f}mb (coreOOV={c_res['oov_pct']:4.1f}%)"
    )
    return {
        "oov_pct": w_res["oov_pct"],
        "h_uni": w_res["h_uni"],
        "h_seam": w_res["h_seam"],
        "h_bg": w_res["h_bg"],
        "dh_bg_uni": dh_bg_uni,
        "dh_seam_uni": dh_seam_uni,
        "dh_bg_seam": dh_bg_seam,
        "dh_core": dh_core,
        "core_oov_pct": c_res["oov_pct"],
    }


def main() -> None:
    t0 = time.time()
    print("=== ASTROLAB LAB W6: COMPACT K=4 BIFOLIO-DRIFT LATIN WHEELS WITH P<->E|M COUPLING ===")
    run_canonical_unit_tests()

    b_zl, meta_zl = load_b_paras_and_meta("zl")
    b_it, meta_it = load_b_paras_and_meta("it")
    lat_by_tr = load_authentic_latin_by_treatise()
    lat_all = lat_by_tr["egerton"] + lat_by_tr["trotula"] + lat_by_tr["balneis"]
    print(
        f"Loaded B_ZL={len(b_zl)} fols, B_IT={len(b_it)} fols, authentic 15th-c Latin={len(lat_all)} words"
    )

    clean_m_pool = build_clean_canon_m_pool(b_zl, 16000)
    lab = W6CompactWheelLab(b_zl, meta_zl, lat_by_tr, clean_m_pool)
    lab.verify_rt(n_msg=200)

    syn_models, syn_stats = lab.generate_corpora()
    modes = (
        "COMPACT_SYL_K4_BIFDRIFT",
        "COMPACT_2CONS_K4_BIFDRIFT",
        "COMPACT_MORPHEME_K4_BIFDRIFT",
        "FREQ_WEIGHTED_K4_BIFDRIFT_PEM",
    )
    pt_fns = {
        "COMPACT_SYL_K4_BIFDRIFT": lab.pt_key_m1,
        "COMPACT_2CONS_K4_BIFDRIFT": lab.pt_key_m2,
        "COMPACT_MORPHEME_K4_BIFDRIFT": lab.pt_key_m3,
        "FREQ_WEIGHTED_K4_BIFDRIFT_PEM": lab.pt_key_m4,
    }
    for mode in modes:
        print(f"  Generated {mode:<30}: {syn_stats[mode]}")

    print("\n=== PART 2: PER-CORE P <-> E | M COUPLING & ENDING ENTROPY CHECK ===")
    eval_pem_coupling(b_zl, "REAL_CURRIER_B_ZL")
    eval_pem_coupling(b_it, "REAL_CURRIER_B_IT")
    for mode in modes:
        eval_pem_coupling(syn_models[mode], mode)

    print("\n=== PART 3: 9-WALL ENVELOPE + E->P SEAM (REAL B vs 4 W6 MODELS) ===")
    eval_9_walls(b_zl, "REAL_CURRIER_B_ZL", n_perm=20)
    eval_9_walls(b_it, "REAL_CURRIER_B_IT", n_perm=20)
    for mode in modes:
        eval_9_walls(syn_models[mode], mode, n_perm=20)

    print("\n=== PART 4: CRYPTANALYTIC DISTINGUISHABILITY (coreMI_lag1/lag2, K3, STEP4) ===")
    eval_cryptanalytic_distinguishability(b_zl, "REAL_CURRIER_B_ZL")
    eval_cryptanalytic_distinguishability(b_it, "REAL_CURRIER_B_IT")
    for mode in modes:
        eval_cryptanalytic_distinguishability(syn_models[mode], mode)

    print("\n=== PART 5: CANONICAL (CANON_A) BODY_ONLY LAG>=3 V0 -> V4 & 4-WAY PROFILE ===")
    for rname, corp in (("REAL_CURRIER_B_ZL", b_zl), ("REAL_CURRIER_B_IT", b_it)):
        pm, vm, ks = build_pme_and_keep_sets(corp)
        eval_canon_v0_v4_lag3(corp, pm, vm, ks, rname, n_perm=30)
    for mode in modes:
        corp = syn_models[mode]
        pm, vm, ks = build_pme_and_keep_sets(corp)
        eval_canon_v0_v4_lag3(corp, pm, vm, ks, mode, n_perm=30)

    print("\n=== PART 6: CANONICAL (CANON_A) 6-LEVEL SPATIAL SCALE LADDER (S1..S6, BODY_ONLY) ===")
    for rname, corp, meta in (("REAL_CURRIER_B_ZL", b_zl, meta_zl), ("REAL_CURRIER_B_IT", b_it, meta_it)):
        pm, vm, ks = build_pme_and_keep_sets(corp)
        print_spatial_ladder(f"{rname} CANON_A", compute_spatial_scale_ladder(corp, meta, pm, vm, ks, True))
    for mode in modes:
        corp = syn_models[mode]
        pm, vm, ks = build_pme_and_keep_sets(corp)
        print_spatial_ladder(f"{mode} CANON_A", compute_spatial_scale_ladder(corp, meta_zl, pm, vm, ks, True))

    print("\n=== PART 7: EXTRA STRESS TEST A — PPMI-SVD (RANK 16) HOMOPHONE CONTEXT CLUSTERING ===")
    eval_stress_a_ppmi_svd(b_zl, "REAL_CURRIER_B_ZL", pt_key_fn=None, n_chain=5)
    eval_stress_a_ppmi_svd(b_it, "REAL_CURRIER_B_IT", pt_key_fn=None, n_chain=5)
    for mode in modes:
        eval_stress_a_ppmi_svd(syn_models[mode], mode, pt_key_fn=pt_fns[mode], n_chain=5)

    print("\n=== PART 8: EXTRA STRESS TEST B — HELD-OUT ODD -> EVEN BIGRAM CROSS-ENTROPY ===")
    eval_stress_b_odd_even_ce(b_zl, "REAL_CURRIER_B_ZL")
    eval_stress_b_odd_even_ce(b_it, "REAL_CURRIER_B_IT")
    for mode in modes:
        eval_stress_b_odd_even_ce(syn_models[mode], mode)

    print(f"\nDone in {time.time() - t0:.1f}s.")


if __name__ == "__main__":
    main()
