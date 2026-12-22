#!/usr/bin/env python3
"""Dual-transcription (ZL3b-n, IT2a-n) replications: I534 multiclass, I576 gradient, and k_sig_99 audit.

License: MIT (compatible with Bystroushaak/lets_crack_voynich and JF10R/voynich).
Attribution:
  - JF10R/voynich (commit 695b2a4eb6bd04c2026e54ae8028bcd301228eb8, MIT): peel_skeleton,
    first_char_group/last_char_group, and seam-purged Skip-PPMI k_sig_99 formula reproduced
    here in pure NumPy (no PyTorch dependency) for cross-repo audit and sensitivity testing.
  - All other parsing, I534 multiclass null, I576 context audit, and synthetic wheel/cipher
    controls are clean-room implementations using only Python stdlib + NumPy.

Usage (from inside data/results/2026-12-19_synthesis_replications/ in lets_crack_voynich):
  python3 synthesis_replications.py --data-dir ../.. --out results.json
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import platform
import random
import re
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

# --- Clean-room prefix/ending lists ---
W1_PREFIXES = ("qo", "ch", "sh", "ot", "ok", "ol", "or", "al", "ar", "o", "y", "d", "s")
W1_ENDINGS = (
    "aiin", "ain", "iin", "am", "om", "dy", "hy", "ly", "ry", "ey",
    "ol", "or", "al", "ar", "n", "m", "y", "l", "r",
)

# --- JF10R/voynich (MIT) definitions for exact k_sig_99 reproduction ---
HEADER_RE = re.compile(r"^<(f[^.>]+)>\s+<!\s*(.*?)>\s*$")
LOCUS_RE = re.compile(r"^<(f[^.>]+)\.(\d+),([^>]+)>\s+(.*)$")
META_KV_RE = re.compile(r"\$([A-Z])=([A-Za-z0-9]+)")
COMMENT_RE = re.compile(r"<!([^>]*)>")
ALT_RE = re.compile(r"\[([^:\]]+):[^\]]*\]")
CURLY_RE = re.compile(r"\{([^}]*)\}")
GLYPH_RE = re.compile(r"c[ktpf]h|ch|sh|i+|.")

JF_PREFIXES = (("q", "o"), ("o",), ("q",), ("d",), ("y",), ("s",))
JF_ENDINGS = tuple(
    sorted(
        [
            ("e", "e", "d", "y"), ("e", "d", "y"), ("e", "e", "y"), ("e", "y"),
            ("d", "y"), ("y",), ("a", "iii", "n"), ("a", "ii", "n"),
            ("a", "i", "i", "n"), ("a", "i", "n"), ("o", "l"), ("a", "r"),
            ("o", "r"), ("a", "l"), ("a", "m"), ("n",), ("l",), ("r",),
        ],
        key=len,
        reverse=True,
    )
)
BENCH_MAP = {"ckh": "B_k", "cth": "B_t", "cph": "B_p", "cfh": "B_f", "ch": "B", "sh": "S"}


def sha256_lf(path: Path) -> str:
    return hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def fast_edit_le2(a: str, b: str) -> int:
    if a == b:
        return 0
    la, lb = len(a), len(b)
    if abs(la - lb) > 2:
        return 3
    prev = list(range(lb + 1))
    for i in range(1, la + 1):
        cur = [i] + [0] * lb
        ai = a[i - 1]
        for j in range(1, lb + 1):
            cost = 0 if ai == b[j - 1] else 1
            cur[j] = min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + cost)
        if min(cur) > 2:
            return 3
        prev = cur
    return prev[lb] if prev[lb] <= 2 else 3


def peel_core(w: str) -> str:
    s = w
    for p in W1_PREFIXES:
        if s.startswith(p) and len(s) > len(p) + 1:
            s = s[len(p):]
            break
    for e in W1_ENDINGS:
        if s.endswith(e) and len(s) > len(e):
            s = s[:-len(e)]
            break
    return s or w or "-"


def jf_tokenize_glyphs(word: str) -> tuple[str, ...]:
    return tuple(GLYPH_RE.findall(word))


def jf_split_parts(word: str) -> tuple[str, str, str]:
    glyphs = jf_tokenize_glyphs(word)
    prefix = next((p for p in JF_PREFIXES if glyphs[: len(p)] == p and len(glyphs) > len(p)), ())
    rest = glyphs[len(prefix) :]
    ending = next((e for e in JF_ENDINGS if rest[-len(e) :] == e and len(rest) >= len(e)), ())
    core = rest[: len(rest) - len(ending)]
    return ("".join(prefix) or "-", "".join(core) or "-", "".join(ending) or "-")


def jf_peel_skeleton(word: str, is_line_first: bool = False) -> str:
    w = word
    if is_line_first and len(w) >= 4 and w[0] in ("y", "d", "s"):
        w = w[1:]
    _, core, _ = jf_split_parts(w)
    if core == "-":
        return "-"
    out: list[str] = []
    for g in jf_tokenize_glyphs(core):
        if g in BENCH_MAP:
            if out and out[-1] == "e":
                out.pop()
            out.append(BENCH_MAP[g])
        elif g.startswith("i"):
            out.append("I")
        elif g == "e":
            if not out or (out[-1] != "e" and not out[-1].startswith("B") and out[-1] != "S"):
                out.append("e")
        else:
            out.append(g)
    return "".join(out) or "-"


def first_char_group(w: str) -> str:
    if w.startswith("qo"):
        return "qo"
    if w[0] in ("c", "s") and len(w) >= 2 and w[1] == "h":
        return w[:2]
    if w[0] in ("o", "a", "y", "d", "k", "t"):
        return w[0]
    return "other"


def last_char_group(w: str) -> str:
    if w.endswith("y"):
        return "y"
    if w.endswith("n"):
        return "n"
    if w[-1] in ("r", "l", "m", "d", "s"):
        return w[-1]
    return "other"


# --- Parsers ---
def parse_ivtff_prose(path: Path) -> tuple[dict[str, list[dict]], dict]:
    text = path.read_bytes().decode("utf-8", errors="replace")
    replacements = text.count("\ufffd")
    folio_meta: dict[str, dict] = {}
    lines_by_folio: dict[str, list[dict]] = defaultdict(list)
    meta_re = re.compile(r"^<(f\d+[rv]\d*)>\s+(.*)$")
    tag_re = re.compile(r"^<(f\d+[rv]\d*)\.(\d+),([^>;]+)(?:;([A-Za-z0-9]+))?>\s+(.*)$")
    n_kept = 0
    for raw in text.splitlines():
        s = raw.strip()
        if not s or s.startswith("#"):
            continue
        mm = meta_re.match(s)
        if mm:
            fid, rest = mm.group(1), mm.group(2)
            ml = re.search(r"\$L=([AB])", rest)
            mh = re.search(r"\$H=([1-5])", rest)
            folio_meta[fid] = {"lang": ml.group(1) if ml else "?", "hand": mh.group(1) if mh else "?"}
            continue
        m = tag_re.match(s)
        if not m:
            continue
        fid, lno, loc, trans, txt = m.group(1), int(m.group(2)), m.group(3), m.group(4) or "", m.group(5)
        if trans and trans not in ("H", "U", "F", ""):
            continue
        if "P" not in loc:
            continue
        is_pt = "<%>" in txt
        txt_b = re.sub(r"<!.*?>|\{[^}]*\}", "", txt).replace("<->", " |BREAK| ")
        txt_b = re.sub(r"<[^>]*>", "", txt_b).replace("-", "").replace("=", "").replace("%", "")
        segs: list[list[str]] = []
        cur: list[str] = []
        for chunk in re.split(r"[.,]+|\s+", txt_b):
            if chunk == "|BREAK|":
                if cur:
                    segs.append(cur)
                    cur = []
                continue
            tok = re.sub(r"[^a-z]", "", chunk.lower())
            if tok:
                cur.append(tok)
        if cur:
            segs.append(cur)
        toks = [t for sg in segs for t in sg]
        if not toks:
            continue
        meta = folio_meta.get(fid, {"lang": "?", "hand": "?"})
        lines_by_folio[fid].append({
            "folio": fid,
            "line_no": lno,
            "is_para_top": is_pt,
            "lang": meta["lang"],
            "hand": meta["hand"],
            "tokens": toks,
            "segs": segs,
            "char_len": len(".".join(toks)),
        })
        n_kept += 1
    ordered = {k: sorted(v, key=lambda x: x["line_no"]) for k, v in sorted(lines_by_folio.items())}
    return ordered, {"utf8_replacements": replacements, "lines_kept": n_kept, "folios": len(ordered)}


def jf_load_pages(path: Path, lang_filter: str) -> tuple[list[dict], list[dict]]:
    pages_meta: dict[str, dict[str, str]] = {}
    pages_map: dict[str, list[dict]] = defaultdict(list)
    order: list[str] = []
    with path.open("r", encoding="utf-8", errors="replace") as f:
        for raw_line in f:
            line = raw_line.rstrip("\r\n")
            if not line or line.startswith("#"):
                continue
            hm = HEADER_RE.match(line)
            if hm:
                pages_meta[hm.group(1)] = dict(META_KV_RE.findall(hm.group(2)))
                continue
            lm = LOCUS_RE.match(line)
            if not lm:
                continue
            page, _, tag, body = lm.group(1), int(lm.group(2)), lm.group(3), lm.group(4)
            if "P" not in tag or pages_meta.get(page, {}).get("L") != lang_filter:
                continue
            stripped = COMMENT_RE.sub("", body).replace("<%>", "").replace("<$>", "").replace("<~>", "")
            segs = stripped.split("<->")
            words: list[str] = []
            break_after: list[int] = []
            for s_idx, seg in enumerate(segs):
                seg_start = len(words)
                for part in re.split(r"([.,])", seg):
                    if part in (".", ","):
                        continue
                    w = ALT_RE.sub(r"\1", CURLY_RE.sub(r"\1", part)).replace("'", "").strip()
                    if w and "?" not in w and "@" not in w and "<" not in w and ">" not in w:
                        words.append(w)
                if s_idx < len(segs) - 1 and len(words) > seg_start:
                    break_after.append(len(words) - 1)
            if not words:
                continue
            if page not in pages_map:
                order.append(page)
            pages_map[page].append({"words": words, "break_after": break_after})
    even = [{"page": p, "lines": pages_map[p]} for i, p in enumerate(order) if i % 2 == 0]
    odd = [{"page": p, "lines": pages_map[p]} for i, p in enumerate(order) if i % 2 == 1]
    return even, odd


# --- Synthetic Controls ---
def make_homophonic_word_cipher(lines: list[list[str]], h_mult: int = 8, seed: int = 8) -> list[list[str]]:
    rng = random.Random(seed)
    vocab_lat = sorted({w for ln in lines for w in ln})
    prefs = ("qo", "o", "d", "s", "y", "")
    cores = ("ke", "kee", "te", "che", "she", "e", "ee", "a", "o", "ka", "ta", "cha")
    ends = ("y", "dy", "aiin", "ain", "ol", "or", "al", "ar", "n", "l", "r")
    pool = [p + c + e for p in prefs for c in cores for e in ends]
    all_toks = []
    i = 0
    while len(all_toks) < min(len(vocab_lat) * h_mult, 20000):
        base = pool[i % len(pool)]
        suf = "" if i < len(pool) else chr(97 + ((i // len(pool)) % 26))
        all_toks.append(base + suf)
        i += 1
    rng.shuffle(all_toks)
    cnt = Counter(w for ln in lines for w in ln)
    w_sorted = [w for w, _ in sorted(cnt.items(), key=lambda kv: (-kv[1], kv[0]))]
    w_map: dict[str, list[str]] = {}
    ptr = 0
    for rank, w in enumerate(w_sorted):
        h = h_mult if rank < 250 else 2
        w_map[w] = [all_toks[(ptr + j) % len(all_toks)] for j in range(h)]
        ptr += h
    return [[rng.choice(w_map[w]) for w in ln] for ln in lines]


def make_stateful_wheel_17_latin(lines: list[list[str]], reset_per_line: bool = True, seed: int = 17) -> list[list[str]]:
    rng = random.Random(seed)
    ring17 = ["k", "t", "ch", "sh", "e", "ee", "a", "o", "ke", "te", "che", "she", "ok", "ot", "ol", "or", "d"]
    prefs_by_res = ["qo", "o", "y", "d", "s", ""]
    ends_by_res = ["y", "dy", "aiin", "ain", "ol", "or", "al", "ar"]
    alphabet = sorted({ch for ln in lines for w in ln for ch in w})
    alpha_idx = {ch: i for i, ch in enumerate(alphabet)}
    perm = list(range(17))
    rng.shuffle(perm)
    phase = 0
    out = []
    for ln in lines:
        if reset_per_line:
            phase = 0
        enc_ln = []
        for w in ln:
            pref = prefs_by_res[phase % len(prefs_by_res)]
            core = ring17[perm[(alpha_idx[w[0]] + phase) % 17]]
            step = sum(alpha_idx[ch] + 1 for ch in w) % 17
            phase = (phase + step) % 17
            end = ends_by_res[phase % len(ends_by_res)]
            mid = ring17[perm[(alpha_idx[w[-1]] + phase) % 17]] if len(w) >= 4 else ""
            enc_ln.append(pref + core + mid + end)
        out.append(enc_ln)
    return out


# --- Experiment 1: Skip-PPMI Spectral Rank (k_sig_99 & excess_sv_mass) ---
def skip_ppmi_svals(id_segs: list[list[int]], vocab_tokens: list[str], purge_seam: bool = True, jf_seam: bool = True) -> np.ndarray:
    n_types = len(vocab_tokens)
    if n_types < 2:
        return np.zeros(1, dtype=np.float64)
    lag_weights = ((1, 0.35), (2, 0.30), (3, 0.20), (4, 0.15))
    c_lags = {d: np.zeros((n_types, n_types), dtype=np.float64) for d, _ in lag_weights}
    char_l: Counter[str] = Counter()
    char_r: Counter[str] = Counter()
    char_lr: Counter[tuple[str, str]] = Counter()
    tot_adj = 0
    for seg in id_segs:
        L = len(seg)
        for i in range(L):
            va = seg[i]
            for d, _ in lag_weights:
                if i + d < L:
                    vb = seg[i + d]
                    c_lags[d][va, vb] += 0.5
                    c_lags[d][vb, va] += 0.5
            if purge_seam and i + 1 < L:
                vb = seg[i + 1]
                wa = vocab_tokens[va].replace("|", "").replace("-", "") or "a"
                wb = vocab_tokens[vb].replace("|", "").replace("-", "") or "a"
                cl, cr = wa[-1], wb[0]
                char_l[cl] += 1
                char_r[cr] += 1
                char_lr[(cl, cr)] += 1
                tot_adj += 1
    if purge_seam and tot_adj > 0:
        if jf_seam:
            cores = [jf_split_parts(t)[1] for t in vocab_tokens]
            first_c = [(t.replace("|", "").replace("-", "") or "a")[0] for t in vocab_tokens]
            last_c = [(t.replace("|", "").replace("-", "") or "a")[-1] for t in vocab_tokens]
        else:
            cores = [peel_core(t) for t in vocab_tokens]
            first_c = [t[0] for t in vocab_tokens]
            last_c = [t[-1] for t in vocab_tokens]
        for a in range(n_types):
            ca = cores[a]
            for b in range(a + 1, n_types):
                if fast_edit_le2(ca, cores[b]) <= 1:
                    c_lags[1][a, b] *= 0.35
                    c_lags[1][b, a] *= 0.35
        c1_sum = float(c_lags[1].sum())
        if c1_sum > 0:
            p_marg = (c_lags[1].sum(axis=1) + 1.0) / (c1_sum + n_types)
            lift_mat = np.zeros((n_types, n_types), dtype=np.float64)
            for a in range(n_types):
                pla = char_l.get(last_c[a], 0) / tot_adj
                if pla <= 0:
                    continue
                for b in range(n_types):
                    prb = char_r.get(first_c[b], 0) / tot_adj
                    if prb <= 0:
                        continue
                    plift = (char_lr.get((last_c[a], first_c[b]), 0) / tot_adj) / (pla * prb)
                    if plift > 1.05:
                        lift_mat[a, b] = plift - 1.0
            sym_excess = 0.5 * (lift_mat + lift_mat.T) * (np.outer(p_marg, p_marg) * c1_sum)
            c_lags[1] = np.maximum(0.0, c_lags[1] - 0.35 * sym_excess)

    c_tot = np.zeros((n_types, n_types), dtype=np.float64)
    for d, w in lag_weights:
        c_tot += w * c_lags[d]
    np.fill_diagonal(c_tot, 0.0)
    tot_mass = float(c_tot.sum())
    if tot_mass <= 1e-9:
        return np.zeros(n_types - 1, dtype=np.float64)
    p_ij = c_tot / tot_mass
    p_i = p_ij.sum(axis=1)
    eps = 0.20 / max(1, n_types * n_types)
    pmi = np.log((p_ij + eps) / (np.outer(p_i, p_i) + eps))
    s_mat = np.maximum(0.0, 0.5 * (pmi + pmi.T))
    _, sig, _ = np.linalg.svd(s_mat, full_matrices=False)
    return sig[: max(1, n_types - 1)]


def run_k_sig(
    pages: list[dict],
    peel_mode: str = "jf",
    bucket_mode: str = "group",
    canonical_sort: bool = True,
    n_shuf: int = 80,
    seed: int = 174,
) -> dict:
    rng = random.Random(seed)
    segs_raw: list[list[tuple[str, str]]] = []
    cnt: Counter[str] = Counter()
    for pg in pages:
        for ln in pg["lines"]:
            ws = ln["words"]
            bset = set(ln["break_after"])
            cur: list[tuple[str, str]] = []
            for i, w in enumerate(ws):
                cs = jf_peel_skeleton(w, is_line_first=(i == 0)) if peel_mode == "jf" else (peel_core(w) if peel_mode == "w1" else w)
                cur.append((w, cs))
                cnt[cs] += 1
                if i in bset:
                    if len(cur) >= 2:
                        segs_raw.append(cur)
                    cur = []
            if len(cur) >= 2:
                segs_raw.append(cur)

    top_v = (
        [c for c, _ in sorted(cnt.items(), key=lambda kv: (-kv[1], kv[0]))[:160]]
        if canonical_sort
        else [c for c, _ in cnt.most_common(160)]
    )
    c2i = {c: i for i, c in enumerate(top_v)}
    tpl = []
    for seg in segs_raw:
        filt = []
        for w, cs in seg:
            if cs in c2i:
                sb = (first_char_group(w), last_char_group(w)) if bucket_mode == "group" else (w[0], w[-1])
                filt.append((c2i[cs], sb))
        if len(filt) >= 2:
            tpl.append(filt)

    id_segs = [[cid for cid, _ in row] for row in tpl]
    jf_seam = peel_mode == "jf"
    sig_obs = skip_ppmi_svals(id_segs, top_v, purge_seam=True, jf_seam=jf_seam)
    k_sv = len(sig_obs)

    sb_pools: dict[tuple[str, str], list[int]] = defaultdict(list)
    for row in tpl:
        for cid, sb in row:
            sb_pools[sb].append(cid)
    keys = sorted(sb_pools.keys()) if canonical_sort else list(sb_pools.keys())

    sig_nulls = np.zeros((n_shuf, k_sv), dtype=np.float64)
    for s_i in range(n_shuf):
        sh_p = {}
        for sb in keys:
            sp = sb_pools[sb][:]
            rng.shuffle(sp)
            sh_p[sb] = sp
        ptrs = {sb: 0 for sb in keys}
        sh_segs = []
        for row in tpl:
            s_out = []
            for _, sb in row:
                s_out.append(sh_p[sb][ptrs[sb]])
                ptrs[sb] += 1
            sh_segs.append(s_out)
        sv = skip_ppmi_svals(sh_segs, top_v, purge_seam=True, jf_seam=jf_seam)
        sig_nulls[s_i, : min(k_sv, len(sv))] = sv[: min(k_sv, len(sv))]

    p99 = np.percentile(sig_nulls, 99, axis=0)
    return {
        "n_segs": len(id_segs),
        "n_tokens_in_top": sum(len(s) for s in id_segs),
        "vocab_size": len(top_v),
        "k_sv_examined": int(k_sv),
        "k_sig_99": int(np.sum(sig_obs > p99)),
        "k_sig_99_top20": int(np.sum(sig_obs[:20] > p99[:20])),
        "excess_sv_mass": round(float(np.sum(np.maximum(0.0, sig_obs - p99))), 4),
    }


def lines_to_pages(lines: list[list[str]]) -> list[dict]:
    return [{"page": "syn", "lines": [{"words": ln, "break_after": []} for ln in lines if len(ln) >= 2]}]


# --- Experiment 2: I534 line-position-controlled null across p/f, k, t, gf ---
def run_i534_multiclass(by_folio: dict[str, list[dict]], strip_ligatures: bool = False, n_draws: int = 2000, seed: int = 534) -> dict:
    rng = random.Random(seed)
    res = {}
    for target_hand in ("1", "2", "3", "ALL"):
        items = []
        page_lines_L: dict[str, list[int]] = defaultdict(list)
        line_id = 0
        for fid in sorted(by_folio.keys()):
            lns = by_folio[fid]
            for idx in range(1, len(lns)):
                ln, prev = lns[idx], lns[idx - 1]
                if not ln["is_para_top"] or prev["line_no"] != ln["line_no"] - 1:
                    continue
                if target_hand != "ALL" and ln["hand"] != target_hand:
                    continue
                if len(ln["tokens"]) < 2:
                    continue
                page_lines_L[fid].append(prev["char_len"])
                lid = line_id
                line_id += 1
                pos = len(ln["tokens"][0]) + 1
                for tok in ln["tokens"][1:]:
                    cx = pos + len(tok) / 2.0
                    pos += len(tok) + 1
                    t_use = re.sub(r"c[kptf]h", "", tok) if strip_ligatures else tok
                    g_hits = [ch for ch in t_use if ch in "ktpf"]
                    items.append((fid, lid, cx, g_hits, 1 if not g_hits else 0))

        lid_to_slot: dict[int, tuple[str, int]] = {}
        cur_slot: dict[str, int] = defaultdict(int)
        seen_lids = set()
        for fid, lid, _, _, _ in items:
            if lid not in seen_lids:
                seen_lids.add(lid)
                lid_to_slot[lid] = (fid, cur_slot[fid])
                cur_slot[fid] += 1
        pages_sorted = sorted(page_lines_L.keys())

        def calc_stats(L_map: dict[str, list[int]]) -> dict[str, float]:
            u_g = f_g = u_pf = f_pf = u_k = f_k = u_t = f_t = 0
            u_tok = f_tok = u_gf = f_gf = 0
            for fid, lid, cx, g_hits, is_gf in items:
                _, slot = lid_to_slot[lid]
                Lp = L_map[fid][slot]
                if cx <= Lp - 3:
                    u_tok += 1
                    u_gf += is_gf
                    for ch in g_hits:
                        u_g += 1
                        if ch in "pf":
                            u_pf += 1
                        elif ch == "k":
                            u_k += 1
                        elif ch == "t":
                            u_t += 1
                elif cx >= Lp + 3:
                    f_tok += 1
                    f_gf += is_gf
                    for ch in g_hits:
                        f_g += 1
                        if ch in "pf":
                            f_pf += 1
                        elif ch == "k":
                            f_k += 1
                        elif ch == "t":
                            f_t += 1
            return {
                "u_gal": u_g, "f_gal": f_g, "u_tok": u_tok, "f_tok": f_tok,
                "pf_free": f_pf / max(f_g, 1), "pf_under": u_pf / max(u_g, 1),
                "pf_diff": (f_pf / max(f_g, 1)) - (u_pf / max(u_g, 1)),
                "k_diff": (f_k / max(f_g, 1)) - (u_k / max(u_g, 1)),
                "t_diff": (f_t / max(f_g, 1)) - (u_t / max(u_g, 1)),
                "gf_tok_diff": (f_gf / max(f_tok, 1)) - (u_gf / max(u_tok, 1)),
                "k_tok_diff": (f_k / max(f_tok, 1)) - (u_k / max(u_tok, 1)),
                "pf_tok_diff": (f_pf / max(f_tok, 1)) - (u_pf / max(u_tok, 1)),
            }

        obs = calc_stats(page_lines_L)
        metrics = ("pf_diff", "k_diff", "t_diff", "gf_tok_diff", "k_tok_diff", "pf_tok_diff")
        null_acc = {k: [] for k in metrics}
        for _ in range(n_draws):
            perm_map = {}
            for p in pages_sorted:
                arr = page_lines_L[p][:]
                rng.shuffle(arr)
                perm_map[p] = arr
            st = calc_stats(perm_map)
            for k in metrics:
                null_acc[k].append(st[k])

        out_h = {
            "n_lines": len(seen_lids),
            "under_gal": obs["u_gal"], "free_gal": obs["f_gal"],
            "under_tok": obs["u_tok"], "free_tok": obs["f_tok"],
            "pf_free": round(obs["pf_free"], 3), "pf_under": round(obs["pf_under"], 3),
        }
        for k in metrics:
            vals = np.array(null_acc[k], dtype=np.float64)
            mu = float(vals.mean())
            sd = float(vals.std(ddof=1)) if len(vals) > 1 else 1e-9
            out_h[k] = {"obs": round(obs[k], 4), "null_mean": round(mu, 4), "null_sd": round(sd, 4), "z": round((obs[k] - mu) / max(sd, 1e-9), 2)}
        res[f"H{target_hand}" if target_hand != "ALL" else "ALL"] = out_h
    return res


# --- Experiment 3: I576 (cXh vs Xch) context audit ---
def run_i576_mechanism(by_folio: dict[str, list[dict]]) -> dict:
    pat = re.compile(r"(c([kptf])h|([kptf])ch)")
    by_left: dict[str, list[int]] = defaultdict(lambda: [0, 0])
    by_lr: dict[str, list[int]] = defaultdict(lambda: [0, 0])
    by_hand: dict[str, list[int]] = defaultdict(lambda: [0, 0])
    by_gal: dict[str, list[int]] = defaultdict(lambda: [0, 0])

    def left_unit(prefix: str) -> str:
        if not prefix:
            return "START"
        for d in ("ch", "sh"):
            if prefix.endswith(d):
                return d
        return prefix[-1]

    def right_unit(suffix: str) -> str:
        if not suffix:
            return "END"
        for d in ("ch", "sh"):
            if suffix.startswith(d):
                return d
        return suffix[0]

    for fid in sorted(by_folio.keys()):
        for ln in by_folio[fid]:
            h = ln["hand"]
            for tok in ln["tokens"]:
                for m in pat.finditer(tok):
                    is_xch = 0 if m.group(2) else 1
                    g = m.group(2) or m.group(3)
                    lu, ru = left_unit(tok[:m.start()]), right_unit(tok[m.end():])
                    by_left[lu][is_xch] += 1
                    if lu in ("ch", "sh", "o", "e"):
                        l_b = "ch_sh" if lu in ("ch", "sh") else lu
                        r_b = ru if ru in ("ch", "sh", "y", "e", "o", "END") else "other"
                        by_lr[f"{l_b}|{r_b}"][is_xch] += 1
                        if h in ("1", "2", "3"):
                            by_hand[f"H{h}|{l_b}"][is_xch] += 1
                        by_gal[f"{g}|{l_b}"][is_xch] += 1

    def fmt(d: dict[str, list[int]]) -> dict:
        return {
            k: {"cXh": v[0], "Xch": v[1], "cXh_pct": round(100.0 * v[0] / max(v[0] + v[1], 1), 1)}
            for k, v in sorted(d.items())
            if v[0] + v[1] >= 1
        }

    return {"by_left": fmt(by_left), "by_left_right": fmt(by_lr), "by_hand_left": fmt(by_hand), "by_gallows_left": fmt(by_gal)}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--data-dir", default="../..", help="Path to lets_crack_voynich/data/")
    ap.add_argument("--out", default="results.json")
    ap.add_argument("--i534-draws", type=int, default=2000)
    ap.add_argument("--k-shuf", type=int, default=80)
    args = ap.parse_args()

    t0 = time.time()
    data_dir = Path(args.data_dir)
    zl_path = data_dir / "ZL3b-n.txt"
    it_path = data_dir / "IT2a-n.txt"
    latin_path = data_dir / "latin_caesar.txt"
    naibbe_path = data_dir / "naibbe" / "encrypted" / "nathist_output_ciphertext.txt"
    plants_path = data_dir / "results" / "2026-12-18_pointer_runs" / "plants.tsv"

    zl_folios, zl_stats = parse_ivtff_prose(zl_path)
    it_folios, it_stats = parse_ivtff_prose(it_path)

    zl_ev, zl_od = jf_load_pages(zl_path, "B")
    it_ev, it_od = jf_load_pages(it_path, "B")
    zl_full = zl_ev + zl_od
    it_full = it_ev + it_od

    naibbe_lines = [
        [re.sub(r"[^a-z]", "", t.lower()) for t in ln.split() if re.sub(r"[^a-z]", "", t.lower())]
        for ln in naibbe_path.read_text(encoding="utf-8", errors="replace").splitlines()
    ]
    naibbe_lines = [ln for ln in naibbe_lines if len(ln) >= 2]

    latin_words = [
        re.sub(r"[^a-z]", "", t.lower())
        for t in latin_path.read_text(encoding="utf-8", errors="replace").split()
    ]
    latin_words = [w for w in latin_words if w][:20000]
    latin_lines = [latin_words[i:i + 9] for i in range(0, len(latin_words), 9) if len(latin_words[i:i + 9]) >= 2]

    plants_lines = []
    for i, ln in enumerate(plants_path.read_text(encoding="utf-8", errors="strict").splitlines()):
        if i == 0:
            continue
        parts = ln.split("\t")
        if len(parts) >= 4:
            toks = [re.sub(r"[^a-z]", "", t.lower()) for t in parts[3].split() if re.sub(r"[^a-z]", "", t.lower())]
            if len(toks) >= 2:
                plants_lines.append(toks)

    hom_lines = make_homophonic_word_cipher(latin_lines, h_mult=8, seed=8)
    wh_reset = make_stateful_wheel_17_latin(latin_lines, reset_per_line=True, seed=17)
    wh_cont = make_stateful_wheel_17_latin(latin_lines, reset_per_line=False, seed=17)

    # Zero-MI shuffled ZL B (5 seeds to quantify k_sig_99 tail dispersion vs excess_sv_mass)
    flat_zl = [w for pg in zl_full for ln in pg["lines"] for w in ln["words"]]
    shuf_dispersion = {}
    for sd in (2026, 2027, 2028, 2029, 2030):
        cp = flat_zl[:]
        random.Random(sd).shuffle(cp)
        sh_lines = []
        pos = 0
        for pg in zl_full:
            for ln in pg["lines"]:
                L = len(ln["words"])
                sh_lines.append(cp[pos:pos + L])
                pos += L
        shuf_dispersion[f"seed_{sd}"] = run_k_sig(lines_to_pages(sh_lines), "jf", "group", True, args.k_shuf, 174)

    exp1_jf = {
        "ZL_B_odd_jf_unsorted": run_k_sig(zl_od, "jf", "group", False, args.k_shuf, 174),
        "ZL_B_odd_jf_canonical": run_k_sig(zl_od, "jf", "group", True, args.k_shuf, 174),
        "IT_B_odd_jf_unsorted": run_k_sig(it_od, "jf", "group", False, args.k_shuf, 174),
        "IT_B_odd_jf_canonical": run_k_sig(it_od, "jf", "group", True, args.k_shuf, 174),
        "ZL_B_full_jf_canonical": run_k_sig(zl_full, "jf", "group", True, args.k_shuf, 174),
        "IT_B_full_jf_canonical": run_k_sig(it_full, "jf", "group", True, args.k_shuf, 174),
        "LATIN_CAESAR_PLAIN": run_k_sig(lines_to_pages(latin_lines), "jf", "group", True, args.k_shuf, 174),
        "NAIBBE_GRESHKO_RAW": run_k_sig(lines_to_pages(naibbe_lines), "jf", "group", True, args.k_shuf, 174),
        "HOMOPHONIC_H8_WORD_LATIN": run_k_sig(lines_to_pages(hom_lines), "jf", "group", True, args.k_shuf, 174),
        "I603_PLANTS": run_k_sig(lines_to_pages(plants_lines), "jf", "group", True, args.k_shuf, 174),
        "WHEEL_17_LATIN_LINERESET": run_k_sig(lines_to_pages(wh_reset), "jf", "group", True, args.k_shuf, 174),
        "WHEEL_17_LATIN_CONTINUOUS": run_k_sig(lines_to_pages(wh_cont), "jf", "group", True, args.k_shuf, 174),
    }

    exp2 = {
        "ZL_all": run_i534_multiclass(zl_folios, strip_ligatures=False, n_draws=args.i534_draws, seed=534),
        "ZL_nolig": run_i534_multiclass(zl_folios, strip_ligatures=True, n_draws=args.i534_draws, seed=534),
        "IT_all": run_i534_multiclass(it_folios, strip_ligatures=False, n_draws=args.i534_draws, seed=534),
        "IT_nolig": run_i534_multiclass(it_folios, strip_ligatures=True, n_draws=args.i534_draws, seed=534),
    }

    exp3 = {
        "ZL": run_i576_mechanism(zl_folios),
        "IT": run_i576_mechanism(it_folios),
    }

    payload = {
        "parse_stats": {"ZL": zl_stats, "IT": it_stats},
        "exp1_k_sig_99_jf_reproduction_and_controls": exp1_jf,
        "exp1_zero_mi_shuffle_dispersion_jf_canon": shuf_dispersion,
        "exp2_i534_multiclass": exp2,
        "exp3_i576_mechanism": exp3,
    }
    numeric_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()

    out_obj = {
        "meta": {
            "python_hash_seed": os.environ.get("PYTHONHASHSEED", "random"),
            "python_version": sys.version.split()[0],
            "numpy_version": np.__version__,
            "platform": platform.platform(),
            "runtime_s": round(time.time() - t0, 2),
            "numeric_sha256": numeric_sha,
            "sources_sha256_lf": {
                "ZL3b-n.txt": sha256_lf(zl_path),
                "IT2a-n.txt": sha256_lf(it_path),
                "latin_caesar.txt": sha256_lf(latin_path),
                "nathist_output_ciphertext.txt": sha256_lf(naibbe_path),
                "i603_plants.tsv": sha256_lf(plants_path),
            },
        },
        **payload,
    }
    Path(args.out).write_text(json.dumps(out_obj, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"WROTE {args.out} runtime_s={out_obj['meta']['runtime_s']} numeric_sha256={numeric_sha[:16]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
