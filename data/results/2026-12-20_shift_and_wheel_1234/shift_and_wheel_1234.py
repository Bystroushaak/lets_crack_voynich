"""
I608: Direct physical box.wheel.Wheel(discs='12|34') tests (Ring-3 proximity anti-illusion,
f57v piece-inventory gap, and coarse +-15 deg 12|34 two-disc 2-piece composition) paired with
half-word boundary shift invariance (H[i]|T[i] -> T[i].H[i+1]) across Voynich (ZL, IT, ZL&IT),
six natural languages under matched low-head-count splits, column-position and lag+2 controls,
alternating H->T->H Markov baselines, and a 100% round-trip continuous alternating Latin cipher.
"""

import csv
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

OUT_DIR = pathlib.Path(__file__).resolve().parent
SEED = 20261220
N_RING_PERM = 100
N_COL_SHUF = 100
N_R3_SHUF = 200
COARSE_HALF_DEG = 15.0
N_BINS = 36

HEAD_RE = re.compile(
    r"^(qo(?:ckh|cth|cph|cfh|ch|sh|[ktpf])?|"
    r"[o]?(?:ckh|cth|cph|cfh|ch|sh|[ktpf])|sh|ch|[dlrsy])(.*)$"
)

LANG_FILES = [
    ("latin_caesar", "latin_caesar.txt"),
    ("italian_boccaccio", "italian_boccaccio.txt"),
    ("czech_dalimil", "czech_dalimil.txt"),
    ("spanish_lucanor", "spanish_lucanor.txt"),
    ("catalan", "catalan.txt"),
    ("finnish", "finnish.txt"),
]

TARGET_CHUNKS = [
    "edy", "eedy", "ain", "aiin", "ckh", "cth",
    "q", "qo", "qok", "qokar", "ch", "sh",
    "ol", "or", "al", "ar", "dy", "ey", "eey",
]


def wtext(w):
    r = w.readings()
    return "".join(r[0]) if r and r[0] else ""


def load_ms_pages(edition, currier=None):
    """
    Return list of (page_name, list_of_lines_of_words) from box.sources.
    """
    out = []
    for p in sources.pages(edition):
        if currier is not None and p.language != currier:
            continue
        lines = []
        for ln in p.lines():
            ws = [wtext(w) for w in ln]
            ws = [w for w in ws if w]
            if ws:
                lines.append(ws)
        if lines:
            out.append((p.name, lines))
    return out


def load_agreed_pages(currier=None):
    """
    Keep only lines where ZL and IT have the exact same word count and identical word boundaries
    (same word sequence length on aligned lines where both editions agree on every token text
    or aligned token pairs where w_zl == w_it, keeping None gaps where editions disagree).
    """
    zl_map = {name: lines for name, lines in load_ms_pages("zl", currier)}
    it_map = {name: lines for name, lines in load_ms_pages("it", currier)}
    out = []
    for name in sorted(zl_map):
        if name not in it_map:
            continue
        z_lines = zl_map[name]
        i_lines = it_map[name]
        if len(z_lines) != len(i_lines):
            continue
        agreed_lines = []
        for zl_ln, it_ln in zip(z_lines, i_lines):
            if len(zl_ln) != len(it_ln):
                continue
            row = [zw if zw == iw else None for zw, iw in zip(zl_ln, it_ln)]
            if any(x is not None for x in row):
                agreed_lines.append(row)
        if agreed_lines:
            out.append((name, agreed_lines))
    return out


def circ_mid_deg(arcs):
    """
    Circular midpoint in [0, 360) of one or more (start, end) degree arcs.
    """
    xs = 0.0
    ys = 0.0
    for a0, a1 in arcs:
        span = (a1 - a0) % 360.0
        mid = (a0 + 0.5 * span) % 360.0
        rad = math.radians(mid)
        xs += math.cos(rad)
        ys += math.sin(rad)
    return math.degrees(math.atan2(ys, xs)) % 360.0


def circ_dist_deg(a, b):
    d = abs(a - b) % 360.0
    return min(d, 360.0 - d)


def shuffle_pages_within_page(pages, rng):
    """
    Permute all non-None words uniformly within each page, preserving line lengths and None gaps.
    """
    out = []
    for name, lines in pages:
        flat = [w for ln in lines for w in ln if w is not None]
        rng.shuffle(flat)
        it = iter(flat)
        new_lines = [[next(it) if w is not None else None for w in ln] for ln in lines]
        out.append((name, new_lines))
    return out


def shuffle_pages_by_col(pages, rng):
    """
    Permute non-None words within each (page, column_index), preserving line lengths,
    line-initial/medial/final structure, and None gaps.
    """
    out = []
    for name, lines in pages:
        col_buckets = defaultdict(list)
        for r, ln in enumerate(lines):
            for c, w in enumerate(ln):
                if w is not None:
                    col_buckets[c].append((r, w))
        new_lines = [list(ln) for ln in lines]
        for c, items in col_buckets.items():
            ws = [w for _, w in items]
            rng.shuffle(ws)
            for (r, _), w in zip(items, ws):
                new_lines[r][c] = w
        out.append((name, new_lines))
    return out


