#!/usr/bin/env python3
"""
I642: Paragraph openers (lines 2..N) and mid-text benched gallows (cXh)
as state settings (RemoteFox's odstavec_nastaveni, 1 Nov 2026).

Follows data/results/2026-12-21_paragraph_bench_settings/plan.md (seed 20261221).
Directly loads manuscript paragraphs via box.sources.pages and f57v Ring-2
gallows coordinates via box.sources.wheel.glyphs(2).
"""

from __future__ import annotations

import csv
import math
import pathlib
import random
import re
import sys
import time
from collections import Counter, defaultdict

import numpy as np

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
SCRIPTS_DIR = REPO_ROOT / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from box.sources import pages, wheel  # noqa: E402

OUT_DIR = pathlib.Path(__file__).resolve().parent
SEED = 20261221
N_DRAWS = 200
GALLOWS4 = ("p", "f", "t", "k")
OPENER6 = ("p", "f", "t", "k", "o", "OTHER")
CHANNELS = ("k_kt", "qo", "sh", "ch", "dy", "aiin")
# Vector indices for raw word counts: [N, has_k, has_t, qo, sh, ch, dy, aiin, pf]
V_N, V_K, V_T, V_QO, V_SH, V_CH, V_DY, V_AIIN, V_PF = range(9)
V_DIM = 9


def folio_parity(name: str) -> str | None:
    m = re.search(r"(\d+)", str(name))
    if not m:
        return None
    return "ODD" if (int(m.group(1)) % 2) == 1 else "EVEN"


def first_canonical_unit(wd) -> str:
    for pos in wd.units:
        if pos and pos[0]:
            return str(pos[0][0])
    return wd.written[0] if wd.written else ""


def word_vec(w: str) -> np.ndarray:
    v = np.zeros(V_DIM, dtype=np.float64)
    v[V_N] = 1.0
    if "k" in w:
        v[V_K] = 1.0
    if "t" in w:
        v[V_T] = 1.0
    if w.startswith("qo"):
        v[V_QO] = 1.0
    if w.startswith("sh"):
        v[V_SH] = 1.0
    if w.startswith("ch"):
        v[V_CH] = 1.0
    if w.endswith("dy"):
        v[V_DY] = 1.0
    if w.endswith("aiin") or w.endswith("ain"):
        v[V_AIIN] = 1.0
    if ("p" in w) or ("f" in w):
        v[V_PF] = 1.0
    return v


def ending_class(w: str) -> str:
    if w.endswith("dy"):
        return "-dy"
    if w.endswith("y"):
        return "-y"
    if w.endswith(("aiin", "ain", "iin", "in")):
        return "-in"
    if w.endswith(("ol", "al", "l")):
        return "-l"
    if w.endswith(("or", "ar", "r")):
        return "-r"
    return "OTHER"


def bench_gallows(w: str) -> str | None:
    hits = [g for g in GALLOWS4 if f"c{g}h" in w]
    return hits[0] if len(hits) == 1 else None


def bare_gallows(w: str) -> str | None:
    if any(f"c{g}h" in w for g in GALLOWS4):
        return None
    hits = [g for g in GALLOWS4 if g in w]
    return hits[0] if len(hits) == 1 else None


def counts_to_6ch(v: np.ndarray) -> np.ndarray:
    n = max(1.0, float(v[V_N]))
    kt_den = float(v[V_K] + v[V_T])
    kt = float(v[V_K]) / kt_den if kt_den > 0 else np.nan
    return np.array(
        [
            kt,
            float(v[V_QO]) / n,
            float(v[V_SH]) / n,
            float(v[V_CH]) / n,
            float(v[V_DY]) / n,
            float(v[V_AIIN]) / n,
        ],
        dtype=np.float64,
    )


def load_corpus_pages(reading: str, language: str, parity: str = "FULL") -> list[dict]:
    """
    Load canonical paragraphs as lightweight plain dicts:
    [{name, hand, paragraphs: [[[(written, first_unit), ...], ...], ...]}]
    """
    txt = pages(reading=reading, language=language, kind="P")
    out = []
    for pg in txt:
        par = folio_parity(pg.name)
        if parity == "ODD" and par != "ODD":
            continue
        if parity == "EVEN" and par != "EVEN":
            continue
        paras = []
        for pa in pg.paragraphs:
            lines = []
            for ln in pa:
                toks = [(wd.written, first_canonical_unit(wd)) for wd in ln if wd.written]
                if toks:
                    lines.append(toks)
            if lines:
                paras.append(lines)
        if paras:
            out.append({"name": pg.name, "hand": pg.hand, "paragraphs": paras})
    return out


# ---------------------------------------------------------------------------
# Planted data generators (exact real page/paragraph/line/position skeleton)
# ---------------------------------------------------------------------------

def weighted_sample_from_page(
    pool_words: list[str],
    pool_vecs: np.ndarray,
    rng: random.Random,
    k_words: int,
    tilt_channel: str | None = None,
    tilt_delta: float = 0.0,
) -> list[str]:
    """
    Sample k_words from real same-page words with an exact target shift tilt_delta
    on one channel (or no shift when tilt_channel is None).
    """
    n_pool = len(pool_words)
    if n_pool == 0:
        return []
    if tilt_channel is None or abs(tilt_delta) < 1e-12:
        return [pool_words[rng.randrange(n_pool)] for _ in range(k_words)]

    if tilt_channel == "k_kt":
        mask_k = pool_vecs[:, V_K] > 0.5
        mask_t = (pool_vecs[:, V_T] > 0.5) & (~mask_k)
        nk = int(mask_k.sum())
        nt = int(mask_t.sum())
        if nk == 0 or nt == 0:
            return [pool_words[rng.randrange(n_pool)] for _ in range(k_words)]
        p0 = nk / (nk + nt)
        p1 = min(0.98, max(0.02, p0 + tilt_delta))
        wk = p1 / p0
        wt = (1.0 - p1) / (1.0 - p0)
        weights = np.ones(n_pool, dtype=np.float64)
        weights[mask_k] = wk
        weights[mask_t] = wt
    else:
        col_map = {"dy": V_DY, "aiin": V_AIIN, "sh": V_SH, "qo": V_QO, "ch": V_CH}
        col = col_map[tilt_channel]
        mask = pool_vecs[:, col] > 0.5
        n1 = int(mask.sum())
        n0 = n_pool - n1
        if n1 == 0 or n0 == 0:
            return [pool_words[rng.randrange(n_pool)] for _ in range(k_words)]
        p0 = n1 / n_pool
        p1 = min(0.98, max(0.02, p0 + tilt_delta))
        weights = np.full(n_pool, (1.0 - p1) / (1.0 - p0), dtype=np.float64)
        weights[mask] = p1 / p0

    cdf = np.cumsum(weights)
    tot = float(cdf[-1])
    out = []
    for _ in range(k_words):
        u = rng.random() * tot
        idx = int(np.searchsorted(cdf, u, side="right"))
        if idx >= n_pool:
            idx = n_pool - 1
        out.append(pool_words[idx])
    return out


def build_planted_para_corpus(real_pages: list[dict], scale: float, seed: int) -> list[dict]:
    """
    Part 1 plant: keep exact pages, paragraphs, line lengths, and line-0 openers;
    regenerate lines 2..N from real same-page words with per-opener state tilt:
      p -> +10*scale pp dy, f -> +10*scale pp aiin,
      t -> -10*scale pp k/(k+t), k -> +10*scale pp k/(k+t).
    """
    rng = random.Random(seed)
    tilt_map = {
        "p": ("dy", +0.10 * scale),
        "f": ("aiin", +0.10 * scale),
        "t": ("k_kt", -0.10 * scale),
        "k": ("k_kt", +0.10 * scale),
    }
    planted = []
    for pg in real_pages:
        pool_w = [w for pa in pg["paragraphs"] for ln in pa[1:] for w, _ in ln]
        if not pool_w:
            pool_w = [w for pa in pg["paragraphs"] for ln in pa for w, _ in ln]
        pool_v = np.array([word_vec(w) for w in pool_w], dtype=np.float64)
        new_paras = []
        for pa in pg["paragraphs"]:
            op = pa[0][0][1]
            ch, dlt = tilt_map.get(op, (None, 0.0))
            new_lines = [list(pa[0])]
            for ln in pa[1:]:
                ws = weighted_sample_from_page(pool_w, pool_v, rng, len(ln), ch, dlt)
                new_lines.append([(w, w[0] if w else "") for w in ws])
            new_paras.append(new_lines)
        planted.append({"name": pg["name"], "hand": pg["hand"], "paragraphs": new_paras})
    return planted


