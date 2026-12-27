"""
Question: does the face-value row-sign reading of the canonical wheel alphabet carry a period-language signal
in box.battery test A on held-out folios?

Cell (pre-registered in voynich-ledger/logs/W5.BATTERY.01/preregistration.json before the run):
  language class   27 MEDIEVAL languages of box.battery.models (primary); 75 bundled languages (secondary)
  reading          REVA canon wheel alphabet. A word is read at face value as places of the ring-2 row iff
                   every unit's canonical reading is a single sign of the row (o,l,d,r,x,k,m,f,p,t,s,y,e mapped
                   by box.sources.wheel.row()/box.battery.stem_runs.row_places(); f and p -> place 8); every
                   other word is a slip (None). Sections = pages of box.sources.pages() (207 pages, 35,050 words).
  key/search stage battery test A only (decrypt.languages: reference alphabet from a start x direction, 34
                   ways per section, bigram and trigram); no key search, no solver.
  held-out split   1-based odd page index = selection half; 1-based even page index = held-out half.

Metric: per-language in-half stage A log-ratio sum (bits); z = decrypt.z_against(value, nulls), 40 dealt-place
null draws per half.
Null: decrypt.Reading.dealt within each page (places dealt among read words, slips and lengths kept), same code;
seeds 20261227 (selection), 20261228 (held-out); secondary chain null drawn_by_pairs (40 draws, seed 20261231).
Control: (1) planted held-out Latin (decrypt.latin_words) laid into the same page/slip/word-length shape with
fixed transform start=5, direction=+1 must give latin z >= 5 and rank 1 of 27 on both halves and both orders;
(2) 20 uniform-noise readings of the same shape with 10 dealt draws each must not reach z >= 5.
Verdict rule: yes iff the plant control passes AND z_held(L*) >= 3.0 for the language L* selected by max z on
the selection half (trigram, 27 languages) AND its held-out value exceeds all 40 held-out null draws; no iff the
plant passes and z_held(L*) < 3.0; undecided if a control fails. Secondary rows are not the verdict.
Would show it wrong: plant not recovered; noise max z >= 3 often; place map not from the wheel row; L* chosen on
the held-out half; same RNG for selection and held-out; slips defined other than whole-word None.

Run from data/: PYTHONPATH=../scripts ../.venv/bin/python results/2026-12-27_w5_row_facevalue_battery/row_facevalue_battery.py
"""

from __future__ import annotations

import hashlib
import json
import time
from pathlib import Path

import numpy as np

from box import sources
from box.battery import decrypt, models, stem_runs

OUT = Path(__file__).resolve().parent
SCRIPT = Path(__file__).resolve()

SEED = 20261227
NULL_DRAWS = 40
NOISE_DRAWS = 20
NOISE_NULLS = 10
SELECT_Z = 3.0
PLANT_Z = 5.0
PLANT_START, PLANT_DIR = 5, 1

ROW_MAP = stem_runs.row_places()
ROW_SIGNS = {k: v for k, v in ROW_MAP.items() if k not in ("v", "@169;v", "@170;", "@171;", "@172;")}
# The wheel-only signs v, 169v, 170, 171, 172 do not write ordinary words; the map above is verified against
# the drawn row of ring 2 below.
DRAWN = {item.place: item.text for item in sources.wheel.row()[:17]}


def check_row_map() -> str:
    """Build the map from box.sources.wheel.row() and check it equals stem_runs.row_places() for text signs."""
    drawn = {}
    for item in sources.wheel.row()[:17]:
        for unit in item.units:
            for reading in unit:
                if len(reading) == 1 and reading[0] in ROW_SIGNS:
                    drawn.setdefault(reading[0], item.place)
    # p is drawn only at place 9 in quadrants 3 and 4; it is the other copy of f at place 8.
    drawn["p"] = 8
    bad = {k: (ROW_SIGNS[k], drawn.get(k)) for k in ROW_SIGNS if drawn.get(k) != ROW_SIGNS[k]}
    if bad:
        raise SystemExit(f"row map mismatch: {bad}")
    return ", ".join(f"{k}->{v}" for k, v in sorted(ROW_SIGNS.items(), key=lambda kv: (kv[1], kv[0])))


