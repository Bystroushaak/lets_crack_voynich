#!/usr/bin/env python3
"""
M57: Full structural audit of Currier A vs Currier B on ZL and IT.

Measures whether Currier A shares the exact same non-linguistic compositional
and codicological fingerprints found in Currier B across M26-M55, or exhibits
a different generative/linguistic mechanism:
  1. Shape & openness (TTR1k, Hapax%, mean_len, h2, slot_cut rigidity, I(M;E))
  2. Natural-language invariant F5_dist_rare (>top15, A!=B, within-paragraph) on [COL]
     calibrated with a 100% reversible M57CurrierABWheel Latin plant on exact A geometry
  3. Cross-word seam E->P, forward E->M|(f, P2!=''), E->E|(f,P2,M2), SH/CH->q-
  4. Rare-body (>top10) lag+1/+2/+3 echo window + AA vs ABA + ParaJump + FIRST_LINE separation
  5. Physical codex drift (M54): Global r(1,2,4), within-(I,H) r(1,2),
     SAME_LEAF vs FACING, and SAME_BIFOLIO_FAR vs DIFF_BIFOLIO using exact $Q/$B tags.
"""

from __future__ import annotations

import math
import os
from pathlib import Path
import random
import re
import sys
from collections import Counter, defaultdict

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "2026-12-24_astrolab_lab"))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
import harness

harness.attach_voynich_box()
from box import sources
from box.sources import slot_cut

REPO = Path(__file__).resolve().parents[3]
ZL_PATH = REPO / "data" / "ZL3b-n.txt"
LATIN_CORPUS = REPO / "data" / "corpora" / "latin_circa_instans.txt"


# ---------------------------------------------------------------------------
# 1. Helper: PME split & [COL] collapse
# ---------------------------------------------------------------------------

def pme_split(w: str) -> tuple[str, str, str]:
    """Split word into (P, M, E) using canonical box.sources.slot_cut."""
    res = slot_cut.cut(w)
    if res is None:
        return ("", w, "")
    # res = (P, s1, s2, s3, s4, s5, s6, s7, s8, s9)
    # P = res[0]; M = res[1..5] (gallows/bench/e/a); E = res[6..9] (ii/d/n/y/r/l/m)
    p = "" if res[0] == "-" else res[0]
    m = "".join("" if x == "-" else x for x in res[1:6])
    e = "".join("" if x == "-" else x for x in res[6:])
    return (p, m, e)


def col_collapse(m: str, e: str) -> tuple[str, str]:
    """Canonical [COL] collapse (merges e-runs, i-runs, k/t/p/f gallows, o/a)."""
    mc = re.sub(r"e+", "e", m)
    mc = re.sub(r"i+", "i", mc)
    mc = re.sub(r"[ktpf]", "G", mc)
    ec = re.sub(r"i+", "i", e)
    ec = re.sub(r"e+", "e", ec)
    return (mc, ec)


# ---------------------------------------------------------------------------
# 2. 100% Reversible Calibration Machine: M57CurrierABWheel
# ---------------------------------------------------------------------------

class M57CurrierABWheel:
    """
    Reversible whole-word encoder mapping Latin words onto real Currier A
    [P+M+E] vocabulary by frequency rank (strict bijection, 100% RT).
    Used to calibrate F5_dist_rare (>top15) on the exact paragraph geometry
    of Currier A.
    """

    def __init__(self, target_vocab: list[str], source_vocab: list[str]):
        # Build strict bijection on top K words; extend with synthetic unique tags if needed
        self.enc_map: dict[str, str] = {}
        self.dec_map: dict[str, str] = {}
        used = set()
        t_idx = 0
        for sw in source_vocab:
            while t_idx < len(target_vocab) and target_vocab[t_idx] in used:
                t_idx += 1
            if t_idx < len(target_vocab):
                tw = target_vocab[t_idx]
                t_idx += 1
            else:
                tw = f"z{len(self.enc_map)}y"
            self.enc_map[sw] = tw
            self.dec_map[tw] = sw
            used.add(tw)

    def write(self, words: list[str]) -> list[str]:
        return [self.enc_map[w] for w in words]

    def read(self, words: list[str]) -> list[str]:
        return [self.dec_map[w] for w in words]


