#!/usr/bin/env python3
"""
I616: Fixed-width 4/5-bit Baconian packing and Ring-2 periodicity (lags 1..34,
specifically 4, 17, 34) in the binary word-modification streams (sh/ch, ee/e,
ii/i, qo/non-qo, and reading-order interleaved).
Text-level analysis; does not call box.wheel.
"""

from collections import Counter
import csv
import math
from pathlib import Path
import random
import re
import sys
import unicodedata

import numpy as np

REPO_ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO_ROOT / "scripts"))

from box import sources

OUT_DIR = Path(__file__).resolve().parent
SEED = 20261221
N_SURR = 100
MAX_LAG = 34

FOLD16 = {
    "j": "i", "k": "c", "q": "c", "v": "u", "w": "u",
    "x": "s", "y": "i", "z": "s", "h": "g", "b": "p",
}


def wtext(tok):
    r = tok.readings()
    return "".join(r[0]) if r and r[0] else ""


def load_pages(ed, lang):
    out = []
    for p in sources.pages(ed):
        if p.language != lang:
            continue
        lns = []
        for ln in p.lines():
            ws = [wtext(t) for t in ln if wtext(t)]
            if ws:
                lns.append(ws)
        if lns:
            out.append((p.name, lns))
    return out


def load_agreed_pages(lang):
    zl = dict(load_pages("zl", lang))
    it = dict(load_pages("it", lang))
    out = []
    for pn, lns in zl.items():
        ilns = it.get(pn, [])
        good = [ws for i, ws in enumerate(lns) if i < len(ilns) and ws == ilns[i]]
        if good:
            out.append((pn, good))
    return out


def extract_streams(pages):
    names = ("sh_ch", "ee_e", "ii_i", "qo_nonqo", "interleaved")
    out = {k: [] for k in names}
    for _, lns in pages:
        pg = {k: [] for k in names}
        for ws in lns:
            for w in ws:
                if w.startswith("sh"):
                    pg["sh_ch"].append(1)
                    pg["interleaved"].append(1)
                elif w.startswith("ch"):
                    pg["sh_ch"].append(0)
                    pg["interleaved"].append(0)
                er = [len(x) for x in re.findall(r"e+", w)]
                if er:
                    b = 1 if max(er) >= 2 else 0
                    pg["ee_e"].append(b)
                    pg["interleaved"].append(b)
                ir = [len(x) for x in re.findall(r"i+", w)]
                if ir:
                    b = 1 if max(ir) >= 2 else 0
                    pg["ii_i"].append(b)
                    pg["interleaved"].append(b)
                if w.startswith("qo") and len(w) > 2 and w[2] in "ktpf":
                    pg["qo_nonqo"].append(1)
                    pg["interleaved"].append(1)
                elif (w.startswith("o") and len(w) > 1 and w[1] in "ktpf") or (w[0] in "ktpf"):
                    pg["qo_nonqo"].append(0)
                    pg["interleaved"].append(0)
        for k in names:
            min_len = 20 if k == "interleaved" else 10
            if len(pg[k]) >= min_len:
                out[k].append(np.array(pg[k], dtype=np.int8))
    return out


def load_text_letters(fname, fold16=False, limit=2500):
    raw = (REPO_ROOT / "data" / fname).read_text(encoding="utf-8", errors="replace")
    idx = raw.find("*** START OF")
    if idx != -1:
        raw = raw[idx + 100:]
    raw = re.sub(r"<[^>]+>", " ", raw)
    norm = unicodedata.normalize("NFKD", raw).lower()
    letters = re.findall(r"[a-z]", norm)
    if fold16:
        letters = [FOLD16.get(c, c) for c in letters]
    return letters[:limit]


def build_planted_streams(rng):
    planted = {}

    def encode_fixed(letters, width, noise=0.0):
        alpha = sorted(set(letters))
        imap = {ch: i for i, ch in enumerate(alpha)}
        bits = []
        for ch in letters:
            v = imap[ch]
            for b in range(width):
                bit = (v >> b) & 1
                if noise > 0.0 and rng.random() < noise:
                    bit ^= 1
                bits.append(bit)
        # Split into 80 pages of 125 bits (total 10,000 bits)
        bits = bits[:10000]
        return [np.array(bits[i:i + 125], dtype=np.int8) for i in range(0, len(bits), 125)]

    lat = load_text_letters("latin_caesar.txt", fold16=False, limit=2000)
    ita = load_text_letters("italian_boccaccio.txt", fold16=False, limit=2000)
    lat16 = load_text_letters("latin_caesar.txt", fold16=True, limit=2500)

    planted["PLANT_bacon5_latin"] = encode_fixed(lat, 5, noise=0.0)
    planted["PLANT_bacon5_italian"] = encode_fixed(ita, 5, noise=0.0)
    planted["PLANT_bacon5_noisy15"] = encode_fixed(lat, 5, noise=0.15)
    planted["PLANT_bacon4_latin16"] = encode_fixed(lat16, 4, noise=0.0)

    pat17 = [1, 0, 1, 1, 0, 0, 1, 0, 0, 0, 1, 1, 0, 1, 0, 1, 0]
    for label, noise in [("PLANT_per17_noise25", 0.25), ("PLANT_per17_noise35", 0.35)]:
        pages = []
        for _ in range(60):
            s = [pat17[i % 17] ^ (1 if rng.random() < noise else 0) for i in range(100)]
            pages.append(np.array(s, dtype=np.int8))
        planted[label] = pages
    return planted