def build_planted_bench_corpus(
    real_pages: list[dict],
    scale: float,
    seed: int,
    also_para_body: bool = False,
) -> list[dict]:
    """
    Part 2 (& Part 3 when also_para_body=True) plant: keep exact pages, paragraphs,
    line lengths, line-0 openers, and exact BENCH/BARE gallows token positions intact;
    regenerate all non-anchor words from real same-page words. Immediately after each
    BENCH X occurrence, tilt the next 6 non-anchor words (crossing lines within the
    same paragraph, reset on next bench or paragraph end):
      cth -> k/(k+t) -15*scale pp and sh -5*scale pp
      ckh -> k/(k+t) +15*scale pp
      cph -> dy +15*scale pp
      cfh -> aiin +15*scale pp
    When also_para_body=True, apply the same {p:+dy, f:+aiin, t:-k_kt, k:+k_kt}
    background tilt (at 0.10*scale) to lines 2..N outside post-bench windows.
    """
    rng = random.Random(seed)
    bench_tilts = {
        "t": [("k_kt", -0.15 * scale), ("sh", -0.05 * scale)],
        "k": [("k_kt", +0.15 * scale)],
        "p": [("dy", +0.15 * scale)],
        "f": [("aiin", +0.15 * scale)],
    }
    para_tilts = {
        "p": ("dy", +0.10 * scale),
        "f": ("aiin", +0.10 * scale),
        "t": ("k_kt", -0.10 * scale),
        "k": ("k_kt", +0.10 * scale),
    }
    planted = []
    for pg in real_pages:
        pool_w = [w for pa in pg["paragraphs"] for ln in pa[1:] for w, _ in ln if bench_gallows(w) is None]
        if len(pool_w) < 5:
            pool_w = [w for pa in pg["paragraphs"] for ln in pa for w, _ in ln]
        pool_v = np.array([word_vec(w) for w in pool_w], dtype=np.float64)
        new_paras = []
        for pa in pg["paragraphs"]:
            op = pa[0][0][1]
            p_ch, p_dlt = para_tilts.get(op, (None, 0.0)) if also_para_body else (None, 0.0)
            new_lines = [list(pa[0])]
            active_bench = None
            rem_steps = 0
            for ln in pa[1:]:
                nln = []
                for w, u0 in ln:
                    bg = bench_gallows(w)
                    if bg is not None:
                        nln.append((w, u0))
                        active_bench = bg
                        rem_steps = 6
                        continue
                    if bare_gallows(w) is not None:
                        # Keep exact bare gallows anchors for BARE_MATCHED stratification
                        # while letting downstream words still carry the active state!
                        if active_bench is not None and rem_steps > 0:
                            rem_steps -= 1
                            if rem_steps == 0:
                                active_bench = None
                        nln.append((w, u0))
                        continue
                    if active_bench is not None and rem_steps > 0:
                        if active_bench == "t":
                            # Joint k/kt & sh tilt by combining two weights
                            n_pool = len(pool_w)
                            weights = np.ones(n_pool, dtype=np.float64)
                            mk = pool_v[:, V_K] > 0.5
                            mt = (pool_v[:, V_T] > 0.5) & (~mk)
                            if mk.sum() > 0 and mt.sum() > 0:
                                p0 = float(mk.sum()) / float(mk.sum() + mt.sum())
                                p1 = min(0.98, max(0.02, p0 - 0.15 * scale))
                                weights[mk] *= p1 / p0
                                weights[mt] *= (1.0 - p1) / (1.0 - p0)
                            msh = pool_v[:, V_SH] > 0.5
                            if msh.sum() > 0 and (~msh).sum() > 0:
                                s0 = float(msh.sum()) / n_pool
                                s1 = min(0.98, max(0.005, s0 - 0.05 * scale))
                                weights[msh] *= s1 / s0
                                weights[~msh] *= (1.0 - s1) / (1.0 - s0)
                            cdf = np.cumsum(weights)
                            idx = int(np.searchsorted(cdf, rng.random() * float(cdf[-1]), side="right"))
                            idx = min(idx, n_pool - 1)
                            nw = pool_w[idx]
                        else:
                            ch, dlt = bench_tilts[active_bench][0]
                            nw = weighted_sample_from_page(pool_w, pool_v, rng, 1, ch, dlt)[0]
                        rem_steps -= 1
                        if rem_steps == 0:
                            active_bench = None
                    else:
                        nw = weighted_sample_from_page(pool_w, pool_v, rng, 1, p_ch, p_dlt)[0]
                    nln.append((nw, nw[0] if nw else ""))
                new_lines.append(nln)
            new_paras.append(new_lines)
        planted.append({"name": pg["name"], "hand": pg["hand"], "paragraphs": new_paras})
    return planted


# ---------------------------------------------------------------------------
# Part 1: Paragraph Opener -> Body (lines 2..N)
# ---------------------------------------------------------------------------

def extract_para_records(corpus_pages: list[dict], mode: str) -> tuple[list[dict], Counter]:
    """
    Extract eligible paragraph body records (strictly lines 2..N, >= 5 body words).
    mode in {"GALLOWS4", "OPENER6"}.
    """
    word_df = Counter()
    for pg in corpus_pages:
        for pa in pg["paragraphs"]:
            if len(pa) < 2:
                continue
            for ln in pa[1:]:
                for w, _ in ln:
                    word_df[w] += 1

    records = []
    for pg_idx, pg in enumerate(corpus_pages):
        for pa_idx, pa in enumerate(pg["paragraphs"]):
            if len(pa) < 2 or not pa[0]:
                continue
            body_ws = [w for ln in pa[1:] for w, _ in ln]
            if len(body_ws) < 5:
                continue
            u0 = pa[0][0][1]
            if mode == "GALLOWS4":
                if u0 not in GALLOWS4:
                    continue
                op = u0
            else:
                op = u0 if u0 in ("p", "f", "t", "k", "o") else "OTHER"

            v = np.zeros(V_DIM, dtype=np.float64)
            tf = Counter()
            for w in body_ws:
                v += word_vec(w)
                if word_df[w] >= 2:
                    tf[w] += 1
            norm = math.sqrt(sum(c * c for c in tf.values()))
            tf_norm = {w: c / norm for w, c in tf.items()} if norm > 0 else {}
            records.append(
                {
                    "page_idx": pg_idx,
                    "page": pg["name"],
                    "para_idx": pa_idx,
                    "opener": op,
                    "vec": v,
                    "ch6": counts_to_6ch(v),
                    "n_words": len(body_ws),
                    "pf_rate": float(v[V_PF]) / len(body_ws),
                    "tf_norm": tf_norm,
                }
            )
    return records, word_df


def compute_para_metrics(
    records: list[dict],
    labels: list[str],
    ch_sd: np.ndarray | None = None,
) -> tuple[dict[str, float], np.ndarray, dict[str, np.ndarray], dict[str, int]]:
    """
    Compute Part 1 metrics for a given assignment of opener labels (same length as records):
      - s_para_6ch: weighted within-page between-opener variance across 6 standardized channels
      - delta_cos_vocab: mean across pages of (same-opener cosine - diff-opener cosine)
      - delta_pf_body: mean across pages of (pf_rate(p/f paras) - pf_rate(t/k paras))
      - P_mat: per-opener weighted mean within-page residual (unstandardized 6ch)
    """
    by_page = defaultdict(list)
    for i, r in enumerate(records):
        by_page[r["page_idx"]].append(i)

    res_rows = []
    res_weights = []
    res_labels = []
    page_cos_diffs = []
    page_pf_diffs = []

    for pg_idx, idxs in by_page.items():
        if len(idxs) < 2:
            continue
        pg_labels = [labels[i] for i in idxs]
        if len(set(pg_labels)) < 2:
            continue

        # Within-page weighted mean 6ch vector (using pooled page counts)
        v_pg = np.zeros(V_DIM, dtype=np.float64)
        for i in idxs:
            v_pg += records[i]["vec"]
        pg_ch6 = counts_to_6ch(v_pg)

        for i in idxs:
            ch = records[i]["ch6"]
            diff = ch - pg_ch6
            # Replace rare nan k_kt (paragraph with 0 k and 0 t) by 0 residual
            diff = np.where(np.isnan(diff), 0.0, diff)
            res_rows.append(diff)
            res_weights.append(float(records[i]["n_words"]))
            res_labels.append(labels[i])

        # Vocabulary cosine similarity: same-opener pairs vs diff-opener pairs on this page
        same_c, diff_c = [], []
        for a_pos in range(len(idxs)):
            ia = idxs[a_pos]
            tfa = records[ia]["tf_norm"]
            if not tfa:
                continue
            la = labels[ia]
            for b_pos in range(a_pos + 1, len(idxs)):
                ib = idxs[b_pos]
                tfb = records[ib]["tf_norm"]
                if not tfb:
                    continue
                if len(tfa) <= len(tfb):
                    dot = sum(val * tfb.get(k, 0.0) for k, val in tfa.items())
                else:
                    dot = sum(val * tfa.get(k, 0.0) for k, val in tfb.items())
                if la == labels[ib]:
                    same_c.append(dot)
                else:
                    diff_c.append(dot)
        if same_c and diff_c:
            page_cos_diffs.append(float(np.mean(same_c) - np.mean(diff_c)))

        # p/f leak past line 0: p/f-opened vs t/k-opened on same page
        pf_grp = [records[i]["pf_rate"] for i in idxs if labels[i] in ("p", "f")]
        tk_grp = [records[i]["pf_rate"] for i in idxs if labels[i] in ("t", "k")]
        if pf_grp and tk_grp:
            page_pf_diffs.append(float(np.mean(pf_grp) - np.mean(tk_grp)))

    if not res_rows:
        zero_sd = np.ones(6, dtype=np.float64)
        return (
            {"s_para_6ch": 0.0, "delta_cos_vocab": 0.0, "delta_pf_body": 0.0, "n_paras": 0, "n_cos_pages": 0},
            zero_sd,
            {},
            {},
        )

    res_arr = np.array(res_rows, dtype=np.float64)
    w_arr = np.array(res_weights, dtype=np.float64)
    if ch_sd is None:
        ch_sd = np.std(res_arr, axis=0)
        ch_sd = np.where(ch_sd < 1e-9, 1.0, ch_sd)

    res_std = res_arr / ch_sd
    tot_w = float(w_arr.sum())
    s_6ch = 0.0
    p_mat: dict[str, np.ndarray] = {}
    counts_by_lbl: dict[str, int] = {}

    for g in sorted(set(res_labels)):
        mask = np.array([lbl == g for lbl in res_labels], dtype=bool)
        wg = w_arr[mask]
        sum_wg = float(wg.sum())
        counts_by_lbl[g] = int(mask.sum())
        if sum_wg <= 0:
            continue
        mu_std = np.sum(res_std[mask] * wg[:, None], axis=0) / sum_wg
        mu_raw = np.sum(res_arr[mask] * wg[:, None], axis=0) / sum_wg
        p_mat[g] = mu_raw
        s_6ch += (sum_wg / tot_w) * float(np.dot(mu_std, mu_std))

    metrics = {
        "s_para_6ch": s_6ch,
        "delta_cos_vocab": float(np.mean(page_cos_diffs)) if page_cos_diffs else 0.0,
        "delta_pf_body": float(np.mean(page_pf_diffs)) if page_pf_diffs else 0.0,
        "n_paras": len(res_rows),
        "n_cos_pages": len(page_cos_diffs),
    }
    return metrics, ch_sd, p_mat, counts_by_lbl


