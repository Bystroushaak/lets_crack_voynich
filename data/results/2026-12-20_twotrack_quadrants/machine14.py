"""
Working Machine #14: Discrete 4-quadrant two-track wheel.

Tests a self-synchronizing discrete two-track cipher (4 fast quadrants from Ring 2
+ 2-state slow register frozen across the word body) across three pre-registered
gates:
  1. Exact round-trip reversibility (read(write(x)) == x) + concrete walkthroughs.
  2. Generative realism on planted Latin (clearing I579/I580/I585 capacity limits).
  3. Non-circular odd/even held-out inversion and I603 within-page shuffled-order
     control across planted Latin, ZL (B, A), and IT (B, A).
"""

import csv
import itertools
import math
import os
import pathlib
import random
import re
import sys
from collections import Counter, defaultdict

import numpy as np

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO_ROOT / "scripts"))

from box import sources

OUT_DIR = pathlib.Path(__file__).resolve().parent
SEED = 20261220
N_SHUF = 100

ALPHA_17 = list("abcdefgilmnoprstu")
FOLD_MAP = {
    "j": "i",
    "k": "c",
    "q": "c",
    "v": "u",
    "w": "u",
    "h": "c",
    "x": "s",
    "y": "i",
    "z": "s",
}

HEADS_17 = [
    "ok", "ot", "op",
    "l", "d", "k", "r", "t", "s",
    "qok", "qot", "qo", "qop",
    "-", "ch", "sh", "y",
]
HEAD_IDX = {h: i for i, h in enumerate(HEADS_17)}
HEAD_QUAD = {
    "ok": 0, "ot": 0, "op": 0,
    "l": 1, "d": 1, "k": 1, "r": 1, "t": 1, "s": 1,
    "qok": 2, "qot": 2, "qo": 2, "qop": 2,
    "-": 3, "ch": 3, "sh": 3, "y": 3,
}

ENDS_17 = [
    "ol", "al",
    "ey", "eey", "hy", "o", "ky",
    "edy", "dy", "eedy", "d",
    "aiin", "ar", "ain", "or", "s", "r",
]
END_IDX = {e: i for i, e in enumerate(ENDS_17)}
END_QUAD = {
    "ol": 0, "al": 0,
    "ey": 1, "eey": 1, "hy": 1, "o": 1, "ky": 1,
    "edy": 2, "dy": 2, "eedy": 2, "d": 2,
    "aiin": 3, "ar": 3, "ain": 3, "or": 3, "s": 3, "r": 3,
}

HEAD_RE = re.compile(
    r"^(qo(?:ckh|cth|cph|cfh|ch|sh|[ktpf])?|"
    r"[o]?(?:ckh|cth|cph|cfh|ch|sh|[ktpf])|sh|ch|[dlrsy])(.*)$"
)
END_RE = re.compile(
    r"(aiiiin|aiiin|aiin|ain|eedy|edy|eey|ey|dy|hy|ky|ty|ly|ry|"
    r"ol|or|al|ar|am|om|an|in|y|l|r|n|m|d|s|o|e)$"
)


def wtext(w):
    reads = w.readings()
    return "".join(reads[0]) if reads and reads[0] else ""


def parse_he(word):
    m = HEAD_RE.match(word)
    h = m.group(1) if m else "-"
    em = END_RE.search(word)
    e = em.group(1) if em else "-"
    return h, e


def update_m(m_cur, head):
    if head == "sh":
        return 1
    if HEAD_QUAD.get(head) in (0, 2):
        return 0
    return m_cur


