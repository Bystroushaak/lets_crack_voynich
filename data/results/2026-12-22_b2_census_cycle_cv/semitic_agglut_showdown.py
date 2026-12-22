#!/usr/bin/env python3
"""Part B Final Targeted Showdown: Hebrew, Turkish, Arabic & Persian vs. Voynich B & A.

Tests the 4 decisive dimensions opened by Track 1's raw-word discovery:
  1. Cross-line wrap MI (last -> w0 vs last -> w0_stripped vs last -> w1_skip_pos0,
     500 within-folio line perms) + planted-edge-marker control on Hebrew (20% fake d/s/y
     prefix attached to pos0!) proving the unmasking test works as intended.
  2. Non-exact edit=1 echo taxonomy (lag 1 & lag 2 vs within-folio shuffle):
     prefix_indel vs ending_indel vs ending_sub vs interior/minim/swap.
  3. L1..L6 same-state autocorrelation (common proclitic/prefix class, ending class,
     word-length class) — testing whether Hebrew/Turkish/Arabic reproduce Voynich B's
     L2 > L1 peak and smooth decay, OR decay strictly monotonically.
  4. Reversible digraph/trigram left-context asymmetry check (fair script-agnostic
     check vs I576's 4.4% -> 94.0% gradient on ZL3b-n / IT2a-n).

License: MIT (clean-room, Python stdlib + NumPy only, Unicode-safe NFKC tokenizer).
Usage: python3 semitic_agglut_showdown.py --data-dir ../.. --out semitic_agglut_results.json
"""
from __future__ import annotations

import argparse
import hashlib
import json
import random
import re
import sys
import time
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

WORD_UNI_RE = re.compile(r"[^\W\d_]+", re.UNICODE)
HEADER_RE = re.compile(r"^<(f[^.>]+)>\s+<!\s*(.*?)>\s*$")
LOCUS_RE = re.compile(r"^<(f[^.>]+)\.(\d+),([^>]+)>\s+(.*)$")
META_KV_RE = re.compile(r"\$([A-Z])=([A-Za-z0-9]+)")
COMMENT_RE = re.compile(r"<!([^>]*)>")
ALT_RE = re.compile(r"\[([^:\]]+):[^\]]*\]")
CURLY_RE = re.compile(r"\{([^}]*)\}")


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


def load_voynich_meta(path: Path, lang_filter: str) -> list[dict]:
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
            page, lno, tag, body = lm.group(1), int(lm.group(2)), lm.group(3), lm.group(4)
            if "P" not in tag or pages_meta.get(page, {}).get("L") != lang_filter:
                continue
            is_pt, is_pe = "<%>" in body, "<$>" in body
            stripped = COMMENT_RE.sub("", body).replace("<%>", "").replace("<$>", "").replace("<~>", "")
            words: list[str] = []
            for seg in stripped.split("<->"):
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
            pages_map[page].append({"line_no": lno, "words": words, "is_pt": is_pt, "is_pe": is_pe})
    return [{"page": p, "lines": pages_map[p]} for p in order]


