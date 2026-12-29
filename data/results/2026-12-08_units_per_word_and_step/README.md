# 2026-12-08 units_per_word_and_step

```toml
name = "units_per_word_and_step"
date = 2026-12-08
what = "Two readers of hypotheses of the outer reader. Family U: a word carries 2 to 4 letters of the same alphabet of seventeen, one per UNIT of the word, the plaintext is a stream of units across word boundaries; five divisions of the word into units, a common map or one per unit position, a key per section, per page, a shift or one of M maps per section. Family K: the letter is the STEP of the word's anchor on the row of ring 2 against the preceding word (or the one before that)"
question = "Can a continuous section of one hand be read as a language when every unit of a word carries a letter (U), or when the step of the anchor between neighboring words carries it (K)?"
measure = "C (bits of Latin per letter after the battery solver) and E (share of letters in Latin forms of 3 or more letters) on the held-out part; alongside the share of unread letters, for plants letters read back and the score of the found key against the planted one"
null = "by the same code, 20 draws each, every draw with its own search and its own solver run: `line`, `adjust`, `slots`, for a key per section `sections`, for wheel items `items`, for family K `r2_order`"
control = "power probe and gate with planted Latin before the manuscript, two search seeds: plant read in every length unit under both seeds in 100 of 332 views (K 81 of 204 without the axis with the shift of the edit, U 19 of 110); a plant of family U written by units must keep the units per word within a tenth of the manuscript; cross check: a plant by units is not read by readers of one and two letters per word and the other way round; trial part on the pool = local row per digit"
script = "workbench/b0/2026-12-08_jednotky/unit_run.py (common unit_common.py; parts for the pool unit_pool.py, demonstration unit_show.py)"
commit = "see git log"
verdict = "no (100 registered views, Latin, two seeds): no view reads, none of the 374 cells stands above all draws of all its nulls. 232 views undecided or out of range (plant not read, plant does not keep the shape, a step with an edit shift not run because of a ceiling). Aside: with the words of the section \"unit = letter\" a language cannot be written; the excess \"the same anchor every other one\" is an alternation of word classes and grows stronger after cutting the `l`-words"
result = "manuscript: K (298 cells) C −3.84 to −5.01, E 0.13 to 0.55; above all 20 draws of `line` in C in 61 cells, above `r2_order` in 6, in C and E above both in none (plants C −3.16 to −3.51). U (76 cells) C −3.42 to −4.45, E 0.39 to 0.62; above `slots` in C in all 76 (median z +11.4), above `items` in none of 52 (median z −1.2), above `adjust` in 6 (plants C −3.14 to −3.98)"
facts = ["I442", "I443", "I444"]
files = ["registration.json", "plant.jsonl", "plant_own_words.jsonl", "manuscript.jsonl", "word_stock_run.txt", "anchors_run.txt", "shapes_run.txt", "gate_run.txt", "plant_summary_run.txt", "profiles_run.txt", "manuscript_run.txt", "verdict_run.txt", "show_f66r_units_greedy_run.txt", "show_f66r_step_two_words_run.txt", "show_hand2_units_greedy_run.txt", "show_hand2_step_two_words_run.txt"]
data_in_git = true
filled = "builder (branch jednotky_1208), 8 Dec 2026"
```

**Where the assignment came from.** Two older probes of the outer reader (`per_page_unit_decoder.py`, `positional_slot_decoder.py`, code outside `main`, described in `remotefox/remotefox_otoceni_a_uprava.md`) that were not measured with today's tools, and a supplemented assignment; it is not RemoteFox's thesis. Only the sentence about the number of signs per word is his (`remotefox/remotefox_loupani_obalky_skrtani.md`, 10 Nov 2026, ~19:45): "one sign per word seems terribly little to me, that would be the whole voynich really just a couple of pages of text. i would rather expect 2-4"; and about the plant (6 Nov 2026): "the cipher contains no filler … a letter expands randomly into 1-10 letters". Where those letters are in the word (units, slots, wheel items, step of the anchor) is supplied by the hypothesis.

**Result:** no. None of the 100 views that the gate recognized reads on the manuscript, and not a single one of the 374 cells does. Three things next to the verdict:

1. **Unit = letter:** Latin (and Italian, Occitan, Middle High German) cannot be written like that with the words of the section; the section would have to have 1.2× to 3.0× more distinct words (first section).
2. **Step between words:** the manuscript often stands above a shuffled line (C in 61 of 298 cells), but never above a row of the wheel in random order (6 of 298, none in C and E). The reader sees the order of words, not the row of the wheel.
3. **The excess "the same anchor every other word"** (I429) is reproduced, after cutting the `l`-words it strengthens, and it is an alternation of word classes, not a place on the row (second section).

**Limits:**

- Latin only (the vocabulary also in three other languages, the reader not); first reading of the word from `box.sources`; stem N4.
- The plant of family U does not have the vocabulary of the manuscript (it composes a third to nine tenths of the words), no division meets the strict profile rule; the gate therefore says "the reader reads Latin written by units at the word lengths of the manuscript", not "reads a text that looks like the manuscript".
- Undecided: slots (the plant does not keep the shape), shift per section except for one view (the search does not find the key), units on the section with f66r (limit of the text), step with the shift from the edit (plant read in 3 views, manuscript not run because of the core-hours ceiling).
- A two-beat scheme with its own key for even and odd words and pairs of neighboring words as a symbol were not built (other readers, further construction).
- The anchor of the readers is from the stem without `y`; stems `ch…`, `sh…` are bare and have either a searched place (after the first sign) or break the chain. The word class in which the every-other-word excess is enters the reader only through those searched places.
- Section = paragraph of `box.sources` (blocks of f66r by marginal words not).
- The collected outputs of the parts are cut off around 7.6 kB; the parts that fell out because of that were computed again, the resulting files are complete (check: no part of the manuscript is missing).

