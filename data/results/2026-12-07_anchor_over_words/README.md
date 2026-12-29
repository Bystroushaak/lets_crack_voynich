# 2026-12-07 anchor_over_words

```toml
name = "anchor_over_words"
date = 2026-12-07
what = "Three families of the reading \"the stem is an anchor on the wheel, the edits of the words say where to go from it\": A a run of neighbouring words on one anchor as a unit (in the first run only measured, the reader is in the addendum of 8 Dec), B letter = alphabet[(place of the anchor + shift from the digits of the edits of k words) mod 17] for k = 2, 3, C the stem gives a ray, the edit component a ring, and the word is the sign lying on that ray and ring in the drawn position of the f57v wheel; addendum: S pairs of words one apart, P family B with a searched phase, Q quadrant of the wheel from the second edit component, R family C with a corrected plant, anchor variants and a description of the same anchor every other word"
question = "Can a continuous section of one hand be read as a language when (B) k neighbouring words carry one letter at the place anchor + shift given by the digits of their edits, or (C) each word is a sign under the ray of its anchor on the ring that its edit names? And do neighbouring words stand on one anchor more often than chance gives (A)?"
measure = "C (bits of Latin per letter after the battery solver) and E (share of letters in Latin forms of 3 or more letters) on held-out pages; for A the share of line neighbours with the same anchor and the share of words in runs of length 1 to 5+; in the addendum the share of pairs of words of a line with the same anchor at distance 1, 2 and 3"
null = "same code, 20 draws each, every draw with its own search and its own solver run: `line` (inner words of a line in a new order), `adjust` (edits dealt among words of the same stem on a page), `r2_order` (the 17 places of the row in random order), for C in addition `matched` (items of rings 1, 3, 4 dealt among the places of items with the same number of characters); for A 500 draws of the words of a line in a new order; for the description every other word 500 draws of `inner`, `column` (the word keeps its order in the line) and `class` (places are swapped only among words of the same stem class)"
control = "strength probe and gate with planted Latin before the manuscript, the plant written by the same rule with the words of the manuscript to its shape: B read in 46 of 72 cells on 12 pages (both hands for 17 of 36 axes), C in 12 of 18 (both hands for 4 of 9 axes); on 6 and 3 pages 4 of 14 views pass, on f57r + f66r none. Addendum with its own registration: read 125 of 128 cells of A on 12 pages, 36 of 48 S, 12 of 12 P, 6 of 30 Q, 11 of 20 R, on f57r + f66r 0 of 9; the registered views return 0.77 to 1.00 letters. The description every other word is without registration and without a plant"
script = "workbench/b0/2026-12-07_spoj/spoj_run.py (shared spoj_common.py and spoj_text.py; runs run_lengths.py, entropy bound ring_entropy.py, demo spoj_show.py, pieces for the pool spoj_pool.py); components scripts/box/battery/stem_runs.py and scripts/box/wheel/rays.py"
commit = "see git log"
verdict = "no (first run: B 19 views, C 6 views; addendum of 8 Dec: A run on the anchor 64 views, pairs every other word 18, B with a searched phase 6, C with a quadrant from edit 1, C with a corrected plant 5; 12, 6 and 3 pages of hand 2 and hand 3, Latin): none of the 119 views that the gate recognised reads. Undecided 41 + 50 views (plant not read), among them the whole of f57r + f66r; for four views C of the first run (three on 12 pages, one on 6) the corrected plant does not pass the gate, their \"no\" stands only on the gate with the first plant. Description next to the readers: the same anchor every other word is in both hands above a shuffled line, partly (I429)"
result = "manuscript: C and E both above all 20 draws of all nulls in 0 of 50 cells; C alone above all nulls in 0 of 50, E alone in 0 of 50. On 12 pages B: C −4.62 to −5.08, E 0.34 to 0.47 (nulls C −4.61 to −5.04, E 0.39 to 0.44; plants C −3.19 to −3.77, E 0.65 to 0.85). C: C −4.28 to −4.70, E 0.37 to 0.42 (nulls C −4.22 to −4.73; plants C −3.15 to −3.23, E 0.74 to 0.82). Runs: the same anchor `tall` at line neighbours 0.166 in hand 2 (null 0.181, z −3.0) and 0.198 in hand 3 (null 0.187, z +2.5). Addendum: C and E both above all draws of all nulls in 0 of 188 cells, C alone in 0, E alone in 2; A: C −4.11 to −5.00, E 0.36 to 0.51 (medians of nulls C −4.09 to −4.92, E 0.39 to 0.50; plants C −3.15 to −3.74, E 0.60 to 0.83). The same anchor `tall` one word apart 0.198 against 0.179 (z +3.5) in hand 2 and 0.204 against 0.187 (z +3.6) in hand 3, two words apart 0.184 against 0.176 and 0.182 against 0.184; against the null that keeps the order of the word in the line, z +4.9 and +6.9"
facts = ["I428", "I429"]
files = ["registration.json", "plant.jsonl", "manuscript.jsonl", "run_lengths_run.txt", "ring_entropy_run.txt", "gate_run.txt", "profiles_run.txt", "manuscript_run.txt", "verdict_run.txt", "show_A_runs_run.txt", "show_B_k2s4_line_first_tall_run.txt", "show_B_k3e_line_first_tall_run.txt", "show_C_e_tall_run.txt", "registration_addition.json", "registration_addition_void_1.json", "plant_addition.jsonl", "manuscript_addition.jsonl", "gate_addition_run.txt", "profiles_addition_run.txt", "manuscript_addition_run.txt", "verdict_addition_run.txt", "anchor_lags_run.txt", "anchor_places_run.txt", "ring_entropy_quarter_run.txt", "show_A_digits_e_line_tall_run.txt", "show_A_first_line_two_streams_tall_run.txt", "show_A_length_page_last_run.txt"]
data_in_git = true
filled = "builder (branch spoj_1207), 7 and 8 Dec 2026"
```

**Where the assignment came from.** The picture of the outer reader of 7 Dec 2026 (`remotefox/remotefox_otoceni_a_uprava.md`, section 7): the scribe leaves a finger on the carrying stem and on the words in a row clicks small edits; the stem gives the starting place on the wheel and the edit says "by how many places (or to which ring)" to move from it. It is not RemoteFox's thesis; on the picture of 7 Dec he wrote "yeah, I agree; this is my intuition for two months, I just don't know how" and gave the go-ahead to try it. It follows two readers of the same day, each with one half of the picture: `2026-12-07_grouped_edit_reader` (I421: a letter in the edits of 2 to 4 words, the stem discarded) and `2026-12-07_anchor_shift_reader` (I422: one letter per word at the place anchor + shift). Here is the combination of both and the second half of the sentence about the ring.