def block_entropy_phases(seqs, k):
    hs = []
    weights = (1 << np.arange(k - 1, -1, -1, dtype=np.int32))
    n_bins = 1 << k
    for ph in range(k):
        counts = np.zeros(n_bins, dtype=np.int64)
        for arr in seqs:
            rem = len(arr) - ph
            nb = rem // k
            if nb <= 0:
                continue
            mat = arr[ph:ph + nb * k].reshape(nb, k)
            codes = mat @ weights
            counts += np.bincount(codes, minlength=n_bins)
        tot = int(counts.sum())
        if tot == 0:
            hs.append(0.0)
        else:
            nz = counts[counts > 0] / tot
            hs.append(float(-np.sum(nz * np.log2(nz))))
    return hs


def within_page_autocorrs(seqs, max_lag=MAX_LAG):
    centered = [arr.astype(np.float64) - float(arr.mean()) for arr in seqs]
    out = {}
    for lag in range(1, max_lag + 1):
        num = vx = vy = 0.0
        for c in centered:
            if len(c) <= lag:
                continue
            a = c[:-lag]
            b = c[lag:]
            num += float(np.dot(a, b))
            vx += float(np.dot(a, a))
            vy += float(np.dot(b, b))
        out[lag] = (num / math.sqrt(vx * vy)) if (vx > 0.0 and vy > 0.0) else 0.0
    return out


def fit_markov1(seqs):
    params = []
    for arr in seqs:
        n = len(arr)
        p1 = float(arr.mean())
        a, b = arr[:-1], arr[1:]
        m0 = a == 0
        m1 = a == 1
        c00 = int(np.sum(b[m0] == 0))
        c01 = int(np.sum(b[m0] == 1))
        c10 = int(np.sum(b[m1] == 0))
        c11 = int(np.sum(b[m1] == 1))
        p01 = (c01 + p1) / (c00 + c01 + 1.0)
        p11 = (c11 + p1) / (c10 + c11 + 1.0)
        params.append((n, p1, p01, p11))
    return params


def sample_markov1(params, np_rng):
    out = []
    for n, p1, p01, p11 in params:
        u = np_rng.random(n)
        arr = np.empty(n, dtype=np.int8)
        st = 1 if u[0] < p1 else 0
        arr[0] = st
        for i in range(1, n):
            st = 1 if u[i] < (p11 if st else p01) else 0
            arr[i] = st
        out.append(arr)
    return out


def write_tsv(path, rows):
    with path.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()), delimiter="\t")
        w.writeheader()
        w.writerows(rows)


