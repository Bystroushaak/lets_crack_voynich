"""
Testing the word-to-word differential change reader (unmeasured hypothesis from
I446) against exact seam-preserving triple-shuffles (TRIPLE_SHUF_CORPUS and
TRIPLE_SHUF_PAGE) and calibrated blind SA decryption across 5 languages (I619).

Follows pre-registered plan.md (commit 0d147ca5) with zero parameter deviations.
Text-level analysis only; does not call box.wheel.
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

OUT_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(ROOT, "data")

SEED = 20261221
N_SHUF_TRIPLE = 200
N_SHUF_SA = 10
SA_RESTARTS = 6
SA_STEPS = 12000
ALPHA_BG = 1.0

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

CORE_ANCHORS = ("ckh", "cth", "cph", "cfh", "sh", "ch", "k", "t", "p", "f", "d", "s", "l", "r", "y")
END_SUFFIXES = ("edy", "dy", "ey", "y", "aiin", "ain", "in", "ol", "or", "al", "ar", "am", "om", "s", "l", "r", "n", "d", "o")
CORE_RE = re.compile("(" + "|".join(CORE_ANCHORS) + ")")


def det_seed(*parts):
    key = "|".join(str(x) for x in parts).encode("utf-8")
    return SEED + (zlib.crc32(key) & 0x7FFFFFFF)


def folio_num(name):
    m = re.search(r"(\d+)", name)
    return int(m.group(1)) if m else 0


_SLOT_CACHE = {}


def parse_slots(w):
    cached = _SLOT_CACHE.get(w)
    if cached is not None:
        return cached
    if w.startswith("qo"):
        pref, rem = "qo", w[2:]
    elif w.startswith("sh"):
        pref, rem = "sh", w[2:]
    elif w.startswith("ch"):
        pref, rem = "ch", w[2:]
    elif w.startswith("o") and len(w) > 1:
        pref, rem = "o", w[1:]
    else:
        pref, rem = "", w

    m = CORE_RE.search(rem)
    core = m.group(1) if m else "NONE"
    ei = (min(2, w.count("e")), min(2, w.count("i")))

    end = "OTHER"
    for suf in END_SUFFIXES:
        if w.endswith(suf):
            end = suf
            break

    res = (pref, core, ei, end)
    _SLOT_CACHE[w] = res
    return res


def diff_mask16(w1, w2):
    if w1 == w2:
        return 0
    p1, c1, ei1, e1 = parse_slots(w1)
    p2, c2, ei2, e2 = parse_slots(w2)
    b3 = int(p1 != p2)
    b2 = int(c1 != c2)
    b1 = int(ei1 != ei2)
    b0 = int(e1 != e2)
    mask = (b3 << 3) | (b2 << 2) | (b1 << 1) | b0
    if mask == 0:
        mask = 2
    return mask


def diff_op_raw(w1, w2):
    if w1 == w2:
        return "SAME"
    p1, c1, ei1, e1 = parse_slots(w1)
    p2, c2, ei2, e2 = parse_slots(w2)
    b3 = int(p1 != p2)
    b2 = int(c1 != c2)
    b1 = int(ei1 != ei2)
    b0 = int(e1 != e2)
    mask = (b3 << 3) | (b2 << 2) | (b1 << 1) | b0
    if mask == 0:
        return "EI_CHG"
    n_chg = b3 + b2 + b1 + b0
    if n_chg == 1:
        if b3:
            return "P_" + (p2 if p2 else "BARE")
        if b2:
            return "C_" + c2
        if b1:
            if ei2[0] > ei1[0]:
                return "E_UP"
            if ei2[0] < ei1[0]:
                return "E_DN"
            if ei2[1] > ei1[1]:
                return "I_UP"
            if ei2[1] < ei1[1]:
                return "I_DN"
            return "EI_CHG"
        return "D_" + e2
    return f"M{mask}_{e2}"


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
        plines = []
        for li in range(min(len(zl_lns), len(it_lns))):
            zw, iw = zl_lns[li], it_lns[li]
            ws = [zw[j] for j in range(min(len(zw), len(iw))) if zw[j] == iw[j]]
            if ws:
                plines.append(ws)
        if plines:
            agreed.append((name, par, h, plines))
    return agreed


def split_odd_even(pages):
    return [p for p in pages if p[1] == 1], [p for p in pages if p[1] == 0]


def load_lang_continuous(filename, K):
    path = os.path.join(DATA_DIR, filename)
    with open(path, encoding="utf-8", errors="ignore") as f:
        raw = f.read().lower()
    chars = [FOLD17.get(ch, ch) for ch in raw if "a" <= ch <= "z"]
    cnt = Counter(chars)
    topK = [c for c, _ in cnt.most_common(K)]
    c2i = {c: i for i, c in enumerate(topK)}
    stream = [c2i[c] for c in chars if c in c2i]
    bg = np.ones((K, K), dtype=np.float64) * 0.5
    ug = np.ones(K, dtype=np.float64) * 0.5
    for i in range(len(stream) - 1):
        a, b = stream[i], stream[i + 1]
        ug[a] += 1
        bg[a, b] += 1
    ug[stream[-1]] += 1
    logP_bg = np.log2(bg / bg.sum(axis=1, keepdims=True))
    logP_ug = np.log2(ug / ug.sum())
    return topK, c2i, stream, logP_bg, logP_ug


def build_synthetic_controls(zlb_pages):
    rng = random.Random(det_seed("SYNTH_CONTROLS"))
    _, _, lat_stream16, _, _ = load_lang_continuous("latin_caesar.txt", 16)

    P_VALS = ("qo", "")
    C_VALS = ("k", "t", "s")
    EI_VALS = ("", "e")
    E_VALS = ("al", "ar", "ol", "or")

    def make_diff_latin_pages(noise_rate, seed_tag):
        r = random.Random(det_seed(seed_tag))
        # Random bijection from Latin 0..15 -> DIFF_MASK16 0..15
        perm = list(range(16))
        r.shuffle(perm)
        pos = 0
        out = []
        rt_ok = rt_tot = 0
        for name, par, h, plines in zlb_pages:
            nl = []
            for ln in plines:
                L = len(ln)
                if L == 0:
                    continue
                ip = r.randrange(len(P_VALS))
                ic = r.randrange(len(C_VALS))
                ie = r.randrange(len(EI_VALS))
                id_ = r.randrange(len(E_VALS))
                w_cur = P_VALS[ip] + C_VALS[ic] + EI_VALS[ie] + E_VALS[id_]
                row = [w_cur]
                for _ in range(1, L):
                    sym = lat_stream16[pos % len(lat_stream16)]
                    pos += 1
                    m = perm[sym]
                    if noise_rate > 0.0 and r.random() < noise_rate:
                        m = r.randrange(16)
                    if m & 8:
                        ip = (ip + 1) % len(P_VALS)
                    if m & 4:
                        ic = (ic + 1) % len(C_VALS)
                    if m & 2:
                        ie = (ie + 1) % len(EI_VALS)
                    if m & 1:
                        id_ = (id_ + 1) % len(E_VALS)
                    w_nxt = P_VALS[ip] + C_VALS[ic] + EI_VALS[ie] + E_VALS[id_]
                    got = diff_mask16(w_cur, w_nxt)
                    rt_ok += int(got == m)
                    rt_tot += 1
                    row.append(w_nxt)
                    w_cur = w_nxt
                nl.append(row)
            out.append((name, par, h, nl))
        return out, rt_ok, rt_tot

    p_clean, ok_c, tot_c = make_diff_latin_pages(0.0, "PLANT_CLEAN")
    assert ok_c == tot_c, f"Clean planted round-trip failed: {ok_c}/{tot_c}"
    p_noise, ok_n, tot_n = make_diff_latin_pages(0.15, "PLANT_NOISE")
    assert ok_n == tot_n, f"Noise planted round-trip failed: {ok_n}/{tot_n}"

    # PLANT_M1_WORD: 1-step Markov chain over real ZL_B words (within each parity/corpus to avoid memorization across folds)
    p_m1 = []
    # Build transitions within each folio parity so odd/even split stays strict
    for par_val in (1, 0):
        sub = [p for p in zlb_pages if p[1] == par_val]
        trans = defaultdict(list)
        starts = []
        for _, _, _, plines in sub:
            for ln in plines:
                if not ln:
                    continue
                starts.append(ln[0])
                for i in range(len(ln) - 1):
                    trans[ln[i]].append(ln[i + 1])
        for name, par, h, plines in sub:
            nl = []
            for ln in plines:
                if not ln:
                    continue
                cur = rng.choice(starts)
                row = [cur]
                for _ in range(1, len(ln)):
                    pool = trans.get(cur)
                    cur = rng.choice(pool) if pool else rng.choice(starts)
                    row.append(cur)
                nl.append(row)
            p_m1.append((name, par, h, nl))

    # PLANT_PAGE_SHUF: words shuffled randomly within each ZL_B folio
    p_shuf = []
    for name, par, h, plines in zlb_pages:
        flat = [w for ln in plines for w in ln]
        rng.shuffle(flat)
        idx = 0
        nl = []
        for ln in plines:
            nl.append(flat[idx:idx + len(ln)])
            idx += len(ln)
        p_shuf.append((name, par, h, nl))

    return [
        ("PLANT_DIFF_LATIN_CLEAN", p_clean, f"{ok_c}/{tot_c}"),
        ("PLANT_DIFF_LATIN_15NOISE", p_noise, f"{ok_n}/{tot_n}"),
        ("PLANT_M1_WORD", p_m1, "neg_m1"),
        ("PLANT_PAGE_SHUF", p_shuf, "neg_page"),
    ]


def build_diff_encoder(odd_pages, mode):
    if mode == "DIFF_MASK16":
        return 16, lambda w1, w2: diff_mask16(w1, w2)
    cnt = Counter()
    for _, _, _, plines in odd_pages:
        for ln in plines:
            for i in range(len(ln) - 1):
                cnt[diff_op_raw(ln[i], ln[i + 1])] += 1
    top16 = [lab for lab, _ in cnt.most_common(16)]
    l2i = {lab: idx for idx, lab in enumerate(top16)}
    return 17, lambda w1, w2: l2i.get(diff_op_raw(w1, w2), 16)


def extract_triples(pages):
    triples = []
    for fol, _, _, plines in pages:
        for ln in plines:
            for i in range(1, len(ln) - 1):
                triples.append((fol, ln[i - 1], ln[i], ln[i + 1]))
    return triples


def fit_bigram_model(triples, enc, K):
    bg = np.full((K, K), ALPHA_BG, dtype=np.float64)
    ug = np.full(K, ALPHA_BG, dtype=np.float64)
    for _, w0, w1, w2 in triples:
        a = enc(w0, w1)
        b = enc(w1, w2)
        bg[a, b] += 1.0
        ug[b] += 1.0
    logP_bg = np.log2(bg / bg.sum(axis=1, keepdims=True))
    logP_ug = np.log2(ug / ug.sum())
    return logP_bg, logP_ug


def eval_triples_pairs(d_in, d_out, logP_bg, logP_ug, K):
    n = len(d_in)
    if n == 0:
        return 0.0, 0.0, 0.0, 0.0
    h_base = float(-np.mean(logP_ug[d_out]))
    h_bg = float(-np.mean(logP_bg[d_in, d_out]))
    gain = h_base - h_bg
    # Empirical MI on held-out pairs
    C = np.zeros((K, K), dtype=np.float64)
    np.add.at(C, (d_in, d_out), 1.0)
    P = C / n
    px = P.sum(axis=1, keepdims=True)
    py = P.sum(axis=0, keepdims=True)
    nz = P > 0
    mi = float(np.sum(P[nz] * np.log2(P[nz] / (px * py)[nz])))
    return h_base, h_bg, gain, mi


def triple_shuffle_test(even_triples, enc, logP_bg, logP_ug, K, level, rng):
    # Group triples by middle word w1 (corpus) or (fol, w1) (page), keeping groups with count >= 2
    groups = defaultdict(list)
    for fol, w0, w1, w2 in even_triples:
        key = w1 if level == "corpus" else (fol, w1)
        groups[key].append((enc(w0, w1), enc(w1, w2)))

    active_groups = [g for g in groups.values() if len(g) >= 2]
    if not active_groups:
        return 0, 0.0, 0.0, 0.0, 0.0, 0, 0.0, 0

    d_in_list = []
    d_out_list = []
    group_slices = []
    pos = 0
    for g in active_groups:
        L = len(g)
        for a, b in g:
            d_in_list.append(a)
            d_out_list.append(b)
        group_slices.append((pos, pos + L))
        pos += L

    d_in = np.array(d_in_list, dtype=np.int32)
    d_out = np.array(d_out_list, dtype=np.int32)
    n_el = len(d_in)
    h_base, h_bg, real_gain, real_mi = eval_triples_pairs(d_in, d_out, logP_bg, logP_ug, K)

    null_gains = []
    null_mis = []
    d_out_buf = d_out.copy()
    np_rng = np.random.default_rng(rng.randrange(1 << 30))
    for _ in range(N_SHUF_TRIPLE):
        for s, e in group_slices:
            np_rng.shuffle(d_out_buf[s:e])
        _, _, ng, nmi = eval_triples_pairs(d_in, d_out_buf, logP_bg, logP_ug, K)
        null_gains.append(ng)
        null_mis.append(nmi)

    null_gain_mean = float(np.mean(null_gains))
    null_mi_mean = float(np.mean(null_mis))
    gt_gain = sum(1 for x in null_gains if real_gain > x)
    gt_mi = sum(1 for x in null_mis if real_mi > x)
    return n_el, h_base, h_bg, real_gain, real_gain - null_gain_mean, gt_gain, real_mi - null_mi_mean, gt_mi


def run_sa_k(C_bg, logP_bg, K, seed):
    rng = random.Random(seed)
    tot_ev = float(np.sum(C_bg))
    scale_t = max(1.0, tot_ev / 3.0)
    C_l = C_bg.tolist()
    C_T = C_bg.T.tolist()
    bg_l = logP_bg.tolist()
    bg_T = logP_bg.T.tolist()

    best_sc = -1e300
    best_p = None
    rng_rr = rng.randrange
    rng_r = rng.random
    exp = math.exp
    t_hi = 0.08 * scale_t
    t_lo = 0.0001 * scale_t
    ratio = t_lo / t_hi

    for _ in range(SA_RESTARTS):
        p = list(range(K))
        rng.shuffle(p)
        cur = 0.0
        for u in range(K):
            pu = p[u]
            rc, rb = C_l[u], bg_l[pu]
            for v in range(K):
                c = rc[v]
                if c:
                    cur += c * rb[p[v]]
        for step in range(SA_STEPS):
            temp = t_hi * (ratio ** (step / SA_STEPS))
            i = rng_rr(K)
            j = rng_rr(K - 1)
            if j >= i:
                j += 1
            pi, pj = p[i], p[j]
            ci_r, cj_r = C_l[i], C_l[j]
            ci_c, cj_c = C_T[i], C_T[j]
            bi_r, bj_r = bg_l[pi], bg_l[pj]
            bi_c, bj_c = bg_T[pi], bg_T[pj]

            old_c = -(ci_r[i] * bi_r[pi] + cj_r[j] * bj_r[pj] + ci_r[j] * bi_r[pj] + cj_r[i] * bj_r[pi])
            for k in range(K):
                pk = p[k]
                old_c += ci_r[k] * bi_r[pk] + cj_r[k] * bj_r[pk] + ci_c[k] * bi_c[pk] + cj_c[k] * bj_c[pk]

            p[i], p[j] = pj, pi
            new_c = -(ci_r[i] * bj_r[pj] + cj_r[j] * bi_r[pi] + ci_r[j] * bi_r[pi] + cj_r[i] * bj_r[pj])
            for k in range(K):
                pk = p[k]
                new_c += ci_r[k] * bj_r[pk] + cj_r[k] * bi_r[pk] + ci_c[k] * bj_c[pk] + cj_c[k] * bj_c[pk]

            delta = new_c - old_c
            if delta >= 0.0 or rng_r() < exp(delta / temp):
                cur += delta
            else:
                p[i], p[j] = pi, pj

        if cur > best_sc:
            best_sc = cur
            best_p = np.array(p, dtype=np.int32)
    return best_p, best_sc


def pairs_to_counts(d_in, d_out, K):
    C = np.zeros((K, K), dtype=np.float64)
    np.add.at(C, (d_in, d_out), 1.0)
    ug = np.bincount(d_out, minlength=K).astype(np.float64)
    return C, ug, len(d_in)


def make_shuffled_pairs(triples, enc, np_rng):
    groups = defaultdict(list)
    for _, w0, w1, w2 in triples:
        groups[w1].append((enc(w0, w1), enc(w1, w2)))
    d_in, d_out = [], []
    for g in groups.values():
        if len(g) < 2:
            continue
        ins = [a for a, _ in g]
        outs = [b for _, b in g]
        np_rng.shuffle(outs)
        d_in.extend(ins)
        d_out.extend(outs)
    return np.array(d_in, dtype=np.int32), np.array(d_out, dtype=np.int32)


def make_real_eligible_pairs(triples, enc):
    cnt = Counter(w1 for _, _, w1, _ in triples)
    d_in, d_out = [], []
    for _, w0, w1, w2 in triples:
        if cnt[w1] >= 2:
            d_in.append(enc(w0, w1))
            d_out.append(enc(w1, w2))
    return np.array(d_in, dtype=np.int32), np.array(d_out, dtype=np.int32)


def eval_sa_lift(perm, C_ev, ug_ev, n_ev, logP_bg, logP_ug):
    if n_ev == 0:
        return 0.0
    ll_bg = float(np.sum(C_ev * logP_bg[np.ix_(perm, perm)]))
    ll_ug = float(np.sum(ug_ev * logP_ug[perm]))
    return (ll_bg - ll_ug) / n_ev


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

    controls = build_synthetic_controls(zl_b)
    datasets = [
        ("ZL_B", zl_b, "real"),
        ("IT_B", it_b, "real"),
        ("TOKEN_AGREED_B", tok_b, "real"),
        ("ZL_A", zl_a, "real"),
        ("IT_A", it_a, "real"),
        ("ZL_B_H2", zl_h2, "real"),
        ("ZL_B_H3", zl_h3, "real"),
        ("IT_B_H2", it_h2, "real"),
        ("IT_B_H3", it_h3, "real"),
    ] + controls

    print("=== PART A: MODEL-FREE DIFFERENTIAL TRIPLE-SHUFFLE TESTS ===", flush=True)
    rng = random.Random(det_seed("TRIPLE_SHUF"))
    triple_rows = []
    for ds_name, pages, tag in datasets:
        odd_p, even_p = split_odd_even(pages)
        odd_tr = extract_triples(odd_p)
        even_tr = extract_triples(even_p)
        for mode in ("DIFF_MASK16", "DIFF_OP17"):
            K, enc = build_diff_encoder(odd_p, mode)
            logP_bg, logP_ug = fit_bigram_model(odd_tr, enc, K)
            nc, hb_c, hbg_c, rg_c, ex_c, gt_c, mi_ex_c, gt_mic = triple_shuffle_test(even_tr, enc, logP_bg, logP_ug, K, "corpus", rng)
            np_, hb_p, hbg_p, rg_p, ex_p, gt_p, mi_ex_p, gt_mip = triple_shuffle_test(even_tr, enc, logP_bg, logP_ug, K, "page", rng)

            # Reverse fold even -> odd
            K_r, enc_r = build_diff_encoder(even_p, mode)
            lbg_r, lug_r = fit_bigram_model(even_tr, enc_r, K_r)
            _, _, _, _, rev_ex_c, rev_gt_c, _, _ = triple_shuffle_test(odd_tr, enc_r, lbg_r, lug_r, K_r, "corpus", rng)
            _, _, _, _, rev_ex_p, rev_gt_p, _, _ = triple_shuffle_test(odd_tr, enc_r, lbg_r, lug_r, K_r, "page", rng)

            triple_rows.append({
                "dataset": ds_name,
                "tag": tag,
                "mode": mode,
                "n_corpus_el": nc,
                "H_base_corpus": f"{hb_c:.5f}",
                "H_bg_corpus": f"{hbg_c:.5f}",
                "real_gain_corpus": f"{rg_c:+.5f}",
                "excess_corpus": f"{ex_c:+.5f}",
                "gt_corpus": f"{gt_c}/{N_SHUF_TRIPLE}",
                "mi_excess_corpus": f"{mi_ex_c:+.5f}",
                "gt_mi_corpus": f"{gt_mic}/{N_SHUF_TRIPLE}",
                "n_page_el": np_,
                "excess_page": f"{ex_p:+.5f}",
                "gt_page": f"{gt_p}/{N_SHUF_TRIPLE}",
                "mi_excess_page": f"{mi_ex_p:+.5f}",
                "rev_excess_corpus": f"{rev_ex_c:+.5f}",
                "rev_gt_corpus": f"{rev_gt_c}/{N_SHUF_TRIPLE}",
                "rev_excess_page": f"{rev_ex_p:+.5f}",
                "rev_gt_page": f"{rev_gt_p}/{N_SHUF_TRIPLE}",
            })
            print(
                f"  {ds_name:24s} {mode:11s} | corp(n={nc:5d}) ex={ex_c:+.4f} ({gt_c:3d}/200) mi_ex={mi_ex_c:+.4f} "
                f"| page(n={np_:4d}) ex={ex_p:+.4f} ({gt_p:3d}/200) | rev_c={rev_ex_c:+.4f} rev_p={rev_ex_p:+.4f}",
                flush=True,
            )

    write_tsv(os.path.join(OUT_DIR, "diff_triple_tests.tsv"), triple_rows)

    print("\n=== PART B: CALIBRATED BLIND SA DECRYPTION ON DIFFERENTIAL STREAM ===", flush=True)
    lang_models = {16: {}, 17: {}}
    for K in (16, 17):
        for lname, fname in LANG_FIVE:
            lang_models[K][lname] = load_lang_continuous(fname, K)

    sa_targets = [
        ("PLANT_DIFF_LATIN_CLEAN", controls[0][1], ("latin_caesar",)),
        ("PLANT_DIFF_LATIN_15NOISE", controls[1][1], ("latin_caesar",)),
        ("PLANT_M1_WORD", controls[2][1], ("latin_caesar",)),
        ("ZL_B", zl_b, tuple(x[0] for x in LANG_FIVE)),
        ("IT_B", it_b, tuple(x[0] for x in LANG_FIVE)),
    ]

    sa_rows = []
    for ds_name, pages, target_langs in sa_targets:
        odd_p, even_p = split_odd_even(pages)
        odd_tr = extract_triples(odd_p)
        even_tr = extract_triples(even_p)
        for mode in ("DIFF_MASK16", "DIFF_OP17"):
            if ds_name.startswith("PLANT_DIFF_LATIN") and mode == "DIFF_OP17":
                # Keep both modes tested on all targets as pre-registered
                pass
            K, enc = build_diff_encoder(odd_p, mode)
            od_in, od_out = make_real_eligible_pairs(odd_tr, enc)
            ev_in, ev_out = make_real_eligible_pairs(even_tr, enc)
            C_tr, _, _ = pairs_to_counts(od_in, od_out, K)
            C_ev, ug_ev, n_ev = pairs_to_counts(ev_in, ev_out, K)

            # Precompute 10x TRIPLE_SHUF_CORPUS train/eval pairs
            shuf_pairs = []
            for ri in range(N_SHUF_SA):
                npr = np.random.default_rng(det_seed(ds_name, mode, "SA_SHUF", ri))
                s_oi, s_oo = make_shuffled_pairs(odd_tr, enc, npr)
                s_ei, s_eo = make_shuffled_pairs(even_tr, enc, npr)
                shuf_pairs.append((pairs_to_counts(s_oi, s_oo, K)[0], pairs_to_counts(s_ei, s_eo, K)))

            # Also get first 40 consecutive diffs on even_p[0] for sample decoding
            first_diffs = []
            for _, _, _, plines in even_p:
                for ln in plines:
                    for i in range(len(ln) - 1):
                        first_diffs.append(enc(ln[i], ln[i + 1]))
                        if len(first_diffs) >= 48:
                            break
                    if len(first_diffs) >= 48:
                        break
                if len(first_diffs) >= 48:
                    break

            for lname in target_langs:
                topK, _, _, logP_bg, logP_ug = lang_models[K][lname]
                perm_real, _ = run_sa_k(C_tr, logP_bg, K, det_seed(ds_name, mode, lname, "REAL"))
                lift_real = eval_sa_lift(perm_real, C_ev, ug_ev, n_ev, logP_bg, logP_ug)

                null_lifts = []
                for ri in range(N_SHUF_SA):
                    sC_tr, (sC_ev, sug_ev, sn_ev) = shuf_pairs[ri]
                    p_n, _ = run_sa_k(sC_tr, logP_bg, K, det_seed(ds_name, mode, lname, "SHUF", ri))
                    null_lifts.append(eval_sa_lift(p_n, sC_ev, sug_ev, sn_ev, logP_bg, logP_ug))

                n_mean = float(np.mean(null_lifts))
                n_sd = float(np.std(null_lifts))
                delta = lift_real - n_mean
                z = delta / n_sd if n_sd > 1e-9 else 0.0
                sample = "".join(topK[perm_real[d]] for d in first_diffs)

                sa_rows.append({
                    "dataset": ds_name,
                    "mode": mode,
                    "lang": lname,
                    "n_eval": n_ev,
                    "lift_real": f"{lift_real:+.5f}",
                    "lift_trshuf10_mean": f"{n_mean:+.5f}",
                    "lift_trshuf10_sd": f"{n_sd:.5f}",
                    "delta_sa_vs_trshuf": f"{delta:+.5f}",
                    "z_vs_trshuf10": f"{z:+.2f}",
                    "sample_dec_48": sample,
                })
                print(
                    f"  {ds_name:24s} {mode:11s} {lname:17s} | real={lift_real:+.4f} null={n_mean:+.4f}±{n_sd:.4f} "
                    f"| delta={delta:+.4f} (z={z:+.2f}) | {sample[:32]}",
                    flush=True,
                )

    write_tsv(os.path.join(OUT_DIR, "diff_sa_decryption.tsv"), sa_rows)
    print(f"\nDone in {time.time() - t0:.1f}s.", flush=True)


if __name__ == "__main__":
    main()