**Result:** no. The manuscript does not stand above the nulls in any of the 50 cells (25 views × both hands); plants of the same shape are returned by reader B from 0.93 to 1.00 letters and the gate recognises them. Family A was not built in the first run (the runs are not above the shuffled line); the addendum below built it and measured it with a reader, with the same result.

**Limits:** Latin only; one key per section (a key that changes per page the readers do not see); stem N4 and edit according to `box.battery.edit_digits`, first reading of the word from `box.sources`; the phase of the groups fixed at zero at the start of a line or paragraph; for C one quadrant of the wheel per section and a fixed position of the discs; f57r + f66r, the axes with the sum of anchors at k = 3 and the view `k2s8` undecided; one seed per cell.

## A. Run on the stem: first only measured (the reader is in the addendum)

`run_lengths_run.txt` (`run_lengths.py`, without a reader). Neighbours within a line; null = 500 draws of the words of a line in a new order (`line` all, `inner` the outermost words in place). The anchor is the place of the stem sign on the row of ring 2 (`box.battery.stem_runs`, rules as in I422).

| | hand 2 (4,481 words) | null `inner` | z | hand 3 (5,589 words) | null `inner` | z | f57r + f66r (376) | null `inner` | z |
|---|---|---|---|---|---|---|---|---|---|
| same stem N4 | 0.038 | 0.041 | −1.2 | 0.033 | 0.032 | +0.9 | 0.021 | 0.021 | −0.0 |
| same anchor `tall` | 0.166 | 0.181 | −3.0 | 0.198 | 0.187 | +2.5 | 0.234 | 0.236 | −0.1 |
| same anchor `first` | 0.145 | 0.160 | −3.3 | 0.160 | 0.152 | +1.9 | 0.189 | 0.193 | −0.3 |
| same anchor `last` | 0.300 | 0.320 | −4.2 | 0.259 | 0.249 | +2.6 | 0.399 | 0.370 | +1.9 |

Share of words in runs of length 1 / 2 / 3 / 4 / 5+ (anchor `tall`): hand 2 0.738 / 0.180 / 0.056 / 0.019 / 0.007 against the null 0.714 / 0.198 / 0.060 / 0.019 / 0.008; hand 3 0.695 / 0.181 / 0.075 / 0.032 / 0.017 against 0.707 / 0.187 / 0.065 / 0.025 / 0.016.

- Neighbours with the same anchor are a fifth to a third, but that many are given by the composition of the line itself. In hand 2 there are **fewer** of them than in the shuffled line (z −3.0 to −4.2 against `inner`), in hand 3 1 to 2 percentage points more (z +1.9 to +2.6), on f57r + f66r the same (only for `last` z +1.9).
- That is why the reader with a run as the unit was not built in the first run (a condition from the assignment: runs above the shuffled text). The condition was badly posed: when a run is one letter, the anchor alternates with every letter and the frequency of same neighbours need not be above the null. The reader is in the addendum. That the scribe kept a finger on the stem and only clicked edits is not visible in the order of the words; `f66r.54` (eight words on the anchor `k`, `show_A_runs_run.txt`) is a line composed almost only of words with `k`, not a trace of a rule.

## How it is read (B and C)

- **Text** from `box.sources`, first reading of the word. Hand 2 f75r to f80v, hand 3 f103r to f108v; short sections of the first 6 and 3 pages and f57r + f66r. Pages alternately: odd for training, even held out.
- **Anchor** = the place (1 to 17) of the stem sign N4 on the row of ring 2 (`o l d r v x k m f/p 169v t s 170 171 y e 172`): `tall` the first gallows of the stem, otherwise the first sign that is on the row; `first`; `last`. A stem without a row sign (`ch`, `sh`, family `a`, bench; 2.8% of the words of hand 2, 7.3% of hand 3) has for B one searched place, for C its own sign on each ring.
- **B, anchor + grouping.** The words of a line or paragraph (axis `reset`, phase zero at its start) are taken by k; the words left over at the end carry nothing (0.6 to 12% of the words, column `idle`). A group is one letter: alphabet[(place + shift(symbol)) mod 17]. The symbol is k digits of the edits according to the view `box.battery.edit_digits` (views of the hand from its training pages; `k2s4` ending `-` | `y` | `dy` | `ain aiin`, `k3e` number of `e` 0 | 1 | 2 and more, …). The place is the anchor of the first word (`first`), or the sum of the places of the anchors of all k words mod 17 (`sum`). The shift of each symbol (any of 17), the place of the bare stem and the order of the alphabet on the row are searched (`box.battery.additive_key`, anchors given).
- **C, to which ring.** The anchor gives a ray (the centre of a row item in one of the four quadrants of the wheel), one edit component gives a ring (axis `part`: prefix `- o qo y`, number of `e` 0 1 2 3, or ending `- y dy ain/aiin`; four values, four rings) and the word is the sign lying on that ray and ring in the drawn position (`box.wheel.rays`; ring 2 is the row itself). The table value → ring (24) and quadrant (4) are searched: for each of the 96 possibilities a key sign → one of the 17 letters (`box.battery.many_to_one`), the best training-page score counted over classes (place, value) is taken, so that the text is the same under each table. First a quick search of all 96, the full one only for the six best.
- **The end is the battery:** held-out letters as `decrypt.Reading` (section = page, unit one place, unread slip), `decrypt.solve(shifts=False)`, `decrypt.segment`.
- **Read** = C and E both above all 20 draws of each null of the axis. z (`decrypt.z_against`, in σ of the nulls) is alongside and does not decide.
- **Plant:** Latin written by the same rule to the shape of the section with its own words (the binding of the edit to the stem stays). B: the supply is the groups of the section, a key of the same kind is interleaved so that the groups of each letter give the share of the letter in the language, the letter is written by a group drawn by frequency. C: a random table and quadrant, key sign → letter (signs from the most frequent, each to the letter that is most lacking). The scribe's knobs (the same class for a repeated letter, finger stays, unit twice) are set to the shares of the same neighbouring units in the manuscript. Alongside: 5% local errors (half a wrong unit, half swapped neighbouring words of a line).

How much the plant differs from the manuscript (`profiles_run.txt`; manuscript / plant, 12 pages):

