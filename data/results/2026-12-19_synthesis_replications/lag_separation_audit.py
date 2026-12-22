#!/usr/bin/env python3
"""Lag-separated, edit-purged, and within-folio-controlled Skip-PPMI separation audit.

Tests whether Voynich B (ZL3b-n, IT2a-n) retains a distinct spectral/window signature
relative to the 3 adversarial generators that broke JF_CANON excess_sv_mass > 10:
  - ADV_COPY_MUTATE_W50    (Timm/Schwartz-style copy-and-mutate, window 50)
  - ADV_TOPIC_CACHE_W8     (local 8-word topic cache, resets every 5 lines)
  - ADV_ALBERTI_4REG_LATIN (4-register Alberti cipher, flips every 12 words)
plus:
  - ADV_DOC_TOPIC_MIX_10   (10-topic bag-of-words folio mixture, ZERO sequential order)
  - WITHIN_FOLIO_SHUF_ZL_B (words shuffled strictly within each folio, preserving page topic!)
  - GLOBAL_ZERO_MI_ZL_B    (words shuffled globally across all folios)
  - LATIN_CAESAR_PLAIN_20k, ITALIAN_BOCCACCIO_PLAIN_25k
  - NAIBBE_GRESHKO_RAW, ADV_WHEEL_3RING_LATIN, REF_VOYNICH_BIGRAM_MARKOV

Metrics per corpus (all n_shuf=200, seed=174, canonical lexical tie-breaks):
  1. ex_l1_4_global / k_l1_4_global     : baseline JF_CANON (lags 1-4, global bucket null)
  2. ex_l1_4_folio  / k_l1_4_folio      : lags 1-4, WITHIN-FOLIO bucket null (removes page topic!)
  3. ex_l1_4_strict_noedit              : lags 1-4, ZERO all token pairs with core OR raw edit<=1
                                          (and exact repeats) before PPMI, within-folio bucket null
  4. ex_l8_16_folio / k_l8_16_folio     : mid-range cross-line lags 8-16 within folio (folio null)
  5. ex_l24_40_folio / k_l24_40_folio   : distant lags 24-40 within folio (folio null)
  6. win_repeat_excess                  : exact-repeat & edit<=1 neighbor rates in W=8 and W=50
                                          minus globally shuffled expectation (percentage points)
  7. ex_per_k_global                    : excess_sv_mass / max(1, k_sig_99) (low-rank detector)

License: MIT (clean-room + JF10R/voynich MIT definitions).
Usage: python3 lag_separation_audit.py --data-dir ../.. --out lag_separation_results.json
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

# --- JF10R/voynich (MIT) definitions ---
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


def fast_edit_le1(a: str, b: str) -> bool:
    if a == b:
        return True
    la, lb = len(a), len(b)
    if abs(la - lb) > 1:
        return False
    if la == lb:
        diffs = 0
        for x, y in zip(a, b):
            if x != y:
                diffs += 1
                if diffs > 1:
                    return False
        return True
    # Ensure a is shorter
    if la > lb:
        a, b = b, a
        la, lb = lb, la
    i = j = diffs = 0
    while i < la and j < lb:
        if a[i] == b[j]:
            i += 1
            j += 1
        else:
            diffs += 1
            if diffs > 1:
                return False
            j += 1
    return True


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
            for seg in segs:
                for part in re.split(r"([.,])", seg):
                    if part in (".", ","):
                        continue
                    w = ALT_RE.sub(r"\1", CURLY_RE.sub(r"\1", part)).replace("'", "").strip()
                    if w and "?" not in w and "@" not in w and "<" not in w and ">" not in w:
                        words.append(w)
            if not words:
                continue
            if page not in pages_map:
                order.append(page)
            pages_map[page].append(words)
    even = [{"page": p, "lines": pages_map[p]} for i, p in enumerate(order) if i % 2 == 0]
    odd = [{"page": p, "lines": pages_map[p]} for i, p in enumerate(order) if i % 2 == 1]
    return even, odd


def chunk_lines_to_pages(lines: list[list[str]], lines_per_page: int = 32) -> list[dict]:
    pages = []
    for i in range(0, len(lines), lines_per_page):
        chunk = [ln for ln in lines[i : i + lines_per_page] if ln]
        if chunk:
            pages.append({"page": f"p{i // lines_per_page:03d}", "lines": chunk})
    return pages


def _weighted_picker(counter: Counter[str], rng: random.Random):
    import bisect
    items = [k for k, _ in sorted(counter.items(), key=lambda kv: (-kv[1], kv[0]))]
    tot = sum(counter[k] for k in items)
    cum = []
    acc = 0.0
    for k in items:
        acc += counter[k] / tot
        cum.append(acc)
    def pick() -> str:
        return items[min(len(items) - 1, bisect.bisect_left(cum, rng.random()))]
    return pick


def _slot_mutate(w: str, rng: random.Random) -> str:
    alts = {"e": "ee", "o": "a", "a": "o", "y": "dy", "l": "r", "r": "l", "k": "t", "t": "k", "i": "ii"}
    if len(w) <= 2:
        return w
    idx = rng.randrange(len(w))
    return (w[:idx] + alts.get(w[idx], rng.choice("eoaylrn")) + w[idx + 1:])[:10]


def gen_copy_mutate_w50(even_lines: list[list[str]], page_lens: list[list[int]], seed: int = 301) -> list[dict]:
    rng = random.Random(seed)
    pick_uni = _weighted_picker(Counter(w for ln in even_lines for w in ln), rng)
    buf: list[str] = []
    pages = []
    for pi, pl in enumerate(page_lens):
        lns = []
        for L in pl:
            ln = []
            for _ in range(L):
                if buf and rng.random() < 0.65:
                    src = buf[rng.randrange(max(0, len(buf) - 50), len(buf))]
                    w = _slot_mutate(src, rng) if rng.random() < 0.50 else src
                else:
                    w = pick_uni()
                ln.append(w)
                buf.append(w)
            lns.append(ln)
        pages.append({"page": f"cm{pi:03d}", "lines": lns})
    return pages


def gen_topic_cache_w8(even_lines: list[list[str]], page_lens: list[list[int]], seed: int = 302) -> list[dict]:
    rng = random.Random(seed)
    pick_uni = _weighted_picker(Counter(w for ln in even_lines for w in ln), rng)
    pages = []
    for pi, pl in enumerate(page_lens):
        lns = []
        recent: list[str] = []
        for li, L in enumerate(pl):
            if li % 5 == 0:
                recent = []
            ln = []
            for _ in range(L):
                w = recent[rng.randrange(max(0, len(recent) - 8), len(recent))] if (recent and rng.random() < 0.40) else pick_uni()
                ln.append(w)
                recent.append(w)
            lns.append(ln)
        pages.append({"page": f"tc{pi:03d}", "lines": lns})
    return pages


def gen_doc_topic_mix_10(even_lines: list[list[str]], page_lens: list[list[int]], seed: int = 309) -> list[dict]:
    """10-topic bag-of-words folio mixture (ZERO sequential order inside a page!)."""
    rng = random.Random(seed)
    uni = Counter(w for ln in even_lines for w in ln)
    vocab = [w for w, _ in sorted(uni.items(), key=lambda kv: (-kv[1], kv[0]))]
    # Assign each word a peaked affinity to 1 of 10 topics (realistic Zipf-topic mixture)
    topics = [Counter() for _ in range(10)]
    for w in vocab:
        base = uni[w]
        primary = rng.randrange(10)
        for t in range(10):
            # 6x boost in primary topic, 0.4x background
            wt = max(1, int(round(base * (6.0 if t == primary else 0.4))))
            topics[t][w] = wt
    pickers = [_weighted_picker(tc, rng) for tc in topics]
    pages = []
    for pi, pl in enumerate(page_lens):
        # Mix 1 dominant topic (80%) + 1 secondary (20%) per folio, pure i.i.d. draws
        t1 = pi % 10
        t2 = (pi * 3 + 1) % 10
        lns = [[(pickers[t1]() if rng.random() < 0.80 else pickers[t2]()) for _ in range(L)] for L in pl]
        pages.append({"page": f"tm{pi:03d}", "lines": lns})
    return pages


def gen_alberti_4reg_latin(latin_lines: list[list[str]], seed: int = 307) -> list[dict]:
    rng = random.Random(seed)
    regs_g = ["k", "t", "p", "f"]
    prefs = ["qo", "o", "y", "d", "s", ""]
    ends = ["y", "dy", "aiin", "ain", "ol", "or", "al", "ar", "n", "l", "r"]
    vocab = sorted({w for ln in latin_lines for w in ln})
    maps = []
    for rg in regs_g:
        m = {}
        for idx, w in enumerate(vocab):
            m[w] = prefs[(idx * 3 + len(w)) % len(prefs)] + rg + ("e" if idx % 3 == 0 else ("ee" if idx % 3 == 1 else "a")) + ends[(idx * 7 + ord(w[0])) % len(ends)]
        maps.append(m)
    reg = 0
    wc = 0
    out_lines = []
    for ln in latin_lines:
        enc = []
        for w in ln:
            if wc > 0 and wc % 12 == 0:
                reg = rng.randrange(4)
            enc.append(maps[reg][w])
            wc += 1
        out_lines.append(enc)
    return chunk_lines_to_pages(out_lines, lines_per_page=32)


def gen_wheel_3ring_latin(latin_lines: list[list[str]], seed: int = 306) -> list[dict]:
    rng = random.Random(seed)
    r_pref = ["qo", "o", "y", "d", "s", "ch", "sh", "ok", "ot", "ol", ""]
    r_core = ["k", "t", "ch", "sh", "e", "ee", "a", "o", "ke", "te", "che", "she", "ok", "ot", "ol", "or", "d"]
    r_end = ["y", "dy", "aiin", "ain", "ol", "or", "al", "ar", "ey", "edy", "am", "n", "l"]
    alpha = sorted({ch for ln in latin_lines for w in ln for ch in w})
    ai = {ch: i for i, ch in enumerate(alpha)}
    p_perm, c_perm, e_perm = list(range(11)), list(range(17)), list(range(13))
    rng.shuffle(p_perm); rng.shuffle(c_perm); rng.shuffle(e_perm)
    out_lines = []
    for ln in latin_lines:
        ph1 = ph2 = ph3 = 0
        enc = []
        for w in ln:
            ph1 = (ph1 + ai[w[0]] + 1) % 11
            ph2 = (ph2 + sum(ai[ch] + 1 for ch in w)) % 17
            ph3 = (ph3 + len(w) + ai[w[-1]]) % 13
            enc.append(r_pref[p_perm[ph1]] + r_core[c_perm[ph2]] + r_end[e_perm[ph3]])
        out_lines.append(enc)
    return chunk_lines_to_pages(out_lines, lines_per_page=32)


def gen_voynich_word_bigram_ref(even_lines: list[list[str]], page_lens: list[list[int]], seed: int = 308) -> list[dict]:
    rng = random.Random(seed)
    pick_uni = _weighted_picker(Counter(w for ln in even_lines for w in ln), rng)
    big: dict[str, Counter[str]] = defaultdict(Counter)
    for ln in even_lines:
        for a, b in zip(ln[:-1], ln[1:]):
            big[a][b] += 1
    pick_big = {k: _weighted_picker(v, rng) for k, v in sorted(big.items())}
    pages = []
    for pi, pl in enumerate(page_lens):
        lns = []
        for L in pl:
            w = pick_uni()
            ln = [w]
            for _ in range(L - 1):
                w = pick_big[w]() if w in pick_big else pick_uni()
                ln.append(w)
            lns.append(ln)
        pages.append({"page": f"bg{pi:03d}", "lines": lns})
    return pages


def shuffle_pages(pages: list[dict], within_folio: bool, seed: int = 2026) -> list[dict]:
    rng = random.Random(seed)
    if within_folio:
        out = []
        for pg in pages:
            flat = [w for ln in pg["lines"] for w in ln]
            rng.shuffle(flat)
            lns = []
            pos = 0
            for ln in pg["lines"]:
                L = len(ln)
                lns.append(flat[pos : pos + L])
                pos += L
            out.append({"page": pg["page"], "lines": lns})
        return out
    flat = [w for pg in pages for ln in pg["lines"] for w in ln]
    rng.shuffle(flat)
    out = []
    pos = 0
    for pg in pages:
        lns = []
        for ln in pg["lines"]:
            L = len(ln)
            lns.append(flat[pos : pos + L])
            pos += L
        out.append({"page": pg["page"], "lines": lns})
    return out


# ---------------------------------------------------------------------------
# Generalized fast Skip-PPMI (supports lag bands, strict edit-zeroing, folio null)
# ---------------------------------------------------------------------------
def build_static(top_v: list[str], purge_seam: bool, strict_zero_edit: bool) -> dict:
    n_types = len(top_v)
    clean = [t.replace("|", "").replace("-", "") or "a" for t in top_v]
    cores = [jf_split_parts(t)[1] for t in top_v]
    first_c = [t[0] for t in clean]
    last_c = [t[-1] for t in clean]
    alpha = sorted(set(first_c) | set(last_c))
    a2i = {ch: i for i, ch in enumerate(alpha)}
    f_idx = np.array([a2i[c] for c in first_c], dtype=np.int64)
    l_idx = np.array([a2i[c] for c in last_c], dtype=np.int64)
    edit_mult = np.ones((n_types, n_types), dtype=np.float64)
    for a in range(n_types):
        ca = cores[a]
        for b in range(a + 1, n_types):
            if fast_edit_le1(ca, cores[b]):
                mult = 0.0 if strict_zero_edit else 0.35
                edit_mult[a, b] = mult
                edit_mult[b, a] = mult
    return {
        "n_types": n_types,
        "purge_seam": purge_seam,
        "strict_zero_edit": strict_zero_edit,
        "n_alpha": len(alpha),
        "f_idx": f_idx,
        "l_idx": l_idx,
        "edit_mult": edit_mult,
    }


def eval_lag_band(
    pages: list[dict],
    lag_weights: tuple[tuple[int, float], ...],
    within_folio_null: bool = False,
    strict_zero_edit: bool = False,
    join_lines_within_folio: bool = False,
    n_shuf: int = 200,
    seed: int = 174,
) -> dict:
    rng = random.Random(seed)
    cnt: Counter[str] = Counter()
    parsed_pages: list[list[list[tuple[str, str]]]] = []
    for pg in pages:
        p_segs = []
        if join_lines_within_folio:
            flat_seg = []
            for ln in pg["lines"]:
                for i, w in enumerate(ln):
                    cs = jf_peel_skeleton(w, is_line_first=(i == 0))
                    flat_seg.append((w, cs))
                    cnt[cs] += 1
            if flat_seg:
                p_segs.append(flat_seg)
        else:
            for ln in pg["lines"]:
                seg = []
                for i, w in enumerate(ln):
                    cs = jf_peel_skeleton(w, is_line_first=(i == 0))
                    seg.append((w, cs))
                    cnt[cs] += 1
                if seg:
                    p_segs.append(seg)
        parsed_pages.append(p_segs)

    top_v = [c for c, _ in sorted(cnt.items(), key=lambda kv: (-kv[1], kv[0]))[:160]]
    c2i = {c: i for i, c in enumerate(top_v)}
    n_types = len(top_v)
    static = build_static(top_v, purge_seam=True, strict_zero_edit=strict_zero_edit)

    flat_cids: list[int] = []
    flat_sbs: list[tuple[str, str]] = []
    flat_pg: list[int] = []
    seg_offsets: list[tuple[int, int]] = []
    pos = 0
    for p_i, p_segs in enumerate(parsed_pages):
        for seg in p_segs:
            filt = [(c2i[cs], (first_char_group(w), last_char_group(w))) for w, cs in seg if cs in c2i]
            if len(filt) >= 2:
                seg_offsets.append((pos, len(filt)))
                for cid, sb in filt:
                    flat_cids.append(cid)
                    flat_sbs.append(sb)
                    flat_pg.append(p_i)
                pos += len(filt)

    arr_obs = np.array(flat_cids, dtype=np.int64)
    lags: dict[int, tuple[np.ndarray, np.ndarray]] = {}
    for d_lag, _ in lag_weights:
        xs, ys = [], []
        for off, L in seg_offsets:
            if L > d_lag:
                ra = np.arange(off, off + L - d_lag, dtype=np.int64)
                xs.append(ra)
                ys.append(ra + d_lag)
        lags[d_lag] = (np.concatenate(xs), np.concatenate(ys)) if xs else (np.zeros(0, dtype=np.int64), np.zeros(0, dtype=np.int64))

    def svals(arr: np.ndarray) -> np.ndarray:
        n2 = n_types * n_types
        c_lags = {}
        for d_lag, _ in lag_weights:
            ia, ib = lags[d_lag]
            if ia.size == 0:
                c_lags[d_lag] = np.zeros((n_types, n_types), dtype=np.float64)
                continue
            va, vb = arr[ia], arr[ib]
            mat = np.bincount(va * n_types + vb, minlength=n2).reshape(n_types, n_types).astype(np.float64)
            c_lags[d_lag] = 0.5 * (mat + mat.T)
        if 1 in c_lags and lags[1][0].size > 0:
            ia, ib = lags[1]
            va1, vb1 = arr[ia], arr[ib]
            tot_adj = float(va1.size)
            n_a, f_idx, l_idx = static["n_alpha"], static["f_idx"], static["l_idx"]
            cl, cr = l_idx[va1], f_idx[vb1]
            char_l = np.bincount(cl, minlength=n_a).astype(np.float64) / tot_adj
            char_r = np.bincount(cr, minlength=n_a).astype(np.float64) / tot_adj
            char_lr = np.bincount(cl * n_a + cr, minlength=n_a * n_a).reshape(n_a, n_a).astype(np.float64) / tot_adj
            den = np.outer(char_l, char_r)
            with np.errstate(divide="ignore", invalid="ignore"):
                pl = np.where(den > 0.0, char_lr / den, 0.0)
            lm = np.where(pl > 1.05, pl - 1.0, 0.0)[l_idx[:, None], f_idx[None, :]]
            c1 = c_lags[1] * static["edit_mult"]
            c1_sum = float(c1.sum())
            if c1_sum > 0.0:
                pm = (c1.sum(axis=1) + 1.0) / (c1_sum + n_types)
                c1 = np.maximum(0.0, c1 - 0.35 * (0.5 * (lm + lm.T) * (np.outer(pm, pm) * c1_sum)))
            c_lags[1] = c1
        c_tot = np.zeros((n_types, n_types), dtype=np.float64)
        for d_lag, wt in lag_weights:
            c_tot += wt * (c_lags[d_lag] * static["edit_mult"] if strict_zero_edit else c_lags[d_lag])
        np.fill_diagonal(c_tot, 0.0)
        tm = float(c_tot.sum())
        if tm <= 1e-9:
            return np.zeros(max(1, n_types - 1), dtype=np.float64)
        p_ij = c_tot / tm
        p_i = p_ij.sum(axis=1)
        eps = 0.20 / max(1, n_types * n_types)
        pmi = np.log((p_ij + eps) / (np.outer(p_i, p_i) + eps))
        s_mat = np.maximum(0.0, 0.5 * (pmi + pmi.T))
        return np.linalg.svd(s_mat, compute_uv=False)[: max(1, n_types - 1)]

    sig_obs = svals(arr_obs)
    k_sv = len(sig_obs)

    # Shuffle buckets: global (sb) or strictly within folio (pg, sb)
    b_pos: dict = defaultdict(list)
    b_pool: dict = defaultdict(list)
    for pos_i, (cid, sb, pg_i) in enumerate(zip(flat_cids, flat_sbs, flat_pg)):
        key = (pg_i, sb) if within_folio_null else sb
        b_pos[key].append(pos_i)
        b_pool[key].append(cid)
    keys = sorted(b_pool.keys())
    pos_arrs = {k: np.array(b_pos[k], dtype=np.int64) for k in keys}
    # Skip singleton buckets cleanly
    arr_work = arr_obs.copy()
    multi_keys = [k for k in keys if len(b_pool[k]) > 1]

    sig_nulls = np.zeros((n_shuf, k_sv), dtype=np.float64)
    for s_i in range(n_shuf):
        for k in multi_keys:
            sp = b_pool[k][:]
            rng.shuffle(sp)
            arr_work[pos_arrs[k]] = sp
        sv = svals(arr_work)
        sig_nulls[s_i, : min(k_sv, len(sv))] = sv[: min(k_sv, len(sv))]

    p99 = np.percentile(sig_nulls, 99, axis=0)
    k99 = int(np.sum(sig_obs > p99))
    ex = float(np.sum(np.maximum(0.0, sig_obs - p99)))
    return {
        "n_tok": len(flat_cids),
        "n_pairs_lag0": int(lags[lag_weights[0][0]][0].size),
        "k_sig_99": k99,
        "top20": int(np.sum(sig_obs[:20] > p99[:20])),
        "excess_sv_mass": round(ex, 4),
        "ex_per_k": round(ex / max(1, k99), 4),
    }


def window_repeat_rates(pages: list[dict], window: int, seed: int = 77) -> dict:
    """Measure % of tokens whose exact word or edit<=1 neighbor appeared in previous `window` tokens on same folio."""
    def calc(pgs: list[dict]) -> tuple[float, float]:
        tot = exact_hits = edit1_hits = 0
        for pg in pgs:
            seq = [w for ln in pg["lines"] for w in ln]
            for i, w in enumerate(seq):
                if i == 0:
                    continue
                win = seq[max(0, i - window) : i]
                tot += 1
                if w in win:
                    exact_hits += 1
                    edit1_hits += 1
                elif any(fast_edit_le1(w, prev) for prev in win):
                    edit1_hits += 1
        return (100.0 * exact_hits / max(1, tot), 100.0 * edit1_hits / max(1, tot))

    obs_ex, obs_e1 = calc(pages)
    # Global shuffle baseline (average of 3 draws)
    sh_ex = sh_e1 = 0.0
    for s in range(3):
        ex, e1 = calc(shuffle_pages(pages, within_folio=False, seed=seed + s))
        sh_ex += ex
        sh_e1 += e1
    sh_ex /= 3.0
    sh_e1 /= 3.0
    return {
        "obs_exact_pct": round(obs_ex, 2),
        "null_exact_pct": round(sh_ex, 2),
        "delta_exact_pp": round(obs_ex - sh_ex, 2),
        "obs_edit1_pct": round(obs_e1, 2),
        "null_edit1_pct": round(sh_e1, 2),
        "delta_edit1_pp": round(obs_e1 - sh_e1, 2),
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--data-dir", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--n-shuf", type=int, default=200)
    args = ap.parse_args()

    t0 = time.time()
    dd = Path(args.data_dir)
    zl_ev, zl_od = jf_load_pages(dd / "ZL3b-n.txt", "B")
    it_ev, it_od = jf_load_pages(dd / "IT2a-n.txt", "B")
    zl_full = zl_ev + zl_od
    it_full = it_ev + it_od
    zl_even_lines = [ln for pg in zl_ev for ln in pg["lines"]]
    page_lens = [[len(ln) for ln in pg["lines"]] for pg in zl_full]

    lat_w = [re.sub(r"[^a-z]", "", t.lower()) for t in (dd / "latin_caesar.txt").read_text(encoding="utf-8", errors="replace").split()]
    lat_w = [w for w in lat_w if w][:20000]
    lat_lines = [lat_w[i : i + 9] for i in range(0, len(lat_w), 9) if len(lat_w[i : i + 9]) >= 2]
    ita_w = [re.sub(r"[^a-z]", "", t.lower()) for t in (dd / "italian_boccaccio.txt").read_text(encoding="utf-8", errors="replace").split()]
    ita_w = [w for w in ita_w if w][:25000]
    ita_lines = [ita_w[i : i + 9] for i in range(0, len(ita_w), 9) if len(ita_w[i : i + 9]) >= 2]
    naibbe_lines = [
        [re.sub(r"[^a-z]", "", t.lower()) for t in ln.split() if re.sub(r"[^a-z]", "", t.lower())]
        for ln in (dd / "naibbe" / "encrypted" / "nathist_output_ciphertext.txt").read_text(encoding="utf-8", errors="replace").splitlines()
    ]
    naibbe_lines = [ln for ln in naibbe_lines if len(ln) >= 2]

    corpora = [
        ("ZL_B_full", zl_full),
        ("IT_B_full", it_full),
        ("WITHIN_FOLIO_SHUF_ZL_B", shuffle_pages(zl_full, within_folio=True, seed=2026)),
        ("GLOBAL_ZERO_MI_ZL_B", shuffle_pages(zl_full, within_folio=False, seed=2026)),
        ("LATIN_CAESAR_20k", chunk_lines_to_pages(lat_lines, 32)),
        ("ITALIAN_BOCCACCIO_25k", chunk_lines_to_pages(ita_lines, 32)),
        ("ADV_COPY_MUTATE_W50", gen_copy_mutate_w50(zl_even_lines, page_lens, 301)),
        ("ADV_TOPIC_CACHE_W8", gen_topic_cache_w8(zl_even_lines, page_lens, 302)),
        ("ADV_DOC_TOPIC_MIX_10", gen_doc_topic_mix_10(zl_even_lines, page_lens, 309)),
        ("ADV_ALBERTI_4REG_LATIN", gen_alberti_4reg_latin(lat_lines, 307)),
        ("ADV_WHEEL_3RING_LATIN", gen_wheel_3ring_latin(lat_lines, 306)),
        ("NAIBBE_GRESHKO_RAW", chunk_lines_to_pages(naibbe_lines, 32)),
        ("REF_VOYNICH_BIGRAM", gen_voynich_word_bigram_ref(zl_even_lines, page_lens, 308)),
    ]

    l1_4 = ((1, 0.35), (2, 0.30), (3, 0.20), (4, 0.15))
    l8_16 = ((8, 0.25), (10, 0.25), (12, 0.25), (16, 0.25))
    l24_40 = ((24, 0.25), (28, 0.25), (34, 0.25), (40, 0.25))

    results = {}
    hdr = f"{'Corpus':<24} {'G:l1-4':>11} {'F:l1-4':>11} {'F:NoEd':>11} {'F:l8-16':>11} {'F:l24-40':>11} {'dEx8':>6} {'dE1_8':>6} {'dEx50':>6} {'ex/k':>6}"
    print(hdr, flush=True)
    for name, pgs in corpora:
        r_g = eval_lag_band(pgs, l1_4, within_folio_null=False, strict_zero_edit=False, join_lines_within_folio=False, n_shuf=args.n_shuf, seed=174)
        r_f = eval_lag_band(pgs, l1_4, within_folio_null=True, strict_zero_edit=False, join_lines_within_folio=False, n_shuf=args.n_shuf, seed=174)
        r_ne = eval_lag_band(pgs, l1_4, within_folio_null=True, strict_zero_edit=True, join_lines_within_folio=False, n_shuf=args.n_shuf, seed=174)
        r_m = eval_lag_band(pgs, l8_16, within_folio_null=True, strict_zero_edit=False, join_lines_within_folio=True, n_shuf=args.n_shuf, seed=174)
        r_d = eval_lag_band(pgs, l24_40, within_folio_null=True, strict_zero_edit=False, join_lines_within_folio=True, n_shuf=args.n_shuf, seed=174)
        w8 = window_repeat_rates(pgs, 8, seed=77)
        w50 = window_repeat_rates(pgs, 50, seed=88)
        results[name] = {
            "global_l1_4": r_g,
            "folio_l1_4": r_f,
            "folio_l1_4_no_edit1": r_ne,
            "folio_l8_16": r_m,
            "folio_l24_40": r_d,
            "win8_repeat": w8,
            "win50_repeat": w50,
        }
        print(
            f"{name:<24} "
            f"{r_g['excess_sv_mass']:5.2f}({r_g['k_sig_99']:3d}) "
            f"{r_f['excess_sv_mass']:5.2f}({r_f['k_sig_99']:3d}) "
            f"{r_ne['excess_sv_mass']:5.2f}({r_ne['k_sig_99']:3d}) "
            f"{r_m['excess_sv_mass']:5.2f}({r_m['k_sig_99']:3d}) "
            f"{r_d['excess_sv_mass']:5.2f}({r_d['k_sig_99']:3d}) "
            f"{w8['delta_exact_pp']:+6.2f} {w8['delta_edit1_pp']:+6.2f} {w50['delta_exact_pp']:+6.2f} {r_g['ex_per_k']:6.2f}",
            flush=True,
        )

    num_sha = hashlib.sha256(json.dumps(results, sort_keys=True).encode("utf-8")).hexdigest()
    out_obj = {
        "meta": {
            "python_hash_seed": os.environ.get("PYTHONHASHSEED", "random"),
            "python_version": sys.version.split()[0],
            "numpy_version": np.__version__,
            "platform": platform.platform(),
            "n_shuf": args.n_shuf,
            "runtime_s": round(time.time() - t0, 2),
            "numeric_sha256": num_sha,
            "sources_sha256_lf": {
                "ZL3b-n.txt": sha256_lf(dd / "ZL3b-n.txt"),
                "IT2a-n.txt": sha256_lf(dd / "IT2a-n.txt"),
                "latin_caesar.txt": sha256_lf(dd / "latin_caesar.txt"),
                "italian_boccaccio.txt": sha256_lf(dd / "italian_boccaccio.txt"),
                "nathist_output_ciphertext.txt": sha256_lf(dd / "naibbe" / "encrypted" / "nathist_output_ciphertext.txt"),
            },
        },
        "results": results,
    }
    Path(args.out).write_text(json.dumps(out_obj, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"\nWROTE {args.out} runtime_s={out_obj['meta']['runtime_s']} numeric_sha256={num_sha[:16]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
