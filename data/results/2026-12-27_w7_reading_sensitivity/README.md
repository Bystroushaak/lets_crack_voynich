# Reading sensitivity of the newest structural claims (I680, I681, I682, I683, I684, I686) under IT, rs_hook, bench='mark' and p/f merged

```toml
datum = "2026-12-27"
jmeno = "w7_reading_sensitivity"
rodina = ""
co = "Recomputes the newest structural claims (I680, I682, I684, I686) and the reading-layer sensitivity of I681 and I683 under REVA, ZL, Takahashi's IT, rs_hook, bench='mark' and p/f merged, with a word/unit inventory and candidate ZL-vs-IT scan disagreements."
otazka = "Do the newest structural claims change verdict when the manuscript is re-read with IT, with canon_alphabet.unit_readings(rs_hook=True), with bench='mark' or with p/f merged; and which ZL-vs-IT/REVA word disagreements are candidates for new eva-error entries?"
mira = "For each recomputed claim the same effect and z under every reading/profile (I686 core share vs same-length deal; I682 one-wayness of consecutive line-start pairs; I680 within-line FE OLS of t/(k+t) and has_ee; I684 extra sign at a line-start clash), counts of words/units changed by each profile, and counts/loci of disagreement candidates."
nula = "Each claim's own structure-preserving null, same code under each reading: same-length deal from inside lines (I686), starts dealt inside the paragraph / by line rank (I682), within-line fixed-effect OLS (I680), extra-sign flag dealt among lines with the same base-first sign (I684)."
kontrola = "Before manuscript numbers: I686 core-loss plant (drop core in half of a 500-word sample) gives z -27.78/-27.11/-28.46 (REVA/ZL/IT), unmodified sample z +0.35/+1.65/+0.97; I682 hidden-ring walk plant strength 0.25 gives z +18.03, weaker plant 0.10 gives z +2.98; I680 synthetic gallows-clock plant bG +13.77 (z +36.01), constant-rate negative bG -0.17 (z -0.45); I684 ZL recount reproduces the lab mark_when_needed direction (A 61 of 80 clashes marked vs null 40.8+-3.6, z +5.62; B 38 of 88 vs 31.7+-3.1, z +2.01)."
skript = "data/results/2026-12-27_w7_reading_sensitivity/reading_sensitivity.py"
verdikt = "partly"
vysledek = "I680, I682, I684 and I686 keep the same sign, strength and verdict under REVA, ZL, IT and all three alphabet switches (for example I686 B last-in-line z -17.60/-17.28/-16.69 and identical under rs_hook, merge_pf and bench_mark; I682 B z +6.97/+6.99/+7.70; I680 t-share n_gal +2.75/+2.76/+2.73, z +7.0); I683 is reading-sensitive because only 76.34% of ZL rare-word tokens are identically spelled in IT (though the lab run reports ZL and IT both at null), and I681 was not recomputed (static note only)."
fakta = []
skripty = ["data/results/2026-12-27_w7_reading_sensitivity/reading_sensitivity.py"]
soubory = ["data/results/2026-12-27_w7_reading_sensitivity/reading_sensitivity_run.txt", "data/results/2026-12-27_w7_reading_sensitivity/reading_sensitivity_results.json"]
data_v_gitu = true
vyplneno = "27 Dec 2026"
```

Brick W7.SOURCES.01 (wall W7, source-ambiguity auditor). Pre-registration was written before the run in
`voynich-ledger/logs/W7.SOURCES.01/prereg.json`. This brick does not duplicate the recomputation of I679 and I685
(W6.CONTROL.01 already red-teamed those two; both held in REVA, ZL and IT).

## What was run

From the repository root (one core, about 38 s wall, exit 0):

```
PYTHONPATH=scripts .venv/bin/python3 data/results/2026-12-27_w7_reading_sensitivity/reading_sensitivity.py \
  > data/results/2026-12-27_w7_reading_sensitivity/reading_sensitivity_run.txt
```

Output hashes (sha256): script `2b9f163b3c5f3040a727e3b26488b7c49fe093adb8d6a450cb906a6a8704940d`,
run `cba236bb008d3756a5aab3cb5971c4528ee8169ebab668d81e5bfca663729af2`,
results JSON `e4fd831f064546b6bff9d89ea562dca91573b770bc539e51caa91198bd0a15cc`.
All data come from `box.sources` (paragraph text, `kind="P"`). The ZL-only `starts.tsv` cut of E14
(`data/results/2026-12-16_attached/starts.tsv`) is used for I684 as in the lab run; it is a derived table, not raw data.

