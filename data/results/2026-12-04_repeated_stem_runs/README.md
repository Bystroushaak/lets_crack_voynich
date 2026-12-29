# 2026-12-04 repeated_stem_runs

```toml
name = "repeated_stem_runs"
date = 2026-12-04
what = "Telling apart two readings of the hypothesis \"carrier stem and edit\": when the same sequence of consecutive stems (in one line) appears on two different pages, do the edits (prefix, runs of `e`, ending) agree there more than chance gives? H1: the stem is a carrier and the message sits in the edit independently of it (agreement at the level of chance). H2: the letter is carried by the stem and the edit together, a repeated phrase is a repeated text (edits return with the stems)."
question = "Over all pairs of sites of the same sequence of stems on different pages: in what share of positions does the word at both sites have the same edit and in what share of pairs is the whole sequence the same, against edits dealt among words of the same stem within a page?"
measure = "`positions` = share of positions of the sequence with the same whole edit (prefix, runs of `e`, ending) over all pairs of sites of the same sequence of stems on different pages; `phrases` = share of pairs of sites with the same edit at all positions. Word = (stem, prefix, runs of `e`, ending) from `stem_common` and `edit_common`, the first reading of the word. Sequences of only stems with a single edit are excluded (counted separately). Two sites on the same page are not counted; on the side \"the same page, another line\", \"the same quire, another page\", \"different quires\". Main variant (one): `positions`, B hands 2 and 3, stem N4, sequence of 3 stems; of 2 stems when the planted H2 sees fewer than 18 texts of 20 on triples."
null = "By the same code, stems stay in place: (a) edits dealt among words of the same stem within a page; (s) the same only among words that have the same stem before them in the line. 500 draws for the manuscript, 200 for planted texts; p = (1 + number of nulls ≥ value) / (1 + draws), the smallest possible 0.002. On the side, without a verdict: (n) holds the stem after the word, (p) holds the position in the line. Post hoc (after looking): (x) prefix dealt with the stem before held and runs of `e` with the ending dealt with the stem after held, independently; (sn) the whole edit with both neighbouring stems held."
control = "`box.control`, registration before measuring the manuscript (rule sha256 af4d7bf0…, every part prints the same). PASSED: planted texts on the words, stems and shape of hand 2, 5 % local errors; H1 (edit independent of the place: uniformly, from the distribution of the stem, with a state held along the line) reports in 0 of 60 texts on pairs and triples; H2 (Latin in pieces of three letters → words of the hand by order of frequency) reports on pairs in 20 of 20, on triples in 16 of 20 (against null a alone 20 of 20). The main length is therefore by rule 2. The first registration (04870804…) measured only planted texts and had the check of triples written as hard against its own rule; corrected before the manuscript, the wording of the verdict unchanged."
script = "workbench/b0/2026-12-04_fraze/phrase_common.py (sequences of stems, pairs of sites, agreement, nulls, planted texts), phrase_runs.py (registration, parts of the run, tables, gate), phrase_show.py (example on words), phrase_split.py (post hoc: seam from both sides), test_phrase_common.py; stem and edit by import from workbench/b0/2026-12-04_kmen/stem_common.py and workbench/b0/2026-12-04_uprava/edit_common.py, quires from scripts/analysis/stranka/bifolio_page_memory.py"
commit = "see git log"
verdict = "By the registered rule \"H2: edits repeat with stems\", narrowly: B hands 2 and 3, N4, pairs of stems, 119,116 pairs of places, `positions` 0.2310 against the null and 0.2091 (p 0.002) and the null with 0.2282 (p 0.008); the sign holds in hand 2 (+0.0025), in hand 3 (+0.0036) and also at N3 (+0.0005). But it cannot be read as repeated text: above the null s it is 0.3 percentage points, each component alone lies at the level of one seam null (prefix on the null s, runs of `e` and ending on the null n) and the null holding the seam from both sides (post hoc, x) takes everything (pairs p 0.675, triples p 0.421), while the planted H2 stands above it in 10 of 10 texts. What returns with the stems is the seam, not the words."
result = "Counts: B has 608 different triples of stems on two or more pages (4,552 pairs of sites, chance with words dealt by unit 751) and 1,714 pairs of stems (119,116 pairs of sites, chance 55,674); Latin cut into stem and ending on the shape of hand 2 has 144 triples and 280 pairs of sites (chance 16), hand 2 296 and 1,344 (chance 301). Triples, B N4: 0.2354 against a 0.2029 (p 0.002), s 0.2268 (p 0.028). By component (pairs, B N4): prefix 0.6340 against a 0.5827, s 0.6331 (p 0.313); runs of `e` 0.5623 against a 0.5497, n 0.5653 (p 0.978); ending 0.5581 against a 0.5481, n 0.5582 (p 0.565). The same quire against different (pairs, above null a): +0.027 and +0.018; above null s +0.0037 (p 0.004) and +0.0023 (p 0.022). A hand 1: 0.6015 against a 0.5911 (p 0.064). The most frequent triple of stems in B, `k y` three times: 54 sites, 48 different spellings. The longest sequence of stems that returns in the book has 5 stems (seven such) and not once the same words; of 80 quadruples with the same words one returns."
facts = ["I414"]
files = ["counts_run.txt", "plants_1_run.txt", "plants_2_run.txt", "plants_3_run.txt", "plants_4_run.txt", "manuscript_run.txt", "beside_run.txt", "show_run.txt", "split_post_hoc_run.txt", "first_plants_1_run.txt", "first_plants_2_run.txt", "first_plants_3_run.txt", "rows_plants-1.json", "rows_plants-2.json", "rows_plants-3.json", "rows_plants-4.json", "rows_manuscript.json", "rows_beside.json"]
data_in_git = true
filled = "builder (worktree fraze_1204), 4 Dec 2026"
```

