#!/usr/bin/env python3
"""
M150: Strict Fine-Seam + No-Near-Repeat Residual Pair Test on Currier B (`ZL` + `IT`) & `R17_2TAP_SEED`.

Separates two hypotheses for the residual pairwise excess observed in `M149` (`ZL +3.5s`, `IT +2.8s`
after removing top-3 axes over coarse 9-state seam):
  H1 (Fine seam & near-repeats): the residual vanishes once we condition on fine word endings
     (`-or/-ar/-r`, `-ol/-al/-l`, `-dy/-ey/-eey/-y`, `-aiin/-ain/-in/-m`, `-s/-d/-o`, plus length/bench)
     and remove near-duplicate adjacent pairs (shared >=3-char substring or identical prefix-stripped core,
     e.g. `qokar -> okar`, `qokeedy -> qokedy`, `shedy -> chedy`).
  H2 (Genuine hidden state / 2-tap): a diffuse pairwise signal survives BOTH fine endings AND
     no-near-repeat filtering on BOTH `ZL` and `IT` — just as it must survive on `PLANT R17_2TAP_SEED`
     (`LAT`, `ITA`, `GER`) whose 2-tap state depends on base-17 word codes rather than surface endings!
"""

from __future__ import annotations

import importlib.util
import math
import random
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

LAB = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
RESULTS = Path(__file__).resolve().parents[1]
if str(LAB) not in sys.path:
    sys.path.insert(0, str(LAB))
import harness


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


m134 = load_module(RESULTS / "2026-12-26_lab_m134_t47_stateful_codec/machine.py", "m134_mod")
m136 = load_module(RESULTS / "2026-12-27_lab_m136_t49_medieval_3ring_zipf_codec/machine.py", "m136_mod")
m139 = load_module(RESULTS / "2026-12-27_lab_m139_autokey_and_2tap_whole_word_breaker/machine.py", "m139_mod")


def folio_section(fn: str) -> str:
    digits = "".join(ch for ch in fn if ch.isdigit())
    n = int(digits) if digits else 0
    if n <= 66:
        return "HERBAL_B"
    if n <= 73:
        return "ASTRO"
    if n <= 84:
        return "BALNEO"
    if n <= 86:
        return "COSMO"
    if n <= 102:
        return "PHARMA"
    return "STARS"


def end_fine(w: str) -> str:
    """
    Fine 18-class ending of word `w` separating `-or/-ar/-r`, `-ol/-al/-l`, `-dy/-ey/-y`, `-aiin/-in/-m`, etc.
    """
    for suf in ("aiin", "eedy", "edy", "ody", "eey", "ain", "dy", "ey", "or", "ar", "ol", "al", "in"):
        if w.endswith(suf) and len(w) >= len(suf):
            return suf
    c = w[-1] if w else ""
    if c in ("y", "r", "l", "m", "n", "s", "d", "o"):
        return c
    return "oth"


def has_bench(w: str) -> int:
    return 1 if ("ch" in w or "sh" in w) else 0


def core_nop(w: str) -> str:
    for p in ("qo", "o", "y", "d", "s", "l", "r"):
        if w.startswith(p) and len(w) > len(p) + 1:
            return w[len(p):]
    return w


def is_near_repeat(u: str, v: str) -> bool:
    if u == v:
        return True
    if core_nop(u) == core_nop(v):
        return True
    # Any shared >=3-char contiguous substring between adjacent words
    lu, lv = len(u), len(v)
    if lu >= 3 and lv >= 3:
        subs_u = {u[i:i + 3] for i in range(lu - 2)}
        for j in range(lv - 2):
            if v[j:j + 3] in subs_u:
                return True
    return False


def extract_lines(fdict: dict[str, list[list[list[str]]]]) -> list[tuple[str, list[str]]]:
    return [(fn, list(ln)) for fn, paras in fdict.items() for par in paras for ln in par if len(ln) >= 2]