| | word classes | entropy of classes | entropy of the edit after the stem | entropy of reader units | same word beside | same anchor beside | letter deviation |
|---|---|---|---|---|---|---|---|
| hand 2, B `k2s4` line `first` `tall` | 1,116 / 831 | 8.38 / 8.17 | 1.39 / 1.34 | 6.49 / 6.46 | 0.013 / 0.010 | 0.166 / 0.163 | 0.03 |
| hand 3, B `k2s4` line `first` `tall` | 1,904 / 1,399 | 9.44 / 9.20 | 1.38 / 1.30 | 6.22 / 6.22 | 0.011 / 0.007 | 0.198 / 0.176 | 0.05 |
| hand 2, B `k3e` line `first` `tall` | 1,116 / 893 | 8.38 / 8.27 | 1.39 / 1.32 | 6.95 / 6.84 | 0.013 / 0.011 | 0.166 / 0.159 | 0.03 |
| hand 2, C number of `e`, `tall` | 1,116 / 816 | 8.38 / 8.32 | 1.39 / 1.28 | 4.22 / 4.40 | 0.013 / 0.013 | 0.166 / 0.114 | 0.44 |
| hand 3, C number of `e`, `tall` | 1,904 / 1,308 | 9.44 / 9.08 | 1.38 / 1.25 | 4.29 / 4.49 | 0.011 / 0.014 | 0.198 / 0.074 | 0.37 |
| hand 2, C prefix, `first` | 1,116 / 804 | 8.38 / 8.34 | 1.39 / 1.41 | 3.68 / 3.98 | 0.013 / 0.016 | 0.145 / 0.085 | 0.48 |

Plant B keeps the profile of the manuscript (fewer classes because rare groups are drawn with replacement). Plant C does not keep it. For the most part this was an error of the plant, not a necessity (the fix and the new gate in the addendum, family R): the knob "finger stays" was tuned to the whole stem instead of the anchor and the greedy assignment left 2 to 6 letters out of 17 without a sign. The rest is a property of the rule: for C the anchor is almost a whole letter, so Latin forces the frequencies of the anchors (deviation over nine axes 0.10 to 1.05 = the sum of differences between the words of a letter and its share in the language, in the share of words; same anchor beside 0.05 to 0.14 against 0.14 to 0.30).

> ?? A cheaper explanation for C, computed before the reader (`ring_entropy_run.txt`, `ring_entropy.py`): the sign under a ray is a function of the class (place of the anchor, value of the component), so the entropy of the signs cannot be greater than the entropy of those classes, and the letter is a function of the sign. Latin has 3.85 bits on 17 letters (Italian 3.81, Occitan 3.80, Middle High German 3.76). The manuscript has over all 96 tables and quadrants at most 3.10 to 3.86 bits per sign in hand 2 and 3.47 to 3.92 in hand 3; only the axes ending × `first` (both hands) and ending × `tall` (hand 3) get above 3.85. A fixed position of the wheel with one sign per word therefore has on most axes nothing to carry a language with.

## Strength probe and gate

`plant.jsonl`, `gate_run.txt`. Probe = the text of the plant and the null `line`; a cell whose C does not stand above all draws of `line` goes no further. Letters back = share of read held-out units read as the letter of the plant.

| family, length | cells | probe | read | letters back (read) | C / E of the read |
|---|---|---|---|---|---|
| B, 12 pages | 72 | 59 | 46 | 0.11 to 1.00 | −3.19 to −4.77 / 0.48 to 0.85 |
| B, 6 and 3 pages | 16 | 8 | 5 | 0.99 to 1.00 | −3.11 to −3.34 / 0.76 to 0.91 |
| B, f57r + f66r | 4 | 1 | 0 | (0.03 to 0.21) | |
| B, 12 pages, 5% errors | 8 | 8 | 6 | 0.78 to 0.94 | −3.46 to −4.13 / 0.54 to 0.72 |
| C, 12 pages | 18 | 18 | 12 | 0.64 to 1.00 | −3.15 to −3.23 / 0.72 to 0.82 |
| C, 6 and 3 pages | 12 | 12 | 6 | 0.32 to 1.00 | −3.19 to −3.39 / 0.71 to 0.78 |
| C, f57r + f66r | 3 | 1 | 0 | (0.28 to 0.99) | |
| C, 12 pages, 5% errors | 6 | 6 | 2 | 0.93 | −3.39 to −3.42 / 0.68 to 0.69 |

- **B with the anchor of the first word has strength** for `k2s4`, `k2s6`, `k3prefix`, `k3e` and on a paragraph also `k3ending`, `k3sum`: 34 cells of registered views return 0.93 to 1.00 letters, the lowest z 3.6 (C) and 4.1 (E).
- **The sum of anchors** passes only where there are few classes (`k2s4`, `k3prefix` by line); elsewhere the reader does not find the key (letters back 0.05 to 0.18): the sum spreads the groups over all 17 places and the free first phase of the search has too few words per class. `k2s8` (64 symbols) is not found even with the anchor of the first word. That is a limit of the search, not a statement about the manuscript.
- **C:** the plant returns (0.64 to 1.00), but the nulls `r2_order` and `matched` lie close (C of nulls −3.43 to −4.16 against −3.2 for the plant): a fixed position of the wheel is a fixed substitution, which the search partly catches up with even on a dealt wheel. Four axes of nine pass in both hands; the weakest registered plant has z 2.0 (C) and 2.2 (E) on 12 pages and 0.9 and 1.0 on 6 pages.
- **f57r + f66r:** 26 to 41 held-out units for B, 87 words for C; the plant is not read anywhere, the section is undecided and was not run on the manuscript.
- One cell of B passes the rule with 0.11 letters back (`k3ending` paragraph `sum`, hand 3; C −4.77 just above the nulls); its second hand did not pass, the view is not registered. So the rule itself occasionally lets through even an unread plant; that is why both hands are wanted.

## Registration

`registration.json` (sha256 `bb586ed0…`), written after the gate and before the first run of the readers on the manuscript, with fingerprints of 18 files and of the reading layer; `spoj_run.py manuscript` and `verdict` verify it. A separate file with fingerprints as for I422. 25 views (axis × length), each with a plant read in all units of the length: B 17 on 12 pages, 1 on 6 and 1 on 3; C 4 on 12 pages and 2 on 6. 41 views undecided (list in the field `undecided`). The measurement of runs (A) took place before building the readers and decided only that A is not built.

## Manuscript

`manuscript.jsonl`, `manuscript_run.txt`, `verdict_run.txt`; 50 cells, once.

**Verdict according to the registration: no.** Reads 0 of 25 views.

How many of the 20 draws of each null lie below the manuscript (least / median / most over axes and nulls) and z:

| family, section | cells | C | z for C | E | z for E | unread |
|---|---|---|---|---|---|---|
| B, hand 2, 12 pages | 17 | 1 / 14 / 19 | −1.8 to +1.7 | 2 / 12 / 20 | −1.3 to +2.4 | up to 0.5% |
| B, hand 3, 12 pages | 17 | 0 / 8 / 20 | −3.0 to +1.8 | 0 / 8 / 17 | −2.9 to +1.1 | up to 0.2% |
| B, hand 2, 6 and 3 pages | 2 | 8 / 12 / 17 | −0.2 to +0.7 | 12 / 13 / 15 | +0.4 to +1.1 | 0 |
| B, hand 3, 6 and 3 pages | 2 | 1 / 2 / 6 | −1.7 to −0.6 | 0 / 4 / 14 | −3.1 to +0.6 | 0 |
| C, hand 2, 12 pages | 4 | 1 / 15 / 20 | −1.4 to +2.0 | 0 / 9 / 14 | −2.1 to +0.6 | 0 |
| C, hand 3, 12 pages | 4 | 4 / 13 / 19 | −0.7 to +1.8 | 0 / 11 / 17 | −1.4 to +1.1 | 0 |
| C, hand 2, 6 pages | 2 | 3 / 4 / 13 | −1.0 to +0.2 | 1 / 2 / 12 | −1.7 to +0.1 | 0.1% |
| C, hand 3, 6 pages | 2 | 17 / 19 / 20 | +1.2 to +3.1 | 10 / 13 / 14 | +0.0 to +0.7 | 0.2% |

- A single null is jumped by the manuscript with all 20 draws in 5 of 324 comparisons (C three times of 162, E twice of 162), all nulls of one cell in neither measure ever. False pass of the rule estimated from the draws of the manuscript (each draw as a text against the others): 0 of 3,240.
- Closest is C on 6 pages of hand 3 (z for C +1.2 to +3.1, above 17 to 20 draws), but E lies within the nulls (above 10 to 14) and hand 2 of the same view is below the median of the nulls.
- **The geometry of the wheel does not help:** against `r2_order` (row shuffled) or against `matched` (wheel dealt) the manuscript does not stand; with the drawn wheel it is not read better than with a random one.
- Hand 2 lies for B at the upper edge of the nulls (median 14 of 20 for C), hand 3 below the middle (8 of 20), just like in I419, I421 and I422.

## Demo on words

`show_A_runs_run.txt`, `show_B_k2s4_line_first_tall_run.txt`, `show_B_k3e_line_first_tall_run.txt`, `show_C_e_tall_run.txt` (key of hand 2; f66r and f57r are not its pages, they are read with its key). `key` is the letter of the reader, `solver` the letter after relabelling by the battery solver, `null` the key of one draw of the null `line`. The letters are classes, not a claim that `a` is a.

A, runs on the anchor (places on the row, lengths of the runs):

```
f66r.54  qokeeody qokeody qokeody qokar sheky qokeeody okedy kodary
  tall   7 7 7 7 7 7 7 7          běhy 8
  first  7 7 7 7 16 7 7 7         běhy 4 1 3
  last   15 15 15 7 15 15 15 15   běhy 3 1 4
f57r.3   qokeeody cheooky qokeody sheey okeody cheody cheeody cheekeody
  tall   7 7 7 15 7 16 16 7       běhy 3 1 1 2 1
f57r.4   dchos cheocthy cheody qoteeody octhody okeeody chteody cheody s
  tall   3 16 16 11 1 7 11 16 12  běhy 1 2 1 1 1 1 1 1
```

B `k2s4` by line, anchor of the first word, `tall` (digit = ending: `-` 0 | `y` 1 | `dy` 2 | `ain aiin` 3):

```
f66r.54   word      edit      place  digit  takes                key  solver  null
          qokeeody  qo/2/dy       7      2  7 + shift 11 -> 1    i    i       i
          qokeody   qo/1/dy       7      2
          qokeody   qo/1/dy       7      2  7 + shift 11 -> 1    i    i       r
          qokar     qo/0/-        7      0
          sheky     -/1/y         7      1  7 + shift 13 -> 3    o    u       e
          qokeeody  qo/2/dy       7      2
          okedy     o/1/dy        7      2  7 + shift 6 -> 13    u    e       s
          kodary    -/0/y         7      1
          key: iiou   solver: iiue   null: ires
f57r.3    key: uuif   solver: eeia   null: ssit
f57r.4    key: cfdt   solver: aans   null: utfu
```

B `k3e` by line (digit = number of `e`: 0 | 1 | 2 and more): `f66r.54` key `bf`, solver `nm`, null `ub`; `f57r.3` `br` / `na` / `uo`; `f57r.4` `srs` / `iai` / `ctp`.

C, ring by number of `e`, `tall` (found: 0 → ring 1, 1 → 2, 2 → 3, 3 → 4, fourth quadrant):

```
f66r.54   word      place  takes            key  solver  null
          qokeeody      7  ring 3 sign d    u    u       n
          qokeody       7  ring 2 sign k    t    t       u
          qokeody       7  ring 2 sign k    t    t       u
          qokar         7  ring 1 sign al   i    i       s
          sheky         7  ring 2 sign k    t    t       u
          qokeeody      7  ring 3 sign d    u    u       n
          okedy         7  ring 2 sign k    t    t       u
          kodary        7  ring 1 sign al   i    i       s
          key: uttituti   solver: uttituti   null: nuusunus
f57r.3    key: uttltdls   solver: uttntnns   null: nuusueep
f57r.4    key: addmeupds  solver: annceuuns  null: eeemunoei
```

What the solver writes from the held-out pages of hand 2 (from f75v):

- B `k2s4`: "rinrcimtlaiimsiscuseuenmmeeeueiaaeerseitectneeienaiuittrreseilttaeusursuessuiusneeuntueussauraaecsnaleesneidiiaidesuaumeiaimuiiusutu…"
- B `k3e`: "aditettapiauitantaeusemausoteuaisteteeetiseiiepitsarclaiuiuaeanalneatieucteiulutiitaidisuieieuiasnt…"
- C number of `e`: "lltleausistiiacadidaadiciaascsoiiaeuosnuuiusiteaeuacuitresesustatiaenniauipuuuienttissiiiseetciisiioeceiimeseuisniinosdeuiateticitutuientniesiemuiaeeennaeniessiseesesienoeneonciie…"
- plant of the same axis B `k2s4` (hand 2): "…detranslatoresaristotilisnescientesperfectepotestatemscienciarum…"

The babble `qokeeody qokeody qokeody qokar` gives for B two equal letters (`i i`: twice the same anchor and the same pair of endings) and for C `u t t i`; the key of the null writes the same with other letters. The rules turn the words into letters; a language does not arise from them.

## Where it breaks and a hypothesis from the place

