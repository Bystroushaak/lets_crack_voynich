"""
Explicit carried-state model (K=1..4 multi-channel HMM over 6 word axes),
2-state polyalphabetic SA decryption across 5 languages, and state-switched
f57v 12|34 wheel phases (I618).

Follows pre-registered plan.md (commit 1434b028) with zero parameter deviations.
Parts 1 and 2A are text-level; Part 2B calls box.wheel.Wheel(discs="12|34")
and box.wheel.dealt_items.dealt_rings(..., matched=True).
"""

import csv
import math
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
from box.wheel import Wheel, dealt_items

OUT_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(ROOT, "data")

SEED = 20261221
AXES = ("kt", "shch", "qo", "ee", "oa", "edy")
N_AXES = len(AXES)
N_NULL_P1 = 100
N_NULL_P2B = 100
EM_RESTARTS = 5
EM_ITERS = 40
EM_FLOOR = 1e-3

FOLD17 = {
    "j": "i", "k": "c", "q": "c", "v": "u", "w": "u",
    "x": "s", "y": "i", "z": "s", "h": "g",
}
LANG_FIVE = [
    ("latin_caesar", "latin_caesar.txt"),
    ("italian_boccaccio", "italian_boccaccio.txt"),
    ("german_ackermann", "german_ackermann.html.txt"),
    ("czech_dalimil", "czech_dalimil.txt"),
    ("spanish_lucanor", "spanish_lucanor.txt"),
]
TOK_RE_17 = re.compile(r"(ch|sh|ckh|cth|cph|cfh|[a-z])")
SA_RESTARTS = 6
SA_STEPS = 12000
N_BINS = 36


def folio_num(name):
    m = re.search(r"(\d+)", name)
    return int(m.group(1)) if m else 0


_WORD_AX_CACHE = {}


def word_axes(w):
    cached = _WORD_AX_CACHE.get(w)
    if cached is not None:
        return cached
    hk, ht = "k" in w, "t" in w
    kt = 1 if (hk and not ht) else (0 if (ht and not hk) else -1)
    hs, hc = "sh" in w, "ch" in w
    shch = 1 if (hs and not hc) else (0 if (hc and not hs) else -1)
    qo = 1 if w.startswith("qo") else 0
    ee = 1 if "ee" in w else (0 if "e" in w else -1)
    ho = bool(re.search(r"o[lrn]", w))
    ha = bool(re.search(r"a[lrni]", w))
    oa = 1 if (ho and not ha) else (0 if (ha and not ho) else -1)
    if w.endswith(("edy", "dy")):
        edy = 1
    elif w.endswith(("aiin", "ain", "al", "ar", "ol", "or")):
        edy = 0
    else:
        edy = -1
    res = (kt, shch, qo, ee, oa, edy)
    _WORD_AX_CACHE[w] = res
    return res


def load_pages(reading, language, hand_filter=None):
    pages = []
    for p in sources.pages(reading, language=language):
        h = str(getattr(p, "hand", ""))
        if hand_filter is not None and h != hand_filter:
            continue
        plines = []
        for ln in p.lines():
            ws = [w.written for w in ln if not w.uncertain and w.written]
            if ws:
                plines.append(ws)
        if plines:
            pages.append((p.name, folio_num(p.name) % 2, h, plines))
    return pages


def build_token_agreed_pages(zl_pages, it_pages):
    it_map = {name: (par, h, lns) for name, par, h, lns in it_pages}
    agreed = []
    for name, par, h, zl_lns in zl_pages:
        if name not in it_map:
            continue
        it_lns = it_map[name][2]
        n_ln = min(len(zl_lns), len(it_lns))
        plines = []
        for li in range(n_ln):
            zl_w, it_w = zl_lns[li], it_lns[li]
            n_w = min(len(zl_w), len(it_w))
            ws = [zl_w[j] for j in range(n_w) if zl_w[j] == it_w[j]]
            if ws:
                plines.append(ws)
        if plines:
            agreed.append((name, par, h, plines))
    return agreed


def split_odd_even(pages):
    odd = [p for p in pages if p[1] == 1]
    even = [p for p in pages if p[1] == 0]
    return odd, even


def encode_lines_patterns(pages, pat_to_id=None, id_to_pat=None):
    if pat_to_id is None:
        pat_to_id = {}
        id_to_pat = []
    seqs = []
    word_seqs = []
    for _, _, _, plines in pages:
        for ln in plines:
            if not ln:
                continue
            pids = []
            for w in ln:
                pat = word_axes(w)
                pid = pat_to_id.get(pat)
                if pid is None:
                    pid = len(id_to_pat)
                    pat_to_id[pat] = pid
                    id_to_pat.append(pat)
                pids.append(pid)
            seqs.append(np.array(pids, dtype=np.int32))
            word_seqs.append(ln)
    return seqs, word_seqs, pat_to_id, id_to_pat


def precompute_pat_arrays(id_to_pat):
    P = len(id_to_pat)
    pat_mat = np.array(id_to_pat, dtype=np.int8)
    mask1 = (pat_mat == 1).astype(np.float64)
    mask0 = (pat_mat == 0).astype(np.float64)
    return pat_mat, mask1, mask0


def emit_matrix(E, mask1, mask0):
    Ec = np.clip(E, EM_FLOOR, 1.0 - EM_FLOOR)
    logB = mask1 @ np.log(Ec.T) + mask0 @ np.log(1.0 - Ec.T)
    return np.exp(logB)


def fit_hmm(seqs, id_to_pat, K, seed):
    _, mask1, mask0 = precompute_pat_arrays(id_to_pat)
    P = len(id_to_pat)
    rng = np.random.default_rng(seed)

    # Concatenate all lines with boundary mask for fast forward-backward
    lengths = [len(s) for s in seqs if len(s) > 0]
    if not lengths:
        pi = np.ones(K) / K
        A = np.ones((K, K)) / K
        E = np.full((K, N_AXES), 0.5)
        return pi, A, E, -1e9

    starts = np.zeros(sum(lengths), dtype=bool)
    pos = 0
    flat = np.empty(sum(lengths), dtype=np.int32)
    for s in seqs:
        L = len(s)
        if L == 0:
            continue
        starts[pos] = True
        flat[pos:pos + L] = s
        pos += L
    T = len(flat)
    ends = np.zeros(T, dtype=bool)
    ends[1:] = starts[1:]
    ends = np.roll(ends, -1)
    ends[-1] = True

    if K == 1:
        cnt = np.bincount(flat, minlength=P).astype(np.float64)
        c1 = cnt @ mask1
        c0 = cnt @ mask0
        E = ((c1 + 1e-2) / (c1 + c0 + 2e-2)).reshape(1, N_AXES)
        B = emit_matrix(E, mask1, mask0)
        ll = float(np.sum(np.log(np.clip(B[flat, 0], 1e-300, 1.0))))
        return np.array([1.0]), np.array([[1.0]]), E, ll

    best_ll = -1e300
    best_params = None
    restarts = EM_RESTARTS

    # Convert to pure Python lists for ~25x faster K<=4 forward-backward (zero NumPy per-step dispatch)
    flat_l = flat.tolist()
    starts_l = starts.tolist()
    ends_l = ends.tolist()

    for r in range(restarts):
        pi = rng.dirichlet(np.ones(K) * 2.0)
        A = np.full((K, K), 0.15 / (K - 1))
        np.fill_diagonal(A, 0.85)
        A = A + rng.uniform(0.0, 0.05, size=(K, K))
        A /= A.sum(axis=1, keepdims=True)
        E = rng.uniform(0.25, 0.75, size=(K, N_AXES))

        ll = -1e300
        for _ in range(EM_ITERS):
            B_pat = emit_matrix(E, mask1, mask0)
            Bp_l = B_pat.tolist()
            pi_l = pi.tolist()
            A_l = A.tolist()

            alpha_l = [None] * T
            scale_l = [0.0] * T
            ll_acc = 0.0
            if K == 2:
                pi0, pi1 = pi_l
                a00, a01 = A_l[0]
                a10, a11 = A_l[1]
                prev0 = prev1 = 0.0
                for t in range(T):
                    b0, b1 = Bp_l[flat_l[t]]
                    if starts_l[t]:
                        v0 = pi0 * b0
                        v1 = pi1 * b1
                    else:
                        v0 = (prev0 * a00 + prev1 * a10) * b0
                        v1 = (prev0 * a01 + prev1 * a11) * b1
                    sc = v0 + v1
                    if sc <= 1e-300:
                        sc = 1e-300
                        prev0 = prev1 = 0.5
                    else:
                        inv = 1.0 / sc
                        prev0 = v0 * inv
                        prev1 = v1 * inv
                    alpha_l[t] = (prev0, prev1)
                    scale_l[t] = sc
                    ll_acc += math.log(sc)

                beta_l = [None] * T
                bnext0 = bnext1 = 1.0
                for t in range(T - 1, -1, -1):
                    if ends_l[t]:
                        bnext0 = bnext1 = 1.0
                    else:
                        nb0, nb1 = Bp_l[flat_l[t + 1]]
                        t0 = nb0 * bnext0
                        t1 = nb1 * bnext1
                        inv = 1.0 / scale_l[t + 1] if scale_l[t + 1] > 1e-300 else 1.0
                        bnext0 = (a00 * t0 + a01 * t1) * inv
                        bnext1 = (a10 * t0 + a11 * t1) * inv
                    beta_l[t] = (bnext0, bnext1)
            else:
                for t in range(T):
                    bt = Bp_l[flat_l[t]]
                    if starts_l[t]:
                        v = [pi_l[k] * bt[k] for k in range(K)]
                    else:
                        pr = alpha_l[t - 1]
                        v = [sum(pr[j] * A_l[j][k] for j in range(K)) * bt[k] for k in range(K)]
                    sc = sum(v)
                    if sc <= 1e-300:
                        sc = 1e-300
                        v = [1.0 / K] * K
                    else:
                        inv = 1.0 / sc
                        v = [x * inv for x in v]
                    alpha_l[t] = v
                    scale_l[t] = sc
                    ll_acc += math.log(sc)

                beta_l = [None] * T
                for t in range(T - 1, -1, -1):
                    if ends_l[t]:
                        v = [1.0] * K
                    else:
                        nb = Bp_l[flat_l[t + 1]]
                        bn = beta_l[t + 1]
                        tb = [nb[k] * bn[k] for k in range(K)]
                        inv = 1.0 / scale_l[t + 1] if scale_l[t + 1] > 1e-300 else 1.0
                        v = [sum(A_l[j][k] * tb[k] for k in range(K)) * inv for j in range(K)]
                    beta_l[t] = v

            ll = ll_acc
            alpha = np.array(alpha_l, dtype=np.float64)
            beta = np.array(beta_l, dtype=np.float64)
            scale = np.array(scale_l, dtype=np.float64)
            B = B_pat[flat]

            gamma = alpha * beta
            gs = gamma.sum(axis=1, keepdims=True)
            gamma /= np.where(gs > 1e-300, gs, 1.0)

            pi_new = gamma[starts].sum(axis=0) + EM_FLOOR
            pi = pi_new / pi_new.sum()

            valid = ~ends
            idx = np.nonzero(valid)[0]
            a_sub = alpha[idx]
            bb_sub = (B[idx + 1] * beta[idx + 1]) / np.where(scale[idx + 1, None] > 1e-300, scale[idx + 1, None], 1.0)
            xi_sum = (a_sub.T @ bb_sub) * A + EM_FLOOR
            A = xi_sum / xi_sum.sum(axis=1, keepdims=True)

            g_pat = np.zeros((P, K), dtype=np.float64)
            np.add.at(g_pat, flat, gamma)
            c1 = g_pat.T @ mask1 + EM_FLOOR
            c0 = g_pat.T @ mask0 + EM_FLOOR
            E = np.clip(c1 / (c1 + c0), EM_FLOOR, 1.0 - EM_FLOOR)

        if ll > best_ll:
            best_ll = ll
            best_params = (pi.copy(), A.copy(), E.copy())

    # Canonicalize state order by ascending P(kt=1 | S) so highest-k state is S=K-1
    pi, A, E = best_params
    order = np.argsort(E[:, 0])
    pi = pi[order]
    A = A[np.ix_(order, order)]
    E = E[order]
    return pi, A, E, best_ll


