# 2026-12-04 stem_edit_capacity

```toml
name = "stem_edit_capacity"
date = 2026-12-04
what = "Capacity of the edit in the hypothesis \"carrier stem and edit\": how many bits of choice remain in the edit of a word (prefix, runs of `e`, ending) for words with the same stem when what determines the edit from the context is subtracted, and is it more or less than for the ending of a word in a natural language measured by the same code?"
question = "How many bits per word remain about the edit on held-out pages after the stem, position in the line, first line of a paragraph and earlier lines of the page (context), and how many then still after the seam and the edit of the previous word (previous ciphertext)?"
measure = "Word = (stem N4, prefix, runs of `e`, ending) by `stem_common` (the first reading of the word). Bits per word that remain about a component: cross-validated loss of a multinomial logistic model (L2, one thread) on HELD-OUT PAGES, pages dealt in turn into five folds; not plug-in entropy. Six groups of conditions in a fixed order (stem → position → first line → page | seam → previous edit) and each separately above the stem; the whole edit by the chain rule (prefix, `e` given the prefix, ending given both). Value = share of the remainder after the context to the remainder after the stem alone (upper bound)."
null = "None drawn; the reference is a natural language by the same code: Latin (stem = word without the longest suffix from a list, edit = suffix) laid on the lines of hand 2 of language B, variance over folds and texts. On the side Italian and a neutral cut (last two letters)."
control = "`box.control`, registration before measuring the manuscript (rule sha256 53d33b9b…, every part of the run prints the same). Planted texts on the words and shape of hand 2 (the same stems, the same counts, only the edit changes): PASSED. An edit given by position returns 0.06 of the upper bound (truth 0); a message of 2.70 bits per word returns 2.80 (+0.03 of the upper bound); half context, half message 1.93 returns 2.24 (+0.12); an edit given by the previous ciphertext leaves after the context 0.85 of the upper bound and after everything 0.09 (truth 0)."
script = "workbench/b0/2026-12-04_uprava/edit_common.py (word, conditions, estimate, planted texts, cut of a language), edit_capacity.py (registration, parts of the run, tables, gate, babble), edit_show.py (example on words), test_edit_common.py; stem and edit by import from workbench/b0/2026-12-04_kmen/stem_common.py"
commit = "see git log"
verdict = "The edit is not the spelling of the context: after the context it keeps 96.6 % (hand 2) and 96.5 % (hand 3) of the bits, after the previous ciphertext 94.8 % and 94.2 %. The gate against language came out differently by hand (hand 2 \"more spelling than language\", z −3.45; hand 3 \"like language\", z −1.96), so by the registration undecided; Latin and Italian both have a share of exactly 1.000, so the gate measures only that the context takes 3.5 % in the manuscript. The check passed."
result = "B hand 2: upper bound 1.911 bits per word, after the context 1.846, after the previous ciphertext 1.812; hand 3: 2.001 / 1.931 / 1.886; B both hands 1.943 / 1.848 / 1.787; A hand 1 1.363 / 1.309 / 1.290. That is 0.41 to 0.43 of a letter of a 23-sign alphabet per word (A 0.29). Words with the stem of a wheel item (B both hands, 5,937 words) 2.321 / 2.218 / 2.102, the others 1.801 / 1.710 / 1.669. By component (B both hands, stem → context → all): prefix 0.706 → 0.639 → 0.591, runs of `e` 0.707 → 0.687 → 0.687, ending 0.542 → 0.528 → 0.522; the three components after the stem share at most 0.02 bit. Babble: 611 pairs in B (hands 2 and 3), the second word carries 3.13 bits after the stem and 2.89 after everything."
facts = ["I412"]
files = ["plants_first_run.txt", "plants_run.txt", "language_latin_suffix_run.txt", "language_latin_cut_run.txt", "language_italian_suffix_failed_run.txt", "language_italian_suffix_run.txt", "language_italian_cut_run.txt", "manuscript_run.txt", "beside_run.txt", "show_run.txt", "rows_plants.json", "rows_language_latin_suffix.json", "rows_language_latin_cut.json", "rows_language_italian_suffix.json", "rows_language_italian_cut.json", "rows_manuscript.json", "rows_beside.json"]
data_in_git = true
filled = "builder (worktree uprava_1204), 4 Dec 2026"
```