def build_machine_tables():
    """
    Build exact bijections pi[(q, M)]: letter_index (0..16) -> head_index (0..16)
    and phi: letter_index (0..16) -> end_index (0..16).

    Latin frequency order (high -> low): e i a u t s r n o l c m d p b g f.
    HQ0 (ok, ot, op = indices 0,1,2) stays fixed across M=0 vs M=1;
    the remaining 14 slots rotate cleanly across the 4 quadrants by q, and M=1
    swaps the high-frequency HQ1/HQ3 block into HQ2 (qok, qot, qo, qop).
    """
    lat_freq = [ALPHA_17.index(c) for c in "eiautsnrolcmdpbgf"]

    # Map endings so high-frequency Latin letters distribute across all 4 ending quadrants.
    end_order = [
        "edy", "aiin", "ar", "ol", "dy", "ey", "ain", "al",
        "eey", "eedy", "hy", "or", "s", "o", "r", "d", "ky",
    ]
    phi = [0] * 17
    for rank, let_i in enumerate(lat_freq):
        phi[let_i] = END_IDX[end_order[rank]]
    inv_phi = [0] * 17
    for a, e in enumerate(phi):
        inv_phi[e] = a

    # Base ordering of the 14 non-HQ0 heads; HQ0 (indices 0,1,2) stays fixed to lat_freq[5,8,15] (s, o, g).
    fixed_letters = [lat_freq[5], lat_freq[8], lat_freq[15]]
    free_letters = [x for x in lat_freq if x not in fixed_letters]

    # Preferred non-HQ0 head lists for each quadrant q in M=0 (discrete cyclic shifts + quadrant preference).
    q_lists_m0 = {
        0: ["-", "ch", "l", "d", "sh", "k", "y", "r", "t", "s", "qok", "qot", "qo", "qop"],
        1: ["l", "d", "qok", "k", "r", "t", "ch", "qot", "sh", "s", "-", "y", "qo", "qop"],
        2: ["qok", "qot", "l", "ch", "d", "qo", "sh", "k", "r", "-", "y", "t", "s", "qop"],
        3: ["-", "ch", "sh", "y", "l", "d", "k", "r", "t", "s", "qok", "qot", "qo", "qop"],
    }

    # For M=1, swap the 4 qo-heads (HQ2) to the front of the free list so HQ1/HQ3 shift into HQ2.
    qo_heads = ["qok", "qot", "qo", "qop"]

    pi = {}
    inv_pi = {}
    for q in range(4):
        for m in (0, 1):
            lst = list(q_lists_m0[q])
            if m == 1:
                non_qo = [h for h in lst if h not in qo_heads]
                # Keep sh near the front too so sh->sh chains occur naturally.
                non_qo_no_sh = [h for h in non_qo if h != "sh"]
                lst = qo_heads + ["sh"] + non_qo_no_sh
            fwd = [0] * 17
            for pos, let_i in enumerate(fixed_letters):
                fwd[let_i] = pos
            for pos, let_i in enumerate(free_letters):
                fwd[let_i] = HEAD_IDX[lst[pos]]
            inv = [0] * 17
            for a, h in enumerate(fwd):
                inv[h] = a
            assert sorted(fwd) == list(range(17))
            assert sorted(inv) == list(range(17))
            pi[(q, m)] = fwd
            inv_pi[(q, m)] = inv
    return pi, inv_pi, phi, inv_phi


def fold_latin(text):
    out = []
    for ch in text.lower():
        if ch in ALPHA_17:
            out.append(ALPHA_17.index(ch))
        elif ch in FOLD_MAP:
            out.append(ALPHA_17.index(FOLD_MAP[ch]))
    return out


def write_line(letter_indices, pi, phi):
    """
    Encode an even-length sequence of 17-letter indices into (head, end) pairs.
    """
    assert len(letter_indices) % 2 == 0
    q, m = 0, 0
    words = []
    for pos in range(0, len(letter_indices), 2):
        a, b = letter_indices[pos], letter_indices[pos + 1]
        h_idx = pi[(q, m)][a]
        e_idx = phi[b]
        h_str = HEADS_17[h_idx]
        e_str = ENDS_17[e_idx]
        words.append((h_str, e_str))
        m = update_m(m, h_str)
        q = END_QUAD[e_str]
    return words


def read_line(words, inv_pi, inv_phi):
    """
    Decode (head, end) pairs back to exact 17-letter plaintext indices.
    """
    q, m = 0, 0
    out = []
    for h_str, e_str in words:
        h_idx = HEAD_IDX[h_str]
        e_idx = END_IDX[e_str]
        out.append(inv_pi[(q, m)][h_idx])
        out.append(inv_phi[e_idx])
        m = update_m(m, h_str)
        q = END_QUAD[e_str]
    return out


def format_word(h_str, e_str):
    return ("" if h_str == "-" else h_str) + e_str


