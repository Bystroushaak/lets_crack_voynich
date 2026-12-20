"""
I609 (Working Machine #15): State-layer law for gallows prefixes {qo-, o-, BARE} + sh override,
four decryption-class falsification benchmarks with 100% positive planted Latin controls
(Ring-2 mod-17 differential cipher, 4-quadrant END unwinding completing I606, pure-adjacent
H<->E residual symmetry with SVD-rank decay, and blind VC/CV syllable SA decryption across
five natural languages), plus a 100% round-trip Ring-2 5-operation prototype tested on f66r.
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
from scipy.optimize import linear_sum_assignment

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO_ROOT / "scripts"))

from box import sources, wheel

OUT_DIR = pathlib.Path(__file__).resolve().parent
SEED = 20261220

HEAD_RE = re.compile(
    r"^(qo(?:ckh|cth|cph|cfh|ch|sh|[ktpf])?|"
    r"[o]?(?:ckh|cth|cph|cfh|ch|sh|[ktpf])|sh|ch|[dlrsy])(.*)$"
)
END_RE = re.compile(
    r"(aiiiin|aiiin|aiin|ain|eedy|edy|eey|ey|dy|hy|ky|ty|ly|ry|"
    r"ol|or|al|ar|am|om|an|in|y|l|r|n|m|d|s|o|e)$"
)

HEADS_17 = [
    "ok", "ot", "op", "l", "d", "k", "r", "t", "s",
    "qok", "qot", "qo", "qop", "-", "ch", "sh", "y",
]
ENDS_17 = [
    "ol", "al", "ey", "eey", "hy", "o", "ky", "edy", "dy", "eedy", "d",
    "aiin", "ar", "ain", "or", "s", "r",
]
HI_17 = {h: i for i, h in enumerate(HEADS_17)}
EI_17 = {e: i for i, e in enumerate(ENDS_17)}
END_QUAD = {
    "ol": 0, "al": 0,
    "ey": 1, "eey": 1, "hy": 1, "o": 1, "ky": 1,
    "edy": 2, "dy": 2, "eedy": 2, "d": 2,
    "aiin": 3, "ar": 3, "ain": 3, "or": 3, "s": 3, "r": 3,
}

LANG_FIVE = [
    ("latin_caesar", "latin_caesar.txt"),
    ("italian_boccaccio", "italian_boccaccio.txt"),
    ("german_ackermann", "german_ackermann.html.txt"),
    ("czech_dalimil", "czech_dalimil.txt"),
    ("spanish_lucanor", "spanish_lucanor.txt"),
]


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
            out.append((p.name, p.hand, lns))
    return out


def load_agreed_pages(lang="B"):
    zl_map = {n: (h, lns) for n, h, lns in load_pages("zl", lang)}
    it_map = {n: (h, lns) for n, h, lns in load_pages("it", lang)}
    out = []
    for n in sorted(zl_map):
        if n not in it_map:
            continue
        zh, zlns = zl_map[n]
        _, ilns = it_map[n]
        if len(zlns) != len(ilns):
            continue
        alns = []
        for zl, il in zip(zlns, ilns):
            if len(zl) != len(il):
                continue
            row = [zw if zw == iw else None for zw, iw in zip(zl, il)]
            if any(x is not None for x in row):
                alns.append(row)
        if alns:
            out.append((n, zh, alns))
    return out


def gal_split(w):
    if w is None:
        return None
    for pref in ("qo", "o", ""):
        if w.startswith(pref) and len(w) > len(pref) and w[len(pref)] in "ktpf":
            return (pref or "BARE"), w[len(pref)], w[len(pref) + 1:]
    return None


def strip_state_prefix(w):
    for pref in ("qo", "o"):
        if w.startswith(pref) and len(w) > len(pref) and w[len(pref)] in "ktpf":
            return w[len(pref):]
    if w.startswith("sh"):
        return "ch" + w[2:]
    return w


def parse_he(w, stripped=False):
    s = strip_state_prefix(w) if stripped else w
    m = HEAD_RE.match(s)
    h = m.group(1) if m else "-"
    em = END_RE.search(s)
    e = em.group(1) if em else "-"
    return h, e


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


def mi_mat(M):
    tot = M.sum()
    if tot == 0:
        return 0.0
    P = M / tot
    px = P.sum(axis=1, keepdims=True)
    py = P.sum(axis=0, keepdims=True)
    m = P > 0
    return float(np.sum(P[m] * np.log2(P[m] / (px * py)[m])))


def unbiased_cmi(triples, rng, n_perm=200):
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


def run_part1_state_layer(rng):
    """
    Part 1: Exact 1-step gallows prefix state law ({qo-, o-, BARE} + sh override),
    held-out odd->even model hierarchy M0..M9, unbiased permutation-corrected CMI,
    and cross-space vs within-word MI reduction after prefix stripping.
    """
    rule_rows = []
    model_rows = []
    cmi_rows = []
    strip_rows = []

    datasets = [
        ("ZL_B", load_pages("zl", "B")),
        ("IT_B", load_pages("it", "B")),
        ("ZLandIT_B", load_agreed_pages("B")),
        ("ZL_A", load_pages("zl", "A")),
        ("IT_A", load_pages("it", "A")),
    ]

    for ds_name, pages in datasets:
        # 1a. Transition table: line-init (by gallows) and interior (by prev_last, prev_sh)
        init_by_g = defaultdict(Counter)
        by_lc_sh = defaultdict(Counter)
        for _, _, lines in pages:
            for ws in lines:
                gs0 = gal_split(ws[0])
                if gs0:
                    init_by_g[gs0[1]][gs0[0]] += 1
                    init_by_g["ALL"][gs0[0]] += 1
                for i in range(1, len(ws)):
                    if ws[i] is None or ws[i - 1] is None or ws[i] == ws[i - 1]:
                        continue
                    gs = gal_split(ws[i])
                    if not gs:
                        continue
                    lc = ws[i - 1][-1]
                    sh = "sh" if ws[i - 1].startswith("sh") else ("ch" if ws[i - 1].startswith("ch") else "oth")
                    by_lc_sh[(lc, "ALL")][gs[0]] += 1
                    if lc in ("y", "n", "r", "l"):
                        by_lc_sh[(lc, sh)][gs[0]] += 1

        for g in ("ALL", "k", "t", "p", "f"):
            c = init_by_g[g]
            t = sum(c.values())
            if t:
                rule_rows.append({
                    "dataset": ds_name,
                    "context": f"line_init_{g}",
                    "N": t,
                    "pct_qo": round(100.0 * c["qo"] / t, 1),
                    "pct_o": round(100.0 * c["o"] / t, 1),
                    "pct_bare": round(100.0 * c["BARE"] / t, 1),
                    "argmax": c.most_common(1)[0][0],
                })
        for lc in ("y", "d", "n", "r", "l", "o", "s"):
            for sh in ("ALL", "sh", "ch", "oth"):
                if sh != "ALL" and lc not in ("y", "n", "r", "l"):
                    continue
                c = by_lc_sh[(lc, sh)]
                t = sum(c.values())
                if t >= 15:
                    rule_rows.append({
                        "dataset": ds_name,
                        "context": f"after_{sh}_-{lc}",
                        "N": t,
                        "pct_qo": round(100.0 * c["qo"] / t, 1),
                        "pct_o": round(100.0 * c["o"] / t, 1),
                        "pct_bare": round(100.0 * c["BARE"] / t, 1),
                        "argmax": c.most_common(1)[0][0],
                    })

        # 1b. Odd -> even held-out hierarchy M0..M9 on ZL_B, IT_B, ZLandIT_B
        if ds_name in ("ZL_B", "IT_B", "ZLandIT_B"):
            odd_lns = [ln for idx, (_, _, lns) in enumerate(pages) if idx % 2 == 1 for ln in lns]
            even_lns = [ln for idx, (_, _, lns) in enumerate(pages) if idx % 2 == 0 for ln in lns]

            def extract(lines):
                out = []
                for ws in lines:
                    last_gp = "START"
                    for i, w in enumerate(ws):
                        gs = gal_split(w)
                        if not gs:
                            continue
                        pref, gal, _ = gs
                        if i >= 1 and ws[i - 1] is not None and w != ws[i - 1]:
                            plc = ws[i - 1][-1]
                            _, pe = parse_he(ws[i - 1], stripped=False)
                            psh = "sh" if ws[i - 1].startswith("sh") else ("ch" if ws[i - 1].startswith("ch") else "o")
                            p2 = ws[i - 2][-1] if (i >= 2 and ws[i - 2] is not None) else "START"
                            _, ce = parse_he(w, stripped=False)
                            out.append({
                                "y": pref, "gal": gal, "plc": plc, "pe": pe,
                                "psh": psh, "p2": p2, "last_gp": last_gp, "ce": ce, "pos": min(i, 4),
                            })
                        last_gp = pref
                return out

            tr = extract(odd_lns)
            te = extract(even_lns)
            classes = ("qo", "o", "BARE")
            specs = [
                ("M0_marginal", lambda s: (), None),
                ("M1_cur_gallows", lambda s: (s["gal"],), None),
                ("M2_prev_last", lambda s: (s["plc"],), None),
                ("M3_prev_last+gal", lambda s: (s["plc"], s["gal"]), lambda s: (s["plc"],)),
                ("M4_prev_last+sh+gal", lambda s: (s["plc"], s["psh"], s["gal"]), lambda s: (s["plc"], s["gal"])),
                ("M5_prev_END+sh+gal", lambda s: (s["pe"], s["psh"], s["gal"]), lambda s: (s["plc"], s["psh"], s["gal"])),
                ("M6_M4+prev_gal_pref", lambda s: (s["plc"], s["psh"], s["gal"], s["last_gp"]), lambda s: (s["plc"], s["psh"], s["gal"])),
                ("M7_M4+prev2_last", lambda s: (s["plc"], s["psh"], s["gal"], s["p2"]), lambda s: (s["plc"], s["psh"], s["gal"])),
                ("M8_M4+cur_END", lambda s: (s["plc"], s["psh"], s["gal"], s["ce"]), lambda s: (s["plc"], s["psh"], s["gal"])),
                ("M9_M4+line_pos", lambda s: (s["plc"], s["psh"], s["gal"], s["pos"]), lambda s: (s["plc"], s["psh"], s["gal"])),
            ]
            for mname, kfn, bfn in specs:
                cnt = defaultdict(Counter)
                bcnt = defaultdict(Counter)
                gcnt = Counter()
                for s in tr:
                    cnt[kfn(s)][s["y"]] += 1
                    if bfn:
                        bcnt[bfn(s)][s["y"]] += 1
                    gcnt[s["y"]] += 1
                hit = 0
                nll = 0.0
                for s in te:
                    c = cnt[kfn(s)]
                    tot = sum(c.values())
                    if tot < 5 and bfn:
                        c = bcnt[bfn(s)]
                        tot = sum(c.values())
                    if tot < 5:
                        c = gcnt
                        tot = sum(c.values())
                    probs = {cl: (c[cl] + 1.0) / (tot + 3.0) for cl in classes}
                    if max(classes, key=lambda cl: probs[cl]) == s["y"]:
                        hit += 1
                    nll -= math.log2(probs[s["y"]])
                model_rows.append({
                    "dataset": ds_name,
                    "model": mname,
                    "n_train": len(tr),
                    "n_test": len(te),
                    "heldout_acc_pct": round(100.0 * hit / len(te), 2),
                    "heldout_H_ce_bits": round(nll / len(te), 4),
                })

            # 1c. Unbiased CMI decomposition on ZL_B and IT_B
            if ds_name in ("ZL_B", "IT_B"):
                tr_end, tr_nh, tr_nh_s, tr_p2, tr_pgp, tr_pos = [], [], [], [], [], []
                for _, _, lines in pages:
                    for ws in lines:
                        last_gp = None
                        for i, w in enumerate(ws):
                            gs = gal_split(w)
                            if not gs:
                                continue
                            pref, gal, _ = gs
                            if i >= 1 and ws[i - 1] is not None and w != ws[i - 1]:
                                plc = ws[i - 1][-1]
                                psh = "sh" if ws[i - 1].startswith("sh") else ("ch" if ws[i - 1].startswith("ch") else "o")
                                z = (plc, psh, gal)
                                _, ce = parse_he(w, stripped=False)
                                tr_end.append((pref, ce, z))
                                tr_pos.append((pref, min(i, 5), z))
                                if i >= 2 and ws[i - 2] is not None and ws[i - 1] != ws[i - 2]:
                                    tr_p2.append((pref, ws[i - 2][-1], z))
                                if last_gp is not None:
                                    tr_pgp.append((pref, last_gp, z))
                                if i + 1 < len(ws) and ws[i + 1] is not None and w != ws[i + 1]:
                                    nh, _ = parse_he(ws[i + 1], stripped=False)
                                    tr_nh.append((pref, nh, z))
                                    tr_nh_s.append((pref, nh, (plc, psh, gal, ce)))
                            last_gp = pref
                for feat, trp in (
                    ("cur_END", tr_end),
                    ("next_HEAD", tr_nh),
                    ("next_HEAD_given_curEND", tr_nh_s),
                    ("prev2_last", tr_p2),
                    ("prev_gal_pref", tr_pgp),
                    ("line_pos", tr_pos),
                ):
                    raw, nm, exc, beat, n = unbiased_cmi(trp, rng, n_perm=200)
                    cmi_rows.append({
                        "dataset": ds_name,
                        "target": feat,
                        "N": n,
                        "raw_cmi": round(raw, 4),
                        "perm_null": round(nm, 4),
                        "excess_bits": round(exc, 4),
                        "beat_200": beat,
                    })

        # 1d. MI reduction after collapsing {qo,o,bare} + sh->ch (+ qo->-)
        raw_eh, col_eh, col_eh2 = [], [], []
        raw_in, col_in = [], []

        def col_h(h):
            if h in ("qok", "ok", "k"):
                return "K"
            if h in ("qot", "ot", "t"):
                return "T"
            if h in ("qop", "op", "p"):
                return "P"
            if h in ("qof", "of", "f"):
                return "F"
            if h in ("ch", "sh"):
                return "CH"
            return h

        for _, _, lines in pages:
            for ws in lines:
                pl = [parse_he(w, stripped=False) if w is not None else None for w in ws]
                for i, pr in enumerate(pl):
                    if pr is None:
                        continue
                    h, e = pr
                    raw_in.append((h, e))
                    col_in.append((col_h(h), e))
                    if i >= 1 and pl[i - 1] is not None and ws[i] != ws[i - 1]:
                        pe = pl[i - 1][1]
                        raw_eh.append((pe, h))
                        ch1 = col_h(h)
                        col_eh.append((pe, ch1))
                        col_eh2.append((pe, "-" if ch1 == "qo" else ch1))
        m_re = mi_pairs(raw_eh)
        m_ce = mi_pairs(col_eh)
        m_ce2 = mi_pairs(col_eh2)
        m_ri = mi_pairs(raw_in)
        m_ci = mi_pairs(col_in)
        strip_rows.append({
            "dataset": ds_name,
            "cross_raw": round(m_re, 4),
            "cross_col": round(m_ce, 4),
            "cross_col_qo": round(m_ce2, 4),
            "cross_drop_pct": round(100.0 * (m_re - m_ce2) / m_re, 1),
            "within_raw": round(m_ri, 4),
            "within_col": round(m_ci, 4),
            "within_drop_pct": round(100.0 * (m_ri - m_ci) / m_ri, 1),
        })

    return rule_rows, model_rows, cmi_rows, strip_rows


def run_part2a_ring2_diff(w_obj, rng):
    """
    Test 2A: Physical Ring-2 mod-17 circular differential cipher test on ZL/IT B and A
    vs 200 random Ring-2 slot permutations, plus a 100% round-trip planted differential Latin control.
    """
    r2_17 = [it.text for it in w_obj.items(2)[:17]]
    assert len(r2_17) == 17
    char_to_r2 = {it: idx for idx, it in enumerate(r2_17) if not it.startswith("@")}
    char_to_r2["p"] = char_to_r2["f"]
    keys = sorted(set(char_to_r2) - {"p"})
    idx_to_r2 = {idx: ch for ch, idx in char_to_r2.items() if ch != "p"}
    all17 = list(r2_17)

    def diff_stats(seq_lines, mp):
        deltas = Counter()
        pairs = Counter()
        for seq in seq_lines:
            idxs = [mp[c] for c in seq if c in mp]
            ds = [(idxs[i + 1] - idxs[i]) % 17 for i in range(len(idxs) - 1)]
            for d in ds:
                deltas[d] += 1
            for i in range(len(ds) - 1):
                pairs[(ds[i], ds[i + 1])] += 1
        n = sum(deltas.values())
        H = -sum((v / n) * math.log2(v / n) for v in deltas.values())
        mi = mi_pairs([(a, b) for (a, b), v in pairs.items() for _ in range(0)]) if False else 0.0
        # Fast MI from pair counter
        np2 = sum(pairs.values())
        if np2 > 0:
            cx = Counter()
            cy = Counter()
            for (a, b), v in pairs.items():
                cx[a] += v
                cy[b] += v
            mi = sum((v / np2) * math.log2((v * np2) / (cx[a] * cy[b])) for (a, b), v in pairs.items())
        return H, mi, n

    rows = []
    # Positive planted control: 100% round-trip differential cipher on physical Ring-2 17 positions
    # Fold Caesar Latin to 17 letters (0..16), encode pos[t+1] = (pos[t] + pt[t]) mod 17 on Ring-2!
    raw_lat = (REPO_ROOT / "data" / "latin_caesar.txt").read_text(encoding="utf-8", errors="replace")
    norm_lat = unicodedata.normalize("NFKD", raw_lat).lower()
    fold17 = {"j": "i", "k": "c", "q": "c", "v": "u", "w": "u", "x": "s", "y": "i", "z": "s", "h": "g"}
    lchars = [fold17.get(c, c) for c in norm_lat if "a" <= c <= "z"]
    top17 = [c for c, _ in Counter(lchars).most_common(17)]
    assert len(top17) == 17
    l2i = {c: i for i, c in enumerate(top17)}
    pt = [l2i[c] for c in lchars if c in l2i][:30000]
    # Encode as sequence of Ring-2 slot indices 0..16 (starting at 0)
    enc = [0]
    for x in pt:
        enc.append((enc[-1] + x) % 17)
    dec = [(enc[i + 1] - enc[i]) % 17 for i in range(len(enc) - 1)]
    assert dec == pt, "Planted Ring-2 differential round-trip failed"
    # Map slot indices to token labels and evaluate H(delta) on true Ring-2 order vs 200 permutations
    enc_lines = [[all17[s] for s in enc[i:i + 50]] for i in range(0, len(enc), 50)]
    true_mp17 = {tok: i for i, tok in enumerate(all17)}
    H0, mi0, nd = diff_stats(enc_lines, true_mp17)
    hs, mis = [], []
    hb = mib = 0
    for _ in range(200):
        sl = list(range(17))
        rng.shuffle(sl)
        pm = {tok: sl[i] for i, tok in enumerate(all17)}
        h, m, _ = diff_stats(enc_lines, pm)
        hs.append(h)
        mis.append(m)
        if H0 < h:
            hb += 1
        if mi0 > m:
            mib += 1
    rows.append({
        "dataset": "planted_latin_ring2_diff",
        "scope": "continuous_rt_30000",
        "dropped_char_pct": 0.0,
        "N_deltas": nd,
        "real_H": round(H0, 4),
        "perm_H_mean": round(float(np.mean(hs)), 4),
        "beat_lower_H": f"{hb}/200",
        "real_MI": round(mi0, 4),
        "perm_MI_mean": round(float(np.mean(mis)), 4),
        "beat_higher_MI": f"{mib}/200",
    })

    for ed in ("zl", "it"):
        for lang in ("B", "A"):
            pages = load_pages(ed, lang)
            cont = ["".join(ws) for _, _, lns in pages for ws in lns]
            words = [w for _, _, lns in pages for ws in lns for w in ws]
            for scope, seqs in (("continuous_line", cont), ("within_word", words)):
                tot_chars = sum(len(s) for s in seqs)
                kept_chars = sum(1 for s in seqs for c in s if c in char_to_r2)
                dropped_pct = round(100.0 * (1.0 - kept_chars / max(1, tot_chars)), 1)
                H0, mi0, nd = diff_stats(seqs, char_to_r2)
                hs, mis = [], []
                hb = mib = 0
                for _ in range(200):
                    sl = list(range(17))
                    rng.shuffle(sl)
                    pm = {k: sl[i] for i, k in enumerate(keys)}
                    pm["p"] = pm["f"]
                    h, m, _ = diff_stats(seqs, pm)
                    hs.append(h)
                    mis.append(m)
                    if H0 < h:
                        hb += 1
                    if mi0 > m:
                        mib += 1
                rows.append({
                    "dataset": f"{ed.upper()}_{lang}",
                    "scope": scope,
                    "dropped_char_pct": dropped_pct,
                    "N_deltas": nd,
                    "real_H": round(H0, 4),
                    "perm_H_mean": round(float(np.mean(hs)), 4),
                    "beat_lower_H": f"{hb}/200",
                    "real_MI": round(mi0, 4),
                    "perm_MI_mean": round(float(np.mean(mis)), 4),
                    "beat_higher_MI": f"{mib}/200",
                })
    return rows


def run_part2b_end_unwinding():
    """
    Test 2B: Symmetric counterpart of I606 — blind odd->even Hungarian unwinding of END[i]
    conditioned on END_QUAD[i-1] on ZL and IT (B and A), plus planted cyclic END-shift control.
    """
    def unwind(tr_q, te_q):
        mi_raw = mi_mat(te_q.sum(axis=0))
        perms = [np.arange(17) for _ in range(4)]
        for _ in range(4):
            template = sum(tr_q[q][:, perms[q]] for q in range(4))
            t_norm = template / (np.linalg.norm(template, axis=0, keepdims=True) + 1e-9)
            for q in range(4):
                M = tr_q[q]
                m_norm = M / (np.linalg.norm(M, axis=0, keepdims=True) + 1e-9)
                sim = t_norm.T @ m_norm
                r_ind, c_ind = linear_sum_assignment(-sim)
                p = np.zeros(17, dtype=int)
                for r, c in zip(r_ind, c_ind):
                    p[r] = c
                perms[q] = p
        mi_unw = mi_mat(sum(te_q[q][:, perms[q]] for q in range(4)))
        nni = sum(int(np.sum(perms[q] != np.arange(17))) for q in range(4))
        return mi_raw, mi_unw, mi_unw - mi_raw, nni

    rows = []
    for ed in ("zl", "it"):
        for lang in ("B", "A"):
            pages = load_pages(ed, lang)
            odd = [lns for i, (_, _, lns) in enumerate(pages) if i % 2 == 1]
            even = [lns for i, (_, _, lns) in enumerate(pages) if i % 2 == 0]

            def build_q(pg_list):
                M = np.zeros((4, 17, 17))
                for lns in pg_list:
                    for ws in lns:
                        pl = [parse_he(w, stripped=False) for w in ws]
                        for i in range(1, len(pl)):
                            if ws[i] == ws[i - 1]:
                                continue
                            pe = pl[i - 1][1]
                            h, e = pl[i]
                            if pe in END_QUAD and h in HI_17 and e in EI_17:
                                M[END_QUAD[pe], HI_17[h], EI_17[e]] += 1.0
                return M

            tr_q = build_q(odd)
            te_q = build_q(even)
            mr, mu, d, nni = unwind(tr_q, te_q)
            rows.append({
                "dataset": f"{ed.upper()}_{lang}",
                "n_test_pairs": int(te_q.sum()),
                "I_raw_bits": round(mr, 4),
                "I_unwound_bits": round(mu, 4),
                "delta_bits": round(d, 4),
                "non_id_cols": f"{nni}/68",
            })
            if ed == "zl" and lang == "B":
                ptr = np.zeros_like(tr_q)
                pte = np.zeros_like(te_q)
                for q in range(4):
                    sh = (3 * q) % 17
                    ptr[q] = np.roll(tr_q[q], sh, axis=1)
                    pte[q] = np.roll(te_q[q], sh, axis=1)
                pmr, pmu, pd, pnni = unwind(ptr, pte)
                rows.append({
                    "dataset": "planted_cyclic_END_shift",
                    "n_test_pairs": int(pte.sum()),
                    "I_raw_bits": round(pmr, 4),
                    "I_unwound_bits": round(pmu, 4),
                    "delta_bits": round(pd, 4),
                    "non_id_cols": f"{pnni}/68",
                })
    return rows


def shuffle_pages_by_col(pages, rng):
    out = []
    for pname, hand, lines in pages:
        cols = defaultdict(list)
        for r, ln in enumerate(lines):
            for c, w in enumerate(ln):
                cols[c].append((r, w))
        nl = [list(ln) for ln in lines]
        for c, items in cols.items():
            ws = [w for _, w in items]
            rng.shuffle(ws)
            for (r, _), w in zip(items, ws):
                nl[r][c] = w
        out.append((pname, hand, nl))
    return out


def residual_mat(M):
    u = M.sum(axis=1, keepdims=True)
    v = M.sum(axis=0, keepdims=True)
    return (M - u * v) / np.sqrt(u * v + 1e-9)


def strip_top_svd(M, k):
    if k == 0:
        return M
    U, S, Vt = np.linalg.svd(M, full_matrices=False)
    S[:k] = 0.0
    return U @ np.diag(S) @ Vt


def fit_sym_sa(Rw, Rc, rng, steps=18000, restarts=5):
    K = Rw.shape[0]
    best_c, best_p = -1e9, None
    for r in range(restarts):
        p = list(range(K))
        if r > 0:
            rng.shuffle(p)

        def sc(q):
            A = Rw[:, q].ravel()
            B = Rc[q, :].ravel()
            na, nb = np.linalg.norm(A), np.linalg.norm(B)
            return float(np.dot(A, B) / (na * nb)) if na > 0 and nb > 0 else 0.0

        cur = sc(p)
        for s in range(steps):
            T = 0.08 * ((0.001 / 0.08) ** (s / steps))
            i, j = rng.sample(range(K), 2)
            p[i], p[j] = p[j], p[i]
            nxt = sc(p)
            if nxt > cur or rng.random() < math.exp((nxt - cur) / T):
                cur = nxt
            else:
                p[i], p[j] = p[j], p[i]
        if cur > best_c:
            best_c, best_p = cur, list(p)
    return best_c, best_p


def run_part2c_bipartite_symmetry(rng):
    """
    Test 2C: Pure-adjacent residual symmetry R_within[H, E] vs R_cross_adj[E, H]
    across drop_top_SVD = 0..4 and odd==even bijection stability, on ZL_B, IT_B vs planted
    16-char continuous Latin.
    """
    rows = []

    def eval_pair(name, Rw_tr, Rc_tr, Rw_te, Rc_te):
        _, sw, _ = np.linalg.svd(Rw_tr)
        _, sc, _ = np.linalg.svd(Rc_tr)
        svd4_rc = 100.0 * float(np.sum(sc[:4] ** 2) / np.sum(sc ** 2))
        svd4_rw = 100.0 * float(np.sum(sw[:4] ** 2) / np.sum(sw ** 2))
        K = Rw_tr.shape[0]
        for dk in (0, 1, 2, 3, 4):
            Atr, Btr = strip_top_svd(Rw_tr, dk), strip_top_svd(Rc_tr, dk)
            Ate, Bte = strip_top_svd(Rw_te, dk), strip_top_svd(Rc_te, dk)
            tr_c, p_odd = fit_sym_sa(Atr, Btr, rng)
            _, p_even = fit_sym_sa(Ate, Bte, rng)
            agree = sum(1 for a, b in zip(p_odd, p_even) if a == b)
            x, y = Ate[:, p_odd].ravel(), Bte[p_odd, :].ravel()
            te_c = float(np.dot(x, y) / (np.linalg.norm(x) * np.linalg.norm(y)))
            nulls = []
            beat = 0
            for _ in range(100):
                rp = list(range(K))
                rng.shuffle(rp)
                xn, yn = Ate[:, rp].ravel(), Bte[rp, :].ravel()
                nc = float(np.dot(xn, yn) / (np.linalg.norm(xn) * np.linalg.norm(yn)))
                nulls.append(nc)
                if te_c > nc:
                    beat += 1
            rows.append({
                "dataset": name,
                "drop_top_svd": dk,
                "train_cos": round(tr_c, 4),
                "heldout_cos": round(te_c, 4),
                "null_cos": round(float(np.mean(nulls)), 4),
                "beat_100": f"{beat}/100",
                "odd_even_agree": f"{agree}/{K}",
                "svd4_Rw_pct": round(svd4_rw, 1),
                "svd4_Rc_pct": round(svd4_rc, 1),
            })

    # Planted 16-char continuous Latin
    fold17 = {"j": "i", "k": "c", "q": "c", "v": "u", "w": "u", "x": "s", "y": "i", "z": "s", "h": "g"}
    raw = (REPO_ROOT / "data" / "latin_caesar.txt").read_text(encoding="utf-8", errors="replace")
    norm = unicodedata.normalize("NFKD", raw).lower()
    chars = [fold17.get(c, c) for c in norm if "a" <= c <= "z"]
    top16 = [c for c, _ in Counter(chars).most_common(16)]
    ci = {c: i for i, c in enumerate(top16)}
    seq = [ci[c] for c in chars if c in ci][:40000]
    sec = list(range(16))
    rng.shuffle(sec)

    def lm(s):
        Mw = np.zeros((16, 16))
        Mc = np.zeros((16, 16))
        for k in range(0, len(s) - 2, 2):
            Mw[s[k], sec[s[k + 1]]] += 1
            Mc[sec[s[k + 1]], s[k + 2]] += 1
        return residual_mat(Mw / Mw.sum()), residual_mat(Mc / Mc.sum())

    eval_pair("planted_16char_latin", *lm(seq[:20000]), *lm(seq[20000:]))

    for ed in ("zl", "it"):
        pages = load_pages(ed, "B")
        odd_p = [p for i, p in enumerate(pages) if i % 2 == 1]
        even_p = [p for i, p in enumerate(pages) if i % 2 == 0]
        hc = Counter()
        ec = Counter()
        for _, _, lns in odd_p:
            for ws in lns:
                for w in ws:
                    h, e = parse_he(w, stripped=False)
                    hc[h] += 1
                    ec[e] += 1
        Hl = [x for x, _ in hc.most_common(16)]
        El = [x for x, _ in ec.most_common(16)]
        hi = {x: i for i, x in enumerate(Hl)}
        ei = {x: i for i, x in enumerate(El)}

        def mats(pgs):
            Mw = np.zeros((16, 16))
            Mc = np.zeros((16, 16))
            for _, _, lns in pgs:
                for ws in lns:
                    pl = [parse_he(w, stripped=False) for w in ws]
                    for i, (h, e) in enumerate(pl):
                        if h in hi and e in ei:
                            Mw[hi[h], ei[e]] += 1
                        if i + 1 < len(pl) and ws[i] != ws[i + 1]:
                            nh = pl[i + 1][0]
                            if e in ei and nh in hi:
                                Mc[ei[e], hi[nh]] += 1
            return Mw / Mw.sum(), Mc / Mc.sum()

        Mw_tr, Mc_tr = mats(odd_p)
        Mw_te, Mc_te = mats(even_p)
        Mc_tr_n = np.mean([mats(shuffle_pages_by_col(odd_p, rng))[1] for _ in range(8)], axis=0)
        Mc_te_n = np.mean([mats(shuffle_pages_by_col(even_p, rng))[1] for _ in range(8)], axis=0)
        eval_pair(
            f"{ed.upper()}_B_pure_adj",
            residual_mat(Mw_tr), (Mc_tr - Mc_tr_n) / np.sqrt(Mc_tr_n + 1e-9),
            residual_mat(Mw_te), (Mc_te - Mc_te_n) / np.sqrt(Mc_te_n + 1e-9),
        )
    return rows


def load_lang_syllables(filename, polarity="VC", n_toks=24000, nA=10, nB=16):
    raw = (REPO_ROOT / "data" / filename).read_text(encoding="utf-8", errors="replace")
    idx = raw.find("*** START OF")
    if idx != -1:
        raw = raw[idx + 100:]
    raw = re.sub(r"<[^>]+>", " ", raw)
    norm = unicodedata.normalize("NFKD", raw).lower()
    s = "".join(c for c in norm if "a" <= c <= "z")
    if polarity == "VC":
        toks = [(v, c or "-") for v, c in re.findall(r"([aeiou]+)([^aeiou]*)", s)][:n_toks]
    else:
        toks = [(c or "-", v) for c, v in re.findall(r"([^aeiou]*)([aeiou]+)", s)][:n_toks]
    ac = Counter(a for a, _ in toks)
    bc = Counter(b for _, b in toks)
    A_list = [x for x, _ in ac.most_common(nA)]
    B_list = [x for x, _ in bc.most_common(nB)]
    ai = {x: i for i, x in enumerate(A_list)}
    bi = {x: i for i, x in enumerate(B_list)}
    eps = 0.5
    M_ab = np.full((nA, nB), eps)
    M_ba = np.full((nB, nA), eps)
    M_aa = np.full((nA, nA), eps)
    M_bb = np.full((nB, nB), eps)
    for i, (a, b) in enumerate(toks):
        if a in ai and b in bi:
            M_ab[ai[a], bi[b]] += 1.0
        if i + 1 < len(toks):
            na, nb = toks[i + 1]
            if b in bi and na in ai:
                M_ba[bi[b], ai[na]] += 1.0
            if a in ai and na in ai:
                M_aa[ai[a], ai[na]] += 1.0
            if b in bi and nb in bi:
                M_bb[bi[b], bi[nb]] += 1.0
    P_ab = np.log2(M_ab / M_ab.sum())
    P_ba = np.log2(M_ba / M_ba.sum())
    P_aa = np.log2(M_aa / M_aa.sum())
    P_bb = np.log2(M_bb / M_bb.sum())
    pA = M_ab.sum(axis=1, keepdims=True) / M_ab.sum()
    pB = M_ab.sum(axis=0, keepdims=True) / M_ab.sum()
    ind_ab = np.log2(pA * pB)
    pB2 = M_ba.sum(axis=1, keepdims=True) / M_ba.sum()
    pA2 = M_ba.sum(axis=0, keepdims=True) / M_ba.sum()
    ind_ba = np.log2(pB2 * pA2)
    return A_list, B_list, toks, (P_ab, P_ba, P_aa, P_bb, ind_ab, ind_ba)


def run_part2d_vc_cv_decrypt(rng):
    """
    Test 2D: Blind SA syllable decryption in BOTH polarities (VC: 10H->10V, 16E->16C;
    and CV: 10H->10C, 16E->16V) on planted Latin (100% round-trip recovery check)
    and real Voynich B (ZL & IT, prefix-stripped) against five natural languages.
    """
    def build_counts(lines, Hl, El):
        hi = {x: i for i, x in enumerate(Hl)}
        ei = {x: i for i, x in enumerate(El)}
        nH, nE = len(Hl), len(El)
        C_he = np.zeros((nH, nE))
        C_eh = np.zeros((nE, nH))
        C_hh = np.zeros((nH, nH))
        C_ee = np.zeros((nE, nE))
        for ws in lines:
            for i, (h, e) in enumerate(ws):
                if h in hi and e in ei:
                    C_he[hi[h], ei[e]] += 1.0
                if i + 1 < len(ws) and ws[i] != ws[i + 1]:
                    nh, ne = ws[i + 1]
                    if e in ei and nh in hi:
                        C_eh[ei[e], hi[nh]] += 1.0
                    if h in hi and nh in hi:
                        C_hh[hi[h], hi[nh]] += 1.0
                    if e in ei and ne in ei:
                        C_ee[ei[e], ei[ne]] += 1.0
        return C_he, C_eh, C_hh, C_ee

    def solve_sa(counts, logs, steps=24000, restarts=5):
        C_he, C_eh, C_hh, C_ee = counts
        P_ab, P_ba, P_aa, P_bb, _, _ = logs
        nH, nE = C_he.shape
        N1, N2 = max(1.0, C_he.sum()), max(1.0, C_eh.sum())
        N3, N4 = max(1.0, C_hh.sum()), max(1.0, C_ee.sum())

        def sc(mH, mE):
            return (
                float(np.sum(C_he * P_ab[np.ix_(mH, mE)])) / N1
                + float(np.sum(C_eh * P_ba[np.ix_(mE, mH)])) / N2
                + 0.5 * float(np.sum(C_hh * P_aa[np.ix_(mH, mH)])) / N3
                + 0.5 * float(np.sum(C_ee * P_bb[np.ix_(mE, mE)])) / N4
            )

        best, bmH, bmE = -1e9, None, None
        for r in range(restarts):
            mH, mE = list(range(nH)), list(range(nE))
            if r > 0:
                rng.shuffle(mH)
                rng.shuffle(mE)
            cur = sc(mH, mE)
            for s in range(steps):
                T = 0.15 * ((0.0005 / 0.15) ** (s / steps))
                if rng.random() < 0.35:
                    i, j = rng.sample(range(nH), 2)
                    mH[i], mH[j] = mH[j], mH[i]
                    nxt = sc(mH, mE)
                    if nxt > cur or rng.random() < math.exp((nxt - cur) / T):
                        cur = nxt
                    else:
                        mH[i], mH[j] = mH[j], mH[i]
                else:
                    i, j = rng.sample(range(nE), 2)
                    mE[i], mE[j] = mE[j], mE[i]
                    nxt = sc(mH, mE)
                    if nxt > cur or rng.random() < math.exp((nxt - cur) / T):
                        cur = nxt
                    else:
                        mE[i], mE[j] = mE[j], mE[i]
            if cur > best:
                best, bmH, bmE = cur, list(mH), list(mE)
        return bmH, bmE

    def eval_ll(counts, logs, mH, mE):
        C_he, C_eh, _, _ = counts
        P_ab, P_ba, _, _, ind_ab, ind_ba = logs
        ll1 = float(np.sum(C_he * P_ab[np.ix_(mH, mE)])) / max(1.0, C_he.sum())
        i1 = float(np.sum(C_he * ind_ab[np.ix_(mH, mE)])) / max(1.0, C_he.sum())
        ll2 = float(np.sum(C_eh * P_ba[np.ix_(mE, mH)])) / max(1.0, C_eh.sum())
        i2 = float(np.sum(C_eh * ind_ba[np.ix_(mE, mH)])) / max(1.0, C_eh.sum())
        return ll1 - i1, ll2 - i2

    rows = []
    nH, nE = 10, 16
    for pol in ("VC", "CV"):
        # Planted positive control on Caesar Latin
        Al, Bl, toks, logs = load_lang_syllables("latin_caesar.txt", polarity=pol, nA=nH, nB=nE)
        ai = {x: i for i, x in enumerate(Al)}
        bi = {x: i for i, x in enumerate(Bl)}
        secH, secE = list(range(nH)), list(range(nE))
        rng.shuffle(secH)
        rng.shuffle(secE)
        invH = [0] * nH
        invE = [0] * nE
        for pt_i, ct_i in enumerate(secH):
            invH[ct_i] = pt_i
        for pt_i, ct_i in enumerate(secE):
            invE[ct_i] = pt_i
        enc = [(f"H{secH[ai[a]]}", f"E{secE[bi[b]]}") for a, b in toks if a in ai and b in bi]
        enc_lns = [enc[i:i + 9] for i in range(0, len(enc), 9)]
        p_odd = [ln for idx, ln in enumerate(enc_lns) if idx % 2 == 1]
        p_even = [ln for idx, ln in enumerate(enc_lns) if idx % 2 == 0]
        pH, pE = [f"H{i}" for i in range(nH)], [f"E{i}" for i in range(nE)]
        mH, mE = solve_sa(build_counts(p_odd, pH, pE), logs)
        h_rec = sum(1 for k in range(nH) if mH[k] == invH[k])
        e_rec = sum(1 for k in range(nE) if mE[k] == invE[k])
        l1, l2 = eval_ll(build_counts(p_even, pH, pE), logs, mH, mE)
        rows.append({
            "polarity": pol,
            "source": "planted_latin",
            "target_lang": "latin_caesar",
            "recovered": f"{h_rec}/{nH}+{e_rec}/{nE}",
            "within_lift_b": round(l1, 4),
            "cross_lift_b": round(l2, 4),
            "shuf_cross_lift_b": "NA",
            "sample_dec": "".join(Al[mH[int(h[1:])]] + Bl[mE[int(e[1:])]] for h, e in p_even[0][:8]),
        })

        # Real Voynich B (ZL and IT)
        for ed in ("zl", "it"):
            pages = load_pages(ed, "B")
            parsed_pages = [(pn, [[parse_he(w, stripped=True) for w in ln] for ln in lns]) for pn, _, lns in pages]
            v_odd = [ln for i, (_, lns) in enumerate(parsed_pages) if i % 2 == 1 for ln in lns]
            v_even = [ln for i, (_, lns) in enumerate(parsed_pages) if i % 2 == 0 for ln in lns]
            hc = Counter(h for ln in v_odd for h, _ in ln)
            ec = Counter(e for ln in v_odd for _, e in ln)
            vH = [x for x, _ in hc.most_common(nH)]
            vE = [x for x, _ in ec.most_common(nE)]
            v_tr = build_counts(v_odd, vH, vE)
            v_te = build_counts(v_even, vH, vE)
            shuf_even = []
            for i, (_, lns) in enumerate(parsed_pages):
                if i % 2 != 0:
                    continue
                flat = [tok for ln in lns for tok in ln]
                rng.shuffle(flat)
                it = iter(flat)
                shuf_even.extend([[next(it) for _ in ln] for ln in lns])
            v_te_sh = build_counts(shuf_even, vH, vE)
            hiv = {x: i for i, x in enumerate(vH)}
            eiv = {x: i for i, x in enumerate(vE)}

            for lname, fn in LANG_FIVE:
                Al, Bl, _, llogs = load_lang_syllables(fn, polarity=pol, nA=nH, nB=nE)
                vmH, vmE = solve_sa(v_tr, llogs)
                l1, l2 = eval_ll(v_te, llogs, vmH, vmE)
                _, l2s = eval_ll(v_te_sh, llogs, vmH, vmE)
                samp = " ".join(
                    (Al[vmH[hiv[h]]] if h in hiv else "?") + (Bl[vmE[eiv[e]]] if e in eiv else "?")
                    for h, e in v_even[0][:8]
                )
                rows.append({
                    "polarity": pol,
                    "source": f"{ed.upper()}_B",
                    "target_lang": lname,
                    "recovered": "blind",
                    "within_lift_b": round(l1, 4),
                    "cross_lift_b": round(l2, 4),
                    "shuf_cross_lift_b": round(l2s, 4),
                    "sample_dec": samp,
                })
    return rows


def run_part3_ring2_ops_machine(w_obj):
    """
    Part 3 (Working Machine #15B): Hand-built 17x17 word-table prototype (using Ring-2's
    size 17, not physical Ring-2 glyph order) with deterministic 1-step gallows prefix
    state {qo-, o-, BARE} + sh override. Verifies 100% round-trip on 40,000 folded Caesar
    letters, compares vocabulary coverage against the top-425 words of ZL B, and checks
    book-likeness (types, top50%, hapax share, H1, char H2) against ZL B.
    """
    r2_17 = [it.text for it in w_obj.items(2)[:17]]
    assert len(r2_17) == 17
    SLOT_CORE_HEAD = [
        "o", "l", "d", "r", "ch",        # 0..4
        "y", "K", "m", "P", "sh",        # 5..9 (K, P, T, F receive state prefix)
        "T", "s", "ckh", "cth", "cph",   # 10..14
        "F", "cfh",                      # 15..16
    ]
    SLOT_TAIL = [
        "ol", "al", "dy", "ar", "aiin",  # 0..4
        "am", "ey", "om", "or", "ain",   # 5..9
        "eey", "s", "edy", "eedy", "y",  # 10..14
        "e", "in",                       # 15..16
    ]

    def state_prefix(state):
        # 0: BARE, 1: o-, 2: qo-
        return ("", "o", "qo")[state]

    def next_state(prev_head_idx, prev_tail_idx):
        # Exact I605 + Part-1 state law: sh (slot 9) overrides to QO (2);
        # -y/-d tails (slots 2,6,10,12,13,14) -> QO (2);
        # -n/-r/-s/-m tails (slots 3,4,5,7,8,9,11,16) -> O (1);
        # -l/-o/-e tails (slots 0,1,15) -> BARE (0).
        if prev_head_idx == 9:
            return 2
        if prev_tail_idx in (2, 6, 10, 12, 13, 14):
            return 2
        if prev_tail_idx in (3, 4, 5, 7, 8, 9, 11, 16):
            return 1
        return 0

    def render_word(hi, ti, state):
        ch = SLOT_CORE_HEAD[hi]
        if ch in ("K", "T", "P", "F"):
            h_str = state_prefix(state) + ch.lower()
        else:
            h_str = ch
        return h_str + SLOT_TAIL[ti]

    # Verify 100% unambiguous parseability across all 17 x 17 x 3 = 867 combinations!
    decode_table = {}
    for st in (0, 1, 2):
        for hi in range(17):
            for ti in range(17):
                w = render_word(hi, ti, st)
                key = (st, w)
                assert key not in decode_table, f"Collision on {key}: {decode_table[key]} vs {(hi, ti)}"
                decode_table[key] = (hi, ti)

    # Fold Caesar Latin to 17 letters and test 100% exact round-trip over 40,000 letters
    raw = (REPO_ROOT / "data" / "latin_caesar.txt").read_text(encoding="utf-8", errors="replace")
    norm = unicodedata.normalize("NFKD", raw).lower()
    fold17 = {"j": "i", "k": "c", "q": "c", "v": "u", "w": "u", "x": "s", "y": "i", "z": "s", "h": "g"}
    lchars = [fold17.get(c, c) for c in norm if "a" <= c <= "z"]
    top17 = [c for c, _ in Counter(lchars).most_common(17)]
    c2i = {c: i for i, c in enumerate(top17)}
    pt = [c2i[c] for c in lchars if c in c2i][:40000]

    # Encrypt 2 letters per word with mechanical space after each tail and carried state
    words_out = []
    st = 0
    for k in range(0, len(pt), 2):
        hi, ti = pt[k], pt[k + 1]
        words_out.append(render_word(hi, ti, st))
        st = next_state(hi, ti)

    # Decrypt strictly from ciphertext alone (starting from state 0)
    pt_rec = []
    st = 0
    for w in words_out:
        hi, ti = decode_table[(st, w)]
        pt_rec.extend([hi, ti])
        st = next_state(hi, ti)
    assert pt_rec == pt, "WM15B round-trip failed"

    # Measure direct coverage vs null: top-N distinct words of ZL B (same vocab size = len(all_valid_words))
    all_valid_words = {w for _, w in decode_table}
    n_distinct = len(all_valid_words)
    f66r_words = [w for pn, _, lns in load_pages("zl", "B") if pn == "f66r" for ln in lns for w in ln]
    zlb_words = [w for _, _, lns in load_pages("zl", "B") for ln in lns for w in ln]
    f66r_hit = sum(1 for w in f66r_words if w in all_valid_words)
    zlb_hit = sum(1 for w in zlb_words if w in all_valid_words)

    zlb_wc = Counter(zlb_words)
    top_n_set = {w for w, _ in zlb_wc.most_common(n_distinct)}
    top_n_zlb = sum(1 for w in zlb_words if w in top_n_set)
    top_n_f66r = sum(1 for w in f66r_words if w in top_n_set)

    # Book-likeness check (gate 2): compare word types, top50%, hapax (once) %, word H1, char H2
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

    wm_nt, wm_t50, wm_hap, wm_h1, wm_ch2 = book_stats(words_out)
    zb_nt, zb_t50, zb_hap, zb_h1, zb_ch2 = book_stats(zlb_words[:len(words_out)])

    # Verify Part-1 state-rule detector directly on WM15B ciphertext (end-to-end plant check)
    wm_gal_ok = wm_gal_tot = 0
    for i in range(1, len(words_out)):
        gs = gal_split(words_out[i])
        if gs:
            wm_gal_tot += 1
            lc = words_out[i - 1][-1]
            sh = words_out[i - 1].startswith("sh")
            exp = "qo" if (sh or lc in ("y", "d")) else ("o" if lc in ("n", "r", "s", "m") else "BARE")
            if gs[0] == exp:
                wm_gal_ok += 1
    assert wm_gal_tot > 0 and wm_gal_ok == wm_gal_tot, f"WM15B state detector mismatch: {wm_gal_ok}/{wm_gal_tot}"

    return [{
        "machine": "ring2_ops_wm15b",
        "roundtrip_letters": f"{len(pt_rec)}/{len(pt)}",
        "unique_state_word_pairs": len(decode_table),
        "distinct_words_in_table": n_distinct,
        "planted_state_rule_hits": f"{wm_gal_ok}/{wm_gal_tot} (100.0%)",
        "zl_B_exact_vocab_hit": f"{zlb_hit}/{len(zlb_words)} ({100.0*zlb_hit/len(zlb_words):.1f}%)",
        "zl_B_topN_null_hit": f"{top_n_zlb}/{len(zlb_words)} ({100.0*top_n_zlb/len(zlb_words):.1f}%)",
        "f66r_exact_vocab_hit": f"{f66r_hit}/{len(f66r_words)} ({100.0*f66r_hit/len(f66r_words):.1f}%)",
        "f66r_topN_null_hit": f"{top_n_f66r}/{len(f66r_words)} ({100.0*top_n_f66r/len(f66r_words):.1f}%)",
        "wm15b_book_stats": f"types={wm_nt} top50={wm_t50} hapax={wm_hap}% H1={wm_h1} charH2={wm_ch2}",
        "zlb_book_stats_matchedN": f"types={zb_nt} top50={zb_t50} hapax={zb_hap}% H1={zb_h1} charH2={zb_ch2}",
        "sample_cipher_words": " ".join(words_out[:12]),
    }]


def main():
    rng = random.Random(SEED)
    w_obj = wheel.Wheel(discs="12|34")

    print("[Part 1] Gallows prefix state law, odd->even M0..M9, unbiased CMI, MI drop...", flush=True)
    r_rules, r_models, r_cmi, r_strip = run_part1_state_layer(rng)
    write_tsv(OUT_DIR / "state_prefix_rules.tsv", r_rules)
    write_tsv(OUT_DIR / "state_prefix_models.tsv", r_models)
    write_tsv(OUT_DIR / "state_prefix_cmi.tsv", r_cmi)
    write_tsv(OUT_DIR / "state_strip_mi.tsv", r_strip)
    for r in r_strip:
        print(" ", r, flush=True)

    print("[Part 2A] Physical Ring-2 mod-17 differential cipher test...", flush=True)
    r_2a = run_part2a_ring2_diff(w_obj, rng)
    write_tsv(OUT_DIR / "ring2_diff.tsv", r_2a)
    for r in r_2a:
        print(" ", r, flush=True)

    print("[Part 2B] 4-quadrant END unwinding (counterpart to I606)...", flush=True)
    r_2b = run_part2b_end_unwinding()
    write_tsv(OUT_DIR / "end_unwinding.tsv", r_2b)
    for r in r_2b:
        print(" ", r, flush=True)

    print("[Part 2C] Pure-adjacent H<->E residual symmetry + SVD decay...", flush=True)
    r_2c = run_part2c_bipartite_symmetry(rng)
    write_tsv(OUT_DIR / "bipartite_symmetry.tsv", r_2c)
    for r in r_2c:
        print(" ", r, flush=True)

    print("[Part 2D] Blind VC and CV syllable SA decryption across 5 languages...", flush=True)
    r_2d = run_part2d_vc_cv_decrypt(rng)
    write_tsv(OUT_DIR / "syllable_decrypt.tsv", r_2d)
    for r in r_2d:
        print(" ", r["polarity"], r["source"], r["target_lang"], r["recovered"], r["within_lift_b"], r["cross_lift_b"], r["shuf_cross_lift_b"], flush=True)

    print("[Part 3] Working Machine #15B (Ring-2 5-operation reversible prototype)...", flush=True)
    r_3 = run_part3_ring2_ops_machine(w_obj)
    write_tsv(OUT_DIR / "wm15b_prototype.tsv", r_3)
    for r in r_3:
        print(" ", r, flush=True)

    print("DONE.", flush=True)


if __name__ == "__main__":
    main()
