# 2026-12-09 prefix_as_transition

```toml
name = "prefix_as_transition"
date = 2026-12-09
what = "Description of the seam with nulls: is the prefix of a word (`qo`, `o`, `l`, `y`, `q` alone) and the first unit of the family `a` a part of word i, or a record of the transition from word i − 1? Decomposition of the information of the seam into prefix and core, the same at the end of the word (tail and body), what determines the prefix, the classes of I427 and the alternation of I429 on cores, vocabulary of cores and transitions, a word-by-word demonstration"
question = "How much of the seam of the book lies on the prefix and how much is left on the core when the prefix is cut off? Is the prefix a function of the end of the preceding word?"
measure = "plug-in mutual information in bits over neighbors within lines, always above the mean of the null `lines`: E = last unit of word i − 1, P = prefix of word i (whole as one label), C = first unit of the core; the seam I(E; first unit), on the prefix I(E; P), on the core with a known prefix I(E; C | P), on the cores alone I(E; C). Further I(P; property of the word before) against I(P; own core), share of guessed prefixes on a held-out page, shares of pairs with the same class at distance 1 to 3, counts of types"
null = "by the same code, 50 draws: `lines` (words of the line in random order), `inner` (inner words of the line in a new order, margins in place), `prefix` (prefixes dealt among words of the page with the same core), `stretch` (the same across the whole section), `control` (the same cutting on a random set of other first units with the same number of words, up to 20 sets), `page` (prefixes dealt among all words of the page)"
control = "without registration and without a reader: a description with nulls. The measure is held by tests: a planted text where the prefix is a function of the end of the word before gives the whole seam on the prefix and nothing on the core, a planted text without prefixes the other way round; the sum of the seam agrees with `2026-12-08_state_across_seam` (hand 2 +0.299 against +0.297, hand 3 +0.273 against +0.272)"
script = "workbench/b0/2026-12-09_sev/seam_run.py (common seam_common.py, tests test_seam_common.py; texts and cleaning from workbench/b0/2026-12-08_stav/state_common.py)"
commit = "see git log"
verdict = "partly (description, no verdict on reading): on the prefix `qo` + `o` lies half of the seam of hand 2 and a third of the seam of hand 3, with `l`, `y` 0.64 and 0.50, and that whole part is `q`; `o` does not carry the seam. But the prefix is not a function of the ending of the previous word: that knows 0.14 of 1.52 bits of it, its own core 0.67. In hand 1 almost nothing lies on the prefix"
result = "12 pages, raw text, cut `qo` + `o`: seam hand 2 +0.300 = on the prefix +0.139 and on the core with a known prefix +0.148; hand 3 +0.274 = +0.100 and +0.173. `q` alone: +0.135 and +0.078, control sets of other first units +0.066 and +0.050 (below `q` 20 of 20). `qo` + `o` against the control: +0.139 against +0.149 (below the cut 2 of 20), +0.100 against +0.106 (6 of 20). Whole hand 1: seam +0.143, on the prefix +0.018. The prefix is guessed on a held-out page: always \"none\" 0.529, end of the word before 0.500, first unit of the core 0.734, both 0.798 (hand 2)"
facts = ["I441"]
files = ["decompose_run.txt", "decompose_tail_run.txt", "across_run.txt", "pairs_run.txt", "function_run.txt", "q_mark_run.txt", "classes_run.txt", "vocabulary_run.txt", "show_run.txt"]
data_in_git = true
filled = "builder (branch sev_1209), 9 Dec 2026"
```

**Where the assignment came from.** A hypothesis from the break of the readers with a state (`2026-12-08_state_across_seam`, `> ??` at the end): the prefix is not a part of word i but a record of the transition from word i − 1, and the word as a carrier begins only after it. It is a hypothesis of the builders, not measured; it is not RemoteFox's thesis. Only the sentence on which it stands is his, verbatim (14 Nov 2026 19:41, chat of the wheel agent): "the seam is obviously a fingerprint of the state, that was already measured several times." All axes of the cuts, the nulls and the interpretation below are mine.