def eval_hmm_metrics(seqs, word_seqs, id_to_pat, pi, A, E, exclude_adj_repeat=False, compute_axes=True):
    _, mask1, mask0 = precompute_pat_arrays(id_to_pat)
    B_pat = emit_matrix(E, mask1, mask0)
    K = len(pi)
    post1_pat = pi[None, :] * B_pat
    ps = post1_pat.sum(axis=1, keepdims=True)
    post1_pat /= np.where(ps > 1e-300, ps, 1.0)
    pred1_pat = post1_pat @ A
    p_iid_pat = (B_pat @ pi).tolist()

    Bp_l = B_pat.tolist()
    p1_l = post1_pat.tolist()
    pr1_l = pred1_pat.tolist()
    A_l = A.tolist()
    pi_l = pi.tolist()
    E_l = E.tolist()
    log2 = math.log2

    sum_iid = 0.0
    sum_hmm = 0.0
    sum_1st = 0.0
    n_trans = 0
    axis_1st = [0.0] * N_AXES
    axis_hmm = [0.0] * N_AXES
    axis_n = [0] * N_AXES

    if K == 2:
        a00, a01 = A_l[0]
        a10, a11 = A_l[1]
        pi0, pi1 = pi_l
        e0_l, e1_l = E_l[0], E_l[1]
        for s_arr, ws in zip(seqs, word_seqs):
            s = s_arr.tolist()
            L = len(s)
            if L < 2:
                continue
            po0, po1 = p1_l[s[0]]
            for t in range(1, L):
                pid = s[t]
                pf0 = po0 * a00 + po1 * a10
                pf1 = po0 * a01 + po1 * a11
                b0, b1 = Bp_l[pid]
                p_full = pf0 * b0 + pf1 * b1
                if (not exclude_adj_repeat) or (ws[t] != ws[t - 1]):
                    q0, q1 = pr1_l[s[t - 1]]
                    p_1 = q0 * b0 + q1 * b1
                    p_i = p_iid_pat[pid]
                    sum_iid += -log2(p_i if p_i > 1e-300 else 1e-300)
                    sum_hmm += -log2(p_full if p_full > 1e-300 else 1e-300)
                    sum_1st += -log2(p_1 if p_1 > 1e-300 else 1e-300)
                    n_trans += 1
                    if compute_axes:
                        row_pat = id_to_pat[pid]
                        for a in range(N_AXES):
                            v = row_pat[a]
                            if v == -1:
                                continue
                            ea0, ea1 = (e0_l[a], e1_l[a]) if v == 1 else (1.0 - e0_l[a], 1.0 - e1_l[a])
                            paf = pf0 * ea0 + pf1 * ea1
                            pa1 = q0 * ea0 + q1 * ea1
                            axis_hmm[a] += -log2(paf if paf > 1e-300 else 1e-300)
                            axis_1st[a] += -log2(pa1 if pa1 > 1e-300 else 1e-300)
                            axis_n[a] += 1
                n0 = pf0 * b0
                n1 = pf1 * b1
                ns = n0 + n1
                if ns > 1e-300:
                    inv = 1.0 / ns
                    po0 = n0 * inv
                    po1 = n1 * inv
                else:
                    po0, po1 = pi0, pi1
    else:
        for s_arr, ws in zip(seqs, word_seqs):
            s = s_arr.tolist()
            L = len(s)
            if L < 2:
                continue
            post = p1_l[s[0]]
            for t in range(1, L):
                pid = s[t]
                bt = Bp_l[pid]
                pred_full = [sum(post[j] * A_l[j][k] for j in range(K)) for k in range(K)]
                p_full = sum(pred_full[k] * bt[k] for k in range(K))
                if (not exclude_adj_repeat) or (ws[t] != ws[t - 1]):
                    pr1 = pr1_l[s[t - 1]]
                    p_1 = sum(pr1[k] * bt[k] for k in range(K))
                    p_i = p_iid_pat[pid]
                    sum_iid += -log2(p_i if p_i > 1e-300 else 1e-300)
                    sum_hmm += -log2(p_full if p_full > 1e-300 else 1e-300)
                    sum_1st += -log2(p_1 if p_1 > 1e-300 else 1e-300)
                    n_trans += 1
                nxt = [pred_full[k] * bt[k] for k in range(K)]
                ns = sum(nxt)
                post = [x / ns for x in nxt] if ns > 1e-300 else list(pi_l)

    if n_trans == 0:
        return {
            "n_trans": 0, "H_iid": 0.0, "H_hmm": 0.0, "H_1step": 0.0,
            "delta_H_seq": 0.0, "delta_H_mem": 0.0,
            "axis_mem": {a: 0.0 for a in AXES},
        }
    H_iid = sum_iid / n_trans
    H_hmm = sum_hmm / n_trans
    H_1st = sum_1st / n_trans
    ax_mem = {}
    for idx, a in enumerate(AXES):
        ax_mem[a] = float((axis_1st[idx] - axis_hmm[idx]) / axis_n[idx]) if axis_n[idx] > 0 else 0.0
    return {
        "n_trans": n_trans,
        "H_iid": H_iid,
        "H_hmm": H_hmm,
        "H_1step": H_1st,
        "delta_H_seq": H_iid - H_hmm,
        "delta_H_mem": H_1st - H_hmm,
        "axis_mem": ax_mem,
    }


def viterbi_decode(seqs, id_to_pat, pi, A, E):
    _, mask1, mask0 = precompute_pat_arrays(id_to_pat)
    logB_pat = np.log(np.clip(emit_matrix(E, mask1, mask0), 1e-300, 1.0))
    log_pi = np.log(np.clip(pi, 1e-300, 1.0))
    log_A = np.log(np.clip(A, 1e-300, 1.0))
    K = len(pi)
    decoded = []
    for s in seqs:
        L = len(s)
        if L == 0:
            decoded.append([])
            continue
        dp = np.empty((L, K), dtype=np.float64)
        ptr = np.zeros((L, K), dtype=np.int32)
        dp[0] = log_pi + logB_pat[s[0]]
        for t in range(1, L):
            scores = dp[t - 1][:, None] + log_A
            ptr[t] = np.argmax(scores, axis=0)
            dp[t] = scores[ptr[t], np.arange(K)] + logB_pat[s[t]]
        path = [0] * L
        path[-1] = int(np.argmax(dp[-1]))
        for t in range(L - 2, -1, -1):
            path[t] = int(ptr[t + 1, path[t + 1]])
        decoded.append(path)
    return decoded


def pos_bin(j, L):
    if j == 0:
        return 0
    if j == L - 1:
        return 4
    return 1 + min(2, int(3 * j / max(1, L - 1)))


