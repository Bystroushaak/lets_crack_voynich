#!/usr/bin/env python3
"""Tracks 1, 2, and 3 — Local CPU Battery (MIT-clean, deterministic, dual transcription):

Track 1: Unicode-safe cross-script fingerprint (raw_word, exact (w[0], w[-1]) buckets, n_shuf=200)
         across 13 typologically diverse medieval languages (Arabic, Hebrew, Greek, Armenian,
         Persian, Hungarian, Turkish, Basque, Old Czech, Occitan, ENHG German, Latin glossary
         Alphita, Latin herbal Egerton 747) vs Voynich ZL/IT B & A, PLUS entry-segmented
         herbals/glossaries (1 entry = 1 folio) and entry-segmented nomenclator!

Track 2: Currier A's own hidden rhythm (top cross-feature transitions, edit=1 pairs,
         -l/-r, ol/or/al/ar, d-init, ch/sh) AND Currier B paragraph-start (<%>),
         continuation, paragraph-end (<$>), mid-line vs line-end transition checks.

Track 3: d-/s-/y- line-opener stripping & last -> word 1 cross-line wrap test
         (skipping pos0!) for dy->qo, ch/sh->qo, qo->ch/sh, pos0 stripped ch/sh%,
         plus cross-line core MI (last->word0 vs last->word1 vs in-line lag1/lag2)
         against 500 within-folio line permutations on ZL_B, IT_B, ZL_A, IT_A.
"""
from __future__ import annotations

import hashlib
import json
import math
import random
import re
import sys
import time
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

AUDIT = Path(__file__).resolve().parent
ROOT = AUDIT.parents[2]
LCV_DATA = AUDIT.parents[2]  # data/ when inside data/results/<dir>/
PERIOD_DIR = LCV_DATA / "period"

sys.path.insert(0, str(AUDIT))
import deep_probe_round5 as dp  # noqa: E402
import lag_separation_audit as ls  # noqa: E402
import next_hypothesis_battery as nh  # noqa: E402
import verify_lag2_alternation as vl  # noqa: E402

WORD_UNI_RE = re.compile(r"[^\W\d_]+", re.UNICODE)


def load_unicode_words(fname: str, max_words: int = 20000) -> list[str]:
    txt = (PERIOD_DIR / fname).read_text(encoding="utf-8", errors="replace")
    txt = unicodedata.normalize("NFKC", txt).replace("ſ", "s")
    txt = re.sub(r"<[^>]+>", " ", txt)
    words = [w.lower() for w in WORD_UNI_RE.findall(txt) if len(w) >= 1]
    return words[:max_words]


