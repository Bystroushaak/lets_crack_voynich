"""
M56: Seam-guided Large Disjoint Homophonic Cipher (15th-c. Italian homophonic /
Naibbe-style cipher) over 100% real Currier B vocabulary vs Currier B (ZL + IT).

Tests whether large disjoint homophonic buckets (4-600 real B words per symbol,
selected by the empirical 1-step seam E_{t-1} -> P_t) can pass M38/M46 metrics,
and calibrates three blind detectors (residual I(W_t; W_{t+1} | E_t, P_{t+1}),
off-diagonal lag+2 skip-gram I(W_t; W_{t+2} | folio, W_t!=W_{t+2}), and blind
ODD->EVEN PPMI-SVD homophone clustering) on 100%-RT plants vs Currier B.
"""

from collections import Counter, defaultdict
import math
from pathlib import Path
import random
import re
import sys

import numpy as np

LAB_ROOT = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
sys.path.insert(0, str(LAB_ROOT))
import harness  # noqa: E402

REPO = Path(__file__).resolve().parents[3]
PERIOD_DIR = REPO / "data" / "period"
FOLD17_MAP = {
    "a": 0, "b": 1, "c": 2, "q": 2, "k": 2, "d": 3, "e": 4, "f": 5, "v": 16,
    "g": 6, "h": 6, "i": 7, "j": 7, "y": 7, "l": 8, "m": 9, "n": 10,
    "o": 11, "p": 12, "r": 13, "s": 14, "x": 14, "z": 14, "t": 15, "u": 16, "w": 16,
}


def parse_pme(w):
    p = ""
    rest = w
    for pref in ("qok", "qot", "qol", "qo", "ok", "ot", "ol", "or", "al", "ar", "y", "d", "s", "l", "o"):
        if rest.startswith(pref) and len(rest) > len(pref):
            if pref in ("qok", "qot"):
                p, rest = "qo", rest[2:]
            elif pref in ("ok", "ot"):
                p, rest = "o", rest[1:]
            else:
                p, rest = pref, rest[len(pref) :]
            break
    e = ""
    for suf in ("eedy", "edy", "eey", "aiin", "aiir", "ain", "air", "dy", "ey", "ol", "al", "or", "ar", "am", "in", "y", "n", "r", "l", "m"):
        if rest.endswith(suf) and len(rest) > len(suf):
            e, rest = suf, rest[: -len(suf)]
            break
    if not e and rest:
        e, rest = rest[-1], rest[:-1]
    return p, rest, e


def bench_cls(w):
    if re.search(r"c[ktpf]h", w):
        return "CXH"
    if "sh" in w:
        return "SH"
    if "ch" in w:
        return "CH"
    return "NONE"


def collapse_col(w):
    _, m, e = parse_pme(w)
    s = re.sub(r"c[ktpf]h", "CH", m + e)
    s = s.replace("sh", "CH").replace("ch", "CH")
    s = s.replace("t", "K").replace("k", "K")
    s = s.replace("f", "P").replace("p", "P")
    s = re.sub(r"e+", "e", s)
    s = re.sub(r"i+", "i", s)
    s = s.replace("ol", "AL").replace("al", "AL").replace("or", "AR").replace("ar", "AR")
    return s


def load_voynich_folios(reading):
    pages = harness.load_b(reading)
    folios = []
    shape = []
    for fid, paras in pages.items():
        ps = []
        sh = []
        for para in paras:
            ls = [list(pl.words) for pl in para if pl.words]
            if ls:
                ps.append(ls)
                sh.append([len(ln) for ln in ls])
        if ps:
            folios.append((fid, ps))
            shape.append((fid, sh))
    return folios, shape