**The hypothesis "carrier stem and edit"** has two readings and I412 and I413 did not decide between them. H1: the stem is only a carrier, the message sits in the edit independently of it. H2: the letter is carried by the stem and the edit together, so a repeated phrase is a repeated text. One question tells them apart: when the same sequence of stems returns on another page, do the edits return with it?

**Result.** Words do not return with the stems. Edits at two sites of the same sequence of stems agree 2 to 5 percentage points more often than edits dealt by page, but the whole of that excess is the seam: the prefix goes with the stem of the word before, runs of `e` and the ending with the stem of the word after. When the null holds both seams, nothing remains. A planted repeated text stands above the same null.

> !! The registered rule gave the word "H2", because its stricter null (s) holds the seam only from one side. Null n (the stem after the word) was written before measuring as a row on the side, not in the verdict; the split null x is post hoc. The word of the gate is thus formally H2 and in substance "seam from both sides"; it is the latter that belongs in the fact.

## What is measured (written before measuring)

- **Word** = (stem, prefix, runs of `e`, ending) from `stem_common.stem` and `edit_common.parts_of`, the first reading of a word from `box.sources`. `qokeedy` = stem `k y`, `qo` / `2` / `dy`. Stem N4 and N3 are an axis; the edit is the same triple in both.
- **Sequence** = 2, 3 or 4 consecutive words of one line, the key is their stems. A sequence all of whose stems have a single edit in the unit (`ol`, `dar`, `s`) agrees by definition and is excluded.
- **Pair of sites** = two sites of the same sequence of stems. Main scope: different pages. On the side: the same page and another line; different pages of the same quire; different quires (a page without a quire in the binding is a quire of its own: f85r1, f85r2, f86v3 to f86v6). Two sites in the same line are not a pair.
- **`positions`** is the mean over individual positions, so a state held along a line (I413) does not raise it above null a; `phrases` does (the null breaks the lines). That is why the verdict stands on `positions`. Verified with a planted text with a line state.
- **Null s** moves only a word that has on the page another word of the same stem after the same stem; for pairs of stems that is 29 % of positions, for triples 51 %. The other positions stay in it as they are, so the null is conservative.
- **Units:** B hands 2 and 3 (21,810 words, 74 pages), B hand 2 (10,843, 46), B hand 3 (10,967, 28), A hand 1 (10,573, 112).
- **Variants** printed for the manuscript are 2 levels × 3 lengths × 4 units × 4 components × 2 measures × 4 scopes = 768 values; one p decides.

## Verdict in advance

"H2: edits repeat with stems" when the main variant has p < 0.01 against both null a and s and the excess above both nulls is positive in hand 2 (N4), in hand 3 (N4) and at N3 (B), at the same length. "H1: edits do not repeat with stems" when p against a and s is over 0.1 and the planted H2 is visible at that length in at least 18 of 20 texts. Otherwise nerozhodnuto. "The test has no strength" when the planted H2 is not visible in 18 of 20 at any length.

## Counts (`counts_run.txt`; only stems, no edit is compared)

How many different sequences of stems stand on two or more different pages and how many pairs of sites that gives; in brackets chance = the same with words dealt over the whole unit (mean of 20 draws). "All `-/-`" are excluded sequences of stems with a single edit.

| unit, stem | pairs of stems: different / pairs of sites | triples | quadruples | excluded all `-/-` (pairs, triples) |
|---|---|---|---|---|
| B hands 2 and 3, N4 | 1,714 (1,752) / 119,116 (55,674) | 608 (345) / 4,552 (751) | 70 (8.8) / 233 (9.3) | 136 different, 3,895 pairs of sites; 14, 36 |
| B hands 2 and 3, N3 | 1,748 (1,775) / 50,018 (25,517) | 415 (176) / 1,192 (228) | 22 (1.9) / 34 (1.9) | 136, 3,895; 14, 36 |
| B hand 2, N4 | 842 (906) / 35,818 (18,592) | 296 (167) / 1,344 (301) | 27 (4.1) / 79 (4.2) | 74, 1,308; 7, 16 |
| B hand 2, N3 | 878 (907) / 18,165 (9,746) | 180 (88) / 501 (108) | 9 (1.1) / 19 (1.1) | 75, 1,309; 7, 16 |
| B hand 3, N4 | 822 (780) / 24,933 (10,347) | 193 (85) / 992 (129) | 19 (1.3) / 50 (1.4) | 65, 742; 5, 5 |
| B hand 3, N3 | 807 (765) / 9,352 (4,608) | 110 (33) / 192 (36) | 2 (0.3) / 2 (0.3) | 65, 742; 5, 5 |
| A hand 1, N4 | 744 (670) / 5,586 (3,247) | 63 (17) / 76 (19) | 3 (0.2) / 3 (0.2) | 55, 458; 1, 1 |
| A hand 1, N3 | 691 (592) / 4,252 (2,457) | 50 (13) / 55 (14) | 2 (0.1) / 2 (0.1) | 58, 461; 1, 1 |
| Latin on the shape of hand 2, stem = word without ending, 20 texts, median [min, max] | 698 [267, 887] / 4,812 [808, 54,773] (2,210) | 144 [27, 353] / 280 [36, 1,939] (16) | 31 [2, 137] / 44 [2, 263] (0.2) | |
| planted H2 on hand 2, N4, 20 texts | 986 [848, 1,153] / 4,474 [3,175, 8,396] (2,590) | 182 [75, 459] / 308 [88, 1,551] (14) | 40 [6, 206] / 48 [6, 476] (0.1) | |

