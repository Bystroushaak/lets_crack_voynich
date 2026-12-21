"""
Two-disc relative rotation (Delta in [0, 360) deg) exhaustive scan of Astra's
reversible 2-sign pink-pointer machine (I583/I620) on physical f57v (I621).

Follows pre-registered plan.md (commit 4c52cacf) with zero parameter deviations.
Calls box.wheel.angle_rings.load() directly.
"""

import csv
import multiprocessing as mp
import os
import random
import re
import sys
import time
import zlib
from collections import Counter, defaultdict

import numpy as np

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))

from box import sources
from box.wheel import angle_rings as angle

OUT_DIR = os.path.dirname(os.path.abspath(__file__))
SEED = 20261221
A = angle.CELLS
CELLS = np.arange(A)
SPLIT = re.compile("ch|sh|.")
N_NULL = 50
N_ORD_SHUF = 20
N_WORKERS = 6

CONFIGS = [
    ("R1_R3_alt", (1, 3, 1, 3), (0, 2), (1, 3), 3),
    ("R1_R3_pair", (1, 1, 3, 3), (0, 1), (2, 3), 3),
    ("R1_R4_alt", (1, 4, 1, 4), (0, 2), (1, 3), 4),
    ("R1_R4_pair", (1, 1, 4, 4), (0, 1), (2, 3), 4),
]
SCHEDULES = [(g, o) for g in ("fixed", "follow") for o in range(4)]


def det_seed(*parts):
    key = "|".join(str(x) for x in parts).encode("utf-8")
    return SEED + (zlib.crc32(key) & 0x7FFFFFFF)