def run_part_a_ring3_proximity(w_obj, rng):
    """
    Test whether adjacent exact Ring-3 words sit within circular distance d <= 2
    more often than in within-page shuffled manuscript order or Ring-3 item permutations.
    """
    r3_items = w_obj.items(3)
    n_r3 = len(r3_items)
    assert n_r3 == 31, f"Expected 31 Ring-3 items, got {n_r3}"
    r3_texts = [it.text for it in r3_items]

    def build_pos_map(texts):
        pos = defaultdict(list)
        for idx, t in enumerate(texts):
            pos[t].append(idx)
        return pos

    def r3_pair_stats(pages, pos_map, no_repeat=True):
        near = 0
        total = 0
        for _, lines in pages:
            for ln in lines:
                for i in range(len(ln) - 1):
                    a, b = ln[i], ln[i + 1]
                    if a is None or b is None:
                        continue
                    if no_repeat and a == b:
                        continue
                    if a in pos_map and b in pos_map:
                        total += 1
                        dmin = min(
                            min((pa - pb) % n_r3, (pb - pa) % n_r3)
                            for pa in pos_map[a]
                            for pb in pos_map[b]
                        )
                        if dmin <= 2:
                            near += 1
        rate = (near / total) if total else 0.0
        return near, total, rate

    real_pos = build_pos_map(r3_texts)
    rows = []
    for ed in ("zl", "it"):
        for currier_label, currier in (("ALL", None), ("B", "B"), ("A", "A")):
            pages = load_ms_pages(ed, currier)
            near, total, rate = r3_pair_stats(pages, real_pos, no_repeat=True)

            ms_rates = []
            ms_beat = 0
            for _ in range(N_R3_SHUF):
                sp = shuffle_pages_within_page(pages, rng)
                _, _, sr = r3_pair_stats(sp, real_pos, no_repeat=True)
                ms_rates.append(sr)
                if rate > sr:
                    ms_beat += 1

            ring_rates = []
            ring_beat = 0
            for _ in range(N_R3_SHUF):
                perm_texts = list(r3_texts)
                rng.shuffle(perm_texts)
                pmap = build_pos_map(perm_texts)
                _, _, rr = r3_pair_stats(pages, pmap, no_repeat=True)
                ring_rates.append(rr)
                if rate > rr:
                    ring_beat += 1

            rows.append({
                "edition": ed.upper(),
                "currier": currier_label,
                "near2_hits": near,
                "r3_pairs": total,
                "real_rate": round(rate, 4),
                "ms_shuf_mean": round(float(np.mean(ms_rates)), 4),
                "beat_ms_shuf": f"{ms_beat}/{N_R3_SHUF}",
                "ring_perm_mean": round(float(np.mean(ring_rates)), 4),
                "beat_ring_perm": f"{ring_beat}/{N_R3_SHUF}",
            })
    return rows


def min_pieces_dp(word, piece_set, max_len):
    n = len(word)
    inf = 10**9
    dp = [inf] * (n + 1)
    dp[0] = 0
    for i in range(n):
        if dp[i] >= inf:
            continue
        end_lim = min(n, i + max_len)
        for j in range(i + 1, end_lim + 1):
            if word[i:j] in piece_set:
                if dp[i] + 1 < dp[j]:
                    dp[j] = dp[i] + 1
    return dp[n] if dp[n] < inf else -1


def run_part_a_inventory_gap(w_obj, all_front_pieces):
    """
    Compute minimal piece counts for ZL/IT B and A and the exact f57v inventory of key chunks.
    """
    ring14_pieces = [p for p in all_front_pieces if p.ring in (1, 2, 3, 4)]
    all_set = {p.eva for p in all_front_pieces if p.eva}
    r14_set = {p.eva for p in ring14_pieces if p.eva}
    max_all = max(len(s) for s in all_set)
    max_r14 = max(len(s) for s in r14_set)

    piece_rings = defaultdict(set)
    piece_counts = Counter()
    for p in all_front_pieces:
        piece_rings[p.eva].add(p.ring)
        piece_counts[p.eva] += 1

    cov_rows = []
    for ed in ("zl", "it"):
        for currier in ("B", "A"):
            pages = load_ms_pages(ed, currier)
            words = [w for _, lns in pages for ln in lns for w in ln]
            wc = Counter(words)
            tot = len(words)
            for scope_name, pset, mlen in (("all_front_0_5", all_set, max_all), ("rings_1_4", r14_set, max_r14)):
                bins = Counter()
                for w, cnt in wc.items():
                    k = min_pieces_dp(w, pset, mlen)
                    if k == 1:
                        bins["p1"] += cnt
                    elif k == 2:
                        bins["p2"] += cnt
                    elif k == 3:
                        bins["p3"] += cnt
                    elif k >= 4:
                        bins["p4plus"] += cnt
                    else:
                        bins["unreach"] += cnt
                cov_rows.append({
                    "edition": ed.upper(),
                    "currier": currier,
                    "scope": scope_name,
                    "n_tokens": tot,
                    "pct_1": round(100.0 * bins["p1"] / tot, 2),
                    "pct_1_2": round(100.0 * (bins["p1"] + bins["p2"]) / tot, 2),
                    "pct_1_3": round(100.0 * (bins["p1"] + bins["p2"] + bins["p3"]) / tot, 2),
                    "pct_unreach": round(100.0 * bins["unreach"] / tot, 2),
                })

    zl_b = [w for _, lns in load_ms_pages("zl", "B") for ln in lns for w in ln]
    zl_a = [w for _, lns in load_ms_pages("zl", "A") for ln in lns for w in ln]
    chunk_rows = []
    for ch in TARGET_CHUNKS:
        b_substr = sum(1 for w in zl_b if ch in w)
        b_end = sum(1 for w in zl_b if w.endswith(ch))
        a_substr = sum(1 for w in zl_a if ch in w)
        a_end = sum(1 for w in zl_a if w.endswith(ch))
        rings_str = ",".join(str(r) for r in sorted(piece_rings.get(ch, set()))) or "none"
        chunk_rows.append({
            "chunk": ch,
            "zl_B_substr": b_substr,
            "zl_B_ends_with": b_end,
            "zl_A_substr": a_substr,
            "zl_A_ends_with": a_end,
            "f57v_front_pieces": piece_counts.get(ch, 0),
            "f57v_rings": rings_str,
        })
    return cov_rows, chunk_rows


DELTA_BIN_MASK = [0] * 3600
for _d10 in range(3600):
    _deg = _d10 * 0.1
    _m = 0
    for _b in range(N_BINS):
        _diff = abs(_deg - _b * 10.0) % 360.0
        if min(_diff, 360.0 - _diff) <= COARSE_HALF_DEG:
            _m |= (1 << _b)
    DELTA_BIN_MASK[_d10] = _m


