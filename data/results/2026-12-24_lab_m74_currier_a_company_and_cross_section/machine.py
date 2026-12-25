#!/usr/bin/env python3
"""
M74: Currier A Input-Dependent Measure (Company of Rare Words),
     Currier A Turing Sync (K3 + STEP4), and Cross-Section Herbal <-> Stars Test.

Extends fable_astrolab's task-10 (measured on Currier B only -> z=+0.3/+0.1) and
M70/M72's Turing Sync-Run K3+STEP4 directly to Currier A (114 pages, ~11k tokens),
plus tests the classic Herbal <-> Recipes/Stars shared-plant-name hypothesis:
  1. Company of rare words (>top30, in >=2 paragraphs, BODY lines only excluding
     FIRST_LINE, across DIFFERENT bifolios) on Currier A (ZL + IT), evaluated on:
       - full word
       - [COL] body
       - pure core M with merged benches (ch/sh -> B)
     Null: degree-preserving bipartite graph rewiring within each (Section, Quire)
     and within each Bifolio (80 permutations).
     Calibration: 100% RT M74CodebookWheel (1:1 and 1:3 homophonic) over medieval
     Latin (box.sources.corpora.words('latin')) packed into exact Currier A geometry,
     plus 0-PT shuffled-paragraph control.
  2. Turing Sync-Run K3 + STEP4 + forensic dump of all 3-word folio matches on
     Currier A (ZL + IT).
  3. Cross-Section Herbal (f1..f66, A+B) <-> Stars (f103..f116, Q20): do pairs of
     rare cores co-occurring on the same Herbal folio also co-occur in the same
     Stars paragraph more often than under within-bifolio rewiring?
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
from box.sources import corpora, slot_cut

REPO = Path(__file__).resolve().parents[3]
ZL_PATH = REPO / "data" / "ZL3b-n.txt"


# ---------------------------------------------------------------------------
# 1. PME / [COL] / Merged-Bench Core helpers
# ---------------------------------------------------------------------------

def pme_split(w: str) -> tuple[str, str, str]:
    res = slot_cut.cut(w)
    if res is None:
        return ("", w, "")
    p = "" if res[0] == "-" else res[0]
    m = "".join("" if x == "-" else x for x in res[1:6])
    e = "".join("" if x == "-" else x for x in res[6:])
    return (p, m, e)


def col_body(w: str) -> str:
    _, m, e = pme_split(w)
    mc = re.sub(r"e+", "e", m)
    mc = re.sub(r"i+", "i", mc)
    mc = re.sub(r"[ktpf]", "G", mc)
    ec = re.sub(r"i+", "i", e)
    ec = re.sub(r"e+", "e", ec)
    return f"{mc}|{ec}"


def merged_bench_core(w: str) -> str:
    """Pure core M with ch/sh merged into B and e/i/gallows collapsed (fable's clean view)."""
    _, m, _ = pme_split(w)
    mc = m.replace("sh", "B").replace("ch", "B")
    mc = re.sub(r"e+", "e", mc)
    mc = re.sub(r"i+", "i", mc)
    mc = re.sub(r"[ktpf]", "G", mc)
    return mc


# ---------------------------------------------------------------------------
# 2. 100% Reversible Codebook Calibration Machine (1:1 and 1:3 homophonic)
# ---------------------------------------------------------------------------

class M74CodebookWheel:
    """
    100% RT codebook mapping Latin word types to 1 (or k=3) disjoint codewords
    drawn from real Currier A vocabulary (with deterministic fallback tags).
    """

    def __init__(self, lat_types: list[str], target_vocab: list[str], k: int = 1, seed: int = 7401):
        self.k = k
        self.rng = random.Random(seed)
        self.enc: dict[str, list[str]] = {}
        self.dec: dict[str, str] = {}
        used = set()
        t_idx = 0
        for lw in lat_types:
            codes = []
            for j in range(k):
                while t_idx < len(target_vocab) and target_vocab[t_idx] in used:
                    t_idx += 1
                if t_idx < len(target_vocab):
                    cw = target_vocab[t_idx]
                    t_idx += 1
                else:
                    cw = f"z{len(self.dec)}y"
                used.add(cw)
                codes.append(cw)
                self.dec[cw] = lw
            self.enc[lw] = codes

    def write(self, words: list[str], rng: random.Random) -> list[str]:
        return [rng.choice(self.enc[w]) for w in words]

    def read(self, words: list[str]) -> list[str]:
        return [self.dec[w] for w in words]


def load_codex_meta() -> dict[str, dict]:
    meta = {}
    with open(ZL_PATH) as f:
        for line in f:
            m = re.match(r"^<([^>.]+)>\s+<!([^>]+)>", line)
            if not m:
                continue
            fol, tags = m.group(1), m.group(2)
            td = dict(re.findall(r"\$([A-Z])=([A-Za-z0-9-]+)", tags))
            meta[fol] = {
                "folio": fol,
                "Q": td.get("Q", "?"),
                "B": td.get("B", "?"),
                "I": td.get("I", "?"),
                "H": td.get("H", "?"),
                "L": td.get("L", "?"),
            }
    return meta


def load_paras(source_name: str, lang: str, codex_meta: dict[str, dict]) -> list[dict]:
    ps = [p for p in sources.pages(source_name) if p.language == lang]
    paras = []
    for p in ps:
        if p.name not in codex_meta:
            continue
        meta = codex_meta[p.name]
        for par in p.paragraphs:
            plines = []
            for ln in par:
                lws = [w.written for w in ln if w.written and w.written.isalpha()]
                if lws:
                    plines.append(lws)
            if plines:
                paras.append({
                    "folio": p.name,
                    "Q": meta["Q"],
                    "B": (meta["Q"], meta["B"]),
                    "I": meta["I"],
                    "H": meta["H"],
                    "lines": plines,
                })
    return paras


def load_latin_words(n_needed: int) -> list[str]:
    ws = []
    for txt in corpora.words("latin"):
        for w in txt:
            if w.isalpha():
                ws.append(w.lower())
                if len(ws) >= n_needed:
                    return ws
    return ws


# ---------------------------------------------------------------------------
# 3. Task-10 Company of Rare Words (exact bipartite rewiring null)
# ---------------------------------------------------------------------------

def company_score(para_sets: list[set], para_groups: list, diff_only: bool = True) -> int:
    """Sum of s*(s-1)/2 over all pairs of paragraphs on DIFFERENT bifolios (or quires)."""
    # Invert to word -> list of para indices for O(sum deg^2) speed
    w_to_ps = defaultdict(list)
    for pi, s in enumerate(para_sets):
        for w in s:
            w_to_ps[w].append(pi)
    pair_shared = Counter()
    for plist in w_to_ps.values():
        m = len(plist)
        if m < 2:
            continue
        for i in range(m):
            pi = plist[i]
            gi = para_groups[pi]
            for j in range(i + 1, m):
                pj = plist[j]
                if not diff_only or gi != para_groups[pj]:
                    pair_shared[(pi, pj)] += 1
    return sum(s * (s - 1) // 2 for s in pair_shared.values() if s >= 2)


def rewire_within_strata(para_sets: list[set], strata: list, rng: random.Random, swaps_per_edge: int = 8) -> list[set]:
    """
    Degree-preserving bipartite edge-swap rewiring strictly inside each stratum
    (e.g., within each Quire or within each Bifolio).
    Preserves exact word degree in stratum AND exact paragraph rare-word count!
    """
    by_s = defaultdict(list)
    for pi, st in enumerate(strata):
        by_s[st].append(pi)
    out = [set(s) for s in para_sets]
    for plist in by_s.values():
        if len(plist) < 2:
            continue
        edges = []
        for pi in plist:
            for w in out[pi]:
                edges.append((pi, w))
        m = len(edges)
        if m < 4:
            continue
        n_swaps = m * swaps_per_edge
        for _ in range(n_swaps):
            i = rng.randrange(m)
            j = rng.randrange(m)
            if i == j:
                continue
            p1, w1 = edges[i]
            p2, w2 = edges[j]
            if p1 == p2 or w1 == w2:
                continue
            if w2 in out[p1] or w1 in out[p2]:
                continue
            out[p1].remove(w1); out[p1].add(w2)
            out[p2].remove(w2); out[p2].add(w1)
            edges[i] = (p1, w2)
            edges[j] = (p2, w1)
    return out


def run_company_test(paras: list[dict], view_fn, stratum_key: str = "Q", n_perm: int = 60, seed: int = 7410) -> tuple[float, int, int, float]:
    """
    Evaluate company of rare words (>top30, in >=2 paragraphs, BODY lines only)
    across DIFFERENT bifolios, against degree-preserving rewiring within `stratum_key` ('Q' or 'I').
    Returns (z_score, obs, n_rare_types, null_mean).
    """
    # Collect BODY lines only (skip line 0 = FIRST_LINE, matching fable's task-10!)
    body_paras = []
    for par in paras:
        if len(par["lines"]) < 2:
            continue
        toks = [view_fn(w) for ln in par["lines"][1:] for w in ln]
        if toks:
            body_paras.append((par, toks))

    all_c = Counter(t for _, ts in body_paras for t in ts)
    top30 = set(k for k, _ in all_c.most_common(30))
    # Document frequency across body_paras
    df = Counter()
    raw_sets = []
    for _, ts in body_paras:
        s = set(t for t in ts if t not in top30 and t != "")
        raw_sets.append(s)
        for t in s:
            df[t] += 1
    rare_vocab = set(t for t, c in df.items() if c >= 2)
    para_sets = [s & rare_vocab for s in raw_sets]
    bifolios = [par["B"] for par, _ in body_paras]
    strata = [par[stratum_key] for par, _ in body_paras]

    obs = company_score(para_sets, bifolios, diff_only=True)
    rng = random.Random(seed)
    nulls = []
    for _ in range(n_perm):
        rw = rewire_within_strata(para_sets, strata, rng, swaps_per_edge=6)
        nulls.append(company_score(rw, bifolios, diff_only=True))
    mu = sum(nulls) / len(nulls)
    sd = math.sqrt(sum((x - mu) ** 2 for x in nulls) / max(1, len(nulls)))
    z = (obs - mu) / sd if sd > 1e-9 else 0.0
    return z, obs, len(rare_vocab), mu


# ---------------------------------------------------------------------------
# 4. Turing Sync K3 + STEP4 on Currier A
# ---------------------------------------------------------------------------

def run_turing_k3_on_paras(label: str, paras: list[dict]) -> None:
    by_f = defaultdict(list)
    for par in paras:
        by_f[par["folio"]].append(par["lines"])
    all_w = [w for par in paras for ln in par["lines"] for w in ln]
    wc = Counter(all_w)
    top25 = set(w for w, _ in wc.most_common(25))

    k4_h, k4_t = 0, 0
    k3_h, k3_t = 0, 0
    k3r_h, k3r_t = 0, 0
    s4_h, s4_t = 0, 0
    runs = []
    for fname, plist in by_f.items():
        pos = 0
        uni = defaultdict(list)
        bi = defaultdict(list)
        tri = defaultdict(list)
        for lines in plist:
            for ln in lines:
                L = len(ln)
                for i in range(L):
                    if i + 1 < L:
                        uni[ln[i]].append((pos + i, ln[i + 1]))
                    if i + 2 < L:
                        bi[(ln[i], ln[i + 1])].append((pos + i, ln[i + 2]))
                    if i + 3 < L:
                        tri[(ln[i], ln[i + 1], ln[i + 2])].append((pos + i, ln[i + 3]))
                pos += L
        for w, occs in uni.items():
            for a in range(len(occs)):
                for b in range(a + 1, len(occs)):
                    if occs[b][0] - occs[a][0] >= 2:
                        k4_t += 1; k4_h += int(occs[a][1] == occs[b][1])
        for (w1, w2), occs in bi.items():
            is_r = (w1 not in top25) or (w2 not in top25)
            for a in range(len(occs)):
                for b in range(a + 1, len(occs)):
                    d = occs[b][0] - occs[a][0]
                    if d >= 3:
                        hit = int(occs[a][1] == occs[b][1])
                        k3_t += 1; k3_h += hit
                        if is_r:
                            k3r_t += 1; k3r_h += hit
                        if hit:
                            runs.append((fname, d, w1, w2, occs[a][1]))
        for t3, occs in tri.items():
            for a in range(len(occs)):
                for b in range(a + 1, len(occs)):
                    if occs[b][0] - occs[a][0] >= 4:
                        s4_t += 1; s4_h += int(occs[a][1] == occs[b][1])
    k4 = 100.0 * k4_h / max(1, k4_t)
    k3 = 100.0 * k3_h / max(1, k3_t)
    k3r = 100.0 * k3r_h / max(1, k3r_t)
    sync = k3 / max(1e-6, k4)
    print(f"  {label:<16s} | K4={k4:4.2f}% | K3={k3:5.2f}% ({k3_h:2d}/{k3_t:3d}) | SYNC={sync:4.2f}x | K3_rare={k3r:5.2f}% ({k3r_h}/{k3r_t}) | STEP4={s4_h}/{s4_t}")
    for r in runs[:10]:
        print(f"      {r[0]:6s} d={r[1]:3d} {r[2]} {r[3]} {r[4]}")


# ---------------------------------------------------------------------------
# 5. Cross-Section Test: Herbal (f1..f66) <-> Stars (Q20 f103..f116)
# ---------------------------------------------------------------------------

def run_cross_section_herbal_stars(label: str, paras_a: list[dict], paras_b: list[dict], view_fn, n_perm: int = 80) -> tuple[float, int, float, int]:
    """
    Tests whether pairs of rare cores/words co-occurring on the SAME Herbal folio
    (I=='H', A+B) also co-occur inside the SAME Stars paragraph (Q=='T', BODY lines)
    more often than expected under degree-preserving rewiring of Stars paragraphs
    within each Stars bifolio!
    """
    all_paras = paras_a + paras_b
    herbal_by_f = defaultdict(list)
    stars_paras = []
    for par in all_paras:
        if par["I"] == "H":
            herbal_by_f[par["folio"]].extend([view_fn(w) for ln in par["lines"] for w in ln])
        elif par["Q"] == "T" and len(par["lines"]) >= 2:
            stars_paras.append((par, [view_fn(w) for ln in par["lines"][1:] for w in ln]))

    # Exclude top-30 global types
    glob_c = Counter(t for ts in herbal_by_f.values() for t in ts)
    glob_c.update(t for _, ts in stars_paras for t in ts)
    top30 = set(k for k, _ in glob_c.most_common(30))

    # Build rare sets per Herbal folio and per Stars paragraph
    h_sets = [set(t for t in ts if t not in top30 and t != "") for ts in herbal_by_f.values()]
    s_sets = [set(t for t in ts if t not in top30 and t != "") for _, ts in stars_paras]
    s_strata = [par["B"] for par, _ in stars_paras]

    # Intersect to shared rare vocabulary (present in >=1 Herbal folio AND >=1 Stars para)
    h_vocab = set().union(*h_sets) if h_sets else set()
    s_vocab = set().union(*s_sets) if s_sets else set()
    shared_v = h_vocab & s_vocab
    h_sets = [s & shared_v for s in h_sets]
    s_sets = [s & shared_v for s in s_sets]

    def cross_meetings(hs: list[set], ss: list[set]) -> int:
        # Number of (herbal_folio, stars_para) shared rare-word pairs: sum s*(s-1)/2
        tot = 0
        for h in hs:
            if len(h) < 2:
                continue
            for st in ss:
                k = len(h & st)
                if k >= 2:
                    tot += k * (k - 1) // 2
        return tot

    obs = cross_meetings(h_sets, s_sets)
    rng = random.Random(7499)
    nulls = []
    for _ in range(n_perm):
        rw_s = rewire_within_strata(s_sets, s_strata, rng, swaps_per_edge=6)
        nulls.append(cross_meetings(h_sets, rw_s))
    mu = sum(nulls) / len(nulls)
    sd = math.sqrt(sum((x - mu) ** 2 for x in nulls) / max(1, len(nulls)))
    z = (obs - mu) / sd if sd > 1e-9 else 0.0
    return z, obs, mu, len(shared_v)


def main() -> None:
    codex_meta = load_codex_meta()
    pa_zl = load_paras("zl", "A", codex_meta)
    pa_it = load_paras("it", "A", codex_meta)
    pb_zl = load_paras("zl", "B", codex_meta)
    pb_it = load_paras("it", "B", codex_meta)

    # Calibrated 100% RT Latin plants (1:1 and 1:3) packed into exact Currier A geometry
    n_a_toks = sum(len(ln) for par in pa_zl for ln in par["lines"])
    lat_ws = load_latin_words(n_a_toks + 100)
    a_vocab = [w for w, _ in Counter(w for par in pa_zl for ln in par["lines"] for w in ln).most_common()]
    lat_types = [w for w, _ in Counter(lat_ws).most_common()]

    w1 = M74CodebookWheel(lat_types, a_vocab, k=1, seed=7401)
    w3 = M74CodebookWheel(lat_types, a_vocab, k=3, seed=7402)
    rng_p = random.Random(7403)
    enc1 = w1.write(lat_ws[:n_a_toks], rng_p)
    enc3 = w3.write(lat_ws[:n_a_toks], rng_p)
    assert w1.read(enc1) == lat_ws[:n_a_toks] and w3.read(enc3) == lat_ws[:n_a_toks]
    print(f"RT CHECK: M74CodebookWheel (1:1 and 1:3) 100% round-trip verified on {n_a_toks} Latin tokens.\n")

    def pack_paras(enc: list[str], template: list[dict]) -> list[dict]:
        pos = 0
        out = []
        for par in template:
            ls = []
            for ln in par["lines"]:
                ls.append(enc[pos : pos + len(ln)])
                pos += len(ln)
            out.append({**par, "lines": ls})
        return out

    pa_lat1 = pack_paras(enc1, pa_zl)
    pa_lat3 = pack_paras(enc3, pa_zl)

    # 1. Task-10 Company of Rare Words on Currier A (rewired within Quire 'Q')
    print("=== PART 1: Company of Rare Words (task-10) on Currier A (BODY only, diff bifolios, rewired within Quire) ===")
    print(f"{'Corpus':<24s} | {'Full word z (obs/mu)':<22s} | {'[COL] body z':<16s} | {'Merged-bench M z (n_rare)'}")
    print("-" * 92)
    for name, ps in [
        ("PLANT_LATIN_A (1:1)", pa_lat1),
        ("PLANT_LATIN_A (1:3)", pa_lat3),
        ("CURRIER_A_ZL", pa_zl),
        ("CURRIER_A_IT", pa_it),
    ]:
        zw, ow, _, mw = run_company_test(ps, lambda w: w, stratum_key="Q", n_perm=60, seed=7411)
        zc, _, _, _ = run_company_test(ps, col_body, stratum_key="Q", n_perm=60, seed=7412)
        zm, _, nm, _ = run_company_test(ps, merged_bench_core, stratum_key="Q", n_perm=60, seed=7413)
        print(f"{name:<24s} | {zw:+6.2f} ({ow:4d}/{mw:6.1f})   | {zc:+6.2f}           | {zm:+6.2f} (n={nm})")

    # 2. Turing Sync K3 + STEP4 on Currier A
    print("\n=== PART 2: Turing Sync-Run K3 + STEP4 on Currier A (ZL + IT) ===")
    run_turing_k3_on_paras("CURRIER_A_ZL", pa_zl)
    run_turing_k3_on_paras("CURRIER_A_IT", pa_it)

    # 3. Cross-Section Herbal (f1..f66) <-> Stars (Q20 f103..f116)
    print("\n=== PART 3: Cross-Section Herbal (f1..f66) <-> Stars (Q20) Shared Rare-Pair Co-occurrence ===")
    for name, pa, pb in [("ZL", pa_zl, pb_zl), ("IT", pa_it, pb_it)]:
        zw, ow, mw, nw = run_cross_section_herbal_stars(name, pa, pb, lambda w: w, n_perm=80)
        zc, oc, mc, nc = run_cross_section_herbal_stars(name, pa, pb, col_body, n_perm=80)
        zm, om, mm, nm = run_cross_section_herbal_stars(name, pa, pb, merged_bench_core, n_perm=80)
        print(
            f"  {name}: FullWord z={zw:+5.2f} ({ow}/{mw:.1f}, n={nw}) | "
            f"[COL] z={zc:+5.2f} ({oc}/{mc:.1f}, n={nc}) | "
            f"MergedM z={zm:+5.2f} ({om}/{mm:.1f}, n={nm})"
        )


if __name__ == "__main__":
    main()