Scopes of pairs of sites (B hands 2 and 3, N4): pairs of stems 4,090 on the same page in another line, 48,545 in the same quire on another page, 70,571 between quires; triples 214 / 2,060 / 2,492. Hand 3 has almost everything in one quire (triples 961 of 992), so between quires only hand 2 and B together speak.

- **The manuscript repeats sequences of stems in greater number than the language, against chance fewer.** Hand 2 has 1,344 pairs of sites of triples against 280 for Latin of the same length, because a pair of stems is very frequent (`k y` has 1,779 words in B). Against its own chance it is 4.5× (1,344 against 301), for Latin 18× (280 against 16); for quadruples 19× against 220×. Latin repeats because phrases repeat; the manuscript mainly because it has few frequent stems.
- Latin on the shape of both hands of B (21,810 words) cannot be measured, the texts have at most 20,000 words.

## Check (`plants_1_run.txt` to `plants_4_run.txt`)

Planted texts have the words, stems and shape of hand 2 (10,843 words). "Sees" = `positions` above nulls a and s at p ≤ 0.01; in brackets against null a alone. 20 texts of each.

| planted | triples: sees of 20 | pairs: sees of 20 | pairs of sites, triples (median) | `positions` of triples: value / null a / null s |
|---|---|---|---|---|
| H1, edit uniformly from the possibilities of the stem (like the message in `stem_edit_capacity`) | 0 (0) | 0 (0) | 1,344 | 0.129 / 0.130 / 0.129 |
| H1, edit of a random word of the same stem | 0 (0) | 0 (0) | 1,344 | 0.248 / 0.248 / 0.251 |
| H1 with a line state (the line wants one word per stem, held at 0.3) | 0 (0) | 0 (0) | 1,344 | 0.255 / 0.252 / 0.251 |
| **H2: Latin by three letters → a word of the hand by order of frequency** | **16 (20)** | **20 (20)** | 308 [88, 1,551] | 0.901 / 0.541 / 0.871 |
| mixture: half of the H2 words rewritten as in H1 | 3 (20) | 2 (20) | 308 | 0.586 / 0.490 / 0.582 |
| H2, piece = Latin word | 16 (20) | 11 (20) | 335 [35, 2,008] | 0.805 / 0.555 / 0.765 |
| mixture, piece = word | 1 (15) | 1 (9) | 335 | 0.551 / 0.497 / 0.549 |
| H2 diluted to 100 / 50 / 25 / 10 pairs of sites | 13 (20) / 1 (20) / 0 (20) / 0 (20) | | | |
| stems of hand 2, edits independent, 2 / 5 / 10 / 20 % of the sites of repeated triples copied from another page | 0 (2) / 4 (10) / 19 (19) / 20 (20) | 0 / 0 / 0 / 3 | 1,344 | at 10 %: 0.289 / 0.251 / 0.266 |
| the same, copied sites of repeated pairs | 0 / 0 / 1 / 0 | 0 (2) / 0 (2) / 2 (5) / 4 (13) | 1,344 | |

- **Strength out of 20:** H2 on pairs 20, on triples 16. Four texts on triples do not pass null s: in the planted text it moves only 22 % of positions (it has little repetition of the same stem after the same stem on a page), so its mean approaches the value. Against null a H2 is always visible, even at 10 pairs of sites.
- **How many repeated sequences the planted text has against the manuscript:** triples 182 different and 308 pairs of sites (median) against 296 and 1,344 in hand 2 and 608 and 4,552 in B; pairs 986 and 4,474 against 842 and 35,818 in hand 2 and 1,714 and 119,116 in B. The manuscript does not lack pairs of sites, it has 4× to 27× more than the planted text. What is lacking is something else: the share of repeated text among them.
- **Smallest visible share of repeated text on the stems of the manuscript:** when 10 % of the sites of repeated triples are copied, the test sees it on triples in 19 of 20; at 5 % in 4 of 20. On pairs the strength on the stems of the manuscript is small (20 % copied sites of pairs: 4 of 20, against null a 13 of 20), because pairs of sites are half chance meetings of frequent stems. The main length by rule (pairs) is therefore the weaker one on the manuscript; triples stand on the side.
- **Mixture** (half the words H2) passes null a and always, null s almost never: on a planted text null s has nothing to move.
- **A line state** does not raise `positions` (0 of 20 against null a and s); probe before registration: at holding 0.6 `positions` 0 of 12, `phrases` 2 of 12.
- The first registration (04870804…, `first_plants_1_run.txt` to `first_plants_3_run.txt`) gave the same numbers. It had "H2 is visible on triples" among the hard checks of the box, although its own rule for that case switches to pairs; the box would have reported "check failed" regardless of the manuscript. The check of triples was taken out, the wording of the verdict stayed word for word; copied pairs were added (`plants_4`) and planted texts are measured only at lengths 3 and 2. The manuscript was measured once, by registration af4d7bf0….