**The hypothesis "carrier stem and edit".** The wheel gives the base of the word (the stem), the message sits in how the stem is edited: prefix nothing / `o` / `qo` / `y`, length of the runs of `e`, ending. I411 showed that stems do not go along the ring; it did not judge the edit. This test measures the capacity of the edit: if the context determined it, it would be orthography and the message would not sit in it.

**Result.** The context does not determine the edit. After the stem 1.9 to 2.0 bits per word remain about the edit (B), and the position in the line, the first line of a paragraph and the earlier lines of the page take 3.5 % of that; the seam and the edit of the previous word another 2 %. The remainder, 1.8 to 1.9 bits per word, is 0.4 of a letter of a 23-sign alphabet: one letter per two and a half words. Only the prefix reacts to the context; for the length of a run of `e` and for the ending nothing measured improves on the stem. The three components are almost independent after the stem (they share at most 0.02 bit): three channels, not one.

> !! "Free with respect to the context" is not the same as "carries a message". A random choice of the scribe gives the same number (limit of I382). The test says only that the edit is not excluded as a place of entry, and how much would fit into it.

## What a word and what a condition is (written before measuring)

- **Word** = (stem N4, prefix, `e`, ending) from `stem_common.stem` and `stem_common.adjustment`, on the first reading of a word from `box.sources`. Prefix: `-`, `o`, `qo`, `y` (what N1 cuts off). `e`: the lengths of all runs of `e` after the prefix in order (`-`, `1`, `2`, `1,2` …). Ending: the ending that N4 merges, without its `e` (`-`, `y`, `dy`, `aiin`, `ain`). An `e` before the final `y` is counted into `e`, so the components do not overlap. `qokeedy` = stem `k y`, `qo` / `2` / `dy`.
- **Context** (the verdict stands on it): stem (and its shape: first and last unit, has `e`, length), position in the line (first / last / inside / sole word, third of the line), first line of a paragraph, page.
- **The page is adaptive:** the model sees only the EARLIER LINES of the same page. For each component the share of each of the six most frequent values among (a) all words of the earlier lines of the page, (b) of the earlier lines of the paragraph, (c) words of the earlier lines of the page with the same first unit of the stem, (d) with the same stem; and a mark when there is none. How to treat those shares the model learns on other pages; on a held-out page it sees only its own earlier lines. Nothing from the line of the word itself.
- **Previous ciphertext** (for a cipher with a state from the written sign this is state, not context; it does not go into the verdict, it stands on the side): the seam (last unit of the word before, first unit of the word after in the line) and the edit of the previous word of the line (with a mark when it has the same stem) and of the nearest earlier word of the line with the same first unit of the stem.
- **Estimate.** A value of a condition that the text has fewer than five times is discarded. The strength of L2 is chosen out of four on one fold. A condition cannot worsen the estimate: for each set the model is taken that predicts best on the validation fold, from that set and the sets before it in order; a group without information thus leaves the bits where they were.
- **Sets of stems:** words with the stem of an item of rings 1, 3, 4 (67 stems including one-sign marks) and all words. The model learns on all words, the rest is read on a subset.

## Verdict in advance

For the units B hand 2 and B hand 3: z = (share of the unit − mean share of the Latin texts) / √(sd of the unit over five folds² + sd over all folds of all Latin texts²). "More orthography than language" at z ≤ −2, "carries more than an ending" at z ≥ 2, otherwise "like language"; the word only with a passed check. The expectation written in the registration: the manuscript a little under Latin (share 0.85 to 0.95 against 0.95 to 1.0), the prefix almost free, the ending the least free. It came out: manuscript 0.965, Latin 1.000; the least free is the prefix, the ending and `e` are entirely free.

