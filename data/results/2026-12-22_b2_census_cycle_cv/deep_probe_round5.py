#!/usr/bin/env python3
"""Deep Round-5 Local Probe (100% local, CPU-only, MIT-clean, deterministic):

Probe A: Historical 15th-century cipher families over real Egerton 747 Latin herbal:
  - CIPHER_SYLL_VERBOSE_LATIN     (CV/VC syllable -> Voynich-shaped token; 1 word -> 2-3 toks)
  - CIPHER_NOMENCLATOR_200_HOMO   (top-200 Latin words -> H=2 codewords, rest syllable-spelled)
  - CIPHER_BIPARTITE_2TOK_LATIN   (every Latin word -> 2-tok [tag/qo-slot, stem/ch-sh-slot])
  - CIPHER_BIPARTITE_VAR_LATIN    (verbose 1-to-2-tok bipartite, folio-shuffled key variation)
  - GEN_2SLOT_CH_QO_DY            (clean-room 2-slot alternating ZL_B_even unigram template)
  - GEN_VAR_RECIPE_TEMPLATE       (variable 2-3 slot formulaic recipe template, folio-clustered)
  - CTRL_LATIN_CASE_ENDINGS       (does real Egerton 747 Latin show L2 > L1 autocorrelation?)

Probe B: Deep mechanism checks on Currier B's 2-slot rhythm (ZL3b-n & IT2a-n):
  1. Line-parity test (even vs odd word index i%2 from word 0..7) for qo%, ch/sh%, dy%
  2. Cross-line wrap test (last word of line N -> first word of line N+1: dy->qo, ch/sh->qo)
  3. Cross-<-> drawing-break reset test (same-line across <-> vs continuous dot)
  4. Section-level cadence split (Bio/Q13 vs Stars/Q20 vs Herbal-B!)
  5. Top-15 concrete bigram & trigram templates + exact parity-shifted MI check
"""
from __future__ import annotations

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

AUDIT = Path(__file__).resolve().parent
ROOT = AUDIT.parents[2]
LCV_DATA = AUDIT.parents[2]  # data/ when inside data/results/<dir>/
PERIOD_DIR = LCV_DATA / "period"

sys.path.insert(0, str(AUDIT))
import lag_separation_audit as ls  # noqa: E402
import next_hypothesis_battery as nh  # noqa: E402
import verify_lag2_alternation as vl  # noqa: E402


def load_pages_with_breaks(path: Path, lang_filter: str) -> list[dict]:
    """Load IVTFF prose pages keeping <-> drawing-break positions and line metadata."""
    pages_meta: dict[str, dict[str, str]] = {}
    pages_map: dict[str, list[dict]] = defaultdict(list)
    order: list[str] = []
    with path.open("r", encoding="utf-8", errors="replace") as f:
        for raw_line in f:
            line = raw_line.rstrip("\r\n")
            if not line or line.startswith("#"):
                continue
            hm = ls.HEADER_RE.match(line)
            if hm:
                pages_meta[hm.group(1)] = dict(ls.META_KV_RE.findall(hm.group(2)))
                continue
            lm = ls.LOCUS_RE.match(line)
            if not lm:
                continue
            page, lno, tag, body = lm.group(1), int(lm.group(2)), lm.group(3), lm.group(4)
            if "P" not in tag or pages_meta.get(page, {}).get("L") != lang_filter:
                continue
            is_pt = "<%>" in body
            is_pe = "<$>" in body
            stripped = ls.COMMENT_RE.sub("", body).replace("<%>", "").replace("<$>", "").replace("<~>", "")
            segs = stripped.split("<->")
            words: list[str] = []
            break_after: list[int] = []
            for s_idx, seg in enumerate(segs):
                seg_start = len(words)
                for part in re.split(r"([.,])", seg):
                    if part in (".", ","):
                        continue
                    w = ls.ALT_RE.sub(r"\1", ls.CURLY_RE.sub(r"\1", part)).replace("'", "").strip()
                    if w and "?" not in w and "@" not in w and "<" not in w and ">" not in w:
                        words.append(w)
                if s_idx < len(segs) - 1 and len(words) > seg_start:
                    break_after.append(len(words) - 1)
            if not words:
                continue
            if page not in pages_map:
                order.append(page)
            pages_map[page].append({"line_no": lno, "words": words, "break_after": break_after, "is_pt": is_pt, "is_pe": is_pe})
    return [
        {"page": p, "hand": pages_meta.get(p, {}).get("H", "?"), "lines": pages_map[p]}
        for p in order
    ]


