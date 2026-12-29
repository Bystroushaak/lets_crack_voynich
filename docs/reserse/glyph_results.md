# Alphabet from images: milestone 1 (30 Sep 2026)

Context and plan: `glyph_alphabet.md`. The pipeline was built by an agent (Sonnet) in `scripts/glyphs/`, the end of the session interrupted its run; I ran the analysis and calibration again over its saved data.

## What is done

- **Scans:** 28 pages in full resolution from Yale IIIF in `data/scans/` (herbal f1r–f17v, f31r, f41r, f48r, f66r–f70r, balneological f75r–f77r, f88r, f99r, recipes f103r–f116r).
- **Pipeline** (`scripts/glyphs/`): `fetch_scans` → `segment` (ink vs. parchment, lines, connected pieces) → `align` + `words` + `consensus` (pairing words with the ZL3b transcription, keeping only words confirmed by a match) → `hmm` (splitting a word into EVA glyphs) → `glyph_crops` (crops, `data/scans/glyph_crops.pkl`) → `features` + `shapes` + `analysis` (clustering without labels, comparison with EVA) → `calibrate` (the same on artificially rendered text).
- Run from `data/`: `PYTHONPATH=../scripts uv run --project .. python ../scripts/glyphs/analysis.py` (35 s), `.../calibrate.py`.

## Data

4026 glyph crops with an EVA label, 15 labels (`a c d e h i k l n o q r s t y`; `ch` = `c` + `h` separately). **Almost all from [scribe 3](../../SCRIBES.md)** (3584; scribe 1: 142, 2: 269, 5: 31, 4: 0), because the recipe pages have the cleanest text.

## How to read the numbers