## A finding before the reader: with the words of the manuscript "unit = letter" cannot write a language

`word_stock_run.txt` (`unit_run.py stock`; only the plant writer, no reader; 12 pages, map `one`, key random with the letters dealt by the frequencies of the language). The writer writes every word of the section again with as many units as it has in the manuscript, n units carry n further letters of the plaintext; when the section has a word that writes those letters, it takes it, otherwise it composes the word by units.

| division | hand | units per word, manuscript / plant | word types, manuscript / plant | entropy of units (bits), manuscript / plant | words that the section does not have and must be composed (Latin; Italian, Occitan, Middle High German) |
|---|---|---|---|---|---|
| `canon` | 2 | 3.97 / 3.91 | 1,129 / 3,396 | 4.44 / 5.75 | 89 %; 91, (text short), 90 |
| `canon` | 3 | 4.01 / 4.01 | 1,925 / 4,240 | 4.60 / 5.77 | 88 %; 83, (text short), 79 |
| `fewest` | 2 | 2.26 / 2.24 | 1,129 / 1,715 | 6.14 / 6.76 | 42 %; 44, 42, 40 |
| `fewest` | 3 | 2.29 / 2.29 | 1,925 / 2,314 | 6.66 / 7.26 | 34 %; 37, 35, 33 |
| `greedy` | 2 | 2.26 / 2.25 | 1,129 / 1,798 | 6.00 / 6.80 | 41 %; 39, 41, 37 |
| `greedy` | 3 | 2.29 / 2.29 | 1,925 / 2,231 | 6.57 / 7.16 | 34 %; 35, 35, 34 |
| `pairs` | 2 | 2.20 / 2.12 | 1,129 / 1,712 | 5.96 / 7.20 | 34 %; 42, 41, 40 |
| `pairs` | 3 | 2.26 / 2.17 | 1,925 / 2,457 | 6.49 / 7.59 | 41 %; 31, 30, 34 |
| `slots` | 2 | 1.96 / 1.44 | 1,129 / 798 | 5.93 / 6.96 | 7 % composed, but 43 % of words changed the slot pattern and 5 % of letters left out |
| `slots` | 3 | 1.92 / 1.38 | 1,925 / 1,133 | 6.62 / 7.62 | 6 % composed, 43 % of words changed the pattern |

- **What the number says.** If the unit were a letter and the text a language written with a random balanced key, the section would have to have 1.2× to 3.0× more distinct words (hand 2: 1.5× to 3.0×; hand 3: 1.2× to 2.2×) and a 9 to 29 % higher entropy of units (hand 2: 10 to 29 %; hand 3: 9 to 25 %) than it has. A third to nine tenths of the words that Latin (and likewise Italian, Occitan, Middle High German) would need, the section does not have.
- **Slots.** The prefix slot has a handful of classes and cannot write most letters; two fifths of the words would have to have a different slot pattern than they have, and the words come out a quarter shorter.
- **The opposite direction** (the scribe may use only the words of the section, takes the longest one that writes the next letters; Latin, `plant_own_words.jsonl`): it writes almost everything, leaves out 0 to 1.7 % of letters (slots up to 4.8 %, canon 6 to 15 %), but uses only 16 to 51 % of the word types of the section (canon 176 and 192 of 1,129, 302 and 316 of 1,925; wheel items 457 to 541 of 1,129 and 843 to 871 of 1,925) and the words come out shorter (canon 1.5 to 1.8 units per word against 4.0; wheel items 1.9 to 2.2 against 2.26 to 2.29). So Latin can be written with the words of the section, just not so that the section comes out: most of its words stay unused.
- **What the number does not say.** It is one random balanced key per language, not the best possible one: a key chosen so that the words of the section write as much language as possible was not searched by the probe (the reader searches for it on the manuscript itself, section Manuscript). On the sentence about the number of letters per word and "no filler": homophones at the level of units do not shrink the vocabulary (every n-tuple of letters needs its own word), whereas a fixed list of output words from which the scribe chooses does; the number says only that between these two the manuscript looks like the latter, not how many letters a word carries.
- **Rule for the shape of the plant.** The gate takes a plant of family U that keeps the units per word within a tenth of the manuscript, leaves out at most 1 % of letters and breaks at most 5 % of words (`shape_fits`, in the registration beforehand). The strict rule (units per word, word types and entropy of units within a tenth, `profile_fits`) is written alongside and no division meets it in Latin (of 76 written cells of four languages one: hand 3, greedy decomposition by position, Occitan). Slots do not pass even the weaker one: undecided because of the plant.
- The plants until 8 Dec 18:40 were written by a writer using only the words of the section; their power probe lies alongside in `plant_own_words.jsonl` and does not go into the verdict.

