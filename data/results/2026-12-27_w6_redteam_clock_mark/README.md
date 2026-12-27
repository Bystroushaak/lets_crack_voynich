# Independent replication of I680 (within-line gallows clock) and I684 (extra sign at a line start): both claims reproduce, the recorded recount numbers do not trace exactly

```toml
datum = "2026-12-27"
jmeno = "w6_redteam_clock_mark"
rodina = ""
co = "Independent red-team replication of I680 (within-line gallows clock) and I684 (extra sign at a line start when the base clashes with the line above) from box.sources, with planted, shuffled and one-step-chain controls."
otazka = "Do I680 and I684 reproduce independently under planted and structure-preserving controls, and do the recorded numbers in the fact rows trace to a script and output?"
mira = "I680: within-line fixed-effects OLS coefficients bG (per earlier gallows word) and bO (per earlier other word) in percentage points and z for t/(k+t) and has_ee on interior k/t words of Currier B lines (REVA, ZL, IT). I684: marked-at-clash vs a 500-deal same-base-first null over starts.tsv (ZL), two cuts (starts letter/base; E14) and two paragraph segmentations (LENIENT, STRICT)."
nula = "I680: 500 one-step word-chain texts preserving line lengths and the word-level seam; 100 within-line word shuffles; synthetic CUMUL and POS plants. I684: same-base-first deal of the mark flag; synthetic COLLISION and INDEPENDENT mark plants."
kontrola = "CUMUL plant t bG +5.05 (z +6.8), ee bG -4.71 (z -7.5); POS plant t bG +4.84, bO +5.12; SHUFFLE mean |bG| 0.38 / 0.28 pp and 1 % |z|>=3; CHAIN bG_t +1.14 +- 0.48 pp, seam gap +23.19 vs +24.52 pp, observed REVA t above 0/500 draws and ee below 1/500. I684 COLLISION plant mean z +16.51 (A) / +21.55 (B), 20/20 texts; INDEPENDENT mean z -0.07 / +0.22, 0/30 and 1/30 texts. All gates passed."
skript = "data/results/2026-12-27_w6_redteam_clock_mark/redteam_clock_mark.py"
verdikt = "partly"
vysledek = "Both claims reproduce independently with all controls passing (I680 REVA: t bG +2.75 pp z +7.0, ee -2.76 z -7.9, chain-null p 0.002 / 0.004; I684 A: 92 clashes 73 marked vs 47.4 +- 4.1, z +6.2 lenient and 80/61 vs 40.9 +- 3.9, z +5.2 strict; B z +1.7 weak), but the fact rows' exact numbers do not trace: I680 quotes +2.84 / -2.79 (z +7.3 / -8.8) vs the lab and our +2.76 / -2.76 (z +7.0 / -7.9), and I684 quotes 1068 lines, 72 marked, 90 clashes, 39 marked, 35.4 +- 3.3, 89/500 vs our lenient 1294, 73, 92, 40, 33.5 +- 3.8, 28/500 (the lab's 61/80 and 38/88 are reproduced exactly)."
fakta = []
skripty = ["data/results/2026-12-27_w6_redteam_clock_mark/redteam_clock_mark.py"]
soubory = ["data/results/2026-12-27_w6_redteam_clock_mark/run.txt"]
data_v_gitu = true
vyplneno = "27 Dec 2026"
```

Brick `W6.REDTEAM.02` (parent `W6.CONTROL.01`). Pre-registration frozen before the final run:
`voynich-ledger/logs/W6.REDTEAM.02/prereg_v2.json` (definitions, nulls, thresholds, verdict rule).
All manuscript data come from `box.sources` (pages, words in the written reading, ZL/IT/REVA) and
`box.language.attached.evidence()` (`starts.tsv`); no lab or result-folder code is imported.

## Exact commands

```
cd lets_crack_voynich
PYTHONPATH=scripts .venv/bin/python3 data/results/2026-12-27_w6_redteam_clock_mark/redteam_clock_mark.py \
    > data/results/2026-12-27_w6_redteam_clock_mark/run.txt
```

