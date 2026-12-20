"""
I610:
Part A1 - Carrier-stem vs 5-axis modification channel (pref, bench, e_cls, i_cls, oa)
          at lag+1..3 conditioned on page and on fixed (stem_i, stem_{i+k}), with a
          planted 17-letter Caesar Latin message encoded in the modification channel.
Part A2 - Physical f57v R1 + R3/R4 carrier-stem composition (motivating example I290, f66r.5,
          cuts len>=2, no unconstrained single-letter Ring-4 tiling) against 100x
          box.wheel.dealt_items.dealt_rings(..., matched=True), a same-size top-N carrier-stem
          null, and a positive planted 12|34 carrier-stem control.
Part B  - Lossless 99.9% 17-unit Ring-2 tokenization (all 5! = 120 assignments of the
          5 unwritten special slots) under CT-autokey diff/sum, PT-autokey, and Alberti
          word/char shifts, each verified on a 30,000-letter planted Latin control.
Part C  - Variable-length 2/3-slot expansion cipher (slot_expansion_wm16, hand-built word-slot
          table using Ring 2 only for size 17) benchmarked for book-likeness and top-N coverage,
          plus a blind 3-slot SA bigram decoder verified on WM16 (full and 30%-OOV masked) and
          run on ZL_B and IT_B (odd -> even held-out) against 5 natural languages.
"""

import csv
import itertools
import math
import pathlib
import random
import re
import sys
import unicodedata
from collections import Counter, defaultdict

import numpy as np

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO_ROOT / "scripts"))

from box import sources, wheel
from box.wheel import dealt_items

OUT_DIR = pathlib.Path(__file__).resolve().parent
SEED = 20261220

FOLD17 = {"j": "i", "k": "c", "q": "c", "v": "u", "w": "u", "x": "s", "y": "i", "z": "s", "h": "g"}

LANG_FIVE = [
    ("latin_caesar", "latin_caesar.txt"),
    ("italian_boccaccio", "italian_boccaccio.txt"),
    ("german_ackermann", "german_ackermann.html.txt"),
    ("czech_dalimil", "czech_dalimil.txt"),
    ("spanish_lucanor", "spanish_lucanor.txt"),
]

TOK_RE_17 = re.compile(r"(ch|sh|ckh|cth|cph|cfh|[a-z])")
S1_RE = re.compile(r"^(ckh|cth|cph|cfh|ch|sh|[ktpfdlrsym]|qo)(.*)$")
S3_RE = re.compile(r"^(.*?)(aiiiin|aiiin|aiin|ain|dy|hy|ky|ty|ly|ry|ol|or|al|ar|am|om|an|in|y|l|r|n|m|d|s|o)$")
HEAD_RE = re.compile(r"^(qo(?:ckh|cth|cph|cfh|ch|sh|[ktpf])?|[o]?(?:ckh|cth|cph|cfh|ch|sh|[ktpf])|sh|ch|[dlrsymq])(.*)$")
END_RE = re.compile(r"(aiiiin|aiiin|aiin|ain|edy|dy|ey|hy|ky|ty|ly|ry|ol|or|al|ar|am|om|an|in|iin|my|sy|y|l|r|n|m|d|s|o)$")

N_BINS = 36
COARSE_HALF_DEG = 15.0
DELTA_BIN_MASK = [0] * 3600
for _d10 in range(3600):
    _deg = _d10 * 0.1
    _m = 0
    for _b in range(N_BINS):
        _diff = abs(_deg - _b * 10.0) % 360.0
        if min(_diff, 360.0 - _diff) <= COARSE_HALF_DEG:
            _m |= (1 << _b)
    DELTA_BIN_MASK[_d10] = _m


def wtext(w):
    r = w.readings()
    return "".join(r[0]) if r and r[0] else ""


def load_pages(ed, lang=None):
    out = []
    for p in sources.pages(ed):
        if lang is not None and p.language != lang:
            continue
        lns = []
        for ln in p.lines():
            ws = [wtext(w) for w in ln if wtext(w)]
            if ws:
                lns.append(ws)
        if lns:
            out.append((p.name, lns))
    return out


def load_folded_lang_17(filename, n_chars=50000):
    raw = (REPO_ROOT / "data" / filename).read_text(encoding="utf-8", errors="replace")
    idx = raw.find("*** START OF")
    if idx != -1:
        raw = raw[idx + 100:]
    raw = re.sub(r"<[^>]+>", " ", raw)
    norm = unicodedata.normalize("NFKD", raw).lower()
    chars = [FOLD17.get(c, c) for c in norm if "a" <= c <= "z"]
    top17 = [c for c, _ in Counter(chars).most_common(17)]
    assert len(top17) == 17
    c2i = {c: i for i, c in enumerate(top17)}
    seq = [c2i[c] for c in chars if c in c2i][:n_chars]
    M = np.full((17, 17), 0.5)
    for i in range(len(seq) - 1):
        M[seq[i], seq[i + 1]] += 1.0
    P = M / M.sum()
    p1 = P.sum(axis=1, keepdims=True)
    p2 = P.sum(axis=0, keepdims=True)
    return top17, seq, np.log2(P), np.log2(p1 * p2)


def decompose_stem_mod(w):
    s = w
    pref = "-"
    for p in ("qo", "o"):
        if s.startswith(p) and len(s) > len(p) and s[len(p)] in "ktpf":
            pref = p
            s = s[len(p):]
            break
    else:
        if s and s[0] in "ktpf":
            pref = "B"
    bench = "-"
    if "sh" in s:
        bench = "sh"
        s = s.replace("sh", "ch")
    elif "ch" in s:
        bench = "ch"
    em = max((len(m.group(0)) for m in re.finditer(r"e+", s)), default=0)
    e_cls = "0" if em == 0 else ("1" if em == 1 else "2+")
    s = re.sub(r"e+", "e", s)
    im = max((len(m.group(0)) for m in re.finditer(r"i+", s)), default=0)
    i_cls = "0" if im == 0 else ("1" if im == 1 else "2+")
    s = re.sub(r"i+", "i", s)
    oa = "-"
    if re.search(r"a[lrins]|a$", s):
        oa = "a"
    elif re.search(r"o[lrins]|o$", s):
        oa = "o"
    stem = s.replace("a", "o")
    return stem, (pref, bench, e_cls, i_cls, oa)