## Manuscript (`manuscript_run.txt`, `beside_run.txt`, `split_post_hoc_run.txt`)

**Main measure by axes: `positions`, whole edit, different pages** (value; null a; null s; on the side null n; post hoc null x; p in brackets)

| unit, stem, length | pairs of sites | value | null a | null s | null n (on the side) | null x (post hoc) |
|---|---|---|---|---|---|---|
| **B hands 2 and 3, N4, 2 (main)** | 119,116 | **0.2310** | 0.2091 (0.002) | 0.2282 (0.008) | 0.2268 (0.002) | 0.2316 (0.675) |
| B hands 2 and 3, N4, 3 | 4,552 | 0.2354 | 0.2029 (0.002) | 0.2268 (0.028) | 0.2275 (0.028) | 0.2347 (0.421) |
| B hands 2 and 3, N4, 4 | 233 | 0.1867 | 0.1605 (0.042) | 0.1773 (0.236) | 0.1807 (0.309) | |
| B hands 2 and 3, N3, 2 | 50,018 | 0.3735 | 0.3447 (0.002) | 0.3730 (0.335) | 0.3698 (0.006) | 0.3759 (0.954) |
| B hands 2 and 3, N3, 3 | 1,192 | 0.4055 | 0.3540 (0.002) | 0.3960 (0.064) | 0.4042 (0.427) | 0.4100 (0.752) |
| B hand 2, N4, 2 | 35,818 | 0.2803 | 0.2577 (0.002) | 0.2777 (0.072) | 0.2748 (0.002) | 0.2803 (0.477) |
| B hand 2, N4, 3 | 1,344 | 0.2986 | 0.2607 (0.002) | 0.2832 (0.016) | 0.2877 (0.080) | 0.2906 (0.142) |
| B hand 2, N3, 2 | 18,165 | 0.4036 | 0.3789 (0.002) | 0.4037 (0.519) | 0.3985 (0.006) | 0.4056 (0.844) |
| B hand 2, N3, 3 | 501 | 0.4291 | 0.3669 (0.004) | 0.3992 (0.006) | 0.4149 (0.118) | 0.4211 (0.259) |
| B hand 3, N4, 2 | 24,933 | 0.2144 | 0.1853 (0.002) | 0.2107 (0.032) | 0.2079 (0.002) | 0.2124 (0.218) |
| B hand 3, N4, 3 | 992 | 0.2238 | 0.1778 (0.002) | 0.2122 (0.090) | 0.2057 (0.016) | 0.2194 (0.317) |
| B hand 3, N3, 2 | 9,352 | 0.3684 | 0.3292 (0.002) | 0.3684 (0.513) | 0.3630 (0.008) | 0.3715 (0.850) |
| B hand 3, N3, 3 | 192 | 0.4149 | 0.3582 (0.012) | 0.4271 (0.860) | 0.4282 (0.846) | 0.4412 (0.976) |
| A hand 1, N4, 2 | 5,586 | 0.6015 | 0.5911 (0.064) | 0.6007 (0.208) | 0.6014 (0.535) | 0.6016 (0.535) |
| A hand 1, N4, 3 | 76 | 0.6272 | 0.5854 (0.030) | 0.6229 (0.419) | 0.6237 (0.441) | |
| A hand 1, N3, 2 | 4,252 | 0.6992 | 0.6937 (0.222) | 0.6981 (0.150) | 0.6980 (0.329) | |
| A hand 1, N3, 3 | 55 | 0.7333 | 0.7053 (0.154) | 0.7247 (0.333) | 0.7311 (0.521) | |

- **Gate (`manuscript_run.txt`):** the planted H2 visible in 16 of 20 on triples and in 20 of 20 on pairs, main length 2. B hands 2 and 3, N4: 0.2310 against a 0.2091 (p 0.002) and s 0.2282 (p 0.008); the smaller of the excesses above a and s: hand 2 +0.0025, hand 3 +0.0036, N3 +0.0005. Word: H2. The box itself prints `weak` (its condition is written on triples, where p is 0.028).
- **Above null a** there is an excess everywhere in B: 2.2 to 6.2 percentage points of agreement, in both hands, on both levels of the stem, at all lengths. The edit of a word therefore depends on neighbouring stems; a pure "independently of stems" does not hold.
- **Above null s** 0.28 percentage points remain in the main variant (of 23.1 %). Hands separately do not reach the 0.01 threshold (p 0.072 and 0.032), at N3 nothing remains (p 0.335 to 0.519). On triples 0.9 points, p 0.028.
- **A** has nothing even above null a (p 0.064; 76 pairs of sites of triples).
- Against planted texts: H2 has on pairs 0.51 against 0.33, Latin alone cut into stem and ending 0.85 to 0.96 against 0.71 to 0.86 (`beside_run.txt`, four texts). The manuscript 0.231 against 0.209.

**By component (`positions`, different pages, B hands 2 and 3, N4)**