def load_unicode_pages_entry_spaced(fname: str, n_entries: int = 80, entry_len: int = 220, gap: int = 350) -> list[dict]:
    """Sample disjoint non-contiguous 220-word windows simulating 1 independent herb/recipe entry per folio."""
    txt = (PERIOD_DIR / fname).read_text(encoding="utf-8", errors="replace")
    txt = unicodedata.normalize("NFKC", txt).replace("ſ", "s")
    txt = re.sub(r"<[^>]+>", " ", txt)
    all_w = [w.lower() for w in WORD_UNI_RE.findall(txt) if len(w) >= 1]
    step = max(entry_len, (len(all_w) - entry_len) // max(1, n_entries))
    pages = []
    pos = 0
    for idx in range(n_entries):
        if pos + entry_len > len(all_w):
            break
        chunk = all_w[pos : pos + entry_len]
        lns = [chunk[i : i + 9] for i in range(0, len(chunk), 9) if len(chunk[i : i + 9]) >= 2]
        pages.append({"page": f"ent{idx:03d}", "lines": lns})
        pos += max(entry_len + gap if step < entry_len + gap else step, entry_len)
        if pos + entry_len > len(all_w):
            break
    return pages


def load_alphita_entries() -> list[dict]:
    """Split medieval Latin glossary Alphita into real letter/section blocks or ~100-word chunks."""
    txt = (PERIOD_DIR / "latin_alphita.txt").read_text(encoding="utf-8", errors="replace")
    txt = unicodedata.normalize("NFKC", txt)
    # Split on blank-line paragraphs/entries; bundle into ~250-word folio sheets? Keep true short entries grouped?
    raw_w = [w.lower() for w in WORD_UNI_RE.findall(txt) if len(w) >= 1]
    # Also note Alphita is alphabetical A..Z! Each folio = 200 words (one alphabetical range!)
    return ls.chunk_lines_to_pages([raw_w[i : i + 9] for i in range(0, min(len(raw_w), 20000), 9) if len(raw_w[i : i + 9]) >= 2], 24)


def load_occitan_herb_entries() -> list[dict]:
    """Split Occitan 'Vertutz de las herbas' on real [De ...] herb headings."""
    txt = (PERIOD_DIR / "occitan_vertutz_de_las_herbas_auch.txt").read_text(encoding="utf-8", errors="replace")
    txt = unicodedata.normalize("NFKC", txt)
    blocks = re.split(r"\[De\s+", txt)
    pages = []
    for i, blk in enumerate(blocks):
        ws = [w.lower() for w in WORD_UNI_RE.findall(blk)]
        if len(ws) >= 20:
            lns = [ws[j : j + 9] for j in range(0, len(ws), 9) if len(ws[j : j + 9]) >= 2]
            pages.append({"page": f"occ_{i:03d}", "lines": lns})
    return pages


def eval_raw_word_skip_ppmi(pages: list[dict], lag_weights, within_folio: bool, zero_edit1: bool, join_lines: bool, n_shuf: int = 200, seed: int = 174) -> dict:
    """Script-agnostic raw-word Skip-PPMI with exact (w[0], w[-1]) seam buckets & optional edit<=1 zeroing."""
    rng = random.Random(seed)
    cnt: Counter[str] = Counter()
    parsed = []
    for pg in pages:
        psegs = []
        if join_lines:
            flat = [w for ln in pg["lines"] for w in ln]
            if flat:
                psegs.append(flat)
                cnt.update(flat)
        else:
            for ln in pg["lines"]:
                if ln:
                    psegs.append(ln)
                    cnt.update(ln)
        parsed.append(psegs)

    top_v = [w for w, _ in sorted(cnt.items(), key=lambda kv: (-kv[1], kv[0]))[:160]]
    c2i = {w: i for i, w in enumerate(top_v)}
    nt = len(top_v)
    if nt < 4:
        return {"n_tok": 0, "k_sig_99": 0, "excess_sv_mass": 0.0}

    edit_mult = np.ones((nt, nt), dtype=np.float64)
    if zero_edit1:
        for a in range(nt):
            wa = top_v[a]
            for b in range(a + 1, nt):
                if ls.fast_edit_le1(wa, top_v[b]):
                    edit_mult[a, b] = 0.0
                    edit_mult[b, a] = 0.0

    # Char seam indices (script-agnostic Unicode code points!)
    fc = [w[0] for w in top_v]
    lc = [w[-1] for w in top_v]
    alpha = sorted(set(fc) | set(lc))
    a2i = {c: i for i, c in enumerate(alpha)}
    f_idx = np.array([a2i[c] for c in fc], dtype=np.int64)
    l_idx = np.array([a2i[c] for c in lc], dtype=np.int64)
    na = len(alpha)

    flat_cids, flat_sbs, flat_pg, offs = [], [], [], []
    pos = 0
    for pi, psegs in enumerate(parsed):
        for seg in psegs:
            filt = [(c2i[w], (w[0], w[-1])) for w in seg if w in c2i]
            if len(filt) >= 2:
                offs.append((pos, len(filt)))
                for cid, sb in filt:
                    flat_cids.append(cid)
                    flat_sbs.append(sb)
                    flat_pg.append(pi)
                pos += len(filt)

    arr_obs = np.array(flat_cids, dtype=np.int64)
    lags = {}
    for dl, _ in lag_weights:
        xs, ys = [], []
        for off, L in offs:
            if L > dl:
                ra = np.arange(off, off + L - dl, dtype=np.int64)
                xs.append(ra)
                ys.append(ra + dl)
        lags[dl] = (np.concatenate(xs), np.concatenate(ys)) if xs else (np.zeros(0, dtype=np.int64), np.zeros(0, dtype=np.int64))

    def svals(arr):
        n2 = nt * nt
        c_tot = np.zeros((nt, nt), dtype=np.float64)
        for dl, wt in lag_weights:
            ia, ib = lags[dl]
            if ia.size == 0:
                continue
            va, vb = arr[ia], arr[ib]
            mat = np.bincount(va * nt + vb, minlength=n2).reshape(nt, nt).astype(np.float64)
            cm = 0.5 * (mat + mat.T)
            if dl == 1:
                tot_adj = float(va.size)
                cl, cr = l_idx[va], f_idx[vb]
                ch_l = np.bincount(cl, minlength=na).astype(np.float64) / tot_adj
                ch_r = np.bincount(cr, minlength=na).astype(np.float64) / tot_adj
                ch_lr = np.bincount(cl * na + cr, minlength=na * na).reshape(na, na).astype(np.float64) / tot_adj
                den = np.outer(ch_l, ch_r)
                with np.errstate(divide="ignore", invalid="ignore"):
                    pl = np.where(den > 0.0, ch_lr / den, 0.0)
                lm = np.where(pl > 1.05, pl - 1.0, 0.0)[l_idx[:, None], f_idx[None, :]]
                cm = cm * (edit_mult if zero_edit1 else 1.0)
                s1 = float(cm.sum())
                if s1 > 0.0:
                    pm = (cm.sum(axis=1) + 1.0) / (s1 + nt)
                    cm = np.maximum(0.0, cm - 0.35 * (0.5 * (lm + lm.T) * (np.outer(pm, pm) * s1)))
            elif zero_edit1:
                cm = cm * edit_mult
            c_tot += wt * cm
        np.fill_diagonal(c_tot, 0.0)
        tm = float(c_tot.sum())
        if tm <= 1e-9:
            return np.zeros(max(1, nt - 1), dtype=np.float64)
        p_ij = c_tot / tm
        p_i = p_ij.sum(axis=1)
        eps = 0.20 / max(1, nt * nt)
        pmi = np.log((p_ij + eps) / (np.outer(p_i, p_i) + eps))
        s_mat = np.maximum(0.0, 0.5 * (pmi + pmi.T))
        return np.linalg.svd(s_mat, compute_uv=False)[: max(1, nt - 1)]

    sig_obs = svals(arr_obs)
    k_sv = len(sig_obs)

    b_pos, b_pool = defaultdict(list), defaultdict(list)
    for pi_i, (cid, sb, p_i) in enumerate(zip(flat_cids, flat_sbs, flat_pg)):
        k = (p_i, sb) if within_folio else sb
        b_pos[k].append(pi_i)
        b_pool[k].append(cid)
    multi = [k for k in sorted(b_pool.keys()) if len(b_pool[k]) > 1]
    pos_arrs = {k: np.array(b_pos[k], dtype=np.int64) for k in multi}
    arr_w = arr_obs.copy()
    nulls = np.zeros((n_shuf, k_sv), dtype=np.float64)
    for s_i in range(n_shuf):
        for k in multi:
            sp = b_pool[k][:]
            rng.shuffle(sp)
            arr_w[pos_arrs[k]] = sp
        sv = svals(arr_w)
        nulls[s_i, : min(k_sv, len(sv))] = sv[: min(k_sv, len(sv))]
    p99 = np.percentile(nulls, 99, axis=0)
    return {
        "n_tok": len(flat_cids),
        "k_sig_99": int(np.sum(sig_obs > p99)),
        "excess_sv_mass": round(float(np.sum(np.maximum(0.0, sig_obs - p99))), 4),
    }


def raw_fingerprint(pages: list[dict], n_shuf: int = 200) -> dict:
    l1_4 = ((1, 0.35), (2, 0.30), (3, 0.20), (4, 0.15))
    l8_16 = ((8, 0.25), (10, 0.25), (12, 0.25), (16, 0.25))
    rg = eval_raw_word_skip_ppmi(pages, l1_4, False, False, False, n_shuf, 174)
    rf = eval_raw_word_skip_ppmi(pages, l1_4, True, False, False, n_shuf, 174)
    rne = eval_raw_word_skip_ppmi(pages, l1_4, True, True, False, n_shuf, 174)
    rm = eval_raw_word_skip_ppmi(pages, l8_16, True, False, True, n_shuf, 174)
    w8 = ls.window_repeat_rates(pages, 8, seed=77)
    w8f = ls.window_repeat_rates(ls.shuffle_pages(pages, within_folio=True, seed=555), 8, seed=77)
    drop = round(100.0 * (1.0 - rf["excess_sv_mass"] / max(0.01, rg["excess_sv_mass"])), 1)
    return {
        "n_pages": len(pages),
        "n_tok": rg["n_tok"],
        "G_l1_4": rg["excess_sv_mass"],
        "G_k": rg["k_sig_99"],
        "F_l1_4": rf["excess_sv_mass"],
        "F_k": rf["k_sig_99"],
        "F_NoEd": rne["excess_sv_mass"],
        "F_l8_16": rm["excess_sv_mass"],
        "drop_pct": drop,
        "ddE1_8": round(w8["obs_edit1_pct"] - w8f["obs_edit1_pct"], 2),
        "dEx8": w8["delta_exact_pp"],
    }


def mi_bits(xs: np.ndarray, ys: np.ndarray, k_dim: int) -> float:
    n = xs.size
    if n == 0:
        return 0.0
    cx = np.bincount(xs, minlength=k_dim).astype(np.float64)
    cy = np.bincount(ys, minlength=k_dim).astype(np.float64)
    cxy = np.bincount(xs * k_dim + ys, minlength=k_dim * k_dim).astype(np.float64)
    nz = cxy > 0
    if not np.any(nz):
        return 0.0
    idx = np.arange(k_dim * k_dim)[nz]
    ix, iy = idx // k_dim, idx % k_dim
    return float(np.sum((cxy[nz] / n) * np.log2((cxy[nz] * n) / (cx[ix] * cy[iy]))))


def strip_pos0_edge(w: str) -> str:
    if len(w) >= 4 and w[0] in ("d", "s", "y"):
        return w[1:]
    return w


def pair_ratios(pairs: list[tuple[str, str]]) -> dict:
    n = len(pairs)
    if n == 0:
        return {"n": 0}
    b_qo = sum(1 for _, b in pairs if b.startswith("qo")) / n
    b_ch = sum(1 for _, b in pairs if b.startswith(("ch", "sh"))) / n
    dy_p = [b for a, b in pairs if a.endswith("dy")]
    ch_p = [b for a, b in pairs if a.startswith(("ch", "sh"))]
    qo_p = [b for a, b in pairs if a.startswith("qo")]
    return {
        "n": n,
        "base_qo_pct": round(100 * b_qo, 1),
        "base_chsh_pct": round(100 * b_ch, 1),
        "dy_n": len(dy_p),
        "dy_to_qo_pct": round(100 * sum(1 for b in dy_p if b.startswith("qo")) / max(1, len(dy_p)), 1),
        "dy_to_qo_ratio": round((sum(1 for b in dy_p if b.startswith("qo")) / max(1, len(dy_p))) / max(1e-9, b_qo), 3),
        "chsh_to_qo_ratio": round((sum(1 for b in ch_p if b.startswith("qo")) / max(1, len(ch_p))) / max(1e-9, b_qo), 3),
        "qo_to_chsh_ratio": round((sum(1 for b in qo_p if b.startswith(("ch", "sh"))) / max(1, len(qo_p))) / max(1e-9, b_ch), 3),
    }


def cross_line_mi_test(pages_meta: list[dict], n_perms: int = 500, seed: int = 999) -> dict:
    """Compare in-line lag1, in-line lag2, cross-line (last->w0), cross-line (last->w1 SKIPPING pos0!),
    and cross-line (last->strip(w0)) top-32 raw-word MI vs 500 within-folio line permutations.
    """
    cnt = Counter(w for pg in pages_meta for ln in pg["lines"] for w in ln["words"])
    top31 = {w: i for i, (w, _) in enumerate(sorted(cnt.items(), key=lambda kv: (-kv[1], kv[0]))[:31])}
    K = 32
    def wid(w): return top31.get(w, 31)

    # In-line lag 1 & 2
    il1_a, il1_b, il2_a, il2_b = [], [], [], []
    for pg in pages_meta:
        for ln in pg["lines"]:
            ws = ln["words"]
            for a, b in zip(ws[:-1], ws[1:]):
                il1_a.append(wid(a)); il1_b.append(wid(b))
            for a, b in zip(ws[:-2], ws[2:]):
                il2_a.append(wid(a)); il2_b.append(wid(b))
    mi_il1 = mi_bits(np.array(il1_a), np.array(il1_b), K)
    mi_il2 = mi_bits(np.array(il2_a), np.array(il2_b), K)

    # Build contiguous same-paragraph line pairs indexed within each page
    pg_lines = []
    pg_pairs = []
    for pg in pages_meta:
        lns = pg["lines"]
        ws_list = [(wid(ln["words"][-1]), wid(ln["words"][0]), wid(ln["words"][1]) if len(ln["words"]) > 1 else -1, wid(strip_pos0_edge(ln["words"][0]))) for ln in lns]
        prs = []
        for idx in range(len(lns) - 1):
            if lns[idx + 1]["line_no"] == lns[idx]["line_no"] + 1 and not lns[idx]["is_pe"] and not lns[idx + 1]["is_pt"]:
                prs.append((idx, idx + 1))
        pg_lines.append(ws_list)
        pg_pairs.append(prs)

    def eval_mode(col_b: int, order_per_pg=None):
        xs, ys = [], []
        for p_i, prs in enumerate(pg_pairs):
            wl = pg_lines[p_i]
            ord_p = order_per_pg[p_i] if order_per_pg is not None else None
            for ia, ib in prs:
                la = ord_p[ia] if ord_p is not None else ia
                lb = ord_p[ib] if ord_p is not None else ib
                vb = wl[lb][col_b]
                if vb >= 0:
                    xs.append(wl[la][0])
                    ys.append(vb)
        return mi_bits(np.array(xs, dtype=np.int64), np.array(ys, dtype=np.int64), K), len(xs)

    rng = random.Random(seed)
    base_ords = [list(range(len(wl))) for wl in pg_lines]
    perms = []
    for _ in range(n_perms):
        p_o = []
        for o in base_ords:
            cp = o[:]
            rng.shuffle(cp)
            p_o.append(cp)
        perms.append(p_o)

    out = {"inline_lag1_bits": round(mi_il1, 5), "inline_lag2_bits": round(mi_il2, 5)}
    for lbl, col_b in (("last_to_w0", 1), ("last_to_w1_skip_pos0", 2), ("last_to_w0_stripped", 3)):
        obs, n_pr = eval_mode(col_b, None)
        ns = np.array([eval_mode(col_b, pm)[0] for pm in perms], dtype=np.float64)
        mu, sd = float(ns.mean()), max(1e-9, float(ns.std(ddof=1)))
        out[lbl] = {"n": n_pr, "obs_bits": round(obs, 5), "null_bits": round(mu, 5), "excess_bits": round(obs - mu, 5), "z": round((obs - mu) / sd, 2)}
    return out


def track2_currier_a(pages_meta: list[dict], label: str) -> dict:
    """Explore Currier A's own rhythm: top transitions on -l/-r, ol/or/al/ar, d-, ch/sh, o-, k/t."""
    def acls(w: str) -> str:
        if w.startswith("qo"): return "QO"
        if w.startswith("ch"): return "CH"
        if w.startswith("sh"): return "SH"
        if w in ("daiin", "dain"): return "DAIIN"
        if w.startswith("d"): return "D*"
        if w.endswith(("ol", "al")): return "*L"
        if w.endswith(("or", "ar")): return "*R"
        if w.endswith("y"): return "*Y"
        return "OTH"

    tot = Counter(acls(w) for pg in pages_meta for ln in pg["lines"] for w in ln["words"])
    n_tot = sum(tot.values())
    b1, b2 = Counter(), Counter()
    pairs_l1, pairs_l2 = 0, 0
    for pg in pages_meta:
        for ln in pg["lines"]:
            cs = [acls(w) for w in ln["words"]]
            for a, b in zip(cs[:-1], cs[1:]):
                b1[(a, b)] += 1; pairs_l1 += 1
            for a, b in zip(cs[:-2], cs[2:]):
                b2[(a, b)] += 1; pairs_l2 += 1

    def top_lifts(bc, n_p):
        rows = []
        for (a, b), c in bc.items():
            if c < 40:
                continue
            exp = (tot[a] / n_tot) * (tot[b] / n_tot) * n_p
            ratio = c / max(1e-9, exp)
            rows.append({"pair": f"{a}->{b}", "n": c, "ratio": round(ratio, 3)})
        rows.sort(key=lambda r: -r["ratio"])
        return rows[:10]

    # Direct l/r & ol/or/al/ar lag 1-4 checks
    pages_plain = [{"page": p["page"], "lines": [ln["words"] for ln in p["lines"]]} for p in pages_meta]
    lr_z = vl.lag_same_rate_z(pages_plain, "l_vs_r", lags=(1, 2, 3, 4), n_perms=400, seed=777)
    # Top concrete word-bigram pairs in A
    wbig = Counter()
    for pg in pages_meta:
        for ln in pg["lines"]:
            for a, b in zip(ln["words"][:-1], ln["words"][1:]):
                wbig[f"{a} {b}"] += 1
    return {
        "class_counts": dict(tot.most_common()),
        "top_lifts_lag1": top_lifts(b1, pairs_l1),
        "top_lifts_lag2": top_lifts(b2, pairs_l2),
        "l_vs_r_z": lr_z,
        "top12_word_bigrams": wbig.most_common(12),
    }


def main() -> int:
    t0 = time.time()
    n_shuf = 200
    zl_b_meta = dp.load_pages_with_breaks(LCV_DATA / "ZL3b-n.txt", "B")
    it_b_meta = dp.load_pages_with_breaks(LCV_DATA / "IT2a-n.txt", "B")
    zl_a_meta = dp.load_pages_with_breaks(LCV_DATA / "ZL3b-n.txt", "A")
    it_a_meta = dp.load_pages_with_breaks(LCV_DATA / "IT2a-n.txt", "A")
    plain = lambda m: [{"page": p["page"], "lines": [ln["words"] for ln in p["lines"]]} for p in m]

    # === TRACK 1: Cross-script raw-word fingerprint + entry-segmented tests ===
    print("=== TRACK 1A: CROSS-SCRIPT RAW-WORD FINGERPRINT (n_shuf=200, Unicode-safe) ===", flush=True)
    print(f"{'Language / Text':<28} {'pg':>3} {'tok':>5} {'G':>6} {'F':>6} {'NoEd':>6} {'l8-16':>6} {'drop%':>6} {'ddE1':>6} {'dEx8':>6}", flush=True)
    def chunk_file(fname: str, max_words: int = 20000, lpp: int = 28) -> list[dict]:
        ws = load_unicode_words(fname, max_words)
        lim = (len(ws) // 9) * 9
        return ls.chunk_lines_to_pages([ws[i : i + 9] for i in range(0, lim, 9)], lpp)

    t1_specs = [
        ("Voynich_ZL_B_raw", plain(zl_b_meta)),
        ("Voynich_IT_B_raw", plain(it_b_meta)),
        ("Voynich_ZL_A_raw", plain(zl_a_meta)),
        ("Voynich_IT_A_raw", plain(it_a_meta)),
        ("Arabic_IbnBaytar_Herbal", chunk_file("arabic_ibn_baytar_jami.txt")),
        ("Hebrew_Maimonides_Astro", chunk_file("hebrew_maimonides_mishneh_torah_madda_astronomy.txt")),
        ("Greek_Dioscorides_Herbal", chunk_file("greek_dioscorides_materia_medica.txt")),
        ("Armenian_Heratsi_Med", chunk_file("armenian_mkhitar_heratsi_jermants_mkhitarutiun.txt")),
        ("Persian_Mansuri_Med", chunk_file("persian_ibn_ilyas_kifaya_mansuri.txt")),
        ("Hungarian_Muncheni", chunk_file("hungarian_muncheni_kodex.txt")),
        ("Turkish_DedeKorkut", chunk_file("turkish_dede_korkut_dresden.txt")),
        ("Basque_Axular_Gero", chunk_file("basque_axular_gero.txt")),
        ("OldCzech_Herbar", chunk_file("oldczech_herbar_se_zdravovedou.txt")),
        ("Occitan_Herbal_Cont", chunk_file("occitan_vertutz_de_las_herbas_auch.txt", 20000, 24)),
        ("ENHG_Hortus_Sanitatis", chunk_file("enhg_hortus_sanitatis_johann_wonnecke_von_cube_kaub.txt")),
        ("Latin_Alphita_Glossary", load_alphita_entries()),
        ("Latin_Egerton747_Cont", chunk_file("latin_herbarium_egerton747.txt")),
    ]
    # Track 1B: Entry-segmented (1 entry = 1 folio) + codex-wide nomenclator
    ent_egerton = load_unicode_pages_entry_spaced("latin_herbarium_egerton747.txt", n_entries=80, entry_len=240, gap=600)
    ent_arabic = load_unicode_pages_entry_spaced("arabic_ibn_baytar_jami.txt", n_entries=80, entry_len=240, gap=2500)
    ent_greek = load_unicode_pages_entry_spaced("greek_dioscorides_materia_medica.txt", n_entries=80, entry_len=240, gap=1000)
    ent_occitan = load_occitan_herb_entries()
    ent_eg_nomen = dp.cipher_nomenclator_200_homo(ent_egerton, seed=808)
    t1_specs.extend([
        ("SEG_Egerton_80Entries", ent_egerton),
        ("SEG_Arabic_80Entries", ent_arabic),
        ("SEG_Greek_80Entries", ent_greek),
        ("SEG_Occitan_HerbEntries", ent_occitan),
        ("SEG_Egerton_Nomen200", ent_eg_nomen),
    ])

    t1_out = {}
    for nm, pgs in t1_specs:
        r = raw_fingerprint(pgs, n_shuf=n_shuf)
        t1_out[nm] = r
        print(f"{nm:<28} {r['n_pages']:3d} {r['n_tok']:5d} {r['G_l1_4']:6.2f} {r['F_l1_4']:6.2f} {r['F_NoEd']:6.2f} {r['F_l8_16']:6.2f} {r['drop_pct']:5.1f}% {r['ddE1_8']:+6.2f} {r['dEx8']:+6.2f}", flush=True)

    # === TRACK 2: Currier A rhythm + Currier B paragraph/line-end checks ===
    print("\n=== TRACK 2A: CURRIER A OWN RHYTHM ===", flush=True)
    t2_a_zl = track2_currier_a(zl_a_meta, "ZL_A")
    t2_a_it = track2_currier_a(it_a_meta, "IT_A")
    print("  ZL_A top lifts L1:", t2_a_zl["top_lifts_lag1"][:8])
    print("  ZL_A top lifts L2:", t2_a_zl["top_lifts_lag2"][:8])
    print("  ZL_A top word bigrams:", t2_a_zl["top12_word_bigrams"][:8])
    print("  IT_A top lifts L1:", t2_a_it["top_lifts_lag1"][:8])

    print("\n=== TRACK 2B: CURRIER B PARAGRAPH & LINE-END SPLITS ===", flush=True)
    t2_b = {}
    for lbl, meta in (("ZL_B", zl_b_meta), ("IT_B", it_b_meta)):
        pt_p, cont_p, pe_p, mid_p, end_p = [], [], [], [], []
        for pg in meta:
            for ln in pg["lines"]:
                ws = ln["words"]
                prs = list(zip(ws[:-1], ws[1:]))
                if ln["is_pt"]:
                    pt_p.extend(prs)
                elif ln["is_pe"]:
                    pe_p.extend(prs)
                else:
                    cont_p.extend(prs)
                if len(ws) >= 4:
                    mid_p.extend(zip(ws[1:-2], ws[2:-1]))
                    end_p.append((ws[-2], ws[-1]))
        t2_b[lbl] = {
            "para_top": pair_ratios(pt_p),
            "para_cont": pair_ratios(cont_p),
            "para_end": pair_ratios(pe_p),
            "line_mid": pair_ratios(mid_p),
            "line_end_pair": pair_ratios(end_p),
        }
        for k, v in t2_b[lbl].items():
            print(f"  {lbl} {k:<14}: dy>qo={v['dy_to_qo_ratio']:.2f}x({v['dy_to_qo_pct']}%) chsh>qo={v['chsh_to_qo_ratio']:.2f}x qo>chsh={v['qo_to_chsh_ratio']:.2f}x n={v['n']}", flush=True)

    # === TRACK 3: d-/s-/y- line-opener stripping & last->word1 cross-line wrap test ===
    print("\n=== TRACK 3: LINE-OPENER STRIPPING & LAST -> WORD 1 CROSS-LINE WRAP ===", flush=True)
    t3_out = {}
    for lbl, meta in (("ZL_B", zl_b_meta), ("IT_B", it_b_meta)):
        in_p, w0_p, w1_p, w0s_p = [], [], [], []
        pos0_raw_ch = pos0_strip_ch = pos0_n = pos1_ch = 0
        for pg in meta:
            lns = pg["lines"]
            for idx, ln in enumerate(lns):
                ws = ln["words"]
                pos0_n += 1
                if ws[0].startswith(("ch", "sh")):
                    pos0_raw_ch += 1
                if strip_pos0_edge(ws[0]).startswith(("ch", "sh")):
                    pos0_strip_ch += 1
                if len(ws) > 1 and ws[1].startswith(("ch", "sh")):
                    pos1_ch += 1
                for a, b in zip(ws[:-1], ws[1:]):
                    in_p.append((a, b))
                if idx + 1 < len(lns) and lns[idx + 1]["line_no"] == lns[idx]["line_no"] + 1 and not ln["is_pe"] and not lns[idx + 1]["is_pt"]:
                    nw = lns[idx + 1]["words"]
                    w0_p.append((ws[-1], nw[0]))
                    w0s_p.append((ws[-1], strip_pos0_edge(nw[0])))
                    if len(nw) > 1:
                        w1_p.append((ws[-1], nw[1]))
        mi_wrap = cross_line_mi_test(meta, n_perms=500, seed=999)
        t3_out[lbl] = {
            "pos0_raw_chsh_pct": round(100 * pos0_raw_ch / max(1, pos0_n), 1),
            "pos0_stripped_chsh_pct": round(100 * pos0_strip_ch / max(1, pos0_n), 1),
            "pos1_chsh_pct": round(100 * pos1_ch / max(1, pos0_n), 1),
            "inline": pair_ratios(in_p),
            "wrap_last_to_w0": pair_ratios(w0_p),
            "wrap_last_to_w0_stripped": pair_ratios(w0s_p),
            "wrap_last_to_w1_skip_pos0": pair_ratios(w1_p),
            "cross_line_mi_500perms": mi_wrap,
        }
        print(f"  {lbl} pos0 ch/sh: raw={t3_out[lbl]['pos0_raw_chsh_pct']}% -> stripped={t3_out[lbl]['pos0_stripped_chsh_pct']}%  (vs pos1={t3_out[lbl]['pos1_chsh_pct']}%)", flush=True)
        for k in ("inline", "wrap_last_to_w0", "wrap_last_to_w0_stripped", "wrap_last_to_w1_skip_pos0"):
            v = t3_out[lbl][k]
            print(f"    {k:<26} dy>qo={v['dy_to_qo_ratio']:.2f}x({v['dy_to_qo_pct']}%) chsh>qo={v['chsh_to_qo_ratio']:.2f}x qo>chsh={v['qo_to_chsh_ratio']:.2f}x n={v['n']}", flush=True)
        print(f"    MI(500p): {mi_wrap}", flush=True)

    # Also cross-line MI for Currier A
    t3_out["ZL_A_mi"] = cross_line_mi_test(zl_a_meta, n_perms=500, seed=999)
    t3_out["IT_A_mi"] = cross_line_mi_test(it_a_meta, n_perms=500, seed=999)
    print(f"  ZL_A MI(500p): {t3_out['ZL_A_mi']}", flush=True)
    print(f"  IT_A MI(500p): {t3_out['IT_A_mi']}", flush=True)

    payload = {
        "track1_cross_script_and_segmented": t1_out,
        "track2_currier_a_rhythm": {"ZL_A": t2_a_zl, "IT_A": t2_a_it},
        "track2_currier_b_para_line": t2_b,
        "track3_edge_strip_and_wrap": t3_out,
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    out = {"meta": {"runtime_s": round(time.time() - t0, 2), "n_shuf": n_shuf, "numeric_sha256": sha}, **payload}
    p = AUDIT / "tracks_123_out.json"
    p.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"\nWROTE {p.name} runtime_s={out['meta']['runtime_s']} sha={sha[:16]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