def run_part1_cell(
    corpus_pages: list[dict],
    mode: str,
    seed: int,
    n_draws: int = N_DRAWS,
) -> tuple[dict, list[list[str]], dict[str, np.ndarray], dict[str, int]]:
    records, _ = extract_para_records(corpus_pages, mode)
    real_labels = [r["opener"] for r in records]
    obs, ch_sd, p_mat, cnts = compute_para_metrics(records, real_labels, ch_sd=None)

    by_page = defaultdict(list)
    for i, r in enumerate(records):
        by_page[r["page_idx"]].append(i)

    rng = random.Random(seed)
    null_s6 = []
    null_cos = []
    null_pf = []
    shuf_label_sets = []
    for _ in range(n_draws):
        shuf = list(real_labels)
        for idxs in by_page.values():
            if len(idxs) >= 2:
                vals = [real_labels[i] for i in idxs]
                rng.shuffle(vals)
                for i, val in zip(idxs, vals):
                    shuf[i] = val
        shuf_label_sets.append(shuf)
        m, _, _, _ = compute_para_metrics(records, shuf, ch_sd=ch_sd)
        null_s6.append(m["s_para_6ch"])
        null_cos.append(m["delta_cos_vocab"])
        null_pf.append(m["delta_pf_body"])

    res = {
        "n_paras": obs["n_paras"],
        "n_cos_pages": obs["n_cos_pages"],
        "s_para_6ch": obs["s_para_6ch"],
        "s_para_6ch_null": float(np.mean(null_s6)),
        "wins_s6": int(sum(obs["s_para_6ch"] > x for x in null_s6)),
        "delta_cos_vocab": obs["delta_cos_vocab"],
        "delta_cos_null": float(np.mean(null_cos)),
        "wins_cos": int(sum(obs["delta_cos_vocab"] > x for x in null_cos)),
        "delta_pf_body": obs["delta_pf_body"],
        "delta_pf_null": float(np.mean(null_pf)),
        "wins_pf": int(sum(obs["delta_pf_body"] > x for x in null_pf)),
        "records": records,
        "ch_sd": ch_sd,
    }
    return res, shuf_label_sets, p_mat, cnts


# ---------------------------------------------------------------------------
# Part 2: Mid-Text Benched Gallows (cXh) -> Causal Downstream Switch
# ---------------------------------------------------------------------------

def extract_gallows_events(corpus_pages: list[dict], window: str) -> tuple[list[dict], list[dict]]:
    """
    Extract BENCH and BARE gallows events strictly on interior lines (li >= 1).
    window in {"W_3W", "W_LAG2", "W_LINE"}.
    Each event carries precomputed BEF and AFT 9-dim raw count vectors.
    """
    bench_events = []
    bare_events = []
    para_uid = 0

    for pg_idx, pg in enumerate(corpus_pages):
        for pa in pg["paragraphs"]:
            para_uid += 1
            if len(pa) < 2:
                continue
            # Precompute word vectors for flat stream and per-line sums
            flat_ws = []
            flat_vecs = []
            flat_meta = []  # (li, wi, line_len)
            line_vecs = []
            for li, ln in enumerate(pa):
                lv = np.zeros(V_DIM, dtype=np.float64)
                lsz = len(ln)
                for wi, (w, _) in enumerate(ln):
                    wv = word_vec(w)
                    lv += wv
                    flat_ws.append(w)
                    flat_vecs.append(wv)
                    flat_meta.append((li, wi, lsz))
                line_vecs.append(lv)

            n_flat = len(flat_ws)
            n_lines = len(pa)

            for idx, (li, wi, lsz) in enumerate(flat_meta):
                if li < 1:
                    continue
                w = flat_ws[idx]
                bg = bench_gallows(w)
                br = bare_gallows(w) if bg is None else None
                if bg is None and br is None:
                    continue

                if window in ("W_3W", "W_LAG2"):
                    if wi < 1 or wi > lsz - 2:
                        continue
                    if window == "W_3W":
                        bef_idxs = [idx + d for d in (-3, -2, -1) if 0 <= idx + d < n_flat]
                        aft_idxs = [idx + d for d in (1, 2, 3) if 0 <= idx + d < n_flat]
                    else:
                        bef_idxs = [idx - 2] if idx - 2 >= 0 else []
                        aft_idxs = [idx + 2] if idx + 2 < n_flat else []
                    if not bef_idxs or not aft_idxs:
                        continue
                    v_bef = np.sum([flat_vecs[j] for j in bef_idxs], axis=0)
                    v_aft = np.sum([flat_vecs[j] for j in aft_idxs], axis=0)
                elif window == "W_LINE":
                    if li < 1 or li > n_lines - 2:
                        continue
                    v_bef = line_vecs[li - 1].copy()
                    v_aft = line_vecs[li + 1].copy()
                else:
                    raise ValueError(f"Unknown window {window!r}")

                ec = ending_class(w)
                ey = "-y" if w.endswith("y") else "non-y"
                pq = min(3, int(4 * wi / max(1, lsz)))
                ev = {
                    "page_idx": pg_idx,
                    "page": pg["name"],
                    "para_uid": para_uid,
                    "g": bg if bg is not None else br,
                    "word": w,
                    "ec": ec,
                    "ey": ey,
                    "pq": pq,
                    "bef": v_bef,
                    "aft": v_aft,
                }
                if bg is not None:
                    bench_events.append(ev)
                else:
                    bare_events.append(ev)

    return bench_events, bare_events


def compute_bench_metrics_from_arrays(
    bef_arr: np.ndarray,
    aft_arr: np.ndarray,
    g_arr: list[str],
) -> tuple[dict[str, float], dict[str, np.ndarray], dict[str, int]]:
    """
    Fast computation of all Part 2 metrics from aligned (bef_arr, aft_arr, g_arr).
    Returns (metrics_dict, delta_6ch_by_g, count_by_g).
    """
    n_ev = len(g_arr)
    if n_ev == 0:
        return (
            {
                "n_bench": 0,
                "n_cth": 0,
                "n_ckh": 0,
                "delta_kt_cth": 0.0,
                "delta_kt_ckh": 0.0,
                "delta_kt_diff": 0.0,
                "delta_sh_cth": 0.0,
                "s_4g": 0.0,
            },
            {},
            {},
        )

    deltas: dict[str, np.ndarray] = {}
    counts: dict[str, int] = {}
    for g in GALLOWS4:
        idxs = [i for i, x in enumerate(g_arr) if x == g]
        counts[g] = len(idxs)
        if not idxs:
            continue
        vb = bef_arr[idxs].sum(axis=0)
        va = aft_arr[idxs].sum(axis=0)
        c_bef = counts_to_6ch(vb)
        c_aft = counts_to_6ch(va)
        d = c_aft - c_bef
        d = np.where(np.isnan(d), 0.0, d)
        deltas[g] = d

    # Weighted S_4G across gallows with >= 5 occurrences
    valid_gs = [g for g in GALLOWS4 if counts.get(g, 0) >= 5 and g in deltas]
    if len(valid_gs) >= 2:
        tot_w = sum(counts[g] for g in valid_gs)
        d_mean = sum((counts[g] / tot_w) * deltas[g] for g in valid_gs)
        s_4g = sum((counts[g] / tot_w) * float(np.dot(deltas[g] - d_mean, deltas[g] - d_mean)) for g in valid_gs)
    else:
        s_4g = 0.0

    d_kt_cth = float(deltas["t"][0]) if "t" in deltas else 0.0
    d_kt_ckh = float(deltas["k"][0]) if "k" in deltas else 0.0
    d_sh_cth = float(deltas["t"][2]) if "t" in deltas else 0.0

    metrics = {
        "n_bench": n_ev,
        "n_cth": counts.get("t", 0),
        "n_ckh": counts.get("k", 0),
        "delta_kt_cth": d_kt_cth,
        "delta_kt_ckh": d_kt_ckh,
        "delta_kt_diff": d_kt_ckh - d_kt_cth,
        "delta_sh_cth": d_sh_cth,
        "s_4g": s_4g,
    }
    return metrics, deltas, counts