| component | pairs of stems: value; a; s; n | triples: value; a; s; n |
|---|---|---|
| prefix | 0.6340; 0.5827 (0.002); **0.6331 (0.313)**; 0.6184 (0.002) | 0.6525; 0.5790 (0.002); **0.6500 (0.393)**; 0.6247 (0.006) |
| runs of `e` | 0.5623; 0.5497 (0.006); 0.5559 (0.002); **0.5653 (0.978)** | 0.5537; 0.5348 (0.040); 0.5403 (0.040); **0.5557 (0.591)** |
| ending | 0.5581; 0.5481 (0.002); 0.5546 (0.002); **0.5582 (0.565)** | 0.5620; 0.5433 (0.006); 0.5520 (0.016); **0.5565 (0.128)** |

- **The prefix is entirely explained by the stem of the word before** (null s: p 0.31 and 0.39), **runs of `e` and the ending by the stem of the word after** (null n: p 0.98, 0.57, 0.59 and 0.13). No component stands above "its" null. The whole edit stands above each of the two nulls only because each holds only one side of the word.
- By hands the same: hand 2 prefix against s p 0.649, runs of `e` against n p 0.932, ending against n p 0.673; hand 3 prefix against s p 0.082, runs of `e` against n p 0.313, ending almost nothing even against a (p 0.042).
- The prefix carries the excess mainly: +5.1 points above null a, runs of `e` +1.3, ending +1.0.

**Seam from both sides (post hoc, `split_post_hoc_run.txt`).** Null x deals the prefix among words with the same stem before and runs of `e` with the ending among words with the same stem after, independently of each other. First planted texts (10 of each): H1 0 of 10 at both lengths; H2 10 of 10 at both lengths; 10 % copied sites of triples 7 of 10 and 20 % 10 of 10 (on triples). The manuscript has nothing above it: column of the table above, p 0.14 to 0.98 in all units. Null sn (both neighbouring stems held at once) moves 2 to 18 % of positions and for pairs of stems does not change the value of `positions` by construction; it does not see the planted H2 (0 of 10), so it says nothing about the manuscript.

- **`phrases`** (the whole sequence the same), B N4: pairs 0.0626 against a 0.0505, s 0.0608 (p 0.008), x 0.0622 (p 0.277); triples 0.0264 (120 pairs of sites of 4,552) against a 0.0144, s 0.0210 (p 0.006), x 0.0234 (107 pairs; p 0.066). The only thing that stands out above null x are whole triples on pages of the same quire: 0.0379 against 0.0293 (78 pairs of sites against 60; p 0.004); between quires 0.0169 against 0.0186 (p 0.850). This measure is also raised by a line state without a repeated text and is one of about a hundred post hoc values.

**The same quire against different (`positions`, whole edit, B hands 2 and 3, N4)**

| scope | pairs of stems: pairs of sites; value; a; s; x | triples |
|---|---|---|
| the same page, another line | 4,090; 0.2962; 0.2589 (0.002); 0.2948 (0.339) | 214; 0.3302; 0.2454 (0.002); 0.3030 (0.044) |
| the same quire, another page | 48,545; 0.2575; 0.2304 (0.002); 0.2538 (0.004); 0.2566 (0.315) | 2,060; 0.2675; 0.2242 (0.002); 0.2537 (0.018); 0.2605 (0.146) |
| different quires | 70,571; 0.2128; 0.1945 (0.002); 0.2105 (0.022); 0.2144 (0.882) | 2,492; 0.2089; 0.1854 (0.002); 0.2046 (0.174); 0.2133 (0.796) |

- Pages of the same quire have a higher agreement (0.258 against 0.213), but null a has an equally higher one (0.230 against 0.195): it is the common mixture of edits of the quire (I409), not repetition. The excess above null a is +2.7 points in the same quire and +1.8 between quires, above null s +0.37 and +0.23.
- Between quires on triples nothing above null s (p 0.174). What remains on triples (p 0.028) is in the same quire.
- On the same page (drift and babble, outside the verdict) the excess above a is largest (+3.7 and +8.5 points) and null s takes all of it for pairs (p 0.339).

## Example on words (`show_run.txt`; language B, all hands, 23,179 words; description without a null)

**Ten most frequent repeated triples of stems in B** (outside all `-/-`). All the sites of each of them, with the page, line, words and edits one under the other, are in the output (207 lines); here a summary and the first triple whole.

| # | stems | sites / pages | different spellings | most frequent spelling | `positions` / `phrases` over pairs of sites on different pages |
|---|---|---|---|---|---|
| 1 | `k y` · `k y` · `k y` | 54 / 21 | 48 | `qokedy qokedy qokedy` 3× | 0.123 / 0.004 |
| 2 | `ch y` · `k y` · `k y` | 24 / 16 | 20 | `chedy qokeey qokeey` 3× | 0.197 / 0.019 |
| 3 | `t y` · `k y` · `k y` | 20 / 13 | 19 | `otedy qokedy qokedy` 2× | 0.189 / 0.006 |
| 4 | `sh y` · `k y` · `k y` | 20 / 14 | 17 | `shedy qokedy qokeedy` 3× | 0.197 / 0.016 |
| 5 | `k y` · `ch y` · `k y` | 17 / 12 | 17 | each once | 0.161 / 0.000 |
| 6 | `k y` · `k y` · `ch y` | 17 / 12 | 16 | `qokeedy qokeedy chedy` 2× | 0.255 / 0.008 |
| 7 | `o l` · `sh y` · `k y` | 15 / 11 | 10 | `ol shedy qokedy` 5× | 0.541 / 0.109 |
| 8 | `k y` · `k y` · `t y` | 14 / 10 | 14 | each once | 0.151 / 0.000 |
| 9 | `k y` · `t y` · `k y` | 13 / 10 | 13 | each once | 0.131 / 0.000 |
| 10 | `k ain` · `sh y` · `k ain` | 13 / 10 | 13 | each once | 0.243 / 0.000 |