- **Pair AUC:** how well two signs can be told apart by shape (0.5 = not at all, 1.0 = perfectly). Checks: "shuffled" (labels randomly swapped, must be ~0.5) and "halves" (one sign randomly split into two groups, must be ~0.5).
- **5-NN agreement:** I take a crop, find the 5 most similar in shape; how often they have the same EVA label.
- **1:1 matching share (Bherzet's point 4):** shape clusters paired with EVA labels one-to-one (Hungarian algorithm); how many crops that pairing explains, against the same with shuffled labels.

## Výsledky

| | Voynich (mainly scribe 3) | artificial text, clean labels | artificial text, 25 % wrong labels | 40 % wrong |
|---|---|---|---|---|
| 5-NN agreement | 0.57 (shuffled 0.09) | — | 0.66 | 0.51 |
| 1:1 matching, 15 clusters | 0.33 (chance 0.11) | 0.37 (30 cl.) | 0.36 | 0.31 |
| `c`/`s` (ch/sh) | 0.88 | 0.99 | 0.90 | 0.86 |
| `k`/`t` | 0.78 | 1.00 | 0.91 | 0.86 |
| `a`/`o` | 0.87 | 0.98 | 0.87 | 0.81 |
| `e`/`c` | 0.92 | 0.96 | 0.83 | 0.77 |
| `n`/`r` | 0.83 | 1.00 | 0.91 | 0.82 |
| `o`/`e` | 0.93 | 0.96 | 0.86 | 0.80 |

- All checks (shuffled, halves) ~0.5 ✓.
- **Voynich behaves like text made of different letters with ~25–40 % wrong labels.** No pair of EVA signs fell to 0.5 → **at this resolution EVA distinguishes nothing needlessly**; all pairs differ in shape about as much as different letters do.
- Hardest to separate: `a`/`e` 0.72, `h`/`i` 0.77, `k`/`t` 0.78, `l`/`r` 0.79, `l`/`n` 0.79. `a`/`o` in the same context 0.69 (only 96 crops).
- **`k`/`t` (and `ch`/`sh`):** they differ in shape (0.78 / 0.88), but behave the same ([earlier measurement: nothing predicts the choice](../archiv/EXPERIMENTY_do_2026-10-29.md#co-rozhoduje-mezi-k-a-t)) → **[two shapes, one letter](../archiv/EXPERIMENTY_do_2026-10-29.md#2-volne-varianty-dva-tvary-jedno-pismeno)**, exactly Bherzet's "shape + behavior" combination: different shape, same behavior = variant of the hand.
- Transfer between scribes (learned on scribe 3): scribe 2 0.45, scribe 1 0.24 → the hands differ more than would be expected from the same alphabet written by another hand; but scribe 1 has only 142 crops.


## Cleaning crops by width (`scripts/glyphs/clean.py`)

Only crops whose width is close to the median width of their label are kept (the shape does not enter the filter, so it cannot manufacture separability).

| width relative to the median | crops | 5-NN agreement | 1:1 matching (k = 15) | k/t | n/r | c/s | a/o |
|---|---|---|---|---|---|---|---|
| no filter | 4026 | 0.57 | 0.33 | 0.78 | 0.83 | 0.88 | 0.87 |
| 0.7–1.4× | 1954 | 0.66 | 0.38 | 0.84 | 0.91 | 0.96 | 0.87 |
| 0.8–1.25× | 1327 | 0.69 | 0.44 | 0.89 | 0.94 | — | 0.81 |
| 0.85–1.15× | 905 | 0.69 | 0.41 | — | — | — | 0.79 |

- Cleaning raises almost everything (as expected for truly different letters with noise in the labels).
- **Exception `a/o`:** with cleaning the separability FALLS (0.87 → 0.79; in the same context already earlier 0.69, n = 96). They differ in behavior (`a` before `i/in`, `o` in `ol/or/qo`), in shape they shade into each other → after inspecting the previews (`images/glyphs/label_a_clean.png`, `label_o_clean.png`) MOST LIKELY AN ARTIFACT: `o` crops often catch a stroke of the neighboring glyph (a horizontal stroke from the `ch` before it, a vertical stroke after it) and `o` + stroke looks like `a`. Only better cutting of words into glyphs will decide.

## Weaknesses

- **Splitting a word into glyphs is the biggest source of errors:** cluster k15/14 (978 crops) is a bin for crops spanning 2–3 glyphs (`cco`, `ol`, pieces of words), see `images/glyphs/cluster_k15_14.png`. On the other hand clean clusters exist (k23/2 = 78 gallows `k`, all the same shape).
- Shape features are weak: even clean artificial text gives a 1:1 matching of only 0.37 (NMI 0.52).
- Almost only scribe 3; scribe 4 is missing entirely.
- The calibration is on rendered script, not on a real manuscript with a known script (step 2 of the plan is still missing).

## Next steps

1. Throw out bad crops: HMM split confidence, glyph width, number of connected pieces; goal: bring wrong labels below 15 %.
2. Better shape features (HOG / a small network trained contrastively on pairs "the same glyph in two copies of a word").
3. More pages from scribes 1, 2, 4, 5 → hand model by scribe.
4. Calibration on a real manuscript with a known script (Gothic Latin because of the strokes `i/n/m/u`; a script we cannot read).
5. Only then look for hidden distinctions (one EVA sign = two shapes); with today's noise they would be lost.


# Milestone 2 (30 Sep 2026): better cutting, more scribes, hand model, calibration on Gothic Latin

Everything from milestone 1 stayed untouched (`glyph_crops.pkl`, `words.pkl`, old scripts, the sections above). The new data sit alongside: `scans/lines.pkl`, `lineres.pkl`, `glyph_crops2.pkl`, `gothic_*`. Run from `data/`: `PYTHONPATH=../scripts uv run --project .. python ../scripts/glyphs/<script>.py`.

## How to read the new numbers

- **Cutting error (label error):** the share of crops that are not the one glyph the transcription assigned to them (a piece of a glyph, two glyphs, nothing). On synthetic lines it can be computed exactly (we know the true positions), on real ones only estimated.
- **Estimate by eye (audit):** 96 random crops on one folio (`images/glyphs/audit_*.png`, above each a number, the label and the word with the glyph marked); I count those that are clearly not one clean glyph. It is subjective, error ±5 points.
- **5-NN agreement:** I take a crop, find the 5 most similar in shape and check whether they have the same EVA label (by chance ~0.09 would come out).
- **1:1 matching share (Hungarian):** shape clusters (KMeans without labels) are paired with labels each with one; the share of crops that this pairing explains. The "null" check = the same with shuffled labels (~0.10).
- **NMI:** how much information about the EVA label is in the cluster (0 = nothing, 1 = everything).
- **Pair AUC:** how well two labels can be told apart by shape (0.5 = cannot, 1.0 = flawlessly); "halves" = a check where one label is randomly split in two (must come out ~0.5); "same-context" = only crops with the same preceding and following glyph, so that the neighbor cannot be used as a hint.
- **Effective label noise:** at what level of randomly swapped labels on synthetic text (the 5-NN agreement curve) the same agreement comes out as on the real data. It is an upper bound, because real hands overlap in shape more than an artificial font (see the calibration on Gothic below).

## 1. Cutting into glyphs

### What was wrong in M1 (measured on 1222 words that passed the match)
- 37 % of words have a width outside ±25 % of the median of the same word; 10 % have a gap ≥ 32 px inside (the "word" is two words). A retrospective look at the montage: word boxes often covered neighboring words or a piece of a word, and the HMM then faithfully cut them up according to the labels.
- An unstated source of error: line tracing assumes a single block with even line spacing. Balneological pages and part of the herbal have paragraphs separated by pictures (f80r: five blocks), so a line in the band did not correspond to a line of the transcription even approximately. That is why M1 had almost only scribe 3 (recipes, one regular column).

### What I did (`linehmm.py`, `blocks.py`, `gates.py`)
1. **Line HMM** (`linehmm.py`): one Viterbi over the whole line with the order of glyphs from the transcription. States: 3 substates per glyph (each with a minimum length of 2 columns, narrow `i`, `l` with 1), a gap between words, an optional gap inside a word, optional "junk" between words (stars, stains), line margins. Empty columns inside a glyph are expensive. Durations and shapes are learned by hard EM, only words with consistent widths enter the learning. So word and glyph boundaries are searched for jointly, not one after the other.
2. **Block tracing** (`blocks.py`): for each paragraph from the transcription (number of lines) dynamic programming finds the ridge of lines in the ink profile; each paragraph (or connected group) is then traced with the old tracer. For each page the better of the two methods is selected by score (only glyph sizes, never shape) (`crops2.keep_best_method`). 3782 lines (1876 by the old + 1906 by the new method) on 76 pages; the relaxed tokenizer also accepts `?`, `@NNN`, `[a:b]` (as a placeholder sign) and `<->` (as a gap).
3. **Gates** (`gates.py`): size only. Glyph width relative to the label median after subtracting the line scale (`glyph band`), the largest glyph deviation in a word (`word deviation`), ink area 0.55–1.8× median, height ≥ 0.6× median, the largest connected piece ≥ 65 % of the ink (against "speckle"), ≥ 40 px of ink. Three levels: **clean** (0.5 / 0.3), **strict** (0.7 / 0.4), **loose** (0.9 / 0.5).

### Numbers
**Synthetic lines** (real EVA text, a foreign font, random shifts and overlaps, `noise.py`; correct = overlap with the true glyph ≥ 0.5):

| | cutting error without gates | with gates | kept |
|---|---|---|---|
| M1 word HMM (got the correct word boundaries, 120 lines) | 14.7 % | 4.4 % (width 0.7–1.4×) | – |
| M2 line HMM (no word boundaries, 700 lines) | 13.4 % | strict 1.0 %, loose 2.1 % | 65 %, 74 % |

**Real data, estimate by eye** (scribe 3 for M1, otherwise by folio):

| set | clearly bad crops out of 96 |
|---|---|
| M1, no filter (scribe 3) | ~50 % |
| M1, width band 0.7–1.4× (scribe 3) | ~30 % |
| M2 strict, scribe 3 | ~9 % |
| M2 strict, scribe 2 | ~15 % |
| M2 clean, scribe 1 / strict, scribe 1 | ~13 % / ~25 % |
| M2 clean, scribe 5 | ~16 % |

**Effective noise by the synthetic curve** (5-NN agreement of the real data → the level of randomly swapped labels that gives the same agreement; curve: 0 % → 0.945, 10 % → 0.86, 20 % → 0.76, 30 % → 0.66, 40 % → 0.55):

| | 5-NN | effective noise (upper bound) |
|---|---|---|
| M1, whole (mainly scribe 3) | 0.57 | ~38 % |
| M1, width band | 0.66 | ~30 % |
| M2 scribe 3 clean / strict / loose | 0.85 / 0.80 / 0.75 | 11 % / 16 % / 21 % |
| M2 scribe 2 clean / strict | 0.77 / 0.69 | 20 % / 26 % |
| M2 scribe 5 strict, scribe 1 strict | 0.62 / 0.51 | 34 % / >40 % |

The two methods agree on scribe 3: the noise is below 15 % (by eye ~9 %, curve ≤ 16 %, and that is an upper bound). Real Gothic script (below) gives, with the same gates, a 5-NN of only 0.82–0.87, not 0.945 as the artificial one; when the ceiling is moved there, the noise of scribe 3 comes out around 5 %. **The goal < 15 % is met for scribe 3 and (by eye) 2; for scribes 1 and 5 only at the clean level, where there are few crops; scribe 4 not met.**

Beware of selection bias: EM learns on words with consistent widths and the gates also go by widths, so the result is "regular glyphs". But irregular yet real variants (very wide `m`, `p`, `f`) are lost (`p` has 46 crops left, `f` 17, `g` 0 out of 627, 151, 39).

## 2. More scribes: number of crops after the gates

| level | scribe 1 | scribe 2 | scribe 3 | scribe 4 | scribe 5 |
|---|---|---|---|---|---|
| no gates (raw HMM output) | 12807 | 33351 | 26831 | 1945 | 4433 |
| clean | 562 | 2346 | 4066 | 32 | 304 |
| strict | 1061 | 4172 | 5584 | 73 | 524 |
| loose | 1617 | 6068 | 7063 | 135 | 757 |
| width 1.0 / 0.55 | 1889 | 7139 | 7760 | 167 | 910 |

- Goal ≥ 800: **scribe 1 met from strict, scribes 2 and 3 with a large margin, scribe 5 on the edge (757 loose, 910 at 1.0/0.55, where the noise is higher), scribe 4 not met (32–226).**
- Scribe 4: in the transcription he has straight text (type P) of only ~2400 glyphs, and that on diagrams (f67r2 is a star map with scattered text, f68v, f70r2 …), where line tracing does not hold. Most of his text (thousands of glyphs) is in the circles and rays of diagrams and the zodiac and would require a polar unrolling; I did not do that.
- New scans downloaded: f3v–f6v, f16r–f22v, f24r/v, f35v, f37v, f93r, f100r (scribe 1), f75v–f84v (scribe 2), f41v, f48v, f57r, f66v (scribe 5), f68v, f69r, f67v (scribe 4); in total 77 scans (`fetch_more.py`).

## 3. Hand model by scribe (`hand.py`, images `images/glyphs/hands_<tier>_<letter>.png`)

The shape space is shared (PCA with 30 components over all scribes), so it can be measured across them.

| scribe | crops (strict) | variance within a label | distance between labels | ratio between/within | 5-NN |
|---|---|---|---|---|---|
| 3 | 5542 | 185 | 314 | 1.69 | 0.80 |
| 2 | 4144 | 275 | 334 | 1.22 | 0.69 |
| 5 | 510 | 226 | 203 | 0.90 | 0.56 |
| 1 | 1004 | 250 | 181 | 0.72 | 0.49 |

The "between/within" ratio says how many times the distance between the centers of letters is larger than the variance of the same letter (higher = letters better distinguishable). The ordering mirrors the label noise (the cleanest scribe 3 is at the top), so it **does not say that scribe 1 writes "less legibly"**, only that his data are dirtier (faded ink, speckle).

**Transfer between scribes** (5-NN learned on the row, tested on the column, balanced accuracy over labels present in both; strict):

| train \ test | 1 | 2 | 3 | 5 |
|---|---|---|---|---|
| 1 | – | 0.43 | 0.51 | 0.50 |
| 2 | 0.38 | – | 0.67 | 0.59 |
| 3 | 0.43 | 0.64 | – | 0.65 |
| 5 | 0.47 | 0.62 | 0.71 | – |

Scribes 2, 3, 5 transfer to each other (0.59–0.71, compare 0.56–0.80 within a scribe, chance ~0.07), hand 1 does not take part (0.38–0.51). In the image `hands_strict_k.png` scribes 2, 3, 5 have the same gallows `k` (two verticals with a crossbar), whereas the `k` of scribe 1 is a different shape, which agrees with Davis ([scribes are recognized](../../SCRIBES.md) mainly by gallows). `hands_strict_a.png`: `a` looks the same for 2, 3, 5, for scribe 1 `a` and `o` get mixed (AUC a/o = 0.51 for scribe 1, 0.89 / 0.95 / 0.78 for 2, 3, 5).

**Pairs by which hands they can be separated in** (strict; only pairs measurable in ≥ 3 scribes, threshold 0.75 = separable, 0.65 = not):
- **separable in all measured hands: 76 pairs** (almost everything, e.g. a/d, a/k, c/d, d/e, e/k, e/l, i/k, k/o, q/t, s/t; these are "real letters" in this sense).
- **only in some hands (4 pairs): a/o (scribe 1 = 0.51), c/e (scribe 5 = 0.54), e/s (scribe 1 = 0.58), k/t (scribe 2 = 0.61, scribe 3 = 0.80, scribe 1 = 0.86 from little data).** At the loose level a/s, c/s, h/s are added.
- **Hardest to separate by ranking across scribes:** c/s, k/t, e/s, o/s, c/e (strict); k/t, c/s, e/s, c/e, o/s (loose). The ordering of pairs agrees between scribes (Spearman 0.61–0.84 over ~55–105 pairs), so the "hard pairs" are hard for all, not chance.
- Beware: `s` is rare and quite a few foreign neighbors flow into it, which is why it is in many "hard" pairs; that need not be a property of the script.

## 4. Pairs, 1:1 matching and i/ii/iii against M1

**Pairs (AUC by shape; pooled = all scribes, max 2500 crops per scribe; "SC" = same context):**

| pair | M1 raw | M1 width band | M2 clean pooled | M2 strict scribe 3 | M2 strict scribe 3, SC |
|---|---|---|---|---|---|
| c/s (ch/sh) | 0.88 | 0.96 | 0.76 | 0.75 | 0.78 |
| k/t | 0.78 | 0.84–0.89 | 0.78 | 0.79 | 0.80 |
| a/o | 0.87 | 0.87 → 0.79 (narrower band) | 0.93 | 0.95 | 0.91 |
| e/c | 0.92 | – | 0.88 | 0.91 | – |
| r/s | – | – | 0.94 | 0.93 | – |
| n/r | 0.83 | 0.91–0.94 | 0.96 | 0.95 | 0.82 |
| d/l | – | – | 0.95 | 0.93 | – |
| p/f | – | – | – | – | 0.70 (159/36, without gates, with a check 0.56) |
| y/g | – | – | – | – | `g` has 0 crops after the gates |
| cth/ckh (t vs k between c and h) | – | – | – | – | 0.72 pooled strict, n = 17/24 |

What changed:
- **a/o:** in M1 the separability fell with cleaning (0.87 → 0.79) and the suspicion was a cutting artifact. Now with better cutting it grows to 0.93–0.96, even in an identical context (0.88–0.91). **Confirmed: the drop in M1 was an artifact.**
- **c/s (ch/sh) and k/t:** in M1 c/s came out 0.88–0.96, now 0.71–0.78, and that stably across all gates (0.70–0.76 from "nothing" to "strict") and in an identical context (0.71–0.80). So they are not two almost identical letters (the AUC would be ~0.5, the "halves" check 0.49–0.53), but they belong among the hardest to separate pairs in all hands. This agrees with the [earlier result "different shape, same behavior"](../archiv/EXPERIMENTY_do_2026-10-29.md#2-volne-varianty-dva-tvary-jedno-pismeno), only with a markedly lower degree of shape difference than in M1.
- `n/r`, `l/r` remain well separable even in the same context (0.89–0.98); `d/l` is 0.91 without restriction, but only 0.66 (pooled strict) when the neighbor is controlled, so part of the `d/l` separation is done by context.
- **cth/ckh:** 0.72 (n = 17/24) down to 0.61 in loose; too little data for a conclusion.
- **p/f, y/g:** not measurable after the gates (see above), the only p/f number is without gates and rough.

**1:1 matching** (k = 15 clusters, KMeans without labels → Hungarian assignment to EVA labels):

| | share explained by the matching | null (shuffled labels) | 5-NN | NMI |
|---|---|---|---|---|
| M1 raw | 0.33 | 0.11 | 0.57 | – |
| M1 width band | 0.38–0.44 | – | 0.66–0.69 | – |
| M2 pooled clean / strict / loose | 0.44 / 0.38 / 0.34 | 0.10 | 0.78 / 0.70 / 0.60 | 0.43 / 0.35 / 0.28 |
| M2 scribe 3 clean / strict / loose | 0.44 / 0.41 / 0.39 | 0.10 | 0.85 / 0.80 / 0.75 | 0.47 / 0.42 / 0.39 |
| M2 scribe 2 clean / strict / loose | 0.43 / 0.37 / 0.34 | 0.11 | 0.77 / 0.69 / 0.64 | 0.45 / 0.39 / 0.36 |
| **Gothic Latin** (15 most frequent letters, 4000 crops, k = 15) clean / strict / loose; first number = start by number of minims, in brackets start with nominal EVA widths | 0.51 / 0.45 / 0.48 (0.42 / 0.41 / 0.41) | 0.11 | 0.87 / 0.85 / 0.82 (0.83 / 0.82 / 0.80) | 0.53 / 0.46 / 0.47 (0.45 / 0.42 / 0.42) |
| artificial text (clean labels, strict) | 0.50 | – | 0.945 | – |

Scribe 3 at the clean and strict levels reaches, on the same measure (4000 crops, 15 classes), the values of a real Gothic manuscript alphabet. Which clusters pair best (scribe 3, strict): `k` (85 % purity), `d` (64 %), `l` (67 %), `n` (50 %), `i` (68 % of the label in one cluster). Worse `a` (4 %), `c` (0 %), `s` (1 %), `t` (22 %), `e`, `h` (~31 %): blind clustering merges the round small letters (a, o, e, c) into two or three clusters, although with a teacher `a`/`o` can be separated at 0.95.

**i / ii / iii** (`iruns2.py`): for each run of `i`, vertical strokes (peaks of the column profile) are counted from the ink, independently of the cuts inside the run.
- 1 × `i`: 99–100 % of runs have 1 stroke; 2 × `i`: 93–100 % have 2 strokes (n = 96–258 depending on the gate, individually for scribes 2 and 3 the same); 3 × `i`: n = 14, of which 57 % three strokes (only without gates).
- Without gates 89 % (1×) and 64 % (2×, 30 % have 1 stroke) come out. The gates select words with regular widths, so part of the "perfect agreement" is manufactured by the selection. But the fact that *in well-aligned words* `ii` really makes two strokes and the width of `ii` is double (28 px against 13–14 px) is a strong trace that [it is a count, not a habit](../archiv/EXPERIMENTY_do_2026-10-29.md#je-pocet-carek-i-ain-aiin-zvyk-pisare); the vote on `iii` (lack of data) says nothing yet.

## 5. Calibration on a real manuscript (`gothic.py`, `gothic_run.py`)

The manuscript: Leipzig UB, Ms 758 (Bohemia, ~1320–40, textualis libraria, 15 pages, 459 lines) from CREMMA-Medieval-LAT (HTR-United, data license on GitHub). Downloaded scans and ALTO XML are in `data/scans/gothic/`. The transcription was used **only to supply the order of letters** (base letters without combining diacritics, other signs as a placeholder `*`) and for evaluation; the entire rest is the same pipeline as for Voynich: line HMM with a flat start, EM, gates, clustering without labels. Lines (height) I took from the XML, did not search for them.

| | 5-NN | 1:1 clusters (k = number of letters) | NMI |
|---|---|---|---|
| flat start with nominal EVA widths (`i` 0.5, `u` 1.0, `n` 0.9, `m` 1.6) | 0.85 / 0.83 / 0.81 (clean / strict / loose) | 0.45 / 0.42 / 0.42 | 0.49 / 0.46 / 0.46 |
| flat start with the number of minims (`i` 1, `u` 2, `n` 2, `m` 3) | 0.88 / 0.86 / 0.85 | 0.46 / 0.47 / 0.40 | 0.49 / 0.49 / 0.45 |

**Minims i/u/n/m:**
- With nominal EVA widths the HMM **fails on minims**: the label `u` gets only one stroke (100 % of `u` crops have 1 peak, by the script they have 2) and `u` then clusters with `i` (in a cluster 1127 `i` + 629 `u`). Alignment by labels cannot split rows of minims if it does not have the right idea of the width.
- With widths by the number of minims the strokes in the ink come out correctly (`i` 1.00 one stroke, `u` 0.98 two, `n` 1.00 two, `m` 0.85–0.97 three).
- **Blind clustering (4 clusters) on shape without width:** distinguishes `i` (one minim) from {`u`, `n`, `m`} (ARI 0.52–0.57), but does not distinguish `u`, `n`, `m` even with added width and height (a cluster of 489 `u` + 524 `n` + 363 `m`). With a teacher the pair AUC is 0.95–1.00 (even in the same context 0.92–1.00).
- Conclusion for Voynich: unsupervised shape suffices for "how many minims" (1 vs. more), not for "which letter with two minims". The number of strokes of `i` in `ii` can be measured (see above), the distinction `in` vs. `iin` would have to be verified by the same route.
- For rarer differences in Gothic: c/e 0.96–1.00, a/o 1.00, d/l 1.00, r/s 0.99–1.00, f/s 0.89–0.95, t/c 0.94–0.97. That is, truly different letters come out ~1.00, whereas Voynich has several pairs at 0.7–0.8 (c/s, k/t, for scribe 5 also e/c).

## What is still broken

- **Scribe 4 is missing** (73 crops strict). It would need an unrolling of circular and ray texts.
- **Scribes 1 and 5** have dirtier data (faded ink, speckle, ticked corrections, two columns with `<->` on f41/f48), clean remain 300–560 crops and noise around 13–16 % (by eye) only at the clean level; at ≥ 800 ~25 % comes out (scribe 1 strict).
- **Rare letters** (`p`, `f`, `g`, `m`, `x`) fail almost entirely at the width gates; for `p/f`, `y/g`, `cth/ckh` there is little data.
- **Cutting of minims depends on the idea of widths:** I have `i` from M1 as 0.5, the Gothic test showed that a wrong idea of the width of `u` breaks the whole class. For Voynich we have no independent idea of widths (`in`, `iin`, `m`), so the same error may be there, one the gates do not see (similar widths, but wrong strokes).
- **Blind clustering** merges the round small letters (a/o/e/c) and does not distinguish rows of minims; the other truths about "real letters" come from the method with a teacher (AUC by pairs).
- **Selection bias** of the gates (see above) is the main risk of interpretation: we measure what can be aligned regularly.
- Step 5 (Gothic) uses a different manuscript than Yale Beinecke (only CREMMA-LAT with a transcription was available), and the rough conversion of the transcription (without abbreviations, combining diacritics removed) makes errors in the number of glyphs for abbreviations; in the numbers they show up as noise.

## Code (new files in `scripts/glyphs/`)

`fetch_more.py` (scans), `lines.py` + `build_lines.py` (line bands), `blocks.py` (paragraph ridge DP), `linehmm.py` (line HMM, EM), `linereal.py` (run on Voynich), `crops2.py` (crops + method selection per page), `quality.py`, `gates.py` (gates), `synth2.py`, `segeval.py`, `noise.py` (synthetic calibration), `analysis2.py` (M1 vs M2 analysis), `hand.py` (hand model), `iruns2.py` (strokes of `i`), `gothic.py`, `gothic_run.py` (calibration), `audit.py`, `segview.py` (cuts over the ink). Images: `images/glyphs/audit_<level>_s<scribe>.png`, `audit_m1_*.png`, `audit_gothic_strict.png`, `hands_<level>_<letter>.png`, `segview_*.png`.


# Milestone 3 (30 Sep 2026): hidden letters: does some EVA glyph hide two letters?

Code: `scripts/glyphs/hidden_lib.py` (library), `hidden_run.py` (run: `voynich [scribes]`, `loose`, `wide`, `montage`, `gothic`), `hidden_probe.py` (probes of candidates and the power test). Run from `data/`: `PYTHONPATH=../scripts uv run --project .. python ../scripts/glyphs/hidden_run.py voynich 321`. Input: crops of milestone 2, strict gate (scribes 3 and 2 mainly, scribe 1 separately), features the same as in `analysis2` (thumbnail + width + vertical extent, PCA 30). The tables are from one run; the numbers do not change from run to run (everything has a fixed seed).

## How to read the numbers

- **Blind split (k = 2, 3):** KMeans without labels inside one glyph and one scribe; beforehand a cluster smaller than 8 % is removed (clipped pieces, stains).
- **Silhouette z:** by how many standard deviations the silhouette of the split is above the split of Gaussian data with the same covariance. Beware: it comes out high almost everywhere (the data have heavy tails), so by itself it proves nothing.
- **stab (stability):** the split is made separately on even and odd pages and compared (ARI); 1 = the same split, 0 = each half splits differently. A real subshape must have high stability.
- **AUC between clusters vs. random halving:** the AUC of separating two clusters is always ~1.00 (the clusters are separate by definition), even for Gaussian noise; random halving gives 0.4–0.55. That is why AUCs are not taken as evidence, stability is the main thing.
- **Errors removed by context:** a held-out prediction of the choice of subshape from context (learning on even pages, test on odd and vice versa) against "always the predominant subshape"; 0 = context does not help. Below the line is the permutation p-value (shuffled subshapes).
- **Dual test context → shape (new, markedly more sensitive):** it does not need a blind split. A Gaussian model of shape (10 principal components) with a mean dependent on context is held out on unseen pages; "gain" = by how many nats per crop it predicts the shape better from the real context than from a shuffled one, "z" = the same in standard deviations of the shuffling (300 shufflings). Contexts: `all` = position in the word + previous + next glyph + last glyph of the previous word, and separately `pos` `prev` `next` `pw` `line`. Word identity is not used in the dual test.

## Why two methods: the blind split fails in the checks

The check "I know that it is two letters" is decisive:

| check (two labels merged into one) | blind split knows the truth (ARI) | stability k=2 | dual z / gain | context predicts the TRUE label |
|---|---|---|---|---|
| **a+o, scribe 3** (positive) | 0.00 | 0.00 | **16.9 / 0.86** | 71 % of the remaining errors gone |
| **a+o, scribe 2** | 0.01 | 0.01 | **13.1 / 0.72** | – |
| a+o, scribe 1 (the hand does not distinguish them, AUC 0.51) | 0.03 | 0.10 | 1.9 / 1.3 | – |
| e+c, scribe 3 (positive) | -0.01 | -0.02 | **13.0 / 0.81** | 89 % |
| e+c, scribe 2 | – | 0.06 | 4.1 / 0.29 | – |
| **k+t, scribe 3** (negative) | 0.00 | 0.00 | 0.5 / 0.12 | 0 % |
| k+t, scribe 2 | – | 0.19 | 0.9 / 0.14 | 0 % |
| ch+sh, scribe 3 (negative) | 0.04 | 0.00 | -0.6 / -0.33 | 0 % |
| ch+sh, scribe 2 | – | -0.02 | -1.0 / -0.96 | – |
| **Gothic n+m** | 0.82 | 1.00 | 20.3 / 1.26 | 47 % |
| **Gothic i+u** | 0.99 | 0.99 | 45.3 / 1.57 | 40 % |
| Gothic a+o | 0.78 | 0.88 | 14.2 / 0.37 | 14 % |
| **Gothic u+n** | **0.03** | 0.04 | 20.9 / 1.02 | 63 % |
| Gothic c+e | 0.00 | 0.88 | 36.8 / 1.47 | 70 % |

- **A blind split by shape finds a hidden letter only where the letters differ a lot in shape** (Gothic n/m, i/u, a/o). In Voynich it **does not recover even a/o** (although with a teacher the AUC is 0.95): KMeans splits along the largest nuisance axis (stroke thickness, fill), not by letter. In Gothic it fails even on u+n (the letters differ only in the joining of minims) and finds a stable but wrong axis for c+e (stability 0.88, ARI 0). **So the blind split forms only weak evidence for "yes" and almost no evidence for "no".**
- **The dual test in both positive checks (Voynich, scribes 3 and 2, n ≥ 700) comes out at z ≈ 13–17 and a gain of 0.7–0.9 nat**; the negative checks k+t and ch+sh at z ≈ -1…1. That is the scale: a truly different letter = z around 13+ and a gain of ~0.7+.
- **The dual test is not specific in Gothic:** even individual Gothic letters have z 10–40 and a gain of 0.5–4 (e 18.5 / 0.68; i 40.8 / 1.43; t 32.5 / 2.2; s 24.8 / 4.4), that is, the same size as the merged pairs (nm 1.26; iu 1.57). A real ligature hand influences shape by neighbors (joins, touches). For Voynich this means: **a large gain by itself would not be evidence of a hidden letter**. The Voynich strict crops are cleaner (individual glyphs have a gain ≤ 0.43).
- **Power by number of crops:** the a+o check undersampled to n = 90 / 190 gives z ≈ -0.5…1.5 (does not detect), at n = 400 z ≈ 1.5–6.5, at n = 511–586 with a loose gate z 4.7–6.9. **A glyph with fewer than ~400 crops cannot be judged at the a/o level** (r, n, s, ch for scribe 3, t, the whole of scribe 1).

## Results by glyph (strict, scribes 3 | 2)

"Split stab." = stability of the blind split k = 2 (0 = unstable), "dual z / gain" = all contexts, "strongest" = the context component with the largest z. With 13 glyphs × 6 contexts × 2 scribes z ≈ 3 is to be expected by chance, I do not take z < 4 as a signal.

| glyph | n (3 \| 2) | split stab. (3 \| 2) | dual z / gain, scribe 3 | dual z / gain, scribe 2 | strongest component (3 \| 2) |
|---|---|---|---|---|---|
| o | 699 \| 520 | 0.00 \| 0.38 | 0.7 / 0.16 | 3.1 / 0.17 | prev 1.3 \| next 5.3 |
| e | 688 \| 516 | 0.00 \| 0.18 | 1.7 / 0.11 | 1.7 / 0.13 | prev 3.9 \| prev 4.5 |
| y | 457 \| 458 | -0.01 \| 0.00 | 3.8 / 0.34 | 3.5 / 0.18 | prev 8.6 \| prev 2.7 |
| d | 334 \| 429 | -0.01 \| -0.01 | 1.4 / 0.43 | 3.0 / 0.15 | next 3.4 \| next 4.1 |
| a | 447 \| 206 | 0.00 \| 0.00 | 2.7 / 0.24 | 0.9 / 0.45 | prev 2.9 \| prev 2.2 |
| l | 365 \| 352 | 0.00 \| 0.53 | 0.6 / 0.07 | 1.6 / 0.10 | pos 2.7 \| pw 2.3 |
| r | 234 \| 147 | 0.04 \| 0.00 | 0.6 / 0.10 | -1.1 / -0.22 | – |
| n | 225 \| 127 | 0.08 \| 0.03 | -0.1 / -0.01 | 1.8 / 0.31 | – |
| ch (c+h) | 260 \| 92 (s2 not tested separately) | 0.00 | -0.4 / -0.40 | – | – |
| k | 372 \| 255 | 0.04 \| 0.02 | 3.2 / 0.30 | 0.6 / 0.15 | next 5.4 \| next 1.9 |
| t | 54 \| 55 (strict too few) | – | see below | see below | – |
| s | 153 \| 210 | -0.03 \| 0.19 | 0.6 / 1.04 | 3.4 / 1.97 | – \| next 6.5 |
| i | 480 \| 232 | 0.01 \| 0.00 | -0.9 / -0.22 | -0.5 / -0.20 | – |

- **The k = 2 split is unstable for all glyphs of scribe 3** (stability ≤ 0.08) and for most of scribe 2; exceptions for scribe 2: `l` 0.53 and `o` 0.38. The split of `o` = full/empty circle (pen pressure), `l` (63 crops) = a vertical piece/foreign piece, `y`/`a` = stroke thickness and jaggedness (montages `split_o.png`, `split_l.png`, `split_y.png`, `split_a.png`). For comparison: in Gothic c+e and `m` also have stable but non-letter axes.
- **Context removes almost nothing from the errors of subshape choice** (0–6 %, permutation p ≥ 0.1 except `n` k=3 13 %, p 0.02, small n and unstable).
- **Context influences shape weakly and locally** (table above): `y` after `d` vs. after `e` (AUC 0.77 scribe 3, 0.68 scribe 2), `e` by the previous one (AUC 0.59–0.65 between contexts; reproduces in both scribes), `d` by the next one (reproduces), `k` by the next glyph. A gain of 0.1–0.4 nat = 1/2 to 1/8 of the strength of a/o (0.7–0.9) and only one component of context. By the montages the differences are continuous (coarticulation, touching a neighbor), not two classes.
- **`k` before `h` (`ckh`):** AUC against `k` before `e` = 0.86 pooled (n = 38 / 272), before `c` 0.72. Montage `probe_k_next_s23.png`: a `k` crop before `h` contains the crossbar of the bench (##), so a bench ligature/cut, not a new letter.

### Glyph `t` (the question "T")

Strict has only 54 / 55 crops, which is below the power threshold. So I tried looser gates (noise higher):

| set | n | dual z / gain | strongest | blind split stab. | a+o check same n |
|---|---|---|---|---|---|
| loose, scribe 3 | 88 | 1.1 / 0.58 | – | -0.02 | does not detect (z ≈ 0–1.5 at n 90–190) |
| loose, scribe 2 | 100 | 0.9 / 1.00 | – | 0.00 | ditto |
| loose, 2+3 | 189 | 2.0 / 0.29 | next 2.8 | -0.01 | ditto |
| wide 1.5/0.9, 2+3 | 511 | 4.0 / 0.18 | prev 5.8 | 0.66 | z 4.7–6.9, gain 0.36–0.49 |
| wide 3.0/3.0, 2+3 | 586 | 4.6 / 0.16 | prev 5.2 | 0.91 | z 4.9–6.5, gain 0.32–0.42 |

In the loose sets there is a stable two-cluster split (0.66–0.91), but the smaller cluster (52 of 511) is clipped pieces (just one stalk of a gallows, montages `split_t_wide1.5_s23.png`, `split_t.png` scribe 2 sub 1: 11 vertical pieces); it is a cutting error, not a letter. The dependence of the shape on the previous glyph (`prev` = `o` vs `c`, AUC 0.75, z 5.8) is half that of a/o and lies in the dirtiest set. **Verdict on `t`: not demonstrated; nothing points to two letters, but with ≤ 190 clean crops even a/o would not be detected.** The merged k+t check: the same split as `k` (gain 0.2–0.3, z 2.6–5.7 in loose, driven by the glyph `k` and its next glyph), context does not predict whether it is k or t (0 %).

## Verdicts

| glyph | real shape split? | depends on context? | verdict |
|---|---|---|---|
| o | no (full/empty, pen pressure); scribe 2 stab. 0.38 | no | one letter |
| e | no | weakly (prev, both hands; gain 0.11–0.13) | one letter, coarticulation |
| y | no | weakly to moderately (prev: `dy` vs `ey`, AUC 0.68–0.77; gain 0.18–0.34) | one letter; **the only local candidate for further verification** |
| d | no | weakly (next, both hands) | one letter, coarticulation |
| a | no | weakly (prev, z 2.7) | one letter |
| l | partly (scribe 2 stab. 0.53, but those are wrong cuts) | no | one letter (cutting artifact) |
| r | no | no | one letter (little data: 234 / 147) |
| n | no | no | one letter (little data: 225 / 127) |
| ch (c+h) | no | no | one letter / one unit (n = 260) |
| k | no | weakly (next, ligature `ckh`: bench crossbar in the cut) | one letter, hand variant/ligature |
| t | no (cluster = clipped pieces) | not demonstrated | one letter (little data; undetectable) |
| s | no | weakly, scribe 2 only (next, n = 210) | one letter (little data) |
| i | no | no | one letter |

**No candidate for a hidden letter was found.** No glyph came close to the positive a/o check (z 13–17, gain 0.7–0.9), either in the dual test or in predicting the choice from context. Closest: `y` by the previous glyph (z 8.6 for scribe 3, but only 2.7 for scribe 2; AUC `dy` vs `ey` 0.77 / 0.68) and `k` before `h` (ligature). The verdict "hand variant" for [k/t](../archiv/EXPERIMENTY_do_2026-10-29.md#co-rozhoduje-mezi-k-a-t) and ch/sh from past measurements stands: even the merged pairs k+t and ch+sh cannot be predicted by context (0 %), so different in shape, the same in behavior, exactly as a negative check should look.

## Limitations

- **The blind split is of low sensitivity** (does not recover even a/o, nor Gothic u/n); "no stable split" is therefore not proof of "one letter", only that shape alone does not suffice. The proof of "one letter" is carried rather by the dual test (the check detects it in Voynich at n ≥ ~400).
- The dual test is clean in Voynich only thanks to the strict gates; in Gothic it also measures ligatures/touches and is not specific. A gain of 0.1–0.4 for `e`, `d`, `y`, `k` may be just a touch with the neighboring glyph (the crop catches a stroke of the neighbor), I did not distinguish that.
- `t`, `r`, `n`, `s`, `ch`, the whole of scribe 1 and scribe 4: below the power threshold. In `s` scribe 2 writes a gain of 1.97 nat, but z of only 3.4 (small n, noise).
- No CNN/contrastive embedding (no torch in the project); the second features = HOG. The agreement of the HOG split with the `analysis2` features is low for most glyphs (ARI 0.0–0.6), which confirms that the split is an artifact of the features.
- Montages: `images/glyphs/split_<glyph>.png` (scribes 3, 2, possibly 1; `t` from the loose gate), `split_gothic_<pair>.png` (the montages of the Voynich checks did not survive), probes `probe_*.png`.