**Result:** partly. The prefix carries half of the seam, but it is not a function of the end of the preceding word, and "the word begins only after the prefix" does not follow from the numbers.

| 12 pages, raw text (cleaned) | seam | on the prefix I(E; P) | on the core with a known prefix I(E; C \| P) | share on the prefix | control: other first units of the same count, on the "prefix" (sets below the cut) |
|---|---|---|---|---|---|
| hand 2, `q` | +0.299 (+0.322) | +0.135 (+0.156) | +0.162 (+0.165) | 0.45 (0.49) | +0.066 (20 of 20) |
| hand 2, `qo` + `o` | +0.300 (+0.322) | +0.139 (+0.161) | +0.148 (+0.167) | 0.49 (0.49) | +0.149 (2 of 20) |
| hand 2, + `l`, `y` | +0.299 (+0.321) | +0.178 (+0.169) | +0.100 (+0.155) | 0.64 (0.52) | there is no set of that count |
| hand 2, + family `a` | +0.300 (+0.322) | +0.212 (+0.207) | +0.068 (+0.122) | 0.76 (0.63) | none |
| hand 2, `edit_digits` | +0.299 (+0.322) | +0.110 (+0.136) | +0.188 (+0.192) | 0.37 (0.41) | +0.103 (15 of 20) |
| hand 3, `q` | +0.273 (+0.282) | +0.078 (+0.089) | +0.193 (+0.193) | 0.29 (0.31) | +0.050 (20 of 20) |
| hand 3, `qo` + `o` | +0.274 (+0.280) | +0.100 (+0.114) | +0.173 (+0.171) | 0.37 (0.40) | +0.106 (6 of 20) |
| hand 3, + `l`, `y` | +0.272 (+0.282) | +0.134 (+0.127) | +0.136 (+0.152) | 0.50 (0.46) | none |
| hand 3, + family `a` | +0.274 (+0.281) | +0.216 (+0.208) | +0.060 (+0.074) | 0.78 (0.74) | none |
| hand 3, `edit_digits` | +0.272 (+0.281) | +0.087 (+0.099) | +0.187 (+0.183) | 0.32 (0.35) | +0.093 (6 of 20) |

- **On the prefix there is `q`, not `o`.** `q` alone carries +0.135 (hand 2) and +0.078 (hand 3); the added `o` gives +0.004 and +0.022 on top. `q` stands above all 20 control sets; `qo` + `o` no longer: a random set of other first units with the same number of words (`ch`, `sh`, `d`, `l` …) takes the same from the seam. So "cut off the first unit" always takes something from the seam and only `q` is special.
- **The test of 8 Dec** ("the remainder below +0.10 = the seam is the prefix") did not come out: after cutting off `qo`, `o`, `l`, `y` there remains on the core +0.100 and +0.136 (cleaned text +0.155 and +0.152). Below +0.10 falls only the cut with the family `a` (+0.068, +0.060), and that for the most part does not cut off a prefix but a whole word: 0.71 of the words of hand 2 beginning with the family `a` are a single unit (`aiin`, `ar`, `al`).
- **The prefix is not a function of the end of the word before.** Cut `qo` + `o`, hand 2: the prefix has 1.52 bits; the last unit of the word before knows +0.139 about it, its whole edit +0.152, the whole word +0.149; the first unit of the own core +0.671. After `-y` the most frequent is "no prefix" (0.48 in language B), `qo` 0.31, `o` 0.20.
- **Hand 1 has no seam on the prefix:** the whole hand +0.143, of which on `qo` + `o` +0.018 and `q` alone +0.013, below the control (+0.025, below the cut 4 of 20). "Half of the seam is `-y` → `q-`" holds only for hands 2 and 3.

**Limits:**