## Description without a reader: the every-other-word excess is an alternation of word classes and after cutting the `l`-words it strengthens

`anchors_run.txt` (`unit_run.py anchors`): the share of pairs of words of a line at distance 1, 2, 3 with the same anchor or class, against 500 draws of the inner order of the line (first and last word in place). Five forms of the text (axis `clean`), four measures by the same code. In a cell: share every other word / mean of the null, z; after the semicolon z of direct neighbors. Word counts (hand 2: 4481 → 5004 → 3919 → 4367 → 4181 | hand 3: 5589 → 6022 → 3884 → 4179 → 4062 | f57r + f88v + f66r: 507 → 545 → 418 → 448 → 414); 5,004 for hand 2 after cutting matches the count of the outer reader, the same cut.

| section | measure | as is | `l` cut | without first lines | both | both, without words with a bench |
|---|---|---|---|---|---|---|
| hand 2 | anchor I429 (stem N4 also with `y`) | 0.198 / 0.179, z +3.6; neighbors z −2.8 | 0.193 / 0.169, z +4.6; neighbors z −4.7 | 0.196 / 0.179, z +3.1; neighbors z −3.6 | 0.194 / 0.171, z +4.2; neighbors z −4.9 | 0.194 / 0.175, z +3.5; neighbors z −3.4 |
| hand 2 | class, two (gallows / `ch`, `sh`) | 0.220 / 0.203, z +3.4; neighbors z −7.8 | 0.219 / 0.195, z +4.8; neighbors z −8.3 | 0.213 / 0.193, z +3.9; neighbors z −7.9 | 0.215 / 0.187, z +5.4; neighbors z −8.1 | 0.205 / 0.185, z +4.1; neighbors z −6.0 |
| hand 2 | class, three (I429) | 0.372 / 0.353, z +2.8; neighbors z −5.1 | 0.366 / 0.346, z +2.9; neighbors z −6.4 | 0.371 / 0.347, z +3.2; neighbors z −5.5 | 0.369 / 0.343, z +3.7; neighbors z −6.7 | 0.370 / 0.351, z +2.5; neighbors z −4.5 |
| hand 2 | anchor of the readers (stem without `y`) | 0.161 / 0.151, z +2.1; neighbors z +0.2 | 0.140 / 0.131, z +2.3; neighbors z +0.6 | 0.157 / 0.148, z +1.8; neighbors z −0.6 | 0.137 / 0.130, z +1.8; neighbors z −0.0 | 0.145 / 0.140, z +0.9; neighbors z +1.1 |
| hand 3 | anchor I429 (stem N4 also with `y`) | 0.203 / 0.187, z +3.7; neighbors z +2.5 | 0.190 / 0.171, z +4.5; neighbors z +2.6 | 0.200 / 0.181, z +3.6; neighbors z +2.0 | 0.191 / 0.168, z +4.5; neighbors z +1.9 | 0.190 / 0.171, z +3.6; neighbors z +2.6 |
| hand 3 | class, two (gallows / `ch`, `sh`) | 0.270 / 0.253, z +3.9; neighbors z −2.1 | 0.260 / 0.241, z +4.2; neighbors z −2.5 | 0.238 / 0.221, z +3.3; neighbors z −1.0 | 0.231 / 0.212, z +3.5; neighbors z −1.4 | 0.231 / 0.214, z +3.0; neighbors z −0.9 |
| hand 3 | class, three (I429) | 0.393 / 0.372, z +3.1; neighbors z +0.3 | 0.389 / 0.367, z +3.6; neighbors z −0.1 | 0.379 / 0.357, z +2.9; neighbors z +0.8 | 0.382 / 0.356, z +3.6; neighbors z +0.6 | 0.384 / 0.360, z +3.4; neighbors z +0.9 |
| hand 3 | anchor of the readers (stem without `y`) | 0.190 / 0.175, z +3.5; neighbors z +3.9 | 0.171 / 0.155, z +4.1; neighbors z +4.8 | 0.182 / 0.167, z +3.0; neighbors z +3.3 | 0.166 / 0.149, z +3.5; neighbors z +3.9 | 0.169 / 0.155, z +2.8; neighbors z +4.5 |
| f57r + f88v + f66r | anchor I429 (stem N4 also with `y`) | 0.227 / 0.219, z +0.5; neighbors z −0.9 | 0.214 / 0.199, z +1.0; neighbors z −1.1 | 0.233 / 0.226, z +0.4; neighbors z −0.2 | 0.216 / 0.205, z +0.6; neighbors z −0.1 | 0.223 / 0.212, z +0.6; neighbors z −0.6 |
| f57r + f88v + f66r | class, two (gallows / `ch`, `sh`) | 0.284 / 0.263, z +1.3; neighbors z −2.2 | 0.273 / 0.247, z +1.7; neighbors z −2.2 | 0.267 / 0.248, z +1.1; neighbors z −2.5 | 0.261 / 0.238, z +1.4; neighbors z −2.5 | 0.258 / 0.229, z +1.6; neighbors z −2.1 |
| f57r + f88v + f66r | class, three (I429) | 0.403 / 0.375, z +1.4; neighbors z −2.7 | 0.393 / 0.369, z +1.2; neighbors z −2.2 | 0.393 / 0.372, z +0.9; neighbors z −2.7 | 0.391 / 0.363, z +1.3; neighbors z −2.3 | 0.392 / 0.357, z +1.4; neighbors z −1.6 |
| f57r + f88v + f66r | anchor of the readers (stem without `y`) | 0.212 / 0.202, z +0.6; neighbors z −1.4 | 0.198 / 0.180, z +1.3; neighbors z −1.6 | 0.220 / 0.208, z +0.8; neighbors z −0.6 | 0.201 / 0.184, z +1.2; neighbors z −0.6 | 0.213 / 0.200, z +0.8; neighbors z −0.8 |