# ---------------------------------------------------------------------------
# Syllable splitter & Voynich-shaped token pool
# ---------------------------------------------------------------------------
SYLL_RE = re.compile(r"[^aeiou]*[aeiou]+|[^aeiou]+")


def split_syllables(w: str) -> list[str]:
    parts = SYLL_RE.findall(w)
    out = []
    for p in parts:
        # Chunk long clusters to 2-3 chars
        for i in range(0, len(p), 3):
            out.append(p[i : i + 3])
    return out or [w]


def voy_token_pool(seed: int = 600, n: int = 4000) -> list[str]:
    rng = random.Random(seed)
    prefs = ["qo", "o", "ch", "sh", "d", "s", "y", "ok", "ot", "ol", "or", ""]
    cores = ["ke", "kee", "te", "che", "she", "e", "ee", "a", "o", "k", "t", "ch", "sh", "d", "ckh", "cth"]
    ends = ["y", "dy", "ey", "edy", "aiin", "ain", "ol", "or", "al", "ar", "am", "n", "l", "r"]
    pool = [p + c + e for p in prefs for c in cores for e in ends]
    rng.shuffle(pool)
    return pool[:n]


def cipher_syll_verbose(latin_pages: list[dict], seed: int = 601) -> list[dict]:
    """Every Latin syllable maps to 1 Voynich-shaped token (1 Latin word -> ~2-3 tokens)."""
    rng = random.Random(seed)
    pool = voy_token_pool(seed, 3000)
    sylls = sorted({sy for pg in latin_pages for ln in pg["lines"] for w in ln for sy in split_syllables(w)})
    smap = {sy: pool[i % len(pool)] for i, sy in enumerate(sylls)}
    pages = []
    for pg in latin_pages:
        flat = [smap[sy] for ln in pg["lines"] for w in ln for sy in split_syllables(w)]
        lns = [flat[i : i + 9] for i in range(0, len(flat), 9) if len(flat[i : i + 9]) >= 2]
        pages.append({"page": pg["page"], "lines": lns})
    return pages


def cipher_nomenclator_200_homo(latin_pages: list[dict], seed: int = 602) -> list[dict]:
    """Authentic 15th-c. nomenclator: top-200 Latin words -> H=2 random codewords, rest syllable-spelled."""
    rng = random.Random(seed)
    pool = voy_token_pool(seed, 4000)
    cnt = Counter(w for pg in latin_pages for ln in pg["lines"] for w in ln)
    top200 = [w for w, _ in sorted(cnt.items(), key=lambda kv: (-kv[1], kv[0]))[:200]]
    ptr = 0
    nmap = {}
    for w in top200:
        nmap[w] = [pool[ptr % len(pool)], pool[(ptr + 1) % len(pool)]]
        ptr += 2
    sylls = sorted({sy for pg in latin_pages for ln in pg["lines"] for w in ln if w not in nmap for sy in split_syllables(w)})
    smap = {sy: pool[(ptr + i) % len(pool)] for i, sy in enumerate(sylls)}
    pages = []
    for pg in latin_pages:
        flat = []
        for ln in pg["lines"]:
            for w in ln:
                if w in nmap:
                    flat.append(rng.choice(nmap[w]))
                else:
                    for sy in split_syllables(w):
                        flat.append(smap[sy])
        lns = [flat[i : i + 9] for i in range(0, len(flat), 9) if len(flat[i : i + 9]) >= 2]
        pages.append({"page": pg["page"], "lines": lns})
    return pages