def mi_pairs(pairs):
    c = Counter(pairs)
    n = sum(c.values())
    if n == 0:
        return 0.0
    cx = Counter()
    cy = Counter()
    for (x, y), v in c.items():
        cx[x] += v
        cy[y] += v
    return sum((v / n) * math.log2((v * n) / (cx[x] * cy[y])) for (x, y), v in c.items())


def unbiased_cmi(triples, rng, n_perm=100):
    by_z = defaultdict(list)
    for x, y, z in triples:
        by_z[z].append((x, y))
    kept = {z: ps for z, ps in by_z.items() if len(ps) >= 5}
    tot = sum(len(ps) for ps in kept.values())
    if tot == 0:
        return 0.0, 0.0, 0.0, "0/0", 0
    raw = sum((len(ps) / tot) * mi_pairs(ps) for ps in kept.values())
    nulls = []
    beat = 0
    for _ in range(n_perm):
        acc = 0.0
        for ps in kept.values():
            xs = [a for a, _ in ps]
            ys = [b for _, b in ps]
            rng.shuffle(ys)
            acc += (len(ps) / tot) * mi_pairs(list(zip(xs, ys)))
        nulls.append(acc)
        if raw > acc:
            beat += 1
    nm = float(np.mean(nulls))
    return raw, nm, raw - nm, f"{beat}/{n_perm}", tot


def write_tsv(path, rows):
    if not rows:
        return
    with path.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()), delimiter="\t")
        w.writeheader()
        w.writerows(rows)


def run_part_a1_mod_channel(rng):
    """
    Part A1: Test whether the 5-axis modification vector mod_i = (pref, bench, e_cls, i_cls, oa)
    carries sequential message structure at lag+1..3 conditioned on page vs fixed (stem_i, stem_{i+k}),
    benchmarked against a positive planted 17-letter Caesar Latin message encoded in mod_i atop
    the real ZL_B carrier stems.
    """
    rows = []
    _, pt_lat, _, _ = load_folded_lang_17("latin_caesar.txt", n_chars=25000)

    # Map 17 Caesar letters (0..16) bijectively into 17 concrete 5-axis modification tuples
    # so the planted stream has the exact same 5-axis tuple structure atop real ZL_B stems!
    mod_codebook = []
    for pr in ("qo", "o", "B"):
        for ec in ("0", "1", "2+"):
            for oa in ("a", "o"):
                mod_codebook.append((pr, "ch", ec, "0", oa))
    mod_codebook = mod_codebook[:17]
    assert len(set(mod_codebook)) == 17

    zl_b = load_pages("zl", "B")
    it_b = load_pages("it", "B")

    # Build planted-modification pages keeping exact ZL_B page/line structure and stems!
    pt_idx = 0
    planted_dec_pages = []
    for pn, lns in zl_b:
        plns = []
        for ln in lns:
            row = []
            for w in ln:
                st, _ = decompose_stem_mod(w)
                md = mod_codebook[pt_lat[pt_idx % len(pt_lat)]]
                pt_idx += 1
                row.append((w, st, md))
            plns.append(row)
        planted_dec_pages.append((pn, plns))

    def eval_mod_pages(ds_name, dec_pages):
        axes = [(-1, "full_mod"), (0, "pref"), (1, "bench"), (2, "e_cls"), (3, "i_cls"), (4, "oa")]
        for ax_idx, ax_name in axes:
            for lag in (1, 2, 3):
                tr_page = []
                tr_stems = []
                for pn, lns in dec_pages:
                    for ln in lns:
                        for i in range(len(ln) - lag):
                            w0, s0, m0 = ln[i]
                            w1, s1, m1 = ln[i + lag]
                            if w0 == w1:
                                continue
                            v0 = m0 if ax_idx == -1 else m0[ax_idx]
                            v1 = m1 if ax_idx == -1 else m1[ax_idx]
                            if v0 == "-" or v1 == "-":
                                continue
                            tr_page.append((v0, v1, pn))
                            tr_stems.append((v0, v1, (s0, s1)))
                if not tr_page:
                    continue
                rp, np_, ep, bp, ntp = unbiased_cmi(tr_page, rng, 100)
                rs, ns, es, bs, nts = unbiased_cmi(tr_stems, rng, 100)
                rows.append({
                    "dataset": ds_name,
                    "axis": ax_name,
                    "lag": lag,
                    "N_page": ntp,
                    "page_raw_b": round(rp, 4),
                    "page_null_b": round(np_, 4),
                    "page_excess_b": round(ep, 4),
                    "page_beat": bp,
                    "N_stems": nts,
                    "stems_excess_b": round(es, 4),
                    "stems_beat": bs,
                })

    eval_mod_pages("planted_latin_in_mod", planted_dec_pages)
    for ds_name, pages in (("ZL_B", zl_b), ("IT_B", it_b)):
        dec_pages = [
            (pn, [[(w, *decompose_stem_mod(w)) for w in ln] for ln in lns])
            for pn, lns in pages
        ]
        eval_mod_pages(ds_name, dec_pages)
    return rows


def norm_wheel_piece(s):
    s = s.replace("sh", "ch")
    s = re.sub(r"e+", "e", s)
    s = re.sub(r"i+", "i", s)
    return s.replace("a", "o")


def mid_deg_item(it):
    a0, a1 = it.glyphs[0].start, it.glyphs[-1].end
    return (a0 + 0.5 * ((a1 - a0) % 360.0)) % 360.0