def load_latin_words(n_needed: int) -> list[str]:
    """Load medieval Latin words from box.sources.corpora."""
    from box.sources import corpora
    ws = []
    for txt in corpora.words("latin"):
        for w in txt:
            if w.isalpha():
                ws.append(w.lower())
                if len(ws) >= n_needed:
                    return ws
    return ws


# ---------------------------------------------------------------------------
# 3. Load codicological metadata + structured paragraphs for A and B
# ---------------------------------------------------------------------------

def load_codex_meta(lang: str) -> dict[str, dict]:
    meta = {}
    with open(ZL_PATH) as f:
        for line in f:
            m = re.match(r"^<([^>.]+)>\s+<!([^>]+)>", line)
            if not m:
                continue
            fol, tags = m.group(1), m.group(2)
            td = dict(re.findall(r"\$([A-Z])=([A-Za-z0-9-]+)", tags))
            if td.get("L") != lang:
                continue
            lm = re.match(r"^(f\d+|fRos)", fol)
            leaf = lm.group(1) if lm else fol
            side = "r" if "r" in fol[1:] else ("v" if "v" in fol[1:] else "?")
            meta[fol] = {
                "folio": fol,
                "Q": td.get("Q", "?"),
                "B": td.get("B", "?"),
                "I": td.get("I", "?"),
                "H": td.get("H", "?"),
                "leaf": leaf,
                "side": side,
            }
    return meta


def load_lang_data(source_name: str, lang: str, codex_meta: dict[str, dict]):
    """
    Returns:
      pages_meta: list[dict]
      pages_words: list[list[str]]
      paras: list[dict] with keys 'folio', 'lines' (list[list[str]])
    """
    ps = [p for p in sources.pages(source_name) if p.language == lang]
    pages_meta = []
    pages_words = []
    paras = []
    for p in ps:
        if p.name not in codex_meta:
            continue
        p_ws = [w.written for w in p.words() if w.written and w.written.isalpha()]
        if len(p_ws) < 20:
            continue
        pages_meta.append(codex_meta[p.name])
        pages_words.append(p_ws)
        for par in p.paragraphs:
            plines = []
            for ln in par:
                lws = [w.written for w in ln if w.written and w.written.isalpha()]
                if lws:
                    plines.append(lws)
            if plines:
                paras.append({"folio": p.name, "lines": plines})
    return pages_meta, pages_words, paras


# ---------------------------------------------------------------------------
# 4. Statistical metrics
# ---------------------------------------------------------------------------

def cond_mi_bits(triples: list[tuple]) -> float:
    """Conditional MI I(X; Y | Z) in millibits."""
    n = len(triples)
    if n == 0:
        return 0.0
    c_xyz = Counter(triples)
    c_xz = Counter((x, z) for x, _, z in triples)
    c_yz = Counter((y, z) for _, y, z in triples)
    c_z = Counter(z for _, _, z in triples)
    mi = 0.0
    for (x, y, z), c in c_xyz.items():
        mi += (c / n) * math.log2((c * c_z[z]) / (c_xz[(x, z)] * c_yz[(y, z)]))
    return mi * 1000.0


def mi_bits(pairs: list[tuple]) -> float:
    n = len(pairs)
    if n == 0:
        return 0.0
    c_xy = Counter(pairs)
    c_x = Counter(x for x, _ in pairs)
    c_y = Counter(y for _, y in pairs)
    mi = 0.0
    for (x, y), c in c_xy.items():
        mi += (c / n) * math.log2((c * n) / (c_x[x] * c_y[y]))
    return mi * 1000.0


def char_h2(words: list[str]) -> float:
    """2nd-order character conditional entropy H(c_t | c_{t-2}, c_{t-1}) in bits."""
    s = " ".join(words)
    c3 = Counter(s[i : i + 3] for i in range(len(s) - 2))
    c2 = Counter(s[i : i + 2] for i in range(len(s) - 2))
    n = sum(c3.values())
    if n == 0:
        return 0.0
    h = 0.0
    for tri, c in c3.items():
        h -= (c / n) * math.log2(c / c2[tri[:2]])
    return h


