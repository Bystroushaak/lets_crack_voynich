#!/usr/bin/env python3
"""
W7.SOURCES.01 -- Reading sensitivity of the newest structural claims (I680, I681, I682, I683, I684, I686)
and of ambivalent-sign dependent measurements.

Question: Do the newest structural claims change verdict when the manuscript is re-read with Takahashi's IT
transcription, with canon_alphabet.unit_readings(rs_hook=True), with bench='mark', or with p/f merged?
And which ZL-vs-IT/REVA word disagreements are candidates for new eva-error entries (to be checked on the scan)?

Measure: recomputed effect and z under REVA (default), ZL, IT and the three alphabet switches for:
  I686  core (gallows or bench) lost at line end / first in line / paragraph end (same-length deal from inside);
  I682  one-wayness of the table of consecutive line starts inside a paragraph (dealt-inside and dealt-by-rank nulls);
  I680  within-line fixed-effect OLS of t/(k+t) and has_ee on earlier gallows words (lab m62 code, ZL/IT/REVA,
        plus a unit-based variant across the alphabet switches);
  I684  extra sign at line start when the base starts like the line above (ZL starts.tsv recount, plus profile
        variants and an IT/REVA spelling proxy; the extra-sign annotation itself is ZL-only);
  I681, I683: static reading-layer analysis (EVA-string based measures are invariant to alphabet switches; word
        identity preservation for rare-word graph of I683).
  Inventory: words/units changed by each reading and alphabet profile; ZL-vs-IT/REVA disagreement candidates.

Null: each claim's own structure-preserving null, same code under each reading.
Control: planted/no-effect checks before manuscript numbers: I686 core-loss plant vs unmodified sample; I682
hidden-ring walk plants (strength 0.25 and 0.1); I680 synthetic gallows-clock plant vs constant-rate negative;
I684 ZL recount must reproduce the fact direction before profile variants are read.

Pre-registration: voynich-ledger/logs/W7.SOURCES.01/prereg.json (written before this script was run).

Run from the repo root (or data/ with PYTHONPATH=../scripts):
  PYTHONPATH=scripts .venv/bin/python3 data/results/2026-12-27_w7_reading_sensitivity/reading_sensitivity.py
"""
from __future__ import annotations

import csv
import importlib.util
import json
import random
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
sys.path.insert(0, str(REPO / "scripts"))

from box import sources  # noqa: E402

SEED = 7
DEALS = 300
LANG_MAIN = "B"

TOKEN = re.compile(r"c[ktpf]h|ch|sh|[a-z]")
CORE_RE = re.compile(r"(?:c[ktpf]h|[cs]h|[ktpf])+")
GALLOWS_UNITS = {"k", "t", "p", "f"}
BENCH_UNITS = {"ch", "sh", "cth", "ckh", "cph", "cfh", "ck", "ct", "cp", "cf"}

READINGS = (("remotefox", "REVA"), ("zl", "ZL"), ("it", "IT"))
ALPHABETS = (
    ("canon", sources.CANON),
    ("rs_hook", sources.RS_HOOK),
    ("merge_pf", sources.Alphabet(merge_pf=True)),
    ("bench_mark", sources.Alphabet(bench="mark")),
)
RESULTS: dict = {}


def canon_units(word) -> tuple[str, ...]:
    """Canonical (first-alternative) unit sequence of a Word, flattened."""
    return tuple(x for u in word.units for x in u[0])


def pct(x: float) -> str:
    return f"{x:6.2f}"


# ---------------------------------------------------------------------------
# 0. Reading / profile inventory and disagreement candidates
# ---------------------------------------------------------------------------

def reading_maps(reading: str) -> dict[tuple, object]:
    out = {}
    for p in sources.pages(reading, kind="P"):
        for w in p.words():
            if w.written and w.written.isalpha():
                out[(w.page, w.locus, w.index)] = w
    return out


def norm_rs(s: str) -> str:
    return s.translate(str.maketrans("rs", "xx"))


def rare_categories(w: str) -> list[str]:
    cats = []
    if "j" in w:
        cats.append("j")
    if "I" in w:
        cats.append("I")
    if "g" in w:
        cats.append("g")
    if "b" in w:
        cats.append("b")
    if "u" in w:
        cats.append("u")
    if "z" in w:
        cats.append("z")
    rest = re.sub(r"c[ktpf]h|[cs]h", "", w)
    if "h" in rest:
        cats.append("lone_h")
    if "c" in rest:
        cats.append("bare_c")
    return cats


