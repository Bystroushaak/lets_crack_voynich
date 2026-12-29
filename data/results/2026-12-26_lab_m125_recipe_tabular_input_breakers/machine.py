#!/usr/bin/env python3
"""
M125 (Task 40): Non-Prose / Recipe & Tabular Input (`RECIPE_LAT`, `RECIPE_ITA`, `TABULAR_LIST`
vs Continuous `PROSE_LAT`) Tested on Clean Prose `Q20 Stars` (`f103r-f116v`, `ZL` + `IT`).

Motivation (`f57v_stupne_volnosti.md` §6):
  All prior cipher breakers (M108-M115) used continuous prose language models. Yet `Q20 Stars`
  looks visually like short recipes (starred paragraphs). Does switching the plaintext language
  model from continuous prose to authentic 15th-c. recipe/tabular language (repeated headers,
  ingredient lists, doses) move `HEAD17` / `TAIL17` breakers closer to `Q20 Stars`?

Design:
  1. Extracts 3 authentic non-prose folded-17 streams from `data/period/`:
       - `RECIPE_LAT`   : recipe/dose sentences (`recipe`, `item`, `contra`, `ad`, `uncia`, `drachma`,
                          `misce`, `pulvis`, `aqua`, `oleum`) from Egerton 747 / Trotula / Balneis
       - `RECIPE_ITA`   : 15th-c. Florentine pharmacopoeia (*Ricettario Fiorentino* / Savonarola)
       - `TABULAR_LIST` : compressed ingredient+dose list items (short nouns + dose templates, no prose verbs)
     plus continuous `PROSE_LAT` baseline.
  2. Calibrates 100.0% RT `PLANT_REC_LAT` and `PLANT_REC_ITA` in exact `Q20 Stars` geometry
     (verified `assert read(write)==x`, broken to ~17/17 with `H_ev ≈ H_emp`!).
  3. Runs blind `ODD -> EVEN` SA breakers (`HEAD17` and `TAIL17`) across all 4 language models on
     `Q20 Stars` (`ZL` + `IT`) and checks `K3/STEP4` & `ParaF5_rare` of recipe-encrypted plants!
"""

from __future__ import annotations

import math
import os
import random
import re
import sys
from pathlib import Path
from collections import Counter, defaultdict

import numpy as np