def run_part2_cell(
    corpus_pages: list[dict],
    window: str,
    seed: int,
    n_draws: int = N_DRAWS,
) -> tuple[dict, list[list[str]], dict[str, np.ndarray], dict[str, int]]:
    bench_ev, bare_ev = extract_gallows_events(corpus_pages, window)
    n_b = len(bench_ev)
    if n_b == 0:
        return {"n_bench": 0}, [], {}, {}

    bef_b = np.array([e["bef"] for e in bench_ev], dtype=np.float64)
    aft_b = np.array([e["aft"] for e in bench_ev], dtype=np.float64)
    g_b = [e["g"] for e in bench_ev]

    obs, deltas, counts = compute_bench_metrics_from_arrays(bef_b, aft_b, g_b)

    # 1. Build LABEL_SHUF strata: (page_idx, ec, pq), fallback to (page_idx, ey) if < 2
    s_exact = defaultdict(list)
    for i, e in enumerate(bench_ev):
        s_exact[(e["page_idx"], e["ec"], e["pq"])].append(i)
    label_groups = []
    fb_pool = defaultdict(list)
    n_ls_exact = 0
    for key, idxs in s_exact.items():
        if len(idxs) >= 2:
            label_groups.append(idxs)
            n_ls_exact += len(idxs)
        else:
            for i in idxs:
                fb_pool[(bench_ev[i]["page_idx"], bench_ev[i]["ey"])].append(i)
    n_ls_fb_ey = 0
    fb_pg = defaultdict(list)
    for key, idxs in fb_pool.items():
        if len(idxs) >= 2:
            label_groups.append(idxs)
            n_ls_fb_ey += len(idxs)
        else:
            for i in idxs:
                fb_pg[bench_ev[i]["page_idx"]].append(i)
    for idxs in fb_pg.values():
        if len(idxs) >= 2:
            label_groups.append(idxs)

    # 2. Build BARE_MATCHED lookup pools with exact fallback hierarchy
    bare_bef = np.array([e["bef"] for e in bare_ev], dtype=np.float64) if bare_ev else np.zeros((0, V_DIM))
    bare_aft = np.array([e["aft"] for e in bare_ev], dtype=np.float64) if bare_ev else np.zeros((0, V_DIM))
    p_lvl1 = defaultdict(list)  # (g, page_idx, ec, pq)
    p_lvl2 = defaultdict(list)  # (g, page_idx, ey, pq)
    p_lvl3 = defaultdict(list)  # (g, page_idx, ey)
    p_lvl4 = defaultdict(list)  # (g, page_idx)
    p_lvl5 = defaultdict(list)  # (g, ec, pq)
    p_lvl6 = defaultdict(list)  # (g, ey)
    p_lvl7 = defaultdict(list)  # (g,)
    for i, e in enumerate(bare_ev):
        g = e["g"]
        p_lvl1[(g, e["page_idx"], e["ec"], e["pq"])].append(i)
        p_lvl2[(g, e["page_idx"], e["ey"], e["pq"])].append(i)
        p_lvl3[(g, e["page_idx"], e["ey"])].append(i)
        p_lvl4[(g, e["page_idx"])].append(i)
        p_lvl5[(g, e["ec"], e["pq"])].append(i)
        p_lvl6[(g, e["ey"])].append(i)
        p_lvl7[g].append(i)

    bare_pools = []
    bm_levels = Counter()
    for e in bench_ev:
        g = e["g"]
        for lvl, pool in (
            (1, p_lvl1.get((g, e["page_idx"], e["ec"], e["pq"]))),
            (2, p_lvl2.get((g, e["page_idx"], e["ey"], e["pq"]))),
            (3, p_lvl3.get((g, e["page_idx"], e["ey"]))),
            (4, p_lvl4.get((g, e["page_idx"]))),
            (5, p_lvl5.get((g, e["ec"], e["pq"]))),
            (6, p_lvl6.get((g, e["ey"]))),
            (7, p_lvl7.get(g)),
        ):
            if pool:
                bare_pools.append(pool)
                bm_levels[lvl] += 1
                break
        else:
            bare_pools.append([])
            bm_levels[0] += 1

    # 3. Group events by paragraph for TIME_REV
    para_to_evs = defaultdict(list)
    for i, e in enumerate(bench_ev):
        para_to_evs[e["para_uid"]].append(i)
    para_groups = list(para_to_evs.values())

    rng = random.Random(seed)
    nulls = {
        nm: {k: [] for k in ("delta_kt_cth", "delta_kt_diff", "delta_sh_cth", "s_4g")}
        for nm in ("LS", "BM", "TR")
    }
    ls_label_sets = []

    for _ in range(n_draws):
        # LABEL_SHUF
        shuf_g = list(g_b)
        for idxs in label_groups:
            vals = [g_b[i] for i in idxs]
            rng.shuffle(vals)
            for i, val in zip(idxs, vals):
                shuf_g[i] = val
        ls_label_sets.append(shuf_g)
        m_ls, _, _ = compute_bench_metrics_from_arrays(bef_b, aft_b, shuf_g)
        for k in nulls["LS"]:
            nulls["LS"][k].append(m_ls[k])

        # BARE_MATCHED
        bm_bef = np.zeros_like(bef_b)
        bm_aft = np.zeros_like(aft_b)
        bm_g = []
        for i, pool in enumerate(bare_pools):
            if pool:
                j = pool[rng.randrange(len(pool))]
                bm_bef[i] = bare_bef[j]
                bm_aft[i] = bare_aft[j]
                bm_g.append(g_b[i])
            else:
                bm_g.append("")
        m_bm, _, _ = compute_bench_metrics_from_arrays(bm_bef, bm_aft, bm_g)
        for k in nulls["BM"]:
            nulls["BM"][k].append(m_bm[k])

        # TIME_REV (independent per-paragraph forward/backward orientation flip)
        tr_bef = bef_b.copy()
        tr_aft = aft_b.copy()
        for idxs in para_groups:
            if rng.random() < 0.5:
                tr_bef[idxs] = aft_b[idxs]
                tr_aft[idxs] = bef_b[idxs]
        m_tr, _, _ = compute_bench_metrics_from_arrays(tr_bef, tr_aft, g_b)
        for k in nulls["TR"]:
            nulls["TR"][k].append(m_tr[k])

    out = dict(obs)
    out["ls_exact_frac"] = n_ls_exact / n_b
    out["bm_same_page_frac"] = (bm_levels[1] + bm_levels[2] + bm_levels[3] + bm_levels[4]) / n_b
    out["bm_lvl1_frac"] = bm_levels[1] / n_b
    out["bench_events"] = bench_ev
    out["bef_b"] = bef_b
    out["aft_b"] = aft_b

    # Directional wins:
    # delta_kt_cth & delta_sh_cth: lower (more negative) wins -> obs < x
    # delta_kt_diff & s_4g: higher wins -> obs > x
    for nm in ("LS", "BM", "TR"):
        for k, is_neg in (
            ("delta_kt_cth", True),
            ("delta_kt_diff", False),
            ("delta_sh_cth", True),
            ("s_4g", False),
        ):
            vals = nulls[nm][k]
            out[f"{nm}_{k}_mean"] = float(np.mean(vals))
            if is_neg:
                out[f"{nm}_wins_{k}"] = int(sum(obs[k] < x for x in vals))
            else:
                out[f"{nm}_wins_{k}"] = int(sum(obs[k] > x for x in vals))

    return out, ls_label_sets, deltas, counts


# ---------------------------------------------------------------------------
# Part 3: Paragraph-Opener <-> Bench-Switch Alignment (PARA_BENCH_ALIGN)
# ---------------------------------------------------------------------------

def cosine_align(p_mat: dict[str, np.ndarray], b_mat: dict[str, np.ndarray], shared_gs: list[str]) -> float:
    if len(shared_gs) < 2:
        return 0.0
    pm = np.array([p_mat[g] for g in shared_gs], dtype=np.float64)
    bm = np.array([b_mat[g] for g in shared_gs], dtype=np.float64)
    pm = pm - pm.mean(axis=0, keepdims=True)
    bm = bm - bm.mean(axis=0, keepdims=True)
    np_ = float(np.linalg.norm(pm))
    nb_ = float(np.linalg.norm(bm))
    if np_ < 1e-12 or nb_ < 1e-12:
        return 0.0
    return float(np.sum(pm * bm) / (np_ * nb_))


def run_part3_align(
    p1_res: dict,
    p1_shufs: list[list[str]],
    p_mat: dict[str, np.ndarray],
    p_cnts: dict[str, int],
    p2_res: dict,
    p2_shufs: list[list[str]],
    b_mat: dict[str, np.ndarray],
    b_cnts: dict[str, int],
) -> dict:
    shared_gs = [g for g in GALLOWS4 if p_cnts.get(g, 0) >= 5 and b_cnts.get(g, 0) >= 5 and g in p_mat and g in b_mat]
    if len(shared_gs) < 2:
        return {"shared_gs": "", "cos_align": 0.0, "wins_para_shuf": 0, "wins_bench_shuf": 0}

    obs = cosine_align(p_mat, b_mat, shared_gs)
    # Null A: shuffle P via p1_shufs, hold B fixed
    null_p = []
    for shuf in p1_shufs:
        _, _, pm_s, _ = compute_para_metrics(p1_res["records"], shuf, ch_sd=p1_res["ch_sd"])
        if all(g in pm_s for g in shared_gs):
            null_p.append(cosine_align(pm_s, b_mat, shared_gs))
        else:
            null_p.append(0.0)
    # Null B: shuffle B via p2_shufs, hold P fixed
    null_b = []
    for shuf in p2_shufs:
        _, bm_s, _ = compute_bench_metrics_from_arrays(p2_res["bef_b"], p2_res["aft_b"], shuf)
        if all(g in bm_s for g in shared_gs):
            null_b.append(cosine_align(p_mat, bm_s, shared_gs))
        else:
            null_b.append(0.0)

    return {
        "shared_gs": "".join(shared_gs),
        "cos_align": obs,
        "para_shuf_mean": float(np.mean(null_p)),
        "wins_para_shuf": int(sum(obs > x for x in null_p)),
        "bench_shuf_mean": float(np.mean(null_b)),
        "wins_bench_shuf": int(sum(obs > x for x in null_b)),
    }


