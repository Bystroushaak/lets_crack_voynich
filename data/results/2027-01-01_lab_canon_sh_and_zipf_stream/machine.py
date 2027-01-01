#!/usr/bin/env python3
"""
Two-part zero-SAT canonical forensic & constructive study on Currier B (`ZL`, `IT`)
and authentic 15th-century Latin (`Egerton 747`, `Trotula`, `De Balneis`):

Part 1: Canonical `sh`-Intact Re-Verification of `core-demasking-raises-paraburst` (Fixing #679)
  - Strictly canonical Voynich atomic tokenizer (`ckh/cth/cph/cfh` unpacked via forced
    `bench_state`, `ch`/`sh` atomic, `aiin/ain/air/ar/al/am` intact — ZERO splitting of
    `sh -> s|h` or `ch -> c|h`), verified by explicit unit assertions.
  - Compares THREE splitters head-to-head on `ZL` & `IT` (`BODY_ONLY pl[1:]`, 60x `UNIF_WFOL`
    + 60x `VERT_3BIN_WFOL` nulls):
      1. `OLD_BUGGY`: W1–W3 `morph_pme_split` (erroneously matching `s` before `h`),
      2. `CANON_A (bench-in-M)`: `P = {qo, q, o, y, d, l, r, s_standalone}`, `sh`/`ch` stay in `M`,
      3. `CANON_B (bench-as-atomic-P)`: `P = P_A | {ch, sh}` when followed by a consonant/gallows
         core (`shkedy -> sh|k|edy`), keeping standalone `shedy -> ''|sh|edy` so `M` is never empty.
  - Re-measures `V0` vs `V4`/`V5` (`ALL, LAG>=2, LAG>=3`), 4-way `EXACT/DIFF_P/DIFF_E/DIFF_PE`,
    Top-15 contributing cores, directional skews (`o->qo`, `ey/edy->y`, `y->nony`, `ee->e`),
    and the 6-level spatial scale ladder (`S1..S6` + 60x within-section permutation nulls).

Part 2: Four Strictly Reversible (`200/200` RT, ZERO SAT) Variable-Length / Zipf-Huffman
        Continuous-Stream Encoders Over Authentic 15th-Century Latin
  1. `HUFF_STATIC_BPE`: variable-length BPE substring dictionary (1..8 chars crossing Latin word
     boundaries, continuous Latin stream), ranked 1:1 onto Currier B's empirical Zipf vocabulary.
  2. `ZIPF_HUFF_SEAM_STATE`: seam-coupled stateful prefix-free Zipf-Huffman codebook (8 end-class
     states `E_{t-1}`; each state maps un-whitened Latin char-Huffman bits directly through
     `P_B(w_t | E_{t-1})` prefix-free trees, injecting real `E->P` seam + exact Zipf curve).
  3. `ZIPF_HUFF_PME_FACTORED`: factored 2-stage canonical `P|M|E` wheel (`P(seam)` 1–3 bits +
     compact canonical `M` core table + `E|M` table, 0% boundary leak under `CANON_A`).
  4. `ZIPF_HUFF_CROSS_BOUNDARY_WORDS`: variable-length BPE stream encoder keeping explicit Latin
     word spaces `' '` inside the stream so spaces fall inside Voynich tokens (100% exact space
     recovery!).

  Evaluates ALL 4 on:
    - All 9 Currier B walls (`h2, TTR1k, Hapax, H(W), inMI, R3, XFolComp, PB_ex, PB_bd, IB, E->P`),
    - Direct cryptanalytic distinguishability (`MI_lag1`, `MI_lag2`, `K3`, `STEP4`),
    - Canonical `CANON_A` `V0 -> V4/V5` & `LAG>=3` 4-way profile,
    - 6-level spatial scale ladder (`S1..S6`).

Run from worktree or lab root:
  timeout --foreground -s KILL 90 python3 -u \\
    data/results/2027-01-01_lab_canon_sh_and_zipf_stream/machine.py
"""

from __future__ import annotations

import collections
import heapq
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

SEED = 20270101 + 43
ZL_PATH = Path(__file__).resolve().parents[2] / "ZL3b-n.txt"

OLD_FINE_ENDS = (
    "eedy", "edy", "ody", "dy", "ey", "y",
    "aiin", "ain", "iin", "in",
    "ol", "al", "l",
    "or", "ar", "r",
    "am", "om", "s",
)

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
VOWEL_TOKS = frozenset({"e", "o", "a", "i"})

Y_ENDS = frozenset({"eedy", "edy", "ody", "dy", "eey", "ey", "y"})
NONY_RISING_ENDS = frozenset({"aiin", "ain", "air", "iin", "in", "al", "ar", "ol", "or"})
NARROW_Y_ENDS = frozenset({"eedy", "edy", "ody", "dy", "y"})
NARROW_RISE_ENDS = frozenset({"aiin", "ain", "air", "al", "ar", "ol"})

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
    Tokenize a Voynich word into atomic canonical signs (never splitting `sh`, `ch`,
    `ckh/cth/cph/cfh`, `qo`, or `aiin/ain/air/iin/in/ar/al/am`).
    """
    return ATOMIC_RE.findall(unpack_bench_state(w))


def canon_pme_split(w: str, mode: str = "CANON_A") -> tuple[str, str, str]:
    """
    Strictly canonical `P | M | E` splitter over atomic Voynich tokens.
      - `CANON_A`: `P = {qo, q, o, y, d, l, r, s_standalone}` (benches `ch`/`sh` stay in `M`).
      - `CANON_B`: `P = P_A | {ch, sh}` when followed by a consonant/gallows core; standalone
        `shedy/chedy` keeps `sh`/`ch` as core so `M` is never empty.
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


def old_buggy_pme_split(w: str) -> tuple[str, str, str]:
    """
    Exact W1–W3 `morph_pme_split` (kept ONLY for transparent before/after comparison of #679).
    """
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
    for end in OLD_FINE_ENDS:
        if rem.endswith(end) and len(rem) > len(end):
            e = end
            rem = rem[: -len(end)]
            break
    return p, rem, e


def get_splitter(name: str):
    if name == "OLD_BUGGY":
        return old_buggy_pme_split
    if name == "CANON_A":
        return lambda w: canon_pme_split(w, "CANON_A")
    if name == "CANON_B":
        return lambda w: canon_pme_split(w, "CANON_B")
    raise ValueError(name)