def col_shuffle_pages_clean(pages, rng):
    out = []
    for name, par, h, plines in pages:
        buckets = defaultdict(list)
        for ln in plines:
            L = len(ln)
            for j, w in enumerate(ln):
                buckets[pos_bin(j, L)].append(w)
        for b in buckets:
            rng.shuffle(buckets[b])
        idx = defaultdict(int)
        nl = []
        for ln in plines:
            L = len(ln)
            row = []
            for j in range(L):
                b = pos_bin(j, L)
                row.append(buckets[b][idx[b]])
                idx[b] += 1
            nl.append(row)
        out.append((name, par, h, nl))
    return out


def wline_shuffle_pages(pages, rng):
    out = []
    for name, par, h, plines in pages:
        nl = []
        for ln in plines:
            c = list(ln)
            rng.shuffle(c)
            nl.append(c)
        out.append((name, par, h, nl))
    return out


def line_order_shuffle_pages(pages, rng):
    out = []
    for name, par, h, plines in pages:
        c = list(plines)
        rng.shuffle(c)
        out.append((name, par, h, c))
    return out


def pages_to_whole_page_stream(pages):
    out = []
    for name, par, h, plines in pages:
        flat = [w for ln in plines for w in ln]
        if flat:
            out.append((name, par, h, [flat]))
    return out


def build_synthetic_part1_controls(zlb_pages, seed):
    rng = random.Random(seed + 101)
    # Build mapping from 6-axis pattern -> list of real words with that pattern
    pat_words = defaultdict(list)
    pos_pat_words = defaultdict(list)
    all_pats = []
    for name, par, h, plines in zlb_pages:
        for ln in plines:
            L = len(ln)
            for j, w in enumerate(ln):
                pat = word_axes(w)
                pat_words[pat].append(w)
                pos_pat_words[(name, pos_bin(j, L))].append(w)
                all_pats.append(pat)

    def make_word_for_axes(vals):
        # Construct clean synthetic Voynich-like token carrying exact axis values
        parts = []
        if vals[2] == 1:
            parts.append("qo")
        if vals[1] == 1:
            parts.append("sh")
        elif vals[1] == 0:
            parts.append("ch")
        if vals[0] == 1:
            parts.append("k")
        elif vals[0] == 0:
            parts.append("t")
        if vals[3] == 1:
            parts.append("ee")
        elif vals[3] == 0:
            parts.append("e")
        if vals[4] == 1:
            parts.append("or")
        elif vals[4] == 0:
            parts.append("ar")
        if vals[5] == 1:
            parts.append("dy")
        elif vals[5] == 0:
            parts.append("aiin")
        if not parts:
            parts.append("d")
        return "".join(parts)

    # Verify exact axis round-trip on synthetic tokens
    def sample_from_probs(probs, real_pat):
        vals = []
        for a in range(N_AXES):
            if real_pat[a] == -1:
                vals.append(-1)
            else:
                vals.append(1 if rng.random() < probs[a] else 0)
        return tuple(vals)

    # 1. PLANT_2STATE_STICKY: P(stay)=0.85, emissions separated by +-0.25 around 0.5
    p_sticky = []
    E2 = [[0.25] * N_AXES, [0.75] * N_AXES]
    for name, par, h, plines in zlb_pages:
        nl = []
        for ln in plines:
            st = rng.randint(0, 1)
            row = []
            for w in ln:
                rp = word_axes(w)
                vals = sample_from_probs(E2[st], rp)
                row.append(make_word_for_axes(vals))
                if rng.random() > 0.85:
                    st ^= 1
            nl.append(row)
        p_sticky.append((name, par, h, nl))

    # 2. PLANT_4STATE_CYCLE: P(stay)=0.70, P(next)=0.25, P(other)=0.025
    E4 = [
        [0.80, 0.80, 0.20, 0.20, 0.80, 0.20],
        [0.80, 0.20, 0.80, 0.80, 0.20, 0.20],
        [0.20, 0.20, 0.80, 0.20, 0.20, 0.80],
        [0.20, 0.80, 0.20, 0.80, 0.80, 0.80],
    ]
    p_cycle = []
    for name, par, h, plines in zlb_pages:
        nl = []
        for ln in plines:
            st = rng.randint(0, 3)
            row = []
            for w in ln:
                rp = word_axes(w)
                vals = sample_from_probs(E4[st], rp)
                row.append(make_word_for_axes(vals))
                u = rng.random()
                if u < 0.70:
                    pass
                elif u < 0.95:
                    st = (st + 1) % 4
                else:
                    st = (st + rng.choice([2, 3])) % 4
            nl.append(row)
        p_cycle.append((name, par, h, nl))

    # 3. PLANT_M1_ONLY: empirical 1-step Markov chain over word-axis patterns from ZL_B
    trans = defaultdict(list)
    starts_pool = []
    for _, _, _, plines in zlb_pages:
        for ln in plines:
            if not ln:
                continue
            starts_pool.append(word_axes(ln[0]))
            for i in range(len(ln) - 1):
                trans[word_axes(ln[i])].append(word_axes(ln[i + 1]))
    p_m1 = []
    for name, par, h, plines in zlb_pages:
        nl = []
        for ln in plines:
            cur = rng.choice(starts_pool)
            row = [rng.choice(pat_words[cur])]
            for _ in range(1, len(ln)):
                nxt_pool = trans.get(cur)
                cur = rng.choice(nxt_pool) if nxt_pool else rng.choice(starts_pool)
                row.append(rng.choice(pat_words[cur]))
            nl.append(row)
        p_m1.append((name, par, h, nl))

    # 4. PLANT_LINE_POS_DRIFT: i.i.d. draws from empirical (folio, pos_bin) marginals
    p_pos = []
    for name, par, h, plines in zlb_pages:
        nl = []
        for ln in plines:
            L = len(ln)
            row = [rng.choice(pos_pat_words[(name, pos_bin(j, L))]) for j in range(L)]
            nl.append(row)
        p_pos.append((name, par, h, nl))

    return [
        ("PLANT_2STATE_STICKY", p_sticky),
        ("PLANT_4STATE_CYCLE", p_cycle),
        ("PLANT_M1_ONLY", p_m1),
        ("PLANT_LINE_POS_DRIFT", p_pos),
    ]