## 1. Reading-layer and alphabet-profile inventory

| text | pages | words | distinct written words |
|---|---|---|---|
| REVA (default) | 207 | 34,841 | 7,032 |
| ZL | 207 | 34,863 | 7,022 |
| IT (Takahashi) | 206 | 34,411 | 7,069 |

- **REVA vs ZL:** 162 of 34,835 aligned word keys differ (0.47%), on 28 pages (largest: f58r 48, f66r 40, f49v 29,
  f85r1 19; the rest single words from `remotefox_word_readings.tsv`). Only REVA 6 keys, only ZL 28 (word splits /
  variants on his pages). Classes: 38 rare-letter, 119 other, 5 r/s swap.
- **ZL vs IT:** 7,426 of 33,818 aligned keys differ (21.96%); only ZL 1,045, only IT 593. Classes: 6,874 other
  (mostly word division and spelling), 389 ZL rare-letter, 163 r/s swap. **IT is not a near-identical copy of ZL:**
  about one aligned word in five differs, including `f100r.24` `yk sheey cholsheody` (ZL) vs `yksheey chol sheody`
  (IT) and `f101r.4` `dairin` vs `daisin`.
- **REVA vs IT:** 7,464 of 33,802 keys differ (22.08%). REVA differs from ZL on the 26 rows of
  `remotefox_word_readings.tsv`, and there REVA equals IT only 3 times (ZL equals IT once); IT usually writes the
  scan-corrected final sign differently (`olcham` REVA vs `olchad` IT; `olain` vs `olaen`; `otain` vs `oteeen`).
- ZL paragraph words whose spelling contains rare/contested signs (rough regex categories after removing `ch/sh`
  benches; overlap allowed): bare `c` 109, lone `h` 194, `g` 121, `b` 15, `j` 9, `u` 7, `z` 4.
- Alphabet profiles on REVA (34,841 paragraph words):
  - `rs_hook`: canonical units unchanged, but **5,148 words get more than one reading** (5,338 ambiguous unit slots;
    bare `r`/`s` only, the `a` family keeps its `r`).
  - `merge_pf=True`: canonical units change in **348 words** (349 `f` -> `p`); 57 words have alternatives.
  - `bench='mark'`: canonical units change in **2,077 words (5.96%)**: 887 `cth` and 863 `ckh` (plus `cph`/`cfh` and
    bare `c`+gallows) become `^` + k/t/p/f; 58 words have alternatives. `ch`/`sh` are unchanged.

## 2. I686 -- core at the stops

Core = first cluster of gallows/benches (`(?:c[ktpf]h|[cs]h|[ktpf])+` on the written word, as in the lab
`core_at_stop`); comparison is the same-length deal of inside-line words (300 deals, seed 7; 0/300 in the lower tail
means p < 1/300). Cut matches the lab script (B: 1,807 last-in-line words; the fact's wheel-agent recount had 1,966,
so absolute numbers differ slightly from the fact row, but sign and z agree).

| reading | lang | place | n | core % | same-length null | z |
|---|---|---|---|---|---|---|
| REVA | B | last of a line | 1,807 | 54.68 | 67.59 +- 0.73 | -17.60 |
| ZL | B | last of a line | 1,807 | 54.51 | 67.40 +- 0.75 | -17.28 |
| IT | B | last of a line | 1,799 | 53.47 | 65.81 +- 0.74 | -16.69 |
| REVA | B | first of a line | 1,786 | 65.85 | 79.26 +- 0.62 | -21.56 |
| ZL | B | first of a line | 1,786 | 65.73 | 79.18 +- 0.66 | -20.28 |
| IT | B | first of a line | 1,776 | 67.85 | 81.20 +- 0.70 | -19.06 |
| REVA | B | last of a paragraph | 425 | 75.29 | 84.69 +- 1.54 | -6.09 |
| ZL | B | last of a paragraph | 425 | 75.29 | 84.69 +- 1.46 | -6.44 |
| IT | B | last of a paragraph | 433 | 74.83 | 83.74 +- 1.40 | -6.38 |
| REVA | B | before a drawing | 200 | 55.50 | 61.83 +- 2.52 | -2.52 (weak) |
| ZL | B | before a drawing | 200 | 55.50 | 62.21 +- 2.50 | -2.69 (weak) |
| IT | B | before a drawing | 194 | 55.15 | 61.18 +- 2.35 | -2.56 (weak) |
| REVA | A | last of a line | 859 | 55.18 | 70.40 +- 1.16 | -13.07 |
| ZL | A | last of a line | 861 | 54.94 | 70.04 +- 1.15 | -13.18 |
| IT | A | last of a line | 823 | 53.83 | 70.10 +- 1.06 | -15.36 |