- **The anchor I429 is reproduced** (hand 2 every other word 0.198 against 0.179, z +3.6; neighbors 0.166 against 0.181) **and the prediction of the outer reader holds:** after cutting the `l`-words the every-other-word excess strengthens (hand 2 +3.6 → +4.6, two classes +3.4 → +4.8; hand 3 +3.7 → +4.5 and +3.9 → +4.2) and so does the deficit at neighbors in hand 2 (−2.8 → −4.7). Throwing out the first lines of paragraphs adds nothing by itself.
- **Where the excess is:** in the alternation of word classes (a stem with a gallows against a stem `ch` / `sh`), not in the place of the gallows on the row. The anchor I429 gives all stems `ch…y` and `sh…y` the same place `y`, so it behaves as a class. With the anchor as the readers of this probe take it (from the stem without `y`, a bare stem does not share an anchor), half is left for hand 2 (+2.1) and the cut does not move it (+2.3).
- Hand 3 has an excess of the anchor at direct neighbors (anchor I429 from z +1.9 to +2.6, anchor of the readers +3.3 to +4.8), not a deficit as hand 2. Section with f66r: nothing above z +1.7.
- Until 8 Dec 21:10 the report of this probe said that the excess does not strengthen after cleaning; that held only for the anchor of the readers and is corrected by this.
- **Axis `clean` for further construction:** `unit_common.manuscript(unit, pages, clean)`, `clean` is an arbitrary set of the words `ljoint` (cut after `l`, rule I374), `nofirst` (first line of the paragraph out), `nobench` (words with a bench out); it returns the text in the shape `pair_common.Text`.

## How it differs from what was measured

| what | what it read | how it differs |
|---|---|---|
| I398, `2026-11-24_wordwise_units` | every unit of the canon = letter, ONE common map, 8 pages (2,866 words), nulls `inside` and `chain`, one seed | without a map per position, without a key per section, search with a start of 6 bits, other nulls; the gate C + E is there |
| I430, `2026-12-08_two_letters_per_word` | two halves of the word (stem \| edit), two maps | two letters, not units; it has neither three slots nor wheel items |
| I423, `2026-12-07_section_setting_reader` | shift or regime per section | one letter per word (anchor + shift of the edit) |
| I419, I421, I422 | word class, edits of k words, anchor + shift → 1 letter | one letter per word or per several words |
| I366, I367 | autokey on the open letter before, order of the alphabet from a list | a hidden state (the letter before), not a step of the observable anchor of the word |
| I428 (families A, B, S), I429 | run of words on the same anchor = letter; anchor + shift from the edits of k words; description "the same anchor every other word" | the run is only step 0; the value of the step between words is read by none |
| A15, I412 | description: counts of `e` and `i` between neighbors do not step; the edit carries 1.8 to 1.9 bits | they say nothing about the step of the stem anchor |
| I146 | fixed step +1 along the row between the FIRST UNITS of neighboring words; share of pairs with d = 1 against nulls | asks whether one value of the step is more frequent; here every one of the 17 values of the step is a letter, the anchor is from the stem (not the first unit) and the reading (C, E) is judged |
| I338, `2026-11-18_move_reader` | a symbol of the text (cut of the word) marks a shift along the row, the open letter is the HIDDEN place reached; a table [shift][symbol] learned by EM, 8 pages | there the step is hidden and learned by a table; here the step is visible (the difference of two anchors on the row) and the letter is the step itself |
| I404, `2026-11-25_ring1_word_order` | beginnings of neighboring words as a walk along neighboring items of RING 1 (stands or one step); gate before construction | ring 1 and only steps 0 and 1; here the row of ring 2 and an arbitrary step mod 17 as a letter |
| I411, `2026-12-04_carrier_stem_walk` | stems of neighboring words as a walk along neighboring items of any ring (stands or one step); gate before construction | items of the rings and only steps 0 and 1, without reading; here the place of the sign on the row of seventeen, every step a letter, plant and gate C + E |
| `positional_slot_decoder.py` (outside `main`) | three positional alphabets (beginning, middle, end), alphabet of 20 signs, own score of the four-gram as z, 10 draws, f66r, f76r and ~1,000 words | without C + E, without 17 letters, without registration |
| `per_page_unit_decoder.py` (outside `main`) | units of the canon or pieces (`qo`, run of `e`, final `dy`), at most 28 kinds (rare ones in one bin), OWN KEY PER PAGE: odd lines training, even reading; and a step by units along ring 2 | see below |
| `disc_offset_unrotator.py` (outside `main`) | step `(pos_t − pos_t−1) mod 17` between whole words, own anchor rule, own score as z, 12 draws, 289 to 1,000 words | without C + E, without anchors `tall` / `first` / `last`, without the every-other-word step, without a bare stem with a searched place |