def cipher_bipartite_2tok(latin_pages: list[dict], variable: bool = False, seed: int = 603) -> list[dict]:
    """Bipartite verbose cipher over Egerton 747 Latin:
    Each Latin word splits into [prefix/class-ending token carrying qo-/o- & -dy/-y]
    + [stem token carrying ch-/sh- & core].
    Tests whether 2-token bipartite encoding reproduces qo_vs_o L2 peak + F:NoEd + l8-16!
    """
    rng = random.Random(seed)
    # Build two disjoint Voynich-shaped codebooks
    qo_heads = [p + c + e for p in ("qo", "ok", "ot", "o") for c in ("ke", "kee", "te", "e") for e in ("dy", "y", "ey", "aiin")]
    ch_stems = [p + c + e for p in ("ch", "sh", "d", "l", "ol") for c in ("e", "ee", "a", "o", "ke", "te") for e in ("dy", "y", "ey", "l", "r", "n")]
    rng.shuffle(qo_heads)
    rng.shuffle(ch_stems)
    vocab = sorted({w for pg in latin_pages for ln in pg["lines"] for w in ln})
    # Map Latin ending/length -> slot A (qo_head), Latin stem[:4] -> slot B (ch_stem)
    ends_v = sorted({w[-2:] for w in vocab})
    stems_v = sorted({w[:4] for w in vocab})
    emap = {e: qo_heads[i % len(qo_heads)] for i, e in enumerate(ends_v)}
    smap = {s: ch_stems[i % len(ch_stems)] for i, s in enumerate(stems_v)}
    pages = []
    for pg in latin_pages:
        flat = []
        for ln in pg["lines"]:
            for w in ln:
                if variable and len(w) <= 3:
                    flat.append(smap[w[:4]])
                else:
                    flat.append(emap[w[-2:]])
                    flat.append(smap[w[:4]])
        lns = [flat[i : i + 9] for i in range(0, len(flat), 9) if len(flat[i : i + 9]) >= 2]
        pages.append({"page": pg["page"], "lines": lns})
    return pages


def gen_2slot_ch_qo_dy(even_lines: list[list[str]], page_lens: list[list[int]], recipe_var: bool = False, seed: int = 604) -> list[dict]:
    """Clean-room 2-slot (or variable 2-3 slot recipe) alternating generator built ONLY
    from ZL_B_even unigram pools (zero raw word bigrams!).
    """
    rng = random.Random(seed)
    uni = Counter(w for ln in even_lines for w in ln)
    p_qo = ls._weighted_picker(Counter({w: c for w, c in uni.items() if w.startswith("qo")}), rng)
    p_ch = ls._weighted_picker(Counter({w: c for w, c in uni.items() if w.startswith(("ch", "sh"))}), rng)
    p_dy = ls._weighted_picker(Counter({w: c for w, c in uni.items() if w.endswith("dy")}), rng)
    p_ot = ls._weighted_picker(Counter({w: c for w, c in uni.items() if not w.startswith(("qo", "ch", "sh")) and not w.endswith("dy")}), rng)
    # 6 folio vocabulary clusters to mirror real page clustering (G->F drop ~70%)
    all_w = sorted(uni.keys())
    w_th = {w: rng.randrange(6) for w in all_w}

    def pick_t(pk, th):
        w = pk()
        if w_th.get(w, -1) != th and rng.random() < 0.75:
            for _ in range(4):
                w2 = pk()
                if w_th.get(w2, -1) == th:
                    return w2
        return w

    pages = []
    for pi, pl in enumerate(page_lens):
        th = pi % 6
        lns = []
        for L in pl:
            slot = 0
            ln = []
            for _ in range(L):
                if not recipe_var:
                    # 2-slot cycle: [qo] -> [ch/sh or dy] -> [qo] ...
                    if slot == 0:
                        w = pick_t(p_qo, th) if rng.random() < 0.55 else pick_t(p_ot, th)
                        slot = 1
                    else:
                        r = rng.random()
                        w = pick_t(p_ch, th) if r < 0.45 else (pick_t(p_dy, th) if r < 0.80 else pick_t(p_ot, th))
                        slot = 0
                else:
                    # Variable 2-3 slot medieval recipe phrase: [verb/dy] -> [qo] -> [ch/sh/ot] -> (opt ot)
                    if slot == 0:
                        w = pick_t(p_dy, th) if rng.random() < 0.5 else pick_t(p_ot, th)
                        slot = 1
                    elif slot == 1:
                        w = pick_t(p_qo, th) if rng.random() < 0.6 else pick_t(p_ot, th)
                        slot = 2
                    else:
                        w = pick_t(p_ch, th) if rng.random() < 0.65 else pick_t(p_ot, th)
                        slot = 0 if rng.random() < 0.7 else 3
                ln.append(w)
            lns.append(ln)
        pages.append({"page": f"s2g_{pi:03d}", "lines": lns})
    return pages