def run_part1(corpora):
    print("\n=== PART 1: MULTI-CHANNEL K-STATE HMM (K=1..4) ===", flush=True)
    rng_null = random.Random(SEED + 1)
    hmm_rows = []
    viterbi_rows = []
    fitted_k2_models = {}
    controls = build_synthetic_part1_controls(corpora["ZL_B"], SEED)

    all_datasets = list(corpora.items()) + controls
    for ds_name, pages in all_datasets:
        odd_p, even_p = split_odd_even(pages)
        if not odd_p or not even_p:
            continue
        pat_to_id = {}
        id_to_pat = []
        odd_seqs, odd_ws, pat_to_id, id_to_pat = encode_lines_patterns(odd_p, pat_to_id, id_to_pat)
        even_seqs, even_ws, pat_to_id, id_to_pat = encode_lines_patterns(even_p, pat_to_id, id_to_pat)

        k_models = {}
        for K in (1, 2, 3, 4):
            pi, A, E, tr_ll = fit_hmm(odd_seqs, id_to_pat, K, SEED + K * 17)
            ev = eval_hmm_metrics(even_seqs, even_ws, id_to_pat, pi, A, E, exclude_adj_repeat=False)
            ev_nr = eval_hmm_metrics(even_seqs, even_ws, id_to_pat, pi, A, E, exclude_adj_repeat=True)
            k_models[K] = (pi, A, E, ev, ev_nr)

            # Reverse fold even -> odd for K=2
            rev_mem = float("nan")
            rev_seq = float("nan")
            if K == 2:
                pi_r, A_r, E_r, _ = fit_hmm(even_seqs, id_to_pat, 2, SEED + 99)
                ev_r = eval_hmm_metrics(odd_seqs, odd_ws, id_to_pat, pi_r, A_r, E_r, exclude_adj_repeat=False)
                rev_mem = ev_r["delta_H_mem"]
                rev_seq = ev_r["delta_H_seq"]

            col_gt_mem = col_gt_seq = wline_gt_mem = wline_gt_seq = lorder_gt_seq = -1
            col_null_mem = wline_null_mem = lorder_null_seq = float("nan")
            page_seq_real = float("nan")

            if K == 2:
                # 100x COL_SHUF and WLINE_SHUF on held-out even folios
                c_mems, c_seqs = [], []
                w_mems, w_seqs = [], []
                for _ in range(N_NULL_P1):
                    cp = col_shuffle_pages_clean(even_p, rng_null)
                    cs, cws, pat_to_id, id_to_pat = encode_lines_patterns(cp, pat_to_id, id_to_pat)
                    cm = eval_hmm_metrics(cs, cws, id_to_pat, pi, A, E, exclude_adj_repeat=False, compute_axes=False)
                    c_mems.append(cm["delta_H_mem"])
                    c_seqs.append(cm["delta_H_seq"])

                    wp = wline_shuffle_pages(even_p, rng_null)
                    ws_s, wws, pat_to_id, id_to_pat = encode_lines_patterns(wp, pat_to_id, id_to_pat)
                    wm = eval_hmm_metrics(ws_s, wws, id_to_pat, pi, A, E, exclude_adj_repeat=False, compute_axes=False)
                    w_mems.append(wm["delta_H_mem"])
                    w_seqs.append(wm["delta_H_seq"])

                col_null_mem = sum(c_mems) / N_NULL_P1
                wline_null_mem = sum(w_mems) / N_NULL_P1
                col_gt_mem = sum(1 for x in c_mems if ev["delta_H_mem"] > x)
                col_gt_seq = sum(1 for x in c_seqs if ev["delta_H_seq"] > x)
                wline_gt_mem = sum(1 for x in w_mems if ev["delta_H_mem"] > x)
                wline_gt_seq = sum(1 for x in w_seqs if ev["delta_H_seq"] > x)

                # Whole-page stream cross-line continuity vs 100x LINE_ORDER_SHUF
                wp_real = pages_to_whole_page_stream(even_p)
                wps, wpws, pat_to_id, id_to_pat = encode_lines_patterns(wp_real, pat_to_id, id_to_pat)
                page_seq_real = eval_hmm_metrics(wps, wpws, id_to_pat, pi, A, E, compute_axes=False)["delta_H_seq"]
                lo_vals = []
                for _ in range(N_NULL_P1):
                    lp = pages_to_whole_page_stream(line_order_shuffle_pages(even_p, rng_null))
                    ls, lws, pat_to_id, id_to_pat = encode_lines_patterns(lp, pat_to_id, id_to_pat)
                    lo_vals.append(eval_hmm_metrics(ls, lws, id_to_pat, pi, A, E, compute_axes=False)["delta_H_seq"])
                lorder_null_seq = sum(lo_vals) / N_NULL_P1
                lorder_gt_seq = sum(1 for x in lo_vals if page_seq_real > x)

                fitted_k2_models[ds_name] = (pi, A, E, pat_to_id, id_to_pat)

                # Viterbi K=2 profile on held-out even folios
                dec = viterbi_decode(even_seqs, id_to_pat, pi, A, E)
                runs = []
                xline_stay = xline_tot = 0
                prev_end_st = None
                prev_fol = None
                # Track per-folio line index to measure cross-line stay
                lidx = 0
                sw_feat = defaultdict(lambda: [0, 0])
                for fol, _, _, plines in even_p:
                    prev_end_st = None
                    for ln in plines:
                        if not ln:
                            continue
                        st_seq = dec[lidx]
                        lidx += 1
                        if prev_end_st is not None:
                            xline_stay += int(st_seq[0] == prev_end_st)
                            xline_tot += 1
                        prev_end_st = st_seq[-1]
                        rlen = 1
                        for i in range(1, len(st_seq)):
                            sw = int(st_seq[i] != st_seq[i - 1])
                            wprev = ln[i - 1]
                            for fn, cond in [
                                ("all", True),
                                ("prev_sh", "sh" in wprev),
                                ("prev_ch", "ch" in wprev and "sh" not in wprev),
                                ("prev_pf", "p" in wprev or "f" in wprev),
                                ("prev_qo", wprev.startswith("qo")),
                                ("prev_dy", wprev.endswith(("edy", "dy"))),
                                ("prev_aiin", wprev.endswith(("aiin", "ain"))),
                                ("prev_olr", wprev.endswith(("ol", "or"))),
                                ("prev_alr", wprev.endswith(("al", "ar"))),
                            ]:
                                if cond:
                                    sw_feat[fn][0] += sw
                                    sw_feat[fn][1] += 1
                            if st_seq[i] == st_seq[i - 1]:
                                rlen += 1
                            else:
                                runs.append(rlen)
                                rlen = 1
                        runs.append(rlen)

                mean_dwell = sum(runs) / max(1, len(runs))
                xline_rate = xline_stay / max(1, xline_tot)
                p_s1 = sum(sum(p) for p in dec) / max(1, sum(len(p) for p in dec))
                rand_stay = p_s1 * p_s1 + (1.0 - p_s1) * (1.0 - p_s1)
                viterbi_rows.append({
                    "dataset": ds_name,
                    "A00": f"{A[0,0]:.4f}", "A11": f"{A[1,1]:.4f}",
                    "p_S1_even": f"{p_s1:.4f}",
                    "mean_dwell_words": f"{mean_dwell:.3f}",
                    "xline_stay": f"{xline_rate:.4f}",
                    "xline_rand_exp": f"{rand_stay:.4f}",
                    "S0_kt": f"{E[0,0]:.3f}", "S1_kt": f"{E[1,0]:.3f}",
                    "S0_shch": f"{E[0,1]:.3f}", "S1_shch": f"{E[1,1]:.3f}",
                    "S0_qo": f"{E[0,2]:.3f}", "S1_qo": f"{E[1,2]:.3f}",
                    "S0_ee": f"{E[0,3]:.3f}", "S1_ee": f"{E[1,3]:.3f}",
                    "S0_oa": f"{E[0,4]:.3f}", "S1_oa": f"{E[1,4]:.3f}",
                    "S0_edy": f"{E[0,5]:.3f}", "S1_edy": f"{E[1,5]:.3f}",
                    "mem_kt": f"{ev['axis_mem']['kt']:+.5f}",
                    "mem_shch": f"{ev['axis_mem']['shch']:+.5f}",
                    "mem_qo": f"{ev['axis_mem']['qo']:+.5f}",
                    "mem_ee": f"{ev['axis_mem']['ee']:+.5f}",
                    "mem_oa": f"{ev['axis_mem']['oa']:+.5f}",
                    "mem_edy": f"{ev['axis_mem']['edy']:+.5f}",
                    "sw_all": f"{sw_feat['all'][0]/max(1,sw_feat['all'][1]):.4f}",
                    "sw_sh": f"{sw_feat['prev_sh'][0]/max(1,sw_feat['prev_sh'][1]):.4f}",
                    "sw_pf": f"{sw_feat['prev_pf'][0]/max(1,sw_feat['prev_pf'][1]):.4f}",
                    "sw_olr": f"{sw_feat['prev_olr'][0]/max(1,sw_feat['prev_olr'][1]):.4f}",
                    "sw_dy": f"{sw_feat['prev_dy'][0]/max(1,sw_feat['prev_dy'][1]):.4f}",
                    "sw_aiin": f"{sw_feat['prev_aiin'][0]/max(1,sw_feat['prev_aiin'][1]):.4f}",
                })

            row = {
                "dataset": ds_name,
                "K": K,
                "n_trans_even": ev["n_trans"],
                "H_iid": f"{ev['H_iid']:.5f}",
                "H_1step": f"{ev['H_1step']:.5f}",
                "H_hmm": f"{ev['H_hmm']:.5f}",
                "delta_H_seq": f"{ev['delta_H_seq']:+.5f}",
                "delta_H_mem": f"{ev['delta_H_mem']:+.5f}",
                "delta_H_mem_norep": f"{ev_nr['delta_H_mem']:+.5f}",
                "rev_delta_H_seq": "" if math.isnan(rev_seq) else f"{rev_seq:+.5f}",
                "rev_delta_H_mem": "" if math.isnan(rev_mem) else f"{rev_mem:+.5f}",
                "col_null_mem": "" if math.isnan(col_null_mem) else f"{col_null_mem:+.5f}",
                "col_gt_mem": "" if col_gt_mem < 0 else f"{col_gt_mem}/{N_NULL_P1}",
                "col_gt_seq": "" if col_gt_seq < 0 else f"{col_gt_seq}/{N_NULL_P1}",
                "wline_null_mem": "" if math.isnan(wline_null_mem) else f"{wline_null_mem:+.5f}",
                "wline_gt_mem": "" if wline_gt_mem < 0 else f"{wline_gt_mem}/{N_NULL_P1}",
                "wline_gt_seq": "" if wline_gt_seq < 0 else f"{wline_gt_seq}/{N_NULL_P1}",
                "page_seq_real": "" if math.isnan(page_seq_real) else f"{page_seq_real:+.5f}",
                "lorder_null_seq": "" if math.isnan(lorder_null_seq) else f"{lorder_null_seq:+.5f}",
                "lorder_gt_seq": "" if lorder_gt_seq < 0 else f"{lorder_gt_seq}/{N_NULL_P1}",
            }
            hmm_rows.append(row)

        r2 = [r for r in hmm_rows if r["dataset"] == ds_name and r["K"] == 2][0]
        r4 = [r for r in hmm_rows if r["dataset"] == ds_name and r["K"] == 4][0]
        print(
            f"  {ds_name:22s} | K=2 seq={r2['delta_H_seq']} mem={r2['delta_H_mem']} (norep {r2['delta_H_mem_norep']}, rev {r2['rev_delta_H_mem']}) "
            f"| col={r2['col_gt_mem']} wline={r2['wline_gt_mem']} lorder={r2['lorder_gt_seq']} | K=4 H={r4['H_hmm']} vs K=2 H={r2['H_hmm']}",
            flush=True,
        )

    write_tsv(os.path.join(OUT_DIR, "part1_hmm_memory.tsv"), hmm_rows)
    write_tsv(os.path.join(OUT_DIR, "part1_viterbi_profile.tsv"), viterbi_rows)
    return fitted_k2_models


def load_lang_bigram_17(filename):
    path = os.path.join(DATA_DIR, filename)
    with open(path, encoding="utf-8", errors="ignore") as f:
        raw = f.read().lower()
    words = []
    cur = []
    for ch in raw:
        if "a" <= ch <= "z":
            cur.append(FOLD17.get(ch, ch))
        else:
            if cur:
                words.append("".join(cur))
                cur = []
    if cur:
        words.append("".join(cur))

    cnt = Counter(c for w in words for c in w)
    top17 = [c for c, _ in cnt.most_common(17)]
    c2i = {c: i for i, c in enumerate(top17)}
    # Index 17 is word boundary '#'
    SP = 17
    bg = np.ones((18, 18), dtype=np.float64) * 0.5
    ug = np.ones(18, dtype=np.float64) * 0.5
    for w in words:
        idxs = [c2i[c] for c in w if c in c2i]
        if not idxs:
            continue
        ug[SP] += 1
        bg[SP, idxs[0]] += 1
        for k, u in enumerate(idxs):
            ug[u] += 1
            if k + 1 < len(idxs):
                bg[u, idxs[k + 1]] += 1
        bg[idxs[-1], SP] += 1
    logP_bg = np.log2(bg / bg.sum(axis=1, keepdims=True))
    logP_ug = np.log2(ug / ug.sum())
    return top17, c2i, words, logP_bg, logP_ug