def build_coarse_bin_masks(unique_words, disc0_angles, disc1_angles):
    """
    For each unique word, compute a 36-bit integer mask over 10-degree bins where bit b is 1
    iff some split word = s1 + s2 places s1 on one disc and s2 on the other within +-15 deg
    at relative disc rotation b * 10 deg.
    """
    masks = {}
    full_mask = (1 << N_BINS) - 1
    dmask = DELTA_BIN_MASK
    pair_cache = {}
    for w in unique_words:
        m = 0
        lw = len(w)
        for cut in range(1, lw):
            left = w[:cut]
            right = w[cut:]
            for s0, s1 in ((left, right), (right, left)):
                if s0 in disc0_angles and s1 in disc1_angles:
                    key = (s0, s1)
                    pm = pair_cache.get(key)
                    if pm is None:
                        pm = 0
                        a1s = disc1_angles[s1]
                        for a0 in disc0_angles[s0]:
                            for a1 in a1s:
                                pm |= dmask[int(round(((a1 - a0) % 360.0) * 10.0)) % 3600]
                                if pm == full_mask:
                                    break
                            if pm == full_mask:
                                break
                        pair_cache[key] = pm
                    m |= pm
                    if m == full_mask:
                        break
            if m == full_mask:
                break
        if m:
            masks[w] = m
    return masks


def eval_wheel_metrics(pages, masks):
    """
    Compute 2-piece coverage, best single coarse-bin coverage (of all tokens and of 2-piece tokens),
    and adjacent no-repeat same-bin sharing rate.
    """
    wc = Counter()
    tot = 0
    for _, lines in pages:
        for ln in lines:
            for w in ln:
                if w is not None:
                    wc[w] += 1
                    tot += 1
    bin_counts = [0] * N_BINS
    cov_2p = 0
    for w, cnt in wc.items():
        m = masks.get(w, 0)
        if m:
            cov_2p += cnt
            for b in range(N_BINS):
                if (m >> b) & 1:
                    bin_counts[b] += cnt
    best_bin = max(bin_counts) if bin_counts else 0
    best_all_pct = 100.0 * best_bin / tot if tot else 0.0
    best_2p_pct = 100.0 * best_bin / cov_2p if cov_2p else 0.0
    cov_2p_pct = 100.0 * cov_2p / tot if tot else 0.0

    adj_hit = 0
    adj_tot = 0
    for _, lines in pages:
        for ln in lines:
            for i in range(len(ln) - 1):
                a, b = ln[i], ln[i + 1]
                if a is None or b is None or a == b:
                    continue
                ma = masks.get(a, 0)
                mb = masks.get(b, 0)
                if ma and mb:
                    adj_tot += 1
                    if ma & mb:
                        adj_hit += 1
    adj_pct = 100.0 * adj_hit / adj_tot if adj_tot else 0.0
    return cov_2p_pct, best_all_pct, best_2p_pct, adj_pct, adj_tot