def hungarian_min_cost(cost):
    """
    Exact O(n^3) Hungarian algorithm returning perm[row] = col minimizing sum cost[r, perm[r]].
    """
    n = len(cost)
    u = [0.0] * (n + 1)
    v = [0.0] * (n + 1)
    p = [0] * (n + 1)
    way = [0] * (n + 1)
    for i in range(1, n + 1):
        p[0] = i
        j0 = 0
        minv = [float("inf")] * (n + 1)
        used = [False] * (n + 1)
        while True:
            used[j0] = True
            i0 = p[j0]
            delta = float("inf")
            j1 = 0
            row_i0 = cost[i0 - 1]
            for j in range(1, n + 1):
                if not used[j]:
                    cur = row_i0[j - 1] - u[i0] - v[j]
                    if cur < minv[j]:
                        minv[j] = cur
                        way[j] = j0
                    if minv[j] < delta:
                        delta = minv[j]
                        j1 = j
            for j in range(n + 1):
                if used[j]:
                    u[p[j]] += delta
                    v[j] -= delta
                else:
                    minv[j] -= delta
            j0 = j1
            if p[j0] == 0:
                break
        while True:
            j1 = way[j0]
            p[j0] = p[j1]
            j0 = j1
            if j0 == 0:
                break
    perm = [0] * n
    for j in range(1, n + 1):
        perm[p[j] - 1] = j - 1
    return perm


def verify_hungarian():
    rng = random.Random(12345)
    for _ in range(10):
        n = 6
        c = [[rng.random() for _ in range(n)] for _ in range(n)]
        perm = hungarian_min_cost(c)
        got = sum(c[i][perm[i]] for i in range(n))
        best = min(sum(c[i][p[i]] for i in range(n)) for p in itertools.permutations(range(n)))
        assert abs(got - best) < 1e-12


def mi_bits_int(xs, ys, n_x=17, n_y=17):
    M = np.zeros((n_x, n_y), dtype=float)
    for x, y in zip(xs, ys):
        M[x, y] += 1.0
    tot = M.sum()
    if tot == 0:
        return 0.0
    P = M / tot
    px = P.sum(axis=1, keepdims=True)
    py = P.sum(axis=0, keepdims=True)
    mask = P > 0
    return float(np.sum(P[mask] * np.log2(P[mask] / (px * py)[mask])))


def cond_mi_e_given_h(states, heads, ends, n_s, n_h=17, n_e=17):
    """
    Compute I(E; S | H) = sum_h P(h) * I(E; S | H = h) in bits.
    """
    counts = np.zeros((n_h, n_s, n_e), dtype=float)
    for s, h, e in zip(states, heads, ends):
        counts[h, s, e] += 1.0
    tot = counts.sum()
    if tot == 0:
        return 0.0
    cmi = 0.0
    for h in range(n_h):
        sub = counts[h]
        nh = sub.sum()
        if nh < 2:
            continue
        P = sub / nh
        ps = P.sum(axis=1, keepdims=True)
        pe = P.sum(axis=0, keepdims=True)
        mask = P > 0
        mi_h = float(np.sum(P[mask] * np.log2(P[mask] / (ps * pe)[mask])))
        cmi += (nh / tot) * mi_h
    return cmi


def extract_state_tokens(pages_lines, mode):
    """
    Given pages_lines = list of (page_name, list of lines of (h_idx, e_idx)),
    return list of (page_idx, state_id, h_idx, e_idx) for interior words i >= 1.
    """
    out = []
    for p_idx, (_, lines) in enumerate(pages_lines):
        for ln in lines:
            q, m = 0, 0
            for i, (h_idx, e_idx) in enumerate(ln):
                if i >= 1:
                    if mode == "M":
                        s = m
                    elif mode == "q":
                        s = q
                    else:
                        s = q * 2 + m
                    out.append((p_idx, s, h_idx, e_idx))
                h_str = HEADS_17[h_idx]
                e_str = ENDS_17[e_idx]
                m = update_m(m, h_str)
                q = END_QUAD[e_str]
    return out