- All three readings agree on every place: B last in line, first in line, last in paragraph; A last in line, first in
  line, last in paragraph, before a drawing. In B before a drawing the loss is weak in all three readings
  (z -2.5 to -2.7), as the fact says.
- **Alphabet switches:** a unit-based core (gallows/bench units, including bare `c`+gallows `ck/ct/cp/cf` and the
  `^` mark) gives **0 mismatches** with the written regex on 16,769 REVA B inside words under all four profiles, and
  identical numbers: last of line 54.68% vs 67.59 +- 0.73, z -17.60 for canon, rs_hook, merge_pf and bench_mark.
  `rs_hook` only re-reads bare r/s; `merge_pf` keeps p/f as a gallows; `bench='mark'` splits `cth` into `^`+`t` and
  leaves the gallows present.
- **Controls:** core-loss plant z -27.78 (REVA B), -27.11 (ZL B), -28.46 (IT B), 0/300 reach; unmodified sample
  z +0.35 / +1.65 / +0.97.

## 3. I682 -- one-wayness of consecutive line starts inside a paragraph

Pairs of different line starts, first line of the paragraph out; frequent starts (count >= 50) are the same nine
signs in every reading (`d y s q o t sh ch l` in B; `o d y q s sh t ch` in A). Nulls: starts dealt inside the
paragraph and dealt among lines of the same rank (300 deals, seed 1).

| reading | lang | paragraphs | pairs | own | inside z (reach) | rank z (reach) |
|---|---|---|---|---|---|---|
| REVA | B | 419 | 1,391 | 77.8 | +6.97 (0/300) | +4.51 (0/300) |
| ZL | B | 419 | 1,392 | 77.8 | +6.99 (0/300) | +4.52 (0/300) |
| IT | B | 413 | 1,369 | 81.9 | +7.70 (0/300) | +4.87 (0/300) |
| REVA | A | 232 | 1,014 | 71.8 | +8.24 (0/300) | +6.20 (0/300) |
| ZL | A | 232 | 1,014 | 71.8 | +8.24 (0/300) | +6.20 (0/300) |
| IT | A | 235 | 990 | 75.8 | +8.77 (0/300) | +7.14 (0/300) |
| REVA + rs_hook / merge_pf / bench_mark | B | 419 | 1,391 | 77.8 | +6.97 (0/300) | +4.51 (0/300) |