def inventory() -> None:
    print("=" * 100)
    print("0. READING AND ALPHABET-PROFILE INVENTORY (paragraph text kind=P, box.sources)")
    print("=" * 100)
    summary = {}
    maps = {}
    for rd, label in READINGS:
        pages = list(sources.pages(rd, kind="P"))
        ws = [w for p in pages for w in p.words() if w.written and w.written.isalpha()]
        hands = Counter(w.hand for w in ws)
        rec = {
            "pages": len(pages),
            "words": len(ws),
            "types": len({w.written for w in ws}),
            "hands": dict(sorted(hands.items())),
        }
        summary[label] = rec
        maps[label] = reading_maps(rd)
        print(
            f"  {label:4s}: pages {rec['pages']:3d}  words {rec['words']:6d}  distinct written words {rec['types']:5d}  "
            f"hands {rec['hands']}"
        )
    # ZL rare-letter occurrences (paragraph text)
    zl_words = [w.written for w in maps["ZL"].values()]
    rare_counts = Counter(c for w in zl_words for c in rare_categories(w))
    print(f"  ZL words containing rare/contested signs (categories overlap): {dict(rare_counts)}")

    # aligned word comparisons
    pairs = (("REVA", "ZL"), ("REVA", "IT"), ("ZL", "IT"))
    diffs = {}
    for a, b in pairs:
        ma, mb = maps[a], maps[b]
        common = sorted(set(ma) & set(mb))
        diff = [k for k in common if ma[k].written != mb[k].written]
        cls = Counter()
        ex = defaultdict(list)
        for k in diff:
            wa, wb = ma[k].written, mb[k].written
            if norm_rs(wa) == norm_rs(wb):
                c = "r/s_swap"
            elif rare_categories(wa) or rare_categories(wb):
                c = "zl_rare_letter"
            else:
                c = "other"
            cls[c] += 1
            if len(ex[c]) < 12:
                loc = f"{k[0]}.{k[1].split('.')[-1]}#{k[2]}"
                ex[c].append({"locus": loc, "a": wa, "b": wb})
        rec = {
            "only_a": len(set(ma) - set(mb)),
            "only_b": len(set(mb) - set(ma)),
            "common": len(common),
            "diff": len(diff),
            "diff_pct": round(100 * len(diff) / max(1, len(common)), 2),
            "classes": dict(cls),
            "examples": dict(ex),
        }
        diffs[f"{a}_vs_{b}"] = rec
        print(
            f"  {a} vs {b}: common {len(common):6d}  differing words {len(diff):5d} ({rec['diff_pct']:5.2f}%)  "
            f"only {a} {rec['only_a']}  only {b} {rec['only_b']}  classes {dict(cls)}"
        )
        for c in ("r/s_swap", "zl_rare_letter", "other"):
            if ex[c]:
                print(f"      {c} examples: " + "; ".join(f"{e['locus']} {e['a']}->{e['b']}" for e in ex[c][:5]))

    # word_readings.tsv
    wr_lines = [ln for ln in open(REPO / "data/remotefox_word_readings.tsv", encoding="utf-8") if not ln.startswith("#")]
    wr = list(csv.DictReader(wr_lines, delimiter="\t"))
    wr = [r for r in wr if r.get("locus") and r.get("zl")]
    agree = {"rows": len(wr), "located": 0, "reva_differs_from_zl": 0, "reva_equals_it": 0, "zl_equals_it": 0}
    for r in wr:
        loc = r["locus"]
        page = loc.split(".")[0]
        for k, wz in maps["ZL"].items():
            if k[0] != page or k[1] != loc or wz.written != r["zl"]:
                continue
            wi, wr_ = maps["IT"].get(k), maps["REVA"].get(k)
            if not (wi and wr_):
                continue
            agree["located"] += 1
            agree["reva_differs_from_zl"] += wr_.written != wz.written
            agree["reva_equals_it"] += wr_.written == wi.written
            agree["zl_equals_it"] += wz.written == wi.written
            break
    print(f"  remotefox_word_readings.tsv: {agree['rows']} rows, located {agree['located']}, "
          f"REVA differs from ZL at {agree['reva_differs_from_zl']}, "
          f"REVA equals IT at {agree['reva_equals_it']}, ZL equals IT at {agree['zl_equals_it']}")

    # Alphabet profile inventory on REVA
    pages_c = list(sources.pages("remotefox", kind="P"))
    canon_u = {}
    for p in pages_c:
        for w in p.words():
            if w.written and w.written.isalpha():
                canon_u[(w.page, w.locus, w.index)] = canon_units(w)
    prof = {}
    for name, alphabet in ALPHABETS[1:]:
        pages = list(sources.pages("remotefox", kind="P", alphabet=alphabet))
        changed = multi = amb_slots = total = 0
        changed_units = Counter()
        ex = []
        for p in pages:
            for w in p.words():
                if not (w.written and w.written.isalpha()):
                    continue
                total += 1
                k = (w.page, w.locus, w.index)
                u = canon_units(w)
                if k in canon_u and u != canon_u[k]:
                    changed += 1
                    if len(ex) < 8:
                        ex.append({"locus": f"{w.page}.{w.locus.split('.')[-1]}#{w.index}",
                                   "written": w.written, "canon": list(canon_u[k]), "profile": list(u)})
                    ca, cb = Counter(canon_u[k]), Counter(u)
                    for a in (ca - cb):
                        changed_units[f"-{a}"] += (ca - cb)[a]
                    for b in (cb - ca):
                        changed_units[f"+{b}"] += (cb - ca)[b]
                alts = [x for x in w.units if len(x) > 1]
                if alts or len(w.readings()) > 1:
                    multi += 1
                    amb_slots += len(alts)
        prof[name] = {
            "words": total, "canonical_units_changed": changed,
            "words_with_alternative_readings": multi, "ambiguous_unit_slots": amb_slots,
            "changed_unit_kinds": dict(changed_units.most_common(10)), "examples": ex,
        }
        print(
            f"  profile {name:10s}: canonical units changed in {changed:5d}/{total} words ({100*changed/total:4.2f}%), "
            f"words with >1 reading {multi:5d}, ambiguous unit slots {amb_slots:5d}, kinds {dict(changed_units.most_common(5))}"
        )
        for e in ex[:3]:
            print(f"      e.g. {e['locus']} {e['written']}: {e['canon']} -> {e['profile']}")

    RESULTS["inventory"] = {"readings": summary, "rare_zl_categories": dict(rare_counts),
                            "aligned": diffs, "word_readings": agree, "profiles": prof}


# ---------------------------------------------------------------------------
# 1. I686 core at stops
# ---------------------------------------------------------------------------