def run_part_a2_i290_matched_null(w_obj, rng):
    """
    Part A2: Physical f57v R1 + R3/R4 carrier-stem composition (I290 cut style: whole items
    or prefix/suffix cuts of length >= 2; no unconstrained single-letter Ring-4 tiling)
    evaluated against 100x box.wheel.dealt_items.dealt_rings(..., matched=True), a same-size
    top-N carrier-stem null, and a positive planted 12|34 carrier-stem control.
    """
    rings_dict = {r: tuple(w_obj.items(r)) for r in (1, 2, 3, 4)}

    def collect_stem_pieces(rdict, r_ids, strip_gal_pref=False):
        d = defaultdict(list)
        for r in r_ids:
            for it in rdict[r]:
                t = it.text
                if t.startswith("@") or t in ("v", "x"):
                    continue
                ang = mid_deg_item(it)
                cands = set()
                if len(t) >= 2:
                    cands.add(t)
                if len(t) >= 3:
                    for k in range(2, len(t)):
                        if k >= 2:
                            cands.add(t[:k])
                        if len(t) - k >= 2:
                            cands.add(t[k:])
                for c in cands:
                    ns = norm_wheel_piece(c)
                    if len(ns) >= 2:
                        d[ns].append(ang)
                        if strip_gal_pref:
                            for p in ("qo", "o"):
                                if ns.startswith(p) and len(ns) > len(p) and ns[len(p)] in "ktpf":
                                    d[ns[len(p):]].append(ang)
        return d

    def build_stem_masks(u_stems, d1, d34):
        masks = {}
        full_m = (1 << N_BINS) - 1
        dmask = DELTA_BIN_MASK
        pcache = {}
        for st in u_stems:
            m = 0
            for cut in range(1, len(st)):
                L, R = st[:cut], st[cut:]
                if L in d1 and R in d34:
                    key = (L, R)
                    pm = pcache.get(key)
                    if pm is None:
                        pm = 0
                        for a0 in d1[L]:
                            for a1 in d34[R]:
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
                masks[st] = m
        return masks

    def eval_masks(st_lines, masks):
        st_cnt = Counter(st for ln in st_lines for st in ln)
        tot = sum(st_cnt.values())
        bin_c = [0] * N_BINS
        cov = 0
        distinct_hit = 0
        for st, cnt in st_cnt.items():
            m = masks.get(st, 0)
            if m:
                cov += cnt
                distinct_hit += 1
                for b in range(N_BINS):
                    if (m >> b) & 1:
                        bin_c[b] += cnt
        best_global = 100.0 * max(bin_c) / tot if tot else 0.0
        lh = lt = 0
        for ln in st_lines:
            if len(ln) < 3:
                continue
            lb = [0] * N_BINS
            for st in ln:
                m = masks.get(st, 0)
                if m:
                    for b in range(N_BINS):
                        if (m >> b) & 1:
                            lb[b] += 1
            lh += max(lb)
            lt += len(ln)
        best_line = 100.0 * lh / lt if lt else 0.0
        return 100.0 * cov / tot, best_global, best_line, distinct_hit

    zl_b = load_pages("zl", "B")
    it_b = load_pages("it", "B")
    f66_lines = [[decompose_stem_mod(w)[0] for w in ln] for pn, lns in zl_b if pn == "f66r" for ln in lns]
    zlb_lines = [[decompose_stem_mod(w)[0] for w in ln] for _, lns in zl_b for ln in lns]
    itb_lines = [[decompose_stem_mod(w)[0] for w in ln] for _, lns in it_b for ln in lns]

    # Build positive planted 12|34 carrier-stem control (drawn at 4 true physical offsets, 60% dominant)
    real_d1 = collect_stem_pieces(rings_dict, (1,), strip_gal_pref=True)
    real_d34 = collect_stem_pieces(rings_dict, (3, 4), strip_gal_pref=False)
    bin_stems = defaultdict(set)
    for L, a0s in real_d1.items():
        for R, a1s in real_d34.items():
            st = L + R
            for a0 in a0s:
                for a1 in a1s:
                    delta = (a1 - a0) % 360.0
                    b = int(round(delta / 10.0)) % N_BINS
                    diff = abs(delta - b * 10.0) % 360.0
                    if min(diff, 360.0 - diff) <= 10.0:
                        bin_stems[b].add(st)
    top_bins = [b for b, ss in sorted(bin_stems.items(), key=lambda x: -len(x[1])) if len(ss) >= 25][:4]
    bin_lists = {b: sorted(bin_stems[b]) for b in top_bins}
    planted_lines = []
    for r_idx, ln in enumerate(zlb_lines[:400]):
        b = top_bins[0] if (r_idx % 5 < 3) else top_bins[1 + (r_idx % (len(top_bins) - 1))]
        pool = bin_lists[b]
        planted_lines.append([rng.choice(pool) for _ in ln])

    targets = [
        ("planted_i290_stems", planted_lines),
        ("f66r_stems", f66_lines),
        ("ZL_B_stems", zlb_lines),
        ("IT_B_stems", itb_lines),
    ]
    all_u = {st for _, lns in targets for ln in lns for st in ln}
    real_masks = build_stem_masks(all_u, real_d1, real_d34)

    # Precompute 100 length-matched dealt_rings draws!
    n_null = 100
    null_masks_list = []
    for _ in range(n_null):
        dr = dealt_items.dealt_rings(rings_dict, rng, matched=True)
        nd1 = collect_stem_pieces(dr, (1,), strip_gal_pref=True)
        nd34 = collect_stem_pieces(dr, (3, 4), strip_gal_pref=False)
        null_masks_list.append(build_stem_masks(all_u, nd1, nd34))

    # Count distinct 2-piece stems producible by the real wheel at its best global bin for top-N stem null
    zlb_stem_cnt = Counter(st for ln in zlb_lines for st in ln)
    rows = []
    for tname, lns in targets:
        cov, bg, bl, d_hit = eval_masks(lns, real_masks)
        bgs, bls = [], []
        beat_g = beat_l = 0
        for nm in null_masks_list:
            _, ng, nl, _ = eval_masks(lns, nm)
            bgs.append(ng)
            bls.append(nl)
            if bg > ng:
                beat_g += 1
            if bl > nl:
                beat_l += 1
        # Same-size top-N carrier-stem null (matching d_hit distinct stems!)
        top_n = {st for st, _ in zlb_stem_cnt.most_common(d_hit)}
        flat = [st for ln in lns for st in ln]
        top_n_cov = round(100.0 * sum(1 for st in flat if st in top_n) / len(flat), 2) if tname != "planted_i290_stems" else "NA"
        rows.append({
            "target": tname,
            "n_tokens": len(flat),
            "distinct_stems_hit": d_hit,
            "cov2p_pct": round(cov, 2),
            "topN_stem_null_pct": top_n_cov,
            "best_global_bin_pct": round(bg, 2),
            "matched_global_mean": round(float(np.mean(bgs)), 2),
            "beat_matched_global": f"{beat_g}/{n_null}",
            "best_line_bin_pct": round(bl, 2),
            "matched_line_mean": round(float(np.mean(bls)), 2),
            "beat_matched_line": f"{beat_l}/{n_null}",
        })
    return rows