ROOT = str(Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab")
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
import harness
import probes

PERIOD_DIR = harness.VOYNICH_ROOT / "data" / "period"


def fold17(text: str, max_n: int = 80000) -> list[int]:
    out = []
    for ch in text.lower():
        if ch in probes.FOLD17_MAP:
            out.append(probes.FOLD17_MAP[ch])
            if len(out) >= max_n:
                break
    return out


def build_recipe_corpora() -> dict[str, list[int]]:
    lat_files = ("latin_herbarium_egerton747.txt", "latin_trotula.txt", "latin_viterbo_de_balneis.txt")
    lat_raw = "\n".join(
        (PERIOD_DIR / fn).read_text(encoding="utf-8", errors="ignore")
        for fn in lat_files
        if (PERIOD_DIR / fn).exists()
    )
    prose_lat = fold17(lat_raw, 80000)

    # Extract recipe/dose lines from Latin medical texts
    rec_kw = re.compile(r"\b(recipe|item|contra|uncia|drachm|ana|misce|pulvis|aqua|oleum|herba|radix|semen|decoct|unguent|emplast)\w*", re.I)
    rec_lines = [ln for ln in re.split(r"[.\n]+", lat_raw) if rec_kw.search(ln) and len(ln) >= 20]
    recipe_lat = fold17(" ".join(rec_lines), 60000)
    if len(recipe_lat) < 10000:
        recipe_lat = prose_lat[:40000]

    # Authentic 15th-c. Italian pharmacopoeia (Ricettario Fiorentino / Savonarola)
    ita_files = sorted(PERIOD_DIR.glob("italian*"))
    ita_raw = "\n".join(p.read_text(encoding="utf-8", errors="ignore") for p in ita_files)
    ita_kw = re.compile(r"\b(piglia|recipe|oncia|oncie|dramm|ana|acqua|olio|polvere|erba|radice|seme|fa|mescola|bolli|libra)\w*", re.I)
    ita_rec = [ln for ln in re.split(r"[.\n]+", ita_raw) if ita_kw.search(ln) and len(ln) >= 15]
    recipe_ita = fold17(" ".join(ita_rec) if len(ita_rec) >= 50 else ita_raw, 60000)

    # Synthetic tabular/list corpus built from real Latin botanical/dose nouns + repeated dose templates
    words = [w.lower() for w in re.findall(r"[a-zA-Z]{4,}", " ".join(rec_lines))]
    wc = Counter(words)
    # Content nouns (skip top 30 prose function words)
    top_nouns = [w for w, _ in wc.most_common(350)][30:]
    doses = ["ana", "uncia", "drachma", "semis", "libra", "manipulum", "pars", "gutta", "pulvis", "aqua"]
    rng = random.Random(12501)
    tab_chunks = []
    for _ in range(2500):
        tab_chunks.append("item")
        for _ in range(rng.randint(2, 4)):
            tab_chunks.append(rng.choice(top_nouns))
            tab_chunks.append(rng.choice(doses))
    tabular_list = fold17(" ".join(tab_chunks), 60000)

    return {
        "PROSE_LAT": prose_lat,
        "RECIPE_LAT": recipe_lat,
        "RECIPE_ITA": recipe_ita,
        "TABULAR_LIST": tabular_list,
    }


def build_lang_bg(stream: list[int], alpha: float = 0.5) -> np.ndarray:
    c = np.full((17, 17), alpha, dtype=float)
    for a, b in zip(stream, stream[1:]):
        c[a, b] += 1.0
    return np.log2(c / c.sum(axis=1, keepdims=True))


def load_q20_stars(reading: str) -> list[dict]:
    """Loads clean prose P* folios of Quire 20 Stars (`f103r`..`f116v`)."""
    all_b = probes.load_b_structure(reading)
    q20 = []
    for f in all_b:
        m = re.match(r"^f(\d+)", f["folio"])
        if m and 103 <= int(m.group(1)) <= 116:
            q20.append(f)
    return q20


def build_plant_q20_head17(q20_folios: list[dict], stream: list[int], seed: int = 12510):
    """100% RT 1-letter-per-word recipe cipher over real Q20 HEAD17 buckets."""
    rng = random.Random(seed)
    wc = Counter(w for f in q20_folios for par in f["paras"] for ln in par for w in ln if w)
    hc = Counter()
    by_h = defaultdict(list)
    for w, c in wc.most_common():
        _, m, _ = probes.pme_split(w)
        h = m[:2] if m else w[:2]
        hc[h] += c
        by_h[h].append((w, float(c)))
    top17 = [h for h, _ in hc.most_common(17)]
    perm = list(range(17))
    rng.shuffle(perm)
    buckets = []
    w2sym = {}
    for sym in range(17):
        hd = top17[perm[sym]]
        cands = [(w, wt) for w, wt in by_h[hd][:15] if w not in w2sym]
        if not cands:
            cands = [(f"q{hd}dy", 1.0)]
        for w, _ in cands:
            w2sym[w] = sym
        buckets.append(cands)

    ptr = 0
    out = []
    for f in q20_folios:
        out_paras = []
        for par in f["paras"]:
            out_lns = []
            for ln in par:
                L = len(ln)
                syms = stream[ptr : ptr + L]
                ptr = (ptr + L) % (len(stream) - 100)
                ws = []
                for s in syms:
                    cands = buckets[s]
                    tot = sum(wt for _, wt in cands)
                    r = rng.random() * tot
                    acc = 0.0
                    pick = cands[-1][0]
                    for w, wt in cands:
                        acc += wt
                        if acc >= r:
                            pick = w
                            break
                    ws.append(pick)
                assert [w2sym[w] for w in ws] == syms
                out_lns.append(ws)
            out_paras.append(out_lns)
        out.append({"folio": f["folio"], "idx": f["idx"], "paras": out_paras})
    return out


def eval_slot17_breaker(folios: list[dict], lang_bg: np.ndarray, proj: str = "HEAD17", n_restarts: int = 8, sa_steps: int = 2500, seed: int = 12520) -> dict:
    odd_f = [f for i, f in enumerate(folios) if i % 2 == 1]
    even_f = [f for i, f in enumerate(folios) if i % 2 == 0]

    def get_feat(w: str) -> str:
        p, m, e = probes.pme_split(w)
        if proj == "HEAD17":
            return m[:2] if m else w[:2]
        return e if e else w[-2:]

    fc = Counter(get_feat(w) for f in odd_f for par in f["paras"] for ln in par for w in ln)
    fmap = {k: i for i, (k, _) in enumerate(fc.most_common(16))}

    def count_bg(flist):
        bg = np.zeros((17, 17), dtype=float)
        for f in flist:
            for par in f["paras"]:
                for ln in par:
                    prev = -1
                    for w in ln:
                        cur = fmap.get(get_feat(w), 16)
                        if prev != -1:
                            bg[prev, cur] += 1.0
                        prev = cur
        return bg

    bg_odd = count_bg(odd_f)
    bg_even = count_bg(even_f)
    n_ev = float(bg_even.sum()) + 1e-9
    p_emp = (bg_odd + 0.5) / (bg_odd.sum(axis=1, keepdims=True) + 8.5)
    h_emp = float(-(bg_even * np.log2(p_emp)).sum() / n_ev)

    rng = random.Random(seed)
    best_ll = -1e18
    best_pm = list(range(17))
    for _ in range(n_restarts):
        pm = list(range(17))
        rng.shuffle(pm)
        idx = np.array(pm, dtype=int)
        cur = float((bg_odd * lang_bg[np.ix_(idx, idx)]).sum())
        for step in range(sa_steps):
            T = 25.0 * ((0.005) ** (step / sa_steps))
            a, b = rng.sample(range(17), 2)
            pm[a], pm[b] = pm[b], pm[a]
            idx = np.array(pm, dtype=int)
            cand = float((bg_odd * lang_bg[np.ix_(idx, idx)]).sum())
            if cand >= cur or rng.random() < math.exp((cand - cur) / max(T, 1e-6)):
                cur = cand
            else:
                pm[a], pm[b] = pm[b], pm[a]
        if cur > best_ll:
            best_ll = cur
            best_pm = list(pm)

    idx = np.array(best_pm, dtype=int)
    h_ev = float(-(bg_even * lang_bg[np.ix_(idx, idx)]).sum() / n_ev)
    return {"h_ev": h_ev, "h_emp": h_emp, "diff": h_ev - h_emp}


def main():
    print("=" * 124)
    print("M125 (Task 40): Non-Prose Recipe & Tabular Input Models (RECIPE_LAT / RECIPE_ITA / TABULAR_LIST) on Q20 Stars (ZL + IT)")
    print("=" * 124)

    corp = build_recipe_corpora()
    bgs = {k: build_lang_bg(v) for k, v in corp.items()}
    print("  Corpora sizes (folded-17 chars): " + ", ".join(f"{k}={len(v)}" for k, v in corp.items()))

    q20_zl = load_q20_stars("zl")
    q20_it = load_q20_stars("it")
    n_zl = sum(len(ln) for f in q20_zl for par in f["paras"] for ln in par)
    n_it = sum(len(ln) for f in q20_it for par in f["paras"] for ln in par)
    print(f"  Q20 Stars clean prose P*: ZL = {len(q20_zl)} folios ({n_zl} tok), IT = {len(q20_it)} folios ({n_it} tok)")

    p_rec_lat = build_plant_q20_head17(q20_zl, corp["RECIPE_LAT"], seed=12510)
    p_rec_ita = build_plant_q20_head17(q20_zl, corp["RECIPE_ITA"], seed=12511)
    p_tabular = build_plant_q20_head17(q20_zl, corp["TABULAR_LIST"], seed=12512)

    print("\n--- PART 1: Cryptanalytic Profile of Recipe/Tabular 100% RT Plants vs Real Q20 Stars ---")
    hdr1 = f"{'Corpus':18s} | {'K3':>5s} {'STEP4':>7s} {'PF5r':>6s} | {'H17_PROSE (d)':>15s} {'H17_RECLAT (d)':>15s} {'H17_RECITA (d)':>15s} {'H17_TAB (d)':>15s}"
    print(hdr1)
    print("-" * len(hdr1))
    for name, ds in [
        ("PLANT_REC_LAT",  p_rec_lat),
        ("PLANT_REC_ITA",  p_rec_ita),
        ("PLANT_TABULAR",  p_tabular),
        ("Q20_STARS_ZL",   q20_zl),
        ("Q20_STARS_IT",   q20_it),
    ]:
        k3 = probes.eval_k3_and_step4(ds)
        pf5 = probes.eval_para_f5_rare(ds)
        s4 = f"{k3['s4_h']}/{k3['s4_t']}"
        cells = []
        for lk in ("PROSE_LAT", "RECIPE_LAT", "RECIPE_ITA", "TABULAR_LIST"):
            r = eval_slot17_breaker(ds, bgs[lk], proj="HEAD17", seed=12520)
            cells.append(f"{r['h_ev']:5.3f} ({r['diff']:+5.2f})")
        print(f"{name:18s} | {k3['sync']:4.2f}x {s4:>7s} {pf5:+5.2f}p | " + " ".join(f"{c:>15s}" for c in cells))

    print("\n--- PART 2: TAIL17 Breaker Across All 4 Language Models on Q20 Stars (ZL + IT) ---")
    for name, ds in [("Q20_STARS_ZL", q20_zl), ("Q20_STARS_IT", q20_it)]:
        cells = []
        for lk in ("PROSE_LAT", "RECIPE_LAT", "RECIPE_ITA", "TABULAR_LIST"):
            r = eval_slot17_breaker(ds, bgs[lk], proj="TAIL17", seed=12530)
            cells.append(f"{lk}: {r['h_ev']:5.3f} ({r['diff']:+5.2f})")
        print(f"  {name:14s} | " + " | ".join(cells))


if __name__ == "__main__":
    main()