Equivalent with uv: `PYTHONPATH=scripts uv run --no-sync --project . python data/results/2026-12-27_w6_redteam_clock_mark/redteam_clock_mark.py`.
`run.txt` sha256 `a1f028bc92ad598f8daf4cefb76e740aefca39cf06b150d4d970d65166b00898`;
script sha256 `0af14f9630f178dda02e5ef1a14d46a8f3c66306653f09bac55f398176f5e46e`.
The run took 70-120 s under shared load. A second run differed only in the elapsed-time line (removed);
the final output is byte-identical across runs.

## I680 - within-line gallows clock (Currier B, interior k/t words)

Definition: lines of at least 4 alphabetical words of Currier B pages; a gallows word contains any of
`k t p f`; a word is of type `k` or `t` only if exactly one of those four letters occurs. Interior
words (index 1..L-2) of type k/t in lines with at least 2 gallows words. `n_gal` / `n_oth` count
earlier words of the line with / without a gallows; `y_t` = 1 for `t`, `y_ee` = 1 if `ee` occurs.
Within-line fixed-effects OLS (group demeaning), classical z with df = n - G - 2; line-cluster-robust z
in brackets.

| reading | lines | recs | G | t: bG (z; cluster) | t: bO (z) | ee: bG (z; cluster) | ee: bO (z) |
|---|---:|---:|---:|---|---|---|---|
| remotefox (REVA) | 2409 | 8724 | 2081 | **+2.75 (+7.0; +6.2)** | +0.71 (+1.2) | **-2.76 (-7.9; -7.5)** | +1.13 (+2.1) |
| zl | 2409 | 8724 | 2080 | **+2.76 (+7.0; +6.2)** | +0.67 (+1.1) | **-2.76 (-7.9; -7.5)** | +1.14 (+2.1) |
| it | 2402 | 8779 | 2086 | **+2.73 (+7.1; +6.3)** | +0.98 (+1.6) | **-2.71 (-8.0; -7.5)** | +1.33 (+2.4) |

Manuscript seam gap (`q` start after `-y` minus after non-`-y`, REVA B lines): **+24.52 pp**.

Controls (run before the manuscript verdict):

| control | result | pre-registered threshold | passes |
|---|---|---|---|
| CUMUL plant (20 texts) | t bG +5.05 (z +6.8), bO -0.23; ee bG -4.71 (z -7.5), bO -0.15 | bG_t >= +1.5 z >= 3; bG_ee <= -1.5 z <= -3; bO_t <= +1.5 | yes |
| POS plant (20 texts, word index) | t bG +4.84, bO +5.12 (bO/bG 1.06); ee bG -3.12, bO -2.66 | bG_t >= +1.5, bO_t >= +1.5, bO/bG >= 0.5 | yes |
| SHUFFLE null (100, within line) | mean abs bG_t 0.38, abs bG_ee 0.28; 1.00 % with abs z >= 3 | <= 1.0 pp, <= 1.0 pp, <= 20 % | yes |
| CHAIN null (500, one-step word chain) | bG_t +1.14 +- 0.48 (mean z +2.6; 36.0 % z >= 3); bG_ee -1.70 +- 0.42 (mean z -4.4); seam gap +23.19 pp vs +24.52 | mean bG_t <= +1.5; observed above all 500 for t and below all 500 for ee; seam gap within +-5 pp | yes |

CHAIN null tail counts: observed REVA bG_t +2.75 has 0/500 chain draws >= it (p_upper 0.0020); observed
bG_ee -2.76 has 1/500 draws <= it (p_lower 0.0040). **Control gate I680: PASS.**

Numeric traceability (fact row vs lab m62 vs this run):

| | ZL t bG (z) | ZL ee bG (z) | IT t bG (z) | IT ee bG (z) |
|---|---|---|---|---|
| fact row I680 | +2.84 (+7.3) | -2.79 (-8.8) | +2.75 (+7.1) | -2.74 |
| lab m62 / m61 | +2.80 / +2.76 (+7.0 / +7.2) | -2.81 / -2.76 (-8.1 / -7.9) | +2.73 (+7.1) | -2.71 (-8.0) |
| this run | +2.76 (+7.0) | -2.76 (-7.9) | +2.73 (+7.1) | -2.71 (-8.0) |