def load_period_meta(path: Path, max_words: int = 20000, line_len: int = 9, lpp: int = 28) -> list[dict]:
    txt = unicodedata.normalize("NFKC", path.read_text(encoding="utf-8", errors="replace")).replace("ſ", "s")
    txt = re.sub(r"<[^>]+>", " ", txt)
    ws = [w.lower() for w in WORD_UNI_RE.findall(txt) if len(w) >= 1][:max_words]
    lim = (len(ws) // line_len) * line_len
    lines = [ws[i : i + line_len] for i in range(0, lim, line_len)]
    pages = []
    for pi in range(0, len(lines), lpp):
        blk = lines[pi : pi + lpp]
        if blk:
            pages.append({
                "page": f"p{pi // lpp:03d}",
                "lines": [{"line_no": li + 1, "words": ln, "is_pt": (li == 0), "is_pe": (li == len(blk) - 1)} for li, ln in enumerate(blk)],
            })
    return pages


def plant_pos0_markers(pages_meta: list[dict], markers: tuple[str, ...], rate: float = 0.25, seed: int = 42) -> list[dict]:
    """Attach synthetic edge prefix markers to `rate` of pos0 words (positive control for stripping)."""
    rng = random.Random(seed)
    out = []
    for pg in pages_meta:
        lns = []
        for ln in pg["lines"]:
            ws = ln["words"][:]
            if len(ws[0]) >= 3 and rng.random() < rate:
                ws[0] = rng.choice(markers) + ws[0]
            lns.append({"line_no": ln["line_no"], "words": ws, "is_pt": ln["is_pt"], "is_pe": ln["is_pe"]})
        out.append({"page": pg["page"], "lines": lns})
    return out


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


def cross_line_mi(pages_meta: list[dict], strip_set: tuple[str, ...], n_perms: int = 500, seed: int = 999) -> dict:
    def strip0(w: str) -> str:
        return w[1:] if (len(w) >= 4 and w[0] in strip_set) else w

    cnt = Counter(w for pg in pages_meta for ln in pg["lines"] for w in ln["words"])
    top31 = {w: i for i, (w, _) in enumerate(sorted(cnt.items(), key=lambda kv: (-kv[1], kv[0]))[:31])}
    K = 32
    wid = lambda w: top31.get(w, 31)

    il1a, il1b = [], []
    pg_lines, pg_pairs = [], []
    for pg in pages_meta:
        lns = pg["lines"]
        for ln in lns:
            ws = ln["words"]
            for a, b in zip(ws[:-1], ws[1:]):
                il1a.append(wid(a)); il1b.append(wid(b))
        pg_lines.append([
            (wid(ln["words"][-1]), wid(ln["words"][0]), wid(ln["words"][1]) if len(ln["words"]) > 1 else -1, wid(strip0(ln["words"][0])))
            for ln in lns
        ])
        pg_pairs.append([
            (idx, idx + 1)
            for idx in range(len(lns) - 1)
            if lns[idx + 1]["line_no"] == lns[idx]["line_no"] + 1 and not lns[idx]["is_pe"] and not lns[idx + 1]["is_pt"]
        ])

    mi_il1 = mi_bits(np.array(il1a, dtype=np.int64), np.array(il1b, dtype=np.int64), K)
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

    def eval_col(col_b: int, ord_pg=None):
        xs, ys = [], []
        for pi, prs in enumerate(pg_pairs):
            wl = pg_lines[pi]
            op = ord_pg[pi] if ord_pg is not None else None
            for ia, ib in prs:
                la = op[ia] if op is not None else ia
                lb = op[ib] if op is not None else ib
                vb = wl[lb][col_b]
                if vb >= 0:
                    xs.append(wl[la][0]); ys.append(vb)
        return mi_bits(np.array(xs, dtype=np.int64), np.array(ys, dtype=np.int64), K)

    res = {"inline_lag1_bits": round(mi_il1, 5)}
    for lbl, col_b in (("last_to_w0", 1), ("last_to_w0_stripped", 3), ("last_to_w1_skip_pos0", 2)):
        obs = eval_col(col_b, None)
        arr = np.array([eval_col(col_b, pm) for pm in perms], dtype=np.float64)
        mu, sd = float(arr.mean()), max(1e-9, float(arr.std(ddof=1)))
        res[lbl] = {"excess_bits": round(obs - mu, 5), "z": round((obs - mu) / sd, 2), "pct_of_inline": round(100.0 * (obs - mu) / max(1e-6, mi_il1), 1)}
    return res


def classify_edit1_generic(a: str, b: str) -> str:
    la, lb = len(a), len(b)
    if la == lb:
        idx = next(i for i, (x, y) in enumerate(zip(a, b)) if x != y)
        if idx == 0:
            return "prefix_sub"
        if idx >= la - 2:
            return "ending_sub"
        return "interior_sub"
    short, long_ = (a, b) if la < lb else (b, a)
    pos = len(short)
    for i in range(len(short)):
        if short[i] != long_[i]:
            pos = i
            break
    if pos == 0:
        return "prefix_indel"
    if pos >= len(long_) - 2:
        return "ending_indel"
    if pos > 0 and (long_[pos] == long_[pos - 1] or (pos + 1 < len(long_) and long_[pos] == long_[pos + 1])):
        return "redup_indel"
    return "interior_indel"


def edit1_profile(pages_meta: list[dict]) -> dict:
    def scan(pgs):
        out = {}
        for lbl, d in (("lag1", 1), ("lag2", 2)):
            cats: Counter[str] = Counter()
            tot = ex = 0
            for pg in pgs:
                for ln in pg["lines"]:
                    ws = ln["words"]
                    for i in range(len(ws) - d):
                        a, b = ws[i], ws[i + d]
                        tot += 1
                        if a == b:
                            ex += 1
                        elif fast_edit_le1(a, b):
                            cats[classify_edit1_generic(a, b)] += 1
            n_e1 = sum(cats.values())
            pct_cats = {k: round(100.0 * v / max(1, n_e1), 1) for k, v in sorted(cats.items(), key=lambda kv: (-kv[1], kv[0]))}
            out[lbl] = {"tot": tot, "exact_pct": round(100.0 * ex / max(1, tot), 2), "e1_pct": round(100.0 * n_e1 / max(1, tot), 2), "n_e1": n_e1, "share_pct": pct_cats}
        return out

    obs = scan(pages_meta)
    # Within-folio shuffle baseline (3 draws)
    sh = {"lag1": [0.0, 0.0], "lag2": [0.0, 0.0]}
    rng = random.Random(505)
    for _ in range(3):
        spgs = []
        for pg in pages_meta:
            flat = [w for ln in pg["lines"] for w in ln["words"]]
            rng.shuffle(flat)
            pos = 0
            lns = []
            for ln in pg["lines"]:
                L = len(ln["words"])
                lns.append({"words": flat[pos : pos + L]})
                pos += L
            spgs.append({"lines": lns})
        sc = scan(spgs)
        for k in ("lag1", "lag2"):
            sh[k][0] += sc[k]["exact_pct"] / 3.0
            sh[k][1] += sc[k]["e1_pct"] / 3.0
    for k in ("lag1", "lag2"):
        obs[k]["delta_ex_pp"] = round(obs[k]["exact_pct"] - sh[k][0], 2)
        obs[k]["delta_e1_pp"] = round(obs[k]["e1_pct"] - sh[k][1], 2)
    return obs


def auto_corr_generic(pages_meta: list[dict], n_perms: int = 400, seed: int = 777) -> dict:
    """Top-2 initial chars, top-2 ending chars, and length class L1..L4 same-state z-scores."""
    c_init = Counter(w[0] for pg in pages_meta for ln in pg["lines"] for w in ln["words"])
    c_end = Counter(w[-1] for pg in pages_meta for ln in pg["lines"] for w in ln["words"])
    i0, i1 = [k for k, _ in c_init.most_common(2)]
    e0, e1 = [k for k, _ in c_end.most_common(2)]
    feats = {
        f"init_{i0}_vs_{i1}": lambda w: 0 if w[0] == i0 else (1 if w[0] == i1 else -1),
        f"end_{e0}_vs_{e1}": lambda w: 0 if w[-1] == e0 else (1 if w[-1] == e1 else -1),
        "len_short_vs_long": lambda w: 0 if len(w) <= 3 else (1 if len(w) >= 6 else -1),
    }
    res = {}
    for nm, fn in feats.items():
        all_v, lp, pg_s = [], {d: ([], []) for d in range(1, 5)}, []
        base = 0
        for pg in pages_meta:
            ps = base
            for ln in pg["lines"]:
                ws = ln["words"]
                all_v.extend(fn(w) for w in ws)
                L = len(ws)
                for d in range(1, 5):
                    if L > d:
                        lp[d][0].extend(range(base, base + L - d))
                        lp[d][1].extend(range(base + d, base + L))
                base += L
            pg_s.append((ps, base))
        arr = np.array(all_v, dtype=np.int8)
        li = {d: (np.array(a, dtype=np.int64), np.array(b, dtype=np.int64)) for d, (a, b) in lp.items()}
        def calc(v):
            o = {}
            for d in range(1, 5):
                ia, ib = li[d]
                a, b = v[ia], v[ib]
                m = (a >= 0) & (b >= 0)
                t = int(m.sum())
                o[d] = int((a[m] == b[m]).sum()) / t if t else 0.0
            return o
        obs = calc(arr)
        wk = arr.copy()
        np_rng = np.random.default_rng(seed)
        nulls = {d: [] for d in range(1, 5)}
        for _ in range(n_perms):
            for s, e in pg_s:
                np_rng.shuffle(wk[s:e])
            rr = calc(wk)
            for d in range(1, 5):
                nulls[d].append(rr[d])
        res[nm] = {}
        for d in range(1, 5):
            vals = np.array(nulls[d])
            mu, sd = float(vals.mean()), max(1e-9, float(vals.std(ddof=1)))
            res[nm][f"lag{d}"] = round((obs[d] - mu) / sd, 2)
    return res


def reversible_pair_asymmetry(pages_meta: list[dict], max_pairs: int = 8) -> dict:
    """Script-agnostic analog of I576: find most frequent reversible ordered digraph pairs (AB vs BA)
    inside words and measure max left-context |p(AB) - p'(AB)| spread (top left ctx vs bottom left ctx,
    each with n >= 20).
    """
    dg_cnt = Counter()
    for pg in pages_meta:
        for ln in pg["lines"]:
            for w in ln["words"]:
                for i in range(len(w) - 1):
                    if w[i] != w[i + 1]:
                        dg_cnt[w[i : i + 2]] += 1
    seen = set()
    cands = []
    for ab, c1 in dg_cnt.most_common():
        ba = ab[1] + ab[0]
        key = tuple(sorted((ab, ba)))
        if key in seen or ba not in dg_cnt:
            continue
        seen.add(key)
        c2 = dg_cnt[ba]
        if min(c1, c2) >= 60:
            cands.append((ab, ba, c1 + c2))
        if len(cands) >= max_pairs:
            break
    best_spread = 0.0
    details = []
    for ab, ba, _ in cands:
        by_l: dict[str, list[int]] = defaultdict(lambda: [0, 0])
        for pg in pages_meta:
            for ln in pg["lines"]:
                for w in ln["words"]:
                    for i in range(len(w) - 1):
                        dg = w[i : i + 2]
                        if dg == ab or dg == ba:
                            lu = "START" if i == 0 else w[i - 1]
                            by_l[lu][0 if dg == ab else 1] += 1
        valid = [(k, v[0], v[1], 100.0 * v[0] / (v[0] + v[1])) for k, v in by_l.items() if v[0] + v[1] >= 25]
        if len(valid) >= 2:
            valid.sort(key=lambda x: x[3])
            sp = round(valid[-1][3] - valid[0][3], 1)
            if sp > best_spread:
                best_spread = sp
            details.append({"ab": ab, "ba": ba, "spread_pp": sp, "low": f"{valid[0][0]}:{valid[0][3]:.1f}%({valid[0][1]}:{valid[0][2]})", "high": f"{valid[-1][0]}:{valid[-1][3]:.1f}%({valid[-1][1]}:{valid[-1][2]})"})
    return {"max_spread_pp": best_spread, "top_pairs": sorted(details, key=lambda d: -d["spread_pp"])[:4]}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--data-dir", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    t0 = time.time()
    dd = Path(args.data_dir)
    pd = dd / "period"

    hebrew_astro = load_period_meta(pd / "hebrew_maimonides_mishneh_torah_madda_astronomy.txt", 20000)
    hebrew_planted = plant_pos0_markers(hebrew_astro, ("ה", "ו", "ב"), rate=0.25, seed=42)
    corpora = [
        ("Voynich_ZL_B", load_voynich_meta(dd / "ZL3b-n.txt", "B"), ("d", "s", "y")),
        ("Voynich_IT_B", load_voynich_meta(dd / "IT2a-n.txt", "B"), ("d", "s", "y")),
        ("Voynich_ZL_A", load_voynich_meta(dd / "ZL3b-n.txt", "A"), ("d", "s", "y")),
        ("Voynich_IT_A", load_voynich_meta(dd / "IT2a-n.txt", "A"), ("d", "s", "y")),
        ("Hebrew_Maimonides", hebrew_astro, ("ה", "ו", "ב")),
        ("Hebrew_PLANTED_pos0", hebrew_planted, ("ה", "ו", "ב")),
        ("Turkish_DedeKorkut", load_period_meta(pd / "turkish_dede_korkut_dresden.txt", 20000), ("b", "k", "s")),
        ("Arabic_IbnBaytar", load_period_meta(pd / "arabic_ibn_baytar_jami.txt", 20000), ("و", "ف", "ب")),
        ("Persian_Mansuri", load_period_meta(pd / "persian_ibn_ilyas_kifaya_mansuri.txt", 20000), ("و", "ب", "د")),
    ]

    out_res = {}
    print("=== SEMITIC / AGGLUTINATIVE SHOWDOWN vs VOYNICH B & A ===", flush=True)
    for name, meta, strip_set in corpora:
        cl = cross_line_mi(meta, strip_set, n_perms=500, seed=999)
        e1 = edit1_profile(meta)
        ac = auto_corr_generic(meta, n_perms=400, seed=777)
        rv = reversible_pair_asymmetry(meta)
        out_res[name] = {"cross_line_mi": cl, "edit1_taxonomy": e1, "autocorr_z": ac, "reversible_asym": rv}
        l1 = e1["lag1"]
        print(
            f"  {name:<20} wrap_w0={cl['last_to_w0']['z']:+5.2f}({cl['last_to_w0']['pct_of_inline']:4.1f}%) "
            f"strip={cl['last_to_w0_stripped']['z']:+5.2f}({cl['last_to_w0_stripped']['pct_of_inline']:4.1f}%) "
            f"skip={cl['last_to_w1_skip_pos0']['z']:+5.2f} | "
            f"L1_de1={l1['delta_e1_pp']:+5.2f} pref={l1['share_pct'].get('prefix_indel',0)+l1['share_pct'].get('prefix_sub',0):4.1f}% "
            f"end={l1['share_pct'].get('ending_indel',0)+l1['share_pct'].get('ending_sub',0):4.1f}% | "
            f"revMax={rv['max_spread_pp']:4.1f}pp",
            flush=True,
        )
        print(f"    autocorr: {ac}", flush=True)

    sha = hashlib.sha256(json.dumps(out_res, sort_keys=True, ensure_ascii=False).encode("utf-8")).hexdigest()
    payload = {"meta": {"runtime_s": round(time.time() - t0, 2), "numeric_sha256": sha, "sources_sha256_lf": {
        "ZL3b-n.txt": sha256_lf(dd / "ZL3b-n.txt"),
        "IT2a-n.txt": sha256_lf(dd / "IT2a-n.txt"),
        "hebrew_maimonides_mishneh_torah_madda_astronomy.txt": sha256_lf(pd / "hebrew_maimonides_mishneh_torah_madda_astronomy.txt"),
        "turkish_dede_korkut_dresden.txt": sha256_lf(pd / "turkish_dede_korkut_dresden.txt"),
        "arabic_ibn_baytar_jami.txt": sha256_lf(pd / "arabic_ibn_baytar_jami.txt"),
        "persian_ibn_ilyas_kifaya_mansuri.txt": sha256_lf(pd / "persian_ibn_ilyas_kifaya_mansuri.txt"),
    }}, "results": out_res}
    Path(args.out).write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"\nWROTE {args.out} runtime_s={payload['meta']['runtime_s']} sha={sha[:16]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