def places_core(reading: str, alphabet, language: str) -> dict[str, list]:
    places = defaultdict(list)
    for page in sources.pages(reading, kind="P", alphabet=alphabet):
        if page.language != language:
            continue
        for par in page.paragraphs:
            for no, line in enumerate(par):
                ws = [w for w in line if w.written and w.written.isalpha()]
                pieces = [[w for w in ws if w.part == part] for part in sorted({w.part for w in ws})]
                if len(pieces) > 1:
                    for piece in pieces[:-1]:
                        if len(piece) >= 2:
                            places["before a drawing"].append(piece[-1])
                    for piece in pieces[1:]:
                        if len(piece) >= 2:
                            places["after a drawing"].append(piece[0])
                    continue
                if not pieces or len(pieces[0]) < 4:
                    continue
                ws = pieces[0]
                places["inside"].extend(ws[1:-1])
                if no:
                    places["first of a line"].append(ws[0])
                if no < len(par) - 1:
                    places["last but one"].append(ws[-2])
                    places["last of a line"].append(ws[-1])
                else:
                    places["last of a paragraph"].append(ws[-1])
    return places


def core_flag_written(w) -> int:
    return 1 if CORE_RE.search(w.written) else 0


def core_flag_units(w) -> int:
    return 1 if any(u in GALLOWS_UNITS or u in BENCH_UNITS or u == "^" for u in canon_units(w)) else 0


def hyper_sum(groups: list[tuple[int, int, int]], rng, deals: int) -> np.ndarray:
    """Same-length deal: for each (good, bad, k) draw hypergeometric and sum.
    If the place has a length group with fewer pool words than k, sample the whole pool (k_eff = pool)."""
    total = np.zeros(deals, dtype=np.int64)
    for good, bad, k in groups:
        pool = good + bad
        if k > 0 and pool > 0:
            k_eff = min(k, pool)
            total += rng.hypergeometric(good, bad, k_eff, size=deals)
    return total


def z_of_draws(own: float, draws: np.ndarray, lower_tail: bool) -> tuple[float, int]:
    mean, sd = float(draws.mean()), float(draws.std(ddof=1)) if len(draws) > 1 else 0.0
    z = (own - mean) / sd if sd else 0.0
    reach = int((draws <= own).sum()) if lower_tail else int((draws >= own).sum())
    return z, reach


def i686_config(label: str, reading: str, alphabet, language: str, flag_fn, deals=DEALS) -> dict:
    places = places_core(reading, alphabet, language)
    inside = places["inside"]
    flags_in = np.array([flag_fn(w) for w in inside], dtype=np.int64)
    lens_in = np.array([len(w.written) for w in inside], dtype=np.int64)
    by_len_good = Counter()
    by_len_total = Counter()
    for f, ln in zip(flags_in, lens_in):
        by_len_total[ln] += 1
        by_len_good[ln] += int(f)
    rng = np.random.default_rng(SEED)
    out = {"inside_n": len(inside), "inside_share": 100 * flags_in.mean() if len(inside) else 0.0, "places": {}}
    raw_good, raw_total = int(flags_in.sum()), len(inside)
    for name in ("last of a line", "first of a line", "last of a paragraph", "before a drawing",
                 "after a drawing", "last but one"):
        ws = places[name]
        if not ws:
            continue
        flags = np.array([flag_fn(w) for w in ws], dtype=np.int64)
        own = flags.mean() if len(flags) else 0.0
        lc = Counter(len(w.written) for w in ws)
        groups = [(by_len_good[l], by_len_total[l] - by_len_good[l], k) for l, k in lc.items()]
        draws = hyper_sum(groups, rng, deals)
        z_len, reach_len = z_of_draws(own * len(flags), draws, lower_tail=True)
        raw_draws = rng.hypergeometric(raw_good, raw_total - raw_good, len(flags), size=deals)
        z_raw, reach_raw = z_of_draws(own * len(flags), raw_draws, lower_tail=True)
        out["places"][name] = {
            "n": len(ws), "share": 100 * own,
            "same_length_mean": 100 * float(draws.mean()) / len(flags),
            "same_length_sd": 100 * float(draws.std(ddof=1)) / len(flags),
            "z_same_length": z_len, "reach_same_length": reach_len,
            "z_raw": z_raw, "reach_raw": reach_raw,
        }
    print(f"  {label:28s} {language}: inside {out['inside_share']:5.2f}% (n={len(inside)})")
    for name, r in out["places"].items():
        print(f"      {name:22s} n={r['n']:5d} core {r['share']:5.2f}%  same-length {r['same_length_mean']:5.2f}+-{r['same_length_sd']:.2f} "
              f"z {r['z_same_length']:+6.2f} reach {r['reach_same_length']:3d}/{deals}  raw z {r['z_raw']:+6.2f}")
    return out


def i686_plant(label: str, reading: str, language: str = "B") -> dict:
    """Plant: take 500 inside words, remove the core in half of the cored ones; unmodified sample as negative."""
    places = places_core(reading, sources.CANON, language)
    inside = places["inside"]
    rng = random.Random(SEED)
    sample = rng.sample(inside, 500)
    flags = [core_flag_written(w) for w in sample]
    lens = [len(w.written) for w in sample]
    # leave-core-out plant: half of cored sample words read as coreless (a coreless word of the same length pool)
    planted = list(flags)
    cored_idx = [i for i, f in enumerate(flags) if f == 1]
    for i in cored_idx[::2]:
        planted[i] = 0
    inside_flags = np.array([core_flag_written(w) for w in inside], dtype=np.int64)
    inside_lens = np.array([len(w.written) for w in inside], dtype=np.int64)
    good = Counter()
    tot = Counter()
    for f, ln in zip(inside_flags, inside_lens):
        tot[int(ln)] += 1
        good[int(ln)] += int(f)
    lc = Counter(lens)
    groups = [(good[l], tot[l] - good[l], k) for l, k in lc.items()]
    rng_np = np.random.default_rng(SEED)
    draws = hyper_sum(groups, rng_np, DEALS)
    z_plant, reach_plant = z_of_draws(sum(planted), draws, lower_tail=True)
    z_neg, reach_neg = z_of_draws(sum(flags), draws, lower_tail=True)
    rec = {"sample": 500, "cored": len(cored_idx), "share": 100 * sum(flags) / 500,
           "planted_share": 100 * sum(planted) / 500,
           "plant_z": z_plant, "plant_reach": reach_plant,
           "negative_z": z_neg, "negative_reach": reach_neg}
    print(f"  control {label:22s}: sample core {rec['share']:.2f}% -> planted {rec['planted_share']:.2f}%  "
          f"plant z {z_plant:+.2f} reach {reach_plant}/{DEALS}; unmodified sample z {z_neg:+.2f} reach {reach_neg}/{DEALS}")
    return rec