def learn_alignment(train_tokens, n_s):
    """
    Learn optimal inverse bijection inv_map[s][h] -> canonical_h by aligning P(E | H, s)
    to the reference state s=0 using L1 distance + exact Hungarian assignment.
    """
    counts = np.zeros((n_s, 17, 17), dtype=float)
    for _, s, h, e in train_tokens:
        counts[s, h, e] += 1.0
    # Smooth slightly with Laplace alpha=0.5 so sparse slots never divide by zero.
    probs = (counts + 0.5) / (counts.sum(axis=2, keepdims=True) + 8.5)
    ref = probs[0]
    inv_map = {0: list(range(17))}
    for s in range(1, n_s):
        cost = [[0.0] * 17 for _ in range(17)]
        for h in range(17):
            # Weight by frequency confidence slightly? No: pure L1 between distributions!
            for ref_h in range(17):
                cost[h][ref_h] = float(np.abs(probs[s, h] - ref[ref_h]).sum())
        inv_map[s] = hungarian_min_cost(cost)
    return inv_map


def shuffle_pages_within_page(pages_lines, rng):
    """
    Shuffle word order independently within each page, preserving exact line lengths
    and exact page word multiset (I603 control).
    """
    out = []
    for name, lines in pages_lines:
        flat = [tok for ln in lines for tok in ln]
        rng.shuffle(flat)
        new_lines = []
        pos = 0
        for ln in lines:
            k = len(ln)
            new_lines.append(flat[pos : pos + k])
            pos += k
        out.append((name, new_lines))
    return out


def run_gate3_dataset(label, pages_lines, mode, rng):
    n_s = 2 if mode == "M" else (4 if mode == "q" else 8)
    # Two-fold odd/even folio split (train on odd -> test on even, and train on even -> test on odd)
    odd_pages = [p for i, p in enumerate(pages_lines) if i % 2 == 1]
    even_pages = [p for i, p in enumerate(pages_lines) if i % 2 == 0]

    def eval_split(tr_pages, te_pages):
        tr_toks = extract_state_tokens(tr_pages, mode)
        te_toks = extract_state_tokens(te_pages, mode)
        inv_map = learn_alignment(tr_toks, n_s)

        raw_h = [h for _, _, h, _ in te_toks]
        raw_e = [e for _, _, _, e in te_toks]
        real_s = [s for _, s, _, _ in te_toks]
        unwound_h = [inv_map[s][h] for _, s, h, _ in te_toks]

        i_raw = mi_bits_int(raw_h, raw_e)
        i_real = mi_bits_int(unwound_h, raw_e)
        cmi_real = cond_mi_e_given_h(real_s, raw_h, raw_e, n_s)

        shuf_is = []
        shuf_cmis = []
        for _ in range(N_SHUF):
            sp = shuffle_pages_within_page(te_pages, rng)
            st = extract_state_tokens(sp, mode)
            sh_s = [s for _, s, _, _ in st]
            sh_h = [h for _, _, h, _ in st]
            sh_e = [e for _, _, _, e in st]
            sh_unw = [inv_map[s][h] for _, s, h, _ in st]
            shuf_is.append(mi_bits_int(sh_unw, sh_e))
            shuf_cmis.append(cond_mi_e_given_h(sh_s, sh_h, sh_e, n_s))
        beat_i = sum(1 for v in shuf_is if i_real > v)
        beat_cmi = sum(1 for v in shuf_cmis if cmi_real > v)
        return {
            "n_test": len(te_toks),
            "i_raw": i_raw,
            "i_real": i_real,
            "i_shuf": float(np.mean(shuf_is)),
            "beat_i": beat_i,
            "cmi_real": cmi_real,
            "cmi_shuf": float(np.mean(shuf_cmis)),
            "beat_cmi": beat_cmi,
        }

    r1 = eval_split(odd_pages, even_pages)
    r2 = eval_split(even_pages, odd_pages)
    return {
        "dataset": label,
        "mode": mode,
        "n_test": r1["n_test"] + r2["n_test"],
        "i_raw": 0.5 * (r1["i_raw"] + r2["i_raw"]),
        "i_real": 0.5 * (r1["i_real"] + r2["i_real"]),
        "i_shuf": 0.5 * (r1["i_shuf"] + r2["i_shuf"]),
        "delta_vs_raw": 0.5 * ((r1["i_real"] - r1["i_raw"]) + (r2["i_real"] - r2["i_raw"])),
        "delta_vs_shuf": 0.5 * ((r1["i_real"] - r1["i_shuf"]) + (r2["i_real"] - r2["i_shuf"])),
        "beat_i_odd2even": r1["beat_i"],
        "beat_i_even2odd": r2["beat_i"],
        "cmi_real": 0.5 * (r1["cmi_real"] + r2["cmi_real"]),
        "cmi_shuf": 0.5 * (r1["cmi_shuf"] + r2["cmi_shuf"]),
        "beat_cmi_odd2even": r1["beat_cmi"],
        "beat_cmi_even2odd": r2["beat_cmi"],
    }