## Check (`plants_run.txt`)

Planted texts have the words and shape of hand 2 (10,843 words): each word keeps its stem and gets one of the edits that its stem takes (grid of 4 prefixes × run of 1 or 2 `e` × 6 endings on `y` or 2 on `aiin`, only where both the stem and the components come back). The planted entropy is computed exactly from the possibilities of each word. Two texts of each.

| planted | planted, bits per word | returned after the stem | after the context | after everything | error after the context (in the upper bound) |
|---|---|---|---|---|---|
| edit given by position and first line | 0 | 1.64 and 1.66 | 0.10 and 0.09 | 0.11 and 0.09 | +0.06 |
| edit given by the ending of the word before and position | 0 (after everything) | 1.72 and 1.66 | 1.45 and 1.41 | 0.15 and 0.17 | after everything +0.08 and +0.10 |
| message (uniformly from the possibilities) | 2.703 | 2.80 and 2.79 | 2.80 and 2.79 | 2.80 and 2.79 | +0.04 and +0.03 |
| half position, half message | 1.926 | 2.51 | 2.23 and 2.24 | 2.23 and 2.24 | +0.12 |
| preference of the page, held at 0.7 (only shown) | 1.340 with the preference known | 2.98 and 2.92 | 1.97 and 1.93 | 1.98 and 1.93 | +0.21 and +0.20 |

- The threshold of the check is 0.15 of the upper bound: passed (worst +0.123).
- **The estimate reads higher** by 0.03 to 0.12 of the upper bound. The numbers from the manuscript are an upper estimate of the remainder.
- The cascade separates both kinds of conditions: an edit given by the previous ciphertext remains after the context (0.85) and vanishes only after the seam.
- The setting of the page the model guesses from earlier lines only in part: from 2.95 bits it comes down to 1.95, the truth with the preference known is 1.34. The influence of the page in the manuscript may be underestimated by that much.
- The first registration (9b87047d…, `plants_first_run.txt`) measured only planted texts; the tool was then changed twice (discarding rare values, a condition must not worsen) and the check was measured again. The manuscript was measured once, by registration 53d33b9b….

## Manuscript (`manuscript_run.txt`, `beside_run.txt`)

**Whole edit, bits per word** (in brackets share of the upper bound; sd over folds):

| unit | words | without conditions | after the stem (upper bound) | after the context | after the previous ciphertext | letters of 23 per word |
|---|---|---|---|---|---|---|
| B hand 2 | 10,843 | 4.81 | 1.911 | 1.846 (0.966; sd 0.010) | 1.812 (0.948) | 0.41 / 0.40 |
| B hand 3 | 10,967 | 5.04 | 2.001 | 1.931 (0.965; sd 0.018) | 1.886 (0.942) | 0.43 / 0.42 |
| B hands 2 and 3 | 21,810 | 4.94 | 1.943 | 1.848 (0.951; sd 0.007) | 1.787 (0.920) | 0.41 / 0.40 |
| A hand 1 | 10,573 | 3.89 | 1.363 | 1.309 (0.961; sd 0.007) | 1.290 (0.947) | 0.29 / 0.29 |

"Without conditions" is the sum of the three components (the chain was not measured there).

**Stems from the wheel against the others** (whole edit: after the stem / after the context / after everything):