def section_i686() -> None:
    print("\n" + "=" * 100)
    print("1. I686 CORE AT STOPS -- core share vs same-length deal from inside lines (300 deals, seed 7)")
    print("=" * 100)
    res = {"configs": {}, "plants": {}, "unit_profile": {}}
    print("  -- controls first (plant must show a core loss, unmodified sample must not) --")
    for rd, label in READINGS:
        res["plants"][label] = i686_plant(f"{label} B", rd)
    print("  -- manuscript by reading (written-word core = lab regex; B and A) --")
    for rd, label in READINGS:
        for lang in ("B", "A"):
            cfg = f"{label}_{lang}"
            res["configs"][cfg] = i686_config(label, rd, sources.CANON, lang, core_flag_written)
    # unit-based core and alphabet switches on REVA
    print("  -- unit-based core on REVA B across alphabet switches --")
    mismatches = {}
    for name, alpha in ALPHABETS:
        places = places_core("remotefox", alpha, "B")
        inside = places["inside"]
        mis = sum(core_flag_units(w) != core_flag_written(w) for w in inside)
        mismatches[name] = mis
        res["unit_profile"][name] = i686_config(f"REVA unit-core {name}", "remotefox", alpha, "B", core_flag_units)
    print(f"  unit-core vs written-core mismatch counts on REVA B inside words: {mismatches}")
    res["unit_mismatches"] = mismatches
    RESULTS["I686"] = res


# ---------------------------------------------------------------------------
# 2. I682 line-start pair table one-wayness
# ---------------------------------------------------------------------------

def starts_by_paragraph(reading: str, alphabet, language: str) -> list[list[str]]:
    out = []
    for page in sources.pages(reading, kind="P", alphabet=alphabet):
        if page.language != language:
            continue
        for par in page.paragraphs:
            starts = []
            for line in par[1:]:
                ws = [w for w in line if w.written and w.written.isalpha()]
                if not ws:
                    continue
                r = ws[0].readings()
                if not r or not r[0]:
                    continue
                starts.append(r[0][0])
            if len(starts) > 1:
                out.append(starts)
    return out


def pair_table(paragraphs: list[list[str]], signs: list[str]) -> np.ndarray:
    place = {s: i for i, s in enumerate(signs)}
    T = np.zeros((len(signs), len(signs)), dtype=np.float64)
    for starts in paragraphs:
        for a, b in zip(starts, starts[1:]):
            ia, ib = place.get(a), place.get(b)
            if ia is not None and ib is not None:
                T[ia, ib] += 1
    return T


def one_way(T: np.ndarray) -> float:
    both = T + T.T
    upper = np.triu(np.ones_like(T, dtype=bool), 1) & (both >= 5)
    if not upper.any():
        return 0.0
    return float((((T - T.T) ** 2)[upper] / both[upper]).sum())


def dealt_inside(paragraphs: list[list[str]], rng: random.Random) -> list[list[str]]:
    return [rng.sample(starts, len(starts)) for starts in paragraphs]


def dealt_by_rank(paragraphs: list[list[str]], rng: random.Random) -> list[list[str]]:
    groups: dict[int, list[str]] = {}
    for starts in paragraphs:
        for rank, sign in enumerate(starts):
            groups.setdefault(min(rank, 10), []).append(sign)
    for found in groups.values():
        rng.shuffle(found)
    return [[groups[min(rank, 10)].pop() for rank in range(len(starts))] for starts in paragraphs]


def planted_starts(folios: list[list[str]], signs: list[str], strength: float, rng: random.Random) -> list[list[str]]:
    hidden = list(signs)
    rng.shuffle(hidden)
    where = {s: i for i, s in enumerate(hidden)}
    n = len(hidden)
    out = []
    for starts in folios:
        place = rng.randrange(n)
        written = []
        for sign in rng.sample(starts, len(starts)):
            if rng.random() < strength:
                place = (place + rng.randint(1, 3)) % n
                sign = hidden[place]
            elif sign in where:
                place = where[sign]
            written.append(sign)
        out.append(written)
    return out