Triple 7 has `positions` 0.541 only because `ol` has a single edit (a third of positions agree by definition).

Triple 1, `k y` · `k y` · `k y`, all 54 sites (site; words; edits prefix/runs of `e`/ending):

```
f31r.10    word  3 of 8   okedy        okedy        qokedy       |  o/1/dy       o/1/dy       qo/1/dy
f31r.10    word  4 of 8   okedy        qokedy       qokeedy      |  o/1/dy       qo/1/dy      qo/2/dy
f41r.10    word  5 of 8   ykedy        qokeedy      qokedy       |  y/1/dy       qo/2/dy      qo/1/dy
f75r.13    word  2 of 8   keedy        qokedy       qokedy       |  -/2/dy       qo/1/dy      qo/1/dy
f75r.13    word  3 of 8   qokedy       qokedy       qokedy       |  qo/1/dy      qo/1/dy      qo/1/dy
f75r.13    word  4 of 8   qokedy       qokedy       qokedy       |  qo/1/dy      qo/1/dy      qo/1/dy
f75r.36    word  2 of 7   keedy        qokeedy      qokey        |  -/2/dy       qo/2/dy      qo/1/y
f75r.38    word  1 of 6   qokeedy      qokeedy      qokedy       |  qo/2/dy      qo/2/dy      qo/1/dy
f75r.38    word  2 of 6   qokeedy      qokedy       qokedy       |  qo/2/dy      qo/1/dy      qo/1/dy
f75r.38    word  3 of 6   qokedy       qokedy       qokeedy      |  qo/1/dy      qo/1/dy      qo/2/dy
f76r.52    word  2 of 9   qokedy       qokeedy      qokedy       |  qo/1/dy      qo/2/dy      qo/1/dy
f77r.21    word  3 of 8   qokeedy      qokedy       qokeey       |  qo/2/dy      qo/1/dy      qo/2/y
f77r.42    word  3 of 8   qokeedy      qokeedy      qokeey       |  qo/2/dy      qo/2/dy      qo/2/y
f78r.24    word  1 of 5   qokeedy      kedy         qokeey       |  qo/2/dy      -/1/dy       qo/2/y
f78r.24    word  2 of 5   kedy         qokeey       qokedy       |  -/1/dy       qo/2/y       qo/1/dy
f79v.14    word  1 of 8   qokeey       qokedy       okeey        |  qo/2/y       qo/1/dy      o/2/y
f79v.19    word  5 of 10  qokedy       qokedy       qokedy       |  qo/1/dy      qo/1/dy      qo/1/dy
f81v.11    word  2 of 11  qokeey       okeey        oky          |  qo/2/y       o/2/y        o/-/y
f81v.11    word  3 of 11  okeey        oky          ykeey        |  o/2/y        o/-/y        y/2/y
f81v.11    word  4 of 11  oky          ykeey        qoky         |  o/-/y        y/2/y        qo/-/y
f81v.11    word  5 of 11  ykeey        qoky         oky          |  y/2/y        qo/-/y       o/-/y
f83r.30    word  2 of 5   okeedy       qokeedy      qoky         |  o/2/dy       qo/2/dy      qo/-/y
f84r.15    word  4 of 12  qokedy       qokeedy      qokedy       |  qo/1/dy      qo/2/dy      qo/1/dy
f84r.22    word  6 of 13  qokedy       qokeedy      qokeedy      |  qo/1/dy      qo/2/dy      qo/2/dy
f84v.7     word  3 of 7   kedy         okedy        qoky         |  -/1/dy       o/1/dy       qo/-/y
f84v.8     word  1 of 6   qokedy       okedy        qokeedy      |  qo/1/dy      o/1/dy       qo/2/dy
f84v.8     word  2 of 6   okedy        qokeedy      okeedy       |  o/1/dy       qo/2/dy      o/2/dy
f84v.14    word  6 of 13  okedy        okedy        qokedy       |  o/1/dy       o/1/dy       qo/1/dy
f103r.4    word  2 of 9   qokedy       okedy        qokeey       |  qo/1/dy      o/1/dy       qo/2/y
f103r.4    word  3 of 9   okedy        qokeey       okey         |  o/1/dy       qo/2/y       o/1/y
f103r.17   word  3 of 10  qokey        keedy        qokeey       |  qo/1/y       -/2/dy       qo/2/y
f103r.36   word  3 of 8   okeedy       qokeedy      qokeey       |  o/2/dy       qo/2/dy      qo/2/y
f104v.44   word  5 of 8   okeeey       qokeeey      okeey        |  o/3/y        qo/3/y       o/2/y
f104v.44   word  6 of 8   qokeeey      okeey        okeey        |  qo/3/y       o/2/y        o/2/y
f106v.43   word  2 of 12  okeey        qokeedy      okeey        |  o/2/y        qo/2/dy      o/2/y
f107v.47   word  5 of 11  qokey        qokey        qokeey       |  qo/1/y       qo/1/y       qo/2/y
f108r.6    word  4 of 13  qokeey       qokeey       qokeedy      |  qo/2/y       qo/2/y       qo/2/dy
f108r.42   word  1 of 10  okeey        qokeey       qokeedy      |  o/2/y        qo/2/y       qo/2/dy
f108r.42   word  2 of 10  qokeey       qokeedy      qokeey       |  qo/2/y       qo/2/dy      qo/2/y
f108r.48   word  9 of 12  qokedy       qokeedy      qokeedy      |  qo/1/dy      qo/2/dy      qo/2/dy
f108v.8    word  4 of 10  qokeedy      okeedy       okeedy       |  qo/2/dy      o/2/dy       o/2/dy
f108v.13   word  3 of 11  qokeey       qokeedy      qokeey       |  qo/2/y       qo/2/dy      qo/2/y
f108v.40   word  3 of 10  qokeedy      qokeedy      qokeedy      |  qo/2/dy      qo/2/dy      qo/2/dy
f108v.42   word  6 of 10  qokeedy      okeedy       qokey        |  qo/2/dy      o/2/dy       qo/1/y
f108v.42   word  7 of 10  okeedy       qokey        qokeedy      |  o/2/dy       qo/1/y       qo/2/dy
f108v.45   word  6 of 11  qokeedy      qokeedy      qokey        |  qo/2/dy      qo/2/dy      qo/1/y
f111r.20   word  8 of 14  okeedy       qokeedy      okeey        |  o/2/dy       qo/2/dy      o/2/y
f111v.9    word  8 of 12  okeey        qokeey       qokey        |  o/2/y        qo/2/y       qo/1/y
f112r.19   word  9 of 12  qokey        qokeey       qoky         |  qo/1/y       qo/2/y       qo/-/y
f112r.37   word  4 of 10  okedy        okeey        okeedy       |  o/1/dy       o/2/y        o/2/dy
f112v.4    word  5 of 9   qokeedy      okeey        qokeedy      |  qo/2/dy      o/2/y        qo/2/dy
f112v.4    word  6 of 9   okeey        qokeedy      qoky         |  o/2/y        qo/2/dy      qo/-/y
f112v.28   word  7 of 11  ykeey        qokeeey      ykeey        |  y/2/y        qo/3/y       y/2/y
f112v.33   word  3 of 10  okeedy       qokedy       qokeedy      |  o/2/dy       qo/1/dy      qo/2/dy
```