- **B:** on `f66r.54` only the digit carries the letter. The anchor is the same for eight words (`k`, place 7) and from the edit the view takes one component; two pairs in a row have the same endings (`dy dy`, then `dy -`), so the line is `i i o u`. What changes in the line (number of `e`: 2 1 1 0 1 2 1 0) the view with the ending does not see, and the view with the number of `e` in turn does not see the ending. It is the same limit as in I421: a digit from the value of one component carries mainly what holds still.
- **C:** three quarters of the words of `f66r.54` fall on two signs (`k`, `d`); the anchor `k` has on the ray only four signs and a section dominated by `k` thus has an alphabet of four letters. The entropy of the signs below a language (above) says the same with a number.
- > ?? Hypothesis from the runs (mine, not measured): in hand 2 there are fewer neighbours on the same anchor than the composition of the line gives (0.166 against 0.181 for `tall`, 0.300 against 0.320 for `last`). If the anchor means the place of the finger, then the scribe of hand 2 rather moves the finger between words than holds it, the opposite of the picture from which the assignment starts. A test in place: count the same for pairs one word apart. If the deficit holds only for direct neighbours, it is a rule of the step between words (the next word takes another anchor) and it makes sense to look for by how many places the anchor moves between neighbours; if it holds even one word apart, it is the distribution of words along the line (words with `k` have their place in the line) and says nothing about a step. Hand 3 has the opposite sign, so the rule would not be shared.

## What I did not do or narrowed

- **A** in the first run only measured; the reader is in the addendum (the variant "n − 1 letters" does not stand: single-word runs, three quarters of the words, would carry nothing).
- **Languages** Latin only (plant, key search and battery).
- **B:** the phase of the groups fixed at zero at the start of a line or paragraph, not searched; the rules `first` and `last` only on `k2s4` and `k3sum` by line; the shift is a free value per symbol (not a sum of shifts of the digits); short sections only on four axes.
- **C:** one quadrant of the wheel per whole section (the quadrant given by the second edit component not tried); the table only one-to-one (four values to four rings); the sign under the ray is a unit of the canon under the centre of a row item, the whole ring item as a sign not tried; short sections only with `tall`.
- **5% errors** only alongside, on seven axes; the verdict does not rest on them.
- One search seed and one plant per cell; on 3 pages the search for B is sensitive to the seed (the same plant returns 0.22 to 0.99 letters depending on the seed). The rule "above all 20 draws" has a resolution of 1 / 21.

## How to run it

From `data/`; each command processes the pieces that are not yet in `.jsonl` and ends after `--minutes`:

```
W=../workbench/b0; X="PYTHONPATH=../scripts:$W/2026-11-25_poradi:$W/2026-12-04_kmen:$W/2026-12-05_homofon:$W/2026-12-07_kotva:$W/2026-12-07_spoj"
env $X ~/voynich_venv/bin/python3 $W/2026-12-07_spoj/run_lengths.py > results/2026-12-07_anchor_over_words/run_lengths_run.txt
env $X ~/voynich_venv/bin/python3 $W/2026-12-07_spoj/ring_entropy.py > results/2026-12-07_anchor_over_words/ring_entropy_run.txt
env $X ~/voynich_venv/bin/python3 $W/2026-12-07_spoj/spoj_run.py plant
env $X ~/voynich_venv/bin/python3 $W/2026-12-07_spoj/spoj_run.py register --note '...'
env $X ~/voynich_venv/bin/python3 $W/2026-12-07_spoj/spoj_run.py manuscript
env $X ~/voynich_venv/bin/python3 $W/2026-12-07_spoj/spoj_run.py verdict > results/2026-12-07_anchor_over_words/verdict_run.txt
env $X ~/voynich_venv/bin/python3 $W/2026-12-07_spoj/spoj_show.py --family B --view k2s4 --reset line --anchors first
env $X ~/voynich_venv/bin/python3 $W/2026-12-07_spoj/spoj_pool.py bundle --mode plant --shards 14 --out <folder>
```

`spoj_pool.py` packs the missing pieces, the probe modules and both new components into one script for a quick run on several machines and `collect` merges its outputs in; a line from such a run is identical to a local one to the digit (verified on one line). The plant goes in two rounds: the text and the null `line` (probe), then the remaining nulls.

Tests: `timeout -s KILL 300 ~/voynich_venv/bin/python3 -m pytest tests/box/battery/test_stem_runs.py tests/box/wheel/test_rays.py -q` from the root with `PYTHONPATH=scripts` (9) and from `data/` with the paths above `$W/2026-12-07_spoj/test_spoj_common.py` (9).

Computation: probe and gate 16.4 core-hours, manuscript 5.8; total 22.2 core-hours (x86) according to the times in the lines, plus tuning before the probe (up to half a core-hour).

## Addendum (8 Dec 2026): run on the anchor, two interleaved streams, quadrant from the edit, corrected plant C

Added after the first run according to the supplemented assignment and from the oversight of the outer reader; no point is a sentence of RemoteFox. A separate registration `registration_addition.json` (sha256 `2e897ba1…`), the first registration and its files stayed unchanged. Code: `spoj_more.py`, `spoj_more_run.py`, demo `spoj_more_show.py`; descriptions `anchor_lags.py`, `anchor_places.py`, `ring_entropy_quarter.py`.

**Result of the addendum:** no. Reads 0 of 94 views (188 cells); C and E both above all draws of all nulls in no cell, C alone in none, E alone in two. Plants of the same axes are returned by the reader from 0.77 to 1.00 letters.

### What was measured in addition

- **A, run on the anchor.** The words of a section are cut into runs of neighbours with the same anchor (a stem without a row sign is always alone) and a run is one letter: alphabet[(place of the anchor + shift(symbol)) mod 17]. The anchor is always in the reading; the symbol of a run is the edit of the first word (`first`), of the last word (`last`), the numbers of `e` of all words of the run (`digits_e`, for a longer run the first three), or the length of the run with the edit of the first word (`length`). The run within a line, or across the line boundary (`page`). No word is left out.
- **A in two streams.** The words of a line (or paragraph) at even and odd places are two interleaved streams, the run is cut within a stream (neighbour = the word one apart); the streams have a common key, or each its own.
- **S, pairs one word apart.** Family B with k = 2, a group is the words i and i + 2.
- **P, searched phase.** Family B, the first group of the section starts at word 0 to k − 1; one phase per text, the one with the best training-page score is taken, likewise for each draw of each null. The same for S (phase 0 to 3). For runs the phase only renames the streams.
- **Q, quadrant from the edit.** Family C, the quadrant of the wheel is determined by the second edit component; two tables are searched (24 × 24, alternately). Entropy bound in advance (`ring_entropy_quarter_run.txt`): under the rule `last` the signs in hand 2 stay below Latin (3.62 to 3.79 bits against 3.85), that was not run; `tall` and `first` pass (3.95 to 4.26).
- **R, family C with the corrected plant** (the reader unchanged).
- **Anchor variants** on a narrower choice of axes: `own` (`ch` and `sh` are anchor signs, each with one searched place), `noe` (`e` is not an anchor sign), `cut` (the initial gallows of the first word of a paragraph cut off as a setting), and all three at once.