def load_voynich_pages(reading, lang):
    out = []
    for pg in sources.pages(reading):
        if pg.language != lang:
            continue
        lines = []
        for ln in pg.lines():
            toks = []
            for w in ln:
                t = wtext(w)
                if not t:
                    continue
                h, e = parse_he(t)
                if h in HEAD_IDX and e in END_IDX:
                    toks.append((HEAD_IDX[h], END_IDX[e]))
            if len(toks) >= 2:
                lines.append(toks)
        if lines:
            out.append((pg.name, lines))
    return out


def generate_planted_latin_pages(pi, phi, n_pages=48, lines_per_page=32, words_per_line=9):
    caesar = (REPO_ROOT / "data" / "latin_caesar.txt").read_text(errors="ignore")
    letters = fold_latin(caesar)
    need = n_pages * lines_per_page * words_per_line * 2
    assert len(letters) >= need, f"Need {need} letters, have {len(letters)}"
    pages_idx = []
    pages_words = []
    pos = 0
    for p in range(n_pages):
        pl_idx = []
        pl_w = []
        for _ in range(lines_per_page):
            chunk = letters[pos : pos + words_per_line * 2]
            pos += words_per_line * 2
            words = write_line(chunk, pi, phi)
            recovered = read_line(words, *inv_tables_global)
            assert recovered == chunk, "Round-trip failure!"
            pl_idx.append([(HEAD_IDX[h], END_IDX[e]) for h, e in words])
            pl_w.append(words)
        pages_idx.append((f"lat_{p:02d}", pl_idx))
        pages_words.append((f"lat_{p:02d}", pl_w))
    return pages_idx, pages_words