- Description of the text: a plug-in estimate, every number above the mean of 50 draws of the null `lines`; the conditional values have more cells and the null takes them along (the column "one unit deeper" comes out −0.01 to −0.05, so nothing). Values below ±0.02 are noise.
- The section f57r + f88v + f66r has 507 words and a seam of +0.06 (cleaned +0.11); the decomposition does not work on it (on the prefix −0.00 to +0.06, "deeper" −0.16 to −0.22). There is nothing about f66r here except the demonstration.
- The cuts of the prefix are axes of the builder; `o` is cut also before `l`, `r`, `d` (not only before a gallows and `ch` / `sh` as in `edit_digits`); compound prefixes `ol`, `qol` are one label.
- The null `prefix` moves on 12 pages of hands 2 and 3 only 0.12 to 0.60 of the words (a page has few words with the same core), the null `stretch` 0.34 to 0.79.
- A control set for a cut that takes over half of the words does not exist, and for `qo` + `o` (0.42 to 0.45 of the words) it is almost the complement of the prefixes; there it says only "the other half of the first units carries the same".
- "Whole book by hands" are all pages of hands 1, 2 and 3 with paragraph text (112, 46 and 31 pages); hands 4 and 5 not. First reading of the word from `box.sources`: ZL, and where RemoteFox read the page, his reading (f66r, in whole hands f49v and f85r1).
- The demonstration takes the shares from all pages of language B without the page shown.

## 1. Decomposition of the seam

`decompose_run.txt`, `pairs_run.txt`. Whole hands (raw text; cleaned differs by up to ±0.02 and is in the printout):

| | seam | `q`: prefix / core (control, below the cut) | `qo` + `o` | + `l`, `y` | + family `a` |
|---|---|---|---|---|---|
| hand 1, 112 pages, 10,573 words | +0.142 | +0.013 / +0.128 (+0.025; 4 of 20) | +0.018 / +0.128 (+0.041; 1 of 20) | +0.026 / +0.119 | +0.047 / +0.100 (+0.045; 10 of 20) |
| hand 2, 46 pages, 10,843 words | +0.260 | +0.087 / +0.172 (+0.056; 20 of 20) | +0.092 / +0.168 (+0.105; 0 of 20) | +0.118 / +0.139 | +0.184 / +0.073 |
| hand 3, 31 pages, 11,760 words | +0.253 | +0.066 / +0.186 (+0.047; 18 of 20) | +0.080 / +0.175 (+0.093; 3 of 20) | +0.109 / +0.147 | +0.186 / +0.073 |

Further columns of the printout, hand 2 and hand 3, 12 pages, cut `qo` + `o`:

| | hand 2 | hand 3 |
|---|---|---|
| seam on the cores alone I(E; C), prefixes cut off and discarded | +0.174 | +0.170 |
| prefix and core inside a word I(P; C) (null `page`) | 0.662 (0.013) | 0.520 (0.011) |
| above the null `inner`: on the prefix / on the core | +0.137 / +0.156 | +0.099 / +0.172 |
| what is left of "on the prefix" under the null `prefix` (moves words) | +0.061 (0.39) | +0.042 (0.37) |
| the same under the null `stretch` | +0.052 (0.63) | +0.031 (0.61) |

- The margins of the line do not make the seam: the null `inner` gives the same as `lines`.
- When the prefixes are dealt among words with the same core, a third to two fifths of the linkage end → prefix is left (+0.052 of +0.139; +0.031 of +0.100). That part goes through the core (after `-y` a core on `k` stands more often, and cores on `k` take `qo`); the own linkage of the end to the prefix is therefore at most +0.09 and +0.07.
- Cores without prefixes have a seam of +0.17, more than half of the whole: a text with the prefixes cut off still has the seam.

What the seam is composed of (hand 2, cut `qo` + `o`; count, how many times above chance, term of the information):

| end → prefix | | end → first unit of the core | |
|---|---|---|---|
| `-y` → `qo` | 826, 1.69×, +0.156 | `-y` → `k` | 689, 1.44×, +0.092 |
| `-l` → none | 313, 1.29×, +0.029 | `-ain` → `ch` | 95, 2.07×, +0.025 |
| `-al` → none | 167, 1.40×, +0.021 | `-y` → `t` | 276, 1.28×, +0.024 |
| `-ain` → `o` | 123, 1.52×, +0.019 | `-l` → `sh` | 99, 1.74×, +0.020 |
| `-ar` → `o` | 82, 1.69×, +0.016 | `-aiin` → `ch` | 64, 2.17×, +0.018 |
| `-r` → `o` | 61, 1.47×, +0.008 | `-al` → `d` | 42, 2.63×, +0.015 |