def run_peeling_test(
    label: str,
    lines: list[tuple[str, list[str]]],
    key_mode: str,
    drop_near_rep: bool,
    top_k: int = 160,
    n_null: int = 60,
    seed: int = 1501,
    show_top_pairs: bool = False,
) -> tuple[float, float, float]:
    """
    Computes off-diagonal pair `chi2`, `s_max` (top-100), and `resid_after_top3` (diffuse energy
    below top-3 singular values on top-100) conditioned on exact `key_fn(fn, u)`.
    """
    wc = Counter(w for _, ln in lines for w in ln)
    vocab = [w for w, _ in wc.most_common(top_k)]
    w2i = {w: i for i, w in enumerate(vocab)}
    K = len(vocab)

    # Precompute allowed mask (1 = keep cell, 0 = excluded repeat / near-repeat)
    mask = np.ones((K, K), dtype=np.float64)
    for i in range(K):
        mask[i, i] = 0.0
        if drop_near_rep:
            for j in range(K):
                if i != j and is_near_repeat(vocab[i], vocab[j]):
                    mask[i, j] = 0.0

    def key_fn(fn: str, u: str) -> tuple:
        if key_mode == "coarse_folio":
            return (fn, m134.seam_ctx(u), has_bench(u))
        if key_mode == "fine_section":
            return (folio_section(fn), end_fine(u), 1 if len(u) <= 2 else 0, has_bench(u))
        if key_mode == "fine_folio":
            return (fn, end_fine(u), 1 if len(u) <= 2 else 0)
        if key_mode == "fine_global":
            return (end_fine(u), 1 if len(u) <= 2 else 0, has_bench(u))
        raise ValueError(key_mode)

    pairs = []
    next_by_key: dict[tuple, list[int]] = defaultdict(list)
    for fn, ln in lines:
        for i in range(len(ln) - 1):
            u, v = ln[i], ln[i + 1]
            sk = key_fn(fn, u)
            vi = w2i.get(v, -1)
            if vi >= 0:
                next_by_key[sk].append(vi)
                ui = w2i.get(u, -1)
                if ui >= 0:
                    pairs.append((ui, vi, sk))

    # For fine_folio, fallback rare keys (<6 obs) to fine_section so the null never degenerates to self-copy!
    if key_mode == "fine_folio":
        sec_pool: dict[tuple, list[int]] = defaultdict(list)
        for fn, ln in lines:
            for i in range(len(ln) - 1):
                u, v = ln[i], ln[i + 1]
                vi = w2i.get(v, -1)
                if vi >= 0:
                    sec_pool[(folio_section(fn), end_fine(u), 1 if len(u) <= 2 else 0)].append(vi)
        remapped_pairs = []
        eff_pools = {}
        for ui, vi, sk in pairs:
            if len(next_by_key[sk]) >= 8:
                ek = ("F", sk)
                if ek not in eff_pools:
                    eff_pools[ek] = next_by_key[sk]
            else:
                sk_fb = (folio_section(sk[0]), sk[1], sk[2])
                ek = ("S", sk_fb)
                if ek not in eff_pools:
                    eff_pools[ek] = sec_pool[sk_fb]
            remapped_pairs.append((ui, vi, ek))
        pairs = remapped_pairs
        next_by_key = eff_pools

    # Group pair indices by key `sk` so null is an EXACT within-bucket permutation (no replacement -> 0 DOF bias!)
    idx_by_key: dict[tuple, list[int]] = defaultdict(list)
    for idx_p, (_, _, sk) in enumerate(pairs):
        idx_by_key[sk].append(idx_p)

    # Exact E_base from the actual multiset of `v` within each `sk` bucket of `pairs`
    E_base = np.zeros((K, K), dtype=np.float64)
    for sk, pidxs in idx_by_key.items():
        vs_b = [pairs[i][1] for i in pidxs]
        prob_b = np.bincount(vs_b, minlength=K).astype(np.float64) / len(vs_b)
        for i in pidxs:
            E_base[pairs[i][0]] += prob_b
    E_base *= mask
    denom = np.sqrt(E_base + 1.0)
    M100 = mask[:100, :100]

    def stats(uv: list[tuple[int, int]]) -> tuple[float, float, float, np.ndarray]:
        C = np.zeros((K, K), dtype=np.float64)
        for u, v in uv:
            C[u, v] += 1.0
        C *= mask
        Z = (C - E_base) / denom
        chi2 = float(np.sum(Z * Z))
        Z100 = Z[:100, :100] * M100
        s = np.linalg.svd(Z100, compute_uv=False)
        s_max = float(s[0])
        resid3 = float(np.sum(s[3:] ** 2))
        return chi2, s_max, resid3, Z

    r_c2, r_sm, r_r3, r_Z = stats([(u, v) for u, v, _ in pairs])
    rng = random.Random(seed)
    n_c2, n_sm, n_r3 = [], [], []
    bucket_u_v = [([pairs[i][0] for i in pidxs], [pairs[i][1] for i in pidxs]) for pidxs in idx_by_key.values()]
    for _ in range(n_null):
        sim = []
        for us_b, vs_b in bucket_u_v:
            vs_sh = list(vs_b)
            rng.shuffle(vs_sh)
            sim.extend(zip(us_b, vs_sh))
        c2, sm, r3, _ = stats(sim)
        n_c2.append(c2)
        n_sm.append(sm)
        n_r3.append(r3)

    def z_p(val: float, arr: list[float]) -> tuple[float, int, float]:
        mu = sum(arr) / len(arr)
        sd = math.sqrt(sum((x - mu) ** 2 for x in arr) / len(arr))
        z = (val - mu) / sd if sd > 1e-9 else 0.0
        p = sum(1 for x in arr if x >= val - 1e-9)
        return z, p, mu

    zc, pc, muc = z_p(r_c2, n_c2)
    zs, ps, mus = z_p(r_sm, n_sm)
    zr, pr, mur = z_p(r_r3, n_r3)
    print(
        f"  {label:<26} | chi2={r_c2:6.0f}/{muc:6.0f} (z={zc:+5.2f}, p={pc:2d}/{n_null}) | "
        f"s_max={r_sm:4.1f}/{mus:4.1f} (z={zs:+5.2f}) | resid3={r_r3:6.0f}/{mur:6.0f} (z={zr:+5.2f}, p={pr:2d}/{n_null})"
    )
    if show_top_pairs:
        # Print top 10 surviving pairs in real B!
        C_real = np.zeros((K, K), dtype=np.float64)
        for u, v, _ in pairs:
            C_real[u, v] += 1.0
        C_real *= mask
        flat = [
            (float(r_Z[i, j]), int(C_real[i, j]), round(float(E_base[i, j]), 1), vocab[i], vocab[j])
            for i in range(K) for j in range(K) if mask[i, j] > 0.5 and C_real[i, j] >= 4
        ]
        flat.sort(reverse=True)
        print("    Top 10 surviving pairs (after fine seam + no-near-repeat):")
        for zv, cv, ev, uw, vw in flat[:10]:
            print(f"      {uw:<10} -> {vw:<10}  C={cv:3d} E={ev:4.1f}  z={zv:+5.2f}")
    return zc, zs, zr