# ---------------------------------------------------------------------------
# Detailed lag profiles (-4..+4 and prev/next line) for TSV and SVG
# ---------------------------------------------------------------------------

def compute_lag_profiles(corpus_pages: list[dict]) -> list[dict]:
    """
    Compute exact lag -4..+4 and prev/next line k/(k+t) and sh profiles on interior
    lines (li >= 1) for BENCH cXh vs BARE X (X in k, t, p, f).
    """
    rows = []
    for kind in ("BENCH", "BARE"):
        for g in GALLOWS4:
            lags = {d: np.zeros(V_DIM, dtype=np.float64) for d in (-4, -3, -2, -1, 1, 2, 3, 4)}
            prv_ln = np.zeros(V_DIM, dtype=np.float64)
            nxt_ln = np.zeros(V_DIM, dtype=np.float64)
            n_occ = 0
            for pg in corpus_pages:
                for pa in pg["paragraphs"]:
                    if len(pa) < 2:
                        continue
                    flat_w = []
                    flat_v = []
                    flat_m = []
                    lvecs = []
                    for li, ln in enumerate(pa):
                        lv = np.zeros(V_DIM, dtype=np.float64)
                        for wi, (w, _) in enumerate(ln):
                            wv = word_vec(w)
                            lv += wv
                            flat_w.append(w)
                            flat_v.append(wv)
                            flat_m.append((li, wi, len(ln)))
                        lvecs.append(lv)
                    nf = len(flat_w)
                    nl = len(pa)
                    for idx, (li, wi, lsz) in enumerate(flat_m):
                        if li < 1:
                            continue
                        w = flat_w[idx]
                        hit = (bench_gallows(w) == g) if kind == "BENCH" else (bare_gallows(w) == g)
                        if not hit:
                            continue
                        n_occ += 1
                        if 1 <= wi <= lsz - 2:
                            for d in lags:
                                j = idx + d
                                if 0 <= j < nf:
                                    lags[d] += flat_v[j]
                        if 1 <= li <= nl - 2:
                            prv_ln += lvecs[li - 1]
                            nxt_ln += lvecs[li + 1]
            rec = {"kind": kind, "gallows": g, "n_occ": n_occ}
            for d in (-4, -3, -2, -1, 1, 2, 3, 4):
                c6 = counts_to_6ch(lags[d])
                tag = f"m{-d}" if d < 0 else f"p{d}"
                rec[f"kt_{tag}"] = float(c6[0]) if not np.isnan(c6[0]) else 0.0
                rec[f"sh_{tag}"] = float(c6[2])
                rec[f"n_{tag}"] = int(lags[d][V_N])
            cp, cn = counts_to_6ch(prv_ln), counts_to_6ch(nxt_ln)
            rec["kt_prev_ln"] = float(cp[0]) if not np.isnan(cp[0]) else 0.0
            rec["kt_next_ln"] = float(cn[0]) if not np.isnan(cn[0]) else 0.0
            rec["sh_prev_ln"] = float(cp[2])
            rec["sh_next_ln"] = float(cn[2])
            rows.append(rec)
    return rows


# ---------------------------------------------------------------------------
# Startup sanity checks (100% pass required before main run)
# ---------------------------------------------------------------------------

def run_sanity_checks(zl_b_full: list[dict]) -> None:
    print("=== STARTUP SANITY CHECKS ===")

    # 1. Paragraph-line separation & I255 anchor check (p/f rate line 0 vs lines 2..N)
    l0_pf, l0_n = 0, 0
    body_pf, body_n = 0, 0
    for pg in zl_b_full:
        for pa in pg["paragraphs"]:
            if len(pa) < 2:
                continue
            for w, _ in pa[0][1:]:
                l0_n += 1
                l0_pf += ("p" in w or "f" in w)
            for ln in pa[1:]:
                for w, _ in ln:
                    body_n += 1
                    body_pf += ("p" in w or "f" in w)
    r0 = 1000.0 * l0_pf / max(1, l0_n)
    rb = 1000.0 * body_pf / max(1, body_n)
    ratio = r0 / max(1e-9, rb)
    print(f"  [Check 1] I255 anchor (ZL_B): line-0 non-first p/f={r0:.2f}‰ vs lines 2..N={rb:.2f}‰ (ratio={ratio:.2f}x)")
    assert ratio > 5.0, f"I255 anchor ratio too low: {ratio}"

    # Verify zero line-0 words enter Part 1 or Part 2 targets
    recs, _ = extract_para_records(zl_b_full, "GALLOWS4")
    assert len(recs) > 100, f"Too few GALLOWS4 paragraphs: {len(recs)}"
    b_ev, br_ev = extract_gallows_events(zl_b_full, "W_3W")
    assert len(b_ev) > 200 and len(br_ev) > 2000, f"Unexpected event counts: {len(b_ev)}, {len(br_ev)}"

    # 2. Stratum & null invariance check
    by_page = defaultdict(list)
    for i, r in enumerate(recs):
        by_page[r["page_idx"]].append(i)
    real_lbls = [r["opener"] for r in recs]
    rng = random.Random(SEED)
    shuf = list(real_lbls)
    for idxs in by_page.values():
        vals = [real_lbls[i] for i in idxs]
        rng.shuffle(vals)
        for i, val in zip(idxs, vals):
            shuf[i] = val
    for pg_idx, idxs in by_page.items():
        assert Counter(real_lbls[i] for i in idxs) == Counter(shuf[i] for i in idxs)
    print(f"  [Check 2] WITHIN_PAGE_PARA_SHUF invariance verified across {len(by_page)} pages.")

    # 3. Metric exactness vs independent naive scalar loop on 50 random label shuffles
    bef_b = np.array([e["bef"] for e in b_ev], dtype=np.float64)
    aft_b = np.array([e["aft"] for e in b_ev], dtype=np.float64)
    g_b = [e["g"] for e in b_ev]
    max_diff = 0.0
    for _ in range(50):
        sg = list(g_b)
        rng.shuffle(sg)
        m_fast, _, _ = compute_bench_metrics_from_arrays(bef_b, aft_b, sg)
        # Independent naive scalar loop for delta_kt_cth & delta_sh_cth
        bk = bt = ak = at = bn = an = bsh = ash = 0.0
        for ev, g in zip(b_ev, sg):
            if g == "t":
                bk += ev["bef"][V_K]; bt += ev["bef"][V_T]
                ak += ev["aft"][V_K]; at += ev["aft"][V_T]
                bn += ev["bef"][V_N]; an += ev["aft"][V_N]
                bsh += ev["bef"][V_SH]; ash += ev["aft"][V_SH]
        naive_kt = (ak / (ak + at)) - (bk / (bk + bt))
        naive_sh = (ash / an) - (bsh / bn)
        max_diff = max(max_diff, abs(m_fast["delta_kt_cth"] - naive_kt), abs(m_fast["delta_sh_cth"] - naive_sh))
    print(f"  [Check 3] Metric exactness vs naive scalar loop (50 draws): max_diff={max_diff:.3e}")
    assert max_diff < 1e-12, f"Metric mismatch: {max_diff}"
    print("  ALL 3 STARTUP SANITY CHECKS PASSED 100%.\n")


# ---------------------------------------------------------------------------
# Static human-readable SVG diagram
# ---------------------------------------------------------------------------