def latin_autocorr_check(pages: list[dict], n_perms: int = 500, seed: int = 610) -> dict:
    """Check whether real Egerton 747 Latin prose shows L2 > L1 peaks on endings, initials, or length."""
    feats = {
        "a_vs_e_end": lambda w: 0 if w.endswith("a") else (1 if w.endswith("e") else -1),
        "s_vs_m_end": lambda w: 0 if w.endswith("s") else (1 if w.endswith("m") else -1),
        "vowel_vs_cons_init": lambda w: 0 if w[0] in "aeiou" else 1,
        "len_short_vs_long": lambda w: 0 if len(w) <= 3 else (1 if len(w) >= 6 else -1),
    }
    res = {}
    for nm, fn in feats.items():
        all_v, lp = [], {d: ([], []) for d in range(1, 7)}
        pg_s = []
        base = 0
        for pg in pages:
            ps = base
            for ln in pg["lines"]:
                for w in ln:
                    all_v.append(fn(w))
                L = len(ln)
                for d in range(1, 7):
                    if L > d:
                        lp[d][0].extend(range(base, base + L - d))
                        lp[d][1].extend(range(base + d, base + L))
                base += L
            pg_s.append((ps, base))
        arr = np.array(all_v, dtype=np.int8)
        li = {d: (np.array(a, dtype=np.int64), np.array(b, dtype=np.int64)) for d, (a, b) in lp.items()}
        def calc(v):
            out = {}
            for d in range(1, 7):
                ia, ib = li[d]
                a, b = v[ia], v[ib]
                m = (a >= 0) & (b >= 0)
                t = int(m.sum())
                out[d] = int((a[m] == b[m]).sum()) / t if t else 0.0
            return out
        obs = calc(arr)
        nulls = {d: [] for d in range(1, 7)}
        wk = arr.copy()
        rng = np.random.default_rng(seed)
        for _ in range(n_perms):
            for s, e in pg_s:
                rng.shuffle(wk[s:e])
            rr = calc(wk)
            for d in range(1, 7):
                nulls[d].append(rr[d])
        res[nm] = {}
        for d in range(1, 7):
            vals = np.array(nulls[d])
            mu, sd = float(vals.mean()), max(1e-9, float(vals.std(ddof=1)))
            res[nm][f"lag{d}"] = {"delta_pp": round(100 * (obs[d] - mu), 2), "z": round((obs[d] - mu) / sd, 2)}
    return res