def load_latin_streams(max_tokens=30000):
    txt = ""
    for name in ("latin_herbarium_egerton747.txt", "latin_trotula.txt", "latin_viterbo_de_balneis.txt"):
        txt += " " + (PERIOD_DIR / name).read_text(encoding="utf-8", errors="ignore").lower()
    words = [w.replace("v", "u").replace("j", "i") for w in re.findall(r"[a-z]+", txt)]

    # Stream 1: folded17 single characters
    c17 = [f"C{FOLD17_MAP[ch]:02d}" for w in words for ch in w if ch in FOLD17_MAP][:max_tokens]

    # Stream 2: Naibbe-style 1-or-2 char chunks (top 70 digrams + 17 single chars)
    raw_chars = [FOLD17_MAP[ch] for w in words for ch in w if ch in FOLD17_MAP][: max_tokens * 2]
    dg_counts = Counter((raw_chars[i], raw_chars[i + 1]) for i in range(len(raw_chars) - 1))
    top70_dg = {dg for dg, _ in dg_counts.most_common(70)}
    naibbe = []
    i = 0
    while i < len(raw_chars) and len(naibbe) < max_tokens:
        if i + 1 < len(raw_chars) and (raw_chars[i], raw_chars[i + 1]) in top70_dg:
            naibbe.append(f"D{raw_chars[i]:02d}_{raw_chars[i+1]:02d}")
            i += 2
        else:
            naibbe.append(f"C{raw_chars[i]:02d}")
            i += 1

    # Stream 3: top-60 Latin syllables + single-char fallback
    vowels = set("aeiouy")
    raw_syls = []
    for w in words:
        j = 0
        n = len(w)
        while j < n:
            st = j
            while j < n and w[j] not in vowels:
                j += 1
            while j < n and w[j] in vowels:
                j += 1
            if j < n:
                cs = j
                while j < n and w[j] not in vowels:
                    j += 1
                if j < n and j - cs >= 2:
                    j = cs + 1
                elif j < n:
                    j = cs
            if w[st:j]:
                raw_syls.append(w[st:j])
        if len(raw_syls) >= max_tokens * 2:
            break
    top60_syl = {s for s, _ in Counter(raw_syls).most_common(60)}
    syl_stream = []
    for s in raw_syls:
        if s in top60_syl:
            syl_stream.append(f"S_{s}")
        else:
            for ch in s:
                if ch in FOLD17_MAP:
                    syl_stream.append(f"C{FOLD17_MAP[ch]:02d}")
        if len(syl_stream) >= max_tokens:
            break
    return c17, naibbe, syl_stream[:max_tokens]