def main() -> None:
    print("=" * 112)
    print("M150: FINE-SEAM + NO-NEAR-REPEAT PEELING TEST (`R17_2TAP_SEED` vs `ZIPF_HUFF_STATE` vs REAL CURRIER B ZL & IT)")
    print("=" * 112)

    raw_zl = harness.load_b("zl")
    raw_it = harness.load_b("it")
    b_zl = {fn: [[list(ln.words) for ln in par] for par in paras] for fn, paras in raw_zl.items()}
    b_it = {fn: [[list(ln.words) for ln in par] for par in paras] for fn, paras in raw_it.items()}

    book134 = m134.GrammaticalSeamBook(b_zl)
    lat_ids, _, _ = m139.load_lang_17("LAT")
    ita_ids, _, _ = m139.load_lang_17("ITA")
    ger_ids, _, _ = m139.load_lang_17("GER")

    def safe_r17(ids: list[int], base_seed: int):
        for off in range(25):
            try:
                return m136.generate_radix17_medieval("R17_2TAP_SEED", b_zl, book134, ids, seed=base_seed + off)
            except AssertionError:
                continue
        raise RuntimeError("No safe seed")

    r17_lat, _ = safe_r17(lat_ids, 15001)
    r17_ita, _ = safe_r17(ita_ids, 15031)
    r17_ger, _ = safe_r17(ger_ids, 15061)
    zipf_st, _ = m134.generate_zipf_huff_corpus(b_zl, book134, lat_ids, stateful=True, seed=15091)

    datasets = [
        ("PLANT R17_2TAP_SEED (LAT)", extract_lines(r17_lat)),
        ("PLANT R17_2TAP_SEED (ITA)", extract_lines(r17_ita)),
        ("PLANT R17_2TAP_SEED (GER)", extract_lines(r17_ger)),
        ("PLANT ZIPF_HUFF_STATE", extract_lines(zipf_st)),
        ("REAL CURRIER B (ZL)", extract_lines(b_zl)),
        ("REAL CURRIER B (IT)", extract_lines(b_it)),
    ]

    configs = [
        ("LEVEL 1: FINE ENDING (18-cls) + SECTION + BENCH (ALL OFF-DIAG)", "fine_section", False, False),
        ("LEVEL 2: FINE ENDING + SECTION + BENCH + DROP NEAR-REPEATS", "fine_section", True, True),
        ("LEVEL 3: FINE ENDING + FOLIO (>=8 fallback sec) + DROP NEAR-REPEATS", "fine_folio", True, True),
    ]

    for cname, kmode, dnr, show_p in configs:
        print(f"\n--- {cname} ---")
        for dname, lns in datasets:
            run_peeling_test(
                dname, lns, key_mode=kmode, drop_near_rep=dnr,
                top_k=160, n_null=60, seed=1505,
                show_top_pairs=(show_p and dname.startswith("REAL")),
            )


if __name__ == "__main__":
    main()