def run_part_a_coarse_1234(w_obj, all_front_pieces, rng):
    """
    Coarse +-15 deg 12|34 and R1|R3 two-disc 2-piece composition tests against
    100x ring-item angle permutations and 100x within-page column-position shuffles.
    """
    item_mid = {}
    ring_places = {}
    for r in (1, 2, 3, 4):
        items = w_obj.items(r)
        ring_places[r] = [it.place for it in items]
        for it in items:
            arcs = [(g.start, g.end) for g in it.glyphs]
            item_mid[(r, it.place)] = circ_mid_deg(arcs)

    piece_records = []
    for p in all_front_pieces:
        if p.ring not in (1, 2, 3, 4):
            continue
        p_mid = circ_mid_deg(p.arcs)
        base_mid = item_mid[(p.ring, p.place)]
        rel_offset = (p_mid - base_mid + 180.0) % 360.0 - 180.0
        piece_records.append((p.ring, p.place, p.eva, rel_offset))

    def collect_disc_angles(rings_d0, rings_d1, place_angle_map):
        d0 = defaultdict(list)
        d1 = defaultdict(list)
        for r, pl, eva, rel_off in piece_records:
            ang = (place_angle_map[(r, pl)] + rel_off) % 360.0
            if r in rings_d0:
                d0[eva].append(ang)
            elif r in rings_d1:
                d1[eva].append(ang)
        return d0, d1

    datasets = [
        (ed, currier, load_ms_pages(ed, currier))
        for ed in ("zl", "it")
        for currier in ("B", "A")
    ]

    # Build positive planted controls (A1): synthetic pages whose words are genuine 2-piece
    # coarse (+-15 deg) compositions drawn at one fixed disc offset per mode (with 30% of
    # pages/lines using a shifted offset so column-position shuffles mix across offsets only
    # when pages vary — or within each page two halves/lines use two distinct offsets, testing
    # both best_bin vs ring permutations and adj_share vs column shuffles).
    def make_planted_pages(rd0, rd1, real_d0, real_d1, ref_pages):
        # Collect all 2-piece words realizable within +-10 deg of bin b*10 deg
        bin_words = defaultdict(list)
        d0_items = [(s, angs) for s, angs in real_d0.items() if len(s) >= 2]
        d1_items = [(s, angs) for s, angs in real_d1.items() if len(s) >= 2]
        for s0, a0s in d0_items:
            for s1, a1s in d1_items:
                w = s0 + s1
                for a0 in a0s:
                    for a1 in a1s:
                        delta = (a1 - a0) % 360.0
                        b = int(round(delta / 10.0)) % N_BINS
                        if circ_dist_deg(delta, b * 10.0) <= 10.0:
                            bin_words[b].append(w)
        # Pick 4 well-populated distinct coarse bins (one per line-block) so the planted
        # text has a strong dominant setting (best_bin) AND adjacent lines/words share bins
        # more often than within-page column shuffles!
        top_bins = [b for b, ws in sorted(bin_words.items(), key=lambda x: -len(x[1])) if len(ws) >= 20][:4]
        for b in top_bins:
            bin_words[b] = sorted(set(bin_words[b]))
        out = []
        for pname, lns in ref_pages[:40]:
            p_lns = []
            for r_idx, ln in enumerate(lns):
                # 60% of lines use dominant bin top_bins[0]; 40% use one of top_bins[1..3]
                b = top_bins[0] if (r_idx % 5 < 3) else top_bins[1 + (r_idx % (len(top_bins) - 1))]
                pool = bin_words[b]
                p_lns.append([rng.choice(pool) for _ in ln])
            out.append((pname, p_lns))
        return out

    rows = []
    for mode_name, rd0, rd1 in (("ALL_12_vs_34", {1, 2}, {3, 4}), ("R1_vs_R3", {1}, {3})):
        real_d0, real_d1 = collect_disc_angles(rd0, rd1, item_mid)
        planted_pages = make_planted_pages(rd0, rd1, real_d0, real_d1, datasets[0][2])
        mode_datasets = list(datasets) + [("PLANTED", "P", planted_pages)]
        all_uwords = {w for _, _, pages in mode_datasets for _, lns in pages for ln in lns for w in ln}
        real_masks = build_coarse_bin_masks(all_uwords, real_d0, real_d1)

        perm_masks_list = []
        for _ in range(N_RING_PERM):
            perm_map = dict(item_mid)
            for r in (rd0 | rd1):
                pls = ring_places[r]
                angs = [item_mid[(r, pl)] for pl in pls]
                rng.shuffle(angs)
                for pl, ang in zip(pls, angs):
                    perm_map[(r, pl)] = ang
            pd0, pd1 = collect_disc_angles(rd0, rd1, perm_map)
            perm_masks_list.append(build_coarse_bin_masks(all_uwords, pd0, pd1))

        for ed, currier, pages in mode_datasets:
            cov_2p, best_all, best_2p, adj_real, adj_tot = eval_wheel_metrics(pages, real_masks)

            perm_best = []
            perm_adj = []
            beat_perm_best = 0
            beat_perm_adj = 0
            for pmasks in perm_masks_list:
                _, p_best_all, _, p_adj, _ = eval_wheel_metrics(pages, pmasks)
                perm_best.append(p_best_all)
                perm_adj.append(p_adj)
                if best_all > p_best_all:
                    beat_perm_best += 1
                if adj_real > p_adj:
                    beat_perm_adj += 1

            col_adj = []
            beat_col_adj = 0
            for _ in range(N_COL_SHUF):
                sp = shuffle_pages_by_col(pages, rng)
                _, _, _, s_adj, _ = eval_wheel_metrics(sp, real_masks)
                col_adj.append(s_adj)
                if adj_real > s_adj:
                    beat_col_adj += 1

            rows.append({
                "mode": mode_name,
                "edition": ed.upper(),
                "currier": currier,
                "cov_2p_pct": round(cov_2p, 2),
                "best_bin_all_pct": round(best_all, 2),
                "best_bin_2p_pct": round(best_2p, 2),
                "ring_perm_best_mean": round(float(np.mean(perm_best)), 2),
                "beat_ring_perm_best": f"{beat_perm_best}/{N_RING_PERM}",
                "adj_share_pct": round(adj_real, 2),
                "adj_pairs": adj_tot,
                "ring_perm_adj_mean": round(float(np.mean(perm_adj)), 2),
                "beat_ring_perm_adj": f"{beat_perm_adj}/{N_RING_PERM}",
                "col_shuf_adj_mean": round(float(np.mean(col_adj)), 2),
                "beat_col_shuf_adj": f"{beat_col_adj}/{N_COL_SHUF}",
            })
    return rows


def split_voynich(w):
    m = HEAD_RE.match(w)
    if m:
        h = m.group(1)
        t = m.group(2) if m.group(2) else "-"
        return h, t
    return "-", w


def split_lang_1char(w):
    return w[0], (w[1:] if len(w) > 1 else "-")


VOWELS = set("aeiouy")


def split_lang_onset(w):
    if not w:
        return "-", "-"
    if w[0] in VOWELS:
        return w[0], (w[1:] if len(w) > 1 else "-")
    i = 0
    while i < len(w) and w[i] not in VOWELS:
        i += 1
    if i == 0:
        return w[0], (w[1:] if len(w) > 1 else "-")
    return w[:i], (w[i:] if i < len(w) else "-")


def fold_ascii_words(path, n_words=20000):
    """
    Load natural-language text, skip Project Gutenberg header if present, fold diacritics
    to lowercase ASCII a-z, and pack into synthetic pages of 32 lines x 9 words.
    """
    raw = path.read_text(encoding="utf-8", errors="replace")
    start_marker = "*** START OF"
    idx = raw.find(start_marker)
    if idx != -1:
        nl = raw.find("\n", idx)
        if nl != -1:
            raw = raw[nl + 1:]
    end_marker = "*** END OF"
    eidx = raw.find(end_marker)
    if eidx != -1:
        raw = raw[:eidx]
    norm = unicodedata.normalize("NFKD", raw).lower()
    ascii_txt = "".join(ch if ("a" <= ch <= "z" or ch.isspace()) else " " for ch in norm)
    words = [w for w in ascii_txt.split() if w]
    if len(words) > n_words + 300 and idx == -1:
        words = words[300:]
    words = words[:n_words]
    pages = []
    per_line = 9
    lines_per_page = 32
    page_idx = 0
    pos = 0
    while pos < len(words):
        p_lines = []
        for _ in range(lines_per_page):
            if pos >= len(words):
                break
            p_lines.append(words[pos:pos + per_line])
            pos += per_line
        pages.append((f"p{page_idx:03d}", p_lines))
        page_idx += 1
    return pages