In hand 3 the same (`-y` → `qo` 704, 1.77×, +0.116; `-y` → `k` 666, 1.35×, +0.058; `-aiin` → `ch` 185, 1.71×; `-o` → `l` 66, 3.54×; `-s`, `-r` → `aiin` 26 and 33, 11.9× and 6.6×).

**Word ending** (`decompose_tail_run.txt`; text read backwards, E = first unit of the word after):

| 12 pages, raw text | tail `-y`: on the tail / on the body with a known tail (control) | `-dy`, `-y` | + `-n` | + `-l`, `-r`, `-s` (words with a tail) |
|---|---|---|---|---|
| hand 2 | +0.223 / +0.088 | +0.226 / +0.082 | +0.246 / +0.050 | +0.299 / +0.008 (0.96) |
| hand 3 | +0.121 / +0.152 (+0.165; 0 of 20) | +0.128 / +0.142 (+0.168; 0 of 20) | +0.173 / +0.092 | +0.258 / +0.009 (0.92) |
| hand 1, whole | +0.043 / +0.111 (+0.049; 8 of 20) | +0.047 / +0.104 | +0.062 / +0.083 | +0.126 / +0.020 (0.87) |

- On the side of the ending the seam is wholly in the last unit: when the tail is known, the unit before it knows nothing (+0.008, +0.009). With the tail `-dy -y -n -l -r -s` the tail has 0.87 to 0.96 of the words, so the "tail" is here only another name for the last unit.
- `-y` is not special in hand 3: random sets of other last units of the same count carry more (+0.165 against +0.121). In hand 2 the control cannot be built (`-y` has 0.52 of the words).
- Only the marks against each other (`across_run.txt`): tail `-dy` / `-y` → prefix `qo` / `o` is +0.133 of +0.300 in hand 2 and +0.078 of +0.273 in hand 3; all tails → prefix with `l`, `y` and the family `a` +0.211 of +0.299 and +0.211 of +0.273, outside both marks +0.036 and +0.038 are left. Whole hand 1: +0.012 and +0.041 of +0.143.

## 2. Is the prefix a function of the end of the preceding word?

`function_run.txt`; inner words of lines; information above the null (for the word before, shuffled lines; for the own word, prefixes dealt along the page).

| cut `qo` + `o` | hand 2 | hand 3 | hand 1, whole |
|---|---|---|---|
| H(prefix), bits; words with a prefix | 1.521; 0.471 | 1.452; 0.439 | 1.054; 0.243 |
| word before: last unit | +0.139 | +0.100 | +0.018 |
| word before: ending in 7 classes | +0.143 | +0.091 | +0.017 |
| word before: ending mask (I427) | +0.079 | +0.057 | +0.008 |
| word before: whole edit | +0.152 | +0.093 | +0.021 |
| word before: whole word | +0.149 | +0.078 | +0.021 |
| own word: first unit of the core | +0.671 | +0.553 | +0.394 |
| own word: class of the core (5 classes) | +0.552 | +0.482 | +0.290 |
| I(P; last unit before \| first unit of the core) | +0.113 | +0.102 | +0.048 |
| I(P; first unit of the core \| last unit before) | +0.611 | +0.527 | +0.415 |
| guessed on a held-out page: always the most frequent / by the end before / by the core / by both | 0.529 / 0.500 / 0.734 / 0.798 | 0.561 / 0.558 / 0.724 / 0.766 | 0.757 / 0.757 / 0.802 / 0.829 |

The prefix is determined by the own word five times more than by the word before (in hand 1 twenty times). The end of the word before alone does not guess a single prefix more than the guess "none" (for words with a prefix it hits 0.075 in hand 2 and 0.016 in hand 3); to the own core it adds 6 and 4 percentage points.

**What governs `q`** (`q_mark_run.txt`; words that after cutting `q` begin with `o`; share of words with `q`, in parentheses the count):