def i682_config(label: str, reading: str, alphabet, language: str, deals=DEALS, do_plants=False) -> dict:
    paras = starts_by_paragraph(reading, alphabet, language)
    counts = Counter(s for starts in paras for s in starts)
    signs = [s for s, c in counts.most_common() if c >= 50]
    T = pair_table(paras, signs)
    own = one_way(T)
    rng = random.Random(1)
    draws_in = [one_way(pair_table(dealt_inside(paras, rng), signs)) for _ in range(deals)]
    draws_rk = [one_way(pair_table(dealt_by_rank(paras, rng), signs)) for _ in range(deals)]
    mean_i, sd_i = float(np.mean(draws_in)), float(np.std(draws_in, ddof=1))
    mean_r, sd_r = float(np.mean(draws_rk)), float(np.std(draws_rk, ddof=1))
    rec = {
        "language": language, "paragraphs": len(paras), "pairs": int(T.sum()), "signs": signs,
        "own": own, "inside_mean": mean_i, "inside_sd": sd_i,
        "z_inside": (own - mean_i) / sd_i if sd_i else 0.0,
        "reach_inside": int(sum(d >= own for d in draws_in)),
        "rank_mean": mean_r, "rank_sd": sd_r,
        "z_rank": (own - mean_r) / sd_r if sd_r else 0.0,
        "reach_rank": int(sum(d >= own for d in draws_rk)),
    }
    print(f"  {label:24s} {language}: paras {len(paras):4d} pairs {rec['pairs']:5d} signs {' '.join(signs)}")
    print(f"      own {own:6.1f}  inside {mean_i:6.1f}+-{sd_i:4.1f} z {rec['z_inside']:+6.2f} {rec['reach_inside']:3d}/{deals}  "
          f"rank {mean_r:6.1f}+-{sd_r:4.1f} z {rec['z_rank']:+6.2f} {rec['reach_rank']:3d}/{deals}")
    if do_plants:
        rec["plants"] = {}
        for strength in (0.25, 0.1):
            rng_p = random.Random(1)
            pp = planted_starts(paras, signs, strength, rng_p)
            po = one_way(pair_table(pp, signs))
            pdraws = [one_way(pair_table(dealt_inside(pp, rng_p), signs)) for _ in range(deals)]
            pm, ps = float(np.mean(pdraws)), float(np.std(pdraws, ddof=1))
            pz = (po - pm) / ps if ps else 0.0
            rec["plants"][str(strength)] = {"own": po, "mean": pm, "sd": ps, "z_inside": pz}
            print(f"      control plant {strength:4.2f}: own {po:6.1f}  inside {pm:6.1f}+-{ps:4.1f}  z {pz:+6.2f}")
    return rec


def section_i682() -> None:
    print("\n" + "=" * 100)
    print("2. I682 LINE-START ONE-WAYNESS -- pairs of consecutive lines in a paragraph body (first line out)")
    print("=" * 100)
    res = {"configs": {}, "profiles": {}}
    print("  -- controls first (REVA B hidden-ring walk plants) --")
    base = i682_config("REVA B", "remotefox", sources.CANON, "B", do_plants=True)
    res["plants"] = base.pop("plants")
    res["configs"]["REVA_B"] = base
    for rd, label in READINGS:
        for lang in ("B", "A"):
            if label == "REVA" and lang == "B":
                continue
            res["configs"][f"{label}_{lang}"] = i682_config(label, rd, sources.CANON, lang)
    for name, alpha in ALPHABETS[1:]:
        res["profiles"][name] = i682_config(f"REVA {name}", "remotefox", alpha, "B")
    RESULTS["I682"] = res


# ---------------------------------------------------------------------------
# 3. I680 within-line gallows clock
# ---------------------------------------------------------------------------

def load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


def extract_units_records(lines: list[dict], margin: int = 1) -> list[dict]:
    """Lab m62 extract_records logic on canonical unit sequences instead of EVA strings."""
    recs = []
    for row in lines:
        ws = row["words"]          # list of (written, units)
        L = len(ws)
        if L < 2 * margin + 2:
            continue
        def gt(u):
            # bench gallows units carry their inner gallows (cth/ct -> t, ckh/ck -> k, cph/cp -> p, cfh/cf -> f)
            mapped = []
            for x in u:
                if x in ("cth", "ct"):
                    mapped.append("t")
                elif x in ("ckh", "ck"):
                    mapped.append("k")
                elif x in ("cph", "cp"):
                    mapped.append("p")
                elif x in ("cfh", "cf"):
                    mapped.append("f")
                elif x in ("k", "t", "p", "f"):
                    mapped.append(x)
            has = [g for g in ("k", "t", "p", "f") if g in mapped]
            return "" if not has else has[0] if len(has) == 1 else "M"
        tot_gal = sum(1 for _, u in ws if gt(u))
        if tot_gal < 2:
            continue
        n_gal = n_oth = 0
        for wi, (w, us) in enumerate(ws):
            g = gt(us)
            if margin <= wi < L - margin and g in ("k", "t"):
                recs.append({
                    "lid": row["lid"], "n_gal": float(n_gal), "n_oth": float(n_oth),
                    "y_t": 1.0 if g == "t" else 0.0,
                    "y_ee": 1.0 if "ee" in w else 0.0,
                })
            if g:
                n_gal += 1
            else:
                n_oth += 1
    return recs


def unit_lines(reading: str, alphabet, language: str = "B") -> list[dict]:
    out = []
    lid = 0
    for p in sources.pages(reading, kind="P", alphabet=alphabet):
        if p.language != language:
            continue
        for par in p.paragraphs:
            for ln in par:
                ws = [(w.written, canon_units(w)) for w in ln if w.written and w.written.isalpha()]
                if len(ws) >= 4:
                    out.append({"lid": lid, "words": ws})
                    lid += 1
    return out


def clock_plant(lines: list[dict], rng: random.Random, positive: bool) -> list[dict]:
    """Positive: t share grows with earlier gallows words; negative: constant t share independent of position."""
    out = []
    for row in lines:
        ws = list(row["words"])
        n_gal = 0
        for i, w in enumerate(ws):
            has = [g for g in ("k", "t", "p", "f") if g in w]
            if len(has) == 1 and has[0] in ("k", "t"):
                rate = min(0.9, 0.03 + 0.15 * n_gal) if positive else 0.25
                want = "t" if rng.random() < rate else "k"
                ws[i] = re.sub(r"[kt]", want, w, count=1)
            if any(g in ws[i] for g in ("k", "t", "p", "f")):
                n_gal += 1
        new_row = dict(row)
        new_row["words"] = ws
        out.append(new_row)
    return out