def measure_generative_realism(pages_words):
    """
    Gate 2 metrics on planted Latin ciphertext generated by Machine #14.
    """
    # 1. sh -> qo by word length + HQ0 invariance
    by_len = defaultdict(lambda: [0, 0, 0, 0])
    hq0_sh = hq0_ch = n_sh = n_ch = 0
    cross_h = []
    cross_e = []
    # 2. Rare-word (3..10x) same-page burstiness raw vs within-page (H, E) recombined
    page_words = []
    head_runs_4 = 0
    head_runs_5 = 0
    for _, lines in pages_words:
        pw = []
        for ln in lines:
            run = 1
            for i, (h, e) in enumerate(ln):
                w = format_word(h, e)
                pw.append((h, e, w))
                if i > 0:
                    if HEAD_QUAD[h] == HEAD_QUAD[ln[i - 1][0]]:
                        run += 1
                    else:
                        if run >= 4:
                            head_runs_4 += 1
                        if run >= 5:
                            head_runs_5 += 1
                        run = 1
                if 1 <= i < len(ln) - 1:
                    nxt_h = ln[i + 1][0]
                    is_q = 1 if HEAD_QUAD[nxt_h] == 2 else 0
                    is_hq0 = 1 if HEAD_QUAD[nxt_h] == 0 else 0
                    L = min(max(len(w), 4), 6)
                    if h == "sh":
                        by_len[L][0] += 1
                        by_len[L][1] += is_q
                        n_sh += 1
                        hq0_sh += is_hq0
                    elif h == "ch":
                        by_len[L][2] += 1
                        by_len[L][3] += is_q
                        n_ch += 1
                        hq0_ch += is_hq0
                if i < len(ln) - 1:
                    cross_e.append(END_IDX[e])
                    cross_h.append(HEAD_IDX[ln[i + 1][0]])
            if run >= 4:
                head_runs_4 += 1
            if run >= 5:
                head_runs_5 += 1
        page_words.append(pw)

    # Cross-space MI and top-3 singular value energy
    M = np.zeros((17, 17), dtype=float)
    for e, h in zip(cross_e, cross_h):
        M[e, h] += 1.0
    P = M / M.sum()
    px = P.sum(axis=1, keepdims=True)
    py = P.sum(axis=0, keepdims=True)
    S = (P - px * py) / np.sqrt(np.maximum(px * py, 1e-12))
    sv = np.linalg.svd(S, compute_uv=False)
    top3_pct = 100.0 * float((sv[:3] ** 2).sum() / (sv ** 2).sum())
    cross_mi = mi_bits_int(cross_e, cross_h)

    # Burstiness of rare words (freq 3..10) raw vs within-page (H, E) recombined
    def burstiness(pws):
        tot_c = Counter(w for pw in pws for w in pw)
        rare = {w for w, c in tot_c.items() if 3 <= c <= 10}
        same_obs = 0.0
        same_exp = 0.0
        total_n = sum(len(pw) for pw in pws)
        for w in rare:
            c = tot_c[w]
            # Observed same-page pairs
            for pw in pws:
                k = pw.count(w)
                if k >= 2:
                    same_obs += k * (k - 1) / 2.0
            # Expected under random placement across pages
            p_same = sum(len(pw) * (len(pw) - 1) for pw in pws) / (total_n * (total_n - 1))
            same_exp += (c * (c - 1) / 2.0) * p_same
        return same_obs / same_exp if same_exp > 0 else 0.0

    raw_pws = [[w for _, _, w in pw] for pw in page_words]
    rng = random.Random(SEED + 7)
    recomb_pws = []
    for pw in page_words:
        hs = [h for h, _, _ in pw]
        es = [e for _, e, _ in pw]
        rng.shuffle(es)
        recomb_pws.append([format_word(h, e) for h, e in zip(hs, es)])

    b_raw = burstiness(raw_pws)
    b_rec = burstiness(recomb_pws)

    rows = []
    for L in (4, 5, 6):
        sn, sq, cn, cq = by_len[L]
        ps = 100.0 * sq / sn if sn else 0.0
        pc = 100.0 * cq / cn if cn else 0.0
        lbl = f"len<={L}" if L == 4 else (f"len={L}" if L == 5 else "len>=6")
        rows.append((f"sh_to_qo_{lbl}", f"{ps - pc:+.1f} pp (sh={ps:.1f}% vs ch={pc:.1f}%)"))
    rows.append(("hq0_delta_sh_vs_ch", f"{100.0 * hq0_sh / n_sh - 100.0 * hq0_ch / n_ch:+.2f} pp"))
    rows.append(("cross_space_mi", f"{cross_mi:.3f} bits (top-3 SVD={top3_pct:.1f}%)"))
    rows.append(("rare_burstiness_raw", f"{b_raw:.2f}x (within-page recombined={b_rec:.2f}x)"))
    rows.append(("same_quadrant_runs", f"len>=4: {head_runs_4}, len>=5: {head_runs_5}"))
    return rows


def write_walkthrough(inv_pi, inv_phi):
    zl = {pg.name: pg for pg in sources.pages("zl")}
    targets = [
        ("f58v", 18),
        ("f58v", 23),
        ("f58v", 25),
        ("f58v", 28),
        ("f75r", 38),
    ]
    lines_out = ["# Concrete State Walkthroughs (Working Machine #14)\n"]
    for folio, lnum in targets:
        pg = zl[folio]
        ln = list(pg.lines())[lnum - 1]
        ws = [wtext(w) for w in ln if wtext(w)]
        lines_out.append(f"\n## {folio}.{lnum}: {' '.join(ws)}")
        q, m = 0, 0
        covered = 0
        for i, w in enumerate(ws):
            h, e = parse_he(w)
            in_tab = (h in HEAD_IDX and e in END_IDX)
            if in_tab:
                covered += 1
                a = ALPHA_17[inv_pi[(q, m)][HEAD_IDX[h]]]
                b = ALPHA_17[inv_phi[END_IDX[e]]]
                dec = f"{a}{b}"
            else:
                dec = "??"
            m_next = update_m(m, h) if h in HEAD_IDX else m
            q_next = END_QUAD.get(e, q)
            lines_out.append(
                f"  [{i:2d}] state=(q={q}, M={m}) | {w:12s} -> H={h:4s}(Q{HEAD_QUAD.get(h,'?')}) "
                f"E={e:4s}(Q{END_QUAD.get(e,'?')}) | next=(q={q_next}, M={m_next}) | demo_pair={dec}"
            )
            q, m = q_next, m_next
        lines_out.append(f"  -> top-17 (H, E) coverage on this line: {covered}/{len(ws)}")
    out_path = OUT_DIR / "walkthrough.txt"
    out_path.write_text("\n".join(lines_out) + "\n")
    return "\n".join(lines_out)