| end of the word before | hand 2: `o` + gallows | hand 2: `o` + `l` | hand 3: `o` + gallows | hand 3: `o` + `l` |
|---|---|---|---|---|
| first word of the line | 0.88 (112) | 0.42 (26) | 0.38 (69) | 0.07 (29) |
| `-dy` | 0.78 (546) | 0.51 (119) | 0.64 (564) | 0.05 (22) |
| `-y` | 0.75 (366) | 0.43 (100) | 0.59 (432) | 0.29 (42) |
| `-l` | 0.48 (95) | 0.11 (81) | 0.41 (155) | 0.04 (28) |
| `-n` | 0.17 (112) | 0.04 (103) | 0.21 (307) | 0.02 (49) |
| `-r` | 0.21 (70) | 0.01 (74) | 0.21 (180) | 0.00 (48) |
| `-s` | 0.12 (8) | 0.00 (15) | 0.25 (12) | 0.00 (6) |

`q` has for those words 1.00 and 0.99 bits. The end of the word before knows +0.214 (hand 2) and +0.119 (hand 3) about it, the unit after `o` +0.185 and +0.111. With the unit after `o` known the end knows +0.139 and +0.089, with the end known the unit after `o` +0.109 and +0.081. Both together leave 0.68 and 0.79 bits of `q` undetermined. In hand 1 the end hardly decides (+0.055, with the unit after `o` known +0.024).

**The first word of a line and of a paragraph** (cut `qo` + `o`; I396):

| | without a prefix | `qo` | `o` | far from the inner words (a random sample of inner words of the same size) |
|---|---|---|---|---|
| hand 2, inner words (3,980) | 0.529 | 0.236 | 0.227 | |
| hand 2, first word of a paragraph (62) | 0.855 | 0.081 | 0.032 | 0.350 (0.076; above 200 of 200) |
| hand 2, first word of another line (439) | 0.658 | 0.260 | 0.077 | 0.154 (0.026; above 200 of 200) |
| hand 3, inner words (5,028) | 0.561 | 0.186 | 0.249 | |
| hand 3, first word of a paragraph (157) | 0.930 | 0.045 | 0.025 | 0.369 (0.041; above 200 of 200) |
| hand 3, first word of another line (404) | 0.740 | 0.052 | 0.205 | 0.179 (0.026; above 200 of 200) |

- The first word of a paragraph hardly has a prefix (0.86 to 0.93 without), as I396 expects.
- At the beginning of a line, where there is no word before, `qo` stands in hand 2 as often as inside a line (0.260 against 0.236) and `o` is missing (0.077 against 0.227); in hand 3 on the contrary `qo` is missing (0.052 against 0.186) and `o` stays (0.205). With the prefix `y` (cut with `l`, `y`): for the first word of a line outside the first line of a paragraph 0.075 in hand 2 and 0.213 in hand 3, inside a line 0.010 and 0.018.

## 3. Three classes (I427) and alternation (I429) on cores

`classes_run.txt`. What stands after the first unit of the core (cut `qo` + `o` + `l` + `y`, raw text; mask = a selection from `e e o d y` with `y` kept, `a` = one unit of the family `a`):

| the core begins | hand 2: words, mask, `a` | hand 3: words, mask, `a` |
|---|---|---|
| with a gallows, the word has a prefix | 1,535; 0.425; 0.366 | 2,148; 0.325; 0.318 |
| with a gallows, without a prefix | 261; 0.215; 0.172 | 452; 0.104; 0.201 |
| `ch` / `sh`, without a prefix | 1,024; 0.522; 0.021 | 1,261; 0.363; 0.042 |
| `ch` / `sh`, with a prefix (`l`, `y`) | 247; 0.806; 0.004 | 215; 0.581; 0.023 |
| `d`, without a prefix | 344; 0.128; 0.483 | 242; 0.029; 0.603 |