class SeamGuidedHomophonicCipher:
    """
    100% reversible large disjoint homophonic cipher over real Currier B words.

    Partitions the entire Currier B vocabulary into disjoint buckets H(sym)
    proportional to plaintext symbol frequencies, then picks w_t in H(sym_t)
    weighted by freq(w) * empirical_seam(E_{t-1}, B_{t-1} -> P_t).
    """

    def __init__(self, voy_word_counts, seam_weights, plain_counts, seed=42):
        self.rng = random.Random(seed)
        self.seam_weights = seam_weights
        # Assign every real B word to exactly ONE plaintext symbol (greedy water-filling)
        syms = [s for s, _ in plain_counts.most_common()]
        tot_p = sum(plain_counts.values())
        tot_v = sum(voy_word_counts.values())
        target = {s: (plain_counts[s] / tot_p) * tot_v for s in syms}
        load = {s: 0.0 for s in syms}
        self.buckets = {s: [] for s in syms}
        self.word_to_sym = {}

        # Sort real B words descending so high-freq words fill proportional quotas cleanly
        sorted_voy = sorted(voy_word_counts.items(), key=lambda kv: (-kv[1], kv[0]))
        # First guarantee every symbol gets at least 1 word
        for idx, s in enumerate(syms):
            if idx < len(sorted_voy):
                w, c = sorted_voy[idx]
                self.buckets[s].append((w, c, parse_pme(w)[0], parse_pme(w)[2], bench_cls(w)))
                self.word_to_sym[w] = s
                load[s] += c
        for w, c in sorted_voy[len(syms) :]:
            # Pick symbol with largest remaining fractional deficit
            best_s = max(syms, key=lambda s: (target[s] - load[s]) / max(target[s], 1.0))
            self.buckets[best_s].append((w, c, parse_pme(w)[0], parse_pme(w)[2], bench_cls(w)))
            self.word_to_sym[w] = best_s
            load[best_s] += c

        # Precompute per-bucket prefix-grouped fast samplers
        self.bucket_words = {}
        self.bucket_base_w = {}
        self.bucket_p = {}
        for s, items in self.buckets.items():
            self.bucket_words[s] = [it[0] for it in items]
            self.bucket_base_w[s] = [float(it[1]) for it in items]
            self.bucket_p[s] = [it[2] for it in items]

    def write_line(self, plain_syms):
        out = []
        prev_key = None
        for s in plain_syms:
            ws = self.bucket_words[s]
            bw = self.bucket_base_w[s]
            ps = self.bucket_p[s]
            if prev_key is None or len(ws) == 1:
                w = self.rng.choices(ws, weights=bw, k=1)[0]
            else:
                sm = self.seam_weights.get(prev_key)
                if sm:
                    wts = [b * sm.get(p, 0.25) for b, p in zip(bw, ps)]
                    w = self.rng.choices(ws, weights=wts, k=1)[0]
                else:
                    w = self.rng.choices(ws, weights=bw, k=1)[0]
            out.append(w)
            _, _, e = parse_pme(w)
            prev_key = (e, bench_cls(w))
        return out

    def read_line(self, voy_words):
        return [self.word_to_sym[w] for w in voy_words]

    def encode_shape(self, plain_stream, shape):
        out = []
        pos = 0
        n = len(plain_stream)
        n_lines = 0
        for fid, sh_p in shape:
            paras = []
            for lens in sh_p:
                lines = []
                for L in lens:
                    if pos + L > n:
                        pos = 0
                    chunk = plain_stream[pos : pos + L]
                    pos += L
                    coded = self.write_line(chunk)
                    assert self.read_line(coded) == chunk, "Homophonic RT fail!"
                    lines.append(coded)
                    n_lines += 1
                paras.append(lines)
            out.append((fid, paras))
        return out, n_lines


def learn_seam_weights(folios):
    """
    Learn empirical lift P(P_{t+1} | E_t, B_t) / P(P_{t+1}) from ODD folios only.
    """
    p_cnt = Counter()
    eb_p = defaultdict(Counter)
    for fi, (_, paras) in enumerate(folios):
        if fi % 2 != 0:
            continue
        for para in paras:
            for ln in para:
                for i in range(len(ln) - 1):
                    _, _, e = parse_pme(ln[i])
                    b = bench_cls(ln[i])
                    p2, _, _ = parse_pme(ln[i + 1])
                    p_cnt[p2] += 1
                    eb_p[(e, b)][p2] += 1
    tot = sum(p_cnt.values())
    weights = {}
    for k, c in eb_p.items():
        sk = sum(c.values())
        if sk < 15:
            continue
        weights[k] = {}
        for p2, v in c.items():
            lift = (v / sk) / max(p_cnt[p2] / tot, 1e-6)
            weights[k][p2] = min(max(lift, 0.05), 8.0)
    return weights


def mi_bits_int(xs, ys, ky):
    n = len(xs)
    if n < 2:
        return 0.0
    cx = Counter(xs)
    cy = Counter(ys)
    cxy = Counter(x * ky + y for x, y in zip(xs, ys))
    logn = math.log2(n)
    mi = 0.0
    for code, c in cxy.items():
        x, y = divmod(code, ky)
        mi += c * (math.log2(c) + logn - math.log2(cx[x]) - math.log2(cy[y]))
    return mi / n