The claim reproduces, but the fact's rounded numbers come from a recount that is not committed and
differs from the lab and from this independent implementation by 0.03-0.08 pp (z by 0.1-0.9). They
are within the tolerance declared in the pre-registration (0.25 pp, 1.5 z), so the numeric flags are
`ok`, but they are not exact.

## I684 - extra sign at a line start when the base clashes with the line above (ZL starts.tsv)

A clash is a body line whose base-first token equals the visible first sign of the line above (its
mark if it has one, otherwise its base-first sign). Null: the mark flag is dealt among all lines with
the same base-first sign (per-stratum binomial, 500 deals, seed 20261227). LENIENT = W6.RECOUNT.02
segmentation (non-plain line rows skipped without breaking the paragraph, page changes ignored, every
paragraph row starts a new paragraph); STRICT = lab `bodies_of` (paragraph broken by page change,
non-plain or shifted row). cut=letter uses `letter/base`; cut=e14 uses `first_glyph/rest` when `e14=1`.

| lang | segmentation | cut | lines | paras | pairs | clashes | marked | expected +- sd | z | reach |
|---|---|---|---:|---:|---:|---:|---:|---|---:|---:|
| A | LENIENT | letter | 1294 | 232 | 1062 | 92 | **73** | 47.4 +- 4.1 | **+6.21** | 0/500 |
| A | LENIENT | e14 | 1294 | 232 | 1062 | 92 | 73 | 47.3 +- 4.1 | +6.20 | 0/500 |
| A | STRICT | letter | 1095 | 205 | 890 | 80 | **61** | 40.9 +- 3.9 | **+5.22** | 0/500 |
| A | STRICT | e14 | 1095 | 205 | 890 | 80 | 61 | 40.8 +- 3.9 | +5.21 | 0/500 |
| B | LENIENT | letter | 1915 | 413 | 1502 | 92 | **40** | 33.5 +- 3.8 | **+1.72** | 28/500 |
| B | LENIENT | e14 | 1915 | 413 | 1502 | 93 | 40 | 33.6 +- 3.8 | +1.71 | 28/500 |
| B | STRICT | letter | 1828 | 399 | 1429 | 88 | **38** | 31.6 +- 3.7 | **+1.74** | 27/500 |
| B | STRICT | e14 | 1828 | 399 | 1429 | 89 | 38 | 31.6 +- 3.7 | +1.74 | 28/500 |

By hand (LENIENT letter cut): A hand 1 88 clashes / 71 marked, hand 3 4 / 2. B hand 2 46 / 19,
hand 3 43 / 19, hands 4 and 5 1 / 1 each, unknown hand 1 / 0.
Sensitivity (include the paragraph first line as a body line, lenient letter): A 1513 lines,
98 clashes, 79 marked, exp 52.7, z +6.00, 0/500; B 2446 lines, 105 clashes, 49 marked, exp 41.0,
z +2.02, 15/500. Secondary null pools on the LENIENT letter cut (exp, z): A rank_top (50.5, +5.77),
rank_both (49.5, +5.74), global (47.4, +6.07); B rank_top (36.4, +1.13), rank_both (35.8, +1.24),
global (33.5, +1.86).

Controls (run before the manuscript verdict): built on the real STRICT paragraph skeletons; a
COLLISION plant marks a clash with probability 0.85 and a non-clash line with 0.10; an INDEPENDENT
plant marks every line with probability 0.10, blind to the clash.

| lang | COLLISION plant (20 texts) | INDEPENDENT plant (30 texts) | passes |
|---|---|---|---|
| A | mean z +16.51, min +15.10, 20/20 with z >= 3 | mean z -0.07, 0/30 with z >= 3 | yes |
| B | mean z +21.55, min +20.30, 20/20 with z >= 3 | mean z +0.22, 1/30 with z >= 3 | yes |