def build_ring_geom(ring_obj):
    signs = tuple(s for word in ring_obj.signs for s in word)
    mid = np.array([v for m in ring_obj.middles for v in m], dtype=np.int64)
    near = np.argmin(np.abs((CELLS[:, None] - mid + A // 2) % A - A // 2), axis=1).astype(np.int32)
    N = len(signs)
    p2 = [(signs[j], signs[(j + 1) % N]) for j in range(N)]
    return {"signs": signs, "mid": mid, "near": near, "N": N, "p2": p2}


def deal_matched_ring_geom(ring_obj, rng):
    items_signs = list(ring_obj.signs)
    by_len = defaultdict(list)
    for idx, s in enumerate(items_signs):
        by_len[len(s)].append(idx)
    new_signs_items = list(items_signs)
    for _, idxs in by_len.items():
        perm = list(idxs)
        rng.shuffle(perm)
        for dst, src in zip(idxs, perm):
            new_signs_items[dst] = items_signs[src]
    signs = tuple(s for word in new_signs_items for s in word)
    mid = np.array([v for m in ring_obj.middles for v in m], dtype=np.int64)
    near = np.argmin(np.abs((CELLS[:, None] - mid + A // 2) % A - A // 2), axis=1).astype(np.int32)
    N = len(signs)
    p2 = [(signs[j], signs[(j + 1) % N]) for j in range(N)]
    return {"signs": signs, "mid": mid, "near": near, "N": N, "p2": p2}


def precompute_ring_distinct(geom, M):
    rel = (CELLS[:, None, None] - M[None, :, :]) % A
    contacts = geom["near"][rel]
    pieces = geom["p2"]
    uniq_map = {}
    ids = np.empty(geom["N"], dtype=np.int32)
    for j, tup in enumerate(pieces):
        ids[j] = uniq_map.setdefault(tup, len(uniq_map))
    out = np.empty((4, A), dtype=np.int32)
    for k in range(4):
        arr = np.sort(ids[contacts[:, k, :]], axis=1)
        out[k] = 1 + np.count_nonzero(np.diff(arr, axis=1), axis=1)
    return out


def find_half_reversible(geom, dist_p2, M, arms, ps, g, o):
    pA, pB = ps
    kA = (o + (pA if g == "follow" else 0)) % 4
    kB = (o + (pB if g == "follow" else 0)) % 4
    dA = np.roll(dist_p2[kA], -arms[pA])
    dB = np.roll(dist_p2[kB], -arms[pB])
    hs = np.nonzero((dA == 17) & (dB == 17))[0]
    if len(hs) == 0:
        return [], [], []
    near = geom["near"]
    p2 = geom["p2"]
    armA, armB = arms[pA], arms[pB]
    MA, MB = M[kA], M[kB]
    uniq_list = []
    uniq_h = []
    seen = {}
    hs_int = [int(h) for h in hs]
    for h in hs_int:
        sA = frozenset(p2[int(near[(h + armA - int(MA[x])) % A])] for x in range(17))
        sB = frozenset(p2[int(near[(h + armB - int(MB[x])) % A])] for x in range(17))
        key = (sA, sB)
        if key not in seen:
            seen[key] = len(uniq_list)
            uniq_list.append(key)
            uniq_h.append(h)
    return hs_int, uniq_list, uniq_h


def build_rev_table_twodisc(ring_geoms, M, arms, out_ps, in_ps, r_in, g, o, h_out, h_in):
    tables = [None, None, None, None]
    for p in range(4):
        k = (o + (p if g == "follow" else 0)) % 4
        if p in out_ps:
            geom = ring_geoms[1]
            h = h_out
        else:
            geom = ring_geoms[r_in]
            h = h_in
        near = geom["near"]
        p2 = geom["p2"]
        arm = arms[p]
        Mk = M[k]
        d = {}
        for x in range(17):
            j = int(near[(h + arm - int(Mk[x])) % A])
            d[p2[j]] = x
        tables[p] = d
    return tables


def factor_admissible_two_ref(fsets, d_step, seq):
    L = len(seq)
    f1 = [frozenset(t[0] for t in s) for s in fsets]
    f2 = [frozenset(t[1] for t in s) for s in fsets]
    step = 1 if d_step == 1 else 3
    for p0 in range(4):
        p = p0
        i = 0
        ok = True
        while i + 2 <= L:
            if seq[i:i + 2] not in fsets[p]:
                ok = False
                break
            p = (p + step) & 3
            i += 2
        if ok and (i == L or seq[i] in f1[p]):
            return True
    for p0 in range(4):
        if seq[0] not in f2[p0]:
            continue
        p = (p0 + step) & 3
        i = 1
        ok = True
        while i + 2 <= L:
            if seq[i:i + 2] not in fsets[p]:
                ok = False
                break
            p = (p + step) & 3
            i += 2
        if ok and (i == L or seq[i] in f1[p]):
            return True
    return False


def eval_exact_aligned(fsets, d_step, seq_counts, min_len=2):
    step = 1 if d_step == 1 else 3
    hits = 0
    for seq, cnt in seq_counts.items():
        L = len(seq)
        if L < min_len or (L & 1):
            continue
        for p0 in (0, 1, 2, 3):
            p = p0
            ok = True
            for i in range(0, L, 2):
                if seq[i:i + 2] not in fsets[p]:
                    ok = False
                    break
                p = (p + step) & 3
            if ok:
                hits += cnt
                break
    return hits


def eval_factor_fast(fsets, d_step, seq_counts):
    f1 = tuple(frozenset(t[0] for t in s) for s in fsets)
    f2 = tuple(frozenset(t[1] for t in s) for s in fsets)
    step = 1 if d_step == 1 else 3
    hits = 0
    for seq, cnt in seq_counts.items():
        L = len(seq)
        matched = False
        for p0 in (0, 1, 2, 3):
            p = p0
            i = 0
            ok = True
            while i + 2 <= L:
                if seq[i:i + 2] not in fsets[p]:
                    ok = False
                    break
                p = (p + step) & 3
                i += 2
            if ok and (i == L or seq[i] in f1[p]):
                matched = True
                break
        if not matched:
            for p0 in (0, 1, 2, 3):
                if seq[0] not in f2[p0]:
                    continue
                p = (p0 + step) & 3
                i = 1
                ok = True
                while i + 2 <= L:
                    if seq[i:i + 2] not in fsets[p]:
                        ok = False
                        break
                    p = (p + step) & 3
                    i += 2
                if ok and (i == L or seq[i] in f1[p]):
                    matched = True
                    break
        if matched:
            hits += cnt
    return hits


def load_currier_b_samples(reading):
    odd_words, even_words = Counter(), Counter()
    odd_runs, even_runs = Counter(), Counter()
    odd_2w, even_2w = Counter(), Counter()
    even_run_lists = []
    for p in sources.pages(reading, language="B"):
        if p.name in ("f57v", "f66r"):
            continue
        m = re.match(r"f(\d+)", p.name)
        if not m:
            continue
        is_odd = (int(m.group(1)) % 2 == 1)
        w_cnt = odd_words if is_odd else even_words
        r_cnt = odd_runs if is_odd else even_runs
        p2_cnt = odd_2w if is_odd else even_2w
        for ln in p.lines():
            cur_words = []
            for w in ln:
                if w.uncertain or not w.written:
                    if cur_words:
                        r_cnt[tuple(u for tok in cur_words for u in tok)] += 1
                        for a, b in zip(cur_words, cur_words[1:]):
                            p2_cnt[a + b] += 1
                        if not is_odd and len(cur_words) >= 2:
                            even_run_lists.append(list(cur_words))
                        cur_words = []
                    continue
                txt = re.sub(r"c([ktpf])h", r"\1ch", w.written)
                units = tuple(SPLIT.findall(txt))
                w_cnt[units] += 1
                cur_words.append(units)
            if cur_words:
                r_cnt[tuple(u for tok in cur_words for u in tok)] += 1
                for a, b in zip(cur_words, cur_words[1:]):
                    p2_cnt[a + b] += 1
                if not is_odd and len(cur_words) >= 2:
                    even_run_lists.append(list(cur_words))
    return {
        "odd_word": odd_words,
        "even_word": even_words,
        "odd_run": odd_runs,
        "even_run": even_runs,
        "odd_2w": odd_2w,
        "even_2w": even_2w,
        "even_run_lists": even_run_lists,
    }


def compile_factored_seqs(seq_counts, out_ps, in_ps):
    seqs = list(seq_counts.keys())
    weights = np.array([seq_counts[s] for s in seqs], dtype=np.float64)
    n_s = len(seqs)
    pair_vocab = {None: 0}
    sign_vocab = {None: 0}
    for seq in seqs:
        for u in seq:
            sign_vocab.setdefault(u, len(sign_vocab))
        for i in range(len(seq) - 1):
            pair_vocab.setdefault(seq[i:i + 2], len(pair_vocab))
    out0, out1 = out_ps
    in0, in1 = in_ps

    compiled = {}
    for d_step in (1, -1):
        step = 1 if d_step == 1 else 3
        alns = []
        for p0 in range(4):
            for phase in (0, 1):
                o0_lists, o1_lists = [], []
                i0_lists, i1_lists = [], []
                of0 = np.zeros(n_s, dtype=np.int32)
                of1 = np.zeros(n_s, dtype=np.int32)
                os0 = np.zeros(n_s, dtype=np.int32)
                os1 = np.zeros(n_s, dtype=np.int32)
                if0 = np.zeros(n_s, dtype=np.int32)
                if1 = np.zeros(n_s, dtype=np.int32)
                is0 = np.zeros(n_s, dtype=np.int32)
                is1 = np.zeros(n_s, dtype=np.int32)
                max_o0 = max_o1 = max_i0 = max_i1 = 0
                for idx, seq in enumerate(seqs):
                    L = len(seq)
                    po0, po1, pi0, pi1 = [], [], [], []
                    p = p0
                    i = 0
                    if phase == 1:
                        sid = sign_vocab[seq[0]]
                        if p == out0:
                            os0[idx] = sid
                        elif p == out1:
                            os1[idx] = sid
                        elif p == in0:
                            is0[idx] = sid
                        else:
                            is1[idx] = sid
                        p = (p + step) & 3
                        i = 1
                    while i + 2 <= L:
                        pid = pair_vocab[seq[i:i + 2]]
                        if p == out0:
                            po0.append(pid)
                        elif p == out1:
                            po1.append(pid)
                        elif p == in0:
                            pi0.append(pid)
                        else:
                            pi1.append(pid)
                        p = (p + step) & 3
                        i += 2
                    if i < L:
                        sid = sign_vocab[seq[i]]
                        if p == out0:
                            of0[idx] = sid
                        elif p == out1:
                            of1[idx] = sid
                        elif p == in0:
                            if0[idx] = sid
                        else:
                            if1[idx] = sid
                    if len(po0) > max_o0:
                        max_o0 = len(po0)
                    if len(po1) > max_o1:
                        max_o1 = len(po1)
                    if len(pi0) > max_i0:
                        max_i0 = len(pi0)
                    if len(pi1) > max_i1:
                        max_i1 = len(pi1)
                    o0_lists.append(po0)
                    o1_lists.append(po1)
                    i0_lists.append(pi0)
                    i1_lists.append(pi1)

                def pad_arr(lists, mk):
                    arr = np.zeros((n_s, mk), dtype=np.int32)
                    for r, lst in enumerate(lists):
                        for c_idx, v in enumerate(lst):
                            arr[r, c_idx] = v
                    return arr

                alns.append({
                    "o0": pad_arr(o0_lists, max_o0),
                    "o1": pad_arr(o1_lists, max_o1),
                    "i0": pad_arr(i0_lists, max_i0),
                    "i1": pad_arr(i1_lists, max_i1),
                    "of0": of0, "of1": of1, "os0": os0, "os1": os1,
                    "if0": if0, "if1": if1, "is0": is0, "is1": is1,
                })
        compiled[d_step] = alns
    return {
        "seqs": seqs,
        "weights": weights,
        "n_s": n_s,
        "pair_vocab": pair_vocab,
        "sign_vocab": sign_vocab,
        "compiled": compiled,
    }


def build_half_bool_tables(uniq_pairs, pair_vocab, sign_vocab):
    n_t = len(uniq_pairs)
    n_p = len(pair_vocab)
    n_u = len(sign_vocab)
    hp0 = np.zeros((n_t, n_p), dtype=bool)
    hp1 = np.zeros((n_t, n_p), dtype=bool)
    hf0 = np.zeros((n_t, n_u), dtype=bool)
    hf1 = np.zeros((n_t, n_u), dtype=bool)
    hs0 = np.zeros((n_t, n_u), dtype=bool)
    hs1 = np.zeros((n_t, n_u), dtype=bool)
    # Index 0 is dummy ALWAYS_TRUE padding
    hp0[:, 0] = True
    hp1[:, 0] = True
    hf0[:, 0] = True
    hf1[:, 0] = True
    hs0[:, 0] = True
    hs1[:, 0] = True
    for i, (sA, sB) in enumerate(uniq_pairs):
        for pr in sA:
            pid = pair_vocab.get(pr)
            if pid is not None:
                hp0[i, pid] = True
            u0 = sign_vocab.get(pr[0])
            if u0 is not None:
                hf0[i, u0] = True
            u1 = sign_vocab.get(pr[1])
            if u1 is not None:
                hs0[i, u1] = True
        for pr in sB:
            pid = pair_vocab.get(pr)
            if pid is not None:
                hp1[i, pid] = True
            u0 = sign_vocab.get(pr[0])
            if u0 is not None:
                hf1[i, u0] = True
            u1 = sign_vocab.get(pr[1])
            if u1 is not None:
                hs1[i, u1] = True
    return hp0, hp1, hf0, hf1, hs0, hs1


def eval_half_masks(hp0, hp1, hf0, hf1, hs0, hs1, alns, is_outer):
    k0, k1 = ("o0", "o1") if is_outer else ("i0", "i1")
    f0, f1 = ("of0", "of1") if is_outer else ("if0", "if1")
    s0, s1 = ("os0", "os1") if is_outer else ("is0", "is1")
    masks = []
    for aln in alns:
        ok = hf0[:, aln[f0]] & hf1[:, aln[f1]] & hs0[:, aln[s0]] & hs1[:, aln[s1]]
        a0 = aln[k0]
        for col in range(a0.shape[1]):
            ok &= hp0[:, a0[:, col]]
        a1 = aln[k1]
        for col in range(a1.shape[1]):
            ok &= hp1[:, a1[:, col]]
        masks.append(ok)
    return masks


def exact_search_wheel_config(ring_geoms, dist_p2, M, arms, out_ps, in_ps, r_in, compiled_list, odd_runs_list, odd_words_list):
    n_ds = len(compiled_list)
    total_rev = 0
    total_uniq = 0
    # best[idx] = (best_2w, best_run, best_w4, g, o, d_step, h_out, h_in, fsets)
    best = [(-1, -1, -1, None, None, None, None, None, None) for _ in range(n_ds)]

    for g, o in SCHEDULES:
        h_out_all, uniq_out, h_out_u = find_half_reversible(ring_geoms[1], dist_p2[1], M, arms, out_ps, g, o)
        if not uniq_out:
            continue
        h_in_all, uniq_in, h_in_u = find_half_reversible(ring_geoms[r_in], dist_p2[r_in], M, arms, in_ps, g, o)
        if not uniq_in:
            continue
        total_rev += len(h_out_all) * len(h_in_all)
        total_uniq += len(uniq_out) * len(uniq_in)

        n_out = len(uniq_out)
        n_in = len(uniq_in)

        for idx in range(n_ds):
            comp = compiled_list[idx]
            pv, sv = comp["pair_vocab"], comp["sign_vocab"]
            w = comp["weights"]
            out_bt = build_half_bool_tables(uniq_out, pv, sv)
            in_bt = build_half_bool_tables(uniq_in, pv, sv)

            for d_step in (1, -1):
                alns = comp["compiled"][d_step]
                m_out = eval_half_masks(*out_bt, alns, is_outer=True)
                m_in = eval_half_masks(*in_bt, alns, is_outer=False)

                # Exact path-count upper bound UB[i, j] >= exact_score[i, j]
                ub = np.zeros((n_out, n_in), dtype=np.float64)
                for c in range(8):
                    # Cast to float64 for exact integer matrix product
                    ub += (m_out[c] * w) @ m_in[c].T.astype(np.float64)

                # Branch-and-bound in descending UB order
                flat_order = np.argsort(ub.ravel())[::-1]
                cur_best_2w = best[idx][0]
                for flat_idx in flat_order:
                    i = int(flat_idx // n_in)
                    j = int(flat_idx % n_in)
                    if ub[i, j] + 0.5 < cur_best_2w:
                        break
                    # Exact OR across all 8 alignments
                    any_ok = m_out[0][i] & m_in[0][j]
                    for c in range(1, 8):
                        any_ok |= (m_out[c][i] & m_in[c][j])
                    sc_2w = int(w[any_ok].sum())
                    if sc_2w >= cur_best_2w:
                        fsets = [None, None, None, None]
                        fsets[out_ps[0]], fsets[out_ps[1]] = uniq_out[i]
                        fsets[in_ps[0]], fsets[in_ps[1]] = uniq_in[j]
                        fsets_t = tuple(fsets)
                        sc_run = eval_exact_aligned(fsets_t, d_step, odd_runs_list[idx], 2)
                        sc_w4 = eval_exact_aligned(fsets_t, d_step, odd_words_list[idx], 4)
                        cand_key = (sc_2w, sc_run, sc_w4)
                        if cand_key > best[idx][:3]:
                            best[idx] = (sc_2w, sc_run, sc_w4, g, o, d_step, h_out_u[i], h_in_u[j], fsets_t)
                            cur_best_2w = sc_2w

    return total_rev, total_uniq, best


def eval_selected_on_even(sel, ds, n_ord_shuf=0, rng=None):
    if sel[3] is None:
        return 0, 0, 0, 0, float("nan"), 0
    _, _, _, g, o, d_step, h_out, h_in, fsets = sel
    ev_2w = eval_factor_fast(fsets, d_step, ds["even_2w"])
    ev_run = eval_exact_aligned(fsets, d_step, ds["even_run"], 2)
    ev_w4 = eval_exact_aligned(fsets, d_step, ds["even_word"], 4)
    if n_ord_shuf > 0 and ds.get("even_run_lists"):
        shuf_scores = []
        for _ in range(n_ord_shuf):
            sh_c = Counter()
            for wl in ds["even_run_lists"]:
                c = list(wl)
                rng.shuffle(c)
                for a, b in zip(c, c[1:]):
                    sh_c[a + b] += 1
            shuf_scores.append(eval_factor_fast(fsets, d_step, sh_c))
        gt_ord = sum(1 for x in shuf_scores if ev_2w > x)
        return ev_2w, ev_run, ev_w4, gt_ord, float(np.mean(shuf_scores)), len(shuf_scores)
    return ev_2w, ev_run, ev_w4, -1, float("nan"), 0


def build_planted_delta_control(ring_geoms, dist_p2, M, pink, zlb):
    # Pick reversible setting on R1_R3_alt with |Delta| >= 30 deg closest to -32 deg (3280)
    out_ps, in_ps, r_in = (0, 2), (1, 3), 3
    best_cand = None
    for g, o in SCHEDULES:
        ho, _, _ = find_half_reversible(ring_geoms[1], dist_p2[1], M, pink, out_ps, g, o)
        hi, _, _ = find_half_reversible(ring_geoms[3], dist_p2[3], M, pink, in_ps, g, o)
        if not ho or not hi:
            continue
        for h1 in ho:
            for h3 in hi:
                delta = (h3 - h1) % A
                dist0 = min(delta, A - delta)
                if dist0 >= 300:
                    d_target = min(abs(delta - 3280), A - abs(delta - 3280))
                    cand = (d_target, g, o, h1, h3, delta)
                    if best_cand is None or cand < best_cand:
                        best_cand = cand
    assert best_cand is not None, "No non-zero Delta reversible setting found on R1_R3_alt"
    _, g, o, h_out, h_in, delta = best_cand

    tables = build_rev_table_twodisc(ring_geoms, M, pink, out_ps, in_ps, r_in, g, o, h_out, h_in)
    inv_tables = [{x: out_t for out_t, x in tbl.items()} for tbl in tables]
    rng = random.Random(det_seed("PLANT_TWO_REV_DELTA"))

    # Verify 8 x 1,000 exact round-trip decoding
    plain = [rng.randrange(17) for _ in range(1000)]
    rt_ok = 0
    for start in range(4):
        for d_step in (1, -1):
            written = [s for j, x in enumerate(plain) for s in inv_tables[(start + d_step * j) % 4][x]]
            dec = [tables[(start + d_step * j) % 4][tuple(written[2 * j:2 * j + 2])] for j in range(len(plain))]
            rt_ok += int(dec == plain)
    assert rt_ok == 8, f"PLANT_TWO_REV_DELTA round-trip failed: {rt_ok}/8"

    oov_lists = zlb["even_run_lists"]

    def gen_split(n_lines):
        w_cnt, r_cnt, p2_cnt = Counter(), Counter(), Counter()
        run_lists = []
        for _ in range(n_lines):
            if rng.random() < 0.70:
                p = rng.randrange(4)
                n_turns = rng.randint(6, 8)
                seq = []
                for _ in range(n_turns):
                    seq.extend(inv_tables[p][rng.randrange(17)])
                    p = (p + 1) % 4
                seq_t = tuple(seq)
                # Segment into 3-5 words of length 3-5 signs (realistic mixed aligned/mid-pair breaks)
                wl = []
                pos = 0
                L = len(seq_t)
                while pos < L:
                    rem = L - pos
                    if rem <= 5:
                        wl.append(seq_t[pos:])
                        pos = L
                    else:
                        step_w = rng.randint(3, min(5, rem - 2))
                        wl.append(seq_t[pos:pos + step_w])
                        pos += step_w
                r_cnt[seq_t] += 1
                for tok in wl:
                    w_cnt[tok] += 1
                for a, b in zip(wl, wl[1:]):
                    p2_cnt[a + b] += 1
                if len(wl) >= 2:
                    run_lists.append(wl)
            else:
                wl = list(rng.choice(oov_lists))
                r_cnt[tuple(u for tok in wl for u in tok)] += 1
                for tok in wl:
                    w_cnt[tok] += 1
                for a, b in zip(wl, wl[1:]):
                    p2_cnt[a + b] += 1
                run_lists.append(wl)
        return w_cnt, r_cnt, p2_cnt, run_lists

    ow, orun, o2w, _ = gen_split(500)
    ew, erun, e2w, erlists = gen_split(500)
    return {
        "g": g, "o": o, "d": 1, "h_out": h_out, "h_in": h_in, "delta": delta,
        "rt": f"{rt_ok}x1000",
        "ds": {
            "odd_word": ow, "even_word": ew,
            "odd_run": orun, "even_run": erun,
            "odd_2w": o2w, "even_2w": e2w,
            "even_run_lists": erlists,
        },
    }


def write_tsv(path, rows):
    if not rows:
        return
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), delimiter="\t")
        w.writeheader()
        w.writerows(rows)


_G = {}


def _worker_null(args):
    kind, idx, out_ps, in_ps, r_in, comp_key = args
    if kind == "dealt":
        rg = _G["dealt_geoms"][idx]
        dp2 = _G["dealt_dist_p2"][idx]
        arms = _G["pink"]
    else:
        rg = _G["real_geoms"]
        dp2 = _G["real_dist_p2"]
        arms = _G["pert_arms"][idx]
    if comp_key == "plant":
        pds = _G["plant_ds"]
        n_rev, n_uniq, (sel,) = exact_search_wheel_config(
            rg, dp2, _G["M"], arms, out_ps, in_ps, r_in,
            [_G["plant_comp"]], [pds["odd_run"]], [pds["odd_word"]],
        )
        ev_2w, ev_run, ev_w4, _, _, _ = eval_selected_on_even(sel, pds, 0)
        return n_rev, n_uniq, ev_2w, ev_run, ev_w4
    else:
        comp_pair = _G["comps"][comp_key]
        n_rev, n_uniq, (sel_zl, sel_it) = exact_search_wheel_config(
            rg, dp2, _G["M"], arms, out_ps, in_ps, r_in,
            comp_pair, _G["odd_runs_pair"], _G["odd_words_pair"],
        )
        z_2w, z_run, z_w4, _, _, _ = eval_selected_on_even(sel_zl, _G["zlb"], 0)
        i_2w, i_run, i_w4, _, _, _ = eval_selected_on_even(sel_it, _G["itb"], 0)
        return n_rev, n_uniq, z_2w, z_run, z_w4, i_2w, i_run, i_w4


def main():
    t0 = time.time()
    rings = angle.load()
    M = np.array(rings[2].middles, dtype=np.int64).reshape(4, 17)
    pink = tuple(int(m[0]) for t, m in zip(rings[2].texts, rings[2].middles) if t == "v")
    assert pink == (3297, 651, 1550, 2355)

    real_geoms = {r: build_ring_geom(rings[r]) for r in (1, 3, 4)}
    real_dist_p2 = {r: precompute_ring_distinct(real_geoms[r], M) for r in (1, 3, 4)}

    # Built-in I620 Delta=0 sanity checks
    d0_r1r3 = []
    d0_r1r4 = []
    for g, o in SCHEDULES:
        ho, _, _ = find_half_reversible(real_geoms[1], real_dist_p2[1], M, pink, (0, 2), g, o)
        hi3, _, _ = find_half_reversible(real_geoms[3], real_dist_p2[3], M, pink, (1, 3), g, o)
        hi4, _, _ = find_half_reversible(real_geoms[4], real_dist_p2[4], M, pink, (1, 3), g, o)
        for h in sorted(set(ho) & set(hi3)):
            d0_r1r3.append((g, o, h))
        for h in sorted(set(ho) & set(hi4)):
            d0_r1r4.append((g, o, h))
    print(f"[Sanity I620 Delta=0] R1_R3_alt={d0_r1r3} (expected [('fixed', 2, 1098)]), R1_R4_alt={len(d0_r1r4)} (expected 0)", flush=True)
    assert d0_r1r3 == [("fixed", 2, 1098)], f"Sanity R1_R3_alt Delta=0 failed: {d0_r1r3}"
    assert len(d0_r1r4) == 0, f"Sanity R1_R4_alt Delta=0 failed: {d0_r1r4}"

    zlb = load_currier_b_samples("zl")
    itb = load_currier_b_samples("it")
    print(
        f"Loaded B (Xch, excl f57v/f66r): ZL odd_2w={zlb['odd_2w'].total()} even_2w={zlb['even_2w'].total()} even_run={zlb['even_run'].total()} "
        f"| IT odd_2w={itb['odd_2w'].total()} even_2w={itb['even_2w'].total()} even_run={itb['even_run'].total()}",
        flush=True,
    )

    # Verify factored vectorized scorer == unfactored reference on 500 ZL 2-word pairs
    test_sample = dict(list(zlb["even_2w"].items())[:500])
    comp_test = compile_factored_seqs(test_sample, (0, 2), (1, 3))
    tbl_ref = build_rev_table_twodisc(real_geoms, M, pink, (0, 2), (1, 3), 3, "fixed", 2, 1098, 1098)
    fs_ref = tuple(frozenset(t.keys()) for t in tbl_ref)
    out_bt_t = build_half_bool_tables([(fs_ref[0], fs_ref[2])], comp_test["pair_vocab"], comp_test["sign_vocab"])
    in_bt_t = build_half_bool_tables([(fs_ref[1], fs_ref[3])], comp_test["pair_vocab"], comp_test["sign_vocab"])
    for d_step in (1, -1):
        mo = eval_half_masks(*out_bt_t, comp_test["compiled"][d_step], True)
        mi = eval_half_masks(*in_bt_t, comp_test["compiled"][d_step], False)
        ok_vec = mo[0][0] & mi[0][0]
        for c in range(1, 8):
            ok_vec |= (mo[c][0] & mi[c][0])
        sc_vec = int(comp_test["weights"][ok_vec].sum())
        sc_ref = sum(cnt for seq, cnt in test_sample.items() if factor_admissible_two_ref(fs_ref, d_step, seq))
        assert sc_vec == sc_ref, f"Factored scorer mismatch for d={d_step}: {sc_vec} != {sc_ref}"
    print("[Sanity Factored Scorer] 100% exact match with reference on 500 2-word pairs (d=+1 & d=-1).", flush=True)

    # Precompute 50x DEALT_MATCHED and 50x PERTURBED_CROSS
    rng_null = random.Random(det_seed("NULL_WHEELS"))
    dealt_geoms_list = []
    dealt_dist_p2_list = []
    for _ in range(N_NULL):
        dg = {r: deal_matched_ring_geom(rings[r], rng_null) for r in (1, 3, 4)}
        dealt_geoms_list.append(dg)
        dealt_dist_p2_list.append({r: precompute_ring_distinct(dg[r], M) for r in (1, 3, 4)})
    pert_arms_list = [tuple(sorted(rng_null.randrange(A) for _ in range(4))) for _ in range(N_NULL)]

    # Compile odd 2-word datasets for both pointer-split topologies: alt=(0,2)|(1,3) and pair=(0,1)|(2,3)
    comps = {
        "alt": [compile_factored_seqs(zlb["odd_2w"], (0, 2), (1, 3)), compile_factored_seqs(itb["odd_2w"], (0, 2), (1, 3))],
        "pair": [compile_factored_seqs(zlb["odd_2w"], (0, 1), (2, 3)), compile_factored_seqs(itb["odd_2w"], (0, 1), (2, 3))],
    }

    plant = build_planted_delta_control(real_geoms, real_dist_p2, M, pink, zlb)
    plant_comp = compile_factored_seqs(plant["ds"]["odd_2w"], (0, 2), (1, 3))
    print(
        f"[Control Setup] PLANT_TWO_REV_DELTA: R1_R3_alt {plant['g']}/{plant['o']}/d={plant['d']}/"
        f"h_out={plant['h_out']/10:.1f}/h_in={plant['h_in']/10:.1f}/Delta={plant['delta']/10:.1f} deg, RT={plant['rt']}",
        flush=True,
    )

    _G.update({
        "M": M, "pink": pink,
        "real_geoms": real_geoms, "real_dist_p2": real_dist_p2,
        "dealt_geoms": dealt_geoms_list, "dealt_dist_p2": dealt_dist_p2_list,
        "pert_arms": pert_arms_list,
        "comps": comps,
        "odd_runs_pair": [zlb["odd_run"], itb["odd_run"]],
        "odd_words_pair": [zlb["odd_word"], itb["odd_word"]],
        "zlb": zlb, "itb": itb,
        "plant_ds": plant["ds"], "plant_comp": plant_comp,
    })

    ctx = mp.get_context("fork")
    rng_ord = random.Random(det_seed("ORD_SHUF"))
    rows = []

    print("\n=== EXHAUSTIVE 103,680,000-SETTING TWO-DISC DELTA SCAN (0.1 DEG) ===", flush=True)
    with ctx.Pool(N_WORKERS) as pool:
        for cfg_name, arm_rings, out_ps, in_ps, r_in in CONFIGS:
            t_cfg = time.time()
            ckey = "alt" if out_ps == (0, 2) else "pair"
            n_rev, n_uniq, (sel_zl, sel_it) = exact_search_wheel_config(
                real_geoms, real_dist_p2, M, pink, out_ps, in_ps, r_in,
                comps[ckey], [zlb["odd_run"], itb["odd_run"]], [zlb["odd_word"], itb["odd_word"]],
            )
            z_2w, z_run, z_w4, z_gt_ord, z_shuf_m, _ = eval_selected_on_even(sel_zl, zlb, N_ORD_SHUF, rng_ord)
            i_2w, i_run, i_w4, i_gt_ord, i_shuf_m, _ = eval_selected_on_even(sel_it, itb, N_ORD_SHUF, rng_ord)

            dealt_res = pool.map(_worker_null, [("dealt", i, out_ps, in_ps, r_in, ckey) for i in range(N_NULL)])
            pert_res = pool.map(_worker_null, [("pert", i, out_ps, in_ps, r_in, ckey) for i in range(N_NULL)])

            d_nrev = [x[0] for x in dealt_res]
            d_z2w = [x[2] for x in dealt_res]
            d_i2w = [x[5] for x in dealt_res]
            p_nrev = [x[0] for x in pert_res]
            p_z2w = [x[2] for x in pert_res]
            p_i2w = [x[5] for x in pert_res]

            def fmt_sel(sel):
                if sel[3] is None:
                    return "none"
                g, o, d, ho, hi = sel[3], sel[4], sel[5], sel[6], sel[7]
                dl = (hi - ho) % A
                return f"{g}/{o}/d={d}/ho={ho/10:.1f}/hi={hi/10:.1f}/D={dl/10:.1f}"

            row = {
                "config": cfg_name,
                "arm_rings": ",".join(map(str, arm_rings)),
                "n_rev_total": n_rev,
                "n_rev_uniq_tbl": n_uniq,
                "dealt_nrev_mean": f"{np.mean(d_nrev):.1f}",
                "dealt_nrev_gt_real": f"{sum(1 for x in d_nrev if x > n_rev)}/{N_NULL}",
                "pert_nrev_mean": f"{np.mean(p_nrev):.1f}",
                "zl_sel": fmt_sel(sel_zl),
                "zl_even_2w": z_2w,
                "zl_even_2w_tot": zlb["even_2w"].total(),
                "zl_even_2w_pct": f"{100 * z_2w / zlb['even_2w'].total():.2f}",
                "zl_ord_shuf_mean": f"{z_shuf_m:.1f}" if not np.isnan(z_shuf_m) else "",
                "zl_gt_ord": f"{z_gt_ord}/{N_ORD_SHUF}",
                "zl_even_run": z_run,
                "zl_even_w4": z_w4,
                "dealt_zl_2w_mean": f"{np.mean(d_z2w):.1f}",
                "gt_dealt_zl_2w": f"{sum(1 for x in d_z2w if z_2w > x)}/{N_NULL}",
                "pert_zl_2w_mean": f"{np.mean(p_z2w):.1f}",
                "gt_pert_zl_2w": f"{sum(1 for x in p_z2w if z_2w > x)}/{N_NULL}",
                "it_sel": fmt_sel(sel_it),
                "it_even_2w": i_2w,
                "it_even_2w_tot": itb["even_2w"].total(),
                "it_ord_shuf_mean": f"{i_shuf_m:.1f}" if not np.isnan(i_shuf_m) else "",
                "it_gt_ord": f"{i_gt_ord}/{N_ORD_SHUF}",
                "it_even_run": i_run,
                "it_even_w4": i_w4,
                "gt_dealt_it_2w": f"{sum(1 for x in d_i2w if i_2w > x)}/{N_NULL}",
                "gt_pert_it_2w": f"{sum(1 for x in p_i2w if i_2w > x)}/{N_NULL}",
            }
            rows.append(row)
            print(
                f"  {cfg_name:11s} ({time.time() - t_cfg:4.1f}s) | rev={n_rev:6d} (uniq={n_uniq:5d}, dealt>real={row['dealt_nrev_gt_real']} m={row['dealt_nrev_mean']}) "
                f"| ZL 2w={z_2w:4d}/{zlb['even_2w'].total()} ({row['zl_even_2w_pct']}%, ord {z_gt_ord}/20 vs {row['zl_ord_shuf_mean']}, run={z_run}) "
                f"dealt={row['gt_dealt_zl_2w']}({row['dealt_zl_2w_mean']}) pert={row['gt_pert_zl_2w']}({row['pert_zl_2w_mean']}) "
                f"| IT 2w={i_2w:4d} ord={i_gt_ord}/20 dealt={row['gt_dealt_it_2w']} pert={row['gt_pert_it_2w']}",
                flush=True,
            )

        # Positive planted control PLANT_TWO_REV_DELTA
        t_p = time.time()
        pds = plant["ds"]
        pn_rev, pn_uniq, (p_sel,) = exact_search_wheel_config(
            real_geoms, real_dist_p2, M, pink, (0, 2), (1, 3), 3,
            [plant_comp], [pds["odd_run"]], [pds["odd_word"]],
        )
        p_2w, p_run, p_w4, p_gt_ord, p_shuf_m, _ = eval_selected_on_even(p_sel, pds, N_ORD_SHUF, rng_ord)
        pd_res = pool.map(_worker_null, [("dealt", i, (0, 2), (1, 3), 3, "plant") for i in range(N_NULL)])
        pp_res = pool.map(_worker_null, [("pert", i, (0, 2), (1, 3), 3, "plant") for i in range(N_NULL)])
        pd_2w = [x[2] for x in pd_res]
        pd_run = [x[3] for x in pd_res]
        pp_2w = [x[2] for x in pp_res]
        pp_run = [x[3] for x in pp_res]
        pg, po, pd_s, pho, phi = p_sel[3], p_sel[4], p_sel[5], p_sel[6], p_sel[7]
        p_dl = (phi - pho) % A
        rows.append({
            "config": f"PLANT_TWO_REV_DELTA(RT={plant['rt']})",
            "arm_rings": "1,3,1,3",
            "n_rev_total": pn_rev,
            "n_rev_uniq_tbl": pn_uniq,
            "dealt_nrev_mean": "",
            "dealt_nrev_gt_real": "",
            "pert_nrev_mean": "",
            "zl_sel": f"{pg}/{po}/d={pd_s}/ho={pho/10:.1f}/hi={phi/10:.1f}/D={p_dl/10:.1f}",
            "zl_even_2w": p_2w,
            "zl_even_2w_tot": pds["even_2w"].total(),
            "zl_even_2w_pct": f"{100 * p_2w / pds['even_2w'].total():.2f}",
            "zl_ord_shuf_mean": f"{p_shuf_m:.1f}",
            "zl_gt_ord": f"{p_gt_ord}/{N_ORD_SHUF}",
            "zl_even_run": p_run,
            "zl_even_w4": p_w4,
            "dealt_zl_2w_mean": f"{np.mean(pd_2w):.1f}",
            "gt_dealt_zl_2w": f"{sum(1 for x in pd_2w if p_2w > x)}/{N_NULL}",
            "pert_zl_2w_mean": f"{np.mean(pp_2w):.1f}",
            "gt_pert_zl_2w": f"{sum(1 for x in pp_2w if p_2w > x)}/{N_NULL}",
            "it_sel": f"dealt_run={sum(1 for x in pd_run if p_run > x)}/{N_NULL}(m={np.mean(pd_run):.1f})",
            "it_even_2w": p_2w,
            "it_even_2w_tot": pds["even_2w"].total(),
            "it_ord_shuf_mean": f"pert_run={sum(1 for x in pp_run if p_run > x)}/{N_NULL}(m={np.mean(pp_run):.1f})",
            "it_gt_ord": f"{p_gt_ord}/{N_ORD_SHUF}",
            "it_even_run": p_run,
            "it_even_w4": p_w4,
            "gt_dealt_it_2w": f"{sum(1 for x in pd_2w if p_2w > x)}/{N_NULL}",
            "gt_pert_it_2w": f"{sum(1 for x in pp_2w if p_2w > x)}/{N_NULL}",
        })
        print(
            f"  PLANT_DELTA ({time.time() - t_p:4.1f}s) | rec={pg}/{po}/d={pd_s}/ho={pho/10:.1f}/hi={phi/10:.1f}/D={p_dl/10:.1f} "
            f"| 2w={p_2w}/{pds['even_2w'].total()} ({100*p_2w/pds['even_2w'].total():.1f}%, ord {p_gt_ord}/20 vs {p_shuf_m:.1f}) "
            f"dealt={sum(1 for x in pd_2w if p_2w > x)}/{N_NULL}({np.mean(pd_2w):.1f}) pert={sum(1 for x in pp_2w if p_2w > x)}/{N_NULL}({np.mean(pp_2w):.1f}) "
            f"| run={p_run}/500 dealt={sum(1 for x in pd_run if p_run > x)}/{N_NULL} pert={sum(1 for x in pp_run if p_run > x)}/{N_NULL}",
            flush=True,
        )

    write_tsv(os.path.join(OUT_DIR, "twodisc_delta_reversible.tsv"), rows)
    print(f"\nDone in {time.time() - t0:.1f}s.", flush=True)


if __name__ == "__main__":
    main()