**What exactly `per_page_unit_decoder.py` computes** (read from the code): the many-to-one map is searched by `many_to_one.search` with an annealing start of 6 bits on the odd lines of one page, the even lines it reads and for Latin runs them through `decrypt.Reading`, `decrypt.solve(shifts=False)` and `decrypt.segment`, so it does compute C and E through the battery. The nulls are `line` (inner words of the line shuffled) and a Markov chain of pairs of units, default 12 draws, judged by z (the count of draws below the text it prints only for the plant). It has no registration, no "above all draws" rule and no stored printout; the numbers are only in `remotefox/remotefox_otoceni_a_uprava.md`: manuscript from −2.25 to +1.0, a one-page plant from +5 to +17.8. The sentence in the README of result I430 "without the gate C + E" is therefore not exact: C and E are there, what is missing is the gate rule, 20 draws and the registration.

## How it is read

- **Text** from `box.sources`, first reading of the word. Hand 2 f75r to f80v, hand 3 f103r to f108v (12 and 6 pages, odd pages training, even held out); section f57r + f88v → f66r (f57r and f88v are learned, f66r read) and the other way round.
- **Division of the word into units (U).** `canon`: the units of the canon as they are. `slots`: prefix \| head \| run of `e` and ending (`edit_digits.split_prefix`, `split_ending`), an empty slot carries nothing. `fewest`: fewest pieces, each run of signs inside one item of rings 1, 3, 4 (rule `box.wheel.windows.fewest`; a sign that is in no item is a piece by itself). `greedy`: the same pieces from the left, always the longest. `pairs`: units of the canon by twos from the left, an odd last one alone. Every unit has a position: first / inner / last (for slots the slot).
- **Maps.** `one`: one map unit → letter; `position`: own map for every position into the same alphabet (channel of homophones separately per position, `many_to_one_groups`).
- **Key.** `text`: one per section, two-stage search with a hot start. `page`: own key for every page, odd lines training, even reading (the shape of its probe). `shift`: letter = alphabet[(place(unit) + s(section)) mod 17], the section is a page or a paragraph; additive key (`additive_key`) from two starts, the better by the score of the training part (direct annealing from 300 bits; free letters of the classes, fitting and finishing annealing); for a held-out section it is searched from the section itself with the key frozen (`section_key.settled`). `modes`: M = 2 or 3 maps, a section written once; the largest section gives a map, the sections that read best under it take it, then maps and modes alternately.
- **Family K.** Anchor of stem N4 on the row (`stem_runs`: `tall` / `first` / `last`), L_i = alphabet[(pos(w_i) − pos(w_i−lag)) mod 17], lag 1 or 2; step across the end of the line yes / no (across the end of the page never). A stem without a sign of the row: `own` = a searched place for every first sign of such stems (`ch`, `sh`, sign of the family `a`, bench), `break` = the word carries nothing and breaks the chain. `edit`: in addition a searched shift for every edit of word i. The key is additive over the rows [place of word i, sixteen times the place of word i − lag, edit]: sixteen times the place is minus that place mod 17, so the place of a bare stem is ONE number on both sides of the step. When there is nothing to search (`break`, without the edit) the reader has no key and reads all pages.
- **The end is the battery** (`spoj_common.judged`): the letters read as `decrypt.Reading` (section = page, an unread unit is a slip), `decrypt.solve(shifts=False)`, `decrypt.segment`.
- **Read** = C and E above all 20 draws of every null of the axis; a view goes to the manuscript only when the plant passes in every length unit under both search seeds.
- **Null `items` instead of `matched`.** `box.wheel.dealt_items` with `matched` deals whole items among the places of a ring; the decomposition of a word into pieces of items does not depend on the place of the item, so the null would be the text itself. Here the signs of the items of rings 1, 3, 4 are dealt among the items and every item keeps its length.


## Plant and gate

Plant: Latin written by the same rule to the shape of the section, without filler, without scribal errors. Family U by units (section on the vocabulary above), family K with the words of the section: the scribe takes the word whose anchor makes the step that the letter asks for; a letter that no word can write from the given place is left out.

**Profile of the plant of family K against the manuscript** (`profiles_run.txt`, hand 2, 12 pages, `tall`): the most frequent anchor has in the manuscript 35 % of the words with an anchor (`k`), in the plant 12 %; the anchors stand on 10 of 17 places of the row. With a bare stem as a break, 24 to 39 % of the letters of the plaintext cannot be written (the plant is a gappy Latin: C −3.8 to −4.4 against −3.2 to −3.5 with a bare stem as a searched place, where 0 to 6 % are left out). A step as a letter therefore requires the anchors to be spread along the row roughly evenly (a random walk over 17 places), and the manuscript has them concentrated on `k`: the plant makes up for it with words that the manuscript uses rarely.

Gate (`gate_run.txt`, `plant_summary_run.txt`; view = axis × length; read = C and E above all 20 draws of every null, in every length unit, under both seeds):