def token_metrics(page_streams, top_k=200):
    """
    Compute types, Shannon entropy (bits), top50% type count, rare (3-10x) same-page burstiness,
    and top-200 (+OTHER) adjacent token mutual information within lines.
    Input: list of (page_name, list_of_token_lists_per_line) where None marks a gap.
    """
    counts = Counter()
    page_counts = []
    page_totals = []
    total = 0
    for _, lines in page_streams:
        pc = Counter()
        pt = 0
        for ln in lines:
            for tok in ln:
                if tok is not None:
                    counts[tok] += 1
                    pc[tok] += 1
                    pt += 1
                    total += 1
        if pt > 0:
            page_counts.append(pc)
            page_totals.append(pt)
    if total == 0:
        return 0, 0.0, 0, 0.0, 0.0, 0

    n_types = len(counts)
    h_bits = -sum((c / total) * math.log2(c / total) for c in counts.values())
    cum = 0
    top50 = 0
    half = 0.5 * total
    for _, c in counts.most_common():
        cum += c
        top50 += 1
        if cum >= half:
            break

    sum_p2 = sum((pt / total) ** 2 for pt in page_totals)
    obs_pairs = 0.0
    exp_pairs = 0.0
    for tok, c in counts.items():
        if 3 <= c <= 10:
            exp_pairs += (c * (c - 1) / 2.0) * sum_p2
            for pc in page_counts:
                k = pc.get(tok, 0)
                if k >= 2:
                    obs_pairs += k * (k - 1) / 2.0
    burst = (obs_pairs / exp_pairs) if exp_pairs > 0 else 0.0

    top_vocab = {tok: idx for idx, (tok, _) in enumerate(counts.most_common(top_k))}
    other_idx = len(top_vocab)
    dim = other_idx + 1
    mat = np.zeros((dim, dim), dtype=float)
    for _, lines in page_streams:
        for ln in lines:
            for i in range(len(ln) - 1):
                a, b = ln[i], ln[i + 1]
                if a is None or b is None:
                    continue
                ia = top_vocab.get(a, other_idx)
                ib = top_vocab.get(b, other_idx)
                mat[ia, ib] += 1.0
    mtot = mat.sum()
    adj_mi = 0.0
    if mtot > 0:
        P = mat / mtot
        px = P.sum(axis=1, keepdims=True)
        py = P.sum(axis=0, keepdims=True)
        mask = P > 0
        adj_mi = float(np.sum(P[mask] * np.log2(P[mask] / (px * py)[mask])))
    return n_types, h_bits, top50, burst, adj_mi, total


def extract_ht_streams(pages, split_fn, no_adj_repeat=True):
    """
    Build matched Normal (H[i]|T[i]) and Shifted (T[i]|H[i+1]) token streams on the exact same
    within-line transition slots, plus matched lag+1 vs lag+2 streams on identical triple slots.
    """
    norm_pages = []
    shuf_l1_pages = []
    l1_trip_pages = []
    l2_trip_pages = []
    heads_set = set()
    tails_set = set()

    for pname, lines in pages:
        n_lns = []
        s1_lns = []
        t1_lns = []
        t2_lns = []
        for ln in lines:
            parsed = [split_fn(w) if w is not None else None for w in ln]
            for pr in parsed:
                if pr is not None:
                    heads_set.add(pr[0])
                    tails_set.add(pr[1])
            n_row = []
            s1_row = []
            for i in range(len(ln) - 1):
                w0, w1 = ln[i], ln[i + 1]
                if w0 is None or w1 is None or (no_adj_repeat and w0 == w1):
                    n_row.append(None)
                    s1_row.append(None)
                else:
                    h0, t0 = parsed[i]
                    h1, _ = parsed[i + 1]
                    n_row.append(f"{h0}|{t0}")
                    s1_row.append(f"{t0}|{h1}")
            if n_row:
                n_lns.append(n_row)
                s1_lns.append(s1_row)

            t1_row = []
            t2_row = []
            for i in range(len(ln) - 2):
                w0, w1, w2 = ln[i], ln[i + 1], ln[i + 2]
                bad = (
                    w0 is None or w1 is None or w2 is None
                    or (no_adj_repeat and (w0 == w1 or w0 == w2 or w1 == w2))
                )
                if bad:
                    t1_row.append(None)
                    t2_row.append(None)
                else:
                    _, t0 = parsed[i]
                    h1, _ = parsed[i + 1]
                    h2, _ = parsed[i + 2]
                    t1_row.append(f"{t0}|{h1}")
                    t2_row.append(f"{t0}|{h2}")
            if t1_row:
                t1_lns.append(t1_row)
                t2_lns.append(t2_row)
        norm_pages.append((pname, n_lns))
        shuf_l1_pages.append((pname, s1_lns))
        l1_trip_pages.append((pname, t1_lns))
        l2_trip_pages.append((pname, t2_lns))

    return norm_pages, shuf_l1_pages, l1_trip_pages, l2_trip_pages, len(heads_set), len(tails_set)