| unit | words with the stem of an item | other words | stem at least 10× in the unit |
|---|---|---|---|
| B hand 2 | 3,111 words: 2.310 / 2.211 / 2.142 | 7,732: 1.750 / 1.699 / 1.680 | 8,299: 1.973 / 1.904 / 1.862 |
| B hand 3 | 2,826: 2.299 / 2.266 / 2.175 | 8,141: 1.898 / 1.815 / 1.785 | 7,714: 2.083 / 2.025 / 1.955 |
| B hands 2 and 3 | 5,937: 2.321 / 2.218 / 2.102 | 15,873: 1.801 / 1.710 / 1.669 | |
| A hand 1 | 1,990: 1.290 / 1.250 / 1.218 | 8,583: 1.379 / 1.322 / 1.307 | |

Words with the stem of a wheel item have in B half a bit more choice in the edit than the others (in A not) and the context takes the same share from it (0.96 against 0.95 to 0.97). Otherwise they do not behave differently.

**Cascade by component, in a fixed order** (bits per word that remain):

| conditions | B hand 2: prefix / `e` / ending | B hand 3 | B hands 2 and 3 | A hand 1 |
|---|---|---|---|---|
| nothing | 1.329 / 1.476 / 2.006 | 1.363 / 1.628 / 2.044 | 1.350 / 1.558 / 2.030 | 1.081 / 1.139 / 1.667 |
| stem | 0.683 / 0.691 / 0.554 | 0.731 / 0.731 / 0.535 | 0.706 / 0.707 / 0.542 | 0.646 / 0.502 / 0.208 |
| + position | 0.658 / 0.693 / 0.554 | 0.688 / 0.728 / 0.535 | 0.668 / 0.705 / 0.542 | 0.623 / 0.502 / 0.208 |
| + first line | 0.655 / 0.693 / 0.554 | 0.684 / 0.728 / 0.535 | 0.663 / 0.705 / 0.542 | 0.610 / 0.502 / 0.208 |
| + page (end of the context) | 0.623 / 0.693 / 0.554 | 0.678 / 0.722 / 0.535 | 0.639 / 0.687 / 0.528 | 0.610 / 0.487 / 0.208 |
| + seam | 0.595 / 0.693 / 0.554 | 0.630 / 0.722 / 0.535 | 0.597 / 0.687 / 0.528 | 0.592 / 0.487 / 0.208 |
| + previous edit | 0.589 / 0.693 / 0.554 | 0.630 / 0.722 / 0.535 | 0.591 / 0.687 / 0.522 | 0.592 / 0.487 / 0.208 |

**Each condition alone above the stem** (how many bits it takes from the sum of the three components):

| condition | B hand 2 | B hand 3 | B hands 2 and 3 | A hand 1 |
|---|---|---|---|---|
| position | 0.022 | 0.047 | 0.040 | 0.023 |
| first line | 0.029 | 0.049 | 0.046 | 0.040 |
| page | 0.048 | 0.034 | 0.070 | 0.021 |
| seam | 0.070 | 0.095 | 0.094 | 0.039 |
| previous edit | 0.060 | 0.074 | 0.083 | 0.026 |

- **The prefix** is the only component that the context reaches: of 0.71 bit (B both hands) the context takes 0.07 and the seam with the previous edit another 0.05. It agrees with I388 (before a gallows 0.988 of 1.128 bits remain).
- **Runs of `e`** and **ending**: after the stem almost nothing improves them (B both hands `e` 0.707 → 0.687 after the page, ending 0.542 → 0.522). For hand 2 the model with position, seam or previous edit does not predict `e` better than the stem alone. It agrees with I382 (the context takes 4 to 16 % from the length of a run); the influence of the page on `e` from I219 is visible here only for both hands together (0.018 bit) and the planted text says that the adaptive page underestimates it.
- **Three channels, not one.** What the components share after conditioning (sum of the three separately minus the chain): after the stem 0.016 (hand 2), −0.003 (hand 3), 0.012 (both), −0.005 (A); after the context 0.024 / 0.005 / 0.006 / −0.003. By pairs (B both hands, after the context): prefix with `e` 0.000, ending with prefix and `e` 0.005. The links from A14 and G10 (the back piece with the count of `e` 0.49 bit) are thus carried by the stem; within the same stem the components are independent.