### How many places of the row the anchor occupies (a limit also for I422 and the first run)

`anchor_places_run.txt`. The row has 17 places; on seven (`v x m 169v 170 171 172`) in hand 2 the anchor of no word stands (`m` only under `last`, 0.3%).

| rule | hand 2: places, entropy, fullest | hand 3 | f57r + f66r |
|---|---|---|---|
| `tall` | 10; 3.01 bits; `k` 0.29, `y` 0.16, `o` 0.13, `t` 0.12 | 12; 3.03; `k` 0.30, `t` 0.15, `o` 0.11, `y` 0.11 | 11; 2.99; `k` 0.30, `d` 0.14 |
| `first` | 10; 3.10; `k` 0.23, `o` 0.17, `y` 0.16 | 12; 3.16; `k` 0.24, `t` 0.14, `o` 0.14 | 11; 3.07; `k` 0.23, `e` 0.18 |
| `last` | 11; 2.36; `y` 0.52, `l` 0.12, `k` 0.11 | 12; 2.79; `y` 0.42 | 12; 2.29; `y` 0.55 |

Seventeen evenly occupied places would give 4.09 bits; the anchor carries 2.3 to 3.2.

- **Substitute anchor `y`:** a stem starting with `ch` / `sh` without a gallows falls on its final `y`: 14.7% of the words of hand 2, 9.2% of hand 3. The variant `own` moves 21% of the words of both hands (`tall`).
- **`e` as an anchor:** 4.8 and 6.7% of the words of the hands under `tall`, 6.9 and 8.3% under `first`, on f57r + f66r 11 and 18%. Unifying the inserted `o` (`-eody`) does not solve this: there are zero such words in hand 2 and 1.8% in hand 3 (f57r + f66r 9%), it moves the anchor for 0% / 0.6% / 2.7% of the words. That is why it is the axis `noe`, not `merge`.
- **Initial gallows of a paragraph:** 45 of 62 first words of paragraphs of hand 2 and 136 of 157 in hand 3 (`pdalshor`, `pchedar`, `polshy` …); `cut` moves the anchor for 1.0 and 2.4% of the words.
- These three things are limits also for I422 (anchor and shift) and for families B and C of the first run: there they ran without variants.

### The same anchor one word apart (description, without verdict)

`anchor_lags_run.txt` (an interpreter warning with a local path was removed from the output, the numbers are unchanged). Pairs of words of a line at distance 1, 2, 3; nulls after 500 draws: `inner` (inner words of a line in a new order), `column` (the word stays at its order in the line and goes to another line of the page), `class` (the words of a line swap places only within their class: the stem starts with a gallows / `ch`, `sh` / otherwise).

| anchor `tall` | text | `inner` | z | `column` | z | `class` | z |
|---|---|---|---|---|---|---|---|
| hand 2, neighbours | 0.166 | 0.181 | −3.2 | 0.169 | −0.6 | 0.159 | +1.7 |
| hand 2, one apart | 0.198 | 0.179 | +3.5 | 0.169 | +4.9 | 0.185 | +2.9 |
| hand 2, two apart | 0.184 | 0.176 | +1.3 | | | | |
| hand 3, neighbours | 0.198 | 0.188 | +2.3 | 0.170 | +6.1 | 0.184 | +3.6 |
| hand 3, one apart | 0.204 | 0.187 | +3.6 | 0.172 | +6.9 | 0.190 | +3.3 |
| hand 3, two apart | 0.182 | 0.184 | −0.3 | | | | |

- **Size:** one word apart the same anchor is 1.9 percentage points more frequent than in the shuffled line in hand 2 and 1.7 points in hand 3 (out of about a fifth of the words); two apart no longer. For direct neighbours hand 2 has 1.5 points less, hand 3 1.0 point more.
- **It is not the position in the line:** against the null `column` the excess one word apart holds (by 2.9 and 3.2 points, z +4.9 and +6.9).
- **Partly it is the alternation of two classes, partly concrete anchors.** The class itself: in hand 2 neighbours have the same class in 0.321 against 0.353 (z −5.0) and words one apart in 0.372 against 0.352 (z +2.9); in hand 3 neighbours 0.376 against 0.374 (z +0.3), one apart 0.393 against 0.373 (z +3.4). When the order of the classes is held (null `class`), the deficit for neighbours in hand 2 disappears (z +1.7), the excess one word apart remains by about two thirds (by 1.3 points in hand 2, by 1.4 in hand 3; z +2.9 and +3.3).
- **Triples A · B · A′** (outer words on one anchor, the middle on another): 544 of 3,483 triples of hand 2 and 623 of 4,467 of hand 3. By classes in hand 2: gallows · `ch/sh` · gallows 19.7%, `ch/sh` · gallows · `ch/sh` 13.2%, gallows · other · gallows 12.3%; in hand 3 22.2%, 6.1% and 13.6%. They repeat at most twice; in hand 2 `shey qokain chedy`, `shedy qokain shey`, `ol chedy qol`, `qol chedy qol`, `qokain olshey qokain`, `sheedy qokedy chedy`, `chedy qokain chckhy`, `shedy qol shedy`, `qokal chcthy qokain`; in hand 3 only `shedy qokaiin chedy`. So the pattern does not make a pair of repeated phrases, it is spread out.

### Fix of plant C and what it changes in strength

Two errors in the plant of family C of the first run, both confirmed: (1) the greedy assignment of signs to letters left 2 to 6 letters out of 17 without a sign (on average 3 to 4) and the writer of the plant left them out of Latin; the corrected assignment gives a sign to all seventeen, where there are at least 17 signs in use in the section (for the prefix there are often fewer); (2) the knob "finger stays" was tuned to the stem N4 instead of the anchor.

| hand 2, same anchor beside | manuscript | first plant | corrected plant |
|---|---|---|---|
| number of `e`, `tall` | 0.166 | 0.114 | 0.159 |
| ending, `first` | 0.145 | 0.111 | 0.137 |
| prefix, `first` | 0.145 | 0.085 | 0.142 |
| prefix, `last` | 0.300 | 0.136 | 0.251 |