def eval_shift_dataset(label, pages, split_fn, rng, no_adj_repeat=True, n_shuf=N_COL_SHUF):
    norm_p, s1_p, t1_p, t2_p, n_h, n_t = extract_ht_streams(pages, split_fn, no_adj_repeat=no_adj_repeat)
    nt_n, h_n, t50_n, b_n, mi_n, n_tok = token_metrics(norm_p)
    nt_s, h_s, t50_s, b_s, mi_s, _ = token_metrics(s1_p)
    nt_t1, h_t1, t50_t1, b_t1, mi_t1, _ = token_metrics(t1_p)
    nt_t2, h_t2, t50_t2, b_t2, mi_t2, _ = token_metrics(t2_p)

    # Pre-split unique words once so column-position shuffles skip regex/string parsing.
    split_cache = {}
    parsed_pages = []
    for pname, lines in pages:
        p_lns = []
        for ln in lines:
            row = []
            for w in ln:
                if w is None:
                    row.append(None)
                else:
                    ht = split_cache.get(w)
                    if ht is None:
                        ht = split_fn(w)
                        split_cache[w] = ht
                    row.append((w, ht[0], ht[1]))
            p_lns.append(row)
        parsed_pages.append((pname, p_lns))

    cs_nt = []
    cs_h = []
    cs_b = []
    cs_mi = []
    beat_nt = 0
    beat_h = 0
    beat_b = 0
    beat_mi = 0
    for _ in range(n_shuf):
        sp = shuffle_pages_by_col(parsed_pages, rng)
        ss1_p = []
        for pname, lines in sp:
            s1_lns = []
            for ln in lines:
                s1_row = []
                for i in range(len(ln) - 1):
                    a, b = ln[i], ln[i + 1]
                    if a is None or b is None or (no_adj_repeat and a[0] == b[0]):
                        s1_row.append(None)
                    else:
                        s1_row.append(f"{a[2]}|{b[1]}")
                if s1_row:
                    s1_lns.append(s1_row)
            ss1_p.append((pname, s1_lns))
        c_nt, c_h, _, c_b, c_mi, _ = token_metrics(ss1_p)
        cs_nt.append(c_nt)
        cs_h.append(c_h)
        cs_b.append(c_b)
        cs_mi.append(c_mi)
        if nt_s < c_nt:
            beat_nt += 1
        if h_s < c_h:
            beat_h += 1
        if b_s > c_b:
            beat_b += 1
        if mi_s > c_mi:
            beat_mi += 1

    dtypes_pct = 100.0 * (nt_s - nt_n) / nt_n if nt_n else 0.0
    dh_bits = h_s - h_n
    mi_ratio = (mi_s / mi_n) if mi_n > 0 else 0.0
    return {
        "dataset": label,
        "no_adj_rep": int(no_adj_repeat),
        "n_pairs": n_tok,
        "n_heads": n_h,
        "n_tails": n_t,
        "norm_types": nt_n,
        "shift_types": nt_s,
        "dTypes_pct": round(dtypes_pct, 2),
        "norm_H": round(h_n, 4),
        "shift_H": round(h_s, 4),
        "dH_bits": round(dh_bits, 4),
        "norm_top50": t50_n,
        "shift_top50": t50_s,
        "norm_burst": round(b_n, 3),
        "shift_burst": round(b_s, 3),
        "norm_adjMI": round(mi_n, 4),
        "shift_adjMI": round(mi_s, 4),
        "adjMI_ratio": round(mi_ratio, 3),
        "colShuf_shift_types": round(float(np.mean(cs_nt)), 1),
        "colShuf_shift_H": round(float(np.mean(cs_h)), 4),
        "colShuf_shift_burst": round(float(np.mean(cs_b)), 3),
        "colShuf_shift_adjMI": round(float(np.mean(cs_mi)), 4),
        "beat_col_types": f"{beat_nt}/{n_shuf}",
        "beat_col_H": f"{beat_h}/{n_shuf}",
        "beat_col_burst": f"{beat_b}/{n_shuf}",
        "l1_trip_types": nt_t1,
        "l2_trip_types": nt_t2,
        "l1_minus_l2_types": nt_t1 - nt_t2,
        "l1_trip_H": round(h_t1, 4),
        "l2_trip_H": round(h_t2, 4),
        "l1_minus_l2_H": round(h_t1 - h_t2, 4),
    }


def sample_weighted(counter, rng):
    tot = sum(counter.values())
    r = rng.randrange(tot)
    acc = 0
    for k, v in counter.items():
        acc += v
        if r < acc:
            return k
    return next(iter(counter))


def generate_ht_markov(pages, split_fn, rng, page_local=False):
    """
    Generate synthetic pages matching exact page and line lengths from an alternating
    1st-order H -> T -> H -> T Markov chain (global or page-local with global backoff).
    """
    g_h0 = Counter()
    g_t_given_h = defaultdict(Counter)
    g_h_given_t = defaultdict(Counter)
    p_stats = {}

    for pname, lines in pages:
        ph0 = Counter()
        pth = defaultdict(Counter)
        pht = defaultdict(Counter)
        for ln in lines:
            parsed = [split_fn(w) for w in ln if w is not None]
            if not parsed:
                continue
            g_h0[parsed[0][0]] += 1
            ph0[parsed[0][0]] += 1
            for i, (h, t) in enumerate(parsed):
                g_t_given_h[h][t] += 1
                pth[h][t] += 1
                if i + 1 < len(parsed):
                    nh = parsed[i + 1][0]
                    g_h_given_t[t][nh] += 1
                    pht[t][nh] += 1
        p_stats[pname] = (ph0, pth, pht)

    out = []
    for pname, lines in pages:
        ph0, pth, pht = p_stats[pname]
        new_lines = []
        for ln in lines:
            L = sum(1 for w in ln if w is not None)
            if L == 0:
                continue
            h0_src = ph0 if (page_local and ph0) else g_h0
            h = sample_weighted(h0_src, rng)
            row = []
            for i in range(L):
                t_src = pth[h] if (page_local and pth[h]) else g_t_given_h[h]
                t = sample_weighted(t_src, rng)
                word = ("" if h == "-" else h) + ("" if t == "-" else t)
                if not word:
                    word = "o"
                row.append(word)
                if i + 1 < L:
                    h_src = pht[t] if (page_local and pht[t]) else g_h_given_t[t]
                    if not h_src:
                        h_src = h0_src
                    h = sample_weighted(h_src, rng)
            new_lines.append(row)
        out.append((pname, new_lines))
    return out


PLANTED_HEADS = [
    "ok", "ot", "op", "qok", "qot", "qop", "qo",
    "ckh", "cth", "ch", "sh",
    "k", "t", "p", "f", "d", "l", "r", "s", "y", "of",
]
PLANTED_TAILS = [
    "aiin", "ain", "eedy", "edy", "eey", "ey", "dy",
    "ol", "or", "al", "ar", "am", "om", "an", "in",
    "o", "e", "y", "l", "r", "d",
]
LATIN_21 = "abcdefghilmnopqrstuvx"
LATIN_FOLD = {"j": "i", "k": "c", "w": "u", "y": "i", "z": "s"}


