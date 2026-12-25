"""
Astrolab Machine 33 (M33): Homophonic 4-Quadrant Syllabic Wheel (`f57v` 4x17 Geometry + Hand Inertia `B3`)
and the `C8`/`F5` Variant-Collapse Unmasking Test on Currier B (ZL & IT).

Follows directly from M31's granularity discovery:
- Among 0/1-step word-internal models over real medieval Latin, 2-3 continuous chars (`G1`) overshot
  cross-word MI by 3-8x, 1 whole Latin word (`G3`) undershot by 5.5x, and ONLY 1 Latin syllable (`G2`)
  hit `ratio = 0.140`, `E->E1/E2 = +43.6/+11.6`, and `AA 0.76% < ABA 0.92%` — while breaking on
  `M->M|E` (`+206` vs `+15-31`) and `TTR1k` (`0.188` vs `0.445`).

M33 runs the exact forward + inverse acid test:
1. Forward (3 strictly reversible codecs over real medieval Latin syllables, 100% round-trip verified):
   - `SYL_1_FIXED`: 1 fixed `(M, E)` per Latin `(onset, rhyme)` + visible `P` seam wrapper.
   - `SYL_2_4QUAD_M`: `f57v`-style 4-quadrant homophonic `M`-cores (each onset has 4 distinct Voynich
     core spellings chosen with hand inertia `B3`, `p_stay=0.65`) — 100% lossless decoding back to
     canonical `(onset, rhyme)`!
   - `SYL_3_4QUAD_ME`: 4-quadrant homophonic variants on BOTH `M` and `E` (`k/t`, `ch/sh`, `e/ee`,
     `ain/aiin`, `ol/al`, `ar/or`) + folio-level quadrant weather (`H5`) + hand inertia (`B3`).
   Compare ALL THREE against real Currier B (`ZL`, `IT`, clean `f66r+f85r1`) on:
   - `ME`, `E->M|(folio,P)`, `M->M|(folio,E)`, `E->E1/E2`, `ratio`, `TTR1k`, `AA%`, `ABA%`, AND
   - **`F5` repeated adjacent word-pair rate** (`%` of adjacent bigrams `(w_t, w_{t+1})` that recur `>=2`
     times in a 1,000-word window, AND total bigram repeat rate across 5,000 words!).
2. Inverse (`C8` Variant-Collapse Unmasking Test):
   - Apply the EXACT SAME canonical Voynich variant merger (`k/t->K`, `p/f->P`, `ch/sh->CH`,
     `cXh->CXH`, `ee+->e`, `aiin->ain`, `ol/al->OL`, `ar/or->AR`, strip contextual `P`) to BOTH:
     (a) our planted homophonic Latin-syllable streams (`SYL_2`, `SYL_3`), and
     (b) REAL Currier B (`ZL` & `IT`)!
   - If Currier B were a homophonic syllabic cipher hiding behind `B1`/`e`/`i`/`a-o` spelling variants,
     collapsing those variants MUST unmask the hidden syllabic `M->M|E` spike and `F5` bigram repeats
     just as it does on `SYL_2` and `SYL_3`!
"""

from __future__ import annotations

import math
import random
import re
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

LAB_ROOT = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
sys.path.insert(0, str(LAB_ROOT))
import harness  # noqa: E402

harness.attach_voynich_box()
from box import sources  # noqa: E402


def split_pme(word: str) -> tuple[str, str, str]:
    p = "_"
    rest = word
    for pref in ("qol", "qor", "qo", "sol", "sor", "q", "o", "d", "y", "s", "l"):
        if pref == "s" and rest.startswith("sh"):
            continue
        if rest.startswith(pref) and len(rest) > len(pref):
            p = pref
            rest = rest[len(pref) :]
            break
    e = "_"
    m = rest
    m_end = re.search(r"(e*(?:edy|dy|ey|y|aiin|ain|iin|in|ol|al|ar|or|am|om|m|n|r|l|s))$", rest)
    if m_end and m_end.start() > 0:
        m = rest[: m_end.start()]
        e = m_end.group(1)
    elif m_end:
        m = "_"
        e = m_end.group(1)
    return (p, m or "_", e or "_")