def write_svg_diagram(
    lag_odd_zl: list[dict],
    lag_even_zl: list[dict],
    lag_even_it: list[dict],
    p1_b_full_pmat: dict[str, np.ndarray],
    p2_summary: dict,
    out_path: pathlib.Path,
) -> None:
    """
    Generate a clean 3-panel static SVG showing:
      Panel A: ODD (exploratory) vs EVEN (blind holdout) k/(k+t) lag profiles around cth/ckh vs bare t/k
      Panel B: Within-page paragraph body (lines 2..N) 6-channel residuals by opener {p, f, t, k}
      Panel C: Physical f57v Ring-2 gallows positions {p, f, t, k} from box.sources.wheel.glyphs(2)
    """
    W, H = 1200, 480
    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
        '<style>',
        '  text { font-family: "DejaVu Sans", Arial, sans-serif; fill: #222; }',
        '  .title { font-size: 16px; font-weight: bold; }',
        '  .sub { font-size: 11px; fill: #555; }',
        '  .panel { font-size: 13px; font-weight: bold; }',
        '  .lbl { font-size: 10px; fill: #444; }',
        '  .grid { stroke: #e3e6ea; stroke-width: 1; }',
        '  .axis { stroke: #666; stroke-width: 1.2; }',
        '</style>',
        f'<rect x="0" y="0" width="{W}" height="{H}" fill="#fcfcfd"/>',
        '<text x="20" y="28" class="title">I642: Paragraph Openers (lines 2..N) &amp; Mid-Text Benched Gallows (cXh) on Currier B</text>',
        '<text x="20" y="45" class="sub">Exploratory ODD folios (ZL) vs untouched EVEN holdout (ZL &amp; IT); physical Ring-2 gallows {p, f, t, k} on f57v</text>',
    ]

    # --- Panel A: Lag profile k/(k+t) around cth vs bare t (ODD vs EVEN) ---
    ax, ay, aw, ah = 55, 85, 360, 290
    lines.append(f'<rect x="{ax}" y="{ay}" width="{aw}" height="{ah}" fill="#ffffff" stroke="#ccc"/>')
    lines.append(f'<text x="{ax}" y="{ay - 12}" class="panel">A. k/(k+t) Around cth vs Bare t (ODD vs EVEN B)</text>')

    xs_lags = [-4, -3, -2, -1, 1, 2, 3, 4]
    x_pos = {d: ax + 24 + (i * (aw - 48) / (len(xs_lags) - 1)) for i, d in enumerate(xs_lags)}
    ymin, ymax = 0.35, 0.85

    def y_map(val: float) -> float:
        return ay + ah - (max(ymin, min(ymax, val)) - ymin) / (ymax - ymin) * ah

    for tick in (0.4, 0.5, 0.6, 0.7, 0.8):
        yy = y_map(tick)
        lines.append(f'<line x1="{ax}" y1="{yy:.1f}" x2="{ax + aw}" y2="{yy:.1f}" class="grid"/>')
        lines.append(f'<text x="{ax - 8}" y="{yy + 3:.1f}" text-anchor="end" class="lbl">{tick:.1f}</text>')
    x_mid = 0.5 * (x_pos[-1] + x_pos[1])
    lines.append(f'<line x1="{x_mid:.1f}" y1="{ay}" x2="{x_mid:.1f}" y2="{ay + ah}" stroke="#888" stroke-dasharray="4,3"/>')
    lines.append(f'<text x="{x_mid:.1f}" y="{ay + 14}" text-anchor="middle" class="lbl">cXh / X</text>')
    for d in xs_lags:
        lines.append(f'<text x="{x_pos[d]:.1f}" y="{ay + ah + 15}" text-anchor="middle" class="lbl">{d:+d}</text>')

    def get_row(rows, kind, g):
        return [r for r in rows if r["kind"] == kind and r["gallows"] == g][0]

    series = [
        ("ODD ZL cth (expl.)", get_row(lag_odd_zl, "BENCH", "t"), "#d9534f", "2.4", "none"),
        ("EVEN ZL cth (blind)", get_row(lag_even_zl, "BENCH", "t"), "#0275d8", "2.6", "none"),
        ("EVEN IT cth (blind)", get_row(lag_even_it, "BENCH", "t"), "#5bc0de", "1.8", "5,3"),
        ("EVEN ZL bare t", get_row(lag_even_zl, "BARE", "t"), "#777777", "1.6", "3,3"),
    ]
    for idx_s, (name, row, col, sw, dash) in enumerate(series):
        pts = []
        for d in xs_lags:
            tag = f"m{-d}" if d < 0 else f"p{d}"
            pts.append(f"{x_pos[d]:.1f},{y_map(row[f'kt_{tag}']):.1f}")
        da = f' stroke-dasharray="{dash}"' if dash != "none" else ""
        lines.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{col}" stroke-width="{sw}"{da}/>')
        for d in xs_lags:
            tag = f"m{-d}" if d < 0 else f"p{d}"
            lines.append(f'<circle cx="{x_pos[d]:.1f}" cy="{y_map(row[f"kt_{tag}"]):.1f}" r="3" fill="{col}"/>')
        ly = ay + ah + 36 + idx_s * 16
        lines.append(f'<line x1="{ax}" y1="{ly - 4}" x2="{ax + 22}" y2="{ly - 4}" stroke="{col}" stroke-width="{sw}"{da}/>')
        lines.append(f'<text x="{ax + 28}" y="{ly}" class="lbl">{name}</text>')

    # --- Panel B: Paragraph body (lines 2..N) within-page residuals by opener {p, f, t, k} ---
    bx, by, bw, bh = 465, 85, 340, 290
    lines.append(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" fill="#ffffff" stroke="#ccc"/>')
    lines.append(f'<text x="{bx}" y="{by - 12}" class="panel">B. Paragraph Body (lines 2..N) Residuals (ZL B FULL)</text>')
    y0 = by + bh / 2.0
    lines.append(f'<line x1="{bx}" y1="{y0:.1f}" x2="{bx + bw}" y2="{y0:.1f}" class="axis"/>')
    for tick in (-0.08, -0.04, 0.04, 0.08):
        yy = y0 - (tick / 0.10) * (bh / 2.0)
        lines.append(f'<line x1="{bx}" y1="{yy:.1f}" x2="{bx + bw}" y2="{yy:.1f}" class="grid"/>')
        lines.append(f'<text x="{bx - 6}" y="{yy + 3:.1f}" text-anchor="end" class="lbl">{tick:+.2f}</text>')

    g_cols = {"p": "#2ca02c", "f": "#ff7f0e", "t": "#d62728", "k": "#1f77b4"}
    ch_names = ["k/kt", "qo", "sh", "ch", "dy", "aiin"]
    grp_w = (bw - 24) / len(ch_names)
    bar_w = grp_w / 5.2
    for ci, cname in enumerate(ch_names):
        gx = bx + 12 + ci * grp_w
        lines.append(f'<text x="{gx + grp_w / 2:.1f}" y="{by + bh + 15}" text-anchor="middle" class="lbl">{cname}</text>')
        for gi, g in enumerate(GALLOWS4):
            val = float(p1_b_full_pmat.get(g, np.zeros(6))[ci])
            val_cl = max(-0.095, min(0.095, val))
            h_px = abs(val_cl) / 0.10 * (bh / 2.0)
            yy = y0 - h_px if val_cl >= 0 else y0
            xx = gx + 4 + gi * bar_w
            lines.append(f'<rect x="{xx:.1f}" y="{yy:.1f}" width="{bar_w - 1.5:.1f}" height="{h_px:.1f}" fill="{g_cols[g]}" opacity="0.85"/>')

    for gi, g in enumerate(GALLOWS4):
        lx = bx + gi * 78
        ly = by + bh + 38
        lines.append(f'<rect x="{lx}" y="{ly - 9}" width="12" height="10" fill="{g_cols[g]}"/>')
        lines.append(f'<text x="{lx + 16}" y="{ly}" class="lbl">opener {g}</text>')

    # --- Panel C: Physical f57v Ring-2 gallows positions {p, f, t, k} ---
    cx, cy, r_out = 995, 225, 130
    lines.append(f'<text x="{cx - 145}" y="{ay - 12}" class="panel">C. Physical f57v Ring-2 Gallows</text>')
    lines.append(f'<circle cx="{cx}" cy="{cy}" r="{r_out}" fill="#ffffff" stroke="#bbb" stroke-width="1.5"/>')
    lines.append(f'<circle cx="{cx}" cy="{cy}" r="{r_out - 28}" fill="#f8f9fa" stroke="#ddd" stroke-width="1"/>')
    for g_item in wheel.glyphs(2):
        txt = g_item.text.strip()
        ang_deg = 0.5 * (g_item.start + g_item.end)
        ang_rad = math.radians(ang_deg - 90.0)
        x1 = cx + (r_out - 26) * math.cos(ang_rad)
        y1 = cy + (r_out - 26) * math.sin(ang_rad)
        x2 = cx + r_out * math.cos(ang_rad)
        y2 = cy + r_out * math.sin(ang_rad)
        if txt in g_cols:
            col = g_cols[txt]
            lines.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="3.2"/>')
            xt = cx + (r_out + 14) * math.cos(ang_rad)
            yt = cy + (r_out + 14) * math.sin(ang_rad) + 3
            lines.append(f'<text x="{xt:.1f}" y="{yt:.1f}" text-anchor="middle" font-size="11" font-weight="bold" fill="{col}">{txt}</text>')
        else:
            lines.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#ddd" stroke-width="1"/>')
    lines.append(f'<text x="{cx}" y="{cy - 8}" text-anchor="middle" class="lbl">f57v Ring 2 (68 places)</text>')
    lines.append(f'<text x="{cx}" y="{cy + 8}" text-anchor="middle" class="lbl">4x each: k, t, p, f</text>')
    lines.append(f'<text x="{cx}" y="{cy + 26}" text-anchor="middle" class="lbl">EVEN B cth W_3W:</text>')
    lines.append(
        f'<text x="{cx}" y="{cy + 41}" text-anchor="middle" class="lbl">'
        f'ZL {p2_summary.get("even_zl_kt", 0.0):+.3f} / IT {p2_summary.get("even_it_kt", 0.0):+.3f}</text>'
    )

    lines.append("</svg>")
    out_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


# ---------------------------------------------------------------------------
# Main runner
# ---------------------------------------------------------------------------

def write_tsv(path: pathlib.Path, fieldnames: list[str], rows: list[dict]) -> None:
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames, delimiter="\t", extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow(r)


def main() -> None:
    t0 = time.time()
    print("Loading canonical ZL and IT corpora via box.sources.pages ...")
    corpora = {
        ("ZL", "B", "FULL"): load_corpus_pages("zl", "B", "FULL"),
        ("ZL", "B", "ODD"): load_corpus_pages("zl", "B", "ODD"),
        ("ZL", "B", "EVEN"): load_corpus_pages("zl", "B", "EVEN"),
        ("IT", "B", "FULL"): load_corpus_pages("it", "B", "FULL"),
        ("IT", "B", "ODD"): load_corpus_pages("it", "B", "ODD"),
        ("IT", "B", "EVEN"): load_corpus_pages("it", "B", "EVEN"),
        ("ZL", "A", "FULL"): load_corpus_pages("zl", "A", "FULL"),
        ("IT", "A", "FULL"): load_corpus_pages("it", "A", "FULL"),
    }
    for k, pgs in corpora.items():
        n_pa = sum(len(p["paragraphs"]) for p in pgs)
        print(f"  {k}: {len(pgs)} pages, {n_pa} paragraphs")

    run_sanity_checks(corpora[("ZL", "B", "FULL")])

    # Build exact real-skeleton planted controls
    print("Building calibrated planted controls (PLANT_100 and PLANT_50) ...")
    plant_para = {
        ("PLANT_100", "B", "FULL"): build_planted_para_corpus(corpora[("ZL", "B", "FULL")], 1.0, SEED + 11),
        ("PLANT_50", "B", "FULL"): build_planted_para_corpus(corpora[("ZL", "B", "FULL")], 0.5, SEED + 12),
        ("PLANT_100", "B", "EVEN"): build_planted_para_corpus(corpora[("ZL", "B", "EVEN")], 1.0, SEED + 13),
        ("PLANT_50", "B", "EVEN"): build_planted_para_corpus(corpora[("ZL", "B", "EVEN")], 0.5, SEED + 14),
        ("PLANT_100", "A", "FULL"): build_planted_para_corpus(corpora[("ZL", "A", "FULL")], 1.0, SEED + 15),
        ("PLANT_50", "A", "FULL"): build_planted_para_corpus(corpora[("ZL", "A", "FULL")], 0.5, SEED + 16),
    }
    plant_bench = {
        ("PLANT_100", "B", "FULL"): build_planted_bench_corpus(corpora[("ZL", "B", "FULL")], 1.0, SEED + 21, False),
        ("PLANT_50", "B", "FULL"): build_planted_bench_corpus(corpora[("ZL", "B", "FULL")], 0.5, SEED + 22, False),
        ("PLANT_100", "B", "EVEN"): build_planted_bench_corpus(corpora[("ZL", "B", "EVEN")], 1.0, SEED + 23, False),
        ("PLANT_50", "B", "EVEN"): build_planted_bench_corpus(corpora[("ZL", "B", "EVEN")], 0.5, SEED + 24, False),
        ("PLANT_100", "A", "FULL"): build_planted_bench_corpus(corpora[("ZL", "A", "FULL")], 1.0, SEED + 25, False),
        ("PLANT_50", "A", "FULL"): build_planted_bench_corpus(corpora[("ZL", "A", "FULL")], 0.5, SEED + 26, False),
    }
    plant_align = {
        ("PLANT_ALIGN_100", "B", "FULL"): build_planted_bench_corpus(corpora[("ZL", "B", "FULL")], 1.0, SEED + 31, True),
        ("PLANT_ALIGN_50", "B", "FULL"): build_planted_bench_corpus(corpora[("ZL", "B", "FULL")], 0.5, SEED + 32, True),
        ("PLANT_ALIGN_100", "A", "FULL"): build_planted_bench_corpus(corpora[("ZL", "A", "FULL")], 1.0, SEED + 33, True),
    }

    # --- PART 1: Paragraph Opener -> Body (lines 2..N) ---
    print("\n=== PART 1: PARAGRAPH OPENER -> BODY (lines 2..N, 200x WITHIN_PAGE_PARA_SHUF) ===")
    p1_rows = []
    p1_cache = {}
    p1_targets = [
        ("PLANT_100", "B", "FULL", plant_para[("PLANT_100", "B", "FULL")]),
        ("PLANT_50", "B", "FULL", plant_para[("PLANT_50", "B", "FULL")]),
        ("PLANT_100", "B", "EVEN", plant_para[("PLANT_100", "B", "EVEN")]),
        ("PLANT_50", "B", "EVEN", plant_para[("PLANT_50", "B", "EVEN")]),
        ("PLANT_100", "A", "FULL", plant_para[("PLANT_100", "A", "FULL")]),
        ("PLANT_50", "A", "FULL", plant_para[("PLANT_50", "A", "FULL")]),
        ("ZL", "B", "FULL", corpora[("ZL", "B", "FULL")]),
        ("IT", "B", "FULL", corpora[("IT", "B", "FULL")]),
        ("ZL", "B", "ODD", corpora[("ZL", "B", "ODD")]),
        ("IT", "B", "ODD", corpora[("IT", "B", "ODD")]),
        ("ZL", "B", "EVEN", corpora[("ZL", "B", "EVEN")]),
        ("IT", "B", "EVEN", corpora[("IT", "B", "EVEN")]),
        ("ZL", "A", "FULL", corpora[("ZL", "A", "FULL")]),
        ("IT", "A", "FULL", corpora[("IT", "A", "FULL")]),
    ]
    for mode in ("GALLOWS4", "OPENER6"):
        for idx_t, (src, lang, par, pgs) in enumerate(p1_targets):
            res, shufs, p_mat, cnts = run_part1_cell(pgs, mode, SEED + 100 + idx_t * 7 + (0 if mode == "GALLOWS4" else 500))
            p1_cache[(mode, src, lang, par)] = (res, shufs, p_mat, cnts)
            row = {
                "mode": mode,
                "source": src,
                "language": lang,
                "parity": par,
                "n_paras": res["n_paras"],
                "n_cos_pages": res["n_cos_pages"],
                "s_para_6ch": f'{res["s_para_6ch"]:.5f}',
                "s_para_6ch_null": f'{res["s_para_6ch_null"]:.5f}',
                "wins_s6": res["wins_s6"],
                "delta_cos_vocab": f'{res["delta_cos_vocab"]:+.5f}',
                "delta_cos_null": f'{res["delta_cos_null"]:+.5f}',
                "wins_cos": res["wins_cos"],
                "delta_pf_body": f'{res["delta_pf_body"]:+.5f}',
                "delta_pf_null": f'{res["delta_pf_null"]:+.5f}',
                "wins_pf": res["wins_pf"],
            }
            p1_rows.append(row)
            print(
                f"  {mode:8s} {src:9s} {lang} {par:4s} (n={res['n_paras']:3d}, cos_pg={res['n_cos_pages']:2d}): "
                f"S6={res['s_para_6ch']:.4f} [{res['wins_s6']:3d}/200] | "
                f"cos={res['delta_cos_vocab']:+.4f} [{res['wins_cos']:3d}/200] | "
                f"pf={res['delta_pf_body']:+.4f} [{res['wins_pf']:3d}/200]"
            )

    write_tsv(
        OUT_DIR / "para_body_results.tsv",
        [
            "mode", "source", "language", "parity", "n_paras", "n_cos_pages",
            "s_para_6ch", "s_para_6ch_null", "wins_s6",
            "delta_cos_vocab", "delta_cos_null", "wins_cos",
            "delta_pf_body", "delta_pf_null", "wins_pf",
        ],
        p1_rows,
    )

    # --- PART 2: Mid-Text Benched Gallows (cXh) -> Causal Downstream Switch ---
    print("\n=== PART 2: MID-TEXT BENCH GALLOWS cXh -> AFTER - BEFORE (200x LS / BM / TR) ===")
    p2_rows = []
    p2_cache = {}
    p2_targets = [
        ("PLANT_100", "B", "EVEN", plant_bench[("PLANT_100", "B", "EVEN")]),
        ("PLANT_50", "B", "EVEN", plant_bench[("PLANT_50", "B", "EVEN")]),
        ("PLANT_100", "B", "FULL", plant_bench[("PLANT_100", "B", "FULL")]),
        ("PLANT_50", "B", "FULL", plant_bench[("PLANT_50", "B", "FULL")]),
        ("PLANT_100", "A", "FULL", plant_bench[("PLANT_100", "A", "FULL")]),
        ("PLANT_50", "A", "FULL", plant_bench[("PLANT_50", "A", "FULL")]),
        ("ZL", "B", "EVEN", corpora[("ZL", "B", "EVEN")]),
        ("IT", "B", "EVEN", corpora[("IT", "B", "EVEN")]),
        ("ZL", "B", "ODD", corpora[("ZL", "B", "ODD")]),
        ("IT", "B", "ODD", corpora[("IT", "B", "ODD")]),
        ("ZL", "B", "FULL", corpora[("ZL", "B", "FULL")]),
        ("IT", "B", "FULL", corpora[("IT", "B", "FULL")]),
        ("ZL", "A", "FULL", corpora[("ZL", "A", "FULL")]),
        ("IT", "A", "FULL", corpora[("IT", "A", "FULL")]),
    ]
    for wi_idx, win in enumerate(("W_3W", "W_LAG2", "W_LINE")):
        print(f"--- Window {win} ---")
        for ti, (src, lang, par, pgs) in enumerate(p2_targets):
            res, shufs, deltas, cnts = run_part2_cell(pgs, win, SEED + 2000 + wi_idx * 300 + ti * 11)
            p2_cache[(win, src, lang, par)] = (res, shufs, deltas, cnts)
            row = {
                "window": win,
                "source": src,
                "language": lang,
                "parity": par,
                "n_bench": res.get("n_bench", 0),
                "n_cth": res.get("n_cth", 0),
                "n_ckh": res.get("n_ckh", 0),
                "ls_exact_frac": f'{res.get("ls_exact_frac", 0.0):.3f}',
                "bm_same_page_frac": f'{res.get("bm_same_page_frac", 0.0):.3f}',
                "delta_kt_cth": f'{res.get("delta_kt_cth", 0.0):+.4f}',
                "LS_w_kt_cth": res.get("LS_wins_delta_kt_cth", 0),
                "BM_w_kt_cth": res.get("BM_wins_delta_kt_cth", 0),
                "TR_w_kt_cth": res.get("TR_wins_delta_kt_cth", 0),
                "delta_kt_diff": f'{res.get("delta_kt_diff", 0.0):+.4f}',
                "LS_w_kt_diff": res.get("LS_wins_delta_kt_diff", 0),
                "BM_w_kt_diff": res.get("BM_wins_delta_kt_diff", 0),
                "TR_w_kt_diff": res.get("TR_wins_delta_kt_diff", 0),
                "delta_sh_cth": f'{res.get("delta_sh_cth", 0.0):+.4f}',
                "LS_w_sh_cth": res.get("LS_wins_delta_sh_cth", 0),
                "BM_w_sh_cth": res.get("BM_wins_delta_sh_cth", 0),
                "TR_w_sh_cth": res.get("TR_wins_delta_sh_cth", 0),
                "s_4g": f'{res.get("s_4g", 0.0):.5f}',
                "LS_w_s4g": res.get("LS_wins_s_4g", 0),
                "BM_w_s4g": res.get("BM_wins_s_4g", 0),
                "TR_w_s4g": res.get("TR_wins_s_4g", 0),
            }
            p2_rows.append(row)
            print(
                f"  {src:9s} {lang} {par:4s} (nb={res['n_bench']:3d},t={res['n_cth']:3d},k={res['n_ckh']:3d}): "
                f"kt_cth={res['delta_kt_cth']:+.3f} ({res['LS_wins_delta_kt_cth']:3d}/{res['BM_wins_delta_kt_cth']:3d}/{res['TR_wins_delta_kt_cth']:3d}) | "
                f"kt_dif={res['delta_kt_diff']:+.3f} ({res['LS_wins_delta_kt_diff']:3d}/{res['BM_wins_delta_kt_diff']:3d}/{res['TR_wins_delta_kt_diff']:3d}) | "
                f"sh_cth={res['delta_sh_cth']:+.3f} ({res['LS_wins_delta_sh_cth']:3d}/{res['BM_wins_delta_sh_cth']:3d}/{res['TR_wins_delta_sh_cth']:3d}) | "
                f"S4G={res['s_4g']:.4f} ({res['LS_wins_s_4g']:3d}/{res['BM_wins_s_4g']:3d}/{res['TR_wins_s_4g']:3d})"
            )

    write_tsv(
        OUT_DIR / "bench_switch_results.tsv",
        [
            "window", "source", "language", "parity", "n_bench", "n_cth", "n_ckh",
            "ls_exact_frac", "bm_same_page_frac",
            "delta_kt_cth", "LS_w_kt_cth", "BM_w_kt_cth", "TR_w_kt_cth",
            "delta_kt_diff", "LS_w_kt_diff", "BM_w_kt_diff", "TR_w_kt_diff",
            "delta_sh_cth", "LS_w_sh_cth", "BM_w_sh_cth", "TR_w_sh_cth",
            "s_4g", "LS_w_s4g", "BM_w_s4g", "TR_w_s4g",
        ],
        p2_rows,
    )

    # --- PART 3: Paragraph <-> Bench Alignment (PARA_BENCH_ALIGN) ---
    print("\n=== PART 3: PARAGRAPH OPENER <-> BENCH SWITCH ALIGNMENT (cos_align) ===")
    p3_rows = []
    # Run Part 1 + Part 2 on plant_align corpora too
    align_targets = [
        ("PLANT_ALIGN_100", "B", "FULL", plant_align[("PLANT_ALIGN_100", "B", "FULL")]),
        ("PLANT_ALIGN_50", "B", "FULL", plant_align[("PLANT_ALIGN_50", "B", "FULL")]),
        ("PLANT_ALIGN_100", "A", "FULL", plant_align[("PLANT_ALIGN_100", "A", "FULL")]),
    ]
    align_p1 = {}
    align_p2 = {}
    for ai, (src, lang, par, pgs) in enumerate(align_targets):
        align_p1[(src, lang, par)] = run_part1_cell(pgs, "GALLOWS4", SEED + 4000 + ai * 13)
        for wi_idx, win in enumerate(("W_3W", "W_LINE")):
            align_p2[(win, src, lang, par)] = run_part2_cell(pgs, win, SEED + 4500 + ai * 17 + wi_idx * 5)

    p3_list = [
        ("PLANT_ALIGN_100", "B", "FULL"),
        ("PLANT_ALIGN_50", "B", "FULL"),
        ("PLANT_ALIGN_100", "A", "FULL"),
        ("ZL", "B", "FULL"),
        ("IT", "B", "FULL"),
        ("ZL", "B", "EVEN"),
        ("IT", "B", "EVEN"),
        ("ZL", "A", "FULL"),
        ("IT", "A", "FULL"),
    ]
    for win in ("W_3W", "W_LINE"):
        for src, lang, par in p3_list:
            if src.startswith("PLANT_ALIGN"):
                p1_res, p1_sh, p_mat, p_cnts = align_p1[(src, lang, par)]
                p2_res, p2_sh, b_mat, b_cnts = align_p2[(win, src, lang, par)]
            else:
                p1_res, p1_sh, p_mat, p_cnts = p1_cache[("GALLOWS4", src, lang, par)]
                p2_res, p2_sh, b_mat, b_cnts = p2_cache[(win, src, lang, par)]
            al = run_part3_align(p1_res, p1_sh, p_mat, p_cnts, p2_res, p2_sh, b_mat, b_cnts)
            row = {
                "window": win,
                "source": src,
                "language": lang,
                "parity": par,
                "shared_gs": al["shared_gs"],
                "cos_align": f'{al["cos_align"]:+.4f}',
                "para_shuf_mean": f'{al.get("para_shuf_mean", 0.0):+.4f}',
                "wins_para_shuf": al["wins_para_shuf"],
                "bench_shuf_mean": f'{al.get("bench_shuf_mean", 0.0):+.4f}',
                "wins_bench_shuf": al["wins_bench_shuf"],
            }
            p3_rows.append(row)
            print(
                f"  {win:6s} {src:15s} {lang} {par:4s} (gs={al['shared_gs']:4s}): "
                f"cos={al['cos_align']:+.4f} | w_P={al['wins_para_shuf']:3d}/200 | w_B={al['wins_bench_shuf']:3d}/200"
            )

    write_tsv(
        OUT_DIR / "para_bench_align_results.tsv",
        ["window", "source", "language", "parity", "shared_gs", "cos_align", "para_shuf_mean", "wins_para_shuf", "bench_shuf_mean", "wins_bench_shuf"],
        p3_rows,
    )

    # --- Lag profiles TSV & SVG ---
    print("\nComputing detailed lag profiles & generating SVG diagram ...")
    lag_all_rows = []
    lag_store = {}
    for src, lang, par in (
        ("ZL", "B", "ODD"), ("IT", "B", "ODD"),
        ("ZL", "B", "EVEN"), ("IT", "B", "EVEN"),
        ("ZL", "B", "FULL"), ("IT", "B", "FULL"),
        ("ZL", "A", "FULL"), ("IT", "A", "FULL"),
    ):
        lrows = compute_lag_profiles(corpora[(src, lang, par)])
        lag_store[(src, lang, par)] = lrows
        for lr in lrows:
            out_lr = {"source": src, "language": lang, "parity": par}
            out_lr.update(lr)
            lag_all_rows.append(out_lr)

    lag_fields = ["source", "language", "parity", "kind", "gallows", "n_occ"]
    for d in (-4, -3, -2, -1, 1, 2, 3, 4):
        tag = f"m{-d}" if d < 0 else f"p{d}"
        lag_fields.extend([f"kt_{tag}", f"sh_{tag}", f"n_{tag}"])
    lag_fields.extend(["kt_prev_ln", "kt_next_ln", "sh_prev_ln", "sh_next_ln"])
    write_tsv(OUT_DIR / "bench_lag_profiles.tsv", lag_fields, lag_all_rows)

    p2_summary = {
        "even_zl_kt": p2_cache[("W_3W", "ZL", "B", "EVEN")][0]["delta_kt_cth"],
        "even_it_kt": p2_cache[("W_3W", "IT", "B", "EVEN")][0]["delta_kt_cth"],
    }
    write_svg_diagram(
        lag_store[("ZL", "B", "ODD")],
        lag_store[("ZL", "B", "EVEN")],
        lag_store[("IT", "B", "EVEN")],
        p1_cache[("GALLOWS4", "ZL", "B", "FULL")][2],
        p2_summary,
        OUT_DIR / "paragraph_bench_profiles.svg",
    )

    print(f"\nDone in {time.time() - t0:.1f}s. Artifacts written to {OUT_DIR}")


if __name__ == "__main__":
    main()