def cmi_excess(triples, n_shuf=50, seed=17):
    n = len(triples)
    if n == 0:
        return 0.0, n_shuf
    xm = {}
    ym = {}
    by_z = defaultdict(list)
    for x, y, z in triples:
        xi = xm.get(x)
        if xi is None:
            xi = len(xm)
            xm[x] = xi
        yi = ym.get(y)
        if yi is None:
            yi = len(ym)
            ym[y] = yi
        by_z[z].append((xi, yi))
    ky = max(len(ym), 1)
    groups = [([a for a, _ in ps], [b for _, b in ps]) for ps in by_z.values() if len(ps) >= 2]
    obs = sum((len(xs) / n) * mi_bits_int(xs, ys, ky) for xs, ys in groups)
    rng = random.Random(seed)
    nulls = []
    for _ in range(n_shuf):
        tot = 0.0
        for xs, ys in groups:
            ys_s = list(ys)
            rng.shuffle(ys_s)
            tot += (len(xs) / n) * mi_bits_int(xs, ys_s, ky)
        nulls.append(tot)
    mean_null = sum(nulls) / len(nulls)
    ge = sum(1 for v in nulls if v >= obs)
    return (obs - mean_null) * 1000.0, ge


def rare_within_para_f5(folios, n_shuf=40, seed=31):
    """
    Within-paragraph RARE (>top15) F5_distinct (A != B) on [COL] bodies.
    """
    paras = [[[collapse_col(w) for w in ln] for ln in para] for _, ps in folios for para in ps]
    all_c = [w for p in paras for ln in p for w in ln]
    top15 = {w for w, _ in Counter(all_c).most_common(15)}

    def rate(ps):
        rt = tt = 0
        for p in ps:
            bgs = []
            for ln in p:
                for i in range(len(ln) - 1):
                    a, b = ln[i], ln[i + 1]
                    if a != b and a not in top15 and b not in top15:
                        bgs.append((a, b))
            c = Counter(bgs)
            tt += len(bgs)
            rt += sum(v for v in c.values() if v >= 2)
        return rt / tt * 100.0 if tt else 0.0

    obs = rate(paras)
    flat_p = [([w for ln in p for w in ln], [len(ln) for ln in p]) for p in paras]
    rng = random.Random(seed)
    nulls = []
    for _ in range(n_shuf):
        sp = []
        for flat, lens in flat_p:
            arr = list(flat)
            rng.shuffle(arr)
            pos = 0
            sl = []
            for L in lens:
                sl.append(arr[pos : pos + L])
                pos += L
            sp.append(sl)
        nulls.append(rate(sp))
    return obs - sum(nulls) / n_shuf


def blind_ppmi_svd_clusters(folios, top_n=100, k_clusters=12, seed=42):
    """
    Unsupervised ODD-only homophone discovery via PPMI + SVD + k-means on
    word co-occurrence (left + right contexts), evaluated BLINDLY on EVEN folios.
    """
    odd_words = [
        w for fi, (_, ps) in enumerate(folios) if fi % 2 == 0
        for p in ps for ln in p for w in ln
    ]
    top_vocab = [w for w, _ in Counter(odd_words).most_common(top_n)]
    w2i = {w: i for i, w in enumerate(top_vocab)}

    # Build left+right co-occurrence matrix over top_n words (ODD folios only)
    mat = np.zeros((top_n, top_n * 2), dtype=np.float64)
    for fi, (_, ps) in enumerate(folios):
        if fi % 2 != 0:
            continue
        for p in ps:
            for ln in p:
                for i in range(len(ln) - 1):
                    a, b = ln[i], ln[i + 1]
                    ia, ib = w2i.get(a), w2i.get(b)
                    if ia is not None and ib is not None:
                        mat[ia, ib] += 1.0          # right context of a
                        mat[ib, top_n + ia] += 1.0  # left context of b

    tot = mat.sum()
    if tot < 10:
        return {}
    row_s = mat.sum(axis=1, keepdims=True) + 1e-9
    col_s = mat.sum(axis=0, keepdims=True) + 1e-9
    pmi = np.log2((mat * tot) / (row_s * col_s) + 1e-12)
    ppmi = np.maximum(pmi, 0.0)

    u, s, _ = np.linalg.svd(ppmi, full_matrices=False)
    dim = min(12, u.shape[1])
    emb = u[:, :dim] * np.sqrt(np.maximum(s[:dim], 0.0))
    norms = np.linalg.norm(emb, axis=1, keepdims=True) + 1e-9
    emb = emb / norms

    # Deterministic k-means on unit sphere
    rng = np.random.default_rng(seed)
    centers = emb[rng.choice(top_n, size=k_clusters, replace=False)].copy()
    labels = np.zeros(top_n, dtype=int)
    for _ in range(25):
        sims = emb @ centers.T
        labels = np.argmax(sims, axis=1)
        for c in range(k_clusters):
            idx = np.where(labels == c)[0]
            if len(idx) > 0:
                v = emb[idx].mean(axis=0)
                centers[c] = v / (np.linalg.norm(v) + 1e-9)
    return {w: f"CL{int(labels[i]):02d}" for i, w in enumerate(top_vocab)}