def collapse_b1_word(word: str) -> str:
    """
    Standard Currier B variant collapse (`B1` + `e`-run + `i`-strokes + `o/a` ending merger):
    strips contextual `P`, merges `k/t->K`, `p/f->P`, `ckh/cth/cph/cfh->CXH`, `ch/sh->CH`,
    `e+->e`, `i+->i`, `ol/al->OL`, `ar/or->AR`.
    """
    _, m, e = split_pme(word)
    mc = re.sub(r"c[tkpf]h", "CXH", m)
    mc = mc.replace("sh", "CH").replace("ch", "CH")
    mc = mc.replace("t", "K").replace("k", "K").replace("f", "P").replace("p", "P")
    ec = re.sub(r"e+", "e", e)
    ec = re.sub(r"i+", "i", ec)
    ec = ec.replace("al", "OL").replace("ol", "OL").replace("ar", "AR").replace("or", "AR")
    return f"{mc}|{ec}"


def mutual_info(pairs: list[tuple[str, str]]) -> float:
    n = len(pairs)
    if n == 0:
        return 0.0
    cxy = Counter(pairs)
    cx = Counter(x for x, _ in pairs)
    cy = Counter(y for _, y in pairs)
    return sum((c / n) * math.log2((c * n) / (cx[x] * cy[y])) for (x, y), c in cxy.items())


def cond_mi_excess(
    triples: list[tuple[str, str, str]], rng: random.Random, n_shuf: int = 50
) -> tuple[float, float]:
    by_z: dict[str, list[tuple[str, str]]] = defaultdict(list)
    for x, y, z in triples:
        by_z[z].append((x, y))
    n = max(1, len(triples))
    obs = sum((len(g) / n) * mutual_info(g) for g in by_z.values()) * 1000.0
    z_lists = [([x for x, _ in g], [y for _, y in g], len(g) / n) for g in by_z.values() if len(g) >= 2]
    shufs = []
    for _ in range(n_shuf):
        tot = 0.0
        for xs, ys, wt in z_lists:
            yc = list(ys)
            rng.shuffle(yc)
            tot += wt * mutual_info(list(zip(xs, yc)))
        shufs.append(tot * 1000.0)
    return obs - (sum(shufs) / n_shuf), obs


def bucket_top(items: list[str], k: int = 16) -> dict[str, str]:
    top = {w for w, _ in Counter(items).most_common(k)}
    return {w: (w if w in top else "_OTH_") for w in set(items)}


def f5_repeated_bigram_stats(words: list[str], window: int = 5000) -> tuple[float, float]:
    """
    Measure `F5` repeated adjacent word pairs `(w_t, w_{t+1})` on a fixed-size `window` slice
    (matched across all corpora so corpus size NEVER biases repeat rates!):
    - `rep_token_pct`: % of bigrams `(w_t, w_{t+1})` whose pair appears >=2 times in the window.
    - `rep_unique_pct`: % of unique bigram types that appear >=2 times.
    """
    sub = words[:window]
    bgs = list(zip(sub, sub[1:]))
    cnt = Counter(bgs)
    n_tok = max(1, len(bgs))
    n_typ = max(1, len(cnt))
    rep_tok = sum(c for c in cnt.values() if c >= 2)
    rep_typ = sum(1 for c in cnt.values() if c >= 2)
    return 100.0 * rep_tok / n_tok, 100.0 * rep_typ / n_typ