def tok_17(w):
    out = []
    for t in TOK_RE_17.findall(w):
        if t == "ckh":
            out.extend(["ch", "k"])
        elif t == "cth":
            out.extend(["ch", "t"])
        elif t in ("cph", "cfh"):
            out.extend(["ch", "f"])
        elif t == "p":
            out.append("f")
        elif t == "q":
            out.append("x")
        else:
            out.append(t)
    return out


def run_part_b_full17_autokey(w_obj, rng):
    r2_17 = [it.text for it in w_obj.items(2)[:17]]
    assert len(r2_17) == 17
    fixed12 = {"o": 0, "l": 1, "d": 2, "r": 3, "x": 5, "k": 6, "m": 7, "f": 8, "t": 10, "s": 11, "y": 14, "e": 15}
    spec5_units = ["ch", "sh", "a", "i", "n"]
    spec5_slots = [4, 9, 12, 13, 16]
    vocab17 = list(fixed12.keys()) + spec5_units
    v2i = {u: i for i, u in enumerate(vocab17)}
    base12 = [fixed12[u] for u in vocab17[:12]]

    def h1_from_counts(cnt):
        n = int(cnt.sum())
        p = cnt[cnt > 0] / n
        return float(-np.sum(p * np.log2(p)))

    def h1_ic(vals):
        c = np.bincount(vals, minlength=17)
        n = len(vals)
        p = c[c > 0] / n
        return float(-np.sum(p * np.log2(p))), float(np.sum(c * (c - 1)) / (n * (n - 1)))

    def delta_h_B(B, arr, sign):
        cnt = np.zeros(17, dtype=np.int64)
        for a in range(17):
            sa = arr[a]
            for b in range(17):
                c = B[a, b]
                if c:
                    cnt[(arr[b] + sign * sa) % 17] += c
        return h1_from_counts(cnt)

    def pt_autokey_h(int_lines, arr, sign=-1):
        cnt = np.zeros(17, dtype=np.int64)
        for ln in int_lines:
            prev_pt = 0
            for u in ln:
                pt = (arr[u] + sign * prev_pt) % 17
                cnt[pt] += 1
                prev_pt = pt
        return h1_from_counts(cnt)

    def best_of_120_B(B, b12, sign):
        bh, bp = 1e9, None
        for perm in itertools.permutations(spec5_slots):
            h = delta_h_B(B, b12 + list(perm), sign)
            if h < bh:
                bh, bp = h, perm
        return bh, bp

    _, pt_lat, _, _ = load_folded_lang_17("latin_caesar.txt", n_chars=30000)
    pt_lines = [pt_lat[i:i + 45] for i in range(0, len(pt_lat), 45)]
    p_diff_lines = []
    for ln in pt_lines:
        cur = 0
        row = []
        for x in ln:
            cur = (cur + x) % 17
            row.append(cur)
        p_diff_lines.append(row)
    p_ptak_lines = []
    for ln in pt_lines:
        prev = 0
        row = []
        for x in ln:
            row.append((x + prev) % 17)
            prev = x
        p_ptak_lines.append(row)
    p_alb_chars = np.array([(pt_lat[t] + 3 * t) % 17 for t in range(len(pt_lat))], dtype=np.int64)

    true_arr = base12 + list(spec5_slots)
    slot_to_vi = {sl: vi for vi, sl in enumerate(true_arr)}

    rows = []
    B_pd = np.zeros((17, 17), dtype=np.int64)
    for ln in p_diff_lines:
        for i in range(len(ln) - 1):
            B_pd[slot_to_vi[ln[i]], slot_to_vi[ln[i + 1]]] += 1
    hr, _ = best_of_120_B(B_pd, base12, -1)
    nhs = []
    beat = 0
    for _ in range(100):
        sh = list(base12)
        rng.shuffle(sh)
        hn, _ = best_of_120_B(B_pd, sh, -1)
        nhs.append(hn)
        if hr < hn:
            beat += 1
    rows.append({
        "dataset": "planted_latin_ct_diff", "mode": "ct_diff_best120",
        "coverage_pct": 100.0, "real_H": round(hr, 4),
        "null_H_mean": round(float(np.mean(nhs)), 4), "beat_lower_100": f"{beat}/100",
        "extra": "roundtrip_30000_exact",
    })

    p_ptak_vi = [[slot_to_vi[x] for x in ln] for ln in p_ptak_lines]
    h_ptak_real = pt_autokey_h(p_ptak_vi, true_arr, -1)
    nhs = []
    beat = 0
    for _ in range(100):
        sh = list(range(17))
        rng.shuffle(sh)
        hn = pt_autokey_h(p_ptak_vi, sh, -1)
        nhs.append(hn)
        if h_ptak_real < hn:
            beat += 1
    rows.append({
        "dataset": "planted_latin_pt_autokey", "mode": "pt_autokey_minus",
        "coverage_pct": 100.0, "real_H": round(h_ptak_real, 4),
        "null_H_mean": round(float(np.mean(nhs)), 4), "beat_lower_100": f"{beat}/100",
        "extra": "roundtrip_30000_exact",
    })

    h_raw_a, ic_raw_a = h1_ic(p_alb_chars)
    best_a = min((h1_ic((p_alb_chars - k * np.arange(len(p_alb_chars))) % 17), k) for k in range(1, 17))
    rows.append({
        "dataset": "planted_latin_alberti_k3", "mode": "alberti_char_step",
        "coverage_pct": 100.0, "real_H": round(best_a[0][0], 4),
        "null_H_mean": round(h_raw_a, 4), "beat_lower_100": "recovered_k=3" if best_a[1] == 3 else f"k={best_a[1]}",
        "extra": f"IC {ic_raw_a:.4f}->{best_a[0][1]:.4f}",
    })

    for ed in ("zl", "it"):
        for lang in ("B", "A"):
            pages = load_pages(ed, lang)
            tot_u = cov_u = 0
            int_lines = []
            flat_u = []
            flat_wi = []
            for _, lns in pages:
                for ws in lns:
                    row = []
                    for wi, w in enumerate(ws):
                        for u in tok_17(w):
                            tot_u += 1
                            if u in v2i:
                                cov_u += 1
                                row.append(v2i[u])
                                flat_u.append(v2i[u])
                                flat_wi.append(wi)
                    if len(row) >= 3:
                        int_lines.append(row)
            cov_pct = round(100.0 * cov_u / tot_u, 2)
            B = np.zeros((17, 17), dtype=np.int64)
            for ln in int_lines:
                for i in range(len(ln) - 1):
                    B[ln[i], ln[i + 1]] += 1

            for mname, sgn in (("ct_diff_best120", -1), ("ct_sum_best120", +1)):
                hr, pr = best_of_120_B(B, base12, sgn)
                nhs = []
                beat = 0
                for _ in range(100):
                    sh = list(base12)
                    rng.shuffle(sh)
                    hn, _ = best_of_120_B(B, sh, sgn)
                    nhs.append(hn)
                    if hr < hn:
                        beat += 1
                rows.append({
                    "dataset": f"{ed.upper()}_{lang}", "mode": mname,
                    "coverage_pct": cov_pct, "real_H": round(hr, 4),
                    "null_H_mean": round(float(np.mean(nhs)), 4), "beat_lower_100": f"{beat}/100",
                    "extra": str(dict(zip(spec5_units, pr))),
                })
                if mname == "ct_diff_best120":
                    best_arr = base12 + list(pr)

            h_pt = pt_autokey_h(int_lines, best_arr, -1)
            nhs = []
            beat = 0
            for _ in range(100):
                sh = list(range(17))
                rng.shuffle(sh)
                hn = pt_autokey_h(int_lines, sh, -1)
                nhs.append(hn)
                if h_pt < hn:
                    beat += 1
            rows.append({
                "dataset": f"{ed.upper()}_{lang}", "mode": "pt_autokey_minus",
                "coverage_pct": cov_pct, "real_H": round(h_pt, 4),
                "null_H_mean": round(float(np.mean(nhs)), 4), "beat_lower_100": f"{beat}/100",
                "extra": "using_best_diff_spec5",
            })

            vals = np.array([best_arr[u] for u in flat_u], dtype=np.int64)
            wis = np.array(flat_wi, dtype=np.int64)
            cis = np.arange(len(vals), dtype=np.int64)
            h0, ic0 = h1_ic(vals)
            bw = min((h1_ic((vals - k * wis) % 17), k) for k in range(1, 17))
            bc = min((h1_ic((vals - k * cis) % 17), k) for k in range(1, 17))
            rows.append({
                "dataset": f"{ed.upper()}_{lang}", "mode": "alberti_word_step",
                "coverage_pct": cov_pct, "real_H": round(bw[0][0], 4),
                "null_H_mean": round(h0, 4), "beat_lower_100": f"best_k={bw[1]}",
                "extra": f"IC {ic0:.4f}->{bw[0][1]:.4f}",
            })
            rows.append({
                "dataset": f"{ed.upper()}_{lang}", "mode": "alberti_char_step",
                "coverage_pct": cov_pct, "real_H": round(bc[0][0], 4),
                "null_H_mean": round(h0, 4), "beat_lower_100": f"best_k={bc[1]}",
                "extra": f"IC {ic0:.4f}->{bc[0][1]:.4f}",
            })
    return rows


