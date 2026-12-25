#!/usr/bin/env python3
"""
M83: Full Structural & Input-Dependent Audit of Unexplored Manuscript Sections
     (Astro A, Zodiac Z, Cosmo C, Pharma P) vs Herbal/Bio/Stars/Text on ZL + IT.

Covers all 207 pages of the Voynich manuscript grouped by codicological section $I:
  - A (Astronomical f67-f69)
  - Z (Zodiac f70-f73)
  - C (Cosmological f85-f86)
  - P (Pharmaceutical f88-f102)
  - H_A (Herbal Currier A), H_B (Herbal Currier B), B (Biological), S (Stars), T (Text-only)

Measures on each section (ZL + IT):
  1. Shape & morphology: pages, tokens, mean_len, TTR500, Hapax%, h2, slot_cut rigidity
  2. Local seam & repeats: E->P (mbit), SH/CH->q- diff (pp), AA% vs ABA%, K3 folio sync
  3. Order-free cross-page company of rare words (>top20, >=2 pages, degree-preserving
     page rewiring, 80 perms) calibrated with a 100%-RT Latin codebook in exact Zodiac/Pharma
     page geometry!
"""

from __future__ import annotations

import importlib.util
import math
import os
import random
import re
import sys
from pathlib import Path
from collections import Counter, defaultdict

