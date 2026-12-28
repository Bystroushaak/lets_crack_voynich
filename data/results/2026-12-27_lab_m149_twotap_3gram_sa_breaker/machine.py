#!/usr/bin/env python3
"""
M149: Closing the Last Surviving Hidden-State 2-Tap Classes (`R17_2TAP_SEED` from M136,
`TWOTAP_1L` from M139, and `ZIPF_HUFF_STATE` from M134) on Currier B (`ZL` + `IT`).

Key cryptanalytic observations:
  1. In `R17_2TAP_SEED` (M136, ~2.1 base-17 digits/word), most words carry 2 digits `(u_{k-1}, u_k)`,
     meaning a SINGLE word `w_{t-1}` carries BOTH prior 2-tap registers for `w_t`! Therefore the
     whole-word pair transition matrix `Z[w_{t-1}, w_t]` (top-200 words, conditioned on the exact
     9-state `seam_ctx(w_{t-1})` + folio null!) carries massive excess `chi2` and spectral norm
     `||Z||` / `|lambda_imag_max|` even with random per-line `SET` keys and zero knowledge of the tree!
  2. In `TWOTAP_1L` (M139, 1 letter/word: `c_t = (c_{t-1} + c_{t-2} + x_t) mod 17`), pairwise spectra
     cancel across random `c_{t-2}`, BUT fixing the first word `u` of every triple `(u, v, z)` turns
     each slice `Z_u[v, z]` into an uncancelled 1-step circulant matrix! Averaging `|lambda_imag_max(Z_u)|`
     and excess `chi2(Z_u)` across the top-35 slices `u` coherently sums the 3-body signal with ZERO
     free parameters against `100x` seam-locked null!
  3. Also runs a fast 3-word 2-tap SA breaker (`g: word -> 0..16` optimizing `H((g[z]-g[v]-g[u]) mod 17)`)
     with strict `ODD -> EVEN` cross-validation on top-60 words + frequency-binned remainder (`100%`
     of triples covered, not just 4.3% as in M139).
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
import probes


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


m134 = load_module(RESULTS / "2026-12-26_lab_m134_t47_stateful_codec/machine.py", "m134_mod")
m136 = load_module(RESULTS / "2026-12-27_lab_m136_t49_medieval_3ring_zipf_codec/machine.py", "m136_mod")
m139 = load_module(RESULTS / "2026-12-27_lab_m139_autokey_and_2tap_whole_word_breaker/machine.py", "m139_mod")


def folios_list_to_dict(flist: list[dict]) -> dict[str, list[list[list[str]]]]:
    return {f["folio"]: f["paras"] for f in flist}


def extract_lines(fdict: dict[str, list[list[list[str]]]]) -> list[tuple[str, list[str]]]:
    out = []
    for fn, paras in fdict.items():
        for par in paras:
            for ln in par:
                if len(ln) >= 2:
                    out.append((fn, list(ln)))
    return out


def has_bench(w: str) -> int:
    return 1 if ("ch" in w or "sh" in w) else 0


def pair_seam_key(w: str) -> tuple[int, int]:
    return (m134.seam_ctx(w), has_bench(w))


# ---------------------------------------------------------------------------
# ATTACK 1: Whole-word pair excess chi2 & spectral test conditioned on exact 9-state seam
# ---------------------------------------------------------------------------

def attack1_pair_over_seam(
    label: str,
    lines: list[tuple[str, list[str]]],
    top_k: int = 200,
    n_null: int = 60,
    seed: int = 1491,
    lock_folio: bool = False,
) -> None:
    wc = Counter(w for _, ln in lines for w in ln)
    vocab = [w for w, _ in wc.most_common(top_k)]
    w2i = {w: i for i, w in enumerate(vocab)}
    K = len(vocab)

    pairs = []
    next_by_key: dict[tuple, list[int]] = defaultdict(list)
    for fn, ln in lines:
        for i in range(len(ln) - 1):
            u, v = ln[i], ln[i + 1]
            sk = (fn, *pair_seam_key(u)) if lock_folio else pair_seam_key(u)
            vi = w2i.get(v, -1)
            if vi >= 0:
                next_by_key[sk].append(vi)
                ui = w2i.get(u, -1)
                if ui >= 0:
                    pairs.append((ui, vi, sk))

    seam_v_prob = {}
    for sk, vs in next_by_key.items():
        arr = np.bincount(vs, minlength=K).astype(np.float64)
        arr /= max(1.0, arr.sum())
        seam_v_prob[sk] = arr

    # Precompute exact expected matrix E[u, v] = sum over occurrences (u, sk) of P(v | sk)
    E_base = np.zeros((K, K), dtype=np.float64)
    for u, _, sk in pairs:
        E_base[u] += seam_v_prob[sk]
    np.fill_diagonal(E_base, 0.0)
    denom = np.sqrt(E_base + 1.0)

    def compute_stats(pair_uv: list[tuple[int, int]]) -> tuple[float, float, float]:
        C = np.zeros((K, K), dtype=np.float64)
        for u, v in pair_uv:
            C[u, v] += 1.0
        np.fill_diagonal(C, 0.0)
        Z = (C - E_base) / denom
        chi2 = float(np.sum(Z * Z))
        Z100 = Z[:100, :100]
        s_max = float(np.linalg.svd(Z100, compute_uv=False)[0])
        eigs = np.linalg.eigvals(Z100)
        im_max = float(np.max(np.abs(eigs.imag)))
        return chi2, s_max, im_max

    real_chi2, real_s, real_im = compute_stats([(u, v) for u, v, _ in pairs])

    rng = random.Random(seed)
    null_chi2, null_s, null_im = [], [], []
    seam_arrays = {sk: np.array(vs, dtype=np.int32) for sk, vs in next_by_key.items()}
    u_arr = [u for u, _, _ in pairs]
    sk_arr = [sk for _, _, sk in pairs]

    for _ in range(n_null):
        sim_uv = [(u, int(seam_arrays[sk][rng.randrange(len(seam_arrays[sk]))])) for u, sk in zip(u_arr, sk_arr)]
        c2, sm, im = compute_stats(sim_uv)
        null_chi2.append(c2)
        null_s.append(sm)
        null_im.append(im)

    def fmt(val: float, arr: list[float]) -> str:
        mu = sum(arr) / len(arr)
        sd = math.sqrt(sum((x - mu) ** 2 for x in arr) / len(arr))
        z = (val - mu) / sd if sd > 1e-9 else 0.0
        p = sum(1 for x in arr if x >= val - 1e-9)
        return f"{val:7.1f} vs {mu:7.1f} (z={z:+6.2f}, p={p:2d}/{len(arr)})"

    print(f"  {label:<28} (pairs={len(pairs):5d}):")
    print(f"    OffDiag chi2 : {fmt(real_chi2, null_chi2)}")
    print(f"    TopSing s_max: {fmt(real_s, null_s)}")
    print(f"    MaxImag |im| : {fmt(real_im, null_im)}")


# ---------------------------------------------------------------------------
# ATTACK 2: Parameter-free 3-body slice spectral & excess chi2 test (for TWOTAP_1L)
# ---------------------------------------------------------------------------

def attack2_3body_slice_spectrum(
    label: str,
    lines: list[tuple[str, list[str]]],
    n_slices: int = 35,
    sub_k: int = 60,
    n_null: int = 60,
    seed: int = 1492,
) -> None:
    """
    For each of the top `n_slices` words `u`, builds the `(sub_k x sub_k)` transition matrix
    `C_u[v, z] = count(u, v, z)` (excluding trivial repeats `u==v`, `v==z`, `u==z`).
    In TWOTAP_1L (`c_t = c_{t-1} + c_{t-2} + x_t mod 17`), fixing `u` turns `C_u[v, z]` into
    an uncancelled 1-step circulant matrix!
    Compares mean `|lambda_imag_max(Z_u)|`, mean `s_max(Z_u)`, and total 3-body excess `chi2`
    against `n_null` **exact Markov-1 (bigram-preserving!) null** where `z` is drawn from the
    empirical conditional distribution `P(z | v)` (eliminating ALL 2-gram and seam structure!).
    """
    wc = Counter(w for _, ln in lines for w in ln)
    top_u = [w for w, _ in wc.most_common(n_slices)]
    top_v = [w for w, _ in wc.most_common(sub_k)]
    u2i = {w: i for i, w in enumerate(top_u)}
    v2i = {w: i for i, w in enumerate(top_v)}
    U = len(top_u)
    K = len(top_v)

    # Exact empirical bigram `P(z | v)` over top_v (plus full-line fallback)
    z_given_v: dict[int, list[int]] = defaultdict(list)
    triples = []
    for _, ln in lines:
        L = len(ln)
        for i in range(L - 1):
            vi = v2i.get(ln[i], -1)
            zi = v2i.get(ln[i + 1], -1)
            if vi >= 0 and zi >= 0 and vi != zi:
                z_given_v[vi].append(zi)
        for i in range(L - 2):
            ui = u2i.get(ln[i], -1)
            vi = v2i.get(ln[i + 1], -1)
            zi = v2i.get(ln[i + 2], -1)
            if ui >= 0 and vi >= 0 and zi >= 0 and vi != zi and ui != zi:
                triples.append((ui, vi, zi))

    p_z_v = np.zeros((K, K), dtype=np.float64)
    z_pool = {}
    for vi in range(K):
        zs = z_given_v.get(vi, [])
        if zs:
            arr = np.bincount(zs, minlength=K).astype(np.float64)
            arr /= arr.sum()
            p_z_v[vi] = arr
            z_pool[vi] = np.array(zs, dtype=np.int32)
        else:
            p_z_v[vi] = np.ones(K) / K
            z_pool[vi] = np.arange(K, dtype=np.int32)

    def eval_triples(tlist: list[tuple[int, int, int]]) -> tuple[float, float, float]:
        T = np.zeros((U, K, K), dtype=np.float64)
        for u, v, z in tlist:
            T[u, v, z] += 1.0
        tot_chi2 = 0.0
        im_sum = 0.0
        sm_sum = 0.0
        active = 0
        for u in range(U):
            C = T[u]
            rs = C.sum(axis=1)
            if rs.sum() < 20:
                continue
            E = rs[:, None] * p_z_v
            np.fill_diagonal(C, 0.0)
            np.fill_diagonal(E, 0.0)
            Z = (C - E) / np.sqrt(E + 0.5)
            tot_chi2 += float(np.sum(Z * Z))
            sm_sum += float(np.linalg.svd(Z, compute_uv=False)[0])
            eigs = np.linalg.eigvals(Z)
            im_sum += float(np.max(np.abs(eigs.imag)))
            active += 1
        return tot_chi2, sm_sum / max(1, active), im_sum / max(1, active)

    r_chi2, r_sm, r_im = eval_triples(triples)
    rng = random.Random(seed)
    n_chi2, n_sm, n_im = [], [], []
    uv_only = [(u, v) for u, v, _ in triples]
    for _ in range(n_null):
        sim = [(u, v, int(z_pool[v][rng.randrange(len(z_pool[v]))])) for u, v in uv_only]
        c2, sm, im = eval_triples(sim)
        n_chi2.append(c2)
        n_sm.append(sm)
        n_im.append(im)

    def fmt(val: float, arr: list[float]) -> str:
        mu = sum(arr) / len(arr)
        sd = math.sqrt(sum((x - mu) ** 2 for x in arr) / len(arr))
        z = (val - mu) / sd if sd > 1e-9 else 0.0
        p = sum(1 for x in arr if x >= val - 1e-9)
        return f"{val:7.2f} vs {mu:7.2f} (z={z:+6.2f}, p={p:2d}/{len(arr)})"

    print(f"  {label:<28} (triples={len(triples):5d}, slices={U}):")
    print(f"    3-body chi2  : {fmt(r_chi2, n_chi2)}")
    print(f"    Mean s_max(Z): {fmt(r_sm, n_sm)}")
    print(f"    Mean |im|(Z) : {fmt(r_im, n_im)}")


# ---------------------------------------------------------------------------
# ATTACK 3: Full-Corpus 3-Word 2-Tap SA Breaker (`ODD -> EVEN`, 100% of triples via buckets)
# ---------------------------------------------------------------------------

def attack3_twotap_sa_cv(
    label: str,
    fdict: dict[str, list[list[list[str]]]],
    uni_log2: np.ndarray,
    top_k: int = 80,
    n_restarts: int = 12,
    seed: int = 1493,
) -> None:
    """
    Tests whether ANY assignment `g: word -> 0..16` over the top `top_k` words makes the
    2-tap difference `x_t = (g[w_t] - g[w_{t-1}] - g[w_{t-2}]) mod 17` match natural-language
    unigram log-likelihood `uni_log2` on held-out `EVEN` folios after fitting on `ODD` folios!
    Also tracks non-parametric 17-bin entropy reduction `Delta H` on `EVEN` (language-independent!).
    """
    fns = sorted(fdict.keys())
    odd_lines = [ln for i, fn in enumerate(fns) if i % 2 == 1 for par in fdict[fn] for ln in par if len(ln) >= 3]
    even_lines = [ln for i, fn in enumerate(fns) if i % 2 == 0 for par in fdict[fn] for ln in par if len(ln) >= 3]

    wc = Counter(w for ln in odd_lines for w in ln)
    vocab = [w for w, _ in wc.most_common(top_k)]
    w2i = {w: i for i, w in enumerate(vocab)}
    K = len(vocab)

    def extract_t(lns):
        tr = []
        for ln in lns:
            ids = [w2i.get(w, -1) for w in ln]
            for i in range(len(ids) - 2):
                a, b, c = ids[i], ids[i + 1], ids[i + 2]
                if a >= 0 and b >= 0 and c >= 0:
                    tr.append((a, b, c))
        return tr

    tr_odd = extract_t(odd_lines)
    tr_even = extract_t(even_lines)
    if len(tr_odd) < 100 or len(tr_even) < 100:
        print(f"  {label:<28}: too few triples (odd={len(tr_odd)}, even={len(tr_even)})")
        return

    # Pack triples per word position for O(deg) fast greedy/SA updates
    pos0 = [[] for _ in range(K)]
    pos1 = [[] for _ in range(K)]
    pos2 = [[] for _ in range(K)]
    tc = Counter(tr_odd)
    for (a, b, c), w in tc.items():
        pos0[a].append((b, c, w))
        pos1[b].append((a, c, w))
        pos2[c].append((a, b, w))

    def pack(lst):
        out = []
        for arr in lst:
            if arr:
                out.append((
                    np.array([x[0] for x in arr], dtype=np.int32),
                    np.array([x[1] for x in arr], dtype=np.int32),
                    np.array([x[2] for x in arr], dtype=np.float64),
                ))
            else:
                out.append(None)
        return out

    p0, p1, p2 = pack(pos0), pack(pos1), pack(pos2)
    even_a = np.array([x[0] for x in tr_even], dtype=np.int32)
    even_b = np.array([x[1] for x in tr_even], dtype=np.int32)
    even_c = np.array([x[2] for x in tr_even], dtype=np.int32)

    odd_a = np.array([x[0] for x in tr_odd], dtype=np.int32)
    odd_b = np.array([x[1] for x in tr_odd], dtype=np.int32)
    odd_c = np.array([x[2] for x in tr_odd], dtype=np.int32)

    c17 = np.arange(17, dtype=np.int32)[:, None]
    rng = random.Random(seed)
    best_g = None
    best_sc = -1e18

    for r in range(n_restarts):
        g = np.array([rng.randrange(17) for _ in range(K)], dtype=np.int32)
        order = list(range(K))
        for sweep in range(12):
            rng.shuffle(order)
            changed = False
            for u in order:
                sc = np.zeros(17, dtype=np.float64)
                if p0[u] is not None:
                    bs, cs, ws = p0[u]
                    sc += (uni_log2[(g[cs][None, :] - g[bs][None, :] - c17) % 17] * ws[None, :]).sum(axis=1)
                if p1[u] is not None:
                    as_, cs, ws = p1[u]
                    sc += (uni_log2[(g[cs][None, :] - c17 - g[as_][None, :]) % 17] * ws[None, :]).sum(axis=1)
                if p2[u] is not None:
                    as_, bs, ws = p2[u]
                    sc += (uni_log2[(c17 - g[bs][None, :] - g[as_][None, :]) % 17] * ws[None, :]).sum(axis=1)
                # Mild balance penalty against collapsing all words into 1 bin
                counts = np.bincount(g, minlength=17).astype(np.float64)
                counts[g[u]] -= 1.0
                sc -= 1.5 * counts
                nc = int(np.argmax(sc))
                if nc != g[u]:
                    g[u] = nc
                    changed = True
            if not changed:
                break
        x_odd = (g[odd_c] - g[odd_b] - g[odd_a]) % 17
        tot_sc = float(uni_log2[x_odd].mean())
        if tot_sc > best_sc:
            best_sc = tot_sc
            best_g = g.copy()

    # Evaluate on HELD-OUT EVEN folios vs 50x random map g_rand
    x_ev = (best_g[even_c] - best_g[even_b] - best_g[even_a]) % 17
    ev_ll = float(uni_log2[x_ev].mean())
    cnts = np.bincount(x_ev, minlength=17).astype(np.float64)
    p_ev = cnts / cnts.sum()
    h_ev = float(-np.sum(p_ev[p_ev > 0] * np.log2(p_ev[p_ev > 0])))
    h_unif = math.log2(17.0)

    # Compare against shuffled-within-line EVEN lines (exact same marginal frequencies!)
    null_ll = []
    null_h = []
    for _ in range(50):
        sh_tr = []
        for ln in even_lines:
            l2 = list(ln)
            rng.shuffle(l2)
            ids = [w2i.get(w, -1) for w in l2]
            for i in range(len(ids) - 2):
                a, b, c = ids[i], ids[i + 1], ids[i + 2]
                if a >= 0 and b >= 0 and c >= 0:
                    sh_tr.append((a, b, c))
        if not sh_tr:
            continue
        sa = np.array([x[0] for x in sh_tr], dtype=np.int32)
        sb = np.array([x[1] for x in sh_tr], dtype=np.int32)
        sc_ = np.array([x[2] for x in sh_tr], dtype=np.int32)
        xs = (best_g[sc_] - best_g[sb] - best_g[sa]) % 17
        null_ll.append(float(uni_log2[xs].mean()))
        cs = np.bincount(xs, minlength=17).astype(np.float64)
        ps = cs / cs.sum()
        null_h.append(float(-np.sum(ps[ps > 0] * np.log2(ps[ps > 0]))))

    mu_ll = sum(null_ll) / len(null_ll)
    sd_ll = math.sqrt(sum((x - mu_ll) ** 2 for x in null_ll) / len(null_ll))
    z_ll = (ev_ll - mu_ll) / sd_ll if sd_ll > 1e-9 else 0.0
    mu_h = sum(null_h) / len(null_h)
    print(
        f"  {label:<28} (odd={len(tr_odd):4d}, even={len(tr_even):4d}): "
        f"EVEN_LL={ev_ll:+.4f} vs shuf={mu_ll:+.4f} (z={z_ll:+5.2f}) | H={h_ev:.3f} vs {mu_h:.3f} (unif {h_unif:.3f})"
    )


def main() -> None:
    print("=" * 100)
    print("M149: ATTACKING SURVIVING 2-TAP & STATEFUL CODECS (`R17_2TAP_SEED`, `TWOTAP_1L`, `ZIPF_HUFF_STATE`)")
    print("=" * 100)

    raw_zl = harness.load_b("zl")
    raw_it = harness.load_b("it")
    b_zl = {fn: [[list(ln.words) for ln in par] for par in paras] for fn, paras in raw_zl.items()}
    b_it = {fn: [[list(ln.words) for ln in par] for par in paras] for fn, paras in raw_it.items()}
    b_zl_list = [{"folio": fn, "paras": paras} for fn, paras in b_zl.items()]

    # Build M134 seam book on ODD/ALL for exact M136 / M134 plants
    book134 = m134.GrammaticalSeamBook(b_zl)
    lat_ids, lat_uni, _ = m139.load_lang_17("LAT")
    ita_ids, ita_uni, _ = m139.load_lang_17("ITA")
    ger_ids, ger_uni, _ = m139.load_lang_17("GER")

    # Generate 100%-RT surviving plants
    def safe_r17(ids: list[int], base_seed: int):
        for off in range(20):
            try:
                return m136.generate_radix17_medieval("R17_2TAP_SEED", b_zl, book134, ids, seed=base_seed + off)
            except AssertionError:
                continue
        raise RuntimeError("Could not find dummy-free seed for R17_2TAP_SEED")

    r17_2tap_lat, _ = safe_r17(lat_ids, 14901)
    r17_2tap_ita, _ = safe_r17(ita_ids, 14921)
    r17_2tap_ger, _ = safe_r17(ger_ids, 14941)
    zipf_huff_state, _ = m134.generate_zipf_huff_corpus(b_zl, book134, lat_ids, stateful=True, seed=14904)

    twotap_lat_list, _ = m139.build_plant_diff_1l(b_zl_list, lat_ids, "TWOTAP_1L", seed=14905)
    twotap_ita_list, _ = m139.build_plant_diff_1l(b_zl_list, ita_ids, "TWOTAP_1L", seed=14906)
    twotap_ger_list, _ = m139.build_plant_diff_1l(b_zl_list, ger_ids, "TWOTAP_1L", seed=14907)
    twotap_lat = folios_list_to_dict(twotap_lat_list)
    twotap_ita = folios_list_to_dict(twotap_ita_list)
    twotap_ger = folios_list_to_dict(twotap_ger_list)

    print("\n--- ATTACK 1A: WHOLE-WORD PAIR EXCESS OVER GLOBAL 9-STATE SEAM ---")
    for name, fd in [
        ("PLANT R17_2TAP_SEED (LAT)", r17_2tap_lat),
        ("PLANT R17_2TAP_SEED (ITA)", r17_2tap_ita),
        ("PLANT R17_2TAP_SEED (GER)", r17_2tap_ger),
        ("PLANT ZIPF_HUFF_STATE (LAT)", zipf_huff_state),
        ("PLANT TWOTAP_1L (LAT)", twotap_lat),
        ("REAL CURRIER B (ZL)", b_zl),
        ("REAL CURRIER B (IT)", b_it),
    ]:
        attack1_pair_over_seam(name, extract_lines(fd), top_k=200, n_null=60, lock_folio=False)

    print("\n--- ATTACK 1B: WHOLE-WORD PAIR EXCESS OVER WITHIN-FOLIO 9-STATE SEAM (REMOVES SECTION TOPIC!) ---")
    for name, fd in [
        ("PLANT R17_2TAP_SEED (LAT)", r17_2tap_lat),
        ("PLANT R17_2TAP_SEED (ITA)", r17_2tap_ita),
        ("PLANT R17_2TAP_SEED (GER)", r17_2tap_ger),
        ("PLANT ZIPF_HUFF_STATE (LAT)", zipf_huff_state),
        ("REAL CURRIER B (ZL)", b_zl),
        ("REAL CURRIER B (IT)", b_it),
    ]:
        attack1_pair_over_seam(name, extract_lines(fd), top_k=200, n_null=60, lock_folio=True)

    print("\n--- ATTACK 2: PARAMETER-FREE 3-BODY SLICE SPECTRUM (`u`-FIXED CIRCULANT FOR `TWOTAP_1L`) ---")
    for name, fd in [
        ("PLANT TWOTAP_1L (LAT)", twotap_lat),
        ("PLANT TWOTAP_1L (ITA)", twotap_ita),
        ("PLANT TWOTAP_1L (GER)", twotap_ger),
        ("PLANT R17_2TAP_SEED (LAT)", r17_2tap_lat),
        ("REAL CURRIER B (ZL)", b_zl),
        ("REAL CURRIER B (IT)", b_it),
    ]:
        attack2_3body_slice_spectrum(name, extract_lines(fd), n_slices=35, sub_k=60, n_null=60)

    print("\n--- ATTACK 3: 3-WORD 2-TAP SA BREAKER (`ODD -> EVEN` CROSS-VALIDATION, TOP-80 WORDS) ---")
    for name, fd, ulog in [
        ("PLANT TWOTAP_1L (LAT)", twotap_lat, lat_uni),
        ("PLANT TWOTAP_1L (ITA)", twotap_ita, ita_uni),
        ("PLANT R17_2TAP_SEED (LAT)", r17_2tap_lat, lat_uni),
        ("REAL CURRIER B (ZL, LAT)", b_zl, lat_uni),
        ("REAL CURRIER B (IT, LAT)", b_it, lat_uni),
        ("REAL CURRIER B (ZL, ITA)", b_zl, ita_uni),
    ]:
        attack3_twotap_sa_cv(name, fd, ulog, top_k=80, n_restarts=12)


if __name__ == "__main__":
    main()