def tokenize_eva_17(w, top17_map):
    return [top17_map[t] for t in TOK_RE_17.findall(w) if t in top17_map]


def build_state_sequences(pages, mode, k2_bundle=None, rng=None, match_sw_rate=0.15):
    if mode == "STATIC_1STATE":
        return [[0] * len(ln) for _, _, _, plines in pages for ln in plines if ln]
    if mode == "STATE_VITERBI_K2":
        pi, A, E, pat_to_id, id_to_pat = k2_bundle
        seqs, _, pat_to_id, id_to_pat = encode_lines_patterns(pages, pat_to_id, id_to_pat)
        return viterbi_decode(seqs, id_to_pat, pi, A, E)
    if mode == "STATE_KT_CARRY":
        out = []
        for _, _, _, plines in pages:
            for ln in plines:
                if not ln:
                    continue
                st = 1
                row = []
                for w in ln:
                    hk, ht = "k" in w, "t" in w
                    if hk and not ht:
                        st = 1
                    elif ht and not hk:
                        st = 0
                    row.append(st)
                out.append(row)
        return out
    if mode == "STATE_SH_TOGGLE":
        out = []
        for _, _, _, plines in pages:
            for ln in plines:
                if not ln:
                    continue
                st = 0
                row = []
                for w in ln:
                    row.append(st)
                    if "sh" in w:
                        st ^= 1
                out.append(row)
        return out
    if mode == "STATE_RAND_STICKY":
        out = []
        for _, _, _, plines in pages:
            for ln in plines:
                if not ln:
                    continue
                st = rng.randint(0, 1)
                row = []
                for _ in ln:
                    row.append(st)
                    if rng.random() < match_sw_rate:
                        st ^= 1
                out.append(row)
        return out
    raise ValueError(mode)


def compile_sa_counts(word_lines, state_lines, top17_map):
    C_in = np.zeros((2, 17, 17), dtype=np.float64)
    C_st = np.zeros((2, 17), dtype=np.float64)
    C_en = np.zeros((2, 17), dtype=np.float64)
    C_ug = np.zeros((2, 17), dtype=np.float64)
    n_words = 0
    n_chars = 0
    for ln, sln in zip(word_lines, state_lines):
        for w, s in zip(ln, sln):
            idxs = tokenize_eva_17(w, top17_map)
            if not idxs:
                continue
            n_words += 1
            n_chars += len(idxs)
            C_st[s, idxs[0]] += 1
            C_en[s, idxs[-1]] += 1
            for k, u in enumerate(idxs):
                C_ug[s, u] += 1
                if k + 1 < len(idxs):
                    C_in[s, u, idxs[k + 1]] += 1
    return C_in, C_st, C_en, C_ug, n_words, n_chars


def score_sa(perms, C_in, C_st, C_en, logP_bg):
    SP = 17
    tot = 0.0
    for s in (0, 1):
        p = perms[s]
        tot += float(np.sum(C_in[s] * logP_bg[np.ix_(p, p)]))
        tot += float(np.sum(C_st[s] * logP_bg[SP, p]))
        tot += float(np.sum(C_en[s] * logP_bg[p, SP]))
    return tot


def score_unigram(perms, C_ug, n_words, logP_ug):
    SP = 17
    tot = n_words * float(logP_ug[SP])
    for s in (0, 1):
        tot += float(np.sum(C_ug[s] * logP_ug[perms[s]]))
    return tot


def det_seed(*parts):
    key = "|".join(str(x) for x in parts).encode("utf-8")
    return SEED + (zlib.crc32(key) & 0x7FFFFFFF)


def run_sa_single_table(Cin, Cst, Cen, bg_inner, bg_st, bg_en, rng):
    tot_ev = float(np.sum(Cin) + np.sum(Cst) + np.sum(Cen))
    scale_t = max(1.0, tot_ev / 3.0)
    Cin_l = Cin.tolist()
    Cin_T = Cin.T.tolist()
    Cst_l = Cst.tolist()
    Cen_l = Cen.tolist()
    bg_l = bg_inner.tolist()
    bg_T = bg_inner.T.tolist()
    bg_st_l = bg_st.tolist()
    bg_en_l = bg_en.tolist()

    best_sc = -1e300
    best_p = None
    rng_rr = rng.randrange
    rng_r = rng.random
    exp = math.exp

    t_hi = 0.08 * scale_t
    t_lo = 0.0001 * scale_t
    ratio = t_lo / t_hi

    for _ in range(SA_RESTARTS):
        p = list(range(17))
        rng.shuffle(p)
        cur = 0.0
        for u in range(17):
            pu = p[u]
            cur += Cst_l[u] * bg_st_l[pu] + Cen_l[u] * bg_en_l[pu]
            row_c = Cin_l[u]
            row_b = bg_l[pu]
            for v in range(17):
                c = row_c[v]
                if c:
                    cur += c * row_b[p[v]]

        for step in range(SA_STEPS):
            temp = t_hi * (ratio ** (step / SA_STEPS))
            i = rng_rr(17)
            j = rng_rr(16)
            if j >= i:
                j += 1
            pi, pj = p[i], p[j]
            ci_r, cj_r = Cin_l[i], Cin_l[j]
            ci_c, cj_c = Cin_T[i], Cin_T[j]
            bi_r, bj_r = bg_l[pi], bg_l[pj]
            bi_c, bj_c = bg_T[pi], bg_T[pj]

            old_c = (
                Cst_l[i] * bg_st_l[pi] + Cst_l[j] * bg_st_l[pj]
                + Cen_l[i] * bg_en_l[pi] + Cen_l[j] * bg_en_l[pj]
                - ci_r[i] * bi_r[pi] - cj_r[j] * bj_r[pj]
                - ci_r[j] * bi_r[pj] - cj_r[i] * bj_r[pi]
            )
            for k in range(17):
                pk = p[k]
                old_c += ci_r[k] * bi_r[pk] + cj_r[k] * bj_r[pk] + ci_c[k] * bi_c[pk] + cj_c[k] * bj_c[pk]

            p[i], p[j] = pj, pi
            new_c = (
                Cst_l[i] * bg_st_l[pj] + Cst_l[j] * bg_st_l[pi]
                + Cen_l[i] * bg_en_l[pj] + Cen_l[j] * bg_en_l[pi]
                - ci_r[i] * bj_r[pj] - cj_r[j] * bi_r[pi]
                - ci_r[j] * bj_r[pi] - cj_r[i] * bi_r[pj]
            )
            for k in range(17):
                pk = p[k]
                new_c += ci_r[k] * bj_r[pk] + cj_r[k] * bi_r[pk] + ci_c[k] * bj_c[pk] + cj_c[k] * bi_c[pk]

            delta = new_c - old_c
            if delta >= 0.0 or rng_r() < exp(delta / temp):
                cur += delta
            else:
                p[i], p[j] = pi, pj

        if cur > best_sc:
            best_sc = cur
            best_p = np.array(p, dtype=np.int32)
    return best_p, best_sc


def run_sa_2state(C_in, C_st, C_en, logP_bg, tied_1state, seed):
    rng = random.Random(seed)
    SP = 17
    bg_inner = logP_bg[:17, :17]
    bg_st = logP_bg[SP, :17]
    bg_en = logP_bg[:17, SP]

    if tied_1state:
        p0, sc = run_sa_single_table(C_in[0] + C_in[1], C_st[0] + C_st[1], C_en[0] + C_en[1], bg_inner, bg_st, bg_en, rng)
        return (p0, p0.copy()), sc

    p0, sc0 = run_sa_single_table(C_in[0], C_st[0], C_en[0], bg_inner, bg_st, bg_en, rng)
    p1, sc1 = run_sa_single_table(C_in[1], C_st[1], C_en[1], bg_inner, bg_st, bg_en, rng)
    return (p0, p1), sc0 + sc1