The sentence of the first run that plant C "cannot keep" the profile of the manuscript was for the most part an error of the plant; for `tall` and `first` the corrected plant keeps it, for `last` not.

Gate with the corrected plant (12 pages, both hands): `ending first` passes (as before), newly `e first` and `ending tall`, and `e tall` with the variant `cut`. No longer passing are `prefix first`, `prefix last` and `e tall` (and on 6 pages `ending tall`): their "no" from the first run rests on a gate that read a plant without three to four letters and is therefore weaker (the views themselves on the manuscript lay within the nulls). Where the corrected plant passes, it returns almost whole (0.78 to 1.00 letters, C −3.15 to −3.32), but the lowest z stays small (C 2.8, E 2.6): the nulls `r2_order` and `matched` lie close, a fixed position of the wheel is a fixed substitution. The strength of C did not rise through the fix, it only moved to other axes.

### Probe and gate of the addendum

`plant_addition.jsonl`, `gate_addition_run.txt`, `profiles_addition_run.txt`.

| family | cells | probe | read | letters back (read) | lowest z (C / E) of the registered |
|---|---|---|---|---|---|
| A, one stream, 12 pages | 48 | 48 | 47 | 0.82 to 1.00 | 2.2 / 2.2 |
| A, two streams, 12 pages | 48 | 48 | 46 | 0.86 to 1.00 | |
| A, anchor variants | 32 | 32 | 32 | 0.89 to 1.00 | |
| A, 6 and 3 pages | 16 | 16 | 11 | 0.85 to 0.99 | |
| S, 12 pages | 36 | 28 | 24 | 0.53 to 1.00 | 1.7 / 2.2 |
| S, 6 and 3 pages | 4 | 3 | 3 | 0.97 to 1.00 | |
| S and P, phases and variants | 24 | 24 | 24 | 0.98 to 1.00 | 2.6 / 5.0 (P) |
| Q, 12 pages | 24 | 23 | 6 | 0.88 to 1.00 | 5.0 / 4.0 |
| Q, variants and short sections | 10 | 10 | 0 | | |
| R, 12 pages | 18 | 18 | 9 | 0.78 to 1.00 | 2.8 / 2.6 |
| R, 6 and 3 pages, `cut` | 14 | 14 | 10 | 0.67 to 1.00 | |
| f57r + f66r (all) | 9 | 2 | 0 | | |

- The reader of runs has strength almost everywhere (three cells of hand 2 under `last` are unread). The plant keeps the shape of the section exactly; profile: same anchor beside 0.166 / 0.147 (hand 2, `first` line `tall`), words in single-word runs 0.74 / 0.76.
- **Plant A does not carry the excess one word apart:** the same anchor one word apart 0.198 in the manuscript against 0.141 in the plant with one stream and 0.150 with two streams (hand 2; hand 3 0.204 against 0.142 and 0.158). Not even two streams written independently produce it; it is a difference against the manuscript that the reader does not explain. The numbers of the plant one word apart are not in the outputs of the folder (`profiles_addition_run.txt` has only neighbours: 0.147 and 0.138 in hand 2).
- Q passes only for one view in both hands (`ending` → ring, `prefix` → quadrant, `first`); for the others the search of two tables by alternating steps does not find the plant (0.01 to 0.87 letters).
- Four cells pass the rule with 0.53 to 0.78 letters back (two for S with their own stream keys, two for R); the registered views have at least 0.77.
- One line from the pool differed from the local one in the second digit of the training score and in the profile of the plant (another machine), the measures C, E and letters back matched; the three other verified lines match to the digit.

### Registration and manuscript of the addendum

94 views: A 64 (61 on 12 pages, 3 on 6), S 18, P 6, Q 1, R 5. Undecided 50. `registration_addition_void_1.json` is void: it took the view R with the variant `cut` as already run as C; the manuscript did not run under it. Two views R which the first registration let run as C and which the corrected plant is recognised by the gate (`ending first` on 12 pages, `e tall` on 6) were not run again.

`manuscript_addition.jsonl`, `manuscript_addition_run.txt`, `verdict_addition_run.txt`; 188 cells, once. How many of the 20 draws of each null lie below the manuscript (least / median / most) and z, 12 pages:

| family, hand | cells | C | E | C draws below | z for C | E draws below | z for E |
|---|---|---|---|---|---|---|---|
| A one stream, hand 2 | 35 | −4.11 to −4.85 | 0.36 to 0.51 | 0 / 10 / 20 | −2.9 to +3.7 | 0 / 10 / 20 | −3.2 to +3.3 |
| A one stream, hand 3 | 35 | −4.47 to −4.93 | 0.39 to 0.49 | 0 / 8 / 20 | −3.2 to +2.5 | 1 / 9 / 20 | −1.5 to +2.4 |
| A two streams, hand 2 | 26 | −4.33 to −4.88 | 0.37 to 0.46 | 0 / 11 / 20 | −2.2 to +2.6 | 1 / 10 / 20 | −2.2 to +2.2 |
| A two streams, hand 3 | 26 | −4.38 to −5.00 | 0.36 to 0.45 | 0 / 9 / 20 | −2.9 to +4.9 | 0 / 10 / 20 | −2.4 to +2.4 |
| S, hand 2 | 17 | −4.56 to −5.03 | 0.37 to 0.44 | 0 / 11 / 20 | −1.7 to +2.6 | 0 / 12 / 19 | −1.7 to +1.4 |
| S, hand 3 | 17 | −4.60 to −5.14 | 0.32 to 0.47 | 0 / 11 / 20 | −2.4 to +2.8 | 0 / 10 / 20 | −3.2 to +1.9 |
| P, hand 2 | 6 | −4.65 to −4.94 | 0.36 to 0.45 | 0 / 8 / 19 | −2.0 to +1.6 | 0 / 9 / 18 | −1.8 to +1.2 |
| P, hand 3 | 6 | −4.67 to −4.98 | 0.40 to 0.45 | 0 / 10 / 19 | −2.4 to +1.4 | 4 / 13 / 18 | −0.6 to +1.4 |
| Q, hand 2 / hand 3 | 1 / 1 | −4.50 / −4.57 | 0.44 / 0.39 | 14 to 17 / 17 to 20 | +0.4 to +1.5 | 15 to 18 / 6 to 9 | −0.5 to +1.2 |
| R, hand 2 | 3 | −4.49 to −4.59 | 0.39 to 0.43 | 2 / 11 / 19 | −1.2 to +1.3 | 2 / 7 / 18 | −0.9 to +1.2 |
| R, hand 3 | 3 | −4.67 to −4.72 | 0.43 to 0.47 | 2 / 6 / 12 | −1.2 to +0.4 | 9 / 18 / 20 | −0.1 to +3.5 |