def section_i680() -> None:
    print("\n" + "=" * 100)
    print("3. I680 WITHIN-LINE GALLOWS CLOCK -- LINE_FE OLS of t/(k+t) and has_ee on earlier gallows words (B)")
    print("=" * 100)
    m62 = load_module("m62", REPO / "data/results/2026-12-24_lab_m62_gallows_clock_mechanism/machine.py")
    res = {"readings": {}, "profiles": {}, "controls": {}}
    print("  -- controls first (synthetic clock plant must give positive n_gal; constant-rate negative ~0) --")
    zl_lines = m62.load_currier_lines("zl", "B")
    for name, positive in (("clock plant", True), ("constant-rate negative", False)):
        rng = random.Random(SEED)
        synth = clock_plant(zl_lines, rng, positive)
        recs = m62.extract_records(synth, margin=1)
        bt, zt, n, _ = m62.line_fe_ols(recs, "y_t", ["n_gal", "n_oth"])
        res["controls"][name] = {"n": n, "bG": bt[0], "zG": zt[0], "bO": bt[1], "zO": zt[1]}
        print(f"  {name:26s}: n={n:5d}  t: bG {bt[0]:+6.2f} (z {zt[0]:+6.2f})  bO {bt[1]:+5.2f} (z {zt[1]:+5.2f})")
    print("  -- lab m62 loader on three readings (EVA word strings, exactly the lab code) --")
    for rd, label in READINGS:
        lines = m62.load_currier_lines(rd, "B")
        recs = m62.extract_records(lines, margin=1)
        out = {"lines": len(lines), "n": len(recs)}
        for y, nm in (("y_t", "t"), ("y_ee", "ee")):
            b, z, n, _ = m62.line_fe_ols(recs, y, ["n_gal", "n_oth"])
            out[nm] = {"bG": float(b[0]), "zG": float(z[0]), "bO": float(b[1]), "zO": float(z[1])}
        res["readings"][label] = out
        print(f"  {label:5s}: lines {len(lines):4d} n {out['n']:5d} | t: bG {out['t']['bG']:+5.2f} (z {out['t']['zG']:+5.2f}) "
              f"bO {out['t']['bO']:+5.2f} (z {out['t']['zO']:+4.2f}) | ee: bG {out['ee']['bG']:+5.2f} (z {out['ee']['zG']:+5.2f}) "
              f"bO {out['ee']['bO']:+5.2f} (z {out['ee']['zO']:+4.2f})")
    print("  -- unit-based variant on REVA across alphabet switches --")
    for name, alpha in ALPHABETS:
        lines = unit_lines("remotefox", alpha, "B")
        recs = extract_units_records(lines, margin=1)
        out = {"n": len(recs)}
        for y, nm in (("y_t", "t"), ("y_ee", "ee")):
            b, z, n, _ = m62.line_fe_ols(recs, y, ["n_gal", "n_oth"])
            out[nm] = {"bG": float(b[0]), "zG": float(z[0]), "bO": float(b[1]), "zO": float(z[1])}
        res["profiles"][name] = out
        print(f"  {name:10s}: n {out['n']:5d} | t: bG {out['t']['bG']:+5.2f} (z {out['t']['zG']:+5.2f}) "
              f"bO {out['t']['bO']:+5.2f} (z {out['t']['zO']:+4.2f}) | ee: bG {out['ee']['bG']:+5.2f} (z {out['ee']['zG']:+5.2f})")
    RESULTS["I680"] = res


# ---------------------------------------------------------------------------
# 4. I684 extra sign at line start (ZL starts.tsv recount, profiles, IT/REVA proxy)
# ---------------------------------------------------------------------------

def starts_paragraphs(language: str) -> list[list[dict]]:
    rows = list(csv.DictReader(open(REPO / "data/results/2026-12-16_attached/starts.tsv", encoding="utf-8"),
                               delimiter="\t"))
    paragraphs: list[list[dict]] = []
    current = None
    page = None
    for row in rows:
        plain = row["place"] == "1" and row["noise"] == "-" and TOKEN.findall(row["word"])
        if row["language"] != language or row["scope"] == "shifted" or not plain or row["page"] != page:
            current = None
        page = row["page"]
        if row["language"] != language or not plain:
            continue
        if row["scope"] == "paragraph":
            current = []
            paragraphs.append(current)
        elif row["scope"] == "line" and current is not None:
            mark = row["letter"] or "-"
            base = row["base"] if row["letter"] else row["word"]
            tokens = TOKEN.findall(base)
            current.append({
                "locus": row["locus"], "location": row["location"], "word": row["word"],
                "mark": mark, "base": base, "base_first": tokens[0] if tokens else None,
                "mark_first": (TOKEN.findall(mark)[0] if mark != "-" and TOKEN.findall(mark) else None),
            })
    return [p for p in paragraphs if len(p) > 1]


def first_unit_set(s: str, alphabet) -> frozenset:
    units = alphabet.units(s)
    if not units or not units[0]:
        return frozenset()
    return frozenset(alt[0] for alt in units[0] if alt)


def i684_counts_profile(paragraphs: list[list[dict]], alphabet) -> dict:
    # per-line features on the first EVA token of base / mark (the cut of E14 / starts.tsv), read in alphabet
    plist = []
    for par in paragraphs:
        rows = []
        for p in par:
            bs = first_unit_set(p["base_first"], alphabet) if p["base_first"] else frozenset()
            ms = first_unit_set(p["mark_first"], alphabet) if p["mark_first"] else frozenset()
            rows.append((bs, ms, ms if ms else bs, p["mark"] != "-"))
        plist.append(rows)
    clash = marked = same = total_pairs = 0
    clash_pos = []
    flat = []
    for rows in plist:
        base_pos = len(flat)
        flat.extend((bs, ms, flag) for (bs, ms, _, flag) in rows)
        for ri in range(1, len(rows)):
            total_pairs += 1
            a, b = rows[ri - 1], rows[ri]
            if b[0] & a[2]:
                clash += 1
                marked += int(b[3])
                clash_pos.append(base_pos + ri)
            if a[2] & b[2]:
                same += 1
    # null: the flag 'has an extra sign' dealt among lines with the same first sign of the base;
    # the clash set is held as found in the text (same as the wheel-agent recount, fact I684)
    groups = defaultdict(list)
    for idx, (bs, ms, flag) in enumerate(flat):
        groups[bs].append(idx)
    own = marked
    flags = [f for _, _, f in flat]
    rng = random.Random(SEED)
    null_counts = []
    for _ in range(500):
        dealt = list(flags)
        for idxs in groups.values():
            vals = [flags[i] for i in idxs]
            rng.shuffle(vals)
            for i, v in zip(idxs, vals):
                dealt[i] = v
        null_counts.append(sum(int(dealt[i]) for i in clash_pos))
    mean, sd = float(np.mean(null_counts)), float(np.std(null_counts, ddof=1))
    z = (own - mean) / sd if sd else 0.0
    return {"clash": clash, "marked_at_clash": marked, "expected": mean, "expected_sd": sd, "z": z,
            "reach": int(sum(c >= own for c in null_counts)), "same_start": same, "pairs": total_pairs}