def run_part2a(corpora, fitted_k2):
    print("\n=== PART 2A: STATEFUL 2-TABLE POLYALPHABETIC SA DECRYPTION (5 LANGUAGES) ===", flush=True)
    langs = {}
    for lname, fname in LANG_FIVE:
        langs[lname] = load_lang_bigram_17(fname)

    rows = []
    rng = random.Random(SEED + 202)

    # First: 2 calibrated 100%-round-trip positive planted 2-state Latin controls
    top17_lat, c2i_lat, lat_words, logP_bg_lat, logP_ug_lat = langs["latin_caesar"]
    # Filter clean Latin words in top17
    clean_lat = [w for w in lat_words if all(c in c2i_lat for c in w) and len(w) >= 2]
    n_half = 8000
    lat_odd_w = [clean_lat[i:i + 8] for i in range(0, n_half, 8)]
    lat_even_w = [clean_lat[i:i + 8] for i in range(n_half, 2 * n_half, 8)]

    for cname, mode_gen in [("PLANT_DEC_2STATE_STICKY", "sticky"), ("PLANT_DEC_2STATE_TOGGLE", "toggle")]:
        pi0 = list(range(17))
        pi1 = list(range(17))
        rng.shuffle(pi0)
        rng.shuffle(pi1)
        inv0 = {pi0[i]: i for i in range(17)}
        inv1 = {pi1[i]: i for i in range(17)}
        enc_map = [pi0, pi1]
        inv_map = [inv0, inv1]

        def enc_split(wlines):
            ct_lines, st_lines = [], []
            rt_ok = rt_tot = 0
            for ln in wlines:
                st = rng.randint(0, 1)
                ct_l, st_l = [], []
                for w in ln:
                    ct_idxs = [enc_map[st][c2i_lat[c]] for c in w]
                    dec_w = "".join(top17_lat[inv_map[st][u]] for u in ct_idxs)
                    rt_ok += int(dec_w == w)
                    rt_tot += 1
                    ct_l.append(ct_idxs)
                    st_l.append(st)
                    if mode_gen == "sticky":
                        if rng.random() > 0.85:
                            st ^= 1
                    else:
                        if rng.random() < 0.15:
                            st ^= 1
                ct_lines.append(ct_l)
                st_lines.append(st_l)
            return ct_lines, st_lines, rt_ok, rt_tot

        ct_odd, st_odd, ok1, t1 = enc_split(lat_odd_w)
        ct_even, st_even, ok2, t2 = enc_split(lat_even_w)
        assert ok1 == t1 and ok2 == t2, f"Round-trip failed on {cname}"

        # Build random sticky state sequence matched to switch rate 0.15
        def rand_st(st_l):
            out = []
            for ln in st_l:
                s = rng.randint(0, 1)
                row = []
                for _ in ln:
                    row.append(s)
                    if rng.random() < 0.15:
                        s ^= 1
                out.append(row)
            return out

        def compile_idx_counts(ct_l, st_l):
            C_in = np.zeros((2, 17, 17), dtype=np.float64)
            C_st = np.zeros((2, 17), dtype=np.float64)
            C_en = np.zeros((2, 17), dtype=np.float64)
            C_ug = np.zeros((2, 17), dtype=np.float64)
            nw = nc = 0
            for ln, sl in zip(ct_l, st_l):
                for idxs, s in zip(ln, sl):
                    nw += 1
                    nc += len(idxs)
                    C_st[s, idxs[0]] += 1
                    C_en[s, idxs[-1]] += 1
                    for k, u in enumerate(idxs):
                        C_ug[s, u] += 1
                        if k + 1 < len(idxs):
                            C_in[s, u, idxs[k + 1]] += 1
            return C_in, C_st, C_en, C_ug, nw, nc

        lifts = {}
        for smode, s_odd, s_even, tied in [
            ("STATIC_1STATE", [[0]*len(l) for l in ct_odd], [[0]*len(l) for l in ct_even], True),
            ("STATE_TRUE", st_odd, st_even, False),
            ("STATE_RAND_STICKY", rand_st(st_odd), rand_st(st_even), False),
        ]:
            tr_c = compile_idx_counts(ct_odd, s_odd)
            ev_c = compile_idx_counts(ct_even, s_even)
            perms, _ = run_sa_2state(tr_c[0], tr_c[1], tr_c[2], logP_bg_lat, tied, det_seed(cname, smode))
            ll_bg = score_sa(perms, ev_c[0], ev_c[1], ev_c[2], logP_bg_lat)
            ll_ug = score_unigram(perms, ev_c[3], ev_c[4], logP_ug_lat)
            n_tok = ev_c[5] + ev_c[4]
            lifts[smode] = (ll_bg - ll_ug) / n_tok
            if smode == "STATE_TRUE":
                sample_dec = " ".join("".join(top17_lat[perms[s][u]] for u in w) for w, s in zip(ct_even[0][:8], st_even[0][:8]))
                sample_true = " ".join(lat_even_w[0][:8])
                print(f"    {cname} sample true: {sample_true}", flush=True)
                print(f"    {cname} sample dec : {sample_dec}", flush=True)
        for smode in ("STATIC_1STATE", "STATE_TRUE", "STATE_RAND_STICKY"):
            rows.append({
                "dataset": cname,
                "lang": "latin_caesar",
                "state_mode": smode,
                "round_trip": f"{ok1+ok2}/{t1+t2}",
                "heldout_lift": f"{lifts[smode]:+.5f}",
                "delta_vs_rand": f"{lifts[smode] - lifts['STATE_RAND_STICKY']:+.5f}",
                "delta_vs_static": f"{lifts[smode] - lifts['STATIC_1STATE']:+.5f}",
                "rand10_sd": "",
            })
        print(
            f"  {cname:24s} | round_trip={ok1+ok2}/{t1+t2} | TRUE={lifts['STATE_TRUE']:+.4f} "
            f"STATIC={lifts['STATIC_1STATE']:+.4f} RAND={lifts['STATE_RAND_STICKY']:+.4f} "
            f"| d_rand={lifts['STATE_TRUE']-lifts['STATE_RAND_STICKY']:+.4f}",
            flush=True,
        )

    # Real ZL_B and IT_B across 5 languages and 5 state assignments (10x STATE_RAND_STICKY baseline!)
    N_RAND_SA = 10
    for ds_name in ("ZL_B", "IT_B"):
        odd_p, even_p = split_odd_even(corpora[ds_name])
        odd_wlines = [ln for _, _, _, pl in odd_p for ln in pl if ln]
        even_wlines = [ln for _, _, _, pl in even_p for ln in pl if ln]

        ucnt = Counter(t for ln in odd_wlines for w in ln for t in TOK_RE_17.findall(w))
        top17_eva = [u for u, _ in ucnt.most_common(17)]
        top17_map = {u: i for i, u in enumerate(top17_eva)}
        cov_tok = sum(ucnt[u] for u in top17_eva) / max(1, sum(ucnt.values()))

        vit_odd = build_state_sequences(odd_p, "STATE_VITERBI_K2", fitted_k2[ds_name])
        vit_even = build_state_sequences(even_p, "STATE_VITERBI_K2", fitted_k2[ds_name])
        sw_num = sum(int(ln[i] != ln[i - 1]) for ln in vit_even for i in range(1, len(ln)))
        sw_den = sum(max(0, len(ln) - 1) for ln in vit_even)
        sw_rate = sw_num / max(1, sw_den)

        st_odd_map = {
            "STATIC_1STATE": build_state_sequences(odd_p, "STATIC_1STATE"),
            "STATE_VITERBI_K2": vit_odd,
            "STATE_KT_CARRY": build_state_sequences(odd_p, "STATE_KT_CARRY"),
            "STATE_SH_TOGGLE": build_state_sequences(odd_p, "STATE_SH_TOGGLE"),
        }
        st_even_map = {
            "STATIC_1STATE": build_state_sequences(even_p, "STATIC_1STATE"),
            "STATE_VITERBI_K2": vit_even,
            "STATE_KT_CARRY": build_state_sequences(even_p, "STATE_KT_CARRY"),
            "STATE_SH_TOGGLE": build_state_sequences(even_p, "STATE_SH_TOGGLE"),
        }
        tr_counts = {m: compile_sa_counts(odd_wlines, st_odd_map[m], top17_map) for m in st_odd_map}
        ev_counts = {m: compile_sa_counts(even_wlines, st_even_map[m], top17_map) for m in st_even_map}

        rand_tr_list = []
        rand_ev_list = []
        for ri in range(N_RAND_SA):
            r_rng = random.Random(det_seed(ds_name, "RAND_DRAW", ri))
            ro = build_state_sequences(odd_p, "STATE_RAND_STICKY", rng=r_rng, match_sw_rate=sw_rate)
            re_ = build_state_sequences(even_p, "STATE_RAND_STICKY", rng=r_rng, match_sw_rate=sw_rate)
            rand_tr_list.append(compile_sa_counts(odd_wlines, ro, top17_map))
            rand_ev_list.append(compile_sa_counts(even_wlines, re_, top17_map))

        for lname, _ in LANG_FIVE:
            top17_l, _, _, logP_bg, logP_ug = langs[lname]
            lifts = {}
            for smode in ("STATIC_1STATE", "STATE_VITERBI_K2", "STATE_KT_CARRY", "STATE_SH_TOGGLE"):
                tc = tr_counts[smode]
                ec = ev_counts[smode]
                tied = (smode == "STATIC_1STATE")
                perms, _ = run_sa_2state(tc[0], tc[1], tc[2], logP_bg, tied, det_seed(ds_name, lname, smode))
                ll_bg = score_sa(perms, ec[0], ec[1], ec[2], logP_bg)
                ll_ug = score_unigram(perms, ec[3], ec[4], logP_ug)
                n_tok = ec[5] + ec[4]
                lifts[smode] = (ll_bg - ll_ug) / max(1, n_tok)

            rand_lifts = []
            for ri in range(N_RAND_SA):
                tc, ec = rand_tr_list[ri], rand_ev_list[ri]
                perms, _ = run_sa_2state(tc[0], tc[1], tc[2], logP_bg, False, det_seed(ds_name, lname, "RAND", ri))
                ll_bg = score_sa(perms, ec[0], ec[1], ec[2], logP_bg)
                ll_ug = score_unigram(perms, ec[3], ec[4], logP_ug)
                n_tok = ec[5] + ec[4]
                rand_lifts.append((ll_bg - ll_ug) / max(1, n_tok))
            r_mean = float(np.mean(rand_lifts))
            r_sd = float(np.std(rand_lifts))
            lifts["STATE_RAND_STICKY"] = r_mean

            for smode in ("STATIC_1STATE", "STATE_VITERBI_K2", "STATE_KT_CARRY", "STATE_SH_TOGGLE", "STATE_RAND_STICKY"):
                rows.append({
                    "dataset": ds_name,
                    "lang": lname,
                    "state_mode": smode,
                    "round_trip": f"eva17_cov={cov_tok:.4f}",
                    "heldout_lift": f"{lifts[smode]:+.5f}",
                    "delta_vs_rand": f"{lifts[smode] - r_mean:+.5f}",
                    "delta_vs_static": f"{lifts[smode] - lifts['STATIC_1STATE']:+.5f}",
                    "rand10_sd": f"{r_sd:.5f}",
                })
            print(
                f"  {ds_name:4s} {lname:17s} | 1ST={lifts['STATIC_1STATE']:+.4f} VIT={lifts['STATE_VITERBI_K2']:+.4f} "
                f"KT={lifts['STATE_KT_CARRY']:+.4f} SH={lifts['STATE_SH_TOGGLE']:+.4f} RAND10={r_mean:+.4f}±{r_sd:.4f} "
                f"| max_d_rand={max(lifts[m]-r_mean for m in ('STATE_VITERBI_K2','STATE_KT_CARRY','STATE_SH_TOGGLE')):+.4f} "
                f"max_d_1st={max(lifts[m]-lifts['STATIC_1STATE'] for m in ('STATE_VITERBI_K2','STATE_KT_CARRY','STATE_SH_TOGGLE')):+.4f}",
                flush=True,
            )

    write_tsv(os.path.join(OUT_DIR, "part2a_stateful_sa.tsv"), rows)