## Comparison with a natural language (`language_*_run.txt`)

A text laid on the lines, paragraphs and pages of hand 2 (the first 10,843 words of the text); edit = ending.

| language, cut | texts | ending without conditions | after the stem | after the context | after everything | share |
|---|---|---|---|---|---|---|
| Latin, suffix from a list (reference) | 4 | 4.18 to 4.67 | 1.96 to 2.99 (median 2.54) | the same | the same | 1.000 |
| Latin, last two letters | 4 | 5.47 to 5.67 | 2.07 to 2.96 (median 2.73) | the same | the same | 1.000 |
| Italian, suffix from a list | 2 | 2.77 and 2.82 | 1.18 and 1.20 | the same | the same | 1.000 |
| Italian, last two letters | 2 | 4.81 and 4.88 | 1.69 and 1.80 | the same | the same | 1.000 |
| planted message in the edit (a cipher where the message sits in the edit) | 2 | | 2.80 | 2.80 | 2.80 | 1.000 |
| planted edit from the context | 2 | | 1.65 | 0.10 | 0.10 | 0.060 |
| **manuscript, B hand 2 / hand 3** | | 4.81 / 5.04 | 1.911 / 2.001 | 1.846 / 1.931 | 1.812 / 1.886 | 0.966 / 0.965 |

- In a language on foreign lines nothing improves the ending above the stem, not even the ending of the previous word: separately above the stem the previous edit takes at most 0.04 bit and the earlier lines of the page at most 0.02 (Italian, `latin_platearius_practica`, `latin_legenda_aurea`; for the other texts nothing) and in the order of the cascade it is lost in the noise of the estimate. The Latin agreement is, on 10,843 words and 44 classes of ending, below the resolution of the estimate.
- The manuscript lies near the "message" and near language, far from "orthography of the context": 0.965 against 1.000, 1.000 and 0.060. In bits after the stem the edit has the same as a Latin ending (1.9 to 2.0 against 2.0 to 3.0).
- **Gate:** hand 2 z −3.45 ("more orthography than language"), hand 3 z −1.96 ("like language"); on the side B both hands −7.15 and A −5.44. Against Latin with the cut and against Italian the same. The reference has zero variance and share 1.000, so z is just (0.965 − 1) / sd of folds: the gate decides whether the context in the manuscript takes anything beyond the variance of folds. It does, 3.5 %; for hand 3 it is on the edge.

## Babble (`manuscript_run.txt`, `beside_run.txt`, `show_run.txt`)

Two consecutive words of a line with the same stem N4.

| | B hand 2 | B hand 3 | B hands 2 and 3 | A hand 1 |
|---|---|---|---|---|
| pairs | 324 | 287 | 611 | 166 |
| the same word | 99 (0.306) | 81 (0.282) | 180 (0.295) | 92 (0.554) |
| differs only in the prefix | 66 (0.204) | 59 (0.206) | 125 (0.205) | 32 (0.193) |
| only runs of `e` | 39 (0.120) | 29 (0.101) | 68 (0.111) | 14 (0.084) |
| only the ending | 28 (0.086) | 30 (0.105) | 58 (0.095) | 16 (0.096) |
| several components | 92 (0.284) | 88 (0.307) | 180 (0.295) | 12 (0.072) |
| second word, whole edit: after the stem / after everything | 3.048 / 2.870 | 3.094 / 3.070 | 3.131 / 2.894 | 1.648 / 1.573 |
| prefix: stem / stem and edit of the first word | 1.209 / 1.110 | 1.085 / 1.041 | 1.157 / 1.075 | 0.813 / 0.772 |
| `e`: stem / stem and edit of the first word | 1.109 / 1.109 | 1.118 / 1.118 | 1.168 / 1.088 | 0.519 / 0.531 |
| ending: stem / stem and edit of the first word | 0.860 / 0.895 | 0.895 / 0.895 | 0.880 / 0.857 | 0.269 / 0.269 |