def section_i684() -> None:
    print("\n" + "=" * 100)
    print("4. I684 EXTRA SIGN AT LINE START -- ZL starts.tsv recount, alphabet profiles, IT/REVA spelling proxy")
    print("=" * 100)
    res = {}
    for language in ("A", "B"):
        paragraphs = starts_paragraphs(language)
        lines = sum(len(p) for p in paragraphs)
        n_pairs = sum(len(p) - 1 for p in paragraphs)
        print(f"  {language}: {lines} lines in {len(paragraphs)} paragraph bodies; {n_pairs} consecutive line pairs")
        res[language] = {"lines": lines, "paragraphs": len(paragraphs), "pairs": n_pairs, "profiles": {}}
        base_rec = None
        for name, alpha in ALPHABETS:
            rec = i684_counts_profile(paragraphs, alpha)
            res[language]["profiles"][name] = rec
            if base_rec is None:
                base_rec = rec
            print(f"      {name:10s}: base==above {rec['clash']:4d}/{n_pairs}  marked {rec['marked_at_clash']:4d}  "
                  f"null {rec['expected']:5.1f}+-{rec['expected_sd']:.1f}  z {rec['z']:+5.2f} reach {rec['reach']:3d}/500  "
                  f"same-start {rec['same_start']:4d}")
        # spelling proxy under REVA and IT: first word at each locus, mark annotation kept from ZL
        first_words = {}
        for rd in ("remotefox", "it"):
            m = {}
            for p in sources.pages(rd, kind="P"):
                for w in p.words():
                    if w.index == 0:
                        m.setdefault(w.locus, w.written)
            first_words[rd] = m
        res[language]["proxy"] = {}
        for rd, label in (("remotefox", "REVA"), ("it", "IT")):
            m = first_words[rd]
            matched = unmatched = clash = marked = same = 0
            for par in paragraphs:
                seq = []
                for p in par:
                    w = m.get(p["locus"])
                    if w is None:
                        unmatched += 1
                        seq.append(None)
                        continue
                    matched += 1
                    toks = TOKEN.findall(w)
                    if p["mark"] != "-" and p["mark_first"] and toks and toks[0] == p["mark_first"]:
                        toks = toks[1:]
                    bf = toks[0] if toks else None
                    sf = p["mark_first"] if p["mark"] != "-" and p["mark_first"] else bf
                    seq.append((bf, sf, p["mark"] != "-"))
                for a, b in zip(seq, seq[1:]):
                    if a is None or b is None:
                        continue
                    if b[0] is not None and a[1] is not None and b[0] == a[1]:
                        clash += 1
                        marked += b[2]
                    if a[1] is not None and b[1] is not None and a[1] == b[1]:
                        same += 1
            res[language]["proxy"][label] = {"matched": matched, "unmatched": unmatched,
                                             "clash": clash, "marked_at_clash": marked, "same_start": same}
            print(f"      proxy {label:4s}: matched {matched}/{matched+unmatched} lines  base==above {clash:4d}  "
                  f"marked {marked:4d} ({100*marked/max(1,clash):4.1f}%)  same-start {same:4d}")
    RESULTS["I684"] = res


# ---------------------------------------------------------------------------
# 5. I683 rare-word identity preservation and I681 static reading-layer note
# ---------------------------------------------------------------------------

def rare_word_graph(reading: str, language: str = "B") -> dict:
    pages = [p for p in sources.pages(reading, kind="P") if p.language == language]
    token_map = {}
    para_tokens = []  # (page, para_index, [words])
    for p in pages:
        for pi, par in enumerate(p.paragraphs):
            ws = [w for line in par[1:] for w in line if w.written and w.written.isalpha()]
            if len(ws) < 2:
                continue
            para_tokens.append((p.name, pi, ws))
            for w in ws:
                token_map[(w.page, w.locus, w.index)] = w.written
    freq = Counter(w.written for _, _, ws in para_tokens for w in ws)
    top30 = {w for w, _ in freq.most_common(30)}
    paragraphs_of = defaultdict(set)
    for page, pi, ws in para_tokens:
        for w in ws:
            if w.written not in top30:
                paragraphs_of[w.written].add((page, pi))
    rare_types = {w for w, ps in paragraphs_of.items() if len(ps) >= 2}
    rare_tokens = [(page, pi, w.written) for page, pi, ws in para_tokens for w in ws if w.written in rare_types]
    return {"tokens": sum(len(ws) for _, _, ws in para_tokens), "types": len(freq), "rare_types": len(rare_types),
            "rare_tokens": len(rare_tokens), "token_map": token_map, "paragraphs_of": paragraphs_of,
            "rare_types_set": rare_types, "para_tokens": para_tokens}