def main():
    global inv_tables_global
    verify_hungarian()
    pi, inv_pi, phi, inv_phi = build_machine_tables()
    inv_tables_global = (inv_pi, inv_phi)

    # Gate 1: Full Caesar round-trip + concrete walkthroughs
    caesar = (REPO_ROOT / "data" / "latin_caesar.txt").read_text(errors="ignore")
    all_letters = fold_latin(caesar)
    if len(all_letters) % 2 == 1:
        all_letters = all_letters[:-1]
    enc = write_line(all_letters, pi, phi)
    dec = read_line(enc, inv_pi, inv_phi)
    assert dec == all_letters, "Full Caesar round-trip failed!"
    print(f"GATE 1 PASS: 100% exact round-trip on {len(all_letters)} folded Caesar letters ({len(enc)} words).")

    wt_text = write_walkthrough(inv_pi, inv_phi)
    print(wt_text)

    # Gate 2: Planted Latin generative realism
    lat_pages_idx, lat_pages_words = generate_planted_latin_pages(pi, phi)
    gen_rows = measure_generative_realism(lat_pages_words)
    print("\n=== GATE 2: GENERATIVE REALISM ON PLANTED LATIN (Machine #14) ===")
    with (OUT_DIR / "generative.tsv").open("w", newline="") as f:
        w = csv.writer(f, delimiter="\t")
        w.writerow(["metric", "value"])
        for k, v in gen_rows:
            w.writerow([k, v])
            print(f"  {k:22s}: {v}")

    # Gate 3: Non-circular odd/even held-out inversion + I603 shuffled control
    datasets = [
        ("Planted_Latin_M14", lat_pages_idx),
        ("Voynich_B_ZL", load_voynich_pages("zl", "B")),
        ("Voynich_B_IT", load_voynich_pages("it", "B")),
        ("Voynich_A_ZL", load_voynich_pages("zl", "A")),
        ("Voynich_A_IT", load_voynich_pages("it", "A")),
    ]
    rng = random.Random(SEED)
    print("\n=== GATE 3: NON-CIRCULAR HELD-OUT INVERSION & I603 SHUFFLE CONTROL ===")
    hdr = (
        f"{'Dataset':18s} | {'Mode':4s} | {'N':5s} | {'I_raw':6s} | {'I_real':6s} | "
        f"{'I_shuf':6s} | {'dRaw':>7s} | {'dShuf':>7s} | {'beatI':7s} | "
        f"{'CMI_r':6s} | {'CMI_s':6s} | {'beatCMI':7s}"
    )
    print(hdr)
    print("-" * len(hdr))
    g3_rows = []
    for label, p_lines in datasets:
        for mode in ("M", "q", "qM"):
            res = run_gate3_dataset(label, p_lines, mode, rng)
            g3_rows.append(res)
            print(
                f"{res['dataset']:18s} | {res['mode']:4s} | {res['n_test']:5d} | "
                f"{res['i_raw']:.4f} | {res['i_real']:.4f} | {res['i_shuf']:.4f} | "
                f"{res['delta_vs_raw']:+.4f} | {res['delta_vs_shuf']:+.4f} | "
                f"{res['beat_i_odd2even']:2d}/{res['beat_i_even2odd']:2d}   | "
                f"{res['cmi_real']:.4f} | {res['cmi_shuf']:.4f} | "
                f"{res['beat_cmi_odd2even']:2d}/{res['beat_cmi_even2odd']:2d}"
            )
    with (OUT_DIR / "gate3.tsv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(g3_rows[0].keys()), delimiter="\t")
        w.writeheader()
        w.writerows(g3_rows)


if __name__ == "__main__":
    main()
