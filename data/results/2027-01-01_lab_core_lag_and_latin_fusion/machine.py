#!/usr/bin/env python3
"""
Two-part zero-SAT constructive & forensic study on Currier B (`ZL`, `IT`) and authentic
15th-century Latin (`Egerton 747`, `Trotula`, `De Balneis`):

Part 1: Distance, Section & Hand Anatomy of `core-demasking-raises-paraburst`
  - Uses exact W1 `morph_pme_split` (unpacked forced `bench_state` first) and `V0..V5` views
    on `ZL` and `IT` prose (`P*`, both `ALL` and `BODY_ONLY pl[1:]`) with `60x` matched
    within-folio paragraph-shuffled nulls preserving exact line lengths & paragraph shapes.
  - Stratifies `V0_EXACT` vs `V4_CORE_ONLY` / `V5_STRIP_PE_RARE` and the 4-way slot split
    (`EXACT`, `DIFF_P`, `DIFF_E`, `DIFF_PE`) by line distance inside the paragraph:
      `lag = 0` (`d = 1..2` adjacent vs `d >= 3` same-line), `lag = 1`, `lag >= 2`, `lag >= 3`.
  - Stratifies overall & strictly `lag >= 2` by section (`HERBAL_B, BALNEO, PHARMA_COSMO, STARS`),
    Davis Hand (`H2, H3, H5` + note on 1-folio `H4/H-`), and blind `ODD` vs `EVEN` folio split.
  - Audits the driving rare cores at `lag >= 2` (morphological surface variants of the same core vs
    sub-root / collapsed-gallows families vs distinct rare cores) and measures 20x 2-opt `XFolComp`
    across `V0, V2, V4, V5` on `ZL` & `IT`.

Part 2: Reversible 15th-Century Latin `Function-Word(P) + Content-Stem(M) + Inflection(E)` Fusion
        & Medieval Contraction Encoders (3 strictly `200/200` RT + 1 `LOSSY_UPPER_BOUND`)
  1. `FUSE_PREP_STEM_END` (`200/200` RT): absorbs a preceding high-frequency Latin function word
     into `P` (+ tier bit in `E`), maps content stem -> `M`, inflectional suffix -> `E`.
  2. `FUSE_SEAM_GATED` (`200/200` RT): same reversible fusion PLUS reversible seam-disciplined
     `P` bijection conditioned on previous word's ending `E_{t-1}` (`-y` -> `qo/o/ol`, non-`-y` ->
     bare/`o/d/s/l`), cleanly injecting Currier B's asymmetric `E -> P` seam.
  3. `FUSE_ABBREV_REV` (`200/200` RT): medieval Latin *abbreviatio per contractionem* (`init+2cons`
     compact consonant-skeleton core table in `M` with up to 3 stems sharing one core, disambiguated
     reversibly in `E` + `P(func)`).
  4. `LOSSY_ABBREV_BOUND` (explicitly `LOSSY_UPPER_BOUND`, non-RT context-resolved): pure medieval
     consonant contraction colliding ~3.5 Latin stems per core `M` (`init+2cons`, plus a tight
     `LOSSY_ABBREV_TIGHT` `skel2` comparison matching Currier B's `~500` core count) + reversible
     `P(func)` & `E(infl)`.

  Evaluates ALL encoders on all 9 Currier B walls (`h2, TTR1k, Hapax, H(W), inMI, R3, XFolComp,
  PB_ex, PB_bd, IB`, plus `E->P / P->E` seam ratio) AND the exact `V0..V5` + `lag=0/1/>=2/>=3`
  de-masking & 4-way slot profile side-by-side with Part 1's real Currier B numbers.

Run from worktree or lab root:
  timeout --foreground -s KILL 90 ~/astrolab_lab/.venv/bin/python3 -u \\
    runs/neon_astrolab/2027-01-01_core_lag_and_latin_fusion/machine.py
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

SEED = 20270101 + 29

FINE_ENDS = (
    "eedy", "edy", "ody", "dy", "ey", "y",
    "aiin", "ain", "iin", "in",
    "ol", "al", "l",
    "or", "ar", "r",
    "am", "om", "s",
)

P8 = ("", "qo", "o", "y", "ol", "d", "s", "l")

# Top-15 authentic Latin function words in Egerton 747 + Trotula + De Balneis (23.1% of all tokens)
FUNC_15 = (
    "et", "in", "est", "cum", "de", "ad", "contra",
    "ex", "vel", "quod", "si", "per", "non", "autem", "ut",
)
# Top-7 subset (17.9% of all tokens) for 3-rank reversible abbreviation disambiguation
FUNC_7 = FUNC_15[:7]

# Top-8 inflectional endings + "" = 9 classes (73.8% direct match; deterministic longest-match split)
LATIN_ENDS_9 = ("um", "is", "em", "us", "a", "e", "o", "i")
LATIN_END_LIST_9 = ("", "a", "e", "um", "o", "i", "is", "em", "us")

# Top-5 inflectional endings + "" = 6 classes for 3-way disambiguated contraction (`3 * 6 = 18 <= 19 FINE_ENDS`)
LATIN_ENDS_6 = ("um", "is", "a", "e", "o")
LATIN_END_LIST_6 = ("", "a", "e", "um", "o", "is")

# 18 canonical `FINE_ENDS` split into 2 tiers x 9 (or 3 tiers x 6) — 100% inside `FINE_ENDS`
ENDS_TIER0_9 = ("edy", "eedy", "ey", "aiin", "ain", "ol", "ar", "al", "or")
ENDS_TIER1_9 = ("ody", "dy", "y", "iin", "in", "am", "om", "l", "r")

ENDS_RANK0_6 = ("edy", "eedy", "ey", "aiin", "ol", "ar")
ENDS_RANK1_6 = ("ain", "al", "or", "ody", "dy", "y")
ENDS_RANK2_6 = ("iin", "in", "am", "om", "l", "r")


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
    """Exact W1 `P | M | E` morphological splitter (unpacked `bench_state` first)."""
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


def load_b_paras_and_meta(reading: str) -> tuple[dict[str, list[list[list[str]]]], dict[str, dict[str, str]]]:
    harness.attach_voynich_box()
    from box import sources  # type: ignore

    b = harness.load_b(reading)
    pages = [p for p in sources.pages(reading, language="B", kind="P") if p.name != "f57v"]
    hand_map = {p.name: (f"H{p.hand}" if str(p.hand).isdigit() else "H-") for p in pages}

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

    fols_sorted = sorted(out.keys())
    odd_set = {f for i, f in enumerate(fols_sorted) if i % 2 == 0}
    meta = {
        f: {
            "section": detailed_section(f),
            "hand": hand_map.get(f, "H-"),
            "oe": "ODD" if f in odd_set else "EVEN",
        }
        for f in fols_sorted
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


def latin_skel_init2cons(stem: str) -> str:
    """Classical medieval Latin contraction skeleton: initial letter + next 2 consonants."""
    cs = [ch for ch in stem[1:] if ch not in "aeiouy"]
    return stem[0] + "".join(cs[:2])


def latin_skel_tight2(stem: str) -> str:
    """Tighter 2-consonant skeleton (matching Currier B's ~500 core count)."""
    cs = [ch for ch in stem[1:] if ch not in "aeiouy"]
    return stem[0] + (cs[0] if cs else (stem[1] if len(stem) > 1 else ""))


# ======================================================================================
# PART 1: DISTANCE (LAG), SECTION, HAND, ODD/EVEN, ROOT-DERIVATIVE & XFOL ANATOMY
# ======================================================================================

LAG_BUCKETS = ("ALL", "L0_ADJ12", "L0_FAR3P", "LAG1", "LAG_GE2", "LAG_GE3")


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


def eval_lag_and_4way_anatomy(
    by_fol: dict[str, list[list[list[str]]]],
    vmap: dict[str, dict[str, str]],
    keep_sets: dict[str, set[str]],
    n_perm: int = 60,
    seed: int = SEED + 101,
    body_only: bool = False,
) -> dict[str, dict]:
    """
    Fast exact line-lag stratification (`ALL, L0_ADJ12, L0_FAR3P, LAG1, LAG_GE2, LAG_GE3`)
    for `V0_EXACT`, `V4_CORE_ONLY`, `V5_STRIP_PE_RARE` AND 4-way slot split (`EXACT, DIFF_P,
    DIFF_E, DIFF_PE`) on `V4_CORE_ONLY`, under `n_perm` matched within-folio paragraph shuffles
    preserving exact paragraph & line lengths.
    """
    rng = random.Random(seed)
    all_raw = {w for ps in by_fol.values() for p in ps for ln in p for w in ln}
    pme_map = {w: morph_pme_split(w) for w in all_raw}

    # Assign compact integer IDs for speed inside 60x permutation loops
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

    # Compact per-word tuple: `(v0_k, v4_k, v5_k, raw_id, p_k, e_k)` (0 = filtered out)
    tok_pack: dict[str, tuple[int, int, int, int, int, int]] = {}
    k0, k4, k5 = keep_sets["V0_EXACT"], keep_sets["V4_CORE_ONLY"], keep_sets["V5_STRIP_PE_RARE"]
    m0, m4, m5 = vmap["V0_EXACT"], vmap["V4_CORE_ONLY"], vmap["V5_STRIP_PE_RARE"]
    for w in all_raw:
        t0 = m0[w]
        t4 = m4[w]
        t5 = m5[w]
        pr, _, en = pme_map[w]
        tok_pack[w] = (
            gid(v0_id, t0) if t0 in k0 else 0,
            gid(v4_id, t4) if t4 in k4 else 0,
            gid(v5_id, t5) if t5 in k5 else 0,
            gid(w_id, w),
            gid(p_id, pr),
            gid(e_id, en),
        )

    # Precompute folio layouts: list of `(fol, para_line_shapes, flat_tokens)`
    # Only folios with >= 2 non-empty paragraphs contribute (matching W1 exact definition!)
    fol_data = []
    for fol in sorted(by_fol):
        raw_ps = by_fol[fol]
        ps = [p[1:] for p in raw_ps if len(p) > 1] if body_only else raw_ps
        ps = [p for p in ps if p]
        if len(ps) < 2:
            continue
        shapes = [[len(ln) for ln in p] for p in ps]
        flat = [tok_pack[w] for p in ps for ln in p for w in ln]
        fol_data.append((fol, shapes, flat))

    def measure_once(
        corpus_items: list[tuple[list[list[int]], list[tuple[int, int, int, int, int, int]]]]
    ) -> tuple[dict[str, list[int]], list[list[int]]]:
        # counts[view][bucket_idx] for view in ("V0", "V4", "V5")
        # s4[bucket_idx][slot_idx] for V4 4-way: 0=EXACT, 1=DIFF_P, 2=DIFF_E, 3=DIFF_PE
        c0 = [0] * 6
        c4 = [0] * 6
        c5 = [0] * 6
        s4 = [[0, 0, 0, 0] for _ in range(6)]

        for shapes, flat in corpus_items:
            pos = 0
            for l_lens in shapes:
                g0: dict[int, list[tuple[int, int]]] = {}
                g4: dict[int, list[tuple[int, int, int, int, int]]] = {}
                g5: dict[int, list[tuple[int, int]]] = {}
                for li, L in enumerate(l_lens):
                    for wi in range(L):
                        a0, a4, a5, aw, ap, ae = flat[pos]
                        pos += 1
                        if a0:
                            lst = g0.get(a0)
                            if lst is None:
                                g0[a0] = [(li, wi)]
                            else:
                                lst.append((li, wi))
                        if a4:
                            lst4 = g4.get(a4)
                            if lst4 is None:
                                g4[a4] = [(li, wi, aw, ap, ae)]
                            else:
                                lst4.append((li, wi, aw, ap, ae))
                        if a5:
                            lst5 = g5.get(a5)
                            if lst5 is None:
                                g5[a5] = [(li, wi)]
                            else:
                                lst5.append((li, wi))

                for lst in g0.values():
                    k = len(lst)
                    if k < 2:
                        continue
                    for i in range(k):
                        li1, wi1 = lst[i]
                        for j in range(i + 1, k):
                            li2, wi2 = lst[j]
                            lag = li2 - li1
                            c0[0] += 1
                            if lag == 0:
                                if wi2 - wi1 <= 2:
                                    c0[1] += 1
                                else:
                                    c0[2] += 1
                            elif lag == 1:
                                c0[3] += 1
                            else:
                                c0[4] += 1
                                if lag >= 3:
                                    c0[5] += 1

                for lst4 in g4.values():
                    k = len(lst4)
                    if k < 2:
                        continue
                    for i in range(k):
                        li1, wi1, aw1, ap1, ae1 = lst4[i]
                        for j in range(i + 1, k):
                            li2, wi2, aw2, ap2, ae2 = lst4[j]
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
                            if lag == 0:
                                if wi2 - wi1 <= 2:
                                    c4[1] += 1
                                    s4[1][q] += 1
                                else:
                                    c4[2] += 1
                                    s4[2][q] += 1
                            elif lag == 1:
                                c4[3] += 1
                                s4[3][q] += 1
                            else:
                                c4[4] += 1
                                s4[4][q] += 1
                                if lag >= 3:
                                    c4[5] += 1
                                    s4[5][q] += 1

                for lst5 in g5.values():
                    k = len(lst5)
                    if k < 2:
                        continue
                    for i in range(k):
                        li1, wi1 = lst5[i]
                        for j in range(i + 1, k):
                            li2, wi2 = lst5[j]
                            lag = li2 - li1
                            c5[0] += 1
                            if lag == 0:
                                if wi2 - wi1 <= 2:
                                    c5[1] += 1
                                else:
                                    c5[2] += 1
                            elif lag == 1:
                                c5[3] += 1
                            else:
                                c5[4] += 1
                                if lag >= 3:
                                    c5[5] += 1
        return {"V0": c0, "V4": c4, "V5": c5}, s4

    obs_c, obs_s4 = measure_once([(sh, fl) for _, sh, fl in fol_data])
    null_c = {vk: [[] for _ in range(6)] for vk in ("V0", "V4", "V5")}
    null_s4 = [[[] for _ in range(4)] for _ in range(6)]

    for _ in range(n_perm):
        sh_items = []
        for _, shapes, flat in fol_data:
            fl = list(flat)
            rng.shuffle(fl)
            sh_items.append((shapes, fl))
        nc, ns4 = measure_once(sh_items)
        for vk in ("V0", "V4", "V5"):
            for bi in range(6):
                null_c[vk][bi].append(nc[vk][bi])
        for bi in range(6):
            for q in range(4):
                null_s4[bi][q].append(ns4[bi][q])

    res: dict[str, dict] = {}
    for bi, bname in enumerate(LAG_BUCKETS):
        b_out: dict[str, dict] = {}
        mu0 = statistics.fmean(null_c["V0"][bi]) if null_c["V0"][bi] else 0.0
        obs0_r = obs_c["V0"][bi] / max(1e-9, mu0) if mu0 > 0 else 0.0
        null0_rs = [x / max(1e-9, mu0) for x in null_c["V0"][bi]] if mu0 > 0 else [0.0] * n_perm
        for vk in ("V0", "V4", "V5"):
            ns = null_c[vk][bi]
            mu = statistics.fmean(ns) if ns else 0.0
            sd = statistics.stdev(ns) if len(ns) > 1 else 0.0
            obs = obs_c[vk][bi]
            pb = obs / max(1e-9, mu) if mu > 0 else 0.0
            z = (obs - mu) / sd if sd > 0 else 0.0
            delta = pb - obs0_r
            d_nulls = [(ns[j] / max(1e-9, mu) if mu > 0 else 0.0) - null0_rs[j] for j in range(n_perm)]
            d_sd = statistics.stdev(d_nulls) if len(d_nulls) > 1 else 0.0
            d_z = delta / d_sd if d_sd > 0 else 0.0
            p_hi = sum(1 for dn in d_nulls if dn >= delta)
            p_pb = sum(1 for x in ns if x >= obs)
            b_out[vk] = {
                "obs": obs, "mu": mu, "pb": pb, "z": z, "p_pb": p_pb,
                "delta": delta, "d_z": d_z, "p_hi": p_hi, "n_perm": n_perm,
            }
        # 4-way slot breakdown for V4
        s4_out = {}
        for q, nm in enumerate(("EXACT", "DIFF_P", "DIFF_E", "DIFF_PE")):
            ns = null_s4[bi][q]
            mu = statistics.fmean(ns) if ns else 0.0
            sd = statistics.stdev(ns) if len(ns) > 1 else 0.0
            obs = obs_s4[bi][q]
            r_ = obs / max(1e-9, mu) if mu > 0 else 0.0
            z_ = (obs - mu) / sd if sd > 0 else 0.0
            s4_out[nm] = {"obs": obs, "mu": mu, "pb": r_, "z": z_}
        b_out["S4"] = s4_out
        res[bname] = b_out
    return res


def print_lag_table(title: str, res: dict[str, dict]) -> None:
    print(f"\n  [{title}]")
    for bname in LAG_BUCKETS:
        b = res[bname]
        v0, v4, v5 = b["V0"], b["V4"], b["V5"]
        s4 = b["S4"]
        print(
            f"    {bname:<9} | V0={v0['pb']:.3f}x({v0['obs']:4d}/{v0['mu']:5.1f},z={v0['z']:+5.1f}) "
            f"| V4={v4['pb']:.3f}x({v4['obs']:4d}/{v4['mu']:5.1f},z={v4['z']:+5.1f},d={v4['delta']:+.3f}x,p={v4['p_hi']:2d}/{v4['n_perm']}) "
            f"| V5={v5['pb']:.3f}x({v5['obs']:3d}/{v5['mu']:5.1f},z={v5['z']:+5.1f},d={v5['delta']:+.3f}x,p={v5['p_hi']:2d}/{v5['n_perm']})"
        )
        print(
            f"      V4 4-way: EXACT={s4['EXACT']['pb']:.2f}x({s4['EXACT']['obs']:3d}/{s4['EXACT']['mu']:4.1f}) "
            f"| DIFF_P={s4['DIFF_P']['pb']:.2f}x({s4['DIFF_P']['obs']:3d}/{s4['DIFF_P']['mu']:4.1f}) "
            f"| DIFF_E={s4['DIFF_E']['pb']:.2f}x({s4['DIFF_E']['obs']:3d}/{s4['DIFF_E']['mu']:4.1f}) "
            f"| DIFF_PE={s4['DIFF_PE']['pb']:.2f}x({s4['DIFF_PE']['obs']:3d}/{s4['DIFF_PE']['mu']:4.1f})"
        )


def audit_lag_ge2_cores(
    by_fol: dict[str, list[list[list[str]]]],
    keep_v4: set[str],
    label: str,
    body_only: bool = False,
) -> None:
    """
    Inspect the exact rare cores driving `V4_CORE_ONLY` at `lag >= 2`:
    surface forms, `DIFF_P/E/PE` share, and whether distinct driving cores collapse into
    a few shared sub-roots (e.g. `k/t -> G`, `ch/sh -> C`, stripped vowels) or are genuinely diverse.
    """
    core_pairs = collections.Counter()
    core_diff_pairs = collections.Counter()
    core_forms: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
    core_folios: dict[str, set[str]] = collections.defaultdict(set)

    for fol, raw_ps in sorted(by_fol.items()):
        ps = [p[1:] for p in raw_ps if len(p) > 1] if body_only else raw_ps
        ps = [p for p in ps if p]
        if len(ps) < 2:
            continue
        for p in ps:
            occ: dict[str, list[tuple[int, str, str, str]]] = collections.defaultdict(list)
            for li, ln in enumerate(p):
                for w in ln:
                    pr, m, en = morph_pme_split(w)
                    mc = re.sub(r"e+", "e", m)
                    if mc in keep_v4:
                        occ[mc].append((li, w, pr, en))
            for mc, lst in occ.items():
                k = len(lst)
                if k < 2:
                    continue
                for i in range(k):
                    li1, w1, _, _ = lst[i]
                    for j in range(i + 1, k):
                        li2, w2, _, _ = lst[j]
                        if li2 - li1 >= 2:
                            core_pairs[mc] += 1
                            if w1 != w2:
                                core_diff_pairs[mc] += 1
                            core_forms[mc][w1] += 1
                            core_forms[mc][w2] += 1
                            core_folios[mc].add(fol)

    tot_p = sum(core_pairs.values())
    tot_diff = sum(core_diff_pairs.values())
    n_active = len(core_pairs)
    top15 = core_pairs.most_common(15)
    top10_share = 100.0 * sum(c for _, c in top15[:10]) / max(1, tot_p)

    # Check morphological sub-root grouping among active lag>=2 cores:
    # collapse `k/t -> G`, `p/f -> P`, `ch/sh -> C`, and strip `e/o/a` vowels
    def sub_root(mc: str) -> str:
        s = re.sub(r"(ch|sh)", "C", mc)
        s = re.sub(r"[kt]", "G", s)
        s = re.sub(r"[pf]", "F", s)
        s = re.sub(r"[eoa]", "", s)
        return s or mc

    sr_groups: dict[str, list[str]] = collections.defaultdict(list)
    sr_pairs = collections.Counter()
    for mc, cnt in core_pairs.items():
        sr = sub_root(mc)
        sr_groups[sr].append(mc)
        sr_pairs[sr] += cnt

    print(
        f"\n  [LAG>=2 CORE ANATOMY: {label}] total_pairs={tot_p} (diff_surface={tot_diff}, "
        f"{100*tot_diff/max(1,tot_p):.1f}%), distinct_cores={n_active}, top10_share={top10_share:.1f}%, "
        f"collapsed_subroots={len(sr_groups)}"
    )
    print("    Top-12 lag>=2 cores (core: pairs [diff%] | n_fols | sample surface forms):")
    for mc, cnt in top15[:12]:
        df = core_diff_pairs[mc]
        forms = ", ".join(f"{w}({n})" for w, n in core_forms[mc].most_common(4))
        print(f"      {mc:<8}: {cnt:3d} pairs ({100*df/cnt:4.0f}% diff) | {len(core_folios[mc]):2d} fols | {forms}")
    print(
        "    Top-8 collapsed sub-roots (k/t->G, ch/sh->C, no e/o/a): "
        + ", ".join(f"{sr}:{cnt}({len(sr_groups[sr])}c)" for sr, cnt in sr_pairs.most_common(8))
    )


def eval_xfol_views(
    by_fol: dict[str, list[list[list[str]]]],
    views: tuple[str, ...],
    n_perm_xf: int = 20,
    seed: int = SEED + 333,
) -> dict[str, tuple[float, int, float, int]]:
    rng = random.Random(seed)
    vmap, keep_sets = build_global_keep_sets(by_fol, views)
    out: dict[str, tuple[float, int, float, int]] = {}
    for v in views:
        vm = vmap[v]
        ks = keep_sets[v]
        para_sets = []
        for fol, ps in sorted(by_fol.items()):
            for p in ps:
                body_lns = p[1:] if len(p) > 1 else p
                ts = {vm[w] for ln in body_lns for w in ln if vm[w] in ks}
                para_sets.append((fol, ts))
        pdf = collections.Counter()
        for _, ts in para_sets:
            for t in ts:
                pdf[t] += 1
        keep_xf = {t for t, c in pdf.items() if 2 <= c <= max(30, len(para_sets) // 3)}
        pf = [(fol, ts & keep_xf) for fol, ts in para_sets]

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

        t_to_bit = {t: (1 << idx) for idx, t in enumerate(sorted(keep_xf))}
        pf_bits = []
        for fol, ts in pf:
            m = 0
            for t in ts:
                m |= t_to_bit[t]
            pf_bits.append((fol, m))
        obs_xf = xfc(pf_bits)
        fol_idx = collections.defaultdict(list)
        for idx, (fol, _) in enumerate(pf):
            fol_idx[fol].append(idx)
        xf_null = []
        for _ in range(n_perm_xf):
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
        mu = statistics.fmean(xf_null) if xf_null else 0.0
        sd = statistics.stdev(xf_null) if len(xf_null) > 1 else 0.0
        z = (obs_xf - mu) / sd if sd > 0 else 0.0
        out[v] = (z, obs_xf, mu, len(keep_xf))
    return out


# ======================================================================================
# PART 2: REVERSIBLE LATIN FUSION (`P(func)+M(stem)+E(infl)`) & MEDIEVAL CONTRACTION
# ======================================================================================

class LatinFusionWheelLab:
    """
    Constructive lab testing 4 authentic 15th-century Latin fusion & contraction encoders
    (3 strictly 200/200 RT + 1 explicitly labeled LOSSY_UPPER_BOUND + tight-core comparison)
    built purely on canonical Currier B `P8 x core_pool x FINE_ENDS` so `morph_pme_split`
    recovers `(P, M, E)` cleanly with 0% boundary leakage.
    """

    def __init__(self, b_by_fol: dict[str, list[list[list[str]]]], lat_words: list[str]):
        # Build clean Currier B `M` core pool:
        #   - starts strictly in `{"k", "t", "c", "p", "f"}` (never in P8 chars `o,y,d,s,l,q`)
        #   - ends strictly in `{"k", "t", "h", "p", "f"}` (never in FINE_ENDS chars)
        #   - no `ee`, no `(ch|sh)c[ktpf]h` so `morph_pme_split(p + m + e) == (p, m, e)` ALWAYS!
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

        # Sanity-verify 0% boundary leakage on `morph_pme_split` for sample cores x P8 x FINE_ENDS
        for p in P8:
            for c in self.core_pool[:40]:
                for e in ENDS_TIER0_9 + ENDS_TIER1_9:
                    sp, sm, se = morph_pme_split(p + c + e)
                    assert (sp, sm, se) == (p, c, e), f"Boundary leak on {p}+{c}+{e} -> {(sp, sm, se)}"

        # Use first 65k authentic Latin words (covers >30k fused tokens across Egerton+Trotula+Balneis)
        self.lat_slice = lat_words[:65000]
        self.func15_set = set(FUNC_15)
        self.func15_to_id = {w: i + 1 for i, w in enumerate(FUNC_15)}  # 1..15; 0 = NO_FUNC
        self.id_to_func15 = {i + 1: w for i, w in enumerate(FUNC_15)}

        self.func7_set = set(FUNC_7)
        self.func7_to_id = {w: i + 1 for i, w in enumerate(FUNC_7)}  # 1..7; 0 = NO_FUNC
        self.id_to_func7 = {i + 1: w for i, w in enumerate(FUNC_7)}

        # Reserve first 15 cores exclusively for standalone (unfused) function words
        self.func_solo_fwd = {fw: self.core_pool[i] for i, fw in enumerate(FUNC_15)}
        self.func_solo_inv = {c: fw for fw, c in self.func_solo_fwd.items()}
        stem_pool = self.core_pool[15:]

        # --- Tables for Model 1 (`FUSE_PREP_STEM_END`) & Model 2 (`FUSE_SEAM_GATED`) ---
        stems9_c = collections.Counter(
            split_latin_end(w, LATIN_ENDS_9)[0] for w in self.lat_slice if w not in self.func15_set
        )
        self.stem9_fwd = {st: stem_pool[i] for i, (st, _) in enumerate(stems9_c.most_common())}
        self.stem9_inv = {c: st for st, c in self.stem9_fwd.items()}

        self.end9_to_idx = {e: i for i, e in enumerate(LATIN_END_LIST_9)}
        self.surf_to_tier_end9: dict[str, tuple[int, str]] = {}
        for i, le in enumerate(LATIN_END_LIST_9):
            self.surf_to_tier_end9[ENDS_TIER0_9[i]] = (0, le)
            self.surf_to_tier_end9[ENDS_TIER1_9[i]] = (1, le)

        # Two seam-disciplined bijections `slot(0..7) -> P8` for `FUSE_SEAM_GATED`:
        #   after `-y` word: frequent slots (NO_FUNC=0, et=1, in=2) map to `qo, o, ol` (Currier B seam!)
        #   after non-`-y` / BOS: frequent slots map to `"", o, d, y, s, l` (low `qo`, high bare/`o`/`d`!)
        self.p_after_y = ("qo", "o", "ol", "y", "", "d", "s", "l")
        self.p_after_nony = ("", "o", "d", "y", "s", "l", "ol", "qo")
        self.inv_p_after_y = {p: i for i, p in enumerate(self.p_after_y)}
        self.inv_p_after_nony = {p: i for i, p in enumerate(self.p_after_nony)}

        # --- Tables for Model 3 (`FUSE_ABBREV_REV`, 200/200 RT) ---
        stems6_c = collections.Counter(
            split_latin_end(w, LATIN_ENDS_6)[0] for w in self.lat_slice if w not in self.func7_set
        )
        skel_groups: dict[str, list[str]] = collections.defaultdict(list)
        for st, _ in stems6_c.most_common():
            skel_groups[latin_skel_init2cons(st)].append(st)
        # Pack stems into buckets of size <= 3 sharing ONE core `M` (overflow >3 gets sub-bucket `(skel, k//3)`)
        bucket_list: list[tuple[tuple[str, int], list[str], int]] = []
        for sk, sts in skel_groups.items():
            for chunk_i in range(0, len(sts), 3):
                sub = sts[chunk_i : chunk_i + 3]
                tot_f = sum(stems6_c[s] for s in sub)
                bucket_list.append(((sk, chunk_i // 3), sub, tot_f))
        bucket_list.sort(key=lambda x: -x[2])

        self.abbrev_rev_fwd: dict[str, tuple[str, int]] = {}
        self.abbrev_rev_inv: dict[tuple[str, int], str] = {}
        for bi, (_, sub, _) in enumerate(bucket_list):
            core = stem_pool[bi]
            for r_i, st in enumerate(sub):
                self.abbrev_rev_fwd[st] = (core, r_i)
                self.abbrev_rev_inv[(core, r_i)] = st
        self.abbrev_rev_stats = (len(stems6_c), len(bucket_list), len(stems6_c) / max(1, len(bucket_list)))

        self.end6_to_idx = {e: i for i, e in enumerate(LATIN_END_LIST_6)}
        self.ends_by_rank = (ENDS_RANK0_6, ENDS_RANK1_6, ENDS_RANK2_6)
        self.surf_to_rank_end6: dict[str, tuple[int, str]] = {}
        for rk in range(3):
            for i, le in enumerate(LATIN_END_LIST_6):
                self.surf_to_rank_end6[self.ends_by_rank[rk][i]] = (rk, le)

        # --- Tables for Model 4 (`LOSSY_ABBREV_BOUND` & `LOSSY_ABBREV_TIGHT`, non-RT upper bounds) ---
        skel_c = collections.Counter(latin_skel_init2cons(st) for st in stems9_c)
        skel_freq = collections.Counter()
        for st, cnt in stems9_c.items():
            skel_freq[latin_skel_init2cons(st)] += cnt
        self.lossy_skel_fwd = {sk: stem_pool[i] for i, (sk, _) in enumerate(skel_freq.most_common())}
        self.lossy_stats = (len(stems9_c), len(self.lossy_skel_fwd), len(stems9_c) / max(1, len(self.lossy_skel_fwd)))

        tight_freq = collections.Counter()
        for st, cnt in stems9_c.items():
            tight_freq[latin_skel_tight2(st)] += cnt
        self.tight_skel_fwd = {sk: stem_pool[i] for i, (sk, _) in enumerate(tight_freq.most_common())}
        self.tight_stats = (len(stems9_c), len(self.tight_skel_fwd), len(stems9_c) / max(1, len(self.tight_skel_fwd)))

    # --- Helpers for exact `(P, M, E)` extraction on our clean alphabet ---
    @staticmethod
    def _cut_pme(w: str) -> tuple[str, str, str]:
        return morph_pme_split(w)

    # --- Model 1: FUSE_PREP_STEM_END (200/200 RT) ---
    def enc_fuse_prep(self, lines_lat: list[list[str]]) -> list[list[str]]:
        out = []
        for ln in lines_lat:
            row = []
            i = 0
            n = len(ln)
            while i < n:
                w = ln[i]
                if w in self.func15_set:
                    if i + 1 < n and ln[i + 1] not in self.func15_set:
                        fid = self.func15_to_id[w]  # 1..15
                        cw = ln[i + 1]
                        st, le = split_latin_end(cw, LATIN_ENDS_9)
                        tier = fid // 8  # 0 for 1..7, 1 for 8..15
                        p_slot = fid % 8
                        p = P8[p_slot]
                        e = (ENDS_TIER0_9 if tier == 0 else ENDS_TIER1_9)[self.end9_to_idx[le]]
                        row.append(p + self.stem9_fwd[st] + e)
                        i += 2
                    else:
                        row.append(self.func_solo_fwd[w] + "y")
                        i += 1
                else:
                    st, le = split_latin_end(w, LATIN_ENDS_9)
                    e = ENDS_TIER0_9[self.end9_to_idx[le]]
                    row.append(self.stem9_fwd[st] + e)
                    i += 1
            out.append(row)
        return out

    def dec_fuse_prep(self, lines_ct: list[list[str]]) -> list[list[str]]:
        out = []
        for ln in lines_ct:
            row = []
            for w in ln:
                p, m, e = self._cut_pme(w)
                if m in self.func_solo_inv:
                    row.append(self.func_solo_inv[m])
                else:
                    tier, le = self.surf_to_tier_end9[e]
                    p_slot = P8.index(p)
                    fid = tier * 8 + p_slot
                    if fid > 0:
                        row.append(self.id_to_func15[fid])
                    row.append(self.stem9_inv[m] + le)
            out.append(row)
        return out

    # --- Model 2: FUSE_SEAM_GATED (200/200 RT) ---
    def enc_fuse_seam(self, lines_lat: list[list[str]]) -> list[list[str]]:
        out = []
        for ln in lines_lat:
            row = []
            prev_y = False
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
                        tier = fid // 8
                        p_slot = fid % 8
                        p = ptbl[p_slot]
                        e = (ENDS_TIER0_9 if tier == 0 else ENDS_TIER1_9)[self.end9_to_idx[le]]
                        tok = p + self.stem9_fwd[st] + e
                        row.append(tok)
                        prev_y = tok.endswith("y")
                        i += 2
                    else:
                        # Standalone function word keeps seam-disciplined front `qo` after `-y`, bare after non-`-y`
                        p_solo = "qo" if prev_y else ""
                        tok = p_solo + self.func_solo_fwd[w] + "y"
                        row.append(tok)
                        prev_y = True
                        i += 1
                else:
                    st, le = split_latin_end(w, LATIN_ENDS_9)
                    p = ptbl[0]
                    e = ENDS_TIER0_9[self.end9_to_idx[le]]
                    tok = p + self.stem9_fwd[st] + e
                    row.append(tok)
                    prev_y = tok.endswith("y")
                    i += 1
            out.append(row)
        return out

    def dec_fuse_seam(self, lines_ct: list[list[str]]) -> list[list[str]]:
        out = []
        for ln in lines_ct:
            row = []
            prev_y = False
            for w in ln:
                p, m, e = self._cut_pme(w)
                if m in self.func_solo_inv:
                    row.append(self.func_solo_inv[m])
                else:
                    inv_p = self.inv_p_after_y if prev_y else self.inv_p_after_nony
                    tier, le = self.surf_to_tier_end9[e]
                    fid = tier * 8 + inv_p[p]
                    if fid > 0:
                        row.append(self.id_to_func15[fid])
                    row.append(self.stem9_inv[m] + le)
                prev_y = w.endswith("y")
            out.append(row)
        return out

    # --- Model 3: FUSE_ABBREV_REV (200/200 RT) ---
    def enc_fuse_abbrev_rev(self, lines_lat: list[list[str]]) -> list[list[str]]:
        out = []
        for ln in lines_lat:
            row = []
            i = 0
            n = len(ln)
            while i < n:
                w = ln[i]
                if w in self.func7_set:
                    if i + 1 < n and ln[i + 1] not in self.func7_set:
                        fid = self.func7_to_id[w]  # 1..7
                        cw = ln[i + 1]
                        st, le = split_latin_end(cw, LATIN_ENDS_6)
                        core, rk = self.abbrev_rev_fwd[st]
                        e = self.ends_by_rank[rk][self.end6_to_idx[le]]
                        row.append(P8[fid] + core + e)
                        i += 2
                    else:
                        row.append(self.func_solo_fwd[w] + "y")
                        i += 1
                else:
                    st, le = split_latin_end(w, LATIN_ENDS_6)
                    core, rk = self.abbrev_rev_fwd[st]
                    e = self.ends_by_rank[rk][self.end6_to_idx[le]]
                    row.append(core + e)
                    i += 1
            out.append(row)
        return out

    def dec_fuse_abbrev_rev(self, lines_ct: list[list[str]]) -> list[list[str]]:
        out = []
        for ln in lines_ct:
            row = []
            for w in ln:
                p, m, e = self._cut_pme(w)
                if m in self.func_solo_inv:
                    row.append(self.func_solo_inv[m])
                else:
                    fid = P8.index(p)
                    rk, le = self.surf_to_rank_end6[e]
                    if fid > 0:
                        row.append(self.id_to_func7[fid])
                    row.append(self.abbrev_rev_inv[(m, rk)] + le)
            out.append(row)
        return out

    # --- Model 4: LOSSY_ABBREV_BOUND & LOSSY_ABBREV_TIGHT (explicitly LOSSY_UPPER_BOUND, non-RT) ---
    def enc_lossy_abbrev(self, lines_lat: list[list[str]], tight: bool = False) -> list[list[str]]:
        skel_fn = latin_skel_tight2 if tight else latin_skel_init2cons
        skel_map = self.tight_skel_fwd if tight else self.lossy_skel_fwd
        out = []
        for ln in lines_lat:
            row = []
            i = 0
            n = len(ln)
            while i < n:
                w = ln[i]
                if w in self.func15_set:
                    if i + 1 < n and ln[i + 1] not in self.func15_set:
                        fid = self.func15_to_id[w]
                        cw = ln[i + 1]
                        st, le = split_latin_end(cw, LATIN_ENDS_9)
                        tier = fid // 8
                        p = P8[fid % 8]
                        e = (ENDS_TIER0_9 if tier == 0 else ENDS_TIER1_9)[self.end9_to_idx[le]]
                        row.append(p + skel_map[skel_fn(st)] + e)
                        i += 2
                    else:
                        row.append(self.func_solo_fwd[w] + "y")
                        i += 1
                else:
                    st, le = split_latin_end(w, LATIN_ENDS_9)
                    e = ENDS_TIER0_9[self.end9_to_idx[le]]
                    row.append(skel_map[skel_fn(st)] + e)
                    i += 1
            out.append(row)
        return out

    def verify_rt(self, n_msg: int = 200) -> None:
        print("\n=== PART 2.1: ROUND-TRIP VERIFICATION (200 AUTHENTIC 15th-c LATIN MESSAGES EACH) ===")
        msgs = []
        pos = 0
        for _ in range(n_msg):
            msgs.append([self.lat_slice[pos : pos + 7], self.lat_slice[pos + 7 : pos + 14]])
            pos += 14
        for name, enc_fn, dec_fn in (
            ("FUSE_PREP_STEM_END", self.enc_fuse_prep, self.dec_fuse_prep),
            ("FUSE_SEAM_GATED", self.enc_fuse_seam, self.dec_fuse_seam),
            ("FUSE_ABBREV_REV", self.enc_fuse_abbrev_rev, self.dec_fuse_abbrev_rev),
        ):
            ok, tot = harness.verify_round_trip(enc_fn, dec_fn, msgs)
            ex = enc_fn(msgs[0])[0][:5]
            print(f"  {name:<20}: {ok}/{tot} EXACT RT | sample={ex}")
        print(
            f"  FUSE_ABBREV_REV     : {self.abbrev_rev_stats[0]} stems -> {self.abbrev_rev_stats[1]} cores "
            f"(mean {self.abbrev_rev_stats[2]:.2f} stems/core, strictly disambiguated in E)"
        )
        print(
            f"  LOSSY_ABBREV_BOUND  : [LOSSY_UPPER_BOUND, non-RT] init+2cons: "
            f"{self.lossy_stats[0]} stems -> {self.lossy_stats[1]} cores (mean {self.lossy_stats[2]:.2f} stems/core) "
            f"+ reversible P(func15) & E(infl9)"
        )
        print(
            f"  LOSSY_ABBREV_TIGHT  : [LOSSY_UPPER_BOUND, non-RT] tight2:     "
            f"{self.tight_stats[0]} stems -> {self.tight_stats[1]} cores (mean {self.tight_stats[2]:.2f} stems/core) "
            f"+ reversible P(func15) & E(infl9)"
        )

    def generate_corpus(
        self,
        b_by_fol: dict[str, list[list[list[str]]]],
        mode: str,
    ) -> tuple[dict[str, list[list[list[str]]]], float]:
        """
        Encode authentic 15th-century Latin sequentially into Currier B's exact
        `(folio, paragraph, line_len)` geometry, returning `(corpus, fusion_ratio_lat_per_ct)`.
        """
        n_lat = len(self.lat_slice)
        wpos = 0
        lat_consumed = 0
        ct_emitted = 0

        def next_w() -> str:
            nonlocal wpos
            if wpos >= n_lat:
                wpos = 0
            w = self.lat_slice[wpos]
            wpos += 1
            return w

        func_set = self.func7_set if mode == "FUSE_ABBREV_REV" else self.func15_set

        def take_line_latin(target_ct: int) -> list[str]:
            nonlocal lat_consumed
            buf: list[str] = []
            emitted = 0
            while emitted < target_ct:
                w = next_w()
                buf.append(w)
                lat_consumed += 1
                if w in func_set:
                    # Peek/consume next word if it's content -> fuses into 1 token!
                    if wpos < n_lat and self.lat_slice[wpos] not in func_set:
                        buf.append(next_w())
                        lat_consumed += 1
                emitted += 1
            return buf

        enc_map = {
            "FUSE_PREP_STEM_END": self.enc_fuse_prep,
            "FUSE_SEAM_GATED": self.enc_fuse_seam,
            "FUSE_ABBREV_REV": self.enc_fuse_abbrev_rev,
            "LOSSY_ABBREV_BOUND": lambda lns: self.enc_lossy_abbrev(lns, tight=False),
            "LOSSY_ABBREV_TIGHT": lambda lns: self.enc_lossy_abbrev(lns, tight=True),
        }
        enc_fn = enc_map[mode]

        out: dict[str, list[list[list[str]]]] = {}
        for fol, paras in sorted(b_by_fol.items()):
            f_paras = []
            for para in paras:
                lat_lines = [take_line_latin(len(ln)) for ln in para]
                ct_lines = enc_fn(lat_lines)
                for cl, rl in zip(ct_lines, para):
                    assert len(cl) == len(rl), f"{mode} len mismatch {len(cl)} != {len(rl)}"
                    ct_emitted += len(cl)
                f_paras.append(ct_lines)
            out[fol] = f_paras
        return out, lat_consumed / max(1, ct_emitted)


# ======================================================================================
# 9-WALL EVALUATOR + E->P SEAM ASYMMETRY + FULL V0..V5 VIEW SWEEP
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

    # R3 exact bigram repeat excess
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
            for b in bs:
                m |= t_to_bit[b]
            sh_bits.append((fol, m))
        xf_null.append(xfc(sh_bits))
    xf_z = (obs_xf - statistics.fmean(xf_null)) / max(1e-9, statistics.stdev(xf_null))

    print(
        f"  {label:<20} | h2={h2:.2f}b | TTR={ttr1k:.3f} Hap={100*hapax:4.1f}% H={H_w:5.2f} inMI={in_mi:4.0f} | "
        f"R3={100*r3_exc:+5.2f}pp | XFol={xf_z:+5.1f} | "
        f"PB_ex={pb_ex_r:.2f}x({pb_ex_z:+5.1f}) PB_bd={pb_bd_r:.2f}x({pb_bd_z:+5.1f}) | "
        f"IB={ib_r:.2f}x({ib_z:+5.1f}) | EP={ep_mb:4.0f}/{pe_mb:3.0f}({ep_rat:.1f}x)"
    )
    return {
        "h2": h2, "ttr1k": ttr1k, "hapax": hapax, "H_w": H_w, "in_mi": in_mi,
        "r3": r3_exc, "xfol_z": xf_z, "pb_ex": pb_ex_r, "pb_bd": pb_bd_r, "ib": ib_r,
        "ep": ep_mb, "pe": pe_mb, "ep_rat": ep_rat,
    }


def eval_v0_v5_summary(
    by_fol: dict[str, list[list[list[str]]]],
    label: str,
    n_perm: int = 30,
    seed: int = SEED + 444,
) -> dict[str, dict[str, float]]:
    views = ("V0_EXACT", "V1_COLLAPSE_OQOY", "V2_STRIP_P", "V3_STRIP_E", "V4_CORE_ONLY", "V5_STRIP_PE_RARE")
    rng = random.Random(seed)
    vmap, keep_sets = build_global_keep_sets(by_fol, views)
    all_raw = {w for ps in by_fol.values() for p in ps for ln in p for w in ln}
    proj = {w: tuple(vmap[v][w] if vmap[v][w] in keep_sets[v] else None for v in views) for w in all_raw}

    fol_data = []
    for fol in sorted(by_fol):
        ps = by_fol[fol]
        if len(ps) < 2:
            continue
        plens = [sum(len(ln) for ln in p) for p in ps]
        fw = [proj[w] for p in ps for ln in p for w in ln]
        fol_data.append((plens, fw))

    nv = len(views)

    def count_all(items):
        tot = [0] * nv
        for plens, fw in items:
            idx = 0
            for L in plens:
                seg = fw[idx : idx + L]
                idx += L
                ds = [{} for _ in range(nv)]
                for tup in seg:
                    for vi in range(nv):
                        t = tup[vi]
                        if t is not None:
                            d = ds[vi]
                            d[t] = d.get(t, 0) + 1
                for vi in range(nv):
                    s = 0
                    for cnt in ds[vi].values():
                        if cnt >= 2:
                            s += cnt * (cnt - 1) // 2
                    tot[vi] += s
        return tot

    obs = count_all(fol_data)
    nulls = [[] for _ in range(nv)]
    for _ in range(n_perm):
        sh = []
        for plens, fw in fol_data:
            fl = list(fw)
            rng.shuffle(fl)
            sh.append((plens, fl))
        nc = count_all(sh)
        for vi in range(nv):
            nulls[vi].append(nc[vi])

    mu0 = statistics.fmean(nulls[0])
    pb0 = obs[0] / max(1.0, mu0)
    r0s = [x / max(1.0, mu0) for x in nulls[0]]
    xf = eval_xfol_views(by_fol, ("V0_EXACT", "V4_CORE_ONLY", "V5_STRIP_PE_RARE"), n_perm_xf=14, seed=seed + 7)

    print(f"\n  [V0..V5 DE-MASKING: {label}]")
    out = {}
    for vi, v in enumerate(views):
        mu = statistics.fmean(nulls[vi])
        sd = statistics.stdev(nulls[vi]) if len(nulls[vi]) > 1 else 0.0
        pb = obs[vi] / max(1.0, mu)
        z = (obs[vi] - mu) / sd if sd > 0 else 0.0
        d = pb - pb0
        dns = [nulls[vi][j] / max(1.0, mu) - r0s[j] for j in range(n_perm)]
        p_hi = sum(1 for x in dns if x >= d)
        xf_str = f"XFol={xf[v][0]:+5.1f}" if v in xf else "          "
        print(
            f"    {v:<17} | types={len(keep_sets[v]):4d} | PB={pb:.3f}x (z={z:+6.2f}, "
            f"obs={obs[vi]:5d}/mu={mu:6.1f}) | dPB={d:+.3f}x (p_hi={p_hi:2d}/{n_perm}) | {xf_str}"
        )
        out[v] = {"pb": pb, "z": z, "d": d, "p_hi": p_hi, "types": len(keep_sets[v])}
    return out


# ======================================================================================
# MAIN
# ======================================================================================

def main() -> None:
    t0 = time.time()
    print("=== ASTROLAB LAB: PART 1 (CORE LAG/SEC/HAND ANATOMY) & PART 2 (LATIN P+M+E FUSION) ===")
    b_zl, meta_zl = load_b_paras_and_meta("zl")
    b_it, meta_it = load_b_paras_and_meta("it")
    lat_words = load_latin_words_authentic()
    print(
        f"Loaded B_ZL={len(b_zl)} fols, B_IT={len(b_it)} fols, "
        f"authentic 15th-c Latin={len(lat_words)} words (Egerton 747 + Trotula + De Balneis)"
    )

    # ------------------------------------------------------------------
    # PART 1: DISTANCE, SECTION, HAND, ODD/EVEN, ROOT & XFOL ANATOMY
    # ------------------------------------------------------------------
    print("\n" + "=" * 96)
    print("=== PART 1: DISTANCE (LAG), SECTION, HAND & ROOT ANATOMY OF `core-demasking-raises-paraburst` ===")
    views_core = ("V0_EXACT", "V4_CORE_ONLY", "V5_STRIP_PE_RARE")

    for rname, corp, meta in (("CURRIER_B_ZL", b_zl, meta_zl), ("CURRIER_B_IT", b_it, meta_it)):
        vmap, ksets = build_global_keep_sets(corp, views_core)
        print(f"\n--- PART 1.1: LINE-LAG & 4-WAY SLOT ANATOMY ({rname}, 60x matched within-folio shuffles) ---")
        res_all = eval_lag_and_4way_anatomy(corp, vmap, ksets, n_perm=60, seed=SEED + 101, body_only=False)
        print_lag_table(f"{rname} ALL", res_all)
        res_body = eval_lag_and_4way_anatomy(corp, vmap, ksets, n_perm=60, seed=SEED + 102, body_only=True)
        print_lag_table(f"{rname} BODY_ONLY pl[1:]", res_body)

        print(f"\n--- PART 1.2: SECTION / HAND / ODD-EVEN STRATIFICATION ({rname}, ALL vs STRICT LAG>=2, 60x) ---")
        groups: list[tuple[str, list[str]]] = []
        for sec in ("HERBAL_B", "BALNEO", "PHARMA_COSMO", "STARS"):
            fs = [f for f, m in meta.items() if m["section"] == sec]
            groups.append((f"SEC={sec}", fs))
        for h in ("H2", "H3", "H5", "H4", "H-"):
            fs = [f for f, m in meta.items() if m["hand"] == h]
            if fs:
                groups.append((f"HAND={h}", fs))
        for oe in ("ODD", "EVEN"):
            fs = [f for f, m in meta.items() if m["oe"] == oe]
            groups.append((f"SPLIT={oe}", fs))

        for gname, fs in groups:
            sub = {f: corp[f] for f in fs}
            n_multi = sum(1 for ps in sub.values() if len(ps) >= 2)
            if n_multi == 0:
                print(f"  {gname:<18} | fols={len(fs):2d} (multi={n_multi:2d}) | skipped (no >=2-para folios)")
                continue
            r_g = eval_lag_and_4way_anatomy(sub, vmap, ksets, n_perm=60, seed=SEED + 201, body_only=False)
            a0, a4, a5 = r_g["ALL"]["V0"], r_g["ALL"]["V4"], r_g["ALL"]["V5"]
            l0, l4, l5 = r_g["LAG_GE2"]["V0"], r_g["LAG_GE2"]["V4"], r_g["LAG_GE2"]["V5"]
            print(
                f"  {gname:<18} ({len(fs):2d}f) | ALL: V0={a0['pb']:.2f}x V4={a4['pb']:.2f}x(d={a4['delta']:+.2f},p={a4['p_hi']:2d}/60) "
                f"V5={a5['pb']:.2f}x(d={a5['delta']:+.2f},p={a5['p_hi']:2d}/60) "
                f"|| LAG>=2: V0={l0['pb']:.2f}x({l0['obs']:3d}/{l0['mu']:4.0f}) "
                f"V4={l4['pb']:.2f}x({l4['obs']:3d}/{l4['mu']:4.0f},z={l4['z']:+4.1f},d={l4['delta']:+.2f},p={l4['p_hi']:2d}/60) "
                f"V5={l5['pb']:.2f}x({l5['obs']:3d}/{l5['mu']:4.0f},d={l5['delta']:+.2f},p={l5['p_hi']:2d}/60)"
            )

        print(f"\n--- PART 1.3: RARE-CORE & ROOT-DERIVATIVE ANATOMY AT LAG>=2 + XFolComp ({rname}) ---")
        audit_lag_ge2_cores(corp, ksets["V4_CORE_ONLY"], f"{rname} ALL", body_only=False)
        audit_lag_ge2_cores(corp, ksets["V4_CORE_ONLY"], f"{rname} BODY_ONLY pl[1:]", body_only=True)

        xf_res = eval_xfol_views(
            corp, ("V0_EXACT", "V2_STRIP_P", "V4_CORE_ONLY", "V5_STRIP_PE_RARE"), n_perm_xf=20, seed=SEED + 333
        )
        print(f"  [XFolComp 20x 2-opt: {rname}]")
        for vn, (z, obs_x, mu_x, nt) in xf_res.items():
            print(f"    {vn:<17} | types={nt:4d} | obs={obs_x:7d} vs null={mu_x:8.1f} | XFol_z={z:+6.2f}")

    # ------------------------------------------------------------------
    # PART 2: REVERSIBLE LATIN FUSION & MEDIEVAL CONTRACTION ENCODERS
    # ------------------------------------------------------------------
    print("\n" + "=" * 96)
    print("=== PART 2: 15th-c LATIN P(func)+M(stem)+E(infl) FUSION & MEDIEVAL CONTRACTION WHEEL ===")
    lab = LatinFusionWheelLab(b_zl, lat_words)
    lab.verify_rt(n_msg=200)

    print("\n=== PART 2.2: 9-WALL ENVELOPE + E->P SEAM ASYMMETRY (REAL B vs 4+1 FUSION/CONTRACTION MODELS) ===")
    eval_9_walls(b_zl, "REAL_CURRIER_B_ZL", n_perm=20)
    eval_9_walls(b_it, "REAL_CURRIER_B_IT", n_perm=20)

    syn_models: dict[str, dict[str, list[list[list[str]]]]] = {}
    for mode in (
        "FUSE_PREP_STEM_END",
        "FUSE_SEAM_GATED",
        "FUSE_ABBREV_REV",
        "LOSSY_ABBREV_BOUND",
        "LOSSY_ABBREV_TIGHT",
    ):
        corp, ratio = lab.generate_corpus(b_zl, mode)
        syn_models[mode] = corp
        eval_9_walls(corp, mode, n_perm=20)
        print(f"    -> {mode}: Latin-words / Voynich-tokens = {ratio:.3f}x")

    print("\n=== PART 2.3: V0..V5 DE-MASKING + LAG=0/1/>=2/>=3 & 4-WAY PROFILE OF FUSION ENCODERS ===")
    for mode in (
        "FUSE_PREP_STEM_END",
        "FUSE_SEAM_GATED",
        "FUSE_ABBREV_REV",
        "LOSSY_ABBREV_BOUND",
        "LOSSY_ABBREV_TIGHT",
    ):
        corp = syn_models[mode]
        eval_v0_v5_summary(corp, mode, n_perm=30, seed=SEED + 555)
        vmap_m, ksets_m = build_global_keep_sets(corp, views_core)
        res_m = eval_lag_and_4way_anatomy(corp, vmap_m, ksets_m, n_perm=30, seed=SEED + 556, body_only=False)
        print_lag_table(f"{mode} LAG & 4-WAY PROFILE", res_m)

    print(f"\nDone in {time.time() - t0:.1f}s.")


if __name__ == "__main__":
    main()