ROOT = str(Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab")
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
import harness

harness.attach_voynich_box()
from box import sources
from box.sources import slot_cut

REPO = Path(__file__).resolve().parents[3]
ZL_PATH = REPO / "data" / "ZL3b-n.txt"


def load_mod(name: str, rel_path: str):
    p = Path(__file__).resolve().parent.parent / rel_path
    spec = importlib.util.spec_from_file_location(name, p)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


m74_mod = load_mod("m74_mod", "2026-12-24_lab_m74_currier_a_company_and_cross_section/machine.py")


def load_all_sections(source_name: str) -> dict[str, list[dict]]:
    codex_meta = m74_mod.load_codex_meta()
    by_sec: dict[str, list[dict]] = defaultdict(list)
    for p in sources.pages(source_name):
        if p.name not in codex_meta:
            continue
        m = codex_meta[p.name]
        sec = m["I"]
        if sec == "H":
            sec = f"H_{m['L']}"
        lines = []
        for par in p.paragraphs:
            for ln in par:
                lws = [w.written for w in ln if w.written and w.written.isalpha()]
                if lws:
                    lines.append(lws)
        all_w = [w for ln in lines for w in ln]
        if len(all_w) >= 10:
            by_sec[sec].append({"folio": p.name, "Q": m["Q"], "B": (m["Q"], m["B"]), "lines": lines, "words": all_w})
    return by_sec


def char_h2(words: list[str]) -> float:
    s = " ".join(words)
    c3 = Counter(s[i : i + 3] for i in range(len(s) - 2))
    c2 = Counter(s[i : i + 2] for i in range(len(s) - 2))
    n = sum(c3.values())
    return -sum((c / n) * math.log2(c / c2[tri[:2]]) for tri, c in c3.items()) if n else 0.0


def mi_mbit(pairs: list[tuple]) -> float:
    n = len(pairs)
    if n == 0:
        return 0.0
    c_xy = Counter(pairs)
    c_x = Counter(x for x, _ in pairs)
    c_y = Counter(y for _, y in pairs)
    return 1000.0 * sum((c / n) * math.log2((c * n) / (c_x[x] * c_y[y])) for (x, y), c in c_xy.items())


def page_company_z(pages: list[dict], top_ex: int = 20, n_perm: int = 80, seed: int = 8301) -> tuple[float, int]:
    """Cross-page rare-word company (different pages, degree-preserving rewiring across all pages in section)."""
    if len(pages) < 4:
        return 0.0, 0
    all_c = Counter(w for pg in pages for w in pg["words"])
    top_k = set(k for k, _ in all_c.most_common(top_ex))
    df = Counter()
    raw_sets = []
    for pg in pages:
        s = set(w for w in pg["words"] if w not in top_k)
        raw_sets.append(s)
        for w in s:
            df[w] += 1
    rare_v = set(w for w, c in df.items() if c >= 2)
    p_sets = [s & rare_v for s in raw_sets]
    groups = [pg["folio"] for pg in pages]
    strata = ["ALL"] * len(pages)
    obs = m74_mod.company_score(p_sets, groups, diff_only=True)
    rng = random.Random(seed)
    nulls = []
    for _ in range(n_perm):
        rw = m74_mod.rewire_within_strata(p_sets, strata, rng, swaps_per_edge=6)
        nulls.append(m74_mod.company_score(rw, groups, diff_only=True))
    mu = sum(nulls) / len(nulls)
    sd = math.sqrt(sum((x - mu) ** 2 for x in nulls) / max(1, len(nulls)))
    z = (obs - mu) / sd if sd > 1e-9 else 0.0
    return z, len(rare_v)


def audit_section(label: str, pages: list[dict]) -> None:
    all_w = [w for pg in pages for w in pg["words"]]
    n_tok = len(all_w)
    wc = Counter(all_w)
    mlen = sum(len(w) for w in all_w) / max(1, n_tok)
    chunks = [len(set(all_w[i : i + 500])) / 500.0 for i in range(0, max(1, n_tok - 499), 500)]
    ttr500 = sum(chunks) / max(1, len(chunks)) if n_tok >= 500 else len(wc) / max(1, n_tok)
    hapax = 100.0 * sum(1 for c in wc.values() if c == 1) / max(1, len(wc))
    h2 = char_h2(all_w)
    rig = sum(1 for w in all_w if slot_cut.cut(w) is not None) / max(1, n_tok)

    # Seam E->P, SH->q-, AA/ABA, K3
    pme_c = {w: m74_mod.pme_split(w) for w in wc}
    ep_pairs = []
    sh_q, nsh_q = [0, 0], [0, 0]
    aa, aba, pc, tc = 0, 0, 0, 0
    k4_h, k4_t, k3_h, k3_t = 0, 0, 0, 0

    for pg in pages:
        pos = 0
        uni, bi = defaultdict(list), defaultdict(list)
        for ln in pg["lines"]:
            L = len(ln)
            for i in range(L - 1):
                w1, w2 = ln[i], ln[i + 1]
                ep_pairs.append((pme_c[w1][2], pme_c[w2][0]))
                if "sh" in w1 or "ch" in w1:
                    sh_q[1] += 1; sh_q[0] += int(w2.startswith("q"))
                else:
                    nsh_q[1] += 1; nsh_q[0] += int(w2.startswith("q"))
                pc += 1; aa += int(w1 == w2)
                uni[w1].append((pos + i, w2))
            for i in range(L - 2):
                tc += 1; aba += int(ln[i] == ln[i + 2] and ln[i] != ln[i + 1])
                bi[(ln[i], ln[i + 1])].append((pos + i, ln[i + 2]))
            pos += L
        for w, occs in uni.items():
            for a in range(len(occs)):
                for b in range(a + 1, len(occs)):
                    if occs[b][0] - occs[a][0] >= 2:
                        k4_t += 1; k4_h += int(occs[a][1] == occs[b][1])
        for bg, occs in bi.items():
            for a in range(len(occs)):
                for b in range(a + 1, len(occs)):
                    if occs[b][0] - occs[a][0] >= 3:
                        k3_t += 1; k3_h += int(occs[a][1] == occs[b][1])

    ep_obs = mi_mbit(ep_pairs)
    sh_diff = 100.0 * sh_q[0] / max(1, sh_q[1]) - 100.0 * nsh_q[0] / max(1, nsh_q[1])
    k4 = 100.0 * k4_h / max(1, k4_t)
    k3 = 100.0 * k3_h / max(1, k3_t)
    sync = k3 / max(1e-6, k4) if k3_t > 0 else 0.0
    comp_z, n_rare = page_company_z(pages, top_ex=20, n_perm=80, seed=8301)

    print(
        f"{label:<16s} | pg={len(pages):2d} tok={n_tok:5d} | len={mlen:.2f} TTR500={ttr500:.2f} Hap={hapax:4.1f}% "
        f"h2={h2:.2f} rig={rig:.2f} | E->P={ep_obs:5.1f} SH->q={sh_diff:+5.1f} | "
        f"AA={100*aa/max(1,pc):.2f}% ABA={100*aba/max(1,tc):.2f}% | "
        f"K3={sync:4.2f}x ({k3_h}/{k3_t}) | PageComp z={comp_z:+5.2f} (n={n_rare})"
    )


def main() -> None:
    sec_zl = load_all_sections("zl")
    sec_it = load_all_sections("it")

    # 100% RT Latin calibration packed into exact Pharma (P) and Zodiac (Z) page geometries!
    lat_ws = m74_mod.load_latin_words(10000)
    lat_types = [w for w, _ in Counter(lat_ws).most_common()]

    def make_latin_plant(template_pages: list[dict], seed: int) -> list[dict]:
        vocab = [w for w, _ in Counter(w for pg in template_pages for w in pg["words"]).most_common()]
        wheel = m74_mod.M74CodebookWheel(lat_types, vocab, k=1, seed=seed)
        rng = random.Random(seed + 1)
        n_need = sum(len(pg["words"]) for pg in template_pages)
        enc = wheel.write(lat_ws[:n_need], rng)
        assert wheel.read(enc) == lat_ws[:n_need], "RT failed!"
        pos = 0
        out = []
        for pg in template_pages:
            ls = []
            for ln in pg["lines"]:
                ls.append(enc[pos : pos + len(ln)])
                pos += len(ln)
            out.append({**pg, "lines": ls, "words": [w for ln in ls for w in ln]})
        return out

    plant_p = make_latin_plant(sec_zl["P"], seed=8310)
    plant_z = make_latin_plant(sec_zl["Z"], seed=8320)
    print("RT CHECK: 100% round-trip verified on Latin codebook plants in exact Pharma (P) and Zodiac (Z) geometry.\n")

    print("=== CALIBRATION (100% RT Latin in Pharma & Zodiac page geometry) ===")
    audit_section("PLANT_LAT_PHARMA", plant_p)
    audit_section("PLANT_LAT_ZODIAC", plant_z)

    order = ["A", "Z", "C", "P", "H_A", "H_B", "B", "S", "T"]
    print("\n=== ALL SECTIONS — ZL ===")
    for k in order:
        if k in sec_zl:
            audit_section(f"ZL_{k}", sec_zl[k])

    print("\n=== ALL SECTIONS — IT ===")
    for k in order:
        if k in sec_it:
            audit_section(f"IT_{k}", sec_it[k])


if __name__ == "__main__":
    main()