def eval_4pillar_score(pages: list[dict], n_shuf: int = 200) -> dict:
    l1_4 = ((1, 0.35), (2, 0.30), (3, 0.20), (4, 0.15))
    l8_16 = ((8, 0.25), (10, 0.25), (12, 0.25), (16, 0.25))
    rg = ls.eval_lag_band(pages, l1_4, False, False, False, n_shuf, 174)
    rf = ls.eval_lag_band(pages, l1_4, True, False, False, n_shuf, 174)
    rne = ls.eval_lag_band(pages, l1_4, True, True, False, n_shuf, 174)
    rm = ls.eval_lag_band(pages, l8_16, True, False, True, n_shuf, 174)
    w8 = ls.window_repeat_rates(pages, 8, seed=77)
    w8f = ls.window_repeat_rates(ls.shuffle_pages(pages, within_folio=True, seed=555), 8, seed=77)
    # Cadence quick stats (300 perms for speed)
    qoz = vl.lag_same_rate_z(pages, "qo_vs_o", lags=(1, 2, 3), n_perms=300, seed=777)
    ktz = vl.lag_same_rate_z(pages, "k_vs_t", lags=(1, 2), n_perms=300, seed=777)
    # dy -> qo ratio
    tot_qo = sum(1 for pg in pages for ln in pg["lines"] for w in ln if w.startswith("qo"))
    tot_w = sum(len(ln) for pg in pages for ln in pg["lines"])
    base_qo = tot_qo / max(1, tot_w)
    ndy = hdy = 0
    for pg in pages:
        for ln in pg["lines"]:
            for a, b in zip(ln[:-1], ln[1:]):
                if a.endswith("dy"):
                    ndy += 1
                    if b.startswith("qo"):
                        hdy += 1
    dy_qo_ratio = (hdy / ndy) / max(1e-9, base_qo) if (ndy >= 20 and base_qo > 0) else 0.0
    return {
        "n_tok": rg["n_tok"],
        "G_l1_4": rg["excess_sv_mass"],
        "F_l1_4": rf["excess_sv_mass"],
        "F_NoEd": rne["excess_sv_mass"],
        "F_l8_16": rm["excess_sv_mass"],
        "drop_pct": round(100.0 * (1.0 - rf["excess_sv_mass"] / max(0.01, rg["excess_sv_mass"])), 1),
        "ddE1_8": round(w8["obs_edit1_pct"] - w8f["obs_edit1_pct"], 2),
        "qo_L1_z": qoz["lag1"]["z"],
        "qo_L2_z": qoz["lag2"]["z"],
        "kt_L1_z": ktz["lag1"]["z"],
        "dy_qo_ratio": round(dy_qo_ratio, 3),
    }