The nulls lie in the same place (A: C −4.09 to −4.92, E 0.39 to 0.50); plants C −3.15 to −3.74, E 0.60 to 0.83. Short sections (A and S on 6 pages, R on 3) within the nulls.

- **Closest are four cells, always without the second hand: three in hand 2 and one in hand 3.** `length` across the page, `last`: C above 20 / 20 / 19 draws and E above 20 / 19 / 20 (C −4.15, E 0.51; z +0.9 to +2.9); the same axis in hand 3: E above 3 / 4 / 2. `last` by line, `first`: 20 / 19 / 18 and 20 / 19 / 20; hand 3 in the middle of the nulls. `last` across the page, `tall`: 20 / 20 / 19 and 19 / 18 / 19; hand 3 E above 4 / 2 / 5. In hand 3 pairs one apart `k2s4` by line with a searched phase: C above 20 / 20 / 19 and E above 18 / 18 / 19 (C −4.60, E 0.47); hand 2 of the same view E above 11 / 5 / 10. For three cells of hand 2 it is a known shape: hand 2 lies at the upper edge of the nulls and hand 3 does not (I419 to I422, first run); with 188 cells a few places by one draw are expected. False pass of the rule from the draws: 8 of 11,520.
- **The anchor variants did not help:** none of the 50 cells with `own`, `noe`, `cut` or all three has C or E above all draws of its nulls; with a searched phase neither (P and S, 16 cells).
- **The geometry of the wheel does not help here either:** against `r2_order` the manuscript does not stand.

### Demo of the addendum

`show_A_digits_e_line_tall_run.txt`, `show_A_first_line_two_streams_tall_run.txt`, `show_A_length_page_last_run.txt` (key of hand 2; reader | solver | null `line`).

A, `digits_e` by line, `tall` (the literal picture: run on the anchor, digit = numbers of `e`):

```
f66r.54   word      edit     place  takes                            key  solver  null
          qokeeody  qo/2/dy      7  run of 8, 7 + shift 11 -> 1      f    l       a
          qokeody … kodary       7  (týž běh)
f57r.3    ferri    / lsiia    / aosrn
f57r.4    aduuruim / tiuuiuai / uamtriao
```

Eight words of `f66r.54` stand on the anchor `k`, so the whole line is one run and one letter; of the eight edits the reader sees the first three numbers of `e` (2, 1, 1).

| | `f66r.54` | `f57r.3` | `f57r.4` |
|---|---|---|---|
| A `first`, two streams | `ae` / `su` / `ia` | `aocnri` / `snteoi` / `iieiue` | `usnnaulnm` / `ereesemec` / `uuirsilis` |
| A `length` across the page, `last` | `pra` / `ora` / `cul` | (run from the line above) | `gag` / `cac` / `tlt` |

Solver from the held-out pages of hand 2 (from f75v):

- A `digits_e`: "iiitusiietotreritreoetsuscetuucsalisrnturoueiiususiiitctuasetacsuapiseieiuioeseicupeausuaiaeacirnuetiucordiausiseuseuadettituseuises…"
- A `first`, two streams: "tumocueunereeoeedaesrseeuine?sseiuatcusucciasctrrroeispaincipipeticuiciouituioiatceoriicsirutuiuesnoiseasasoicisiu…"
- A `length` across the page, `last` (the cell closest to the rule): "saroassantetelemuesantuirtuasttlitatiuauaruarte?arreiuasicmaserenitiniseuatcs?atdierpuatanasuaparsaruientpaminucenatuauiuiusuuenssas…"

### Where it breaks and a hypothesis from the place

- **A run as a letter loses the edits.** `f66r.54` is one run; for eight words to carry more than one letter, every edit would have to be read (that is I422, one letter per word, ✖), or pairs (B, ✖). In between there is no place: the run either discards seven edits of eight, or falls apart into words.
- > ?? Hypothesis (mine, not measured): the excess of the same anchor one word apart is not two independent streams of a message (a plant with two streams does not produce it, 0.150 against 0.198), but a link between a word and the word one apart. A candidate is a step there and back: the scribe goes from anchor A to B and returns to A′, so the word one apart is "the same place with another edit" and the middle word is a detour. A test in place: in triples A · B · A′ compare the edits of the outer words (`shedy qokain shey`: `dy` against `y`; `qol chedy qol`: the same) against triples without matching anchors; if the outer words differ in the edit less than the null `class` gives, A′ is a return to A and the unit read is the triple, not the run. It is a new direction, it belongs to RemoteFox.

### What I did not do or narrowed in the addendum

- Anchor variants only on seven axes and 12 pages; `own` for Q means "`ch` / `sh` have no ray", for R only `cut` goes (the reader of R is the reader of the first run).
- The searched phase only on four axes; for A the phase is not searched (it only renames the streams).
- Q with all three variants was not run (signs 3.835 and 3.838 bits, below Latin 3.845); `last` for Q neither.
- Plants of the addendum without 5% errors; S and P without the scribe's knobs. Plant A left out at most 69 letters per text (a letter that no run can write at the given place).
- The symbol `digits_s4` (digits of the view `k2s4` instead of the number of `e`) I built and removed before the gate because of scope.
- Languages Latin only; one seed per cell.

### How to run the addendum

```
env $X ~/voynich_venv/bin/python3 $W/2026-12-07_spoj/anchor_lags.py > results/2026-12-07_anchor_over_words/anchor_lags_run.txt
env $X ~/voynich_venv/bin/python3 $W/2026-12-07_spoj/anchor_places.py > results/2026-12-07_anchor_over_words/anchor_places_run.txt
env $X ~/voynich_venv/bin/python3 $W/2026-12-07_spoj/ring_entropy_quarter.py > results/2026-12-07_anchor_over_words/ring_entropy_quarter_run.txt
env $X ~/voynich_venv/bin/python3 $W/2026-12-07_spoj/spoj_more_run.py plant        # then register, manuscript, verdict
env $X ~/voynich_venv/bin/python3 $W/2026-12-07_spoj/spoj_more_show.py --family A --symbol digits_e --segment line
env $X ~/voynich_venv/bin/python3 $W/2026-12-07_spoj/spoj_pool.py bundle --mode plant --addition --shards 26 --out <folder>
```

Tests of the addendum: `$W/2026-12-07_spoj/test_spoj_more.py` from `data/` (12). Computation of the addendum: probe and gate 45.7 core-hours, manuscript 31.3; total 77.0 (x86), with the first run 99.2.