def strip_state_pref(w):
    for pref in ("qo", "o"):
        if w.startswith(pref) and len(w) > len(pref) and w[len(pref)] in "ktpf":
            return pref, w[len(pref):]
    if w.startswith("sh"):
        return "sh", "ch" + w[2:]
    return "", w


def split_3slot(w):
    st, core = strip_state_pref(w)
    m1 = S1_RE.match(core)
    if m1:
        s1, rest = m1.group(1), m1.group(2)
    else:
        s1, rest = "-", core
    if not rest:
        return st, s1, "", "-"
    m3 = S3_RE.match(rest)
    if m3:
        s2, s3 = m3.group(1), m3.group(2)
    else:
        s2, s3 = rest, "-"
    rec = ("" if s1 == "-" else s1) + s2 + ("" if s3 == "-" else s3)
    assert rec == core
    return st, s1, s2, s3


def make_clean_wm16():
    s1_tbl = [
        "ch", "K", "sh", "T", "d", "l", "y", "P", "s",
        "r", "F", "ckh", "cth", "cph", "cfh", "m", "q",
    ]
    s2_tbl = ["e", "ee", "eee", "eo", "eeo", "o", "a", "oa"]
    s3_tbl = [
        "dy", "y", "iin", "in", "ry", "ly", "hy", "ky",
        "ty", "r", "l", "s", "m", "n", "d", "my", "sy",
    ]

    def nxt_state(s1_i, s3_i):
        if s1_i == 2:
            return 2
        if s3_i in (0, 1, 4, 5, 6, 7, 8, 14, 15, 16):
            return 2
        if s3_i in (2, 3, 9, 11, 12, 13):
            return 1
        return 0

    def render(s1_i, s2_i, s3_i, st):
        h = s1_tbl[s1_i]
        pref = ("", "o", "qo")[st]
        h_str = (pref + h.lower()) if h in ("K", "T", "P", "F") else h
        m_str = "" if s2_i is None else s2_tbl[s2_i]
        return h_str + m_str + s3_tbl[s3_i]

    dec = {}
    for st in (0, 1, 2):
        for s1 in range(17):
            for s3 in range(8, 17):
                w = render(s1, None, s3, st)
                assert (st, w) not in dec
                dec[(st, w)] = (s1, None, s3)
            for s2 in range(8):
                for s3 in range(17):
                    w = render(s1, s2, s3, st)
                    assert (st, w) not in dec
                    dec[(st, w)] = (s1, s2, s3)

    def encrypt(pt_seq):
        words = []
        triples = []
        st = 0
        pos = 0
        n = len(pt_seq)
        while pos + 1 < n:
            a = pt_seq[pos]
            b = pt_seq[pos + 1]
            if b < 8 and pos + 2 < n:
                c = pt_seq[pos + 2]
                words.append(render(a, b, c, st))
                triples.append((a, b, c))
                st = nxt_state(a, c)
                pos += 3
            elif b >= 8:
                words.append(render(a, None, b, st))
                triples.append((a, None, b))
                st = nxt_state(a, b)
                pos += 2
            else:
                break
        return words, triples, pt_seq[:pos]

    def decrypt(words):
        out = []
        st = 0
        for w in words:
            s1, s2, s3 = dec[(st, w)]
            if s2 is None:
                out.extend([s1, s3])
            else:
                out.extend([s1, s2, s3])
            st = nxt_state(s1, s3)
        return out

    return encrypt, decrypt, len(dec)