| | views | plant keeps the shape | passed the power probe (`line`) | read, seed 1 | read by both | to the manuscript |
|---|---|---|---|---|---|---|
| K, 12 pages, bare stem = searched place | 12 | | 12 | 12 | 12 | 12 |
| K, 12 pages, bare stem = break | 12 | | 12 | 9 | 8 | 8 |
| K, 12 pages, cleaned text (every-other-word step 30, from the word before 6) | 36 | | 33 | 32 | 31 | 31 |
| K, 12 pages, with the shift from the edit | 6 | | 3 | 3 | 3 | 0 (core-hours ceiling) |
| K, 6 pages | 24 | | 22 | 19 | 17 | 17 |
| K, section with f66r, both directions (also cleaned) | 132 | | 33 | 26 | 13 | 13 |
| U, 12 pages | 45 | 26 | 29 | 15 | 14 | 13 (canon with one key out of range) |
| U, 6 pages | 15 | 9 | 10 | 6 | 6 | 6 |
| U, section with f66r, both directions | 50 | 31 | 13 | 3 | 0 | 0 |

- **Read plants:** K with a searched place of the bare stem C −3.16 to −3.51, E 0.48 to 0.82, key read back 0.99 to 1.00; U wheel items, digraphs by position and canon with modes on 12 pages C −3.14 to −3.39, E 0.72 to 0.83, read back 0.94 to 1.00 (on 6 pages C −3.25 to −3.49, E 0.65 to 0.79, read back 0.90 to 0.98); own key per page (the shape of its probe) passes for the canon (C −3.27 to −3.31, read back 0.99) and for the cheapest decomposition only barely (C −3.84 to −3.98, read back 0.58 to 0.71).
- **Undecided, search** (the found key has a worse score on the training part than the planted one): shift per section for slots, digraphs, the cheapest decomposition (except hand 2 per page) and the greedy decomposition per paragraph (13 of 20 cells on 12 pages, difference 0.3 to 1.0 bits per letter; for the canon the key returns and the view is undecided because of the plant of hand 2, which leaves out over 1 % of letters); modes per paragraph and M = 3 for digraphs and slots; half of the cells of the step with the shift from the edit.
- **Undecided, limit** (the found key has the same or a better score than the planted one, and the plant is not read): units on the section with f66r (the text does not determine a key of hundreds of classes), key per page on 6 pages and for digraphs.
- **Undecided, plant:** slots (the shape does not hold, section on the vocabulary), for the canon and digraphs those axes where the plant leaves out over 1 % of letters or breaks over 5 % of words.
- The second seed knocked out 2 views of K on 12 pages, 2 on 6 pages, 13 on the section with f66r and 1 view of U on 12 pages and 3 on the section with f66r. The columns "read" for family U count only the views whose plant keeps the shape.

## Cross check of the blind spot

12 pages, against the null `line` (`plant_summary_run.txt`); C of the text / median C of the null, in parentheses how many of 20 draws are below the text in C and in E. Read = 20 and 20.

| plant written | reader | hand 2 | hand 3 | |
|---|---|---|---|---|
| by units, canon | the same | −3.15 / −3.67 (20, 20) | −3.16 / −3.72 (20, 20) | read |
| by units, wheel items | the same | −3.23 / −4.08 (20, 20) | −3.20 / −4.20 (20, 20) | read |
| by units, slots | the same | −3.48 / −4.54 (20, 20) | −3.50 / −4.41 (20, 20) | read (plant does not keep the shape) |
| by units, canon | stem → letter / anchor + shift / two letters (I430) | −3.94 (15, 5) / −4.67 (16, 5) / −3.40 (4, 16) | −4.02 (3, 19) / −4.80 (14, 15) / −3.47 (4, 13) | unread |
| by units, wheel items | stem → letter / anchor + shift / two letters | −4.47 (1, 16) / −4.96 (2, 4) / −3.73 (16, 7) | −4.44 (5, 16) / −4.96 (3, 8) / −3.92 (0, 9) | unread |
| by units, slots | stem → letter / anchor + shift / two letters | −4.64 (20, 12) / −4.76 (20, 18) / −3.85 (5, 4) | −4.69 (10, 20) / −4.89 (15, 0) / −3.82 (19, 9) | unread |
| by one letter (anchor + shift) | canon / slots / wheel items | −3.42 (19, 13) / −4.03 (0, 18) / −3.91 (5, 4) | −3.93 (4, 1) / −3.94 (13, 1) / −4.00 (16, 19) | unread |
| by two letters (stem, edit) | canon / slots / wheel items | −3.72 (4, 17) / −3.82 (4, 5) / −3.69 (20, 19) | −3.67 (16, 13) / −3.84 (7, 15) / −3.90 (16, 14) | unread (closest wheel items, hand 2: E above 19 of 20) |

A text written by units is not seen by the readers of one or two letters per word, and the other way round; no crossed cell stands above all 20 draws in C and in E.

## Manuscript

`verdict_run.txt`, `manuscript_run.txt`. Registration `f20728e1…` (`registration.json`) before the first reading of the manuscript, with the rule for the shape of the plant, the range and the prediction "no view reads". 100 views, 374 cells (view × length unit × 2 seeds), each with all nulls of the axis at 20 draws.