def page_knob_vector(words: list[str]) -> list[float]:
    n = max(1, len(words))
    ee = sum(1 for w in words if "ee" in w) / n
    q = sum(1 for w in words if w.startswith("q")) / n
    aiin = sum(1 for w in words if w.endswith("aiin") or w.endswith("ain")) / n
    edy = sum(1 for w in words if w.endswith("edy")) / n
    nk = sum(w.count("k") for w in words)
    nt = sum(w.count("t") for w in words)
    k_kt = nk / max(1, nk + nt)
    o_st = sum(1 for w in words if w.startswith("o")) / n
    nsh = sum(w.count("sh") for w in words)
    nch = sum(w.count("ch") for w in words)
    sh_ch = nsh / max(1, nsh + nch)
    mlen = sum(len(w) for w in words) / n
    y_end = sum(1 for w in words if w.endswith("y")) / n
    ol_st = sum(1 for w in words if w.startswith("ol") or w.endswith("ol")) / n
    return [ee, q, aiin, edy, k_kt, o_st, sh_ch, mlen, y_end, ol_st]


def zscore_matrix(vecs: list[list[float]]) -> list[list[float]]:
    n = len(vecs)
    d = len(vecs[0])
    out = [[0.0] * d for _ in range(n)]
    for j in range(d):
        col = [vecs[i][j] for i in range(n)]
        mu = sum(col) / n
        sd = math.sqrt(sum((x - mu) ** 2 for x in col) / max(1, n))
        for i in range(n):
            out[i][j] = (col[i] - mu) / sd if sd > 1e-12 else 0.0
    return out


def cosine_vec(a: list[float], b: list[float]) -> float:
    dot = sum(x * y for x, y in zip(a, b))
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(y * y for y in b))
    return dot / (na * nb) if na and nb else 0.0


def lag_autocorr(zvecs: list[list[float]], lag: int) -> float:
    n = len(zvecs)
    if n <= lag + 2:
        return 0.0
    d = len(zvecs[0])
    rs = []
    for j in range(d):
        xs = [zvecs[i][j] for i in range(n - lag)]
        ys = [zvecs[i + lag][j] for i in range(n - lag)]
        mx = sum(xs) / len(xs)
        my = sum(ys) / len(ys)
        num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
        den = math.sqrt(sum((x - mx) ** 2 for x in xs) * sum((y - my) ** 2 for y in ys))
        if den > 1e-12:
            rs.append(num / den)
    return sum(rs) / len(rs) if rs else 0.0


# ---------------------------------------------------------------------------
# 5. Full audit runner
# ---------------------------------------------------------------------------