**Control gate I684: PASS.** A holds; B is weak/not, as the fact says.

Exact-number comparison:

| | fact recount (LENIENT letter) | this run (LENIENT letter) | lab (STRICT letter) | this run (STRICT letter) |
|---|---:|---:|---:|---:|
| A lines | 1068 | 1294 | - | 1095 |
| A clashes / marked | 92 / 72 | 92 / 73 | 80 / 61 | 80 / 61 |
| A expected +- sd / z / reach | 47.0 +- 3.9 / +6.5 / 0/500 | 47.4 +- 4.1 / +6.21 / 0/500 | 41.5 +- 3.5 / +5.5 / 0/300 | 40.9 +- 3.9 / +5.22 / 0/500 |
| B clashes / marked | 90 / 39 | 92 / 40 | 88 / 38 | 88 / 38 |
| B expected +- sd / z / reach | 35.4 +- 3.3 / +1.1 / 89/500 | 33.5 +- 3.8 / +1.72 / 28/500 | 32.8 +- 3.3 / +1.6 / 27/300 | 31.6 +- 3.7 / +1.74 / 27/500 |

The lab's clash/marked counts (A 61/80, B 38/88) are reproduced exactly by the STRICT segmentation;
the fact's recount numbers (1068 lines, 72 marked, 90 clashes, 39 marked, 35.4 +- 3.3, 89/500) are
not reproduced verbatim by any of the four cuts tested (nor by including the first line, nor by
the alternative pools). The closest is the LENIENT cut: A 92 clashes and z +6.2 match, but 73
marked (fact 72), 1294 lines (fact 1068); B 92/40 vs 90/39, expected 33.5 vs 35.4, reach 28/500 vs
89/500. A recount definition that produces the fact's exact numbers was not found.

## Verdict and limits

- **I680: holds (reproduced).** Cumulative-gallows t growth and ee fall are strong in REVA, ZL and IT;
  the coefficient pattern (bG large, bO small) matches the CUMUL plant and differs from the POS
  plant (bO/bG 1.06). The observed slopes clear the one-step chain null (p 0.002 / 0.004), which
  itself reproduces the seam (+23.19 vs +24.52 pp) and produces a residual t slope of +1.14 pp and
  ee slope of -1.70 pp. The fact's rounded numbers trace imperfectly (see table).
- **I684: A holds, B weak/not (reproduced).** The test has power for a GlyphFirst-like collision rule
  (z +16.5 / +21.6 on plants), and B shows only z +1.7 (27-28 of 500 deals), far below the plants.
  The fact's exact recount numbers do not trace; the lab numbers do.
- **Limit on "not with the place of the word":** n_gal + n_oth equals the word index exactly, so the
  three predictors are collinear; the phrase is supported by the CUMUL-vs-POS coefficient pattern,
  not by a single regression that separates position from earlier gallows count.
- **Limit on the chain null:** classical z is overconfident under the chain null (mean chain z +2.6,
  36 % of chain draws have z >= 3 for t). The calibrated chain-null tail p-values (0.002 / 0.004)
  and the cluster-robust manuscript z (+6.2 / -7.5) are the defensible numbers.
- **Limit on I684:** starts.tsv is ZL only and the extra-sign cut is a corpus annotation (A21/E14),
  not a scan check; IT has no such annotation, so reading sensitivity of I684 could not be tested.
  B "not" is an absence of a strong effect, not proof of the word-choice mechanism.
- **Chain null vocabulary:** built from REVA B lines; ZL/IT observed slopes are within 0.03 pp of
  REVA, so the p-values carry over qualitatively.

## What would show this was done wrong

Counts N=8724 (IT 8779) and G 2080-2086 not matching the lab; lab m62 values not reproduced by the
same definitions; any plant, shuffle or chain control failing its pre-registered threshold; I684 A
losing z >= 3 in one segmentation or cut; the chain null failing to preserve the seam; the script
opening raw transcription files instead of `box.sources` / `box.language.attached.evidence()`; or a
verdict changed after seeing the results.