The three switches give exactly the same table (starts are `y d q ch sh t s o l`; none is p/f, r/s or a bench
gallows). Plant controls: hidden-ring walk strength 0.25 gives z +18.03; the weaker plant 0.10 gives only z +2.98
(so the measure has power at 0.25, weak power at 0.10; the manuscript's +6.97 is between the two). The REVA
numbers match the wheel-agent recount (z +6.7 / +4.3) and are close to the lab table (+7.6 / +4.5 in ZL).

## 4. I680 -- within-line gallows clock

Lab m62 code (`load_currier_lines`, `extract_records`, `line_fe_ols`; B, first and last word left out), run on
three readings, plus a unit-based variant on REVA across the alphabet switches.

| text | n | t: bG (z) per earlier gallows word | t: bO (z) | ee: bG (z) | ee: bO (z) |
|---|---|---|---|---|---|
| REVA | 8,881 | +2.75 (+7.02) | +0.71 (+1.18) | -2.76 (-7.90) | +1.13 (+2.10) |
| ZL | 8,882 | +2.76 (+7.05) | +0.67 (+1.10) | -2.76 (-7.91) | +1.14 (+2.12) |
| IT | 8,930 | +2.73 (+7.06) | +0.98 (+1.58) | -2.71 (-7.96) | +1.33 (+2.44) |
| REVA units, canon / rs_hook / merge_pf / bench_mark | 8,881 | +2.75 (+7.02) | +0.71 (+1.18) | -2.76 (-7.90) | - |

The unit-based variant (bench gallows mapped to their inner gallows; `bench_mark` splits `cth` into `^`+`t`) gives
identical numbers for all four profiles and agrees with the lab EVA code to two decimals. Our rerun of the m62
loader gives n = 8,881 (REVA) / 8,882 (ZL) / 8,930 (IT); the recorded lab run.txt shows 8,724 (ZL) / 8,779 (IT), a
small cut difference from the recorded version, while the coefficients agree to two decimals (ZL +2.76 z +7.0,
IT +2.73 z +7.1).
**Controls:** synthetic gallows-clock plant bG +13.77 (z +36.01); constant-rate negative bG -0.17 (z -0.45).

## 5. I684 -- extra sign at a line start

Direct recount on ZL `starts.tsv` (fixed clash set; null deals the extra-sign flag among lines with the same first
sign of the base, 500 deals):

| lang | lines / pairs | clashes | marked at clash | null | z | same-start pairs |
|---|---|---|---|---|---|---|
| A canon | 1,095 / 890 | 80 | 61 (76.3%) | 40.8 +- 3.6 | +5.62 (0/500) | 52 |
| A rs_hook | 1,095 / 890 | 80 | 61 | 40.8 +- 3.6 | +5.62 | 52 |
| A merge_pf | 1,095 / 890 | 80 | 61 | 40.8 +- 3.6 | +5.62 | 52 |
| A bench_mark | 1,095 / 890 | 80 | 61 | 40.9 +- 3.8 | +5.33 | 52 |
| B canon | 1,828 / 1,429 | 88 | 38 (43.2%) | 31.7 +- 3.1 | +2.01 (16/500) | 152 |
| B rs_hook | 1,828 / 1,429 | 89 | 39 | 32.5 +- 3.3 | +1.95 | 153 |
| B merge_pf | 1,828 / 1,429 | 88 | 38 | 31.7 +- 3.1 | +2.01 | 152 |
| B bench_mark | 1,828 / 1,429 | 88 | 38 | 31.6 +- 3.0 | +2.09 | 152 |

- Recount reproduces the lab `mark_when_needed` direction (A 61 of 80 vs 41.5, lab z +5.5; our null gives +5.62;
  B 38 of 88 vs 31.7, z +2.01; the fact's wheel-agent recount had A 72 of 92 vs 47.0, z +6.5, and a different line
  cut of 1,068 lines; our cut matches the lab's 1,095 lines / 890 pairs).
- **Alphabet switches change almost nothing:** `merge_pf` changes no clash (p and f are both gallows, no initial
  p/f couple appears in the clash set); `rs_hook` adds one clash in B (88 -> 89, 38 -> 39 marked) and leaves A
  unchanged; `bench='mark'` changes only the null slightly in A (z +5.62 -> +5.33) and one null draw in B
  (z +2.01 -> +2.09).
- **IT / REVA spelling proxy** (first word at the same locus, ZL mark flags kept because the extra-sign annotation
  is ZL-only): A 79 clashes, 60 marked (75.9%) in REVA; 81 clashes, 62 marked (76.5%) in IT. B 88 clashes, 38
  marked (43.2%) in REVA; 87 clashes, 37 marked (42.5%) in IT (3 of 1,828 B lines unmatched in IT). So even a full
  re-spelling of the base words keeps the clash counts and the marked share nearly unchanged. Limit: IT does not
  carry the extra-sign cut, so this is a proxy, not a full IT recount.

## 6. I683 and I681 -- static reading-layer notes (no full recount)

- **I683 (rare whole words meeting again):** the lab `company_dose` run reports ZL and IT both at the null (ratio
  1.03 against 1.16-1.29 for content), and its measure uses EVA whole-word strings, so the three alphabet switches
  cannot change it. **However, word identity is reading-sensitive:** in Currier B paragraph bodies (without first
  line), ZL has 18,237 tokens, 3,476 types, 1,177 rare types (>= 2 paragraphs), 10,268 rare tokens; only
  **7,839 of 10,268 ZL rare-token occurrences (76.34%)** are identically spelled in IT, and 1,080 of 1,177 rare
  types (91.76%) are still rare types in IT (REVA: 99.67% and 99.83%). So roughly a quarter of the rare-word graph
  is rebuilt by IT's word division/spelling; the null verdict is therefore a real reading-robustness result, but a
  full REVA recount of `company_dose` was not run here (see child brief W7.SOURCES.01.REVA_COMPANY).
- **I681 (bifolio/leaf likeness):** the 10 page 'knob' properties in lab m54 are computed from EVA word strings
  (`list[str]`); the alphabet switches cannot change them, REVA differs from ZL on the 28 pages listed above, and
  IT is already reported in the fact row (lab runs m54 and m57). No full REVA recomputation was run here (see child
  brief W7.SOURCES.01.REVA_BIFOLIO).

## 7. Candidate scan-vs-transcription disagreements (not scan-verified here)

ZL vs IT differ at 7,430 aligned word keys. Roughly classified (overlap allowed): 7,014 other (mostly word
division / spelling), 163 r/s swaps, 100 with a lone `h` in ZL, 61 with `g`, 60 with a bare `c`, 15 with `b`, 9 with
`j`, 7 with `u`, 1 with `z`. These are **candidates for eva-error review**, not readings verified on the scan:
- 30 r/s swap examples shown, all 30 outside `remotefox_word_readings.tsv` (e.g. `f101r.4` `dairin` ZL ->
  `daisin` IT; `f102r1.16` `doeoear` -> `doeoeas`; `f103r.26` `lotor` -> `lotos`; `f104v.17` `ais` -> `air`).
- ZL rare-letter words where IT reads differently include `f100r.12 chcthho` -> `chcthso`, `f100r.15 dareu` ->
  `dorean` (REVA `dariin` by the `u -> an/in` rule), `f100v.19 du` -> `dan` (REVA `din`), `f101r.4 cykeeo` ->
  `shkeeo`, `f102r2.2 azg` -> `amg`, `f103r.35 qokecar` -> `qokeear`. Full 40-row sample in
  `reading_sensitivity_results.json` (`eva_candidates`). The `lone_h` rows are mostly `sh`/`ch` + extra `e` or `y`
  spellings (`ykhey` vs `ykeey`, `qockhhey` vs `qockheey`) rather than the 87 lone-`h` words of the eva-errors page.

## Limits and what would show this was done wrong

- I686 relies on the lab core regex applied to the written EVA string; a unit-based core gives 0 mismatches on REVA B
  inside words, but the fact's wheel-agent recount uses a different line cut (B n = 1,966 vs our 1,807), so absolute
  shares/Z differ slightly from the fact row while the sign and significance agree in every reading.
- I684 B is weak in our fixed-clash null (z +2.01, 16/500) and the fact itself reports B as weak (+1.1); A is strong
  (z +5.62) in all readings and profiles.
- I684's IT/REVA proxy keeps ZL's extra-sign flag and cut; it cannot rule out a re-annotation of line starts in IT
  or a different E14 cut. `bench='mark'` changes `cth` to `^`+`t`; a line whose base starts `cth` was classified by
  the first token `cth` (canon) vs `^` (bench_mark); no A clash and no B clash changed because of it, one null draw
  moved in B.
- I682 plant at strength 0.10 gives only z +2.98; the measure has power at 0.25 (z +18.03), so small effects
  below ~0.1 are not excluded, but the manuscript effect (+6.97) is far above the null in all readings.
- I681 and I683 were not recomputed in full under REVA or the alphabet switches; the word-identity preservation
  numbers show where I683 could move (a quarter of rare tokens), not what the full graph ratio would be.
- What would show it was wrong: an implementation that reads raw EVA instead of `box.sources` would change the
  inventory; a bug in `first_unit_set` or the unit mapping for bench gallows would break the 0-mismatch check and
  the agreement of the four I680 profiles; a null that holds the clash set fixed for I684 would underestimate the
  null spread if the flag deal were meant to recompute clashes as well. All numbers above are in the recorded
  printout (`reading_sensitivity_run.txt`) and machine-readable JSON (`reading_sensitivity_results.json`).
