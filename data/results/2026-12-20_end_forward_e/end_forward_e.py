"""
I607: Strict line-position and no-repeat controls on I(END_i; END_QUAD[i-1] | HEAD_i)
and the directional one-word device-state trace (ol/or vs al/ar) -> P(e_run >= 2 | e_run >= 1).

Also reports the physical inventory of o, e, l, r, al, ar across f57v rings via box.wheel
and verifies detector specificity on a 100% round-trip reversible planted Latin control.
"""

import csv
import math
import pathlib
import random
import re
import sys
from collections import Counter, defaultdict

import numpy as np

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO_ROOT / "scripts"))

from box import sources, wheel

OUT_DIR = pathlib.Path(__file__).resolve().parent
SEED = 20261220
N_COL_SHUF = 200
N_PERM = 500

HEADS_17 = [
    "ok", "ot", "op",
    "l", "d", "k", "r", "t", "s",
    "qok", "qot", "qo", "qop",
    "-", "ch", "sh", "y",
]
HEAD_IDX = {h: i for i, h in enumerate(HEADS_17)}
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
    r = w.readings()
    return "".join(r[0]) if r and r[0] else ""


def parse_he(w):
    m = HEAD_RE.match(w)
    h = m.group(1) if m else "-"
    em = END_RE.search(w)
    e = em.group(1) if em else "-"
    return h, e


def e_run(w):
    best = cur = 0
    for c in w:
        if c == "e":
            cur += 1
            if cur > best:
                best = cur
        else:
            cur = 0
    return best


def pos_bucket(i, L):
    if i == 0:
        return "p0"
    if i == 1:
        return "p1"
    if i == L - 1:
        return "end"
    return "mid"


def cond_mi(states, heads, ends, n_s=4, n_h=17, n_e=17):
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
        cmi += (nh / tot) * float(np.sum(P[mask] * np.log2(P[mask] / (ps * pe)[mask])))
    return cmi


def mh_bin_with_perm(strata, n_perm=N_PERM, seed=SEED):
    """
    Mantel-Haenszel risk difference (tr=1 minus tr=0, in pp), z-score, and exact
    two-sided / one-sided within-stratum permutation p-value.
    """
    num = den = var = o1 = n1t = o0 = n0t = 0.0
    active = []
    for items in strata.values():
        n1 = sum(1 for t, _ in items if t == 1)
        n0 = len(items) - n1
        if n1 == 0 or n0 == 0:
            continue
        ys = [y for _, y in items]
        y1 = sum(y for t, y in items if t == 1)
        y0 = sum(ys) - y1
        tot = n1 + n0
        w = (n1 * n0) / tot
        num += w * (y1 / n1 - y0 / n0)
        den += w
        if tot > 1:
            var += (n1 * n0 * (y1 + y0) * (tot - y1 - y0)) / (tot * tot * (tot - 1))
        o1 += y1
        n1t += n1
        o0 += y0
        n0t += n0
        active.append((n1, tot, sum(ys), ys))
    if den <= 0:
        return 0.0, 0.0, 1.0, 0, 0, 0, 0
    obs = num / den
    z = num / math.sqrt(var) if var > 0 else 0.0

    rng = random.Random(seed)
    ge = 0
    for _ in range(n_perm):
        p_num = 0.0
        for n1, tot, sy, ys in active:
            if sy == 0 or sy == tot:
                continue
            sa = sum(rng.sample(ys, n1))
            sb = sy - sa
            n0 = tot - n1
            w = (n1 * n0) / tot
            p_num += w * (sa / n1 - sb / n0)
        if abs(p_num / den) >= abs(obs):
            ge += 1
    pval = (ge + 1) / (n_perm + 1)
    return 100.0 * obs, z, pval, int(o1), int(n1t), int(o0), int(n0t)