| | views | cells | C of the manuscript | E of the manuscript | C above all 20 draws (cells) | C and E above all 20 draws | median z (C) |
|---|---|---|---|---|---|---|---|
| K, text as is (12 and 6 pages, section with f66r) | 42 | 158 | −3.84 to −4.95 | 0.13 to 0.55 | `line` 23, `r2_order` 4 | `line` 0, `r2_order` 0 | +0.4 and −0.1 |
| K, cleaned text, every-other-word step | 34 | 122 | −3.94 to −5.01 | 0.15 to 0.53 | `line` 33, `r2_order` 2 | `line` 3, `r2_order` 0 | +1.0 and −0.2 |
| K, cleaned text, step from the word before | 5 | 18 | −3.98 to −4.66 | 0.29 to 0.53 | `line` 5, `r2_order` 0 | 0 | +0.6 and −0.1 |
| U (wheel items, digraphs, canon with a key per section) | 19 | 76 | −3.42 to −4.45 | 0.39 to 0.62 | `line` 21, `adjust` 6, `slots` 76, `sections` 1 of 24, `items` 0 of 52 | `line` 4, `adjust` 1, `slots` 67, `sections` 1, `items` 0 | `line` +1.1; `adjust` +0.4; `slots` +11.4; `items` −1.2 |

- **Read 0 of 100 views, 0 of 374 cells.** Closest: hand 2, every-other-word step, `tall`, bare stem = place, `l`-words cut, seed 2: C above 20 draws of `line` and 18 of `r2_order`, E above 20 and 19 (C −4.67; plants of the step with a searched place −3.1 to −3.5); under seed 1 and in hand 3 it does not meet the rule.
- **Cleaning did not help the reading.** Every-other-word step across lines, 12 pages, C above all 20 draws of `line` / `r2_order` (cells): text as is 5 / 2 of 20; `l` cut 10 / 0 of 24; without first lines 3 / 1 of 16; both 7 / 0 of 20; both without words with a bench (switch of the beat) 3 / 0 of 24; both with a bench as a reset 10 / 0 of 24. Median z in C against `line` +0.5 to +1.5, against `r2_order` −0.5 to +0.1 in all six forms; in E around zero. Cutting the `l`-words therefore adds against a shuffled line (just as in the description without a reader), against a shuffled row nothing.
- Plants of the same views: K with a searched place C −3.16 to −3.51, U on 12 pages −3.14 to −3.39; the manuscript lies below the plant of the same view by 0.17 to 1.09 bits per letter (U) and by −0.06 to 1.88 (K; plants with a bare stem as a break are a gappy Latin), among its nulls.

## Demonstration

`show_f66r_step_two_words_run.txt`: every-other-word step, `tall`, bare stem = place, cleaned text (`ljoint nofirst`), key searched on f57r and f88v, f66r read. Places of the row from 1.

```
f66r.54 (held-out page)
   qokeeody     place 7     -> a
   qokeody      place 7     -> f
   qokeody      place 7     -> a
   qokar        place 7     -> a
   sheky        place 7     -> a
   qokeeody     place 7     -> a
   okedy        place 7     -> a
   kodary       place 7     -> a

f57r.3 to f57r.5 (training page; f57r.6 is the first line of the second paragraph and the axis `nofirst` takes it as a setting, so it is not in the section)
   f57r.3  qokeeody cheooky qokeody sheey okeody cheody cheeody cheekeody   places 7 7 7 - 7 16 16 7    t l a m a b u c
   f57r.4  dchos cheocthy cheody qoteeody octhody okeeody chteody cheody s  places 3 16 16 11 1 7 11 16 12   i u s p o s m u n
   f57r.5  qokcho daiin cheeodam                                            places 7 3 16               c c u

what the solver writes from the held-out page (first ~130 letters)
   manuscript   ??uiiiiiiiueosituulatraaesssliciiiiiiiiiiiiusneeesssiiseeciraecccleneieisoosrettiieeicarouinimiutmeseeteimulcastcioemeeesuntscdantniieis
   plant        ??eadrstiunusmiiauitasastteaarodolisudeisaruinimniususrimetiiueeelraremuticcl?e?atotucelcrtieeaiacidedeuolanupercerriemutiperuiealilctua
   r2_order     ??siiiiiiiaceuiraautortlauelliuiiiiiiiiiiiinesaemulliiemasisemusluammeeiuutelerriimmistsenisiciacellemreiuscorursiemueaepsselutotesiieiu
```

Units, `show_f66r_units_greedy_run.txt` (greedy decomposition into pieces of items of rings 1, 3, 4; the view is undecided on this section, the plant does not return from 218 words):

```
f66r.54
   qokeeody     q o k | e e o d y            -> ns
   qokeody      q o k | e o d y              -> no
   qokeody      q o k | e o d y              -> no
   qokar        q o k | ar                   -> ni
   sheky        sh e k y                     -> ?
   qokeeody     q o k | e e o d y            -> ns
   okedy        o k e | d y                  -> lo
   kodary       k | o d | ar | y             -> tsie
```

Hand 2, 12 pages, held-out pages, as the solver writes them, next to the plant of the same view and the first draw of the null (`show_hand2_units_greedy_run.txt`, `show_hand2_step_two_words_run.txt`):