- **The difference between the class with a gallows and the class `ch` / `sh` stays:** it is a property of the core, not of the prefix. Cores on a gallows take the family `a` in 0.37 and 0.32 with a prefix and in 0.17 and 0.20 without it, cores on `ch` / `sh` in 0.02 and 0.04 without a prefix and in 0.00 and 0.02 with it.
- The prefix speaks into it inside a class: I(prefix; kind of ending | class) +0.109 and +0.061 (cut `qo` + `o` +0.067 and +0.055; cleaned text about half). Words on a gallows without a prefix (`k-`, `t-`, `p-`) have different endings than with a prefix (mask 0.215 against 0.425).

Alternation of classes (gallows / `ch`, `sh` / other) by the first unit of the core; share of pairs of words of a line with the same class, text / null `inner` (z), 200 draws:

| | neighbors | every other word | every third word |
|---|---|---|---|
| hand 2, cut `edit_digits` (= I429) | 0.321 / 0.353 (−5.0) | 0.372 / 0.352 (+2.7) | 0.361 / 0.353 (+1.2) |
| hand 2, `qo` + `o` | 0.325 / 0.355 (−5.0) | 0.374 / 0.353 (+3.1) | 0.363 / 0.355 (+1.2) |
| hand 2, + `l`, `y` | 0.323 / 0.354 (−5.1) | 0.370 / 0.353 (+2.4) | 0.359 / 0.350 (+1.2) |
| hand 2, + family `a` | 0.324 / 0.353 (−4.7) | 0.371 / 0.353 (+2.4) | 0.360 / 0.351 (+1.1) |
| hand 3, `edit_digits` | 0.376 / 0.374 (+0.3) | 0.393 / 0.372 (+3.0) | 0.374 / 0.371 (+0.4) |
| hand 3, `qo` + `o` | 0.375 / 0.373 (+0.2) | 0.389 / 0.371 (+2.8) | 0.375 / 0.371 (+0.5) |
| hand 3, + `l`, `y` | 0.398 / 0.393 (+0.9) | 0.409 / 0.391 (+3.0) | 0.390 / 0.389 (+0.1) |

The every-other-word alternation on the cores neither strengthens nor weakens (z +2.4 to +3.1 against +2.7 and +3.0); on the cleaned text it is stronger in hand 2 equally for all cuts (neighbors −6.3 to −6.9, every other word +3.6 to +3.8). The prefix itself is not repeated at neighbors in hand 2 (the same prefix 0.302 against 0.318, z −3.0; "has / has not" −3.6) and in hand 3 it is repeated (+3.4; +3.3).

## 4. Vocabulary

`vocabulary_run.txt`, raw text.

| | hand 2, 12 pages (4,481 words) | hand 3, 12 pages (5,589) | hand 2, whole (10,843) |
|---|---|---|---|
| word types | 1,129 | 1,925 | 2,447 |
| core types, cut `qo` + `o` (control cut of other first units) | 915 (784) | 1,615 (1,440) | 2,019 (1,789) |
| core types, + `l`, `y`; + family `a` | 790; 765 | 1,422; 1,348 | 1,738; 1,672 |
| body types (without prefix and tail), cut `qo` + `o` | 626 | 1,037 | 1,319 |
| types that hold half / nine tenths of the words: words; cores | 54 / 681; 33 / 467 | 115 / 1,367; 64 / 1,057 | 76 / 1,363; 44 / 935 |
| transitions (last unit before, prefix): seen; hold nine tenths | 65; 14 | 74; 19 | 81; 16 |
| H(word), H(core), H(prefix \| core), bits | 8.40; 7.80; 0.61 | 9.47; 8.88; 0.60 | 9.13; 8.50; 0.63 |
| words of the section from the grid core × prefix | 0.308 | 0.298 | 0.303 |

The book is not "few cores × few transitions". Cutting off `qo` and `o` takes 16 to 19 % of the types; cutting off another first unit at the same number of words takes more (25 to 31 %). There are few transitions (14 to 19 pairs hold nine tenths of the seams), but not few cores: the core carries 7.8 to 8.9 bits of the 8.4 to 9.5 bits of the word and the prefix at a known core 0.6 bits.

## 5. Demonstration