class HomophonicSyllableWheel:
    """
    Strictly reversible 4-quadrant homophonic syllabic wheel (`f57v` 4x17 geometry):
    - Maps `(onset_idx in 0..16, rhyme_idx in 0..16)` into a Voynich word `P_t + M(onset, q) + E(rhyme, q)`.
    - `mode`:
      - `FIXED`: 1 fixed `M` and `E` per index (baseline M31 `G2`).
      - `HOMO_M`: 4 distinct `M` variants per onset across quadrants (disjoint across all 17 onsets -> 100% lossless decode!),
        chosen with hand inertia `p_stay = 0.65`.
      - `HOMO_ME`: BOTH `M` (4 variants) and `E` (2 variants: `e/ee`, `ain/aiin`, `ol/al`, `ar/or`) vary by quadrant
        with folio-level quadrant weather (`H5`) + hand inertia (`B3`), still 100% strictly reversible!
    """

    # 17 onsets x 4 quadrant homophones (all 68 M-strings strictly distinct so decode is 100% bijective!)
    # Uses realistic Voynich `B1`-like core families (`k/t`, `ch/sh`, `ckh/cth`, `p/f`, `lk/lt`, `d/r/s/l`!)
    M_4Q = [
        ("k", "t", "lk", "lt"),
        ("ch", "sh", "lch", "lsh"),
        ("ckh", "cth", "cph", "cfh"),
        ("p", "f", "lp", "lf"),
        ("d", "ld", "kd", "td"),
        ("r", "lr", "kr", "tr"),
        ("s", "ls", "ks", "ts"),
        ("l", "ll", "kl", "tl"),
        ("chd", "shd", "chk", "shk"),
        ("cht", "sht", "chp", "shp"),
        ("ck", "ct", "cp", "cf"),
        ("dk", "dt", "rk", "rt"),
        ("sk", "st", "pk", "pt"),
        ("kch", "tch", "ksh", "tsh"),
        ("lck", "lct", "lcp", "lcf"),
        ("dch", "dsh", "rch", "rsh"),
        ("sch", "ssh", "pch", "psh"),
    ]
    # 17 rhymes x 2 spelling variants (ALL start with a vowel {e,o,a,i,y} while M_4Q has ZERO vowels ->
    # mathematically unambiguous M|E split for 100% of pairs!)
    E_2V = [
        ("edy", "eedy"),
        ("ody", "eody"),
        ("ey", "eey"),
        ("y", "yy"),
        ("ain", "aiin"),
        ("in", "iin"),
        ("ol", "al"),
        ("or", "ar"),
        ("am", "om"),
        ("an", "on"),
        ("os", "as"),
        ("od", "ad"),
        ("o", "a"),
        ("e", "ee"),
        ("air", "aiir"),
        ("ail", "aiil"),
        ("eod", "eeod"),
    ]

    def __init__(self, mode: str = "HOMO_M", p_stay: float = 0.65, seed: int = 2026) -> None:
        assert mode in ("FIXED", "HOMO_M", "HOMO_ME")
        self.mode = mode
        self.p_stay = p_stay
        self.rng = random.Random(seed)
        self.m_inv: dict[str, int] = {}
        for i, tup in enumerate(self.M_4Q):
            for s in tup:
                assert s not in self.m_inv, f"M collision: {s}"
                self.m_inv[s] = i
        self.e_inv: dict[str, int] = {}
        for i, tup in enumerate(self.E_2V):
            for s in tup:
                assert s not in self.e_inv, f"E collision: {s}"
                self.e_inv[s] = i
        self.e_sorted = sorted(self.e_inv.keys(), key=len, reverse=True)

    def write(self, pairs: list[tuple[int, int]], folio_len: int = 270) -> list[str]:
        out: list[str] = []
        q = 0
        prev_y = False
        prev_sh = False
        folio_weights = [1.0, 1.0, 1.0, 1.0]
        for idx, (mi, ei) in enumerate(pairs):
            if idx % folio_len == 0:
                # Folio-level weather (`H5`): each sheet favors 1-2 quadrants
                if self.mode == "HOMO_ME":
                    fav = (idx // folio_len) % 4
                    folio_weights = [3.0 if j == fav else 1.0 for j in range(4)]
                else:
                    folio_weights = [1.0, 1.0, 1.0, 1.0]
            if self.mode == "FIXED":
                q = 0
            else:
                if self.rng.random() > self.p_stay:
                    q = self.rng.choices(range(4), weights=folio_weights, k=1)[0]
            m_str = self.M_4Q[mi][q]
            e_v = (q % 2) if self.mode == "HOMO_ME" else 0
            e_str = self.E_2V[ei][e_v]
            # 1-step visible seam wrapper `P_t` (never breaks decode!)
            if m_str[0] in ("k", "t"):
                p_str = "qo" if (prev_y or prev_sh) else "o"
            elif m_str[0] == "l":
                p_str = "qo" if (prev_y or prev_sh) else ""
            else:
                p_str = ""
            w = p_str + m_str + e_str
            out.append(w)
            prev_y = e_str.endswith("y")
            prev_sh = "sh" in m_str
        return out

    def read(self, words: list[str]) -> list[tuple[int, int]]:
        out: list[tuple[int, int]] = []
        for w in words:
            body = w
            if body.startswith("qo"):
                body = body[2:]
            elif body.startswith("o") and len(body) > 1 and body[1] in ("k", "t"):
                body = body[1:]
            hit = None
            for es in self.e_sorted:
                if body.endswith(es) and len(body) > len(es):
                    ms = body[: -len(es)]
                    if ms in self.m_inv:
                        hit = (self.m_inv[ms], self.e_inv[es])
                        break
            assert hit is not None, f"Decode failed on {w!r}"
            out.append(hit)
        return out


def load_latin_syllables(max_syls: int = 8500) -> list[tuple[int, int]]:
    vowels = set("aeiouy")
    raw_words = []
    for t in sources.corpora.texts("latin"):
        txt = t.path.read_text(encoding="utf-8", errors="ignore")
        for tok in re.findall(r"[a-zA-Z]+", txt.lower()):
            if len(tok) >= 2:
                raw_words.append(tok)
                if len(raw_words) >= 5500:
                    break
        if len(raw_words) >= 5500:
            break
    syls: list[tuple[str, str]] = []
    for w in raw_words:
        i = 0
        n = len(w)
        while i < n:
            on = ""
            while i < n and w[i] not in vowels:
                on += w[i]
                i += 1
            rh = ""
            while i < n and w[i] in vowels:
                rh += w[i]
                i += 1
            while i < n and w[i] not in vowels:
                if i + 1 < n and w[i + 1] in vowels:
                    break
                rh += w[i]
                i += 1
            if on or rh:
                syls.append((on or "_", rh or "_"))
                if len(syls) >= max_syls:
                    break
        if len(syls) >= max_syls:
            break
    top_on = {k: i for i, (k, _) in enumerate(Counter(a for a, _ in syls).most_common(16))}
    top_rh = {k: i for i, (k, _) in enumerate(Counter(b for _, b in syls).most_common(16))}
    return [(top_on.get(a, 16), top_rh.get(b, 16)) for a, b in syls]


def chunk_folio_lines(words: list[str], line_len: int = 9, lines_per_folio: int = 30) -> list[tuple[str, list[str]]]:
    out = []
    lidx = 0
    for i in range(0, len(words), line_len):
        ch = words[i : i + line_len]
        if len(ch) >= 3:
            out.append((f"p{lidx // lines_per_folio:02d}", ch))
            lidx += 1
    return out


def eval_suite(
    name: str,
    folio_lines: list[tuple[str, list[str]]],
    rng: random.Random,
    collapsed: bool = False,
) -> dict[str, float]:
    """
    Evaluate all key signatures (`ME`, `E->M|(folio,P)`, `M->M|(folio,E)`, `ratio`, `TTR1k`,
    `AA%`, `ABA%`, AND `F5` repeated adjacent bigrams over a matched 5,000-word window!).
    If `collapsed=True`, first collapses all `B1` + `e/i/ol-al/ar-or` variants and strips `P`!
    """
    all_p, all_m, all_e = [], [], []
    parsed = []
    flat_words: list[str] = []
    for fn, ws in folio_lines:
        pl = []
        for w in ws:
            if collapsed:
                cw = collapse_b1_word(w)
                m, e = cw.split("|", 1)
                p = "_"
                tok = cw
            else:
                p, m, e = split_pme(w)
                tok = w
            all_p.append(p)
            all_m.append(m)
            all_e.append(e)
            pl.append((tok, p, m, e))
            flat_words.append(tok)
        parsed.append((fn, pl))

    mm = bucket_top(all_m, 16)
    me = bucket_top(all_e, 16)
    mp = bucket_top(all_p, 10)

    t_me, t_em, t_mm = [], [], []
    aa_h = aa_n = aba_h = aba_n = 0
    for fn, pl in parsed:
        for i, (tok, p, m, e) in enumerate(pl):
            bm, be = mm[m], me[e]
            t_me.append((bm, be, "ALL"))
            if i + 1 < len(pl):
                tok2, p2, m2, _ = pl[i + 1]
                t_em.append((be, mm[m2], f"{fn}|{mp[p2]}"))
                t_mm.append((bm, mm[m2], f"{fn}|{be}"))
                aa_n += 1
                aa_h += int(tok == tok2)
            if i + 2 < len(pl):
                aba_n += 1
                aba_h += int(tok == pl[i + 2][0])

    me_net, _ = cond_mi_excess(t_me, rng, n_shuf=25)
    em_net, _ = cond_mi_excess(t_em, rng, n_shuf=40)
    mm_net, _ = cond_mi_excess(t_mm, rng, n_shuf=40)
    ratio = em_net / max(1.0, me_net)
    ttr = len(set(flat_words[:1000])) / max(1, min(1000, len(flat_words)))
    f5_tok, f5_typ = f5_repeated_bigram_stats(flat_words, window=5000)

    print(
        f"  {name:<26} | ME={me_net:6.1f} | E->M|fP={em_net:+5.1f} | M->M|fE={mm_net:+6.1f} | "
        f"rat={ratio:+.3f} | TTR={ttr:.3f} | AA={100*aa_h/max(1,aa_n):.2f}% ABA={100*aba_h/max(1,aba_n):.2f}% | "
        f"F5_rep={f5_tok:5.1f}% (typ={f5_typ:4.1f}%)"
    )
    return {
        "me": me_net,
        "em": em_net,
        "mm": mm_net,
        "ratio": ratio,
        "ttr": ttr,
        "f5_tok": f5_tok,
    }


def main() -> None:
    t0 = time.time()
    rng = random.Random(20261233)
    zl = harness.load_b("zl")
    it = harness.load_b("it")
    zl_fl = [(fn, list(ln.words)) for fn, ps in sorted(zl.items()) for p in ps for ln in p]
    it_fl = [(fn, list(ln.words)) for fn, ps in sorted(it.items()) for p in ps for ln in p]

    syl_pairs = load_latin_syllables(8500)
    w_fix = HomophonicSyllableWheel("FIXED", p_stay=1.0, seed=1)
    w_hm = HomophonicSyllableWheel("HOMO_M", p_stay=0.65, seed=2)
    w_hme = HomophonicSyllableWheel("HOMO_ME", p_stay=0.65, seed=3)

    s_fix = w_fix.write(syl_pairs)
    s_hm = w_hm.write(syl_pairs)
    s_hme = w_hme.write(syl_pairs)
    assert w_fix.read(s_fix) == syl_pairs, "SYL_1_FIXED RT failed"
    assert w_hm.read(s_hm) == syl_pairs, "SYL_2_4QUAD_M RT failed"
    assert w_hme.read(s_hme) == syl_pairs, "SYL_3_4QUAD_ME RT failed"

    print("=== M33: 4-QUADRANT HOMOPHONIC SYLLABIC WHEEL (`f57v` 4x17 + `B3` INERTIA) & `C8`/`F5` UNMASKING ===")
    print(f"  ALL 3 SYLLABIC WHEELS ROUND-TRIP: 100.0% PASS ({len(syl_pairs)}/{len(syl_pairs)} Latin syllables each!)")

    print("\n  PART 1: SURFACE TEXT (BEFORE variant collapse; F5 measured on matched 5,000-word window):")
    print("  " + "-" * 118)
    r_zl = eval_suite("REAL Currier B (ZL)", zl_fl, rng, collapsed=False)
    r_it = eval_suite("REAL Currier B (IT)", it_fl, rng, collapsed=False)
    print("  " + "-" * 118)
    eval_suite("SYL_1_FIXED (17x17)", chunk_folio_lines(s_fix), rng, collapsed=False)
    eval_suite("SYL_2_4QUAD_M (4q M, B3)", chunk_folio_lines(s_hm), rng, collapsed=False)
    eval_suite("SYL_3_4QUAD_ME (4q ME+H5)", chunk_folio_lines(s_hme), rng, collapsed=False)

    print("\n  PART 2: AFTER `C8` VARIANT COLLAPSE (`k/t, ch/sh, cXh, p/f, ee->e, aiin->ain, ol/al, ar/or`, strip `P`):")
    print("  " + "-" * 118)
    c_zl = eval_suite("REAL Currier B (ZL) [COL]", zl_fl, rng, collapsed=True)
    c_it = eval_suite("REAL Currier B (IT) [COL]", it_fl, rng, collapsed=True)
    print("  " + "-" * 118)
    c_fix = eval_suite("SYL_1_FIXED         [COL]", chunk_folio_lines(s_fix), rng, collapsed=True)
    c_hm = eval_suite("SYL_2_4QUAD_M       [COL]", chunk_folio_lines(s_hm), rng, collapsed=True)
    c_hme = eval_suite("SYL_3_4QUAD_ME      [COL]", chunk_folio_lines(s_hme), rng, collapsed=True)

    print("\n  UNMASKING DELTA (COLLAPSED minus SURFACE):")
    print(f"    REAL ZL        : ΔM->M|fE={c_zl['mm']-r_zl['mm']:+6.1f} mbit, ΔF5_rep={c_zl['f5_tok']-r_zl['f5_tok']:+5.1f} pp (final F5={c_zl['f5_tok']:5.1f}%)")
    print(f"    REAL IT        : ΔM->M|fE={c_it['mm']-r_it['mm']:+6.1f} mbit, ΔF5_rep={c_it['f5_tok']-r_it['f5_tok']:+5.1f} pp (final F5={c_it['f5_tok']:5.1f}%)")
    print(f"    SYL_2_4QUAD_M  : final M->M|fE={c_hm['mm']:+6.1f} mbit, final F5_rep={c_hm['f5_tok']:5.1f}%")
    print(f"    SYL_3_4QUAD_ME : final M->M|fE={c_hme['mm']:+6.1f} mbit, final F5_rep={c_hme['f5_tok']:5.1f}%")

    print(f"\nElapsed: {time.time() - t0:.2f}s")


if __name__ == "__main__":
    main()