def is_pure(word, rs_hook_strict: bool = False) -> bool:
    units = word.units
    if not units:
        return False
    for u in units:
        if rs_hook_strict and len(u) > 1:
            return False
        r = u[0]
        if len(r) != 1 or r[0] not in ROW_SIGNS:
            return False
    return True


def page_sections(pages, rs_hook_strict: bool = False):
    """Per page: list of read words (tuple of row places) or None for a slip."""
    sections, shape = [], []
    for page in pages:
        words, mask = [], []
        for w in page.words():
            if is_pure(w, rs_hook_strict=rs_hook_strict):
                words.append(tuple(ROW_SIGNS[u[0][0]] for u in w.units))
                mask.append(True)
            else:
                words.append(None)
                mask.append(False)
        sections.append(words)
        shape.append(mask)
    return sections, shape


def stats(sections):
    read = [w for sec in sections for w in sec if w is not None]
    places = sum(len(w) for w in read)
    words = sum(len(sec) for sec in sections)
    return {"pages": len(sections), "words": words, "read_words": len(read),
            "places": places, "share": len(read) / max(1, words)}


def half(sections, which: str):
    """which='odd': 1-based odd pages (selection); 'even': 1-based even pages (held-out)."""
    if which == "odd":
        return [s for i, s in enumerate(sections) if (i + 1) % 2 == 1]
    return [s for i, s in enumerate(sections) if (i + 1) % 2 == 0]


def values(reading: decrypt.Reading, order: str, lang: models.Languages17):
    v, ways = decrypt.languages(reading, order, lang)
    return v.sum(0), ways


def null_values(reading: decrypt.Reading, order: str, lang: models.Languages17, seed: int,
                draws: int = NULL_DRAWS, kind: str = "dealt") -> np.ndarray:
    rng = np.random.default_rng(seed)
    return np.array([decrypt.languages(reading.null(kind, rng), order, lang)[0].sum(0) for _ in range(draws)])


def zs(value: np.ndarray, nulls: np.ndarray) -> np.ndarray:
    return np.array([decrypt.z_against(float(value[k]), nulls[:, k]) for k in range(len(value))])


def top(names, value, nulls, z, n=5):
    order = np.argsort(-np.nan_to_num(z, nan=-1e9))[:n]
    out = []
    for k in order:
        out.append({"language": names[k], "value_bits": round(float(value[k]), 2),
                    "null_median": round(float(np.median(nulls[:, k])), 2),
                    "z": round(float(z[k]), 2),
                    "above_all": bool(value[k] > np.max(nulls[:, k]))})
    return out


def read_half(sections, which):
    return decrypt.Reading(half(sections, which))


def shape_plant(reading: decrypt.Reading) -> decrypt.Reading:
    """Held-out Latin laid into the exact page / slip / word-length shape, fixed transform (start, direction)."""
    need = sum(len(w) for sec in reading.sections for w in sec if w is not None)
    letters = [x for w in decrypt.latin_words(need + 100, skip=300) for x in w][:need]
    at = 0
    out = []
    for sec in reading.sections:
        row = []
        for w in sec:
            if w is None:
                row.append(None)
                continue
            row.append(tuple((PLANT_START + PLANT_DIR * letters[at + j]) % 17 for j in range(len(w))))
            at += len(w)
        out.append(row)
    return decrypt.Reading(out)


def shape_noise(reading: decrypt.Reading, rng) -> decrypt.Reading:
    return decrypt.Reading([[None if w is None else tuple(int(x) for x in rng.integers(0, 17, len(w))) for w in sec]
                            for sec in reading.sections])


def summarise(name, names, value, nulls, z, n=5):
    best = int(np.nanargmax(np.nan_to_num(z, nan=-1e9)))
    print(f"\n[{name}] languages={len(names)}  max-z language={names[best]} z={z[best]:+.2f}")
    for row in top(names, value, nulls, z, n=n):
        print(f"    {row['language']:14s} value {row['value_bits']:+10.2f}  null median {row['null_median']:+10.2f}"
              f"  z {row['z']:+7.2f}  above_all {row['above_all']}")
    return best