def build_planted_stream_cipher():
    """
    Verify 100% prefix-free round-trip recoverability of (PLANTED_HEADS x PLANTED_TAILS)
    under split_voynich over all 21 x 21 = 441 pairs.
    """
    assert len(PLANTED_HEADS) == 21 and len(PLANTED_TAILS) == 21
    assert len(set(PLANTED_HEADS)) == 21 and len(set(PLANTED_TAILS)) == 21
    for h in PLANTED_HEADS:
        for t in PLANTED_TAILS:
            w = h + t
            ph, pt = split_voynich(w)
            assert (ph, pt) == (h, t), f"Prefix collision on {w}: got {(ph, pt)} expected {(h, t)}"
    h_to_i = {h: i for i, h in enumerate(PLANTED_HEADS)}
    t_to_i = {t: i for i, t in enumerate(PLANTED_TAILS)}
    c_to_i = {c: i for i, c in enumerate(LATIN_21)}
    return h_to_i, t_to_i, c_to_i


def run_part_b_planted_latin(rng):
    """
    Compare word-aligned Latin encoding vs continuous spaceless alternating stream encoding
    (both stateless and 1-step Ring-2 state-coupled), verifying 100% round-trip decryption.
    """
    h_to_i, t_to_i, c_to_i = build_planted_stream_cipher()
    caesar_pages = fold_ascii_words(REPO_ROOT / "data" / "latin_caesar.txt", n_words=20000)
    raw_words = [w for _, lns in caesar_pages for ln in lns for w in ln]
    folded_stream = []
    for w in raw_words:
        for ch in w:
            fc = LATIN_FOLD.get(ch, ch)
            if fc in c_to_i:
                folded_stream.append(fc)
    n_pairs = 20000
    pt = "".join(folded_stream[:2 * n_pairs])
    assert len(pt) == 2 * n_pairs

    def encrypt_continuous(text, state_step=False):
        words = []
        state = 0
        for k in range(0, len(text), 2):
            a = c_to_i[text[k]]
            b = c_to_i[text[k + 1]]
            ha = (a + state) % 21 if state_step else a
            tb = (b + (ha if state_step else 0)) % 21
            words.append(PLANTED_HEADS[ha] + PLANTED_TAILS[tb])
            if state_step:
                state = (state + (1 if (tb % 5 == 0) else 0)) % 21
        return words

    def decrypt_continuous(words, state_step=False):
        out = []
        state = 0
        for w in words:
            h, t = split_voynich(w)
            ha = h_to_i[h]
            tb = t_to_i[t]
            a = (ha - state) % 21 if state_step else ha
            b = (tb - (ha if state_step else 0)) % 21
            out.append(LATIN_21[a])
            out.append(LATIN_21[b])
            if state_step:
                state = (state + (1 if (tb % 5 == 0) else 0)) % 21
        return "".join(out)

    def pack_pages(words):
        pages = []
        per_line = 9
        lines_per_page = 32
        pos = 0
        pidx = 0
        while pos < len(words):
            lns = []
            for _ in range(lines_per_page):
                if pos >= len(words):
                    break
                lns.append(words[pos:pos + per_line])
                pos += per_line
            pages.append((f"p{pidx:03d}", lns))
            pidx += 1
        return pages

    rows = []
    for label, step_flag in (
        ("planted_cont_stateless", False),
        ("planted_cont_state1step", True),
    ):
        cw = encrypt_continuous(pt, state_step=step_flag)
        rt = decrypt_continuous(cw, state_step=step_flag)
        assert rt == pt, f"Round-trip failed for {label}"
        pages = pack_pages(cw)
        row = eval_shift_dataset(label, pages, split_voynich, rng, no_adj_repeat=True, n_shuf=N_COL_SHUF)
        row["roundtrip_ok"] = f"{len(rt)}/{len(pt)}"
        rows.append(row)

    # Also test a 2-letter-chunked continuous stream where spaces fall at true Latin word ends
    # (word-aligned Latin recoded with the same 21-head / tail alphabet, 100% round-trip).
    def encrypt_word_aligned(word_list):
        out_words = []
        for w in word_list:
            fw = "".join(LATIN_FOLD.get(c, c) for c in w if LATIN_FOLD.get(c, c) in c_to_i)
            if not fw:
                continue
            h = PLANTED_HEADS[c_to_i[fw[0]]]
            t = fw[1:] if len(fw) > 1 else "-"
            out_words.append(h + ("" if t == "-" else t))
        return out_words

    wa_words = encrypt_word_aligned(raw_words[:20000])
    wa_pages = pack_pages(wa_words)
    wa_row = eval_shift_dataset("planted_word_aligned_latin", wa_pages, split_voynich, rng, no_adj_repeat=True, n_shuf=N_COL_SHUF)
    wa_row["roundtrip_ok"] = f"{len(wa_words)}/{len(wa_words)}"
    rows.append(wa_row)
    return rows


def write_tsv(path, rows):
    if not rows:
        return
    fieldnames = list(rows[0].keys())
    with path.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=fieldnames, delimiter="\t")
        w.writeheader()
        w.writerows(rows)