```
U greedy, one key
  manuscript  fuendicuindintoredmneantaustcemereadirentisentiuarsstiteaacereisrrstonhouuisaicnocereaosnotodrondomecprdiuposdireurdireadirocicuistinsaaalrusmolicereaitsetocere
  plant       utaristotilesauicennaptolomeusetomnesaliiueraciterpilosopantessettameniiueriiudica?oresdicunturmatematiciamatesimediaproductacueetiamperaspiracionemscribiturecm
  items       rstiarstemantearstemartetisudorumarugislemalialitiustetiocedioceiao?nceliusemaliti?t?stemantettexamalotemalitiuscctestestantemantearimantsteleantectetibetstetiu

K every other word, tall, bare stem = place, `l`-words cut
  manuscript  ??uieaesiuerieaseisiuepseiteeencnluteanpelmtrieeiiripaieuscieualiituiniseaetneisusdiioutniuirastpatstemtniisradeisteuaiiettauurnmrscaonmaesiuitaitieisiautiieita
  plant       ??rabicotranstuleruntsicutistetranslatoretpluresaliidefeceruntproptercuodalicuadeoclibrouolocuibusdamesposicionibusillustraremanciauerogreceestdiuinaciolatinecu
  r2_order    ??ciomaaimtoitualieianneiesntraeetnstuacioumsitiitaeauilramttauliismidietuamlnieceuiiuusliceouesmusssursleiiauoiiissuueiissuceolraasiurtetairisuesttieiuusiiiesu
```

In the plants Latin is visible (`…aristotiles auicenna ptolomeus et omnes alii ueraciter…`, `…arabico transtulerunt sicut iste translator et plures alii defecerunt…`). From the manuscript the solver composes Latin syllables from repeated pieces for the units (`…cere…dire…direadiro…cere`), and the null with dealt signs of items gives the same (`…stemante…stemarte…malitiu…`).

## Where it breaks

- **The step is zero on long runs.** On `f66r.54` all eight words stand on `k`; the every-other-word step is zero seven times and the key writes one letter over and over. A run `iiiiiii` of 7 and then of 12 letters crawls out of the held-out page, and with the row in random order the same (a run of zero is zero in any order of the row). A language does not have runs of one letter that long; the plant writer avoids them only by taking words that the manuscript uses rarely (the most frequent anchor 12 % instead of 35 %).
- **Against a row in random order the manuscript does not stand** (6 of 298 cells in C, none in C and E), although above a shuffled line it stands in a fifth of the cells. What the reader sees is the order of words by classes (second section), and that does not depend on the places of the row.
- **Units: always above `slots`, never above `items`.** Which units stand together in one word, the text carries strongly (z +11); but the decomposition by the true items of the wheel is not read better than by items with dealt signs (median z −1.2; key per page −3.2) and against `adjust` (words dealt among occurrences of the same stem) the manuscript does not stand. It is a rigid structure of the word, not of letters: the same picture as for I398 and I430.
- **Vocabulary** (first section): to write Latin by units means to write words that the section does not have. The reader on the manuscript searches for exactly the key under which it would work, and does not find it.
- **A shift per section cannot be searched** (the found key is 0.3 to 1.0 bits per letter below the planted one even with two starts); the only view where the plant passed (greedy decomposition, shift per page) does not read on the manuscript and does not stand above the null `sections` (key per section overall: 1 of 24 cells).

> ?? A hypothesis from the break (builder, not measured): on `f66r.54` eight words on the same anchor differ only in the edit (`qokeeody qokeody qokeody qokar …`). The step of the anchor carries nothing there; if the line carries text, it is in how the edit changes against the word before INSIDE a run of the same anchor, and a change of the anchor is the boundary of a unit of the message, not a letter. A test with the same components: an additive key over the rows [edit of word i, sixteen times the edit of word i − 1] only inside runs of the same anchor, the run as a chain, the null `adjust` inside a run. A15 and I412 speak against a step in the count of `e` across all neighbors; inside runs of the same anchor it was not measured.

## Agreement of the pool with the local run

A trial part under its own name, the same packed script locally and on the machine: plant `fewest`, hand 2, 6 pages (2,345 words), the text and all 20 draws of `line` agree to the digit (C −3.30, E 0.71, read back 0.94); machine 327 s against 240 s locally.

## Decisions that are not mine

- Whether to run the step with the shift from the edit on the manuscript (3 views with a read plant, ~26 core-hours; the registration would be new).
- Whether to build a two-beat scheme with its own key for even and odd words and pairs of words as a symbol on the cleaned text (the axis `clean` is done).
- Whether the plant of family U should henceforth be written with a key searched so that the words of the section write as much language as possible (the only path to a plant with the vocabulary of the manuscript), or whether the finding about the vocabulary closes the family "unit = letter".
- Whether to follow the hypothesis from the break (step in the edit inside a run of the same anchor).
- The sentence in the README of result I430 "without the gate C + E" about `per_page_unit_decoder.py` is not exact (section above); the correction belongs to the write-up.

**Files:** `registration.json` (registration before the manuscript with fingerprints), `plant.jsonl` and `manuscript.jsonl` (a row per text and per null of a cell), `plant_own_words.jsonl` (plants written only with the words of the section, until 8 Dec 18:40; not in the verdict), `word_stock_run.txt`, `anchors_run.txt`, `shapes_run.txt`, `gate_run.txt`, `plant_summary_run.txt`, `profiles_run.txt`, `manuscript_run.txt`, `verdict_run.txt`, `show_*_run.txt`. Cost in the stored rows: plants 167.0, plants of the old writer 19.1, manuscript 79.8, together 266 core-hours (x86_64 and aarch64); plus parts computed twice because of cut-off outputs (estimate up to 10) and just under two core-hours locally. Nothing was removed from the printouts (no interpreter warning or local path is in them).
