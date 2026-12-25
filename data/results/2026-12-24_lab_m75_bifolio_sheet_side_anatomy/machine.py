#!/usr/bin/env python3
"""
M75: Physical Sheet-Side Anatomy of Unfolded Bifolia Across the Entire Manuscript (A + B, ZL + IT).

Tests HOW the Voynich scribe physically wrote each bifolio (4 pages: L1r, L1v, L2r, L2v):
  - SAME_SIDE_OF_SHEET: (L1r <-> L2v = outer/hair side) and (L1v <-> L2r = inner/flesh side)
  - OPP_SIDE_OF_SHEET:  (L1r <-> L2r) and (L1v <-> L2v)
  - SAME_LEAF:          (L1r <-> L1v) and (L2r <-> L2v)
  - DIFF_BIFOLIO:       different bifolia in the same (L, Q, I, H)

Calibrated with 3 strictly reversible (100% RT) plants on the exact 4-page bifolio geometry:
  - PLANT_FLAT_SIDE:      wrote flat outer side (L1r+L2v), flipped sheet, wrote inner side (L1v+L2r)
  - PLANT_WHOLE_BIFOLIO:  all 4 pages of one bifolio share one setting equally
  - PLANT_LEAF_FIRST:     wrote L1 (r+v) then L2 (r+v) with leaf-level + weaker bifolio setting

Also decomposes the bifolio effect across all 10 individual macro-knobs (ee, q-, -aiin,
-edy, k/(k+t), o-, sh/(sh+ch), len, -y, ol) and ME vocabulary on Currier A and B (ZL + IT).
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

KNOB_NAMES = ["ee", "q-", "-aiin", "-edy", "k/kt", "o-", "sh/ch", "len", "-y", "ol"]
POOL_LIST = [
    "qokedy", "chey", "okeedy", "daiin",
    "qotar", "okal", "shol", "chor",
    "qokain", "shedy", "chedy", "otey",
    "olkeey", "dar", "saiin", "lchedy",
]
WORD_TO_IDX = {w: i for i, w in enumerate(POOL_LIST)}


# ---------------------------------------------------------------------------
# 1. Reversible Calibration Machine: M75SheetSideWheel (100% RT)
# ---------------------------------------------------------------------------

class M75SheetSideWheel:
    def __init__(self, pages_meta: list[dict], mode: str, seed: int = 7501):
        self.pages_meta = pages_meta
        self.mode = mode
        self.rng = random.Random(seed)
        self.states = self._build_states()

    def _build_states(self) -> list[list[float]]:
        rng = self.rng
        bif_s, side_s, leaf_s = {}, {}, {}
        out = []
        for m in self.pages_meta:
            qb = (m["L"], m["Q"], m["B"])
            sh_side = (qb, m["sheet_side"])  # 'OUTER' (L1r, L2v) or 'INNER' (L1v, L2r)
            lf = (qb, m["leaf"])
            if qb not in bif_s:
                bif_s[qb] = [rng.gauss(0, 1.0) for _ in range(4)]
            if sh_side not in side_s:
                side_s[sh_side] = [rng.gauss(0, 1.0) for _ in range(4)]
            if lf not in leaf_s:
                leaf_s[lf] = [rng.gauss(0, 1.0) for _ in range(4)]

            if self.mode == "PLANT_FLAT_SIDE":
                st = [0.3 * bif_s[qb][k] + 0.9 * side_s[sh_side][k] + rng.gauss(0, 0.25) for k in range(4)]
            elif self.mode == "PLANT_WHOLE_BIFOLIO":
                st = [0.9 * bif_s[qb][k] + rng.gauss(0, 0.35) for k in range(4)]
            elif self.mode == "PLANT_LEAF_FIRST":
                st = [0.45 * bif_s[qb][k] + 0.85 * leaf_s[lf][k] + rng.gauss(0, 0.25) for k in range(4)]
            else:
                raise ValueError(self.mode)
            out.append(st)
        return out

    def write_page(self, idx: int, syms: list[int]) -> list[str]:
        st = self.states[idx]
        mask = sum((1 if st[k] >= 0 else 0) << k for k in range(4))
        return [POOL_LIST[s ^ mask] for s in syms]

    def read_page(self, idx: int, words: list[str]) -> list[int]:
        st = self.states[idx]
        mask = sum((1 if st[k] >= 0 else 0) << k for k in range(4))
        return [WORD_TO_IDX[w] ^ mask for w in words]

    def generate(self, lengths: list[int], seed: int = 7502) -> list[list[str]]:
        rng = random.Random(seed)
        out = []
        for idx, n_w in enumerate(lengths):
            st = self.states[idx]
            logits = []
            for i in range(16):
                val = 0.55 * sum((1.0 if (i & (1 << k)) else -1.0) * st[k] for k in range(4))
                logits.append(math.exp(max(-4.0, min(4.0, val))))
            tot = sum(logits)
            cdf, acc = [], 0.0
            for x in logits:
                acc += x / tot
                cdf.append(acc)
            mask = sum((1 if st[k] >= 0 else 0) << k for k in range(4))
            syms = []
            for _ in range(n_w):
                u = rng.random()
                k = 0
                while k < 15 and u > cdf[k]:
                    k += 1
                syms.append(k ^ mask)
            ws = self.write_page(idx, syms)
            assert self.read_page(idx, ws) == syms, "RT failed!"
            out.append(ws)
        return out


# ---------------------------------------------------------------------------
# 2. Load complete 4-page homogeneous bifolia across A and B
# ---------------------------------------------------------------------------

def load_complete_bifolia(source_name: str, langs: tuple[str, ...] = ("A", "B")):
    meta_raw = {}
    order = []
    with open(ZL_PATH) as f:
        for line in f:
            m = re.match(r"^<([^>.]+)>\s+<!([^>]+)>", line)
            if not m:
                continue
            fol, tags = m.group(1), m.group(2)
            td = dict(re.findall(r"\$([A-Z])=([A-Za-z0-9-]+)", tags))
            if td.get("L") not in langs:
                continue
            lm = re.match(r"^(f\d+)([rv])$", fol)
            if not lm:
                continue
            meta_raw[fol] = {
                "folio": fol,
                "Q": td.get("Q", "?"),
                "B": td.get("B", "?"),
                "I": td.get("I", "?"),
                "H": td.get("H", "?"),
                "L": td.get("L", "?"),
                "leaf": lm.group(1),
                "leaf_num": int(lm.group(1)[1:]),
                "side": lm.group(2),
            }
            order.append(fol)

    # Load actual page words from source_name (zl or it)
    page_words_map = {}
    for p in sources.pages(source_name):
        if p.name in meta_raw:
            ws = [w.written for w in p.words() if w.written and w.written.isalpha()]
            if len(ws) >= 20:
                page_words_map[p.name] = ws

    # Group by (Q, B) and keep ONLY complete 4-page homogeneous bifolia (same L, I, H; 2 leaves x r,v)
    by_qb = defaultdict(list)
    for fol in order:
        if fol in page_words_map:
            m = meta_raw[fol]
            by_qb[(m["Q"], m["B"])].append(m)

    pages_meta, pages_words = [], []
    bifolia_list = []
    for (q, b), mlist in sorted(by_qb.items()):
        if len(mlist) != 4:
            continue
        if len({(m["L"], m["I"], m["H"]) for m in mlist}) != 1:
            continue
        leaves = sorted({m["leaf_num"] for m in mlist})
        if len(leaves) != 2:
            continue
        l1, l2 = leaves[0], leaves[1]
        # Verify both r and v exist for both leaves
        sides_ok = {(m["leaf_num"], m["side"]) for m in mlist}
        if sides_ok != {(l1, "r"), (l1, "v"), (l2, "r"), (l2, "v")}:
            continue
        # Label sheet_side: OUTER = (L1r, L2v), INNER = (L1v, L2r)
        b_idx_map = {}
        for m in sorted(mlist, key=lambda x: (x["leaf_num"], x["side"])):
            mc = dict(m)
            if (m["leaf_num"] == l1 and m["side"] == "r") or (m["leaf_num"] == l2 and m["side"] == "v"):
                mc["sheet_side"] = "OUTER"
            else:
                mc["sheet_side"] = "INNER"
            mc["half"] = 1 if m["leaf_num"] == l1 else 2
            idx = len(pages_meta)
            pages_meta.append(mc)
            pages_words.append(page_words_map[m["folio"]])
            b_idx_map[(mc["half"], mc["side"])] = idx
        bifolia_list.append((q, b, mlist[0]["L"], mlist[0]["I"], mlist[0]["H"], b_idx_map))

    return pages_meta, pages_words, bifolia_list


def page_knobs(ws: list[str]) -> list[float]:
    n = max(1, len(ws))
    ee = sum(1 for w in ws if "ee" in w) / n
    q = sum(1 for w in ws if w.startswith("q")) / n
    aiin = sum(1 for w in ws if w.endswith("aiin") or w.endswith("ain")) / n
    edy = sum(1 for w in ws if w.endswith("edy")) / n
    nk = sum(w.count("k") for w in ws)
    nt = sum(w.count("t") for w in ws)
    k_kt = nk / max(1, nk + nt)
    o_st = sum(1 for w in ws if w.startswith("o")) / n
    nsh = sum(w.count("sh") for w in ws)
    nch = sum(w.count("ch") for w in ws)
    sh_ch = nsh / max(1, nsh + nch)
    mlen = sum(len(w) for w in ws) / n
    y_end = sum(1 for w in ws if w.endswith("y")) / n
    ol_st = sum(1 for w in ws if w.startswith("ol") or w.endswith("ol")) / n
    return [ee, q, aiin, edy, k_kt, o_st, sh_ch, mlen, y_end, ol_st]


def page_me(ws: list[str]) -> Counter:
    c = Counter()
    for w in ws:
        res = slot_cut.cut(w)
        c[res[1:] if res is not None else (w,)] += 1
    return c


def cosine_v(a: list[float], b: list[float]) -> float:
    dot = sum(x * y for x, y in zip(a, b))
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(y * y for y in b))
    return dot / (na * nb) if na and nb else 0.0


def cosine_c(a: Counter, b: Counter) -> float:
    if len(a) > len(b):
        a, b = b, a
    dot = sum(v * b[k] for k, v in a.items() if k in b)
    na = math.sqrt(sum(v * v for v in a.values()))
    nb = math.sqrt(sum(v * v for v in b.values()))
    return dot / (na * nb) if na and nb else 0.0


# ---------------------------------------------------------------------------
# 3. Sheet-Side Contrast & Per-Knob Bifolio Decomposition
# ---------------------------------------------------------------------------

def analyze_sheets(label: str, pages_meta: list[dict], pages_words: list[list[str]], bifolia_list: list, n_perm: int = 300, dump_knobs: bool = False):
    raw = [page_knobs(ws) for ws in pages_words]
    me_cs = [page_me(ws) for ws in pages_words]

    # Residualize within (L, I, H) and z-score each knob
    by_lih = defaultdict(list)
    for i, m in enumerate(pages_meta):
        by_lih[(m["L"], m["I"], m["H"])].append(i)
    res = [list(v) for v in raw]
    d = len(raw[0])
    for idxs in by_lih.values():
        if len(idxs) < 2:
            continue
        for j in range(d):
            mu = sum(raw[i][j] for i in idxs) / len(idxs)
            for i in idxs:
                res[i][j] -= mu
    # Global z-score of residuals
    z = [[0.0] * d for _ in range(len(res))]
    for j in range(d):
        col = [res[i][j] for i in range(len(res))]
        mu = sum(col) / len(col)
        sd = math.sqrt(sum((x - mu) ** 2 for x in col) / max(1, len(col)))
        for i in range(len(res)):
            z[i][j] = (col[i] - mu) / sd if sd > 1e-12 else 0.0

    same_side_k, opp_side_k, same_leaf_k = [], [], []
    same_side_l, opp_side_l, same_leaf_l = [], [], []
    diff_bif_k, diff_bif_l = [], []

    # Per-bifolio paired differences (SAME_SIDE - OPP_SIDE) for exact sign-flip test!
    per_bif_side_diff_k = []
    per_bif_side_diff_l = []
    per_bif_leaf_vs_far_k = []

    for q, b, L, I, H, bmap in bifolia_list:
        i1r, i1v, i2r, i2v = bmap[(1, "r")], bmap[(1, "v")], bmap[(2, "r")], bmap[(2, "v")]
        ss_k = 0.5 * (cosine_v(z[i1r], z[i2v]) + cosine_v(z[i1v], z[i2r]))
        os_k = 0.5 * (cosine_v(z[i1r], z[i2r]) + cosine_v(z[i1v], z[i2v]))
        sl_k = 0.5 * (cosine_v(z[i1r], z[i1v]) + cosine_v(z[i2r], z[i2v]))
        same_side_k.append(ss_k); opp_side_k.append(os_k); same_leaf_k.append(sl_k)
        per_bif_side_diff_k.append(ss_k - os_k)
        per_bif_leaf_vs_far_k.append(sl_k - 0.5 * (ss_k + os_k))

        ss_l = 0.5 * (cosine_c(me_cs[i1r], me_cs[i2v]) + cosine_c(me_cs[i1v], me_cs[i2r]))
        os_l = 0.5 * (cosine_c(me_cs[i1r], me_cs[i2r]) + cosine_c(me_cs[i1v], me_cs[i2v]))
        sl_l = 0.5 * (cosine_c(me_cs[i1r], me_cs[i1v]) + cosine_c(me_cs[i2r], me_cs[i2v]))
        same_side_l.append(ss_l); opp_side_l.append(os_l); same_leaf_l.append(sl_l)
        per_bif_side_diff_l.append(ss_l - os_l)

    # Diff-bifolio baseline inside same (L, Q, I, H)
    for i in range(len(pages_meta)):
        for j in range(i + 1, len(pages_meta)):
            m1, m2 = pages_meta[i], pages_meta[j]
            if (m1["L"], m1["Q"], m1["I"], m1["H"]) == (m2["L"], m2["Q"], m2["I"], m2["H"]) and m1["B"] != m2["B"]:
                diff_bif_k.append(cosine_v(z[i], z[j]))
                diff_bif_l.append(cosine_c(me_cs[i], me_cs[j]))

    # Exact paired sign-flip permutation test for SAME_SIDE - OPP_SIDE and SAME_LEAF - FAR_BIF
    rng = random.Random(7555)
    obs_side_k = sum(per_bif_side_diff_k) / len(per_bif_side_diff_k)
    obs_side_l = sum(per_bif_side_diff_l) / len(per_bif_side_diff_l)
    obs_leaf_k = sum(per_bif_leaf_vs_far_k) / len(per_bif_leaf_vs_far_k)
    p_side_k, p_side_l, p_leaf_k = 0, 0, 0
    for _ in range(n_perm):
        s_k = sum(x if rng.random() < 0.5 else -x for x in per_bif_side_diff_k) / len(per_bif_side_diff_k)
        s_l = sum(x if rng.random() < 0.5 else -x for x in per_bif_side_diff_l) / len(per_bif_side_diff_l)
        l_k = sum(x if rng.random() < 0.5 else -x for x in per_bif_leaf_vs_far_k) / len(per_bif_leaf_vs_far_k)
        if s_k >= obs_side_k:
            p_side_k += 1
        if s_l >= obs_side_l:
            p_side_l += 1
        if l_k >= obs_leaf_k:
            p_leaf_k += 1

    print(
        f"{label:<22s} (n_bif={len(bifolia_list):2d}) | "
        f"LEAF={sum(same_leaf_k)/len(same_leaf_k):+.3f} | "
        f"SAME_SIDE={sum(same_side_k)/len(same_side_k):+.3f} vs OPP_SIDE={sum(opp_side_k)/len(opp_side_k):+.3f} "
        f"(d={obs_side_k:+.3f}, p={p_side_k:3d}/{n_perm}) | "
        f"DIFF_BIF={sum(diff_bif_k)/max(1,len(diff_bif_k)):+.3f} | "
        f"LEAF>FAR d={obs_leaf_k:+.3f} (p={p_leaf_k:3d}/{n_perm})"
    )
    print(
        f"  {'ME_lex cosine':<28s} | "
        f"LEAF={sum(same_leaf_l)/len(same_leaf_l):.3f} | "
        f"SAME_SIDE={sum(same_side_l)/len(same_side_l):.3f} vs OPP_SIDE={sum(opp_side_l)/len(opp_side_l):.3f} "
        f"(d={obs_side_l:+.3f}, p={p_side_l:3d}/{n_perm}) | "
        f"DIFF_BIF={sum(diff_bif_l)/max(1,len(diff_bif_l)):.3f}"
    )

    if dump_knobs:
        # Per-knob correlation across opposite halves of the SAME bifolio (L1 vs L2)
        print(f"  Per-knob L1<->L2 bifolio Pearson r ({label}):")
        parts = []
        for j, kname in enumerate(KNOB_NAMES):
            xs, ys = [], []
            for _, _, _, _, _, bmap in bifolia_list:
                v1 = 0.5 * (z[bmap[(1, "r")]][j] + z[bmap[(1, "v")]][j])
                v2 = 0.5 * (z[bmap[(2, "r")]][j] + z[bmap[(2, "v")]][j])
                xs.append(v1); ys.append(v2)
            mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
            num = sum((a - mx) * (b - my) for a, b in zip(xs, ys))
            den = math.sqrt(sum((a - mx) ** 2 for a in xs) * sum((b - my) ** 2 for b in ys))
            r = num / den if den > 1e-12 else 0.0
            parts.append(f"{kname}:{r:+.2f}")
        print("    " + "  ".join(parts))


def main() -> None:
    pm_ab_zl, pw_ab_zl, bif_ab_zl = load_complete_bifolia("zl", ("A", "B"))
    pm_ab_it, pw_ab_it, bif_ab_it = load_complete_bifolia("it", ("A", "B"))
    pm_a_zl, pw_a_zl, bif_a_zl = load_complete_bifolia("zl", ("A",))
    pm_a_it, pw_a_it, bif_a_it = load_complete_bifolia("it", ("A",))
    pm_b_zl, pw_b_zl, bif_b_zl = load_complete_bifolia("zl", ("B",))
    pm_b_it, pw_b_it, bif_b_it = load_complete_bifolia("it", ("B",))

    lens = [len(ws) for ws in pw_ab_zl]
    print(f"=== M75: Physical Sheet-Side Anatomy of Complete 4-Page Bifolia (ZL: A={len(bif_a_zl)}, B={len(bif_b_zl)}, A+B={len(bif_ab_zl)}) ===")
    for mode in ("PLANT_FLAT_SIDE", "PLANT_WHOLE_BIFOLIO", "PLANT_LEAF_FIRST"):
        w = M75SheetSideWheel(pm_ab_zl, mode=mode, seed=7501)
        corp = w.generate(lens, seed=7502)
        analyze_sheets(mode, pm_ab_zl, corp, bif_ab_zl, n_perm=300, dump_knobs=False)

    print()
    analyze_sheets("ALL_AB_ZL", pm_ab_zl, pw_ab_zl, bif_ab_zl, n_perm=300, dump_knobs=True)
    analyze_sheets("ALL_AB_IT", pm_ab_it, pw_ab_it, bif_ab_it, n_perm=300, dump_knobs=True)
    print()
    analyze_sheets("CURRIER_A_ZL", pm_a_zl, pw_a_zl, bif_a_zl, n_perm=300, dump_knobs=True)
    analyze_sheets("CURRIER_A_IT", pm_a_it, pw_a_it, bif_a_it, n_perm=300, dump_knobs=True)
    print()
    analyze_sheets("CURRIER_B_ZL", pm_b_zl, pw_b_zl, bif_b_zl, n_perm=300, dump_knobs=True)
    analyze_sheets("CURRIER_B_IT", pm_b_it, pw_b_it, bif_b_it, n_perm=300, dump_knobs=True)


if __name__ == "__main__":
    main()