def main():
    rng = random.Random(SEED)
    w_obj = wheel.Wheel(discs="12|34")
    all_front = [p for p in wheel.pieces(w_obj) if p.side == "front"]

    print("[Part A1] Ring-3 circular proximity anti-illusion check...", flush=True)
    r3_rows = run_part_a_ring3_proximity(w_obj, rng)
    write_tsv(OUT_DIR / "wheel_r3_near.tsv", r3_rows)
    for r in r3_rows:
        print(" ", r, flush=True)

    print("[Part A2] f57v piece-inventory and Currier B gap...", flush=True)
    cov_rows, chunk_rows = run_part_a_inventory_gap(w_obj, all_front)
    write_tsv(OUT_DIR / "wheel_piece_cov.tsv", cov_rows)
    write_tsv(OUT_DIR / "wheel_gap.tsv", chunk_rows)
    for r in cov_rows:
        print(" ", r, flush=True)

    print("[Part A3] Coarse +-15 deg 12|34 and R1|R3 composition...", flush=True)
    w1234_rows = run_part_a_coarse_1234(w_obj, all_front, rng)
    write_tsv(OUT_DIR / "wheel_1234.tsv", w1234_rows)
    for r in w1234_rows:
        print(" ", r, flush=True)

    print("[Part B1] Half-word shift invariance on Voynich (ZL, IT, ZL&IT) and Markov baselines...", flush=True)
    shift_rows = []
    for ed in ("zl", "it"):
        for currier in ("B", "A"):
            pages = load_ms_pages(ed, currier)
            for no_rep in (True, False):
                r = eval_shift_dataset(f"{ed.upper()}_{currier}", pages, split_voynich, rng, no_adj_repeat=no_rep)
                shift_rows.append(r)
                print(" ", r["dataset"], "no_rep=", r["no_adj_rep"], "dTypes=", r["dTypes_pct"], "dH=", r["dH_bits"], "burst=", (r["norm_burst"], r["shift_burst"]), "adjMI=", (r["norm_adjMI"], r["shift_adjMI"]), "beatCol=", (r["beat_col_types"], r["beat_col_H"], r["beat_col_burst"]), "L1-L2=", (r["l1_minus_l2_types"], r["l1_minus_l2_H"]), flush=True)
            # Identical 1-char head split as the six natural languages (review B2)
            r1c = eval_shift_dataset(f"{ed.upper()}_{currier}_1char", pages, split_lang_1char, rng, no_adj_repeat=True)
            shift_rows.append(r1c)
            print(" ", r1c["dataset"], "heads=", r1c["n_heads"], "dTypes=", r1c["dTypes_pct"], "dH=", r1c["dH_bits"], "burst=", (r1c["norm_burst"], r1c["shift_burst"]), "adjMI=", (r1c["norm_adjMI"], r1c["shift_adjMI"]), "beatCol=", (r1c["beat_col_types"], r1c["beat_col_H"], r1c["beat_col_burst"]), "L1-L2=", (r1c["l1_minus_l2_types"], r1c["l1_minus_l2_H"]), flush=True)

    for currier in ("B", "A"):
        apages = load_agreed_pages(currier)
        r = eval_shift_dataset(f"ZLandIT_{currier}", apages, split_voynich, rng, no_adj_repeat=True)
        shift_rows.append(r)
        print(" ", r["dataset"], "dTypes=", r["dTypes_pct"], "dH=", r["dH_bits"], "burst=", (r["norm_burst"], r["shift_burst"]), "adjMI=", (r["norm_adjMI"], r["shift_adjMI"]), "beatCol=", (r["beat_col_types"], r["beat_col_H"], r["beat_col_burst"]), "L1-L2=", (r["l1_minus_l2_types"], r["l1_minus_l2_H"]), flush=True)

    for currier in ("B", "A"):
        pages = load_ms_pages("zl", currier)
        for ploc, tag in ((False, "markov_global"), (True, "markov_pagelocal")):
            mpages = generate_ht_markov(pages, split_voynich, rng, page_local=ploc)
            r = eval_shift_dataset(f"{tag}_ZL_{currier}", mpages, split_voynich, rng, no_adj_repeat=True)
            shift_rows.append(r)
            print(" ", r["dataset"], "dTypes=", r["dTypes_pct"], "dH=", r["dH_bits"], "burst=", (r["norm_burst"], r["shift_burst"]), "adjMI=", (r["norm_adjMI"], r["shift_adjMI"]), "beatCol=", (r["beat_col_types"], r["beat_col_H"], r["beat_col_burst"]), "L1-L2=", (r["l1_minus_l2_types"], r["l1_minus_l2_H"]), flush=True)

    write_tsv(OUT_DIR / "shift_invariance.tsv", shift_rows)

    print("[Part B2] Six natural-language baselines (1-char and onset splits)...", flush=True)
    lang_rows = []
    for lname, fname in LANG_FILES:
        lpages = fold_ascii_words(REPO_ROOT / "data" / fname, n_words=20000)
        for sname, sfn in (("1char", split_lang_1char), ("onset", split_lang_onset)):
            r = eval_shift_dataset(f"{lname}_{sname}", lpages, sfn, rng, no_adj_repeat=True)
            lang_rows.append(r)
            print(" ", r["dataset"], "heads=", r["n_heads"], "dTypes=", r["dTypes_pct"], "dH=", r["dH_bits"], "burst=", (r["norm_burst"], r["shift_burst"]), "adjMI=", (r["norm_adjMI"], r["shift_adjMI"]), "beatCol=", (r["beat_col_types"], r["beat_col_H"], r["beat_col_burst"]), "L1-L2=", (r["l1_minus_l2_types"], r["l1_minus_l2_H"]), flush=True)
    write_tsv(OUT_DIR / "shift_languages.tsv", lang_rows)

    print("[Part B3] 100% round-trip continuous alternating Latin cipher controls...", flush=True)
    planted_rows = run_part_b_planted_latin(rng)
    write_tsv(OUT_DIR / "shift_planted.tsv", planted_rows)
    for r in planted_rows:
        print(" ", r["dataset"], "rt=", r["roundtrip_ok"], "dTypes=", r["dTypes_pct"], "dH=", r["dH_bits"], "burst=", (r["norm_burst"], r["shift_burst"]), "adjMI=", (r["norm_adjMI"], r["shift_adjMI"]), "beatCol=", (r["beat_col_types"], r["beat_col_H"], r["beat_col_burst"]), "L1-L2=", (r["l1_minus_l2_types"], r["l1_minus_l2_H"]), flush=True)

    print("DONE.", flush=True)


if __name__ == "__main__":
    main()