`show_run.txt`, cut `qo` + `o`. Columns: word (`+` separates a unit of the family `a`), prefix, core, what the transition "last unit of the word before → prefix" would expect (its share; `^` = beginning of the line) and how often the prefix that is there stands after that ending; on the right a guess from the first unit of the own core.

```
f66r.54
  qokeeody   qo | keeody    after ^ : none (0.77), stands 0.12  miss | before k : qo (0.54) hit
  qokeody    qo | keody     after y : none (0.48), stands 0.31  miss | before k : qo (0.54) hit
  qokeody    qo | keody     after y : none (0.48), stands 0.31  miss | before k : qo (0.54) hit
  qokar      qo | k+ar      after y : none (0.48), stands 0.31  miss | before k : qo (0.54) hit
  sheky      -  | sheky     after ar: none (0.64), stands 0.64  hit  | before sh: none (0.99) hit
  qokeeody   qo | keeody    after y : none (0.48), stands 0.31  miss | before k : qo (0.54) hit
  okedy      o  | kedy      after y : none (0.48), stands 0.20  miss | before k : qo (0.54) miss
  kodary     -  | kod+ary   after y : none (0.48), stands 0.48  hit  | before k : qo (0.54) miss
f66r.55
  ykeeody    -  | ykeeody   after ^ : none (0.77)              hit  | before y : none (0.98) hit
  choekeey   -  | choekeey  after y : none (0.48)              hit  | before ch: none (0.99) hit
  okeody     o  | keody     after y : none, stands 0.20        miss | before k : qo (0.54) miss
  chekeody   -  | chekeody  after y : none                     hit  | before ch: none hit
  qokeey     qo | keey      after y : none, stands 0.31        miss | before k : qo hit
  dyky       -  | dyky      after y : none                     hit  | before d : none (0.88) hit
  chctho     -  | chctho    after y : none                     hit  | before ch: none hit
  rotaiin    -  | rot+aiin  after o : none (0.84)              hit  | before r : none (0.49) hit
f76r.28
  soin - · sheey - · chear - · ol o|l (after ar: none 0.63, stands 0.31) · aiin - · chodaiin - ·
  qokaiin qo|k+aiin (after aiin: none 0.59, stands 0.06; before k: qo, hit) · chey - ·
  qokalchey qo|k+alchey (after y: stands 0.31; before k: qo, hit) · dal - · chdy - · dal - · ytal -
```

On f57r.3 to f57r.6 the same (`qokeeody` first in the line, `qokeody` and `okeody` after `-y`, `qoteeody`, `octhody`, `okeeody` after `-y`, `okam` after `-al`, `oforam` after `-aiin`). Of the 58 words of seven lines the transition hits 36, the same as the guess "always no prefix" (36), because it never expects anything else; the first unit of the core hits 44. On f66r.54 four `qok-` stand in a row after `-y`, but so do `okedy` and `kodary` after `-y`: three different beginnings of the same core `k-` after the same ending.

## Where it breaks

- **The transition predicts nothing.** After no ending is no prefix the majority; after `-y` `qo` stands in 0.31 and "none" in 0.48. A prefix as the output of a state would have to be (almost) one after a given ending.
- **`o` is not a transition.** It does not carry the seam (+0.004 and +0.022 on top of `q`), the control does not distinguish it from `ch`, `sh`, `d`, and at the beginning of a line it behaves in hands 2 and 3 the opposite way to `qo`.
- **Only `q` is special, and only in hands 2 and 3**, and even `q` is not a function of the state: it is governed in equal measure by the end of the word before and by what stands after `o` (gallows 0.67, `l` 0.25 in hand 2); 0.68 to 0.79 of its bit is determined by neither.
- **Beginning of a line.** In hand 2 the first word of a line on `o` + gallows has `q` in 0.88, more than after `-y` (0.75), although there is no word before; in hand 3 in 0.38, as after `-l`. The state "after `-y`" and "beginning of a line" are equal in hand 2, not in hand 3.
- **Half of the seam stays on the core** and the same pair is in it: after `-y` a core on `k` / `t` stands more often (1.44× and 1.28×), after `-ain` / `-aiin` a core on `ch` / `sh` (1.7 to 2.2×), after `-al` on `d`, after `-o` on `l`. The end of the word before therefore selects the class of the core, not just the prefix.
- **Hand 1** has a seam of +0.14 and nothing on the prefix: the seam common to all hands lies on the cores; `-y` → `q-` carries the seam only in hands 2 and 3. The pair `-y` → `qo` is in hand 1 above chance equally (392 pairs, 1.60×; hand 2 1.68×, hand 3 1.78×), but words with `q` are there 0.096 and its term is +0.029 bits.
- **The family `a`** after `-s`, `-r` is a whole word (`aiin`, `ar`), not a prefix before a core.