def section_i683_i681() -> None:
    print("\n" + "=" * 100)
    print("5. I683 RARE-WORD IDENTITY PRESERVATION AND I681 STATIC READING-LAYER NOTE")
    print("=" * 100)
    g = {label: rare_word_graph(rd) for rd, label in READINGS}
    for label, rec in g.items():
        print(f"  {label:4s} B: tokens {rec['tokens']:5d} types {rec['types']:5d} rare types (>=2 paragraphs) {rec['rare_types']:4d} "
              f"rare tokens {rec['rare_tokens']:5d}")
    zl = g["ZL"]
    res = {"graphs": {k: {kk: vv for kk, vv in v.items() if kk in ("tokens", "types", "rare_types", "rare_tokens")}
                      for k, v in g.items()}, "preservation": {}}
    # token identity of ZL rare tokens under IT and REVA
    for label in ("REVA", "IT"):
        other = g[label]
        same = tot = 0
        # iterate ZL token_map keys of rare words
        rare_set = zl["rare_types_set"]
        for k, w in zl["token_map"].items():
            if w not in rare_set:
                continue
            tot += 1
            if other["token_map"].get(k) == w:
                same += 1
        survive_types = sum(1 for t in rare_set if t in other["rare_types_set"])
        rec = {"rare_token_occurrences": tot, "identical_in_other": same, "identical_pct": round(100 * same / max(1, tot), 2),
               "zl_rare_types": len(rare_set), "rare_types_present_in_other": survive_types,
               "rare_types_pct": round(100 * survive_types / max(1, len(rare_set)), 2)}
        res["preservation"][label] = rec
        print(f"  ZL rare tokens identical in {label:4s}: {same:5d}/{tot:5d} ({rec['identical_pct']:5.2f}%); "
              f"rare types still rare in {label}: {survive_types}/{len(rare_set)} ({rec['rare_types_pct']:5.2f}%)")
    # page-level REVA vs ZL differences: how many B pages differ at all
    diff_pages = defaultdict(int)
    ma = reading_maps("remotefox")
    mz = reading_maps("zl")
    for k in set(ma) & set(mz):
        if ma[k].written != mz[k].written:
            diff_pages[k[0]] += 1
    res["reva_vs_zl_pages_with_differences"] = dict(sorted(diff_pages.items()))
    print(f"  REVA vs ZL: {len(diff_pages)} pages differ (words): {dict(sorted(diff_pages.items(), key=lambda x: -x[1])[:8])}")
    print("  I681 note: the 10 page 'knob' properties in lab m54 are computed from EVA word strings (list[str]);")
    print("     alphabet switches (rs_hook, merge_pf, bench_mark) cannot change EVA word strings; REVA differs from ZL")
    print("     only on the pages above; IT was already reported in the fact row (lab runs m54/m57). No full REVA")
    print("     recomputation of m54 was run in this brick (see child brief).")
    RESULTS["I683_I681"] = res


# ---------------------------------------------------------------------------
# 6. Disagreement candidates for eva-error review
# ---------------------------------------------------------------------------

def section_eva_candidates() -> None:
    print("\n" + "=" * 100)
    print("6. CANDIDATE SCAN-VS-TRANSCRIPTION DISAGREEMENTS (not scan-verified here; for eva-error review)")
    print("=" * 100)
    mz, mi, mr = reading_maps("zl"), reading_maps("it"), reading_maps("remotefox")
    common = sorted(set(mz) & set(mi))
    rare_examples = []
    rs_examples = []
    counts = Counter()
    for k in common:
        wz, wi, wr_ = mz[k].written, mi[k].written, mr.get(k)
        wr_ = wr_.written if wr_ is not None else None
        if wz == wi:
            continue
        loc = f"{k[0]}.{k[1].split('.')[-1]}#{k[2]}"
        zcats = rare_categories(wz)
        if norm_rs(wz) == norm_rs(wi):
            counts["r/s_swap"] += 1
            if len(rs_examples) < 30:
                rs_examples.append({"locus": loc, "zl": wz, "it": wi, "reva": wr_, "reva_eq_it": wr_ == wi})
        elif zcats:
            for c in zcats:
                counts[f"zl_{c}"] += 1
            if len(rare_examples) < 40:
                rare_examples.append({"locus": loc, "zl": wz, "it": wi, "reva": wr_, "zl_rare": zcats,
                                      "reva_eq_it": wr_ == wi})
        else:
            counts["other"] += 1
    # r/s swaps not already in word_readings.tsv
    wr = {r["locus"] for r in csv.DictReader(open(REPO / "data/remotefox_word_readings.tsv", encoding="utf-8"),
                                             delimiter="\t") if r.get("locus")}
    rs_not_in_table = [e for e in rs_examples if e["locus"].rsplit("#", 1)[0] not in wr]
    print(f"  ZL vs IT differing word keys: {sum(counts.values())}; category counts (overlap allowed): "
          f"{ {k: v for k, v in counts.items()} }")
    print(f"  r/s swap examples not in remotefox_word_readings.tsv: {len(rs_not_in_table)} of first {len(rs_examples)} shown; "
          f"sample: " + "; ".join(f"{e['locus']} {e['zl']}->{e['it']}" for e in rs_not_in_table[:12]))
    print("  ZL rare-letter words where IT reads differently (sample; REVA = rule reading, IT match flag):")
    for e in rare_examples[:20]:
        print(f"      {e['locus']:12s} ZL {e['zl']:10s} IT {e['it']:10s} REVA {str(e['reva']):10s} rare={','.join(e['zl_rare'])} reva==it={e['reva_eq_it']}")
    RESULTS["eva_candidates"] = {"counts": dict(counts), "rs_examples": rs_examples[:30],
                                 "rare_examples": rare_examples[:40]}


def main() -> None:
    inventory()
    section_i686()
    section_i682()
    section_i680()
    section_i684()
    section_i683_i681()
    section_eva_candidates()
    out = HERE / "reading_sensitivity_results.json"
    out.write_text(json.dumps(RESULTS, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"\nwrote {out.relative_to(REPO)}")


if __name__ == "__main__":
    main()