def audit_corpus(
    label: str,
    pages_meta: list[dict],
    pages_words: list[list[str]],
    paras: list[dict],
    n_perm: int = 80,
) -> dict:
    all_words = [w for ws in pages_words for w in ws]
    n_tok = len(all_words)
    wc = Counter(all_words)
    hapax_pct = 100.0 * sum(1 for c in wc.values() if c == 1) / max(1, len(wc))
    ttr_chunks = [len(set(all_words[i : i + 1000])) / 1000.0 for i in range(0, n_tok - 999, 1000)]
    ttr1k = sum(ttr_chunks) / max(1, len(ttr_chunks))
    mlen = sum(len(w) for w in all_words) / max(1, n_tok)
    h2 = char_h2(all_words)
    rig = sum(1 for w in all_words if slot_cut.cut(w) is not None) / max(1, n_tok)

    # Precompute PME & COL
    pme_cache = {w: pme_split(w) for w in wc}
    col_cache = {w: col_collapse(pme_cache[w][1], pme_cache[w][2]) for w in wc}

    # I(M; E)
    ime = mi_bits([(pme_cache[w][1], pme_cache[w][2]) for w in all_words]) / 1000.0

    # Cross-word seam metrics (within-line adjacent pairs)
    ep_triples, em_nonbare, me_rev, ee_triples = [], [], [], []
    sh_q, non_sh_q = [0, 0], [0, 0]
    aa_cnt, aba_cnt, pair_cnt, tri_cnt = 0, 0, 0, 0
    for par in paras:
        f = par["folio"]
        for ln in par["lines"]:
            for i in range(len(ln) - 1):
                w1, w2 = ln[i], ln[i + 1]
                p1, m1, e1 = pme_cache[w1]
                p2, m2, e2 = pme_cache[w2]
                ep_triples.append((e1, p2, f))
                if p2 != "":
                    em_nonbare.append((e1, m2, (f, p2)))
                    me_rev.append((m1, e2, (f, p2)))
                ee_triples.append((e1, e2, (f, p2, m2)))
                if "sh" in w1 or "ch" in w1:
                    sh_q[1] += 1
                    if w2.startswith("q"):
                        sh_q[0] += 1
                else:
                    non_sh_q[1] += 1
                    if w2.startswith("q"):
                        non_sh_q[0] += 1
                pair_cnt += 1
                if w1 == w2:
                    aa_cnt += 1
            for i in range(len(ln) - 2):
                tri_cnt += 1
                if ln[i] == ln[i + 2] and ln[i] != ln[i + 1]:
                    aba_cnt += 1

    # Permutation baseline for E->M|(f, P2!='') (shuffle w2 within (f, P2))
    rng = random.Random(5701)
    obs_ep = cond_mi_bits(ep_triples)
    obs_em = cond_mi_bits(em_nonbare)
    obs_me_rev = cond_mi_bits(me_rev)
    obs_ee = cond_mi_bits(ee_triples)
    # Quick 25x null for E->M|(f, P2!='')
    null_em = []
    by_fp = defaultdict(list)
    for e1, m2, key in em_nonbare:
        by_fp[key].append((e1, m2))
    for _ in range(25):
        shuf_t = []
        for key, pairs in by_fp.items():
            e1s = [x[0] for x in pairs]
            m2s = [x[1] for x in pairs]
            rng.shuffle(m2s)
            for a, b in zip(e1s, m2s):
                shuf_t.append((a, b, key))
        null_em.append(cond_mi_bits(shuf_t))
    excess_em = obs_em - sum(null_em) / len(null_em)
    p_em = sum(1 for v in null_em if v >= obs_em)

    # F5_dist_rare (>top15, A!=B, within-paragraph) on [COL] + lag+1/+2/+3 rare (>top10) echo
    col_counts = Counter(col_cache[w] for w in all_words)
    top15 = set(k for k, _ in col_counts.most_common(15))
    top10 = set(k for k, _ in col_counts.most_common(10))

    def measure_f5_and_lags(para_list):
        f5_hits, f5_tot = 0, 0
        glob_pairs = Counter()
        lags = {1: [0, 0], 2: [0, 0], 3: [0, 0]}
        for lines in para_list:
            # F5_dist_rare within paragraph (adjacent within line)
            pair_c = Counter()
            for ln in lines:
                for i in range(len(ln) - 1):
                    a, b = ln[i], ln[i + 1]
                    if a != b:
                        glob_pairs[(a, b)] += 1
                        if a not in top15 and b not in top15:
                            pair_c[(a, b)] += 1
            for c in pair_c.values():
                f5_tot += c
                if c >= 2:
                    f5_hits += c
            # lag 1..3 rare (>top10) match within line
            for ln in lines:
                L = len(ln)
                for d in (1, 2, 3):
                    for i in range(L - d):
                        a, b = ln[i], ln[i + d]
                        if a not in top10 and b not in top10:
                            lags[d][1] += 1
                            if a == b:
                                lags[d][0] += 1
        f5_rate = 100.0 * f5_hits / max(1, f5_tot)
        g_tot = sum(glob_pairs.values())
        g_tok = 100.0 * sum(c for c in glob_pairs.values() if c >= 2) / max(1, g_tot)
        g_typ = 100.0 * sum(1 for c in glob_pairs.values() if c >= 2) / max(1, len(glob_pairs))
        lag_rates = {d: 100.0 * lags[d][0] / max(1, lags[d][1]) for d in (1, 2, 3)}
        return f5_rate, g_tok, g_typ, lag_rates

    col_paras = [[[col_cache[w] for w in ln] for ln in par["lines"]] for par in paras]
    obs_f5, obs_gtok, obs_gtyp, obs_lags = measure_f5_and_lags(col_paras)

    null_f5s, null_gtoks, null_gtyps = [], [], []
    null_lags = {1: [], 2: [], 3: []}
    for _ in range(n_perm):
        shuf_paras = []
        for lines in col_paras:
            flat = [x for ln in lines for x in ln]
            rng.shuffle(flat)
            out_l = []
            pos = 0
            for ln in lines:
                out_l.append(flat[pos : pos + len(ln)])
                pos += len(ln)
            shuf_paras.append(out_l)
        nf5, ngt, ngy, nlg = measure_f5_and_lags(shuf_paras)
        null_f5s.append(nf5)
        null_gtoks.append(ngt)
        null_gtyps.append(ngy)
        for d in (1, 2, 3):
            null_lags[d].append(nlg[d])

    df5 = obs_f5 - sum(null_f5s) / len(null_f5s)
    p_f5 = sum(1 for v in null_f5s if v >= obs_f5)
    dgtok = obs_gtok - sum(null_gtoks) / len(null_gtoks)
    pgtok = sum(1 for v in null_gtoks if v >= obs_gtok)
    dgtyp = obs_gtyp - sum(null_gtyps) / len(null_gtyps)
    pgtyp = sum(1 for v in null_gtyps if v >= obs_gtyp)
    dlags = {d: obs_lags[d] - sum(null_lags[d]) / len(null_lags[d]) for d in (1, 2, 3)}
    plags = {d: sum(1 for v in null_lags[d] if v >= obs_lags[d]) for d in (1, 2, 3)}

    # FIRST_LINE vs BODY separation + ParaJump (within folio, margin-free w1..w_{-2})
    by_folio_paras = defaultdict(list)
    for par in paras:
        if len(par["lines"]) >= 3:
            first_c = [col_cache[w] for w in par["lines"][0][1:-1]]
            body_c = [col_cache[w] for ln in par["lines"][1:] for w in ln[1:-1]]
            if len(first_c) >= 2 and len(body_c) >= 4:
                by_folio_paras[par["folio"]].append((first_c, body_c))

    fb_hit, fb_tot = 0, 0
    bb_hit, bb_tot = 0, 0
    dp_hit, dp_tot = 0, 0
    for f, plist in by_folio_paras.items():
        for idx, (fc, bc) in enumerate(plist):
            # FIRST <-> OWN BODY
            for x in fc:
                for y in bc:
                    fb_tot += 1
                    if x == y:
                        fb_hit += 1
            # OWN BODY <-> OWN BODY
            for i in range(len(bc)):
                for j in range(i + 1, len(bc)):
                    bb_tot += 1
                    if bc[i] == bc[j]:
                        bb_hit += 1
            # OWN BODY <-> DIFF PARA SAME FOLIO
            for idx2, (_, bc2) in enumerate(plist):
                if idx2 <= idx:
                    continue
                for x in bc:
                    for y in bc2:
                        dp_tot += 1
                        if x == y:
                            dp_hit += 1

    # Hapax rate in FIRST_LINE vs BODY_INT (w1..w_{-2} of lines >= 1)
    first_toks, body_int_toks = [], []
    for par in paras:
        if len(par["lines"]) >= 2:
            first_toks.extend(par["lines"][0])
            for ln in par["lines"][1:]:
                if len(ln) >= 3:
                    body_int_toks.extend(ln[1:-1])
    hap_first = 100.0 * sum(1 for w in first_toks if wc[w] == 1) / max(1, len(first_toks))
    hap_body = 100.0 * sum(1 for w in body_int_toks if wc[w] == 1) / max(1, len(body_int_toks))

    # Physical codex drift (M54)
    raw_vecs = [page_knob_vector(ws) for ws in pages_words]
    z_all = zscore_matrix(raw_vecs)
    r1, r2, r4 = lag_autocorr(z_all, 1), lag_autocorr(z_all, 2), lag_autocorr(z_all, 4)

    by_ih = defaultdict(list)
    for i, m in enumerate(pages_meta):
        by_ih[(m["I"], m["H"])].append(i)
    res_vecs = [list(v) for v in raw_vecs]
    for idxs in by_ih.values():
        if len(idxs) < 2:
            continue
        for j in range(len(raw_vecs[0])):
            mu = sum(raw_vecs[i][j] for i in idxs) / len(idxs)
            for i in idxs:
                res_vecs[i][j] -= mu
    z_res = zscore_matrix(res_vecs)
    r1_res, r2_res = lag_autocorr(z_res, 1), lag_autocorr(z_res, 2)

    same_leaf, facing = [], []
    for i in range(len(pages_meta) - 1):
        m1, m2 = pages_meta[i], pages_meta[i + 1]
        if m1["Q"] != m2["Q"] or m1["H"] != m2["H"] or m1["I"] != m2["I"]:
            continue
        c = cosine_vec(z_res[i], z_res[i + 1])
        if m1["leaf"] == m2["leaf"] and m1["side"] == "r" and m2["side"] == "v":
            same_leaf.append(c)
        elif m1["leaf"] != m2["leaf"] and m1["side"] == "v" and m2["side"] == "r":
            facing.append(c)

    same_bif, diff_bif = [], []
    q_leaves = defaultdict(list)
    leaf_b = {}
    for m in pages_meta:
        leaf_b[(m["Q"], m["leaf"])] = m["B"]
    for (q, lf), bv in leaf_b.items():
        q_leaves[q].append((lf, bv))
    valid_bp = []
    for i in range(len(pages_meta)):
        for j in range(i + 2, len(pages_meta)):
            m1, m2 = pages_meta[i], pages_meta[j]
            if m1["Q"] != m2["Q"] or m1["H"] != m2["H"] or m1["I"] != m2["I"]:
                continue
            if m1["leaf"] == m2["leaf"]:
                continue
            c = cosine_vec(z_res[i], z_res[j])
            valid_bp.append((m1["Q"], m1["leaf"], m2["leaf"], c))
            if m1["B"] == m2["B"] and m1["B"] != "?":
                same_bif.append(c)
            else:
                diff_bif.append(c)

    obs_bif_d = (sum(same_bif) / max(1, len(same_bif))) - (sum(diff_bif) / max(1, len(diff_bif)))
    p_bif = 0
    for _ in range(100):
        pb = {}
        for q, llist in q_leaves.items():
            bvs = [b for _, b in llist]
            rng.shuffle(bvs)
            for (lf, _), nb in zip(llist, bvs):
                pb[(q, lf)] = nb
        sk, dk = [], []
        for q, lf1, lf2, c in valid_bp:
            if pb[(q, lf1)] == pb[(q, lf2)] and pb[(q, lf1)] != "?":
                sk.append(c)
            else:
                dk.append(c)
        if sk and dk and (sum(sk) / len(sk) - sum(dk) / len(dk)) >= obs_bif_d:
            p_bif += 1

    return {
        "label": label,
        "pages": len(pages_meta),
        "paras": len(paras),
        "tokens": n_tok,
        "mlen": mlen,
        "ttr1k": ttr1k,
        "hapax": hapax_pct,
        "h2": h2,
        "rig": rig,
        "ime": ime,
        "ep": obs_ep,
        "em": obs_em,
        "em_ex": excess_em,
        "p_em": p_em,
        "me_rev": obs_me_rev,
        "ee": obs_ee,
        "sh_q": 100.0 * sh_q[0] / max(1, sh_q[1]),
        "non_sh_q": 100.0 * non_sh_q[0] / max(1, non_sh_q[1]),
        "aa": 100.0 * aa_cnt / max(1, pair_cnt),
        "aba": 100.0 * aba_cnt / max(1, tri_cnt),
        "df5": df5,
        "p_f5": p_f5,
        "dgtok": dgtok,
        "pgtok": pgtok,
        "dgtyp": dgtyp,
        "pgtyp": pgtyp,
        "dlags": dlags,
        "plags": plags,
        "fb": 100.0 * fb_hit / max(1, fb_tot),
        "bb": 100.0 * bb_hit / max(1, bb_tot),
        "dp": 100.0 * dp_hit / max(1, dp_tot),
        "hap_first": hap_first,
        "hap_body": hap_body,
        "r_glob": (r1, r2, r4),
        "r_res": (r1_res, r2_res),
        "sl": sum(same_leaf) / max(1, len(same_leaf)),
        "fac": sum(facing) / max(1, len(facing)),
        "n_sl_fac": (len(same_leaf), len(facing)),
        "bif_d": obs_bif_d,
        "p_bif": p_bif,
        "n_bif": (len(same_bif), len(diff_bif)),
        "n_perm": n_perm,
    }