- The second word of babble carries 3 bits in the edit after the stem, a bit more than the average word (the stems with the most edits babble, `k y` and `t y`), and the first word takes 0.1 to 0.2 bit of that. The difference between the two words thus has, conditioned on the first word, 2.9 bits (0.64 of a letter of 23).
- The whole of B (640 pairs, `show_run.txt`): both words have the same whole edit in 0.297 of pairs; if the second took its edit independently from the distribution of its stem, it would be 0.214. By component: prefix 0.573 against 0.525, `e` 0.681 against 0.559, ending 0.692 against 0.578. The second word resembles the first only a little more than a random word of the same stem.
- The most frequent pairs of B (hands 2 and 3): `qokeedy qokeedy` 18, `qokedy qokeedy` 15, `qokedy qokedy` 14, `qokeey qokeey` 12, `qokeedy qokedy` 11, `chedy chedy` 9, `qokeey qokedy` 9, `qokeedy qokeey` 9. In A it is half repetition (`chol chol` 23).

## Example on words (`show_run.txt`; the whole of B, all hands, 23,179 words; description without registration)

**Five most frequent stems of wheel items in B** (without one-sign marks; edit = prefix / `e` / ending):

| stem (items) | words | different edits | edits with counts |
|---|---|---|---|
| `k y` (1:`okeey`, 1:`okey`) | 1,779 | 32 | `qokeedy` qo/2/dy 307, `qokedy` qo/1/dy 275, `qokeey` qo/2/y 262, `okeey` o/2/y 123, `qoky` qo/-/y 112, `okedy` o/1/dy 109, `okeedy` o/2/dy 103, `qokey` qo/1/y 89, `keedy` -/2/dy 62, `oky` o/-/y 49, `kedy` -/1/dy 47, `okey` o/1/y 33, `ykeey` y/2/y 30, `ykeedy` y/2/dy 29, another 18 edits 149 words |
| `t y` (1:`otey`, 1:`oty`, 1:`yty`, 3:`otey`) | 879 | 28 | `otedy` o/1/dy 140, `oteey` o/2/y 94, `oteedy` o/2/dy 89, `qotedy` qo/1/dy 87, `qoteedy` qo/2/dy 76, `oty` o/-/y 60, `qoty` qo/-/y 57, `tedy` -/1/dy 40, `otey` o/1/y 36, `qoteey` qo/2/y 32, `yteedy` y/2/dy 27, `ytedy` y/1/dy 23, `yteey` y/2/y 21, `qotey` qo/1/y 20, another 14 edits 77 words |
| `d ain` (3:`daiin`) | 418 | 2 | `daiin` 307, `dain` 111 |
| `k ar` (1:`qokar`) | 326 | 4 | `qokar` 141, `okar` 109, `kar` 50, `ykar` 26 |
| `k al` (1:`okal`) | 294 | 4 | `qokal` 170, `okal` 96, `kal` 22, `ykal` 6 |

The sixth is `p ch y` (`ofchey`, 276 words in hands 2 and 3).

**The stem `otey` on f66r, all seven words** (his reading; the page was held out at the time of the prediction). For each component the most probable value by the model, its probability and the probability of the written value; bits = surprise of the whole edit.