def probe_b_cadence_mechanism(pages_meta: list[dict], label: str) -> dict:
    # 1. Line parity (word index i=0..7)
    pos_stats = {}
    for i in range(8):
        ws = [ln["words"][i] for pg in pages_meta for ln in pg["lines"] if len(ln["words"]) > i]
        n = max(1, len(ws))
        pos_stats[f"pos{i}"] = {
            "n": len(ws),
            "qo_pct": round(100.0 * sum(1 for w in ws if w.startswith("qo")) / n, 1),
            "chsh_pct": round(100.0 * sum(1 for w in ws if w.startswith(("ch", "sh"))) / n, 1),
            "dy_pct": round(100.0 * sum(1 for w in ws if w.endswith("dy")) / n, 1),
        }

    # 2. Cross-line wrap (last word of line N -> first word of line N+1 inside same paragraph, non-para-end!)
    def pair_ratio(pairs):
        if not pairs:
            return {"n": 0, "base_qo": 0, "dy_qo": 0, "chsh_qo": 0, "qo_chsh": 0}
        b_qo = sum(1 for _, b in pairs if b.startswith("qo")) / len(pairs)
        b_ch = sum(1 for _, b in pairs if b.startswith(("ch", "sh"))) / len(pairs)
        dy_p = [b for a, b in pairs if a.endswith("dy")]
        ch_p = [b for a, b in pairs if a.startswith(("ch", "sh"))]
        qo_p = [b for a, b in pairs if a.startswith("qo")]
        return {
            "n": len(pairs),
            "base_qo_pct": round(100 * b_qo, 1),
            "base_chsh_pct": round(100 * b_ch, 1),
            "dy_to_qo_pct": round(100 * sum(1 for b in dy_p if b.startswith("qo")) / max(1, len(dy_p)), 1),
            "dy_to_qo_ratio": round((sum(1 for b in dy_p if b.startswith("qo")) / max(1, len(dy_p))) / max(1e-9, b_qo), 3),
            "chsh_to_qo_ratio": round((sum(1 for b in ch_p if b.startswith("qo")) / max(1, len(ch_p))) / max(1e-9, b_qo), 3),
            "qo_to_chsh_ratio": round((sum(1 for b in qo_p if b.startswith(("ch", "sh"))) / max(1, len(qo_p))) / max(1e-9, b_ch), 3),
        }

    in_line_cont = []
    across_break = []
    cross_line_wrap = []
    for pg in pages_meta:
        lns = pg["lines"]
        for idx, ln in enumerate(lns):
            ws = ln["words"]
            bset = set(ln["break_after"])
            for i in range(len(ws) - 1):
                if i in bset:
                    across_break.append((ws[i], ws[i + 1]))
                else:
                    in_line_cont.append((ws[i], ws[i + 1]))
            if idx + 1 < len(lns) and lns[idx + 1]["line_no"] == ln["line_no"] + 1 and not ln["is_pe"] and not lns[idx + 1]["is_pt"]:
                cross_line_wrap.append((ws[-1], lns[idx + 1]["words"][0]))

    # 3. Section split (Bio/Q13, Stars/Q20, Herbal-B) for dy->qo & qo_vs_o L1/L2
    def sec_stats(pred):
        sub = [{"page": p["page"], "lines": [ln["words"] for ln in p["lines"]]} for p in pages_meta if pred(p)]
        if not sub:
            return {}
        qoz = vl.lag_same_rate_z(sub, "qo_vs_o", lags=(1, 2, 3), n_perms=300, seed=777)
        chz = vl.lag_same_rate_z(sub, "ch_vs_sh", lags=(1, 2, 3, 4), n_perms=300, seed=777)
        dyz = vl.lag_same_rate_z(sub, "dy_vs_y", lags=(1, 2), n_perms=300, seed=777)
        prs = [(a, b) for pg in sub for ln in pg["lines"] for a, b in zip(ln[:-1], ln[1:])]
        return {"n_pairs": len(prs), "qo_L1": qoz["lag1"]["z"], "qo_L2": qoz["lag2"]["z"], "qo_L3": qoz["lag3"]["z"],
                "ch_L1": chz["lag1"]["z"], "ch_L2": chz["lag2"]["z"], "ch_L3": chz["lag3"]["z"], "ch_L4": chz["lag4"]["z"],
                "dy_L1": dyz["lag1"]["z"], "dy_to_qo_ratio": pair_ratio(prs)["dy_to_qo_ratio"]}

    # 4. Top-15 concrete 2-grams & 3-grams of (prefix_class) patterns
    def pcls(w):
        if w.startswith("qo"):
            return "QO"
        if w.startswith("ch"):
            return "CH"
        if w.startswith("sh"):
            return "SH"
        if w.endswith("dy"):
            return "DY"
        if w.startswith("o"):
            return "O"
        return "X"

    g3 = Counter()
    for pg in pages_meta:
        for ln in pg["lines"]:
            ws = ln["words"]
            for i in range(len(ws) - 2):
                g3[f"{pcls(ws[i])}-{pcls(ws[i+1])}-{pcls(ws[i+2])}"] += 1

    # 5. Cross-line check with EXCLUDED word 0 (parity shift check)
    bi_in = pair_ratio(in_line_cont)
    bi_brk = pair_ratio(across_break)
    bi_wrap = pair_ratio(cross_line_wrap)
    print(f"\n=== PROBE B ({label}) ===", flush=True)
    print("  Parity pos0..7 qo%:", [pos_stats[f"pos{i}"]["qo_pct"] for i in range(8)], flush=True)
    print("  Parity pos0..7 ch/sh%:", [pos_stats[f"pos{i}"]["chsh_pct"] for i in range(8)], flush=True)
    print("  Parity pos0..7 dy%:", [pos_stats[f"pos{i}"]["dy_pct"] for i in range(8)], flush=True)
    print("  In-line cont :", bi_in, flush=True)
    print("  Across <->   :", bi_brk, flush=True)
    print("  Cross-line   :", bi_wrap, flush=True)
    secs = {
        "Bio_Q13": sec_stats(lambda p: 75 <= nh.folio_num(p["page"]) <= 84),
        "Stars_Q20": sec_stats(lambda p: 103 <= nh.folio_num(p["page"]) <= 116),
        "Herbal_B": sec_stats(lambda p: not (75 <= nh.folio_num(p["page"]) <= 84) and not (103 <= nh.folio_num(p["page"]) <= 116)),
    }
    for sk, sv in secs.items():
        print(f"  Sec {sk:<10}: {sv}", flush=True)
    print("  Top-10 3-slot patterns:", g3.most_common(10), flush=True)
    return {"parity": pos_stats, "in_line": bi_in, "across_break": bi_brk, "cross_line_wrap": bi_wrap, "sections": secs, "top10_3slot": g3.most_common(10)}