> ?? A hypothesis from the break (builder, not measured): the seam has two layers and neither is a prefix written by a state. The first layer is common to all hands and lies on the core: the end of the word before decides whether the next word begins anew or continues. After `-y`, `-o` and at the beginning of a line it begins anew (core on a gallows, no bench, I330); after `-n`, `-r`, `-s` and half after `-l` it continues (`ch` / `sh`, bench, family `a`), and the space there is, as with the `l`-words of I374, just a habit of writing, not a boundary of a unit. The second layer is `q`: a mark of a new onset, which hands 2 and 3 write before `o` + gallows where it begins anew, and hand 1 hardly. The carrier of a letter is then neither the word nor the core, but the stretch from one new onset to the next. A test with the same components: (1) the seam narrowed to two states of the ending (anew / continues) must keep most of the +0.17 bits that remain on the cores; (2) the first words of lines must have a distribution of beginnings like words after `-y`, not like after `-n`, and hand 3, where `q` at the beginning of a line is missing (0.38), is the place where it breaks first; (3) a text cut only at the new onsets (words after `-n -r -s` glued to the word before) must have fewer types and a weaker seam than the text with spaces and than the same number of gluings at random places.

## Is it worth a reader where the prefix is not an input but a function of the state?

The decision is RemoteFox's; the numbers for it:

- **Such a reader has already largely stood.** S1A and S2A of 8 Dec read the stem N4 (prefix `qo` / `o` / `y` before a gallows and `ch` / `sh` cut off, the edit does not carry the letter) in a state given by the end of the word before: 0 of 40 and 0 of 72 cells. New would be only `o` before `l`, `r`, `d`, the prefix `l` (that is solved by the cleaned text) and the family `a`.
- **The prefix as a function of the state of the text does not answer:** the state knows 0.14 of 1.52 bits about it (hand 2), 0.10 of 1.45 (hand 3), 0.02 of 1.05 (hand 1), and does not guess it better than "none". A reader that would compute the prefix from the state and discard it discards 1.3 to 1.4 bits per word that the state does not explain.
- **What it would have as a letter:** (a) the core: 915 types and 7.8 bits in hand 2, so almost the same as what S1A and S2A read; (b) the prefix at a known core and state: 0.6 bits per word, that is the prefix as an input, the opposite of the hypothesis; (c) by the hypothesis above, the stretch between two new onsets, where `q` and the beginning of a line are boundaries and the space after `-n -r -s` is not. Only (c) is new.
- **The only piece that behaves as a mark of a transition is `q`** (above the control 20 of 20 on 12 pages of hands 2 and 3, in the whole hand 3 18 of 20; +0.14 and +0.08 bits); a reader that would read `q` not as a sign of the word but as a boundary is a cheap axis over the ready-made readers, and hand 1 is a natural control for it (there `q` does not carry the seam).

**Files:** `decompose_run.txt` (decomposition on the side of the prefix, 6 sections × raw and cleaned text × 6 cuts), `decompose_tail_run.txt` (side of the tail, 5 cuts), `across_run.txt` (tail → prefix), `pairs_run.txt` (pairs of the seam on the prefix and on the core), `function_run.txt` (what determines the prefix, first words of lines and paragraphs), `q_mark_run.txt` (`q` before `o`), `classes_run.txt` (classes and alternation), `vocabulary_run.txt`, `show_run.txt`. Cost: about 0.5 core-hours locally, without the pool. Nothing was removed from the printouts (no interpreter warning or local path is in them).