By eye: the ending holds within a site (`dy` or `y` across the whole triple, f81v.11, f75r.13), between sites not; no spelling returns more than three times.

**Five longest sequences of stems that stand in at least two lines in the book** (all pages of paragraph text, 35,050 words; the longest has 5 stems, there are seven such, the first five as the code found them are listed):

```
1. `k ain` | `sh y` | `k ain` | `ch y` | `k o l`
   f80v.12    kain     shey     qokain   chedy    qokol     |  -/-/ain    -/1/y    qo/-/ain   -/1/dy   qo/-/-
   f95r1.2    qokaiin  shdy     qokaiin  chdy     kol       |  qo/-/aiin  -/-/dy   qo/-/aiin  -/-/dy   -/-/-
2. `t y` | `k y` | `ch y` | `k y` | `k y`
   f111v.5    otedy    qokedy   chedy    qokeey   qokeedy   |  o/1/dy     qo/1/dy  -/1/dy     qo/2/y   qo/2/dy
   f112v.16   qoteedy  qokey    chedy    qokeey   qokeey    |  qo/2/dy    qo/1/y   -/1/dy     qo/2/y   qo/2/y
3. `sh y` | `k y` | `k y` | `k y` | `ch y`
   f77r.21    shedy    qokeedy  qokedy   qokeey   chedy     |  -/1/dy     qo/2/dy  qo/1/dy    qo/2/y   -/1/dy
   f84r.15    shedy    qokedy   qokeedy  qokedy   chedy     |  -/1/dy     qo/1/dy  qo/2/dy    qo/1/dy  -/1/dy
   f84r.22    shedy    qokedy   qokeedy  qokeedy  chedy     |  -/1/dy     qo/1/dy  qo/2/dy    qo/2/dy  -/1/dy
4. `ch y` | `k y` | `k y` | `k y` | `sh y`
   f103r.36   chedy    okeedy   qokeedy  qokeey   shdy      |  -/1/dy     o/2/dy   qo/2/dy    qo/2/y   -/-/dy
   f106v.43   chedy    okeey    qokeedy  okeey    sheey     |  -/1/dy     o/2/y    qo/2/dy    o/2/y    -/2/y
5. `ch y` | `k y` | `k y` | `k y` | `k y`
   f103r.4    ychedy   qokedy   okedy    qokeey   okey      |  y/1/dy     qo/1/dy  o/1/dy     qo/2/y   o/1/y
   f104v.44   chey     okeeey   qokeeey  okeey    okeey     |  -/1/y      o/3/y    qo/3/y     o/2/y    o/2/y
```