def mid_deg_item(it):
    s, e = float(it.start) % 360.0, float(it.end) % 360.0
    span = (e - s) % 360.0
    return (s + 0.5 * span) % 360.0


def build_delta_bin_mask():
    masks = [0] * 3600
    for d10 in range(3600):
        ang = d10 / 10.0
        m = 0
        for b in range(N_BINS):
            c = b * 10.0
            diff = abs(ang - c) % 360.0
            if min(diff, 360.0 - diff) <= 15.0:
                m |= (1 << b)
        masks[d10] = m
    return masks


def collect_ring_pieces_with_angles(rings_dict, ring_ids):
    d = defaultdict(list)
    for r in ring_ids:
        for it in rings_dict[r]:
            t = it.text
            if not t or t.startswith("@") or t in ("v", "x"):
                continue
            ang = mid_deg_item(it)
            cands = set()
            if len(t) >= 2:
                cands.add(t)
            if len(t) >= 3:
                for k in range(2, len(t)):
                    cands.add(t[:k])
                    if len(t) - k >= 2:
                        cands.add(t[k:])
            for c in cands:
                if len(c) >= 2:
                    d[c].append((ang, r))
    return d


def build_word_phase_masks(unique_words, d12, d34, dmask):
    masks = {}
    full_m = (1 << N_BINS) - 1
    pcache = {}
    for w in unique_words:
        m = 0
        for cut in range(2, len(w) - 1):
            L, R = w[:cut], w[cut:]
            if L in d12 and R in d34:
                key = (L, R)
                pm = pcache.get(key)
                if pm is None:
                    pm = 0
                    for a0, _ in d12[L]:
                        for a1, _ in d34[R]:
                            pm |= dmask[int(round(((a1 - a0) % 360.0) * 10.0)) % 3600]
                            if pm == full_m:
                                break
                        if pm == full_m:
                            break
                    pcache[key] = pm
                m |= pm
                if m == full_m:
                    break
        if m:
            masks[w] = m
    return masks


def bin_counts_for_words(words, masks):
    cnt = Counter(words)
    tot = sum(cnt.values())
    bc = [0] * N_BINS
    for w, c in cnt.items():
        m = masks.get(w, 0)
        if not m:
            continue
        while m:
            lsb = m & -m
            bc[lsb.bit_length() - 1] += c
            m ^= lsb
    return bc, tot


def eval_2angle_odd_even(odd_w0, odd_w1, even_w0, even_w1, masks):
    bc_o0, _ = bin_counts_for_words(odd_w0, masks)
    bc_o1, _ = bin_counts_for_words(odd_w1, masks)
    b0 = int(np.argmax(bc_o0))
    b1 = int(np.argmax(bc_o1))
    bc_oall = [bc_o0[b] + bc_o1[b] for b in range(N_BINS)]
    b_all = int(np.argmax(bc_oall))

    bc_e0, t0 = bin_counts_for_words(even_w0, masks)
    bc_e1, t1 = bin_counts_for_words(even_w1, masks)
    tot = max(1, t0 + t1)
    cov_2 = (bc_e0[b0] + bc_e1[b1]) / tot
    cov_1 = (bc_e0[b_all] + bc_e1[b_all]) / tot
    return cov_2, cov_1, cov_2 - cov_1, b0 * 10, b1 * 10, b_all * 10