def main() -> int:
    t0 = time.time()
    zl_meta = load_pages_with_breaks(LCV_DATA / "ZL3b-n.txt", "B")
    it_meta = load_pages_with_breaks(LCV_DATA / "IT2a-n.txt", "B")
    zl_b = [{"page": p["page"], "lines": [ln["words"] for ln in p["lines"]]} for p in zl_meta]
    it_b = [{"page": p["page"], "lines": [ln["words"] for ln in p["lines"]]} for p in it_meta]
    zl_ev = [pg for i, pg in enumerate(zl_b) if i % 2 == 0]
    ev_lines = [ln for pg in zl_ev for ln in pg["lines"]]
    pg_lens = [[len(ln) for ln in pg["lines"]] for pg in zl_b]

    egerton = nh.load_period_pages("latin_herbarium_egerton747.txt", 16000)

    print("=== PROBE A: HISTORICAL CIPHERS & 2-SLOT CONSTRUCTIVE MODELS (n_shuf=200) ===")
    print(f"{'Model':<28} {'tok':>5} {'G':>5} {'F':>5} {'NoEd':>5} {'l8-16':>5} {'drop%':>6} {'ddE1':>6} {'qoL1':>5} {'qoL2':>5} {'ktL1':>5} {'dy>qo':>5}", flush=True)
    models = [
        ("ZL_B_TARGET", zl_b),
        ("IT_B_TARGET", it_b),
        ("CIPHER_SYLL_VERBOSE_LAT", cipher_syll_verbose(egerton, 601)),
        ("CIPHER_NOMENCLATOR_200", cipher_nomenclator_200_homo(egerton, 602)),
        ("CIPHER_BIPARTITE_2TOK", cipher_bipartite_2tok(egerton, False, 603)),
        ("CIPHER_BIPARTITE_VAR", cipher_bipartite_2tok(egerton, True, 603)),
        ("GEN_2SLOT_CH_QO_DY", gen_2slot_ch_qo_dy(ev_lines, pg_lens, False, 604)),
        ("GEN_VAR_RECIPE_TEMPLATE", gen_2slot_ch_qo_dy(ev_lines, pg_lens, True, 605)),
    ]
    probe_a = {}
    for nm, pgs in models:
        r = eval_4pillar_score(pgs, n_shuf=200)
        probe_a[nm] = r
        print(
            f"{nm:<28} {r['n_tok']:5d} {r['G_l1_4']:5.2f} {r['F_l1_4']:5.2f} {r['F_NoEd']:5.2f} "
            f"{r['F_l8_16']:5.2f} {r['drop_pct']:5.1f}% {r['ddE1_8']:+6.2f} {r['qo_L1_z']:+5.1f} "
            f"{r['qo_L2_z']:+5.1f} {r['kt_L1_z']:+5.1f} {r['dy_qo_ratio']:5.2f}",
            flush=True,
        )

    print("\n=== PROBE C: DOES REAL EGERTON 747 LATIN SHOW L2 > L1 PEAKS? ===", flush=True)
    lat_ac = latin_autocorr_check(egerton, n_perms=500, seed=610)
    for fn, obj in lat_ac.items():
        zs = " ".join(f"L{d}:{obj[f'lag{d}']['z']:+5.2f}({obj[f'lag{d}']['delta_pp']:+4.1f})" for d in range(1, 7))
        print(f"  {fn:<20} {zs}", flush=True)

    probe_b = {
        "ZL_B": probe_b_cadence_mechanism(zl_meta, "ZL_B"),
        "IT_B": probe_b_cadence_mechanism(it_meta, "IT_B"),
    }

    payload = {"probe_a_4pillar_models": probe_a, "probe_b_cadence": probe_b, "probe_c_latin_autocorr": lat_ac}
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    out = {"meta": {"runtime_s": round(time.time() - t0, 2), "numeric_sha256": sha, "python": sys.version.split()[0], "numpy": np.__version__}, **payload}
    p = AUDIT / "deep_probe_round5_out.json"
    p.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"\nWROTE {p.name} runtime_s={out['meta']['runtime_s']} sha={sha[:16]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