def evaluate_homophonic(name, folios, n_shuf=50):
    all_w = [w for _, ps in folios for p in ps for ln in p for w in ln]
    c_w = Counter(all_w)
    ttr = sum(len(set(all_w[i : i + 1000])) / 1000.0 for i in range(0, min(len(all_w), 15000) - 999, 1000)) / max(1, min(len(all_w), 15000) // 1000)
    hapax = sum(1 for v in c_w.values() if v == 1) / len(c_w) * 100.0
    top60 = {w for w, _ in c_w.most_common(60)}

    # E->P seam
    ep_tri = []
    # Residual word-to-word MI strictly GIVEN exact (E_t, B_t, P_{t+1}) AND within-folio on EVEN folios
    w_over_seam = []
    w_over_fseam = []
    # Skip-1 off-diagonal MI I(W_t; W_{t+2} | folio) restricted to W_t != W_{t+2}
    skip1_off = []

    cl_map = blind_ppmi_svd_clusters(folios, top_n=100, k_clusters=12, seed=42)
    cl_over_seam = []
    cl_over_fseam = []
    cl_skip1 = []

    for fi, (fid, ps) in enumerate(folios):
        is_even = (fi % 2 == 1)
        for p in ps:
            for ln in p:
                L = len(ln)
                for i in range(L - 1):
                    w1, w2 = ln[i], ln[i + 1]
                    _, _, e1 = parse_pme(w1)
                    b1 = bench_cls(w1)
                    p2, _, _ = parse_pme(w2)
                    ep_tri.append((e1, p2, fid))
                    if is_even:
                        bw1 = w1 if w1 in top60 else "_O"
                        bw2 = w2 if w2 in top60 else "_O"
                        w_over_seam.append((bw1, bw2, (e1, b1, p2)))
                        w_over_fseam.append((bw1, bw2, (fid, e1, p2)))
                        c1 = cl_map.get(w1, "_O")
                        c2 = cl_map.get(w2, "_O")
                        cl_over_seam.append((c1, c2, (e1, b1, p2)))
                        cl_over_fseam.append((c1, c2, (fid, e1, p2)))
                for i in range(L - 2):
                    w1, w3 = ln[i], ln[i + 2]
                    if w1 != w3:
                        bw1 = w1 if w1 in top60 else "_O"
                        bw3 = w3 if w3 in top60 else "_O"
                        if bw1 != "_O" and bw3 != "_O":
                            skip1_off.append((bw1, bw3, fid))
                        if is_even and w1 in cl_map and w3 in cl_map:
                            cl_skip1.append((cl_map[w1], cl_map[w3], fid))

    ep_exc, _ = cmi_excess(ep_tri, n_shuf=25, seed=11)
    rf5 = rare_within_para_f5(folios, n_shuf=40, seed=12)
    w_res, w_p = cmi_excess(w_over_seam, n_shuf=n_shuf, seed=13)
    wf_res, wf_p = cmi_excess(w_over_fseam, n_shuf=n_shuf, seed=18)
    sk_res, sk_p = cmi_excess(skip1_off, n_shuf=n_shuf, seed=14)
    cl_res, cl_p = cmi_excess(cl_over_seam, n_shuf=n_shuf, seed=15)
    clf_res, clf_p = cmi_excess(cl_over_fseam, n_shuf=n_shuf, seed=19)
    cl_sk, cl_skp = cmi_excess(cl_skip1, n_shuf=n_shuf, seed=16)

    return {
        "name": name, "ttr": ttr, "hapax": hapax, "ep": ep_exc, "rf5": rf5,
        "w_res": w_res, "w_p": w_p, "wf_res": wf_res, "wf_p": wf_p,
        "sk_res": sk_res, "sk_p": sk_p,
        "cl_res": cl_res, "cl_p": cl_p, "clf_res": clf_res, "clf_p": clf_p,
        "cl_sk": cl_sk, "cl_skp": cl_skp,
    }


def main():
    print("=== M56: Seam-Guided Large Disjoint Homophonic Cipher (Naibbe / 15th-c.) vs Currier B ===")
    zl_f, shape = load_voynich_folios("zl")
    it_f, _ = load_voynich_folios("it")

    zl_counts = Counter(w for _, ps in zl_f for p in ps for ln in p for w in ln)
    seam_w = learn_seam_weights(zl_f)
    c17, naibbe, syl_s = load_latin_streams(30000)

    # IID null stream with exact same unigram distribution as folded17 Latin
    rng_iid = random.Random(333)
    iid_c17 = list(c17)
    rng_iid.shuffle(iid_c17)

    h1_f, n1 = SeamGuidedHomophonicCipher(zl_counts, seam_w, Counter(c17), seed=101).encode_shape(c17, shape)
    h2_f, n2 = SeamGuidedHomophonicCipher(zl_counts, seam_w, Counter(naibbe), seed=102).encode_shape(naibbe, shape)
    h3_f, n3 = SeamGuidedHomophonicCipher(zl_counts, seam_w, Counter(syl_s), seed=103).encode_shape(syl_s, shape)
    h4_f, n4 = SeamGuidedHomophonicCipher(zl_counts, seam_w, Counter(iid_c17), seed=104).encode_shape(iid_c17, shape)
    print(f"Round-trip 100% PASS (over 100% real B vocab): HOM1_CHAR17={n1}, HOM2_NAIBBE={n2}, HOM3_SYL={n3}, HOM4_IID={n4} lines")

    print("\n--- TABLE 1 & 2: Surface battery + Blind Homophonic Class Detectors (50x matched shuffle, mbit) ---")
    print(
        f"{'Dataset':<15} | {'TTR':>5} {'Hapax':>5} {'E->P':>5} {'rF5':>6} | "
        f"{'W|sm':>6} {'W|f,sm':>7} {'p':>5} | {'Skip1!=':>7} {'p':>5} | "
        f"{'SVD|sm':>7} {'SVD|f,s':>7} {'p':>5} | {'SVD_sk1':>7}"
    )
    for lbl, data in [
        ("HOM1_CHAR17", h1_f),
        ("HOM2_NAIBBE12", h2_f),
        ("HOM3_SYL60", h3_f),
        ("HOM4_IID_NULL", h4_f),
        ("CURRIER_B_ZL", zl_f),
        ("CURRIER_B_IT", it_f),
    ]:
        r = evaluate_homophonic(lbl, data, n_shuf=50)
        print(
            f"{r['name']:<15} | {r['ttr']:>5.3f} {r['hapax']:>4.1f}% {r['ep']:>+5.0f} {r['rf5']:>+5.2f}p | "
            f"{r['w_res']:>+6.1f} {r['wf_res']:>+7.1f} {r['wf_p']:>2}/50 | {r['sk_res']:>+7.1f} {r['sk_p']:>2}/50 | "
            f"{r['cl_res']:>+7.1f} {r['clf_res']:>+7.1f} {r['clf_p']:>2}/50 | {r['cl_sk']:>+7.1f}"
        )


if __name__ == "__main__":
    main()