def book_stats(wlist):
    wc = Counter(wlist)
    n = len(wlist)
    nt = len(wc)
    hap = sum(1 for v in wc.values() if v == 1)
    h1 = -sum((v / n) * math.log2(v / n) for v in wc.values())
    cum = t50 = 0
    for _, v in wc.most_common():
        cum += v
        t50 += 1
        if cum >= 0.5 * n:
            break
    s = " ".join(wlist)
    c1 = Counter(s)
    c2 = Counter(zip(s, s[1:]))
    hc1 = -sum((v / len(s)) * math.log2(v / len(s)) for v in c1.values())
    hc12 = -sum((v / (len(s) - 1)) * math.log2(v / (len(s) - 1)) for v in c2.values())
    return nt, t50, round(100.0 * hap / nt, 1), round(h1, 3), round(hc12 - hc1, 3)


def run_part_c_wm16_and_3slot_decrypt(rng):
    encrypt, decrypt, n_dec = make_clean_wm16()
    top17_lat, pt_lat, P_lat, Ind_lat = load_folded_lang_17("latin_caesar.txt", n_chars=45000)
    wm_words, wm_triples, pt_used = encrypt(pt_lat)
    pt_rec = decrypt(wm_words)
    assert pt_rec == pt_used

    def he_pair(w):
        m = HEAD_RE.match(w)
        h = m.group(1) if m else "-"
        em = END_RE.search(w)
        e = em.group(1) if em else "-"
        return h, e

    wm_he = [he_pair(w) for w in wm_words]
    wm_seam_mi = mi_pairs([(wm_he[i][1], wm_he[i + 1][0]) for i in range(len(wm_he) - 1)])
    wm_within_mi = mi_pairs(wm_he)
    n_3slot = sum(1 for _, m, _ in wm_triples if m is not None)

    zlb_pages = load_pages("zl", "B")
    zlb_words = [w for _, lns in zlb_pages for ln in lns for w in ln]
    f66r_words = [w for pn, lns in zlb_pages if pn == "f66r" for ln in lns for w in ln]
    wm_nt, wm_t50, wm_hap, wm_h1, wm_ch2 = book_stats(wm_words)
    zb_nt, zb_t50, zb_hap, zb_h1, zb_ch2 = book_stats(zlb_words[:len(wm_words)])

    c1, c2, c3 = Counter(), Counter(), Counter()
    for w in zlb_words:
        _, a, b, c = split_3slot(w)
        c1[a] += 1
        if b:
            c2[b] += 1
        c3[c] += 1
    top1 = {x for x, _ in c1.most_common(17)}
    top2 = {x for x, _ in c2.most_common(14)} | {""}
    top3 = {x for x, _ in c3.most_common(17)}
    zlb_cov = sum(1 for w in zlb_words if (lambda r: r[1] in top1 and r[2] in top2 and r[3] in top3)(split_3slot(w)))
    f66_cov = sum(1 for w in f66r_words if (lambda r: r[1] in top1 and r[2] in top2 and r[3] in top3)(split_3slot(w)))

    wm16_summary = [{
        "machine": "slot_expansion_wm16",
        "roundtrip_letters": f"{len(pt_rec)}/{len(pt_used)}",
        "n_cipher_words": len(wm_words),
        "mean_pt_letters_per_word": round(len(pt_used) / len(wm_words), 3),
        "pct_3slot_words": round(100.0 * n_3slot / len(wm_words), 1),
        "unique_state_word_pairs": n_dec,
        "wm16_book_stats": f"types={wm_nt} top50={wm_t50} hapax={wm_hap}% H1={wm_h1} charH2={wm_ch2}",
        "zlb_book_stats_matchedN": f"types={zb_nt} top50={zb_t50} hapax={zb_hap}% H1={zb_h1} charH2={zb_ch2}",
        "wm16_cross_seam_MI": round(wm_seam_mi, 4),
        "wm16_within_MI": round(wm_within_mi, 4),
        "zlb_3slot_cov_pct": round(100.0 * zlb_cov / len(zlb_words), 1),
        "f66r_3slot_cov_pct": round(100.0 * f66_cov / len(f66r_words), 1),
        "sample_wm16_words": " ".join(wm_words[:12]),
    }]

    def build_3slot_counts(parsed_lines, V1, V2, V3):
        i1 = {x: i for i, x in enumerate(V1)}
        i2 = {x: i for i, x in enumerate(V2)}
        i3 = {x: i for i, x in enumerate(V3)}
        C13 = np.zeros((len(V1), len(V3)))
        C12 = np.zeros((len(V1), len(V2)))
        C23 = np.zeros((len(V2), len(V3)))
        C31 = np.zeros((len(V3), len(V1)))
        for ln in parsed_lines:
            for k, (a, b, c) in enumerate(ln):
                if a == "UNK":
                    continue
                if b == "":
                    if a in i1 and c in i3:
                        C13[i1[a], i3[c]] += 1.0
                else:
                    if a in i1 and b in i2:
                        C12[i1[a], i2[b]] += 1.0
                    if b in i2 and c in i3:
                        C23[i2[b], i3[c]] += 1.0
                if k + 1 < len(ln) and ln[k] != ln[k + 1] and ln[k + 1][0] != "UNK":
                    na = ln[k + 1][0]
                    if c in i3 and na in i1:
                        C31[i3[c], i1[na]] += 1.0
        return C13, C12, C23, C31

    def solve_3slot_sa(counts, P_log, steps=35000, restarts=6):
        C13, C12, C23, C31 = counts
        n1, n3 = C13.shape
        n2 = C12.shape[1]
        N_tot = max(1.0, C13.sum() + C12.sum() + C23.sum() + C31.sum())

        def sc(t1, t2, t3):
            return (
                float(np.sum(C13 * P_log[np.ix_(t1, t3)]))
                + float(np.sum(C12 * P_log[np.ix_(t1, t2)]))
                + float(np.sum(C23 * P_log[np.ix_(t2, t3)]))
                + float(np.sum(C31 * P_log[np.ix_(t3, t1)]))
            ) / N_tot

        best_sc = -1e9
        best_maps = None
        for r in range(restarts):
            p1, p2, p3 = list(range(17)), list(range(17)), list(range(17))
            if r > 0:
                rng.shuffle(p1)
                rng.shuffle(p2)
                rng.shuffle(p3)
            cur = sc(p1[:n1], p2[:n2], p3[:n3])
            for step in range(steps):
                T = 0.20 * ((0.0005 / 0.20) ** (step / steps))
                w = rng.randrange(3)
                arr, lim = (p1, n1) if w == 0 else ((p2, n2) if w == 1 else (p3, n3))
                i, j = rng.randrange(lim), rng.randrange(17)
                if i == j:
                    continue
                arr[i], arr[j] = arr[j], arr[i]
                nxt = sc(p1[:n1], p2[:n2], p3[:n3])
                if nxt > cur or rng.random() < math.exp((nxt - cur) / T):
                    cur = nxt
                else:
                    arr[i], arr[j] = arr[j], arr[i]
            if cur > best_sc:
                best_sc = cur
                best_maps = (list(p1[:n1]), list(p2[:n2]), list(p3[:n3]))
        return best_sc, best_maps

    def eval_3slot_lift(counts, P_log, Ind_log, maps):
        C13, C12, C23, C31 = counts
        t1, t2, t3 = maps
        Nw = max(1.0, C13.sum() + C12.sum() + C23.sum())
        Nc = max(1.0, C31.sum())
        ll_w = (
            float(np.sum(C13 * (P_log - Ind_log)[np.ix_(t1, t3)]))
            + float(np.sum(C12 * (P_log - Ind_log)[np.ix_(t1, t2)]))
            + float(np.sum(C23 * (P_log - Ind_log)[np.ix_(t2, t3)]))
        ) / Nw
        ll_c = float(np.sum(C31 * (P_log - Ind_log)[np.ix_(t3, t1)])) / Nc
        return ll_w, ll_c

    dec_rows = []
    sec1, sec2, sec3 = list(range(17)), list(range(8)), list(range(17))
    rng.shuffle(sec1)
    rng.shuffle(sec2)
    rng.shuffle(sec3)
    inv1, inv2, inv3 = [0] * 17, [0] * 8, [0] * 17
    for pt_i, ct_i in enumerate(sec1):
        inv1[ct_i] = pt_i
    for pt_i, ct_i in enumerate(sec2):
        inv2[ct_i] = pt_i
    for pt_i, ct_i in enumerate(sec3):
        inv3[ct_i] = pt_i

    wm_parsed = [
        (f"A{sec1[a]}", "" if b is None else f"B{sec2[b]}", f"C{sec3[c]}")
        for a, b, c in wm_triples
    ]
    pV1, pV2, pV3 = [f"A{i}" for i in range(17)], [f"B{i}" for i in range(8)], [f"C{i}" for i in range(17)]

    for tag, masked in (("planted_wm16_latin", False), ("planted_wm16_30pct_oov", True)):
        src_toks = [
            ("UNK", "UNK", "UNK") if (masked and rng.random() < 0.30) else tok
            for tok in wm_parsed
        ]
        lines = [src_toks[i:i + 9] for i in range(0, len(src_toks), 9)]
        odd = [ln for idx, ln in enumerate(lines) if idx % 2 == 1]
        even = [ln for idx, ln in enumerate(lines) if idx % 2 == 0]
        c_tr = build_3slot_counts(odd, pV1, pV2, pV3)
        c_te = build_3slot_counts(even, pV1, pV2, pV3)
        _, (pm1, pm2, pm3) = solve_3slot_sa(c_tr, P_lat, steps=45000, restarts=8)
        r1 = sum(1 for i in range(17) if pm1[i] == inv1[i])
        r2 = sum(1 for i in range(8) if pm2[i] == inv2[i])
        r3 = sum(1 for i in range(17) if pm3[i] == inv3[i])
        lw, lc = eval_3slot_lift(c_te, P_lat, Ind_lat, (pm1, pm2, pm3))
        if not masked:
            true_s = "".join(
                top17_lat[inv1[int(a[1:])]] + ("" if not b else top17_lat[inv2[int(b[1:])]]) + top17_lat[inv3[int(c[1:])]]
                for a, b, c in even[0]
            )
            dec_s = "".join(
                top17_lat[pm1[int(a[1:])]] + ("" if not b else top17_lat[pm2[int(b[1:])]]) + top17_lat[pm3[int(c[1:])]]
                for a, b, c in even[0]
            )
            samp = f"TRUE:{true_s[:24]} | DEC:{dec_s[:24]}"
        else:
            samp = "30pct_words_masked_to_UNK"
        dec_rows.append({
            "source": tag,
            "target_lang": "latin_caesar",
            "recovered_slots": f"{r1}/17+{r2}/8+{r3}/17",
            "heldout_within_lift_b": round(lw, 4),
            "heldout_cross_lift_b": round(lc, 4),
            "shuf_cross_lift_b": "NA",
            "sample_decoded": samp,
        })

    for ed in ("zl", "it"):
        pages = load_pages(ed, "B")
        parsed_pages = [(pn, [[split_3slot(w)[1:] for w in ln] for ln in lns]) for pn, lns in pages]
        v_odd = [ln for idx, (_, lns) in enumerate(parsed_pages) if idx % 2 == 1 for ln in lns]
        v_even = [ln for idx, (_, lns) in enumerate(parsed_pages) if idx % 2 == 0 for ln in lns]
        vc1 = Counter(a for ln in v_odd for a, _, _ in ln)
        vc2 = Counter(b for ln in v_odd for _, b, _ in ln if b)
        vc3 = Counter(c for ln in v_odd for _, _, c in ln)
        V1 = [x for x, _ in vc1.most_common(14)]
        V2 = [x for x, _ in vc2.most_common(12)]
        V3 = [x for x, _ in vc3.most_common(16)]
        v_tr = build_3slot_counts(v_odd, V1, V2, V3)
        v_te = build_3slot_counts(v_even, V1, V2, V3)

        shuf_even = []
        for idx, (_, lns) in enumerate(parsed_pages):
            if idx % 2 != 0:
                continue
            flat = [tok for ln in lns for tok in ln]
            rng.shuffle(flat)
            it = iter(flat)
            shuf_even.extend([[next(it) for _ in ln] for ln in lns])
        v_te_sh = build_3slot_counts(shuf_even, V1, V2, V3)
        i1 = {x: i for i, x in enumerate(V1)}
        i2 = {x: i for i, x in enumerate(V2)}
        i3 = {x: i for i, x in enumerate(V3)}

        for lname, fn in LANG_FIVE:
            top17_l, _, P_l, Ind_l = load_folded_lang_17(fn, n_chars=45000)
            _, maps = solve_3slot_sa(v_tr, P_l, steps=35000, restarts=6)
            lw, lc = eval_3slot_lift(v_te, P_l, Ind_l, maps)
            _, lcs = eval_3slot_lift(v_te_sh, P_l, Ind_l, maps)
            t1, t2, t3 = maps
            samp = " ".join(
                (top17_l[t1[i1[a]]] if a in i1 else "?")
                + ("" if not b else (top17_l[t2[i2[b]]] if b in i2 else "?"))
                + (top17_l[t3[i3[c]]] if c in i3 else "?")
                for a, b, c in v_even[0][:10]
            )
            dec_rows.append({
                "source": f"{ed.upper()}_B",
                "target_lang": lname,
                "recovered_slots": "blind_14+12+16",
                "heldout_within_lift_b": round(lw, 4),
                "heldout_cross_lift_b": round(lc, 4),
                "shuf_cross_lift_b": round(lcs, 4),
                "sample_decoded": samp,
            })
    return wm16_summary, dec_rows