| line, place | before [word] after | written | model from the context | with the previous ciphertext |
|---|---|---|---|---|
| f66r.50, 2nd of 9, first line of a paragraph | `pdaiin` [`oteedy`] `opchedy` | o/2/dy | `o` 0.46, `2` 0.45, `dy` 0.72; hit all; 3.22 bits | `o` 0.65; 2.46 bits |
| f66r.53, 2nd of 10 | `shdy` [`qotedy`] `chdy` | qo/1/dy | `o` 0.67 (written `qo` 0.14), `2` 0.61 (written `1` 0.34), `dy` 0.68; 4.93 bits | `qo` 0.18; 4.30 bits |
| f66r.53, 9th of 10 | `dar` [`qotey`] `kolar` | qo/1/y | `o` 0.77 (`qo` 0.09), `2` 0.56 (`1` 0.38), `dy` 0.64 (`y` 0.36); 7.05 bits | `o` 0.91 (`qo` 0.02); 8.20 bits |
| f66r.60, 6th of 9 | `qopchy` [`qoty`] `chedaiir` | qo/-/y | `o` 0.53 (`qo` 0.34), `1` 0.46 (no `e` 0.11), `dy` 0.61 (`y` 0.39); 4.96 bits | 5.08 bits |
| f66r.72, 2nd of 10 | `sshedy` [`oteedy`] `ykeeody` | o/2/dy | `qo` 0.39 (`o` 0.38), `1` 0.45 (`2` 0.35), `dy` 0.58; 3.91 bits | `qo` 0.51 (`o` 0.26); 4.11 bits |
| f66r.75, 8th of 11 | `alkey` [`otey`] `ltsholy` | o/1/y | `o` 0.50, `1` 0.46, `dy` 0.62 (`y` 0.38); 3.57 bits | `o` 0.54; 2.82 bits |
| f66r.79, 2nd of 8 | `sheol` [`oteey`] `ldaiin` | o/2/y | `o` 0.41, `1` 0.43 (`2` 0.42), `dy` 0.59 (`y` 0.41); 3.69 bits | 3.20 bits |

The model from the context hits the whole edit for one word of seven (f66r.50). The average surprise is 4.5 bits per word: `otey` on f66r is written less predictably than the average word of B (1.9).

**Three pairs where the same stem in the same context has a different edit** (the same page, the same position in the line, the same unit before and after; in B there are 959 such pairs for the stems from the wheel; three with the least expected edit are chosen, one per stem):

1. Stem `k y`, f114r, inside a line, before it `-aiin`, after it `o`:
   - f114r.37 `odar or aiin otshedy okaiin` [`yky`] `ols ol kaiin chees air qotaiin chedaiiin`: y/-/y (model: `o` 0.62, `2`, `dy`)
   - f114r.41 `oshey daiin sheody qoty cheey taiin qokaiin` [`qokeeedy`] `oqotaiiin o qoeeosain`: qo/3/dy
2. Stem `t y`, f48v.4, both words in the same line, before both `-y`, after both `o`:
   - `dchedy tchddy otsh okeey` [`ty`] `otar alchdy` [`yteedy`] `oteed y kedy m`: -/-/y and y/2/dy
3. Stem `k al`, f78v, the fifth word of ten, before it `-y`, after it `o`:
   - f78v.11 `qol chedy qol okeey` [`ykal`] `ol chdy qokain chcthy daiin`: `y`
   - f78v.22 `okol shey ol shedy` [`okal`] `okchey okeol ol chedy qol`: `o` (the model expects `qo` for both, 0.64 and 0.78)

## Limits