def main():
    rng = random.Random(SEED)
    np_rng = np.random.default_rng(SEED)

    datasets = [
        ("ZL_B", load_pages("zl", "B")),
        ("IT_B", load_pages("it", "B")),
        ("ZLandIT_B", load_agreed_pages("B")),
        ("ZL_A", load_pages("zl", "A")),
        ("IT_A", load_pages("it", "A")),
    ]

    work_items = []
    for ds_name, pages in datasets:
        st_map = extract_streams(pages)
        for sname, seqs in st_map.items():
            work_items.append((ds_name, sname, seqs))

    planted = build_planted_streams(rng)
    for pname, seqs in planted.items():
        work_items.append(("PLANTED", pname, seqs))

    rows_bacon = []
    rows_period = []

    for ds_name, sname, seqs in work_items:
        n_pages = len(seqs)
        n_bits = sum(len(a) for a in seqs)
        if n_pages == 0:
            continue
        p1_global = sum(int(a.sum()) for a in seqs) / n_bits

        obs_h = {k: block_entropy_phases(seqs, k) for k in (4, 5)}
        obs_r = within_page_autocorrs(seqs, MAX_LAG)

        m_params = fit_markov1(seqs)
        surr_min = {4: [], 5: []}
        surr_sp = {4: [], 5: []}
        surr_r17 = []
        surr_r34 = []
        surr_r4 = []
        surr_max_ge2 = []

        for _ in range(N_SURR):
            s_seqs = sample_markov1(m_params, np_rng)
            for k in (4, 5):
                hs = block_entropy_phases(s_seqs, k)
                surr_min[k].append(min(hs))
                surr_sp[k].append(max(hs) - min(hs))
            sr = within_page_autocorrs(s_seqs, MAX_LAG)
            surr_r4.append(sr[4])
            surr_r17.append(sr[17])
            surr_r34.append(sr[34])
            surr_max_ge2.append(max(abs(sr[L]) for L in range(2, MAX_LAG + 1)))

        for k in (4, 5):
            omin = min(obs_h[k])
            osp = max(obs_h[k]) - omin
            m_min_mean = float(np.mean(surr_min[k]))
            m_sp_mean = float(np.mean(surr_sp[k]))
            rows_bacon.append({
                "corpus": ds_name,
                "stream": sname,
                "k_bits": k,
                "n_pages": n_pages,
                "n_bits": n_bits,
                "p1": round(p1_global, 4),
                "obs_minH": round(omin, 4),
                "m1_minH_mean": round(m_min_mean, 4),
                "delta_minH": round(m_min_mean - omin, 4),
                "obs_lt_m1_minH": int(sum(omin < x for x in surr_min[k])),
                "obs_spread": round(osp, 4),
                "m1_spread_mean": round(m_sp_mean, 4),
                "obs_gt_m1_spread": int(sum(osp > x for x in surr_sp[k])),
                "n_surr": N_SURR,
            })

        best_lag = max(range(2, MAX_LAG + 1), key=lambda L: abs(obs_r[L]))
        rows_period.append({
            "corpus": ds_name,
            "stream": sname,
            "n_pages": n_pages,
            "n_bits": n_bits,
            "r1": round(obs_r[1], 4),
            "r4": round(obs_r[4], 4),
            "r4_gt_m1": int(sum(obs_r[4] > x for x in surr_r4)),
            "r17": round(obs_r[17], 4),
            "r17_gt_m1": int(sum(obs_r[17] > x for x in surr_r17)),
            "r34": round(obs_r[34], 4),
            "r34_gt_m1": int(sum(obs_r[34] > x for x in surr_r34)),
            "max_abs_lag_ge2": best_lag,
            "max_abs_r_ge2": round(obs_r[best_lag], 4),
            "max_abs_gt_m1": int(sum(abs(obs_r[best_lag]) > x for x in surr_max_ge2)),
            "n_surr": N_SURR,
        })

    write_tsv(OUT_DIR / "baconian_block_entropy.tsv", rows_bacon)
    write_tsv(OUT_DIR / "stream_periodicity.tsv", rows_period)

    print("=== PLANTED CONTROLS (Baconian) ===")
    for r in rows_bacon:
        if r["corpus"] == "PLANTED" and (
            ("bacon5" in r["stream"] and r["k_bits"] == 5)
            or ("bacon4" in r["stream"] and r["k_bits"] == 4)
        ):
            print(
                f"  {r['stream']:22s} k={r['k_bits']}: minH={r['obs_minH']:.3f} vs M1={r['m1_minH_mean']:.3f} "
                f"(d={r['delta_minH']:+.3f} b, lt={r['obs_lt_m1_minH']}/100) | "
                f"spread={r['obs_spread']:.4f} vs {r['m1_spread_mean']:.4f} (gt={r['obs_gt_m1_spread']}/100)"
            )

    print("\n=== REAL ZL_B & IT_B (k=5 & k=4) ===")
    for r in rows_bacon:
        if r["corpus"] in ("ZL_B", "IT_B") and r["k_bits"] == 5:
            print(
                f"  {r['corpus']} {r['stream']:11s} k=5: minH={r['obs_minH']:.3f} vs M1={r['m1_minH_mean']:.3f} "
                f"(d={r['delta_minH']:+.4f} b, lt={r['obs_lt_m1_minH']:3d}/100) | "
                f"spread={r['obs_spread']:.4f} vs {r['m1_spread_mean']:.4f} (gt={r['obs_gt_m1_spread']:3d}/100)"
            )

    print("\n=== PERIODICITY (PLANTED + ZL_B + IT_B) ===")
    for r in rows_period:
        if r["corpus"] in ("PLANTED", "ZL_B", "IT_B"):
            print(
                f"  {r['corpus']:7s} {r['stream']:20s}: r1={r['r1']:+.3f} | r4={r['r4']:+.3f}({r['r4_gt_m1']:3d}) | "
                f"r17={r['r17']:+.3f}({r['r17_gt_m1']:3d}) | r34={r['r34']:+.3f}({r['r34_gt_m1']:3d}) | "
                f"max_ge2=L{r['max_abs_lag_ge2']}:{r['max_abs_r_ge2']:+.3f}({r['max_abs_gt_m1']:3d})"
            )


if __name__ == "__main__":
    main()