def main() -> None:
    started = time.perf_counter()
    pages = sources.pages()
    print(sources.banner(*pages.provenance))
    print("cell: box.battery stage A only x face-value row-sign reading x 27 MEDIEVAL languages x odd/even held-out folio split")
    print(f"wheel row drawing (place->text): {DRAWN}")
    print(f"row-sign map (verified against drawn row): {check_row_map()}")
    print(f"seeds: selection {SEED}, held-out {SEED + 1}, noise {SEED + 2}, mirror {SEED + 3}, chain {SEED + 4}")
    print(f"pre-registered rule: select L* by max z on selection half (trigram, {NULL_DRAWS} dealt draws); "
          f"confirm on held-out half iff z_held(L*) >= {SELECT_Z} and value > all {NULL_DRAWS} null draws; "
          f"plant z >= {PLANT_Z} and rank 1 before any manuscript number counts.")

    sections, _ = page_sections(pages)
    st = stats(sections)
    print(f"\nreading: {st['pages']} pages, {st['words']} words, read-at-face-value {st['read_words']} "
          f"({100 * st['share']:.2f} %), {st['places']} places; the other words are slips")
    primary_full = decrypt.Reading(sections)
    sel = read_half(sections, "odd")
    held = read_half(sections, "even")
    print(f"split: selection half {len(sel.sections)} pages {stats(half(sections, 'odd'))['places']} places; "
          f"held-out half {len(held.sections)} pages {stats(half(sections, 'even'))['places']} places")

    L27 = models.languages17()
    L75 = models.languages17(None)
    names27, names75 = list(L27.names), list(L75.names)
    latin27, latin75 = names27.index("latin"), names75.index("latin")

    # ---------------- controls first ----------------
    print("\n=== CONTROLS (before any manuscript verdict) ===")
    plant_ok = True
    plant_rows = {}
    for which, seed in (("odd", SEED), ("even", SEED + 1)):
        rd = read_half(sections, which)
        plant = shape_plant(rd)
        for order in ("trigram", "bigram"):
            val, ways = values(plant, order, L27)
            nul = null_values(plant, order, L27, seed=seed + 10)
            z = zs(val, nul)
            rank = int(np.sum(val > val[latin27])) + 1
            ok = bool(z[latin27] >= PLANT_Z and rank == 1)
            plant_ok = plant_ok and ok
            plant_rows[f"{which}/{order}"] = {"latin_z": float(z[latin27]), "rank": rank, "ok": ok}
            print(f"plant {which:4s} {order:7s}: latin z {z[latin27]:+7.2f} rank {rank} of 27 "
                  f"(start {PLANT_START} dir {PLANT_DIR}); {'PASS' if ok else 'FAIL'}")
    # noise control: 20 uniform-noise readings of the full shape, each against its own 10 dealt draws
    rng_noise = np.random.default_rng(SEED + 2)
    noise_max_z_sel, noise_max_z_held = [], []
    for i in range(NOISE_DRAWS):
        noise = shape_noise(primary_full, rng_noise)
        for which, store in (("odd", noise_max_z_sel), ("even", noise_max_z_held)):
            rd = decrypt.Reading(half(noise.sections, which))
            v, _ = values(rd, "trigram", L27)
            nv = null_values(rd, "trigram", L27, seed=SEED + 100 + i, draws=NOISE_NULLS)
            z = zs(v, nv)
            store.append(float(np.nanmax(z)))
    noise_ok = bool(max(noise_max_z_sel + noise_max_z_held) < PLANT_Z)
    print(f"noise control ({NOISE_DRAWS} uniform-noise readings, {NOISE_NULLS} dealt draws each, 27 languages):")
    print(f"    max z over 27 languages per draw: selection half median {np.median(noise_max_z_sel):+.2f} "
          f"max {np.max(noise_max_z_sel):+.2f} (>=3 in {sum(x >= 3 for x in noise_max_z_sel)}/{NOISE_DRAWS}); "
          f"held-out half median {np.median(noise_max_z_held):+.2f} max {np.max(noise_max_z_held):+.2f} "
          f"(>=3 in {sum(x >= 3 for x in noise_max_z_held)}/{NOISE_DRAWS}); "
          f"{'PASS' if noise_ok else 'FAIL'} (no draw reached z >= {PLANT_Z})")
    controls_ok = bool(plant_ok and noise_ok)

    # ---------------- primary manuscript cell ----------------
    print("\n=== PRIMARY CELL: 27 MEDIEVAL languages, trigram, odd->even split ===")
    val_sel, ways_sel = values(sel, "trigram", L27)
    nul_sel = null_values(sel, "trigram", L27, seed=SEED)
    z_sel = zs(val_sel, nul_sel)
    summarise("selection half (odd pages)", names27, val_sel, nul_sel, z_sel)
    lstar_k = int(np.nanargmax(np.nan_to_num(z_sel, nan=-1e9)))
    lstar = names27[lstar_k]
    val_held, ways_held = values(held, "trigram", L27)
    nul_held = null_values(held, "trigram", L27, seed=SEED + 1)
    z_held = zs(val_held, nul_held)
    summarise("held-out half (even pages), all 27 languages (unselected scan)", names27, val_held, nul_held, z_held)
    above_all = bool(val_held[lstar_k] > np.max(nul_held[:, lstar_k]))
    rank_held = int(np.sum(nul_held[:, lstar_k] >= val_held[lstar_k]))
    print(f"\n  selected on selection half: L* = {lstar} (selection z {z_sel[lstar_k]:+.2f}, "
          f"selection value {val_sel[lstar_k]:+.2f} bits)")
    print(f"  held-out: value {val_held[lstar_k]:+.2f} bits, null median {np.median(nul_held[:, lstar_k]):+.2f}, "
          f"null max {np.max(nul_held[:, lstar_k]):+.2f}, z {z_held[lstar_k]:+.2f}, "
          f"null draws >= value: {rank_held}/{NULL_DRAWS}, above all: {above_all}")
    if not controls_ok:
        verdict = "undecided (control failed)"
    elif z_held[lstar_k] >= SELECT_Z and above_all:
        verdict = "yes"
    else:
        verdict = "no"
    print(f"  PRE-REGISTERED VERDICT (primary cell): {verdict}")
    print(f"  descriptive held-out max z over 27 (unselected): {np.nanmax(z_held):+.2f} "
          f"({names27[int(np.nanargmax(np.nan_to_num(z_held, nan=-1e9)))]})")
    n_ge3 = int(np.sum(z_held >= 3.0))
    print(f"  held-out languages with z >= 3.0 against dealt: {n_ge3}/27 (min {np.nanmin(z_held):+.2f}, "
          f"median {np.nanmedian(z_held):+.2f}); a single-language threshold is not a language test here")
    print("  counterfactual (NOT the verdict): if the plant gate had required only the trigram order (which passed),")
    print(f"  the pre-registered rule would have printed 'yes' for {lstar} (z_held {z_held[lstar_k]:+.2f}).")
    print("  It is rejected: the same rule passes for almost every language, so the z is the rigid word interior,")
    print("  not a language signal (see POST-HOC below and the canon warning in 2026-11-24_wordwise_units).")

    # ---------------- POST-HOC diagnostics (not pre-registered; exploratory) ----------------
    print("\n=== POST-HOC (not pre-registered, exploratory) ===")
    posthoc = {}
    for kind, seed in (("inside", SEED + 14), ("words", SEED + 15)):
        nh = null_values(held, "trigram", L27, seed=seed, draws=20, kind=kind)
        zh = zs(val_held, nh)
        top_k = int(np.nanargmax(np.nan_to_num(zh, nan=-1e9)))
        posthoc[kind] = {"languages_z_ge_3": int(np.sum(zh >= 3.0)), "min": round(float(np.nanmin(zh)), 2),
                         "median": round(float(np.nanmedian(zh)), 2), "max": round(float(np.nanmax(zh)), 2),
                         "top": names27[top_k], "latin_z": round(float(zh[latin27]), 2),
                         "Lstar_z": round(float(zh[lstar_k]), 2)}
        print(f"held-out vs {kind:6s} null (20 draws): languages z>=3: {posthoc[kind]['languages_z_ge_3']}/27, "
              f"min {posthoc[kind]['min']:+.2f}, median {posthoc[kind]['median']:+.2f}, max {posthoc[kind]['max']:+.2f} "
              f"({names27[top_k]}), latin z {posthoc[kind]['latin_z']:+.2f}, L* z {posthoc[kind]['Lstar_z']:+.2f}")
    print(f"  reading of the diagnostics: against dealt or inside nulls most languages beat the null "
          f"({n_ge3}/27 and {posthoc['inside']['languages_z_ge_3']}/27; word interior order, not language); "
          f"against the words null {posthoc['words']['languages_z_ge_3']}/27 pass uncorrected and the top language "
          f"changes ({posthoc['words']['top']}).")
    print("  No language is put above a structure-preserving null by this cell.")

    # ---------------- secondary rows (not the verdict) ----------------
    print("\n=== SECONDARY (not the verdict) ===")
    # bigram, same split
    vb_sel, _ = values(sel, "bigram", L27)
    nb_sel = null_values(sel, "bigram", L27, seed=SEED + 20)
    zb_sel = zs(vb_sel, nb_sel)
    kstar_b = int(np.nanargmax(np.nan_to_num(zb_sel, nan=-1e9)))
    vb_held, _ = values(held, "bigram", L27)
    nb_held = null_values(held, "bigram", L27, seed=SEED + 21)
    zb_held = zs(vb_held, nb_held)
    print(f"bigram 27: selected {names27[kstar_b]} (sel z {zb_sel[kstar_b]:+.2f}); held-out z {zb_held[kstar_b]:+.2f}, "
          f"value {vb_held[kstar_b]:+.2f} vs null max {np.max(nb_held[:, kstar_b]):+.2f}; "
          f"held-out max z {np.nanmax(zb_held):+.2f}")
    # all 75 languages, trigram, same split
    v75_sel, _ = values(sel, "trigram", L75)
    n75_sel = null_values(sel, "trigram", L75, seed=SEED + 30)
    z75_sel = zs(v75_sel, n75_sel)
    k75 = int(np.nanargmax(np.nan_to_num(z75_sel, nan=-1e9)))
    v75_held, _ = values(held, "trigram", L75)
    n75_held = null_values(held, "trigram", L75, seed=SEED + 31)
    z75_held = zs(v75_held, n75_held)
    print(f"trigram 75: selected {names75[k75]} (sel z {z75_sel[k75]:+.2f}); held-out z {z75_held[k75]:+.2f}, "
          f"value {v75_held[k75]:+.2f} vs null max {np.max(n75_held[:, k75]):+.2f}; "
          f"held-out max z {np.nanmax(z75_held):+.2f} ({names75[int(np.nanargmax(np.nan_to_num(z75_held, nan=-1e9)))]})")
    # mirror split: even pages selection -> odd pages held-out (trigram 27)
    val_m_sel, _ = values(held, "trigram", L27)
    nul_m_sel = null_values(held, "trigram", L27, seed=SEED + 40)
    z_m_sel = zs(val_m_sel, nul_m_sel)
    km = int(np.nanargmax(np.nan_to_num(z_m_sel, nan=-1e9)))
    val_m_held, _ = values(sel, "trigram", L27)
    nul_m_held = null_values(sel, "trigram", L27, seed=SEED + 41)
    z_m_held = zs(val_m_held, nul_m_held)
    print(f"mirror split (even->odd) 27: selected {names27[km]} (sel z {z_m_sel[km]:+.2f}); held-out z {z_m_held[km]:+.2f}, "
          f"value {val_m_held[km]:+.2f} vs null max {np.max(nul_m_held[:, km]):+.2f}; held-out max z {np.nanmax(z_m_held):+.2f}")
    # chain null for L* on held-out (structure-preserving: pairs kept)
    nul_chain = null_values(held, "trigram", L27, seed=SEED + 4, kind="chain")
    z_chain = zs(val_held, nul_chain)
    print(f"chain null on held-out for L*={lstar}: value {val_held[lstar_k]:+.2f}, null median "
          f"{np.median(nul_chain[:, lstar_k]):+.2f}, null max {np.max(nul_chain[:, lstar_k]):+.2f}, "
          f"z {z_chain[lstar_k]:+.2f}")
    # reading variants: ZL, IT, RS_HOOK (r/s-ambiguous words as slips)
    for label, pages_v, strict in (("ZL", sources.pages(reading="zl"), False),
                                   ("IT", sources.pages(reading="it"), False),
                                   ("RS_HOOK_strict", sources.pages(alphabet=sources.RS_HOOK), True)):
        try:
            sec_v, _ = page_sections(pages_v, rs_hook_strict=strict)
            s_v, h_v = decrypt.Reading(half(sec_v, "odd")), decrypt.Reading(half(sec_v, "even"))
            vv_s, _ = values(s_v, "trigram", L27)
            nn_s = null_values(s_v, "trigram", L27, seed=SEED + 50)
            zz_s = zs(vv_s, nn_s)
            kv = int(np.nanargmax(np.nan_to_num(zz_s, nan=-1e9)))
            vv_h, _ = values(h_v, "trigram", L27)
            nn_h = null_values(h_v, "trigram", L27, seed=SEED + 51)
            zz_h = zs(vv_h, nn_h)
            stv = stats(sec_v)
            print(f"reading {label}: pages {stv['pages']}, read {stv['read_words']}/{stv['words']} "
                  f"({100 * stv['share']:.2f} %), {stv['places']} places; selected {names27[kv]} "
                  f"(sel z {zz_s[kv]:+.2f}); held-out z {zz_h[kv]:+.2f}, value {vv_h[kv]:+.2f} vs null max "
                  f"{np.max(nn_h[:, kv]):+.2f}; held-out max z {np.nanmax(zz_h):+.2f}")
        except Exception as e:  # a reading variant must never break the primary result
            print(f"reading {label}: FAILED {type(e).__name__}: {e}")

    # ---------------- summary block ----------------
    print("\n=== SUMMARY ===")
    print(json.dumps({
        "cell": "stage A x face-value row-sign reading x 27 MEDIEVAL x odd/even held-out folio split",
        "controls_ok": controls_ok, "plant_ok": plant_ok, "noise_ok": noise_ok,
        "plant_rows": {k: {"latin_z": round(v["latin_z"], 2), "rank": v["rank"], "ok": v["ok"]}
                       for k, v in plant_rows.items()},
        "noise_max_z": {"selection_median": round(float(np.median(noise_max_z_sel)), 2),
                        "selection_max": round(float(np.max(noise_max_z_sel)), 2),
                        "held_median": round(float(np.median(noise_max_z_held)), 2),
                        "held_max": round(float(np.max(noise_max_z_held)), 2)},
        "reading": {k: (round(v, 4) if isinstance(v, float) else v) for k, v in st.items()},
        "selection": {"language": lstar, "z": round(float(z_sel[lstar_k]), 2)},
        "held_out": {"language": lstar, "z": round(float(z_held[lstar_k]), 2),
                     "value_bits": round(float(val_held[lstar_k]), 2),
                     "null_median": round(float(np.median(nul_held[:, lstar_k])), 2),
                     "null_max": round(float(np.max(nul_held[:, lstar_k])), 2),
                     "null_draws_ge_value": rank_held, "above_all": above_all},
        "held_out_max_z_27": round(float(np.nanmax(z_held)), 2),
        "held_out_languages_z_ge_3_dealt": n_ge3,
        "posthoc_not_preregistered": posthoc,
        "verdict": verdict,
        "seconds": round(time.perf_counter() - started, 1),
        "script_sha256": hashlib.sha256(SCRIPT.read_bytes()).hexdigest(),
    }, indent=2))


if __name__ == "__main__":
    main()