def run_part1_cmi_controls():
    """
    Test I(END_i; END_QUAD[i-1] | HEAD_i) vs lag+2 I(END_i; END_QUAD[i-2] | HEAD_i)
    under exact-column-position shuffles within each page (N_COL_SHUF=200),
    both on the 17x17-filtered stream and preserving true manuscript column/adjacency
    (where out-of-inventory words remain as None placeholders and break adjacency).
    """
    rng = random.Random(SEED + 1)
    rows = []
    print("=== PART 1: COLUMN-POSITION & NO-REPEAT CONTROL (LAG+1 vs LAG+2, TRUE ADJACENCY) ===")
    for lang in ("B", "A"):
        for reading in ("zl", "it"):
            pages = [pg for pg in sources.pages(reading) if pg.language == lang]
            p_data_filt = []
            p_data_true = []
            for pg in pages:
                lns_f = []
                lns_t = []
                for ln in pg.lines():
                    ws = [wtext(w) for w in ln if wtext(w)]
                    toks_f = []
                    toks_t = []
                    for w in ws:
                        h, e = parse_he(w)
                        if h in HEAD_IDX and e in END_IDX:
                            tok = (w, HEAD_IDX[h], END_IDX[e], END_QUAD[e])
                            toks_f.append(tok)
                            toks_t.append(tok)
                        else:
                            toks_t.append(None)
                    if len(toks_f) >= 2:
                        lns_f.append(toks_f)
                    if len(toks_t) >= 2:
                        lns_t.append(toks_t)
                if lns_f:
                    p_data_filt.append((pg.name, lns_f))
                if lns_t:
                    p_data_true.append((pg.name, lns_t))

            def make_col_shufs(pd):
                shufs = []
                for _ in range(N_COL_SHUF):
                    sp = []
                    for name, lns in pd:
                        by_col = defaultdict(list)
                        for ln in lns:
                            for i, tok in enumerate(ln):
                                by_col[i].append(tok)
                        for col_lst in by_col.values():
                            rng.shuffle(col_lst)
                        col_ptr = defaultdict(int)
                        new_lns = []
                        for ln in lns:
                            nl = []
                            for i in range(len(ln)):
                                nl.append(by_col[i][col_ptr[i]])
                                col_ptr[i] += 1
                            new_lns.append(nl)
                        sp.append((name, new_lns))
                    shufs.append(sp)
                return shufs

            shuf_f = make_col_shufs(p_data_filt)
            shuf_t = make_col_shufs(p_data_true)

            specs = [
                ("filt_no_exact_rep_L1", p_data_filt, shuf_f, 1, lambda ln, i: i >= 1 and ln[i][0] != ln[i - 1][0]),
                ("filt_no_same_head_L1", p_data_filt, shuf_f, 1, lambda ln, i: i >= 1 and ln[i][1] != ln[i - 1][1]),
                ("filt_interior_i>=2_L1", p_data_filt, shuf_f, 1, lambda ln, i: i >= 2 and ln[i][0] != ln[i - 1][0]),
                ("filt_lag2_all", p_data_filt, shuf_f, 2, lambda ln, i: i >= 2 and ln[i][0] != ln[i - 2][0]),
                ("filt_lag2_no_same_head", p_data_filt, shuf_f, 2, lambda ln, i: i >= 2 and ln[i][1] != ln[i - 2][1]),
                ("true_adj_no_same_head_L1", p_data_true, shuf_t, 1, lambda ln, i: i >= 1 and ln[i] is not None and ln[i - 1] is not None and ln[i][1] != ln[i - 1][1]),
                ("true_adj_interior_i>=2_L1", p_data_true, shuf_t, 1, lambda ln, i: i >= 2 and ln[i] is not None and ln[i - 1] is not None and ln[i][0] != ln[i - 1][0]),
                ("true_adj_lag2_no_same_head", p_data_true, shuf_t, 2, lambda ln, i: i >= 2 and ln[i] is not None and ln[i - 2] is not None and ln[i][1] != ln[i - 2][1]),
            ]

            for sname, pd, shufs, lag, fn in specs:
                def collect(data):
                    ss, hs, es = [], [], []
                    for _, lns in data:
                        for ln in lns:
                            for i in range(lag, len(ln)):
                                if fn(ln, i):
                                    ss.append(ln[i - lag][3])
                                    hs.append(ln[i][1])
                                    es.append(ln[i][2])
                    return ss, hs, es

                rs, rh, re_ = collect(pd)
                real_cmi = cond_mi(rs, rh, re_)
                svals = [cond_mi(*collect(sp)) for sp in shufs]
                smean = float(np.mean(svals))
                beat = sum(1 for v in svals if real_cmi > v)
                row = {
                    "lang": lang,
                    "source": reading.upper(),
                    "slice": sname,
                    "lag": lag,
                    "n": len(rs),
                    "real_cmi": f"{real_cmi:.4f}",
                    "col_shuf_mean": f"{smean:.4f}",
                    "delta": f"{real_cmi - smean:+.4f}",
                    "beat": f"{beat}/{N_COL_SHUF}",
                }
                rows.append(row)
                print(
                    f"  {lang} {reading.upper():2s} | {sname:26s} | N={len(rs):5d} | "
                    f"real={real_cmi:.4f} vs col={smean:.4f} ({real_cmi - smean:+.4f}) | {beat:3d}/{N_COL_SHUF}"
                )
    with (OUT_DIR / "cmi_col_control.tsv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), delimiter="\t")
        w.writeheader()
        w.writerows(rows)


def run_part2_oa_forward_e():
    """
    Test (ol/or vs al/ar) on w[i-1] -> P(e_run(w[i]) >= 2 | e_run(w[i]) >= 1)
    across ZL, IT, and firm agreed boundaries (ZL∩IT), with 500x exact permutations.
    """
    zl_dict = {pg.name: pg for pg in sources.pages("zl")}
    it_dict = {pg.name: pg for pg in sources.pages("it")}

    summary_rows = []
    hand_rows = []
    example_counts = Counter()

    print("\n=== PART 2: DIRECTIONAL TRACE (ol/or vs al/ar) -> P(e>=2 | e>=1) ===")
    for lang in ("B", "A"):
        for src_lbl, reading, agreed in [
            ("ZL", "zl", False),
            ("IT", "it", False),
            ("ZL∩IT", "zl", True),
        ]:
            pages = [pg for pg in sources.pages(reading) if pg.language == lang]
            st_all = defaultdict(list)
            st_e0 = defaultdict(list)
            st_ep = defaultdict(list)
            st_frame_pg_h = defaultdict(list)   # (page, HEAD[i], prev_frame)
            st_frame_pg = defaultdict(list)     # (page, prev_frame)
            st_frame_all = defaultdict(list)    # (page, pos, HEAD[i], prev_frame)
            st_short_prev = defaultdict(list)   # prev len <= 3 (ol/qol/or vs al/qal/ar)
            st_long_prev = defaultdict(list)    # prev len >= 4 (qokol/otol/dol vs qokal/otal/dal)
            st_ol = defaultdict(list)
            st_or = defaultdict(list)
            st_i1 = defaultdict(list)
            st_i2 = defaultdict(list)
            st_dy = defaultdict(list)
            st_ey = defaultdict(list)
            st_bwd = defaultdict(list)
            st_lag2 = defaultdict(list)
            st_cross = defaultdict(list)
            st_hand = defaultdict(lambda: defaultdict(list))

            for pg in pages:
                lns = [[wtext(w) for w in ln if wtext(w)] for ln in pg.lines()]
                it_lns = (
                    [[wtext(w) for w in ln if wtext(w)] for ln in it_dict[pg.name].lines()]
                    if (agreed and pg.name in it_dict)
                    else None
                )
                hand = str(getattr(pg, "hand", "?"))
                prev_last = None
                for li, ws in enumerate(lns):
                    if agreed:
                        if it_lns is None or li >= len(it_lns) or len(it_lns[li]) != len(ws):
                            prev_last = None
                            continue
                    L = len(ws)
                    if prev_last is not None and L >= 1:
                        wc = ws[0]
                        tr = 1 if prev_last.endswith(("ol", "or")) else (0 if prev_last.endswith(("al", "ar")) else None)
                        if tr is not None and e_run(wc) >= 1 and wc != prev_last:
                            st_cross[(pg.name, parse_he(wc)[0])].append((tr, 1 if e_run(wc) >= 2 else 0))
                    prev_last = ws[-1] if L >= 1 else None

                    for i in range(1, L):
                        wp, wc = ws[i - 1], ws[i]
                        if agreed and (it_lns[li][i - 1] != wp or it_lns[li][i] != wc):
                            continue
                        if wp == wc:
                            continue
                        pb = pos_bucket(i, L)
                        # Forward
                        tr = 1 if wp.endswith(("ol", "or")) else (0 if wp.endswith(("al", "ar")) else None)
                        er_c = e_run(wc)
                        if tr is not None and er_c >= 1:
                            y = 1 if er_c >= 2 else 0
                            hc = parse_he(wc)[0]
                            k = (pg.name, pb, hc)
                            er_p = min(e_run(wp), 2)
                            pframe = wp[:-2] + "V" + wp[-1]
                            st_all[k].append((tr, y))
                            st_ep[(pg.name, pb, hc, er_p)].append((tr, y))
                            st_frame_pg_h[(pg.name, hc, pframe)].append((tr, y))
                            st_frame_pg[(pg.name, pframe)].append((tr, y))
                            st_frame_all[(pg.name, pb, hc, pframe)].append((tr, y))
                            if len(wp) <= 3:
                                st_short_prev[k].append((tr, y))
                            else:
                                st_long_prev[k].append((tr, y))
                            st_hand[hand][k].append((tr, y))
                            if er_p == 0:
                                st_e0[k].append((tr, y))
                            if wp.endswith("ol"):
                                st_ol[k].append((1, y))
                            elif wp.endswith("al"):
                                st_ol[k].append((0, y))
                            if wp.endswith("or"):
                                st_or[k].append((1, y))
                            elif wp.endswith("ar"):
                                st_or[k].append((0, y))
                            if i == 1:
                                st_i1[(pg.name, hc)].append((tr, y))
                            else:
                                st_i2[k].append((tr, y))
                            if wc.endswith(("edy", "eedy")):
                                st_dy[k].append((tr, 1 if wc.endswith("eedy") else 0))
                            if wc.endswith(("ey", "eey")):
                                st_ey[k].append((tr, 1 if wc.endswith("eey") else 0))
                            if lang == "B" and src_lbl == "ZL" and er_p == 0:
                                example_counts[(tr, y, wp, wc)] += 1

                        # Backward (w[i] ends in ol/or vs al/ar, check e_run(w[i-1]))
                        tr_b = 1 if wc.endswith(("ol", "or")) else (0 if wc.endswith(("al", "ar")) else None)
                        er_p_raw = e_run(wp)
                        if tr_b is not None and er_p_raw >= 1:
                            st_bwd[(pg.name, pb, parse_he(wp)[0])].append((tr_b, 1 if er_p_raw >= 2 else 0))

                    # Lag+2 forward
                    for i in range(2, L):
                        wp, wc = ws[i - 2], ws[i]
                        if agreed and (it_lns[li][i - 2] != wp or it_lns[li][i] != wc):
                            continue
                        if wp == wc:
                            continue
                        tr = 1 if wp.endswith(("ol", "or")) else (0 if wp.endswith(("al", "ar")) else None)
                        er_c = e_run(wc)
                        if tr is not None and er_c >= 1:
                            st_lag2[(pg.name, pos_bucket(i, L), parse_he(wc)[0])].append((tr, 1 if er_c >= 2 else 0))

            print(f"\n--- {src_lbl} Currier {lang} ---")
            slices = [
                ("fwd_all", st_all),
                ("fwd_e_prev_0", st_e0),
                ("fwd_strat_e_prev", st_ep),
                ("fwd_frame_pg", st_frame_pg),
                ("fwd_frame_pg_head", st_frame_pg_h),
                ("fwd_frame_full", st_frame_all),
                ("fwd_short_prev<=3", st_short_prev),
                ("fwd_long_prev>=4", st_long_prev),
                ("fwd_ol_vs_al", st_ol),
                ("fwd_or_vs_ar", st_or),
                ("fwd_gap_0_1", st_i1),
                ("fwd_interior_i>=2", st_i2),
                ("fwd_edy_vs_eedy", st_dy),
                ("fwd_ey_vs_eey", st_ey),
                ("bwd_reverse", st_bwd),
                ("fwd_lag2", st_lag2),
                ("cross_line", st_cross),
            ]
            for idx, (sname, st) in enumerate(slices):
                d, z, pval, o1, n1, o0, n0 = mh_bin_with_perm(st, n_perm=N_PERM, seed=SEED + 100 + idx)
                summary_rows.append({
                    "lang": lang,
                    "source": src_lbl,
                    "slice": sname,
                    "o_hits": o1,
                    "o_total": n1,
                    "a_hits": o0,
                    "a_total": n0,
                    "mh_diff_pp": f"{d:+.2f}",
                    "z": f"{z:+.2f}",
                    "perm_p": f"{pval:.4f}",
                })
                if sname in (
                    "fwd_all",
                    "fwd_e_prev_0",
                    "fwd_frame_pg",
                    "fwd_frame_pg_head",
                    "fwd_frame_full",
                    "fwd_short_prev<=3",
                    "fwd_long_prev>=4",
                    "fwd_ol_vs_al",
                    "fwd_or_vs_ar",
                    "fwd_interior_i>=2",
                    "bwd_reverse",
                    "fwd_lag2",
                ):
                    print(f"  {sname:18s}: MH {d:+6.2f} pp (z={z:+5.2f}, p={pval:.4f}) | o={o1:3d}/{n1:4d} vs a={o0:3d}/{n0:4d}")

            if lang == "B" and src_lbl in ("ZL", "IT"):
                for h in sorted(st_hand):
                    d, z, pval, o1, n1, o0, n0 = mh_bin_with_perm(st_hand[h], n_perm=N_PERM, seed=SEED + 300)
                    if n1 + n0 >= 20:
                        hand_rows.append({
                            "source": src_lbl,
                            "hand": h,
                            "o_hits": o1,
                            "o_total": n1,
                            "a_hits": o0,
                            "a_total": n0,
                            "mh_diff_pp": f"{d:+.2f}",
                            "z": f"{z:+.2f}",
                            "perm_p": f"{pval:.4f}",
                        })

    with (OUT_DIR / "oa_forward_e.tsv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(summary_rows[0].keys()), delimiter="\t")
        w.writeheader()
        w.writerows(summary_rows)
    with (OUT_DIR / "hands.tsv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(hand_rows[0].keys()), delimiter="\t")
        w.writeheader()
        w.writerows(hand_rows)
    with (OUT_DIR / "examples.tsv").open("w", newline="") as f:
        w = csv.writer(f, delimiter="\t")
        w.writerow(["group", "next_e_ge_2", "prev_word", "curr_word", "count"])
        for (tr, y, wp, wc), c in example_counts.most_common(40):
            w.writerow(["ol/or" if tr == 1 else "al/ar", y, wp, wc, c])


def run_part3_wheel_inventory():
    """
    Query box.wheel.Wheel() directly for exact physical positions of o, e, l, r, al, ar on f57v.
    """
    w = wheel.Wheel()
    rows = []
    print("\n=== PART 3: PHYSICAL f57v RING INVENTORY VIA box.wheel.Wheel() ===")
    for r in (1, 2, 3, 4):
        items = w.items(r)
        for target in ("o", "e", "l", "r", "a", "al", "ar", "ol", "or"):
            exact = [it.place for it in items if it.text == target]
            substr = [(it.place, it.text) for it in items if target in it.text and it.text != target]
            if exact or substr:
                rows.append({
                    "ring": r,
                    "ring_len": len(items),
                    "sign": target,
                    "exact_count": len(exact),
                    "exact_places": ",".join(map(str, exact[:12])),
                    "in_words_count": len(substr),
                    "sample_words": ",".join(f"{p}:{t}" for p, t in substr[:6]),
                })
        r2_note = ""
        if r == 2:
            r2_note = " (4 identical 17-sign quadrants; o=0, l=1, d=2, r=3, y=14, e=15; NO standalone a)"
        print(f"  Ring {r} ({len(items)} items){r2_note}")
        for row in [x for x in rows if x["ring"] == r]:
            print(f"    {row['sign']:2s}: exact={row['exact_count']:2d} [{row['exact_places']}] | in_words={row['in_words_count']:2d} [{row['sample_words']}]")
    with (OUT_DIR / "wheel_inventory.tsv").open("w", newline="") as f:
        w_out = csv.DictWriter(f, fieldnames=list(rows[0].keys()), delimiter="\t")
        w_out.writeheader()
        w_out.writerows(rows)


def run_part4_planted_latin():
    """
    100% reversible two-step planted Latin control verifying detector specificity
    with o/a -> ee switch ON vs OFF.
    """
    caesar = (REPO_ROOT / "data" / "latin_caesar.txt").read_text(errors="ignore")
    # Map Latin letters in descending frequency order so mode=0 favours 1-e (edy/ey)
    # and mode=1 (after ol/or) swaps high-frequency slots into 2-e (eedy/eey).
    alpha = list("eiautsnrolcmdpbgf")
    fold = {"j": "i", "k": "c", "q": "c", "v": "u", "w": "u", "h": "c", "x": "s", "y": "i", "z": "s"}
    lets = []
    for ch in caesar.lower():
        if ch in alpha:
            lets.append(alpha.index(ch))
        elif ch in fold:
            lets.append(alpha.index(fold[ch]))
    lets = lets[:40000]

    # 17 strictly prefix-free heads and 17 non-colliding endings (verified over all 289 pairs)
    heads = ["qok", "qot", "qop", "qof", "ok", "ot", "op", "of", "ch", "sh", "ckh", "cth", "d", "l", "y", "s", "r"]
    # Freq ranks: 0,1 (e,i) -> edy,ey; 2,3 (a,u) -> ol,or; 4,5 (t,s) -> al,ar; 14,15 (b,g) -> eedy,eey
    ends_m0 = ["edy", "ey", "ol", "or", "al", "ar", "aiin", "ain", "dy", "aiiin", "ly", "ry", "am", "om", "eedy", "eey", "in"]
    ends_m1 = ["eedy", "eey", "ol", "or", "al", "ar", "aiin", "ain", "dy", "aiiin", "ly", "ry", "am", "om", "edy", "ey", "in"]
    for h in heads:
        for e in ends_m0:
            assert parse_he(h + e) == (h, e), f"Collision on {h}+{e} -> {parse_he(h + e)}"

    def encode_decode(switch_on):
        pages = []
        pos = 0
        for p in range(30):
            lns = []
            for _ in range(30):
                chunk = lets[pos : pos + 18]
                pos += 18
                # Encode
                mode = 0
                ws = []
                for k in range(0, 18, 2):
                    a, b = chunk[k], chunk[k + 1]
                    h = heads[a]
                    e = (ends_m1 if (switch_on and mode == 1) else ends_m0)[b]
                    w = ("" if h == "-" else h) + e
                    ws.append(w)
                    if e in ("ol", "or"):
                        mode = 1
                    elif e in ("al", "ar"):
                        mode = 0
                    else:
                        mode = 0
                # Decode & assert 100% round-trip
                mode_d = 0
                rec = []
                for w in ws:
                    h, e = parse_he(w)
                    # Note: parse_he matches exact heads/ends here; verify via explicit prefix/suffix
                    a_rec = heads.index(h)
                    tab = ends_m1 if (switch_on and mode_d == 1) else ends_m0
                    b_rec = tab.index(e)
                    rec.extend([a_rec, b_rec])
                    if e in ("ol", "or"):
                        mode_d = 1
                    elif e in ("al", "ar"):
                        mode_d = 0
                    else:
                        mode_d = 0
                assert rec == chunk, "Planted Latin round-trip mismatch!"
                lns.append(ws)
            pages.append((f"lat_{p:02d}", lns))

        # Run exact same MH detector (fwd, bwd, lag2)
        st_f = defaultdict(list)
        st_b = defaultdict(list)
        st_l2 = defaultdict(list)
        for pname, lns in pages:
            for ws in lns:
                L = len(ws)
                for i in range(1, L):
                    wp, wc = ws[i - 1], ws[i]
                    if wp == wc:
                        continue
                    pb = pos_bucket(i, L)
                    tr = 1 if wp.endswith(("ol", "or")) else (0 if wp.endswith(("al", "ar")) else None)
                    if tr is not None and e_run(wc) >= 1:
                        st_f[(pname, pb, parse_he(wc)[0])].append((tr, 1 if e_run(wc) >= 2 else 0))
                    tr_b = 1 if wc.endswith(("ol", "or")) else (0 if wc.endswith(("al", "ar")) else None)
                    if tr_b is not None and e_run(wp) >= 1:
                        st_b[(pname, pb, parse_he(wp)[0])].append((tr_b, 1 if e_run(wp) >= 2 else 0))
                for i in range(2, L):
                    wp, wc = ws[i - 2], ws[i]
                    tr = 1 if wp.endswith(("ol", "or")) else (0 if wp.endswith(("al", "ar")) else None)
                    if tr is not None and e_run(wc) >= 1:
                        st_l2[(pname, pos_bucket(i, L), parse_he(wc)[0])].append((tr, 1 if e_run(wc) >= 2 else 0))
        df, zf, pf, *_ = mh_bin_with_perm(st_f, n_perm=200, seed=SEED + 500)
        db, zb, pb_, *_ = mh_bin_with_perm(st_b, n_perm=200, seed=SEED + 501)
        dl, zl_, pl, *_ = mh_bin_with_perm(st_l2, n_perm=200, seed=SEED + 502)
        return df, zf, pf, db, zb, dl, zl_

    print("\n=== PART 4: REVERSIBLE PLANTED LATIN CONTROL ===")
    prows = []
    for name, sw in [("planted_oa_switch_on", True), ("planted_oa_switch_off", False)]:
        df, zf, pf, db, zb, dl, zl_ = encode_decode(sw)
        prows.append({
            "variant": name,
            "round_trip": "OK",
            "fwd_mh_pp": f"{df:+.2f}",
            "fwd_z": f"{zf:+.2f}",
            "fwd_p": f"{pf:.4f}",
            "bwd_mh_pp": f"{db:+.2f}",
            "bwd_z": f"{zb:+.2f}",
            "lag2_mh_pp": f"{dl:+.2f}",
            "lag2_z": f"{zl_:+.2f}",
        })
        print(f"  {name:22s}: RT=OK | fwd={df:+6.2f}pp (z={zf:+5.2f}, p={pf:.4f}) | bwd={db:+5.2f}pp (z={zb:+5.2f}) | lag2={dl:+5.2f}pp (z={zl_:+5.2f})")
    with (OUT_DIR / "planted.tsv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(prows[0].keys()), delimiter="\t")
        w.writeheader()
        w.writerows(prows)


def main():
    run_part1_cmi_controls()
    run_part2_oa_forward_e()
    run_part3_wheel_inventory()
    run_part4_planted_latin()


if __name__ == "__main__":
    main()