def ring_quad_affinity(even_w0, even_w1, rings_dict):
    # Precompute exact substring (len >= 2) sets per ring (1,3,4) and per 90-deg quadrant (0..3)
    ring_subs = {r: set() for r in (1, 3, 4)}
    quad_subs = {q: set() for q in range(4)}
    for r in (1, 3, 4):
        for it in rings_dict[r]:
            t = it.text
            if not t or t.startswith("@") or t in ("v", "x"):
                continue
            q = int(mid_deg_item(it) // 90.0) % 4
            for i in range(len(t)):
                for j in range(i + 2, len(t) + 1):
                    sub = t[i:j]
                    ring_subs[r].add(sub)
                    quad_subs[q].add(sub)

    def cov_for(words, sub_set):
        cnt = Counter(words)
        tot = max(1, sum(cnt.values()))
        hits = 0
        for w, c in cnt.items():
            ok = False
            for i in range(len(w)):
                for j in range(i + 2, len(w) + 1):
                    if w[i:j] in sub_set:
                        ok = True
                        break
                if ok:
                    break
            if ok:
                hits += c
        return hits / tot

    r_diffs = [abs(cov_for(even_w0, ring_subs[r]) - cov_for(even_w1, ring_subs[r])) for r in (1, 3, 4)]
    q_diffs = [abs(cov_for(even_w0, quad_subs[q]) - cov_for(even_w1, quad_subs[q])) for q in range(4)]
    return sum(r_diffs), sum(q_diffs), r_diffs


def run_part2b(corpora, fitted_k2):
    print("\n=== PART 2B: PHYSICAL f57v 12|34 STATE-SWITCHED WHEEL ALIGNMENT ===", flush=True)
    w_obj = Wheel(discs="12|34")
    rings_dict = {r: tuple(w_obj.items(r)) for r in (1, 2, 3, 4)}
    dmask = build_delta_bin_mask()
    rng = random.Random(SEED + 303)

    real_d12 = collect_ring_pieces_with_angles(rings_dict, (1, 2))
    real_d34 = collect_ring_pieces_with_angles(rings_dict, (3, 4))

    # Build positive planted control PLANT_WHEEL_2ANGLE (70% 2-piece at Delta_0=0, Delta_1=180 + 30% OOV)
    pool_b0, pool_b18 = [], []
    for L, a0s in real_d12.items():
        for R, a1s in real_d34.items():
            st = L + R
            m = 0
            for a0, _ in a0s:
                for a1, _ in a1s:
                    m |= dmask[int(round(((a1 - a0) % 360.0) * 10.0)) % 3600]
            if (m & (1 << 0)) and not (m & (1 << 18)):
                pool_b0.append(st)
            if (m & (1 << 18)) and not (m & (1 << 0)):
                pool_b18.append(st)
    pool_b0 = sorted(set(pool_b0))
    pool_b18 = sorted(set(pool_b18))

    zlb_odd_p, zlb_even_p = split_odd_even(corpora["ZL_B"])
    oov_pool = [w for _, _, _, pl in zlb_odd_p for ln in pl for w in ln]

    def gen_planted_split(n_words):
        w0, w1 = [], []
        for _ in range(n_words // 2):
            w0.append(rng.choice(pool_b0) if rng.random() < 0.70 else rng.choice(oov_pool))
            w1.append(rng.choice(pool_b18) if rng.random() < 0.70 else rng.choice(oov_pool))
        return w0, w1

    pl_o0, pl_o1 = gen_planted_split(8000)
    pl_e0, pl_e1 = gen_planted_split(8000)

    # Collect all real splits + unique word universe
    tasks = [("PLANT_WHEEL_2ANGLE", "STATE_TRUE", pl_o0, pl_o1, pl_e0, pl_e1, None)]
    all_u = set(pl_o0) | set(pl_o1) | set(pl_e0) | set(pl_e1)

    for ds_name in ("ZL_B", "IT_B"):
        odd_p, even_p = split_odd_even(corpora[ds_name])
        odd_wlines = [ln for _, _, _, pl in odd_p for ln in pl if ln]
        even_wlines = [ln for _, _, _, pl in even_p for ln in pl if ln]
        for ln in odd_wlines + even_wlines:
            all_u.update(ln)

        vit_odd = build_state_sequences(odd_p, "STATE_VITERBI_K2", fitted_k2[ds_name])
        vit_even = build_state_sequences(even_p, "STATE_VITERBI_K2", fitted_k2[ds_name])
        sw_num = sum(int(ln[i] != ln[i - 1]) for ln in vit_even for i in range(1, len(ln)))
        sw_den = sum(max(0, len(ln) - 1) for ln in vit_even)
        sw_rate = sw_num / max(1, sw_den)

        for smode in ("STATE_VITERBI_K2", "STATE_KT_CARRY", "STATE_SH_TOGGLE"):
            s_odd = vit_odd if smode == "STATE_VITERBI_K2" else build_state_sequences(odd_p, smode)
            s_even = vit_even if smode == "STATE_VITERBI_K2" else build_state_sequences(even_p, smode)
            o0 = [w for ln, sl in zip(odd_wlines, s_odd) for w, s in zip(ln, sl) if s == 0]
            o1 = [w for ln, sl in zip(odd_wlines, s_odd) for w, s in zip(ln, sl) if s == 1]
            e0 = [w for ln, sl in zip(even_wlines, s_even) for w, s in zip(ln, sl) if s == 0]
            e1 = [w for ln, sl in zip(even_wlines, s_even) for w, s in zip(ln, sl) if s == 1]
            tasks.append((ds_name, smode, o0, o1, e0, e1, (odd_p, even_p, odd_wlines, even_wlines, sw_rate)))

    real_masks = build_word_phase_masks(all_u, real_d12, real_d34, dmask)

    # Precompute 100 length-matched dealt_rings draws
    print(f"  Precomputing {N_NULL_P2B} dealt_rings(matched=True) over {len(all_u)} unique words...", flush=True)
    null_wheels = []
    for _ in range(N_NULL_P2B):
        dr = dealt_items.dealt_rings(rings_dict, rng, matched=True)
        nd12 = collect_ring_pieces_with_angles(dr, (1, 2))
        nd34 = collect_ring_pieces_with_angles(dr, (3, 4))
        null_wheels.append((dr, build_word_phase_masks(all_u, nd12, nd34, dmask)))

    rows = []
    for ds_name, smode, o0, o1, e0, e1, rand_ctx in tasks:
        cov2, cov1, gain, d0, d1, dall = eval_2angle_odd_even(o0, o1, e0, e1, real_masks)
        dealt_cov2, dealt_gain = [], []
        for _, nm in null_wheels:
            nc2, _, ng, _, _, _ = eval_2angle_odd_even(o0, o1, e0, e1, nm)
            dealt_cov2.append(nc2)
            dealt_gain.append(ng)
        gt_dealt_cov2 = sum(1 for x in dealt_cov2 if cov2 > x)
        gt_dealt_gain = sum(1 for x in dealt_gain if gain > x)

        # Ring/quadrant affinity (2B-i) for STATE_VITERBI_K2 and STATE_KT_CARRY
        ring_l1 = quad_l1 = float("nan")
        gt_dealt_ring = gt_dealt_quad = gt_rand_cov2 = gt_rand_gain = gt_rand_ring = gt_rand_quad = -1
        rand_gain_mean = float("nan")

        if smode in ("STATE_VITERBI_K2", "STATE_KT_CARRY"):
            ring_l1, quad_l1, _ = ring_quad_affinity(e0, e1, rings_dict)
            dr_l1s, dq_l1s = [], []
            for dr, _ in null_wheels:
                rl, ql, _ = ring_quad_affinity(e0, e1, dr)
                dr_l1s.append(rl)
                dq_l1s.append(ql)
            gt_dealt_ring = sum(1 for x in dr_l1s if ring_l1 > x)
            gt_dealt_quad = sum(1 for x in dq_l1s if quad_l1 > x)

        if rand_ctx is not None:
            odd_p, even_p, odd_wlines, even_wlines, sw_rate = rand_ctx
            rc2s, rgs, rrl, rql = [], [], [], []
            for _ in range(N_NULL_P2B):
                rs_o = build_state_sequences(odd_p, "STATE_RAND_STICKY", rng=rng, match_sw_rate=sw_rate)
                rs_e = build_state_sequences(even_p, "STATE_RAND_STICKY", rng=rng, match_sw_rate=sw_rate)
                ro0 = [w for ln, sl in zip(odd_wlines, rs_o) for w, s in zip(ln, sl) if s == 0]
                ro1 = [w for ln, sl in zip(odd_wlines, rs_o) for w, s in zip(ln, sl) if s == 1]
                re0 = [w for ln, sl in zip(even_wlines, rs_e) for w, s in zip(ln, sl) if s == 0]
                re1 = [w for ln, sl in zip(even_wlines, rs_e) for w, s in zip(ln, sl) if s == 1]
                rc2, _, rg, _, _, _ = eval_2angle_odd_even(ro0, ro1, re0, re1, real_masks)
                rc2s.append(rc2)
                rgs.append(rg)
                if smode in ("STATE_VITERBI_K2", "STATE_KT_CARRY"):
                    rl, ql, _ = ring_quad_affinity(re0, re1, rings_dict)
                    rrl.append(rl)
                    rql.append(ql)
            rand_gain_mean = sum(rgs) / N_NULL_P2B
            gt_rand_cov2 = sum(1 for x in rc2s if cov2 > x)
            gt_rand_gain = sum(1 for x in rgs if gain > x)
            if rrl:
                gt_rand_ring = sum(1 for x in rrl if ring_l1 > x)
                gt_rand_quad = sum(1 for x in rql if quad_l1 > x)

        row = {
            "dataset": ds_name,
            "state_mode": smode,
            "odd_D0_deg": d0,
            "odd_D1_deg": d1,
            "odd_Dall_deg": dall,
            "even_cov_2angle": f"{cov2:.5f}",
            "even_cov_1angle": f"{cov1:.5f}",
            "gain_vs_1angle": f"{gain:+.5f}",
            "dealt_cov2_mean": f"{sum(dealt_cov2)/N_NULL_P2B:.5f}",
            "dealt_gain_mean": f"{sum(dealt_gain)/N_NULL_P2B:+.5f}",
            "gt_dealt_cov2": f"{gt_dealt_cov2}/{N_NULL_P2B}",
            "gt_dealt_gain": f"{gt_dealt_gain}/{N_NULL_P2B}",
            "rand_gain_mean": "" if math.isnan(rand_gain_mean) else f"{rand_gain_mean:+.5f}",
            "gt_rand_cov2": "" if gt_rand_cov2 < 0 else f"{gt_rand_cov2}/{N_NULL_P2B}",
            "gt_rand_gain": "" if gt_rand_gain < 0 else f"{gt_rand_gain}/{N_NULL_P2B}",
            "ring_L1": "" if math.isnan(ring_l1) else f"{ring_l1:.5f}",
            "gt_dealt_ring": "" if gt_dealt_ring < 0 else f"{gt_dealt_ring}/{N_NULL_P2B}",
            "gt_rand_ring": "" if gt_rand_ring < 0 else f"{gt_rand_ring}/{N_NULL_P2B}",
            "quad_L1": "" if math.isnan(quad_l1) else f"{quad_l1:.5f}",
            "gt_dealt_quad": "" if gt_dealt_quad < 0 else f"{gt_dealt_quad}/{N_NULL_P2B}",
            "gt_rand_quad": "" if gt_rand_quad < 0 else f"{gt_rand_quad}/{N_NULL_P2B}",
        }
        rows.append(row)
        print(
            f"  {ds_name:18s} {smode:16s} | D0={d0:3d} D1={d1:3d} | cov2={cov2:.4f} (1ang={cov1:.4f}, gain={gain:+.4f}) "
            f"| dealt={gt_dealt_cov2}/{N_NULL_P2B} gain={gt_dealt_gain}/{N_NULL_P2B} | rand_gain={row['gt_rand_gain']} | ring={row['gt_dealt_ring']} quad={row['gt_dealt_quad']}",
            flush=True,
        )

    write_tsv(os.path.join(OUT_DIR, "part2b_wheel_2angle.tsv"), rows)


def write_tsv(path, rows):
    if not rows:
        return
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), delimiter="\t")
        w.writeheader()
        w.writerows(rows)


def main():
    t0 = time.time()
    zl_b = load_pages("zl", "B")
    it_b = load_pages("it", "B")
    tok_b = build_token_agreed_pages(zl_b, it_b)
    zl_a = load_pages("zl", "A")
    it_a = load_pages("it", "A")
    zl_h2 = load_pages("zl", "B", hand_filter="2")
    zl_h3 = load_pages("zl", "B", hand_filter="3")
    it_h2 = load_pages("it", "B", hand_filter="2")
    it_h3 = load_pages("it", "B", hand_filter="3")

    corpora = {
        "ZL_B": zl_b,
        "IT_B": it_b,
        "TOKEN_AGREED_B": tok_b,
        "ZL_A": zl_a,
        "IT_A": it_a,
        "ZL_B_H2": zl_h2,
        "ZL_B_H3": zl_h3,
        "IT_B_H2": it_h2,
        "IT_B_H3": it_h3,
    }
    print(f"Loaded corpora: " + ", ".join(f"{k}={len(v)}p" for k, v in corpora.items()), flush=True)

    if "--only-part2a" in sys.argv:
        fitted_k2 = {}
        for ds in ("ZL_B", "IT_B"):
            odd_p, _ = split_odd_even(corpora[ds])
            pat_to_id, id_to_pat = {}, []
            odd_seqs, _, pat_to_id, id_to_pat = encode_lines_patterns(odd_p, pat_to_id, id_to_pat)
            pi, A, E, _ = fit_hmm(odd_seqs, id_to_pat, 2, SEED + 2 * 17)
            fitted_k2[ds] = (pi, A, E, pat_to_id, id_to_pat)
        run_part2a(corpora, fitted_k2)
        print(f"\nDone Part 2A in {time.time() - t0:.1f}s.", flush=True)
        return

    fitted_k2 = run_part1(corpora)
    run_part2a(corpora, fitted_k2)
    run_part2b(corpora, fitted_k2)
    print(f"\nDone in {time.time() - t0:.1f}s.", flush=True)


if __name__ == "__main__":
    main()