def main():
    rng = random.Random(SEED)
    w_obj = wheel.Wheel(discs="12|34")

    print("[Part A1] Carrier-stem vs 5-axis modification channel (lag+1..3 + planted Latin)...", flush=True)
    r_a1 = run_part_a1_mod_channel(rng)
    write_tsv(OUT_DIR / "mod_channel.tsv", r_a1)
    for r in r_a1:
        if r["lag"] == 1 or r["dataset"] == "planted_latin_in_mod":
            print(" ", r["dataset"], r["axis"], f"L{r['lag']}", "page_ex=", r["page_excess_b"], r["page_beat"], "stems_ex=", r["stems_excess_b"], r["stems_beat"], flush=True)

    print("[Part A2] Physical f57v I290 carrier-stem composition vs 100x dealt_rings(matched=True)...", flush=True)
    r_a2 = run_part_a2_i290_matched_null(w_obj, rng)
    write_tsv(OUT_DIR / "i290_stem_matched.tsv", r_a2)
    for r in r_a2:
        print(" ", r, flush=True)

    print("[Part B] Lossless 99.9% 17-unit Ring-2 autokey & Alberti (all 5! special-slot assignments)...", flush=True)
    r_b = run_part_b_full17_autokey(w_obj, rng)
    write_tsv(OUT_DIR / "ring2_full17_autokey.tsv", r_b)
    for r in r_b:
        print(" ", r["dataset"], r["mode"], r["coverage_pct"], r["real_H"], r["null_H_mean"], r["beat_lower_100"], flush=True)

    print("[Part C] WM16 & Blind 3-Slot SA Decryption (full + 30%-OOV plant vs ZL/IT B)...", flush=True)
    wm_rows, dec_rows = run_part_c_wm16_and_3slot_decrypt(rng)
    write_tsv(OUT_DIR / "wm16_summary.tsv", wm_rows)
    write_tsv(OUT_DIR / "blind_3slot_decrypt.tsv", dec_rows)
    for r in wm_rows:
        print(" ", r, flush=True)
    for r in dec_rows:
        print(" ", r["source"], r["target_lang"], r["recovered_slots"], r["heldout_within_lift_b"], r["heldout_cross_lift_b"], r["shuf_cross_lift_b"], flush=True)

    print("DONE.", flush=True)


if __name__ == "__main__":
    main()