A book of 35,050 words has no sequence of six stems that would return in another line. Quintuples of stems return seven and none with the same words; quadruples 80 and with the same words one. The nearest are two lines of the same page, f84r.15 and f84r.22: five stems, four words the same, the fourth differs (`qokedy` against `qokeedy`).

## Limits

- **The word of the gate (H2) and the reading in substance (seam) differ.** The registered stricter null held the seam only from the left. Null n was written in advance as a row on the side, null x only after looking; x is a single test with its own check on planted texts (10 of each), not a second registration.
- **The main variant stands on the edge:** p 0.008 at a threshold of 0.01 and a smallest possible p of 0.002; the excess at N3 is +0.0005. Hands separately do not reach the threshold.
- **Strength against repeated text:** the registered test on triples sees 10 % copied sites of repeated triples (19 of 20), 5 % not; the split null x sees 10 % in 7 of 10 and 20 % in 10 of 10 (on hand 2; B has 3× more pairs of sites). A repeated text at fewer than about a tenth of the sites of repeated triples is not excluded.
- **H2 with words that do not repeat the test does not see:** if the plaintext did not repeat phrases, or if the same piece of the message could be written in several ways (homophones), edits would not return even under H2. What is excluded is the reading "the same piece of the message always gives the same stem and edit and the text repeats like a language".
- The planted H2 has the frequencies of Latin pieces, not of the manuscript (the vocabulary is from hand 2, the order of frequencies from Latin); it repeats fewer sequences of stems than the manuscript.
- Null s moves 29 % of positions of pairs and 51 % of positions of triples, null x similarly; what cannot be moved stays in the null as in the text. "Nothing above the null" holds for that part of the positions.
- "Chance" at the counts is words dealt over the whole unit; it holds the vocabulary of the page and section in place, so 4.5× is an upper estimate of what is above the vocabulary of the page.
- Excluded sequences of only stems with a single edit: in B 136 different pairs of stems (3,895 pairs of sites) and 14 triples (36).
- Hand 3 has 31 pairs of sites of triples between quires, the comparison of quires stands on hand 2 and on B together.
- Except for the pages he read himself (named in the first line of each output), the text is ZL.
- Time on one core: counts 0.4 minutes, parts of the check 8, 9.5, 14 and 10.5 minutes, manuscript 6.5, on the side 2, example a few seconds, post hoc 9; together 1.0 core-hours, with the first registration 1.9. In the first registration the third part of the check ran by mistake twice concurrently (the second copy wrote only outside the repo).

## Where it breaks and a hypothesis

The agreement of edits breaks at the edge of a word: the left half of the edit (the prefix) goes with the stem of the word before, the right (runs of `e`, ending) with the stem of the word after, and nothing holds the sequence as a whole.

> ?? Builder's hypothesis (not measured): "stem and edit" cuts the word wrongly. The prefix and the ending are not two components of one choice per word, but two halves of two different seams; the unit is the seam (the ending and run of `e` of a word with the prefix of the word after it) and between two seams stands the stem. Test: take the seam as one symbol (runs of `e` and ending of a word, prefix of the next), condition it on the pair of stems around it and ask how many bits remain in it and whether on repeated pairs of stems the seam returns, not the word; the table of the seam in the alphabet of the wheel (I145) is ready for this.

## How to run it

From `data/`; `phrase_common.py` takes stem and edit from `edit_common.py` and `stem_common.py` and that takes nulls from `order_common.py`, so four workbench folders must be in `PYTHONPATH`:

```
cd data
export PYTHONPATH=../scripts:../workbench/b0/2026-11-25_poradi:../workbench/b0/2026-12-04_kmen:../workbench/b0/2026-12-04_uprava:../workbench/b0/2026-12-04_fraze OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
timeout -s KILL 300 ~/voynich_venv/bin/python3 -m pytest ../workbench/b0/2026-12-04_fraze/test_phrase_common.py -q
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_fraze/phrase_runs.py --part counts > results/2026-12-04_repeated_stem_runs/counts_run.txt
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_fraze/phrase_runs.py --part plants-1 > results/2026-12-04_repeated_stem_runs/plants_1_run.txt
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_fraze/phrase_runs.py --part plants-2 > results/2026-12-04_repeated_stem_runs/plants_2_run.txt
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_fraze/phrase_runs.py --part plants-3 > results/2026-12-04_repeated_stem_runs/plants_3_run.txt
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_fraze/phrase_runs.py --part plants-4 > results/2026-12-04_repeated_stem_runs/plants_4_run.txt
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_fraze/phrase_runs.py --part manuscript > results/2026-12-04_repeated_stem_runs/manuscript_run.txt
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_fraze/phrase_runs.py --part beside > results/2026-12-04_repeated_stem_runs/beside_run.txt
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_fraze/phrase_show.py > results/2026-12-04_repeated_stem_runs/show_run.txt
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_fraze/phrase_split.py > results/2026-12-04_repeated_stem_runs/split_post_hoc_run.txt
```

The parts of `phrase_runs.py` go in this order and one at a time: each loads the rows of the earlier parts of the check from `rows_plants-*.json` and rejects them if they have another registration. `first_plants_*_run.txt` are the outputs of the first registration (only planted texts), they can no longer be produced with today's code.