def print_audit(r: dict) -> None:
    np_ = r["n_perm"]
    print(f"=== {r['label']} (pages={r['pages']}, paras={r['paras']}, tokens={r['tokens']}) ===")
    print(
        f"  Shape: len={r['mlen']:.2f} TTR1k={r['ttr1k']:.3f} Hapax={r['hapax']:.1f}% "
        f"h2={r['h2']:.2f} rig={r['rig']:.3f} I(M;E)={r['ime']:.3f}"
    )
    print(
        f"  Seam: E->P={r['ep']:.1f} mbit | E->M|(f,P2!='')={r['em']:.1f} (ex={r['em_ex']:+.1f}, p={r['p_em']}/25) "
        f"| rev M->E={r['me_rev']:.1f} | E->E={r['ee']:.1f} | SH->q={r['sh_q']:.1f}% vs {r['non_sh_q']:.1f}%"
    )
    print(
        f"  Lang/Echo: AA={r['aa']:.2f}% ABA={r['aba']:.2f}% | GlobF5[COL] tok={r['dgtok']:+.2f}pp(p={r['pgtok']}/{np_}) "
        f"typ={r['dgtyp']:+.2f}pp(p={r['pgtyp']}/{np_}) | ParaF5_rare={r['df5']:+.2f}pp({r['p_f5']}/{np_}) "
        f"| lag+1/2/3={r['dlags'][1]:+.2f}({r['plags'][1]}), {r['dlags'][2]:+.2f}({r['plags'][2]}), {r['dlags'][3]:+.2f}({r['plags'][3]})"
    )
    print(
        f"  Para/First: FIRST<->BODY={r['fb']:.2f}% DIFF_PARA={r['dp']:.2f}% BODY<->BODY={r['bb']:.2f}% "
        f"| Hapax FIRST={r['hap_first']:.1f}% vs BODY_INT={r['hap_body']:.1f}%"
    )
    print(
        f"  Codex(M54): Glob r(1,2,4)={r['r_glob'][0]:+.2f},{r['r_glob'][1]:+.2f},{r['r_glob'][2]:+.2f} "
        f"| Res r(1,2)={r['r_res'][0]:+.2f},{r['r_res'][1]:+.2f} "
        f"| LEAF={r['sl']:+.3f} vs FAC={r['fac']:+.3f} (n={r['n_sl_fac'][0]}/{r['n_sl_fac'][1]}) "
        f"| BIF_FAR d={r['bif_d']:+.3f} (p={r['p_bif']}/100, n={r['n_bif'][0]}/{r['n_bif'][1]})"
    )