- **Free is not carrying.** The remainder of 1.8 bits per word is the upper bound of what the edit could carry; a random choice of the scribe or a state of the wheel that the measured conditions do not see gives the same.
- The estimate reads higher by 0.03 to 0.12 of the upper bound (check); the true remainder is rather 1.6 to 1.8 bits than 1.85.
- The check reaches the rules that the model can write: functions of position, first line, ending of the word before, each also together with the stem and its shape. An orthography depending on three things at once or on a word two places back would remain in the remainder.
- The setting of the page the model sees only through earlier lines and a planted setting it guesses roughly by half. The position of the page in the quire was not measured.
- The language is laid on foreign lines: position, first line and page carry nothing in it by construction, so the reference is "the context takes nothing" and the gate against it is strict only in one direction. A text with lines of its own (verse) would be a better reference; `box.sources.corpora` does not give lines.
- The gate came out differently by hands (edge −2: hand 2 −3.45, hand 3 −1.96); the word of the gate is therefore "nerozhodnuto", the numbers of both hands are the same (0.966 and 0.965), the variance of folds differs.
- Italian has two texts instead of four: the fourth selected text is shorter than the shape of hand 2 and the run on it fell (`language_italian_suffix_failed_run.txt` has three finished texts without a table); the second run with `--texts 2` selected another two.
- The edit here is only what N4 merges. `f` against `p`, the class of the ending (`otey` against `otedaiin`) and a sign inserted inside belong to the stem, not to the edit. The rule of splitting suffixes of Latin and Italian is the builder's list.
- Except for the pages he read himself (in B f66r and f85r1), the text is ZL. f66r (hand 5) is not among the units of the verdict, only in the example; it has 7 words with the stem `otey`, which is not enough for a number.
- For babble the estimate has few pairs (287 to 611); "the first word takes almost nothing" holds within ±0.1 bit.
- The Latin run with the cut took 22 minutes (two more than agreed); the other parts 2 to 8 minutes.

## Where it breaks and a hypothesis

After the stem only the prefix looks at the context; the length of a run of `e` and the ending are free with respect to everything measured and independent of each other. And the capacity is small: 0.4 of a letter per word.

> ?? Builder's hypothesis (not measured): the edit by itself does not carry a message word by word, for a letter it would need two and a half words. Either the stem and the edit together carry the letter (a word has 7.8 to 8.5 bits, A13), or the unit of the message is a run of words of the same stem: babble is the place where the stem stands and only the edit changes, and there the second word has 2.9 bits. Test: in runs of two or more words of the same stem take the sequence of edits as a text (`e` and ending as two independent digits, the prefix separately, because it is determined by the seam) and run `box.battery` on it; and ask whether the order of edits in a run has a direction (`qokedy qokeedy` 15 against `qokeedy qokedy` 11 so far has none).

## How to run it

From `data/`; `edit_common.py` takes the stem from `stem_common.py` and that takes nulls from `order_common.py`, so three workbench folders must be in `PYTHONPATH`:

```
cd data
export PYTHONPATH=../scripts:../workbench/b0/2026-11-25_poradi:../workbench/b0/2026-12-04_kmen:../workbench/b0/2026-12-04_uprava OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
timeout -s KILL 300 ~/voynich_venv/bin/python3 -m pytest ../workbench/b0/2026-12-04_uprava/test_edit_common.py -q
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_uprava/edit_capacity.py --part plants > results/2026-12-04_stem_edit_capacity/plants_run.txt
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_uprava/edit_capacity.py --part language --language latin --split suffix > results/2026-12-04_stem_edit_capacity/language_latin_suffix_run.txt
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_uprava/edit_capacity.py --part language --language latin --split cut > results/2026-12-04_stem_edit_capacity/language_latin_cut_run.txt
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_uprava/edit_capacity.py --part language --language italian --split suffix --texts 2 > results/2026-12-04_stem_edit_capacity/language_italian_suffix_run.txt
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_uprava/edit_capacity.py --part language --language italian --split cut --texts 2 > results/2026-12-04_stem_edit_capacity/language_italian_cut_run.txt
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_uprava/edit_capacity.py --part manuscript > results/2026-12-04_stem_edit_capacity/manuscript_run.txt
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_uprava/edit_capacity.py --part beside > results/2026-12-04_stem_edit_capacity/beside_run.txt
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_uprava/edit_show.py > results/2026-12-04_stem_edit_capacity/show_run.txt
```

The parts go in this order: each loads the rows of the earlier parts from `rows_*.json` and rejects them if they have another registration. On one core: planted texts 6.5 minutes, Latin with suffixes 8, Latin with the cut 22, Italian 2 and 6.5, manuscript 2.5, on the side 4, example 2.