def run_canonical_unit_tests() -> None:
    """
    Hard unit assertions confirming ZERO splitting of `sh`, `ch`, `ckh/cth/cph/cfh`, or
    `aiin/ain/air/ar/al/am`, and exact non-empty core behavior across `CANON_A` & `CANON_B`.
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
        assert got == exp, f"CANON_A mismatch on {w}: got {got}, expected {exp}"
        assert got[0] + got[1] + got[2] == unpack_bench_state(w)
        assert not (got[0] == "s" and got[1].startswith("h"))
        assert not (got[0] == "c" and got[1].startswith("h"))
        assert got[1] != ""
    for w, exp in expected_b.items():
        got = canon_pme_split(w, "CANON_B")
        assert got == exp, f"CANON_B mismatch on {w}: got {got}, expected {exp}"
        assert got[0] + got[1] + got[2] == unpack_bench_state(w)
        assert not (got[0] == "s" and got[1].startswith("h"))
        assert not (got[0] == "c" and got[1].startswith("h"))
        assert got[1] != ""
    # Confirm the exact #679 bug in OLD_BUGGY for transparent contrast
    assert old_buggy_pme_split("shedy") == ("s", "h", "edy")
    assert old_buggy_pme_split("sheky") == ("s", "hek", "y")
    assert old_buggy_pme_split("shckhy") == ("s", "hkch", "y")
    print("  [UNIT TESTS PASSED] 11/11 canonical assertions green for CANON_A & CANON_B (zero s|h or c|h splits).")


def fine_end(w: str) -> str:
    for e in CANON_ENDS_STR:
        if w.endswith(e):
            return e
    return "oth"


def body_key_canon(w: str) -> str:
    """
    Canonical body key (strips `P` without ever splitting `sh` or `ch`).
    """
    _, m, e = canon_pme_split(w, "CANON_A")
    return m + e


def stem_and_end_canon(w: str) -> tuple[str, str]:
    _, m, e = canon_pme_split(w, "CANON_A")
    return m, (e if e else "oth")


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
    """
    Parse exact `$Q` (quire) and `$B` (bifolio) tags from `ZL3b-n.txt` for Currier B.
    """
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


def load_authentic_latin_texts() -> tuple[list[str], str, str]:
    """
    Load authentic 15th-century Latin prose (`Egerton 747`, `Trotula`, `De Balneis`)
    as (word list, continuous space-free char stream, explicit-space char stream).
    """
    words: list[str] = []
    for name in (
        "latin_herbarium_egerton747.txt",
        "latin_trotula.txt",
        "latin_viterbo_de_balneis.txt",
    ):
        txt = (probes.PERIOD_DIR / name).read_text(encoding="utf-8", errors="ignore").lower()
        words.extend(re.findall(r"[a-z]+", txt))
    cont = "".join(words)
    spaced = " ".join(words)
    return words, cont, spaced


def build_pme_and_keep_sets(
    by_fol: dict[str, list[list[list[str]]]],
    splitter_name: str,
) -> tuple[dict[str, tuple[str, str, str]], dict[str, dict[str, str]], dict[str, set[str]], int]:
    """
    Precompute `(P, M, E)` and keep sets for `V0_EXACT`, `V4_CORE_ONLY`, `V5_STRIP_PE_RARE`
    using the specified splitter (`OLD_BUGGY`, `CANON_A`, or `CANON_B`).
    """
    split_fn = get_splitter(splitter_name)
    all_raw = {w for ps in by_fol.values() for p in ps for ln in p for w in ln}
    pme_map = {w: split_fn(w) for w in all_raw}
    vmap: dict[str, dict[str, str]] = {"V0_EXACT": {}, "V4_CORE_ONLY": {}, "V5_STRIP_PE_RARE": {}}
    for w in all_raw:
        _, m, _ = pme_map[w]
        mc = re.sub(r"e+", "e", m)
        vmap["V0_EXACT"][w] = w
        vmap["V4_CORE_ONLY"][w] = mc
        vmap["V5_STRIP_PE_RARE"][w] = mc

    c0: collections.Counter[str] = collections.Counter()
    c4: collections.Counter[str] = collections.Counter()
    h_headed_tokens = 0
    for ps in by_fol.values():
        for p in ps:
            for ln in p:
                for w in ln:
                    c0[w] += 1
                    mc = vmap["V4_CORE_ONLY"][w]
                    if mc:
                        c4[mc] += 1
                        if mc.startswith("h"):
                            h_headed_tokens += 1

    top30_0 = {k for k, _ in c0.most_common(30)}
    top30_4 = {k for k, _ in c4.most_common(30)}
    top40_4 = {k for k, _ in c4.most_common(40)}
    keep_sets = {
        "V0_EXACT": {k for k, cnt in c0.items() if k not in top30_0 and cnt >= 2},
        "V4_CORE_ONLY": {k for k, cnt in c4.items() if k not in top30_4 and cnt >= 2},
        "V5_STRIP_PE_RARE": {k for k, cnt in c4.items() if k not in top40_4 and len(k) >= 2 and 2 <= cnt <= 80},
    }
    return pme_map, vmap, keep_sets, h_headed_tokens


def binom_two_sided_p(k: int, n: int) -> float:
    if n <= 0:
        return 1.0
    m = min(k, n - k)
    tot = 0.0
    log2n = n * math.log(2.0)
    for i in range(m + 1):
        tot += math.exp(math.lgamma(n + 1) - math.lgamma(i + 1) - math.lgamma(n - i + 1) - log2n)
    return min(1.0, 2.0 * tot)


# ======================================================================================
# PART 1: CANONICAL RE-VERIFICATION OF `core-demasking-raises-paraburst`
# ======================================================================================

def eval_unif_and_vert_nulls(
    by_fol: dict[str, list[list[list[str]]]],
    pme_map: dict[str, tuple[str, str, str]],
    vmap: dict[str, dict[str, str]],
    keep_sets: dict[str, set[str]],
    label: str,
    n_perm: int = 60,
    seed: int = SEED + 101,
) -> dict[str, dict]:
    """
    Evaluate `V0_EXACT`, `V4_CORE_ONLY`, `V5_STRIP_PE_RARE` and 4-way (`EXACT/DIFF_P/DIFF_E/DIFF_PE`)
    at `ALL`, `LAG>=2`, and `LAG>=3` (`BODY_ONLY pl[1:]`) under BOTH `n_perm` `UNIF_WFOL` and
    `n_perm` `VERT_3BIN_WFOL` matched within-folio nulls.
    """
    rng_u = random.Random(seed)
    rng_v = random.Random(seed + 1000)

    ids = [dict() for _ in range(6)]

    def gid(d: dict[str, int], k: str) -> int:
        v = d.get(k)
        if v is None:
            v = len(d) + 1
            d[k] = v
        return v

    k0, k4, k5 = keep_sets["V0_EXACT"], keep_sets["V4_CORE_ONLY"], keep_sets["V5_STRIP_PE_RARE"]
    m0, m4, m5 = vmap["V0_EXACT"], vmap["V4_CORE_ONLY"], vmap["V5_STRIP_PE_RARE"]
    tok_pack: dict[str, tuple[int, int, int, int, int, int, int]] = {}
    for w, (pr, _, en) in pme_map.items():
        t0, t4, t5 = m0[w], m4[w], m5[w]
        is_y = 1 if en in Y_ENDS else 0
        tok_pack[w] = (
            gid(ids[0], t0) if t0 in k0 else 0,
            gid(ids[1], t4) if t4 in k4 else 0,
            gid(ids[2], t5) if t5 in k5 else 0,
            gid(ids[3], w),
            gid(ids[4], pr),
            gid(ids[5], en),
            is_y,
        )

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
        fol_data.append((shapes, flat, bin_pos))

    def measure_once(items):
        c0 = [0, 0, 0]
        c4 = [0, 0, 0]
        c5 = [0, 0, 0]
        s4 = [[0, 0, 0, 0] for _ in range(3)]
        for shapes, flat, _ in items:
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
                            q = (
                                0 if aw1 == aw2
                                else (1 if (ap1 != ap2 and ae1 == ae2)
                                else (2 if (ap1 == ap2 and ae1 != ae2) else 3))
                            )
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
        return {"V0": c0, "V4": c4, "V5": c5}, s4

    obs_c, obs_s4 = measure_once(fol_data)

    def run_null(vert: bool, rng_obj: random.Random) -> dict[str, dict]:
        nc_all = {vk: [[] for _ in range(3)] for vk in ("V0", "V4", "V5")}
        ns4_all = [[[] for _ in range(4)] for _ in range(3)]
        for _ in range(n_perm):
            sh = []
            for shapes, flat, bin_pos in fol_data:
                fl = list(flat)
                if not vert:
                    rng_obj.shuffle(fl)
                else:
                    for idxs in bin_pos:
                        if len(idxs) > 1:
                            vals = [fl[i] for i in idxs]
                            rng_obj.shuffle(vals)
                            for i, v in zip(idxs, vals):
                                fl[i] = v
                sh.append((shapes, fl, bin_pos))
            nc, ns4 = measure_once(sh)
            for vk in ("V0", "V4", "V5"):
                for bi in range(3):
                    nc_all[vk][bi].append(nc[vk][bi])
            for bi in range(3):
                for q in range(4):
                    ns4_all[bi][q].append(ns4[bi][q])

        out: dict[str, dict] = {}
        for bi, bn in enumerate(("ALL", "LAG_GE2", "LAG_GE3")):
            mu0 = statistics.fmean(nc_all["V0"][bi])
            pb0 = obs_c["V0"][bi] / max(1e-9, mu0)
            r0s = [x / max(1e-9, mu0) for x in nc_all["V0"][bi]]
            bres: dict[str, dict] = {}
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
                bres[vk] = {"obs": obs, "mu": mu, "pb": pb, "z": z, "d": d, "p_hi": p_hi, "p_pb": p_pb}
            s4_res = {}
            for q, nm in enumerate(("EXACT", "DIFF_P", "DIFF_E", "DIFF_PE")):
                ns = ns4_all[bi][q]
                mu = statistics.fmean(ns)
                sd = statistics.stdev(ns) if len(ns) > 1 else 0.0
                obs = obs_s4[bi][q]
                s4_res[nm] = {
                    "obs": obs, "mu": mu, "pb": obs / max(1e-9, mu),
                    "z": (obs - mu) / sd if sd > 0 else 0.0,
                }
            bres["S4"] = s4_res
            out[bn] = bres
        return out

    res_u = run_null(False, rng_u)
    res_v = run_null(True, rng_v)
    print(f"\n  [{label}] (types: V0={len(k0)}, V4={len(k4)}, V5={len(k5)})")
    for nname, res in (("UNIF_WFOL", res_u), ("VERT_3BIN", res_v)):
        for bn in ("ALL", "LAG_GE2", "LAG_GE3"):
            b = res[bn]
            v0, v4, v5, s4 = b["V0"], b["V4"], b["V5"], b["S4"]
            print(
                f"    {nname} {bn:<7} | V0={v0['pb']:.3f}x({v0['obs']:4d}/{v0['mu']:5.1f},z={v0['z']:+4.1f}) "
                f"| V4={v4['pb']:.3f}x({v4['obs']:4d}/{v4['mu']:5.1f},z={v4['z']:+4.1f},d={v4['d']:+.3f}x,p={v4['p_hi']:2d}/{n_perm}) "
                f"| V5={v5['pb']:.3f}x({v5['obs']:3d}/{v5['mu']:5.1f},z={v5['z']:+4.1f},d={v5['d']:+.3f}x,p={v5['p_hi']:2d}/{n_perm}) "
                f"| 4w: EX={s4['EXACT']['pb']:.2f} DP={s4['DIFF_P']['pb']:.2f} DE={s4['DIFF_E']['pb']:.2f} DPE={s4['DIFF_PE']['pb']:.2f}"
            )
    return {"unif": res_u, "vert": res_v}


def audit_top15_cores_and_directionality(
    by_fol: dict[str, list[list[list[str]]]],
    pme_map: dict[str, tuple[str, str, str]],
    keep_v4: set[str],
    label: str,
    n_flip: int = 500,
    seed: int = SEED + 202,
) -> dict:
    """
    Audit Top-15 contributing `V4` cores at `LAG>=3` (`BODY_ONLY pl[1:]`) and test
    top-to-bottom directional skews (`o->qo`, `ey/edy->y`, `y->nony`, `ee->e`, general P/E chi2).
    """
    rng = random.Random(seed)
    core_pairs: collections.Counter[str] = collections.Counter()
    core_diff: collections.Counter[str] = collections.Counter()
    core_forms: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
    core_fols: dict[str, set[str]] = collections.defaultdict(set)

    diff_e_pairs: list[tuple[str, str]] = []
    diff_p_pairs: list[tuple[str, str]] = []
    ee_pairs: list[tuple[int, int]] = []

    for fol in sorted(by_fol):
        ps = [p[1:] for p in by_fol[fol] if len(p) > 1]
        ps = [p for p in ps if p]
        if len(ps) < 2:
            continue
        for p in ps:
            occ: dict[str, list[tuple[int, str, str, str, int]]] = collections.defaultdict(list)
            for li, ln in enumerate(p):
                for w in ln:
                    pr, m, en = pme_map[w]
                    mc = re.sub(r"e+", "e", m)
                    if mc in keep_v4:
                        has_ee = 1 if "ee" in unpack_bench_state(w) else 0
                        occ[mc].append((li, w, pr, en, has_ee))
            for mc, lst in occ.items():
                k = len(lst)
                if k < 2:
                    continue
                for i in range(k):
                    li1, w1, p1, e1, ee1 = lst[i]
                    for j in range(i + 1, k):
                        li2, w2, p2, e2, ee2 = lst[j]
                        if li2 - li1 < 3:
                            continue
                        core_pairs[mc] += 1
                        if w1 != w2:
                            core_diff[mc] += 1
                        core_forms[mc][w1] += 1
                        core_forms[mc][w2] += 1
                        core_fols[mc].add(fol)
                        if e1 != e2:
                            diff_e_pairs.append((e1, e2))
                        if p1 != p2:
                            diff_p_pairs.append((p1, p2))
                        if ee1 != ee2:
                            ee_pairs.append((ee1, ee2))

    h_artifacts = [mc for mc in core_pairs if mc.startswith("h")]
    top15 = core_pairs.most_common(15)
    tot = sum(core_pairs.values())
    print(
        f"\n  [TOP-15 LAG>=3 CORES: {label}] total_pairs={tot}, distinct_cores={len(core_pairs)}, "
        f"h-headed_cores={len(h_artifacts)} ({sum(core_pairs[c] for c in h_artifacts)} pairs)"
    )
    for mc, cnt in top15:
        df = core_diff[mc]
        forms = ", ".join(f"{w}({n})" for w, n in core_forms[mc].most_common(4))
        print(f"    {mc:<8}: {cnt:3d} pairs ({100*df/cnt:4.0f}% diff) | {len(core_fols[mc]):2d} fols | {forms}")

    def skew_test(pairs: list[tuple[str, str]]):
        def stat(ps_list):
            c = collections.Counter(ps_list)
            seen = set()
            chi2 = 0.0
            for (a, b) in c:
                key = (a, b) if a < b else (b, a)
                if key in seen:
                    continue
                seen.add(key)
                n1, n2 = c[(key[0], key[1])], c[(key[1], key[0])]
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
        rows = []
        seen = set()
        for a, b in obs_c:
            key = (a, b) if a < b else (b, a)
            if key in seen:
                continue
            seen.add(key)
            n1, n2 = obs_c[(key[0], key[1])], obs_c[(key[1], key[0])]
            if n1 + n2 >= 4:
                rows.append((key[0], key[1], n1, n2) if n1 >= n2 else (key[1], key[0], n2, n1))
        rows.sort(key=lambda r: (-(r[2] - r[3]), -(r[2] + r[3])))
        return obs_chi, z, p_hi, rows[:6]

    o_to_qo = sum(1 for a, b in diff_p_pairs if a == "o" and b == "qo")
    qo_to_o = sum(1 for a, b in diff_p_pairs if a == "qo" and b == "o")
    ey_to_y = sum(1 for a, b in diff_e_pairs if a in ("ey", "edy") and b == "y")
    y_to_ey = sum(1 for a, b in diff_e_pairs if a == "y" and b in ("ey", "edy"))
    y_dn = sum(1 for a, b in diff_e_pairs if a in Y_ENDS and b in NONY_RISING_ENDS)
    y_up = sum(1 for a, b in diff_e_pairs if a in NONY_RISING_ENDS and b in Y_ENDS)
    ee_dn = sum(1 for a, b in ee_pairs if a == 1 and b == 0)
    ee_up = sum(1 for a, b in ee_pairs if a == 0 and b == 1)

    chi_p, z_p, pp, top_p = skew_test(diff_p_pairs)
    chi_e, z_e, pe, top_e = skew_test(diff_e_pairs)
    print(
        f"  [DIRECTIONALITY LAG>=3: {label}] "
        f"o->qo={o_to_qo}:{qo_to_o} (p={binom_two_sided_p(o_to_qo, o_to_qo+qo_to_o):.4g}) | "
        f"ey/edy->y={ey_to_y}:{y_to_ey} (p={binom_two_sided_p(ey_to_y, ey_to_y+y_to_ey):.4g}) | "
        f"y->nony={y_dn}:{y_up} | ee->e={ee_dn}:{ee_up}"
    )
    print(
        f"    P skew chi2={chi_p:.1f} (z={z_p:+.2f}, p={pp}/{n_flip}) top: "
        + ", ".join(f"{a or '0'}->{b or '0'}({n1}:{n2})" for a, b, n1, n2 in top_p)
    )
    print(
        f"    E skew chi2={chi_e:.1f} (z={z_e:+.2f}, p={pe}/{n_flip}) top: "
        + ", ".join(f"{a or '0'}->{b or '0'}({n1}:{n2})" for a, b, n1, n2 in top_e)
    )
    return {
        "o_to_qo": (o_to_qo, qo_to_o),
        "ey_to_y": (ey_to_y, y_to_ey),
        "p_skew": (z_p, pp),
        "e_skew": (z_e, pe),
        "h_artifacts": len(h_artifacts),
    }


def compute_spatial_scale_ladder(
    by_fol: dict[str, list[list[list[str]]]],
    meta: dict[str, dict[str, str]],
    pme_map: dict[str, tuple[str, str, str]],
    vmap: dict[str, dict[str, str]],
    keep_sets: dict[str, set[str]],
    body_only: bool = True,
    section_filter: str | None = None,
) -> dict[str, dict[str, float]]:
    k0, k4, k5 = keep_sets["V0_EXACT"], keep_sets["V4_CORE_ONLY"], keep_sets["V5_STRIP_PE_RARE"]
    m0, m4, m5 = vmap["V0_EXACT"], vmap["V4_CORE_ONLY"], vmap["V5_STRIP_PE_RARE"]

    def bag_stats(words: list[str]) -> tuple[int, int, int, int, int, int, int, int]:
        n = len(words)
        tot_pairs = n * (n - 1) // 2
        c0: collections.Counter[str] = collections.Counter()
        c4: collections.Counter[str] = collections.Counter()
        c5: collections.Counter[str] = collections.Counter()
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
            t5 = m5[w]
            if t5 in k5:
                c5[t5] += 1

        def c2(cnt: collections.Counter) -> int:
            return sum(v * (v - 1) // 2 for v in cnt.values() if v >= 2)

        m_v0, m_v4, m_v5 = c2(c0), c2(c4), c2(c5)
        m_ex, m_spe, m_sp, m_se = c2(c4_w), c2(c4_pe), c2(c4_p), c2(c4_e)
        m_dp = m_se - m_spe
        m_de = m_sp - m_spe
        m_dpe = m_v4 - m_ex - m_dp - m_de
        return tot_pairs, m_v0, m_v4, m_v5, m_ex, m_dp, m_de, m_dpe

    def add_t(a: tuple[int, ...], b: tuple[int, ...]) -> tuple[int, ...]:
        return tuple(x + y for x, y in zip(a, b))

    def sub_t(a: tuple[int, ...], b: tuple[int, ...]) -> tuple[int, ...]:
        return tuple(x - y for x, y in zip(a, b))

    zero = (0, 0, 0, 0, 0, 0, 0, 0)
    para_sum = zero
    fol_sum = zero
    leaf_bags: dict[str, list[str]] = collections.defaultdict(list)
    bif_bags: dict[str, list[str]] = collections.defaultdict(list)
    sec_bags: dict[str, list[str]] = collections.defaultdict(list)
    all_bag: list[str] = []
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
                for lst5 in g5.values():
                    for i in range(len(lst5)):
                        for j in range(i + 1, len(lst5)):
                            if lst5[j] - lst5[i] >= 3:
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


def print_spatial_ladder(title: str, lad: dict[str, dict[str, float]], show_s6: bool = True) -> None:
    print(f"\n  [SPATIAL SCALE LADDER: {title}] (norm to S5_DIFF_BIF_SAME_SEC = 1.000x)")
    b = lad["S5_DIFF_BIF_SAME_SEC"]
    sc_list = SCALES if show_s6 else SCALES[:-1]
    for sc in sc_list:
        d = lad[sc]
        if d["tot"] <= 0:
            continue

        def rr(k: str) -> float:
            br = b[f"{k}_rate"]
            return d[f"{k}_rate"] / br if br > 0 else 0.0

        dpe_vs_ex = rr("DIFF_PE") / max(1e-9, rr("EXACT"))
        de_vs_ex = rr("DIFF_E") / max(1e-9, rr("EXACT"))
        print(
            f"    {sc:<25} | V0={rr('V0'):.3f}x V4={rr('V4'):.3f}x V5={rr('V5'):.3f}x | "
            f"4w: EX={rr('EXACT'):.2f}x DP={rr('DIFF_P'):.2f}x DE={rr('DIFF_E'):.2f}x DPE={rr('DIFF_PE'):.2f}x "
            f"[DPE/EX={dpe_vs_ex:.2f}, DE/EX={de_vs_ex:.2f}]"
        )


def eval_spatial_ladder_nulls(
    by_fol: dict[str, list[list[list[str]]]],
    meta: dict[str, dict[str, str]],
    pme_map: dict[str, tuple[str, str, str]],
    vmap: dict[str, dict[str, str]],
    keep_sets: dict[str, set[str]],
    label: str,
    n_perm: int = 60,
    seed: int = SEED + 303,
) -> None:
    """
    Fast exact 60x within-section permutation tests for S2 (paragraph shuffle across folios)
    and S3/S4 (folio shuffle across leaves/bifolios) using precomputed integer ID bags.
    """
    rng = random.Random(seed)
    obs = compute_spatial_scale_ladder(by_fol, meta, pme_map, vmap, keep_sets, body_only=True)

    k0, k4 = keep_sets["V0_EXACT"], keep_sets["V4_CORE_ONLY"]
    m0, m4 = vmap["V0_EXACT"], vmap["V4_CORE_ONLY"]
    id0: dict[str, int] = {}
    id4: dict[str, int] = {}

    def gid(d: dict[str, int], k: str) -> int:
        v = d.get(k)
        if v is None:
            v = len(d) + 1
            d[k] = v
        return v

    # Precompute compact `(n_words, Counter(v0_id), Counter(v4_id))` per paragraph & per folio
    para_bags: dict[str, list[tuple[int, collections.Counter[int], collections.Counter[int]]]] = {}
    fol_bags: dict[str, tuple[int, collections.Counter[int], collections.Counter[int]]] = {}
    sec_fols: dict[str, list[str]] = collections.defaultdict(list)

    for f in sorted(by_fol):
        ps = [p[1:] for p in by_fol[f] if len(p) > 1]
        ps = [p for p in ps if p]
        if not ps:
            continue
        sec_fols[meta[f]["section"]].append(f)
        p_list = []
        fc0: collections.Counter[int] = collections.Counter()
        fc4: collections.Counter[int] = collections.Counter()
        fn = 0
        for p in ps:
            c0: collections.Counter[int] = collections.Counter()
            c4: collections.Counter[int] = collections.Counter()
            pn = 0
            for ln in p:
                for w in ln:
                    pn += 1
                    t0 = m0[w]
                    if t0 in k0:
                        c0[gid(id0, t0)] += 1
                    t4 = m4[w]
                    if t4 in k4:
                        c4[gid(id4, t4)] += 1
            p_list.append((pn, c0, c4))
            fn += pn
            fc0.update(c0)
            fc4.update(c4)
        para_bags[f] = p_list
        fol_bags[f] = (fn, fc0, fc4)

    def bag_triple(n: int, c0: collections.Counter[int], c4: collections.Counter[int]) -> tuple[int, int, int]:
        return (
            n * (n - 1) // 2,
            sum(v * (v - 1) // 2 for v in c0.values() if v >= 2),
            sum(v * (v - 1) // 2 for v in c4.values() if v >= 2),
        )

    def sum_bag_list(bags: list[tuple[int, collections.Counter[int], collections.Counter[int]]]) -> tuple[int, int, int]:
        tn = 0
        c0: collections.Counter[int] = collections.Counter()
        c4: collections.Counter[int] = collections.Counter()
        for n, a, b in bags:
            tn += n
            c0.update(a)
            c4.update(b)
        return bag_triple(tn, c0, c4)

    # Constant totals across within-section permutations: `para_sum` (for S2) and `sec_sum` (for S2/S3/S4)
    para_sum = [0, 0, 0]
    for p_list in para_bags.values():
        for n, c0, c4 in p_list:
            t, v0, v4 = bag_triple(n, c0, c4)
            para_sum[0] += t
            para_sum[1] += v0
            para_sum[2] += v4
    sec_sum = [0, 0, 0]
    for sec, fs in sec_fols.items():
        t, v0, v4 = sum_bag_list([fol_bags[f] for f in fs])
        sec_sum[0] += t
        sec_sum[1] += v0
        sec_sum[2] += v4

    # Test 1: S2_SAME_FOL_DIFF_PARA (permute paragraphs across folios within each section)
    s2_v0, s2_v4 = [], []
    for _ in range(n_perm):
        fol_tot = [0, 0, 0]
        bif_acc: dict[str, list[tuple[int, collections.Counter[int], collections.Counter[int]]]] = collections.defaultdict(list)
        for sec, fs in sec_fols.items():
            pool = [pb for f in fs for pb in para_bags[f]]
            rng.shuffle(pool)
            idx = 0
            for f in fs:
                k = len(para_bags[f])
                sub = pool[idx : idx + k]
                idx += k
                t, v0, v4 = sum_bag_list(sub)
                fol_tot[0] += t
                fol_tot[1] += v0
                fol_tot[2] += v4
                bif_acc[meta[f]["bifolio"]].extend(sub)
        bif_tot = [0, 0, 0]
        for b_list in bif_acc.values():
            t, v0, v4 = sum_bag_list(b_list)
            bif_tot[0] += t
            bif_tot[1] += v0
            bif_tot[2] += v4
        s2_t, s2_0, s2_4 = fol_tot[0] - para_sum[0], fol_tot[1] - para_sum[1], fol_tot[2] - para_sum[2]
        s5_t, s5_0, s5_4 = sec_sum[0] - bif_tot[0], sec_sum[1] - bif_tot[1], sec_sum[2] - bif_tot[2]
        s2_v0.append((s2_0 / max(1, s2_t)) / max(1e-12, s5_0 / max(1, s5_t)))
        s2_v4.append((s2_4 / max(1, s2_t)) / max(1e-12, s5_4 / max(1, s5_t)))

    # Test 2: S3 & S4 (permute folio labels within each section; `fol_sum` is invariant!)
    fol_sum_const = [0, 0, 0]
    for f, (n, c0, c4) in fol_bags.items():
        t, v0, v4 = bag_triple(n, c0, c4)
        fol_sum_const[0] += t
        fol_sum_const[1] += v0
        fol_sum_const[2] += v4
    s3_v4, s4_v4 = [], []
    for _ in range(n_perm):
        leaf_acc: dict[str, list[tuple[int, collections.Counter[int], collections.Counter[int]]]] = collections.defaultdict(list)
        bif_acc2: dict[str, list[tuple[int, collections.Counter[int], collections.Counter[int]]]] = collections.defaultdict(list)
        for sec, fs in sec_fols.items():
            perm_fs = list(fs)
            rng.shuffle(perm_fs)
            for f_orig, f_new in zip(fs, perm_fs):
                fb = fol_bags[f_orig]
                leaf_acc[meta[f_new]["leaf"]].append(fb)
                bif_acc2[meta[f_new]["bifolio"]].append(fb)
        leaf_tot = [0, 0, 0]
        for l_list in leaf_acc.values():
            t, v0, v4 = sum_bag_list(l_list)
            leaf_tot[0] += t
            leaf_tot[1] += v0
            leaf_tot[2] += v4
        bif_tot2 = [0, 0, 0]
        for b_list in bif_acc2.values():
            t, v0, v4 = sum_bag_list(b_list)
            bif_tot2[0] += t
            bif_tot2[1] += v0
            bif_tot2[2] += v4
        s3_t, s3_4 = leaf_tot[0] - fol_sum_const[0], leaf_tot[2] - fol_sum_const[2]
        s4_t, s4_4 = bif_tot2[0] - leaf_tot[0], bif_tot2[2] - leaf_tot[2]
        s5_t, s5_4 = sec_sum[0] - bif_tot2[0], sec_sum[2] - bif_tot2[2]
        s5_r4 = max(1e-12, s5_4 / max(1, s5_t))
        s3_v4.append((s3_4 / max(1, s3_t)) / s5_r4)
        s4_v4.append((s4_4 / max(1, s4_t)) / s5_r4)

    def fmt(obs_r: float, ns: list[float]) -> str:
        mu = statistics.fmean(ns)
        sd = statistics.stdev(ns) if len(ns) > 1 else 1e-9
        z = (obs_r - mu) / max(1e-9, sd)
        p = sum(1 for x in ns if x >= obs_r)
        return f"{obs_r:.3f}x vs {mu:.3f}x (z={z:+5.1f}, p={p:2d}/{n_perm})"

    ob = obs["S5_DIFF_BIF_SAME_SEC"]
    print(f"  [SPATIAL NULLS (60x): {label}]")
    print(
        f"    S2_SAME_FOL_DIFF_PARA | V0: {fmt(obs['S2_SAME_FOL_DIFF_PARA']['V0_rate']/ob['V0_rate'], s2_v0)} "
        f"| V4: {fmt(obs['S2_SAME_FOL_DIFF_PARA']['V4_rate']/ob['V4_rate'], s2_v4)}"
    )
    print(
        f"    S3_SAME_LEAF_RV       | V4: {fmt(obs['S3_SAME_LEAF_RV']['V4_rate']/ob['V4_rate'], s3_v4)} "
        f"| S4_SAME_BIF_DIFF_LEAF V4: {fmt(obs['S4_SAME_BIFOLIO_DIFF_LEAF']['V4_rate']/ob['V4_rate'], s4_v4)}"
    )


# ======================================================================================
# PART 2: 4 REVERSIBLE (200/200 RT) VARIABLE-LENGTH / ZIPF-HUFFMAN CONTINUOUS ENCODERS
# ======================================================================================

def build_binary_huffman(weights: dict[str, float]) -> tuple[dict[str, str], dict]:
    """
    Build a canonical prefix-free binary Huffman code from `symbol -> positive_weight`.
    Returns `(sym_to_bits, trie_root)` where `trie_root` is a nested `{0: ..., 1: ...}` dict
    whose leaves are symbol strings.
    """
    items = sorted(weights.items(), key=lambda kv: (kv[1], kv[0]))
    if len(items) == 1:
        sym = items[0][0]
        return {sym: "0"}, {"0": sym, "1": sym}
    heap: list[tuple[float, int, object]] = []
    uid = 0
    for sym, w in items:
        heapq.heappush(heap, (max(1e-12, float(w)), uid, sym))
        uid += 1
    while len(heap) > 1:
        w1, _, n1 = heapq.heappop(heap)
        w2, _, n2 = heapq.heappop(heap)
        heapq.heappush(heap, (w1 + w2, uid, (n1, n2)))
        uid += 1
    root = heap[0][2]

    sym_to_bits: dict[str, str] = {}

    def walk(node: object, pref: str) -> dict | str:
        if isinstance(node, str):
            sym_to_bits[node] = pref
            return node
        left, right = node  # type: ignore
        return {"0": walk(left, pref + "0"), "1": walk(right, pref + "1")}

    trie = walk(root, "")
    assert isinstance(trie, dict)
    return sym_to_bits, trie


def seam_state_8(w: str) -> str:
    """
    8 fine end-class seam states `E_{t-1}` capturing Currier B's exact `E -> P` boundary.
    """
    if not w:
        return "START"
    if w.endswith(("eedy", "edy", "ody", "dy")):
        return "DY"
    if w.endswith("y"):
        return "Y"
    if w.endswith(("aiin", "ain")):
        return "AIIN"
    if w.endswith("n"):
        return "N"
    if w.endswith("l"):
        return "L"
    if w.endswith("r"):
        return "R"
    if w.endswith("m"):
        return "M"
    return "O"


def train_fast_bpe_vocab(
    text: str,
    target_vocab: int = 5000,
    max_len: int = 8,
    train_chars: int = 120000,
) -> tuple[list[str], dict[str, int]]:
    """
    Build a fast, authentic variable-length BPE/substring dictionary (`1..max_len` chars)
    over a continuous Latin stream (crossing word boundaries; spaces kept when present in `text`).
    Always includes every 1-char symbol so greedy longest-match covers 100% of arbitrary strings.
    """
    sample = text[:train_chars]
    chars = sorted(set(sample))
    # Iterative BPE merges on chunked sequence (fast incremental pair counts via batch merges)
    seq = list(sample)
    vocab: list[str] = list(chars)
    vset: set[str] = set(vocab)

    while len(vocab) < target_vocab:
        pairs: collections.Counter[tuple[str, str]] = collections.Counter()
        for i in range(len(seq) - 1):
            a, b = seq[i], seq[i + 1]
            if len(a) + len(b) <= max_len:
                pairs[(a, b)] += 1
        if not pairs:
            break
        # Batch top non-overlapping merges per round for speed while remaining genuine BPE
        batch = []
        used_left: set[str] = set()
        used_right: set[str] = set()
        for (a, b), cnt in pairs.most_common(400):
            if cnt < 3:
                break
            ab = a + b
            if ab in vset:
                continue
            if a in used_right or b in used_left or a in used_left or b in used_right:
                continue
            batch.append((a, b, ab))
            used_left.add(a)
            used_right.add(b)
            if len(vocab) + len(batch) >= target_vocab or len(batch) >= 80:
                break
        if not batch:
            break
        merge_map = {(a, b): ab for a, b, ab in batch}
        for _, _, ab in batch:
            vset.add(ab)
            vocab.append(ab)
        new_seq: list[str] = []
        i = 0
        n = len(seq)
        while i < n:
            if i + 1 < n:
                ab = merge_map.get((seq[i], seq[i + 1]))
                if ab is not None:
                    new_seq.append(ab)
                    i += 2
                    continue
            new_seq.append(seq[i])
            i += 1
        seq = new_seq

    # Measure empirical greedy longest-match usage frequency on training slice to rank for Zipf!
    usage = collections.Counter()
    pos = 0
    n_s = len(sample)
    while pos < n_s:
        hit = sample[pos]
        end_max = min(n_s, pos + max_len)
        for L in range(end_max - pos, 1, -1):
            sub = sample[pos : pos + L]
            if sub in vset:
                hit = sub
                break
        usage[hit] += 1
        pos += len(hit)
    for c in chars:
        usage.setdefault(c, 1)
    ranked = [s for s, _ in usage.most_common()]
    for s in vocab:
        if s not in usage:
            ranked.append(s)
    return ranked, dict(usage)


class ZipfStreamLab:
    """
    Constructive zero-SAT lab implementing 4 strictly reversible (`200/200` RT) variable-length /
    Zipf-Huffman continuous-stream encoders over authentic 15th-century Latin (`Egerton 747`,
    `Trotula`, `De Balneis`), evaluated against Currier B (`ZL`, `IT`).
    """

    def __init__(
        self,
        b_by_fol: dict[str, list[list[list[str]]]],
        lat_cont: str,
        lat_spaced: str,
    ):
        self.lat_cont = lat_cont
        self.lat_spaced = lat_spaced

        # Empirical Currier B Zipf vocabulary & seam-conditioned transitions (`B_ZL`)
        wc: collections.Counter[str] = collections.Counter()
        trans_wc: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
        for ps in b_by_fol.values():
            for p in ps:
                for ln in p:
                    st = "START"
                    for w in ln:
                        wc[w] += 1
                        trans_wc[st][w] += 1
                        st = seam_state_8(w)

        self.b_zipf_words = [w for w, _ in wc.most_common()]
        self.b_wc = wc

        # ------------------------------------------------------------------
        # MODEL 1: `HUFF_STATIC_BPE` (continuous Latin, no spaces, 1..8 chars -> B Zipf)
        # ------------------------------------------------------------------
        target_v1 = min(5200, len(self.b_zipf_words))
        bpe1_ranked, _ = train_fast_bpe_vocab(lat_cont, target_vocab=target_v1, max_len=8, train_chars=140000)
        bpe1_ranked = bpe1_ranked[:target_v1]
        self.bpe1_set = set(bpe1_ranked)
        self.bpe1_fwd = {sub: self.b_zipf_words[i] for i, sub in enumerate(bpe1_ranked)}
        self.bpe1_inv = {w: sub for sub, w in self.bpe1_fwd.items()}

        # ------------------------------------------------------------------
        # MODEL 4: `ZIPF_HUFF_CROSS_BOUNDARY_WORDS` (explicit `' '` inside Latin stream!)
        # ------------------------------------------------------------------
        target_v4 = min(5200, len(self.b_zipf_words))
        bpe4_ranked, _ = train_fast_bpe_vocab(lat_spaced, target_vocab=target_v4, max_len=8, train_chars=160000)
        bpe4_ranked = bpe4_ranked[:target_v4]
        self.bpe4_set = set(bpe4_ranked)
        self.bpe4_fwd = {sub: self.b_zipf_words[i] for i, sub in enumerate(bpe4_ranked)}
        self.bpe4_inv = {w: sub for sub, w in self.bpe4_fwd.items()}

        # ------------------------------------------------------------------
        # Shared authentic 15th-c Latin char-Huffman coder (`a..z` + `EOF`)
        # ------------------------------------------------------------------
        ch_counts = collections.Counter(lat_cont[:200000])
        ch_weights = {ch: float(cnt) for ch, cnt in ch_counts.items()}
        ch_weights["<EOF>"] = 1.0
        self.lat_c2b, self.lat_trie = build_binary_huffman(ch_weights)

        # ------------------------------------------------------------------
        # MODEL 2: `ZIPF_HUFF_SEAM_STATE` (8 seam states, prefix-free Huffman on P_B(w | state))
        # ------------------------------------------------------------------
        self.seam_states = ("START", "DY", "Y", "AIIN", "N", "L", "R", "M", "O")
        self.m2_w2b: dict[str, dict[str, str]] = {}
        self.m2_trie: dict[str, dict] = {}
        for st in self.seam_states:
            c_st = trans_wc[st]
            # Exact empirical counts for seam-compatible words in state `st` (smoothing only 0.05 on top-300 B words)
            weights: dict[str, float] = {w: float(cnt) for w, cnt in c_st.items() if cnt >= 1}
            if len(weights) < 40:
                for w, cnt in wc.most_common(400):
                    weights[w] = weights.get(w, 0.0) + 0.05 * cnt
            w2b, tr = build_binary_huffman(weights)
            self.m2_w2b[st] = w2b
            self.m2_trie[st] = tr

        # ------------------------------------------------------------------
        # MODEL 3: `ZIPF_HUFF_PME_FACTORED` (factored 2-stage P(seam) + M + E|M wheel, 0% CANON_A leak)
        # ------------------------------------------------------------------
        p_by_st: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
        m_counts: collections.Counter[str] = collections.Counter()
        e_by_m: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
        e_global: collections.Counter[str] = collections.Counter()

        # Restrict to clean canonical P, M, E where `canon_pme_split(p+m+e, "CANON_A") == (p, m, e)` ALWAYS!
        p_pool = ("", "qo", "o", "y", "d", "l", "r", "s")
        e_pool = (
            "eedy", "edy", "ody", "dy", "eey", "ey", "y",
            "aiin", "ain", "air", "iin", "in",
            "ol", "al", "l", "or", "ar", "r", "am", "om",
        )
        e_pool_set = set(e_pool)
        bad_bench = re.compile(r"(ch|sh)c[ktpf]h")

        def clean_m_ok(m: str) -> bool:
            if not m or bad_bench.search(m):
                return False
            toks = tokenize_canon(m)
            if not toks or toks[0] in P_CANON_A or toks[0] in VOWEL_TOKS:
                return False
            if toks[0].startswith("h"):
                return False
            # Verify 0% boundary leak across ALL 8 prefixes x ALL 20 endings!
            for p_chk in p_pool:
                for e_chk in e_pool:
                    if canon_pme_split(p_chk + m + e_chk, "CANON_A") != (p_chk, m, e_chk):
                        return False
            return True

        valid_m_cache: dict[str, bool] = {}
        for ps in b_by_fol.values():
            for p in ps:
                for ln in p:
                    st = "START"
                    for w in ln:
                        pr, m, en = canon_pme_split(w, "CANON_A")
                        if pr in p_pool:
                            p_by_st[st][pr] += 1
                        if en in e_pool_set:
                            e_global[en] += 1
                        ok = valid_m_cache.get(m)
                        if ok is None:
                            ok = clean_m_ok(m)
                            valid_m_cache[m] = ok
                        if ok and en in e_pool_set:
                            m_counts[m] += 1
                            e_by_m[m][en] += 1
                        st = seam_state_8(w)

        # Compact wheel-sized core table: top 350 clean canonical cores
        self.m3_cores = [m for m, _ in m_counts.most_common(350)]
        # Full round-trip sanity check across sample (P, M, E) triples
        for pr in p_pool:
            for m in self.m3_cores[:30]:
                for en in e_pool:
                    assert canon_pme_split(pr + m + en, "CANON_A") == (pr, m, en), (pr, m, en)

        self.m3_p_w2b: dict[str, dict[str, str]] = {}
        self.m3_p_trie: dict[str, dict] = {}
        for st in self.seam_states:
            pw = {pr: float(p_by_st[st].get(pr, 0)) + 0.5 for pr in p_pool}
            w2b, tr = build_binary_huffman(pw)
            self.m3_p_w2b[st] = w2b
            self.m3_p_trie[st] = tr

        mw = {m: float(m_counts[m]) for m in self.m3_cores}
        self.m3_m_w2b, self.m3_m_trie = build_binary_huffman(mw)

        self.m3_e_w2b: dict[str, dict[str, str]] = {}
        self.m3_e_trie: dict[str, dict] = {}
        tot_eg = sum(e_global.values())
        for m in self.m3_cores:
            cm = e_by_m[m]
            # Preserve genuine M -> E coupling (`inMI`) while keeping all endings reachable
            ew = {en: float(cm.get(en, 0)) + 0.25 * (e_global[en] / max(1, tot_eg)) for en in e_pool}
            w2b, tr = build_binary_huffman(ew)
            self.m3_e_w2b[m] = w2b
            self.m3_e_trie[m] = tr

    # --- Latin char-Huffman bit helpers ---
    def _lat_to_bits(self, text: str) -> str:
        c2b = self.lat_c2b
        return "".join(c2b[ch] for ch in text) + c2b["<EOF>"]

    def _bits_to_lat(self, bits: str) -> str:
        out: list[str] = []
        node: dict | str = self.lat_trie
        for b in bits:
            node = node[b]  # type: ignore
            if isinstance(node, str):
                if node == "<EOF>":
                    break
                out.append(node)
                node = self.lat_trie
        return "".join(out)

    # --- Model 1: HUFF_STATIC_BPE ---
    def enc_bpe1(self, text: str) -> list[str]:
        out: list[str] = []
        pos = 0
        n = len(text)
        bset = self.bpe1_set
        fwd = self.bpe1_fwd
        while pos < n:
            hit = text[pos]
            end_max = min(n, pos + 8)
            for L in range(end_max - pos, 1, -1):
                sub = text[pos : pos + L]
                if sub in bset:
                    hit = sub
                    break
            out.append(fwd[hit])
            pos += len(hit)
        return out

    def dec_bpe1(self, toks: list[str]) -> str:
        inv = self.bpe1_inv
        return "".join(inv[w] for w in toks)

    # --- Model 4: ZIPF_HUFF_CROSS_BOUNDARY_WORDS ---
    def enc_bpe4(self, text: str) -> list[str]:
        out: list[str] = []
        pos = 0
        n = len(text)
        bset = self.bpe4_set
        fwd = self.bpe4_fwd
        while pos < n:
            hit = text[pos]
            end_max = min(n, pos + 8)
            for L in range(end_max - pos, 1, -1):
                sub = text[pos : pos + L]
                if sub in bset:
                    hit = sub
                    break
            out.append(fwd[hit])
            pos += len(hit)
        return out

    def dec_bpe4(self, toks: list[str]) -> str:
        inv = self.bpe4_inv
        return "".join(inv[w] for w in toks)

    # --- Model 2: ZIPF_HUFF_SEAM_STATE ---
    def enc_seam_huff(self, text: str) -> list[str]:
        bits = self._lat_to_bits(text)
        out: list[str] = []
        st = "START"
        idx = 0
        n = len(bits)
        while idx < n:
            node: dict | str = self.m2_trie[st]
            while isinstance(node, dict):
                b = bits[idx] if idx < n else "0"
                idx += 1
                node = node[b]
            out.append(node)
            st = seam_state_8(node)
        return out

    def dec_seam_huff(self, toks: list[str]) -> str:
        st = "START"
        parts: list[str] = []
        for w in toks:
            parts.append(self.m2_w2b[st][w])
            st = seam_state_8(w)
        return self._bits_to_lat("".join(parts))

    # --- Model 3: ZIPF_HUFF_PME_FACTORED ---
    def enc_pme_factored(self, text: str) -> list[str]:
        bits = self._lat_to_bits(text)
        out: list[str] = []
        st = "START"
        idx = 0
        n = len(bits)
        while idx < n:
            node: dict | str = self.m3_p_trie[st]
            while isinstance(node, dict):
                b = bits[idx] if idx < n else "0"
                idx += 1
                node = node[b]
            pr = node

            node = self.m3_m_trie
            while isinstance(node, dict):
                b = bits[idx] if idx < n else "0"
                idx += 1
                node = node[b]
            m = node

            node = self.m3_e_trie[m]
            while isinstance(node, dict):
                b = bits[idx] if idx < n else "0"
                idx += 1
                node = node[b]
            en = node

            w = pr + m + en
            out.append(w)
            st = seam_state_8(w)
        return out

    def dec_pme_factored(self, toks: list[str]) -> str:
        st = "START"
        parts: list[str] = []
        for w in toks:
            pr, m, en = canon_pme_split(w, "CANON_A")
            parts.append(self.m3_p_w2b[st][pr])
            parts.append(self.m3_m_w2b[m])
            parts.append(self.m3_e_w2b[m][en])
            st = seam_state_8(w)
        return self._bits_to_lat("".join(parts))

    def verify_rt(self, n_msg: int = 200) -> None:
        print("\n=== PART 2.1: ROUND-TRIP VERIFICATION (200/200 AUTHENTIC 15th-c LATIN SAMPLES EACH) ===")
        msgs_cont = [self.lat_cont[i * 55 : (i + 1) * 55] for i in range(n_msg)]
        msgs_spaced = [self.lat_spaced[i * 65 : (i + 1) * 65] for i in range(n_msg)]
        for name, enc_fn, dec_fn, msgs in (
            ("HUFF_STATIC_BPE", self.enc_bpe1, self.dec_bpe1, msgs_cont),
            ("ZIPF_HUFF_SEAM_STATE", self.enc_seam_huff, self.dec_seam_huff, msgs_cont),
            ("ZIPF_HUFF_PME_FACTORED", self.enc_pme_factored, self.dec_pme_factored, msgs_cont),
            ("ZIPF_HUFF_CROSS_BOUNDARY", self.enc_bpe4, self.dec_bpe4, msgs_spaced),
        ):
            ok, tot = harness.verify_round_trip(enc_fn, dec_fn, msgs)
            sample = enc_fn(msgs[0])[:6]
            print(f"  {name:<26}: {ok}/{tot} EXACT RT | sample={sample}")

    def generate_corpus(
        self,
        b_by_fol: dict[str, list[list[list[str]]]],
        mode: str,
    ) -> tuple[dict[str, list[list[list[str]]]], dict[str, float]]:
        """
        Encode continuous authentic 15th-century Latin sequentially across Currier B's exact
        `(folio, paragraph, line_len)` geometry (resetting seam state `START` at each line start,
        matching Currier B's line-start geometry, while keeping the Latin stream continuous!).
        """
        # Prepare continuous stream chunks cleanly matched to total token count (~30k tokens)
        tot_toks = sum(len(ln) for ps in b_by_fol.values() for p in ps for ln in p)
        if mode == "HUFF_STATIC_BPE":
            # Stream continuous Latin through BPE1 until we have >= tot_toks
            toks_all: list[str] = []
            pos = 0
            src = self.lat_cont
            n_src = len(src)
            while len(toks_all) < tot_toks:
                hit = src[pos]
                end_max = min(n_src, pos + 8)
                for L in range(end_max - pos, 1, -1):
                    sub = src[pos : pos + L]
                    if sub in self.bpe1_set:
                        hit = sub
                        break
                toks_all.append(self.bpe1_fwd[hit])
                pos += len(hit)
                if pos >= n_src:
                    pos = 0
            chars_used = sum(len(self.bpe1_inv[w]) for w in toks_all[:tot_toks])
            stats = {"chars_per_tok": chars_used / max(1, tot_toks), "space_cross_pct": 0.0}
        elif mode == "ZIPF_HUFF_CROSS_BOUNDARY":
            toks_all = []
            pos = 0
            src = self.lat_spaced
            n_src = len(src)
            while len(toks_all) < tot_toks:
                hit = src[pos]
                end_max = min(n_src, pos + 8)
                for L in range(end_max - pos, 1, -1):
                    sub = src[pos : pos + L]
                    if sub in self.bpe4_set:
                        hit = sub
                        break
                toks_all.append(self.bpe4_fwd[hit])
                pos += len(hit)
                if pos >= n_src:
                    pos = 0
            used_subs = [self.bpe4_inv[w] for w in toks_all[:tot_toks]]
            chars_used = sum(len(s) for s in used_subs)
            n_space_in = sum(1 for s in used_subs if " " in s)
            n_space_mid = sum(1 for s in used_subs if " " in s[1:-1])
            stats = {
                "chars_per_tok": chars_used / max(1, tot_toks),
                "space_any_pct": 100.0 * n_space_in / max(1, tot_toks),
                "space_mid_pct": 100.0 * n_space_mid / max(1, tot_toks),
            }
        elif mode in ("ZIPF_HUFF_SEAM_STATE", "ZIPF_HUFF_PME_FACTORED"):
            # Continuous un-whitened char-Huffman bitstream over authentic 15th-c Latin
            bits_list = [self.lat_c2b[ch] for ch in self.lat_cont[:180000]]
            bits = "".join(bits_list)
            nb = len(bits)
            bpos = 0
            out_corp: dict[str, list[list[list[str]]]] = {}
            emitted = 0
            for fol, paras in sorted(b_by_fol.items()):
                f_ps = []
                for p in paras:
                    p_lns = []
                    for ln in p:
                        row: list[str] = []
                        st = "START"
                        for _ in range(len(ln)):
                            if mode == "ZIPF_HUFF_SEAM_STATE":
                                node: dict | str = self.m2_trie[st]
                                while isinstance(node, dict):
                                    b = bits[bpos % nb]
                                    bpos += 1
                                    node = node[b]
                                w = node
                            else:
                                node = self.m3_p_trie[st]
                                while isinstance(node, dict):
                                    b = bits[bpos % nb]
                                    bpos += 1
                                    node = node[b]
                                pr = node
                                node = self.m3_m_trie
                                while isinstance(node, dict):
                                    b = bits[bpos % nb]
                                    bpos += 1
                                    node = node[b]
                                m = node
                                node = self.m3_e_trie[m]
                                while isinstance(node, dict):
                                    b = bits[bpos % nb]
                                    bpos += 1
                                    node = node[b]
                                en = node
                                w = pr + m + en
                            row.append(w)
                            st = seam_state_8(w)
                            emitted += 1
                        p_lns.append(row)
                    f_ps.append(p_lns)
                out_corp[fol] = f_ps
            avg_b_per_ch = len(bits) / 180000.0
            stats = {
                "bits_per_tok": bpos / max(1, emitted),
                "chars_per_tok": (bpos / avg_b_per_ch) / max(1, emitted),
            }
            return out_corp, stats
        else:
            raise ValueError(mode)

        # Pack sequential token stream into exact Currier B `(folio, para, line)` geometry
        out_corp = {}
        idx = 0
        for fol, paras in sorted(b_by_fol.items()):
            f_ps = []
            for p in paras:
                p_lns = []
                for ln in p:
                    L = len(ln)
                    p_lns.append(toks_all[idx : idx + L])
                    idx += L
                f_ps.append(p_lns)
            out_corp[fol] = f_ps
        return out_corp, stats


# ======================================================================================
# 9-WALL BENCHMARK + CRYPTANALYTIC DISTINGUISHABILITY (MI_lag1, MI_lag2, K3, STEP4)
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


def eval_cryptanalytic_distinguishability(
    by_fol: dict[str, list[list[list[str]]]],
    label: str,
) -> dict[str, float]:
    """
    Measure direct cryptanalytic distinguishability vs real Currier B:
      - `MI_lag1_c` and `MI_lag2_c`: canonical core-class mutual information at lag 1 & lag 2 (mbit),
        subtracting within-folio shuffled null bias (Miller-Madow-free exact empirical excess!).
      - `K3` (2-word bigram continuation sync ratio) and `STEP4` (3-word sync hits) via `probes`.
    """
    rng = random.Random(SEED + (hash(label) & 0xFFFF))
    all_raw = {w for ps in by_fol.values() for p in ps for ln in p for w in ln}
    # Map each word to top-60 canonical core or 'RARE' so MI has low finite-sample bias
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


def main() -> None:
    t0 = time.time()
    print("=== ASTROLAB LAB W4: CANONICAL sh-INTACT RE-VERIFICATION (#679) & ZIPF-HUFFMAN STREAM CODEBOOKS ===")
    run_canonical_unit_tests()

    b_zl, meta_zl = load_b_paras_and_meta("zl")
    b_it, meta_it = load_b_paras_and_meta("it")
    lat_words, lat_cont, lat_spaced = load_authentic_latin_texts()
    print(
        f"Loaded B_ZL={len(b_zl)} fols, B_IT={len(b_it)} fols, "
        f"authentic 15th-c Latin={len(lat_words)} words ({len(lat_cont)} chars cont / {len(lat_spaced)} spaced)"
    )

    # ------------------------------------------------------------------
    # PART 1: CANONICAL sh-INTACT RE-VERIFICATION OF core-demasking-raises-paraburst
    # ------------------------------------------------------------------
    print("\n" + "=" * 105)
    print("=== PART 1: CANONICAL sh-INTACT RE-VERIFICATION (`OLD_BUGGY` vs `CANON_A` vs `CANON_B`, 60x NULLS) ===")
    for rname, corp, meta in (("CURRIER_B_ZL", b_zl, meta_zl), ("CURRIER_B_IT", b_it, meta_it)):
        print(f"\n--- {rname} ---")
        for sname in ("OLD_BUGGY", "CANON_A", "CANON_B"):
            pme_map, vmap, ksets, h_cnt = build_pme_and_keep_sets(corp, sname)
            print(f"\n  >>> {rname} / {sname} (h-headed core tokens across corpus = {h_cnt})")
            eval_unif_and_vert_nulls(corp, pme_map, vmap, ksets, f"{rname} {sname}", n_perm=60)
            audit_top15_cores_and_directionality(corp, pme_map, ksets["V4_CORE_ONLY"], f"{rname} {sname}", n_flip=500)
            if sname in ("CANON_A", "CANON_B"):
                lad = compute_spatial_scale_ladder(corp, meta, pme_map, vmap, ksets, body_only=True)
                print_spatial_ladder(f"{rname} {sname} ALL_B BODY_ONLY", lad, show_s6=True)
                eval_spatial_ladder_nulls(corp, meta, pme_map, vmap, ksets, f"{rname} {sname}", n_perm=60)

    # ------------------------------------------------------------------
    # PART 2: 4 REVERSIBLE (200/200 RT) VARIABLE-LENGTH / ZIPF-HUFFMAN STREAM ENCODERS
    # ------------------------------------------------------------------
    print("\n" + "=" * 105)
    print("=== PART 2: 4 REVERSIBLE (200/200 RT) CONTINUOUS-STREAM 15th-c LATIN CODEBOOKS ===")
    lab = ZipfStreamLab(b_zl, lat_cont, lat_spaced)
    lab.verify_rt(n_msg=200)

    modes = (
        "HUFF_STATIC_BPE",
        "ZIPF_HUFF_SEAM_STATE",
        "ZIPF_HUFF_PME_FACTORED",
        "ZIPF_HUFF_CROSS_BOUNDARY",
    )
    syn_models: dict[str, dict[str, list[list[list[str]]]]] = {}
    for mode in modes:
        corp, st = lab.generate_corpus(b_zl, mode)
        syn_models[mode] = corp
        print(f"  Generated {mode:<26}: {st}")

    print("\n=== PART 2.2: 9-WALL ENVELOPE + E->P SEAM (REAL B vs 4 CONTINUOUS-STREAM LATIN ENCODERS) ===")
    eval_9_walls(b_zl, "REAL_CURRIER_B_ZL", n_perm=20)
    eval_9_walls(b_it, "REAL_CURRIER_B_IT", n_perm=20)
    for mode in modes:
        eval_9_walls(syn_models[mode], mode, n_perm=20)

    print("\n=== PART 2.3: DIRECT CRYPTANALYTIC DISTINGUISHABILITY (coreMI_lag1/lag2, K3, STEP4) ===")
    eval_cryptanalytic_distinguishability(b_zl, "REAL_CURRIER_B_ZL")
    eval_cryptanalytic_distinguishability(b_it, "REAL_CURRIER_B_IT")
    for mode in modes:
        eval_cryptanalytic_distinguishability(syn_models[mode], mode)

    print("\n=== PART 2.4: CANONICAL (CANON_A) BODY_ONLY LAG>=3 V0/V4/V5 & 4-WAY PROFILE ===")
    for mode in modes:
        corp = syn_models[mode]
        pme_m, vm, ks, _ = build_pme_and_keep_sets(corp, "CANON_A")
        eval_unif_and_vert_nulls(corp, pme_m, vm, ks, f"{mode} CANON_A", n_perm=30)

    print("\n=== PART 2.5: CANONICAL (CANON_A) 6-LEVEL SPATIAL SCALE LADDER (S1..S6, BODY_ONLY) ===")
    for mode in modes:
        corp = syn_models[mode]
        pme_m, vm, ks, _ = build_pme_and_keep_sets(corp, "CANON_A")
        lad_m = compute_spatial_scale_ladder(corp, meta_zl, pme_m, vm, ks, body_only=True)
        print_spatial_ladder(f"{mode} CANON_A BODY_ONLY", lad_m, show_s6=True)

    print(f"\nDone in {time.time() - t0:.1f}s.")


if __name__ == "__main__":
    main()