def main() -> None:
    meta_a = load_codex_meta("A")
    meta_b = load_codex_meta("B")

    pm_a_zl, pw_a_zl, par_a_zl = load_lang_data("zl", "A", meta_a)
    pm_a_it, pw_a_it, par_a_it = load_lang_data("it", "A", meta_a)
    pm_b_zl, pw_b_zl, par_b_zl = load_lang_data("zl", "B", meta_b)
    pm_b_it, pw_b_it, par_b_it = load_lang_data("it", "B", meta_b)

    # Calibrated 100% RT Latin plant on exact Currier A paragraph geometry
    n_a_toks = sum(len(ws) for ws in pw_a_zl)
    lat_ws = load_latin_words(n_a_toks + 500)
    a_vocab = [w for w, _ in Counter(w for ws in pw_a_zl for w in ws).most_common()]
    lat_vocab = [w for w, _ in Counter(lat_ws).most_common()]
    wheel = M57CurrierABWheel(a_vocab, lat_vocab)

    enc_lat = wheel.write(lat_ws[:n_a_toks])
    assert wheel.read(enc_lat) == lat_ws[:n_a_toks], "RT check failed on PLANT_LATIN_A!"
    print(f"RT CHECK: M57CurrierABWheel 100% round-trip verified on {n_a_toks} Latin tokens.\n")

    # Pack encoded Latin into exact Currier A page & paragraph geometry
    pos = 0
    plant_pw = []
    for ws in pw_a_zl:
        plant_pw.append(enc_lat[pos : pos + len(ws)])
        pos += len(ws)
    pos = 0
    plant_paras = []
    for par in par_a_zl:
        plines = []
        for ln in par["lines"]:
            plines.append(enc_lat[pos : pos + len(ln)])
            pos += len(ln)
            if pos >= len(enc_lat):
                pos = 0
        plant_paras.append({"folio": par["folio"], "lines": plines})

    print_audit(audit_corpus("PLANT_LATIN_ON_A", pm_a_zl, plant_pw, plant_paras, n_perm=80))
    print()
    print_audit(audit_corpus("CURRIER_A_ZL", pm_a_zl, pw_a_zl, par_a_zl, n_perm=80))
    print_audit(audit_corpus("CURRIER_A_IT", pm_a_it, pw_a_it, par_a_it, n_perm=80))
    print()
    print_audit(audit_corpus("CURRIER_B_ZL", pm_b_zl, pw_b_zl, par_b_zl, n_perm=80))
    print_audit(audit_corpus("CURRIER_B_IT", pm_b_it, pw_b_it, par_b_it, n_perm=80))


if __name__ == "__main__":
    main()
