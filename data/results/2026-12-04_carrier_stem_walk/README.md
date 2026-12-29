# 2026-12-04 carrier_stem_walk

```toml
name = "carrier_stem_walk"
date = 2026-12-04
what = "Gate before building the procedure \"carrier stem and edit\": do the stems of consecutive words of a line go along neighbouring items of one ring of wheel f57v?"
question = "Among pairs of consecutive words of a line that both have the stem of some item of the ring, are there more pairs that stand on the same item or go one item further than on a wheel with the same items elsewhere?"
measure = "The stem of a word and of an item of the wheel by one rule in four levels (N1 prefix `qo` / `o` / `y` before a gallows or `ch` / `sh` away; N2 in addition a run of `e` = one `e`; N3 in addition `f` = `p`, `aiin` = `ain`, ending `-edy` / `-dy` → `y`; N4 in addition `-ey` → `y`). For a word the set of items of the ring with the same stem; for a pair of consecutive words of a line that both have an item, the nearest step. Value = share of pairs that stand or go one item with the reading direction of the ring (and the same against the direction). On the side: the step of one alone, the step in ±1 and ±2, the longest run in a line."
null = "With the same code: (a) wheel dealt as `matched` (`box.wheel.dealt_items`), 9,999 draws; (b) items of the ring in random order, 9,999 draws; (c) words shuffled within the line, 200 draws. The verdict against (a) and (b); both keep the word sets, and so every pair that stands."
control = "`box.control`, registration before measuring the manuscript (sha256 of the rule in `walk_run.txt`). Planted texts of the shape of f66r and of the shape of the other lines of B, written from ring 3: the finger stands (0.3) or goes one item further, the line begins on a random item, the item gets a prefix, counts of `e` and an ending in the frequencies of B, 5 % of the words are a book word instead. PASSED: walk in all the words found in 20 of 20 in both shapes, in half of the words 20 of 20, in a third of the words 20 of 20; random items 0 of 80."
script = "workbench/b0/2026-12-04_kmen/stem_common.py (stem, match, step, nulls, walk in a line, planted text), stem_walk.py (registration, check, manuscript, gate, tables), stem_beside.py (side variants without a verdict), stem_show.py (example on words), test_stem_common.py, stem_slope.py (follow-up test A: slope along the line), stem_divider.py (follow-up test B: `daiin` as a divider), stem_language_a.py (follow-up test C: language A), test_stem_slope.py; from workbench/b0/2026-11-25_poradi/order_common.py nulls (a), (b) and p"
commit = "see git log"
verdict = "No (check passed): stems of consecutive words do not walk along neighbouring items of a ring, in none of the 72 variants. On f66r the test has no power (5 pairs)."
result = "After correction for 72 variants no unit passes (corrected p 1.000 everywhere). The best variant of all three units is ring 3, N4, AGAINST the reading direction: other lines of B 0.363 on 311 pairs, (a) 0.303 (p 0.049), (b) 0.297 (p 0.034); first lines of paragraphs of B 0.496 on 113 pairs, (a) 0.367 (p 0.015), (b) 0.362 (p 0.004); f66r 0.400 on 5 pairs. The planted walk gives 0.50 to 1.00 (medians 0.73 to 0.99). The longest walk in the whole book has 2 moves over 3 words."
facts = ["I411"]
files = ["probe_run.txt", "walk_run.txt", "beside_run.txt", "show_run.txt", "slope_probe_run.txt", "slope_run.txt", "divider_probe_run.txt", "divider_run.txt", "language_a_probe_run.txt", "language_a_run.txt"]
data_in_git = true
filled = "builder (worktree kmen_1204), 4 Dec 2026"
```

**The hypothesis "carrier stem and edit".** The scribe goes along the items of one ring of the wheel, item by item. The item gives the base of the word; the letter of the plaintext determines how the base is edited (prefix, number of `e`, ending). Babble is the same item edited twice: the finger stands. A wheel dealt at random writes the same words (I373), it just cannot write their ORDER. That is why the order is measured.

**Result:** Ne. The check passed (planted walk 20 of 20, even in a third of the words 20 of 20; random items 0 of 80) and none of the 72 variants passes the verdict. Pairs of consecutive words with the stem of an item stand or go one item with the direction in 6 to 40 % of cases (other lines of B), the same as on the dealt wheel; the planted walk gives a median of 73 to 99 %. On f66r the test has only 5 pairs in the manuscript and says nothing.

## Rules of the stem (written before measuring)

On the units of `box.sources` (`ch`, `sh` signs of the wheel, a gallows bench one unit). The items of the wheel are normalized by the same rule.

| level | rule | `otey` | `oteedy` | `ofchey` | `opchedy` | `daiin` |
|---|---|---|---|---|---|---|
| N1 | prefix away, once: `q o` before a gallows (`t k p f`) or `ch` / `sh`, otherwise `o` or `y` before it | `t e y` | `t e e d y` | `f ch e y` | `p ch e d y` | `d aiin` |
| N2 | N1 + a run of `e` is one `e` | `t e y` | `t e d y` | `f ch e y` | `p ch e d y` | `d aiin` |
| N3 | N2 + `f` = `p`, last `aiin` = `ain`, ending `e d y`, otherwise `d y`, is `y` (if at least one unit remains before it) | `t e y` | `t y` | `p ch e y` | `p ch y` | `d ain` |
| N4 | N3 + ending `e y` is `y` | `t y` | `t y` | `p ch y` | `p ch y` | `d ain` |

- **N4 is an added level.** N3 as given leaves `otey` and `oteedy` apart (`t e y` against `t y`), so it does not join even the places from which the hypothesis arose. Written into the registration before looking at the manuscript; the family thus has four levels.
- The first word of a paragraph that begins with a gallows is read both ways, as written and without it (`pdaiin` = `p d aiin` or `d aiin`).
- Match = the same stem. Place = the order of the item along the ring including one-sign marks. If a word has several items, the nearest pair is taken (the same in the nulls).

## Family and verdict in advance

72 variants: 3 units (f66r, other lines of B, first lines of paragraphs of B) × rings 1, 3, 4 × N1 to N4 × 2 directions; exact match, every item is a place. p is multiplied by 72. "The walk is" when f66r or the other lines of B pass (corrected p ≤ 0.01 against both (a) and (b)) and the best variant is above the mean of both nulls on at least 3 of 5 other pages; "only first lines" when only the first lines pass; otherwise "ne", if the check reaches; "nerozhodnuto" when the check fails.

Outside the verdict, description only: the middle (the dealt wheel does not deal it), loose match (the stem of the item is the beginning of the stem of the word or the reverse, at least 2 units), places counted only over word items.

The three lines from which the hypothesis arose (f66r.50, f86v5.7, f108v.20) are left out of all the units and stand separately below. All three are first lines of a paragraph.

## Text and sources

- f66r: paper transcription (`box.sources.f66r.lines("paper")`), 31 lines without line 50, 278 words.
- B: the whole of language B (`box.sources.pages(language="B")`), text of paragraphs; other lines 1,990 lines and 18,302 words, first lines of paragraphs 485 lines and 4,848 words. f66r has his reading in B (`remotefox/cteni`), the other pages ZL.
- Other pages: f85r1, f58r, f49v his reading; f80r and f85r2 ZL.

## Check (`probe_run.txt`, again in `walk_run.txt`)

| planted text | shape of f66r: found, value, pairs | shape of the other lines of B: found, value, pairs |
|---|---|---|
| walk in all the words | 20 of 20; 0.993; 144 | 20 of 20; 0.992; 9,317 |
| walk in half of the words | 20 of 20; 0.877; 45 | 20 of 20; 0.851; 2,742 |
| walk in a third of the words | 20 of 20; 0.750; 24 | 20 of 20; 0.735; 1,433 |
| random items | 0 of 20; 0.257; 33 | 0 of 20; 0.271; 1,976 |
| random items in a third of the words | 0 of 20; 0.153; 29 | 0 of 20; 0.239; 407 |

Values and numbers of pairs are medians. Null (a) for the planted walk 0.34 to 0.45. The output of `box.control` ends with the word `weak`: a box without a declared strength gives no "ne"; the gate written into the registration gives NE.

## Manuscript (`walk_run.txt`)

Main measure (stands or one), exact match, every item a place. In a cell the value, then the mean of the null (p).

**Other lines of B**

| ring, level | words with an item | pairs | with the direction | (a) | (b) | (c) | against the direction | (a) | (b) | (c) |
|---|---|---|---|---|---|---|---|---|---|---|
| 1, N1 | 2,203 | 281 | 0.270 | 0.242 (0.145) | 0.240 (0.120) | 0.207 (0.015) | 0.246 | 0.249 (0.458) | 0.241 (0.354) | 0.208 (0.045) |
| 1, N2 | 2,398 | 334 | 0.311 | 0.297 (0.278) | 0.296 (0.249) | 0.235 (0.005) | 0.293 | 0.304 (0.614) | 0.297 (0.516) | 0.236 (0.020) |
| 1, N3 | 2,880 | 447 | 0.304 | 0.307 (0.521) | 0.300 (0.406) | 0.229 (0.005) | 0.293 | 0.311 (0.756) | 0.300 (0.610) | 0.228 (0.005) |
| 1, N4 | 3,856 | 879 | 0.404 | 0.438 (0.755) | 0.428 (0.681) | 0.323 (0.005) | 0.407 | 0.440 (0.733) | 0.428 (0.606) | 0.323 (0.005) |
| 3, N1 | 1,393 | 128 | 0.062 | 0.100 (0.865) | 0.090 (0.771) | 0.268 (1.000) | 0.172 | 0.100 (0.098) | 0.090 (0.063) | 0.269 (1.000) |
| 3, N2 | 1,560 | 160 | 0.113 | 0.142 (0.856) | 0.134 (0.731) | 0.267 (1.000) | 0.206 | 0.143 (0.079) | 0.134 (0.055) | 0.268 (0.975) |
| 3, N3 | 1,778 | 198 | 0.141 | 0.153 (0.594) | 0.148 (0.487) | 0.283 (1.000) | 0.207 | 0.154 (0.081) | 0.147 (0.056) | 0.285 (1.000) |
| 3, N4 | 2,333 | 311 | 0.322 | 0.303 (0.241) | 0.297 (0.133) | 0.351 (0.896) | **0.363** | 0.303 (0.049) | 0.297 (0.034) | 0.348 (0.254) |
| 4, N1 | 1,092 | 149 | 0.134 | 0.158 (0.551) | 0.164 (0.571) | 0.279 (1.000) | 0.221 | 0.155 (0.162) | 0.163 (0.203) | 0.281 (0.910) |
| 4, N2 | 1,132 | 152 | 0.132 | 0.156 (0.559) | 0.163 (0.582) | 0.263 (1.000) | 0.217 | 0.156 (0.171) | 0.161 (0.206) | 0.261 (0.851) |
| 4, N3 | 1,220 | 182 | 0.121 | 0.147 (0.575) | 0.157 (0.607) | 0.253 (1.000) | 0.192 | 0.148 (0.194) | 0.155 (0.244) | 0.254 (0.960) |
| 4, N4 | 1,230 | 184 | 0.120 | 0.146 (0.575) | 0.155 (0.609) | 0.252 (1.000) | 0.190 | 0.147 (0.194) | 0.154 (0.245) | 0.252 (0.925) |
| middle, N1 to N4 | 11 to 18 | 0 | | | | | | | | |

**First lines of paragraphs of B**

| ring, level | words with an item | pairs | with the direction | (a) | (b) | (c) | against the direction | (a) | (b) | (c) |
|---|---|---|---|---|---|---|---|---|---|---|
| 1, N1 | 391 | 47 | 0.234 | 0.222 (0.401) | 0.223 (0.426) | 0.203 (0.313) | 0.191 | 0.231 (1.000) | 0.223 (1.000) | 0.203 (0.592) |
| 1, N2 | 426 | 57 | 0.246 | 0.245 (0.525) | 0.246 (0.550) | 0.205 (0.259) | 0.228 | 0.252 (0.855) | 0.245 (0.828) | 0.202 (0.338) |
| 1, N3 | 576 | 84 | 0.286 | 0.290 (0.571) | 0.284 (0.480) | 0.212 (0.035) | 0.262 | 0.294 (0.947) | 0.283 (0.907) | 0.210 (0.114) |
| 1, N4 | 765 | 158 | 0.405 | 0.443 (0.766) | 0.433 (0.730) | 0.300 (0.005) | 0.392 | 0.444 (0.983) | 0.433 (0.971) | 0.300 (0.010) |
| 3, N1 | 263 | 14 | 0.000 | 0.033 (1.000) | 0.040 (1.000) | 0.199 (1.000) | 0.071 | 0.076 (0.703) | 0.039 (0.394) | 0.191 (0.915) |
| 3, N2 | 306 | 20 | 0.050 | 0.095 (1.000) | 0.088 (1.000) | 0.188 (0.960) | 0.150 | 0.116 (0.361) | 0.087 (0.164) | 0.185 (0.687) |
| 3, N3 | 375 | 30 | 0.100 | 0.088 (0.472) | 0.073 (0.317) | 0.187 (0.896) | 0.167 | 0.090 (0.101) | 0.073 (0.053) | 0.191 (0.642) |
| 3, N4 | 699 | 113 | 0.389 | 0.376 (0.298) | 0.362 (0.137) | 0.344 (0.169) | **0.496** | 0.367 (0.015) | 0.362 (0.004) | 0.343 (0.005) |
| 4, N1 | 212 | 21 | 0.095 | 0.156 (1.000) | 0.175 (1.000) | 0.205 (0.796) | 0.143 | 0.157 (0.662) | 0.174 (0.729) | 0.199 (0.692) |
| 4, N2 | 226 | 23 | 0.087 | 0.164 (1.000) | 0.162 (1.000) | 0.186 (0.836) | 0.130 | 0.165 (0.859) | 0.161 (0.744) | 0.181 (0.716) |
| 4, N3 | 244 | 25 | 0.080 | 0.156 (1.000) | 0.156 (1.000) | 0.176 (0.841) | 0.120 | 0.157 (0.859) | 0.155 (0.744) | 0.182 (0.741) |
| 4, N4 | 245 | 25 | 0.080 | 0.156 (1.000) | 0.156 (1.000) | 0.180 (0.861) | 0.120 | 0.157 (0.859) | 0.155 (0.744) | 0.176 (0.736) |

**f66r** (without line 50): ring 1 has 2 pairs at N1 to N3 and 6 at N4, ring 3 has 4 and 5, ring 4 and the middle none. The best variant ring 3, N4, against the direction: 0.400 (2 of 5), (a) 0.218 (p 0.088), (b) 0.240 (p 0.184), (c) 0.220 (p 0.271). With the direction one further: no pair on any ring.

**Other pages** (ring 3, N4, against the direction, so the best variant): f80r 0.571 on 7 pairs, above both nulls; f85r1 0.286 on 7, below; f85r2 1 pair, f58r 3, f49v 1, none above. The plus/minus sign holds on 1 of 5.

**By hands** (ring 3, N4, against the direction; the step of one against the direction alone, value / (a) / (b)): hand 2 other lines 0.101 / 0.039 / 0.031, first lines 0.125 / 0.026 / 0.026; hand 3 other 0.092 / 0.041 / 0.036, first 0.162 / 0.034 / 0.026; hand 5 other 0.091 / 0.027 / 0.033 on 11 pairs. The main measure nowhere under p 0.01 against both nulls (lowest hand 3, first lines: 0.017 and 0.005).

**Side variants** (`beside_run.txt`, 999 draws, without a verdict): loose match and places only over word items give the same at the same place (ring 3, N4, first lines against the direction: 0.366 against 0.281 and 0.276; 0.556 against 0.437 and 0.422); elsewhere nothing under 0.05 against both nulls.

**Null (c)** on rings 3 and 4 lies ABOVE the value (other lines, ring 3, N1: 0.062 against 0.268): two neighbouring words with the stem of an item of ring 3 have the same stem more rarely than two words of a line taken at random. On ring 1 it is the other way round (it stands more often). The verdict does not stand on (c).

## Where it breaks (`show_run.txt`, description without registration)

**The longest walk in the whole book has 2 moves over 3 words.** Lines with a walk of 2 moves number 3 in the book across all rings and both directions (N2, N3) and 7 (N4); with 3 moves none. The column "null (b)" = how many lines of the book have a walk at least as large on a ring in random order (mean; in brackets the share of wheels with at least one).

The ten largest at **N4** (edit = prefix / runs of `e` / ending):

| line | ring, direction | words → items | edits | moves / words | book | null (b) |
|---|---|---|---|---|---|---|
| f107v.14 | 1, with | `qokar qokal qokal` → 39:`qokar` 40:`okal` 41:`okal` | qo/–/–, qo/–/–, qo/–/– | 2 / 3 | 1 | 0.43 (0.22) |
| f66r.50 (starting place) | 3, with | `pdaiin oteedy opchedy` → 0:`daiin` 1:`otey` 2:`ofchey` | –/–/aiin, o/2/eedy, o/1/edy | 2 / 3 | 2 | 0.17 (0.15) |
| f86v5.7 (starting place) | 3, with | `pdaiin qoteedy opchey` → 0, 1, 2 | –/–/aiin, qo/2/eedy, o/1/ey | 2 / 3 | 2 | 0.17 (0.15) |
| f10v.1 | 3, against | `pcheey qoty daiin` → 2:`ofchey` 1:`otey` 0:`daiin` | –/2/eey, qo/–/y, –/–/aiin | 2 / 3 | 2 | 0.13 (0.11) |
| f86v5.33 | 3, against | `qopcheey oty daiin` → 2, 1, 0 | qo/2/eey, o/–/y, –/–/aiin | 2 / 3 | 2 | 0.13 (0.11) |
| f13v.4 | 4, against | `o l s` → 0:`o` 35:`l` 34:`s` | marks | 2 / 3 | 2 | 0.32 (0.20) |
| f67r1.4 | 4, against | `s o ar` → 20:`s` 19:`o` 18:`ar` | marks | 2 / 3 | 2 | 0.32 (0.20) |
| f26v.5 | 3, with | `qotedy qotedy opchedy ofchy` → 1, 1, 2, 2 | qo/1/edy, qo/1/edy, o/1/edy, o/–/y | 1 / 4 | 3 | 0.20 (0.17) |
| f39r.13 | 1, with | `otedy tedy s` → 21:`yty` 21 22:`s` | o/1/edy, –/1/edy, – | 1 / 3 | 2 | 9.39 (0.89) |
| f40v.16 | 1, against | `qoky kedy r` → 37:`okeey` 37 36:`r` | qo/–/y, –/1/edy, – | 1 / 3 | 1 | 9.85 (0.93) |

At **N2** and **N3** only f107v.14, f13v.4 and f67r1.4 (2 moves) remain of these; further f56v.2 `qoteeey qoteey daiin` (ring 3 against the direction, 1:`otey` 1 0:`daiin`, edits qo/3/eeey, qo/2/eey, –/–/aiin; null 0.46 at N2), at N3 in addition f84r.35 `daiin dain otey` (0, 0, 1 with the direction; null 0.83), f95v1.10 `k chedain chedaiin` (16:`k` 15:`chedaiin` 15; null 0.89) and f39r.13. The rest of the ten are two-word walks along the marks of ring 1, `o l` (43:`o` 44:`l`) and `s y` (22:`s` 23:`y`); a walk of at least one move has 42 lines of the book on ring 1 with the direction at N2, null (b) 22.4.

**What the step of one on ring 3 stands on** (N4, section NEIGHBOURS):

| pair of items | other lines of B, in order / reversed | first lines of B, in order / reversed |
|---|---|---|
| 0:`daiin` → 1:`otey` | 10 / 9 | 1 / 3 |
| 1:`otey` → 2:`ofchey` | 5 / 6 | 4 / 14 |
| 8:`o` → 7:`l` (written separately `o l`) | 0 / 12 | 0 / 1 |
| other neighbours together | 3 / 4 | 1 / 0 |

Of the 49 steps of one in the other lines, 30 lie in the triple `daiin · otey · ofchey` (items 0, 1, 2 from zero) and the text writes it in both orders equally often; 12 are the separately written `o l`. In the first lines it is 22 of 24, with a preponderance of `op…` before `ot…` (14 against 4: `opchedy otedy`, `ypchedy teedy`, `opcheey oty`). The fourth item `shes` after the triple follows nowhere.

### Three starting places (left out of the test)

- **f66r.50** `pdaiin oteedy opchedy chap chefchy shddy ypches cholpchd okedals`: at N1 to N3 only `pdaiin` has an item of ring 3; at N4 the walk goes 0:`daiin` → 1:`otey` → 2:`ofchey` and breaks at the fourth word `chap` (no other word of the line has an item of ring 3).
- **f86v5.7** `pdaiin qoteedy opchey qopor otol kshdy qopcheey shdar fchcfhy`: the same, at N4 three words, breaks at `qopor`; `qopcheey` four words on has the stem `ofchey` again.
- **f108v.20** `polkeedal sheo kchey lotedaiin otedy opchedaiin otshedy qotey r aiin ol`: no walk at any level. `lotedaiin` and `opchedaiin` have no stem of an item (the ending `-daiin` on the stem `ot` / `opch` is joined by no level); `otedy` and `qotey` stand on 1:`otey`, but are not next to each other. The first word `polkeedal` without `p` is exactly the inscription of the middle `olkeedal`.

### How many edits of the same carrier f66r writes (ring 3, N4, all lines)

| item | words | different edits | edits |
|---|---|---|---|
| 0 / 26 `daiin` | 8 | 1 | –/–/aiin (`daiin`, `pdaiin`) |
| 1 `otey` | 7 | 6 | o/2/eedy ×2, qo/1/edy, qo/1/ey, qo/–/y, o/1/ey, o/2/eey |
| 2 `ofchey` | 3 | 3 | o/1/edy (`opchedy`), qo/–/y (`qopchy`), –/1/edy (`pchedy`) |
| 24 `dal` | 3 | 1 | unchanged |
| 3 `shes`, 9 `lkeeol`, 17 `chety`, 23 `kedar`, 27 `aiin`, 28 `otal`, marks 7 `l`, 14 `y`, 22 `sh` | 1 each | 1 | `shes`, `lkeol` (–/1/–), `chety`, `qokeedar` (qo/2/–), `aiin`, `qotal` (qo/–/–) |

30 of the 287 words of f66r have the stem of some item of ring 3 at N4 (38 word–item matches, `daiin` stands on two items). Several edits of the same carrier are written only by `otey` and `ofchey`; `daiin` and `dal` are always written the same.

> ?? Builder's hypothesis (not measured): the beginning of ring 3 from zero, `daiin · otey · ofchey`, is not the path of a finger but a triple of the three most frequent stems of B side by side, between which the text passes in both directions and goes no further. I404 found the same on ring 1 (`daram · qokar · okal`, all 16 short steps) and here f107v.14 (`qokar qokal qokal`). The letter would then be carried by the choice within the triple and by the edit, not by a progress along the ring. Test: the sum of the frequencies of the stems in the best window of three neighbouring items against the dealt wheel, on each ring; and whether the first lines of paragraphs write `op…` before `ot…` also outside words with the stem of an item.

**Limits:**
- On f66r only 2 to 6 pairs have an item of the same ring in two neighbouring words; a planted text with a walk in a third of the words has 17 to 33. On f66r the test in the manuscript has no strength, "ne" stands on B.
- The planted text edits an item only as far as the levels can return it (prefix, run of `e`, ending within the class `-y` or `-aiin`). An edit that changes the class of the ending (`otey` → `otedaiin`) or inserts a sign inside, the measure does not see; f108v.20 is such a line.
- The planted text has 5 % of local errors and is written only from ring 3 with the reading direction.
- For a text from random items of the size of B the value is slightly above the nulls (median 0.271 against 0.233; smallest corrected p among 80 texts 0.014): on a large text (a) and (b) also measure how unusual the real order of the marks on the wheel is, not only the order of the words. The threshold was not crossed.
- p against (a) and (b) has a floor of 0.0001 (9,999 draws); after multiplying by 72 the floor is 0.0072.
- N4 and the reading of the first word of a paragraph with a gallows both with and without it are choices of the builder, written before measuring. A prefix is not cut off before a bench and `q` alone is not a prefix.
- The middle has the pair zero; null (a) does not deal it.
- f80r, f85r2 and all pages of B except f66r are ZL.
- The example, the breakdown into neighbours and the table of edits are a description after looking; the hypothesis from them is not measured.

**Files:** `probe_run.txt` (probe of strength, only planted texts, before the manuscript), `walk_run.txt` (registration, check, manuscript, gate, tables of all units, pages and hands), `beside_run.txt` (loose match and places only over word items), `show_run.txt` (the largest walks of the book, longest runs, neighbours, three starting places, edits on f66r).

## Follow-up tests (4 Dec 2026, each with its own registration before the run)

The numbers above do not change. Both tests stand on N4, ring 3 and on B without the three starting lines.

### A. Is "`op…` before `ot…`" in the first lines the wheel, or a slope along the line? (`slope_probe_run.txt`, `slope_run.txt`)

Class of a word = its first gallows, a bench by its sign (`cph` is `p`): `p`/`f`, or `t`. Verdict in advance: "slope along the line" when the exact test (1) gives p > 0.1 or null (3) p > 0.05; "more than slope" when both p < 0.01; otherwise nerozhodnuto.

**Result A: nerozhodnuto (check passed).** Exact test p 0.054, position-holding null p 0.003: the preponderance of `op…` before `ot…` is greater than the slope gives, but 18 pairs do not suffice for the registered threshold.

| | pairs with the stems `ofchey` / `otey`: `p`/`f` first / `t` first | other pairs `p`/`f` with `t` | exact test (one-sided) |
|---|---|---|---|
| first lines of B | 14 / 4 (0.778) | 142 / 113 (0.557) | p 0.054 |
| first lines, hand 2 | 3 / 1 (0.750) | 45 / 32 (0.584) | p 0.460 |
| first lines, hand 3 | 9 / 3 (0.750) | 89 / 72 (0.553) | p 0.152 |
| other lines of B | 6 / 5 (0.545) | 37 / 38 (0.493) | p 0.500 |

- **(2) Position in the line** (0 first word, 1 last): in the first lines words with `p`/`f` 0.440 (1,037 words), with `t` 0.512 (894). Without the first word of the line 0.599 (762) against 0.593 (773): the whole slope is the first word of the line, inside the line `p`/`f` does not stand before `t`. In the other lines 0.479 against 0.531, without the first word 0.592 against 0.594.
- **(3) Step of one against the direction** (ring 3, N4), null = words shuffled only within thirds of the line, 1,000 draws: first lines 0.159 against 0.085 (p 0.003); hand 3 0.162 against 0.085 (p 0.008), hand 2 0.125 against 0.078 (p 0.125); other lines 0.100 against 0.090 (p 0.232).
- **Check** (20 texts of each, shape of the first lines of B, words from the first lines of B): a planted slope without a link to the items reports "more than slope" in 0 of 20 (in 20 of 20 "slope"); a slope and pairs from the wheel (after a word with the stem `ofchey` an edited `otey` with probability q) in 20 of 20 at q 0.5, 20 of 20 at q 0.25 and 11 of 20 at q 0.1.
- **Example** (18 pairs of first lines, `slope_run.txt`, section PAIRS): f46v.1 words 5 and 6 of 12 `opchedy ytedy`, f48v.7 words 3 and 4 of 11 `ypchedy otedy`, f76v.34 words 6 and 7 of 9 `opcheey oty`, f103v.30 words 5 and 6 of 10 `fchedy otedy`, f108r.5 words 10 and 11 of 12 `pchedy qotedy`; the other way round f43r.10 `qotedy yfchdy`, f103r.24 `oty opchedy`, f106v.11 `qotedy opchy`, f108r.21 `qotedy qopchedy`. None of the 18 pairs begins with the first word of a line.

**Limits A:** 18 pairs is fewer than a planted text has at q 0.1 (25 to 47), where the measure reports only in 11 of 20; test (1) at the real size has no strength. A planted slope has a share of 0.52 to 0.61 for the other pairs, the manuscript 0.557. The run was repeated after the first measurement without a change of the measure (the file was only reformatted, the registration says so; the numbers are the same). By hands and other lines are on the side, without a verdict.

### B. `daiin` as a divider? (`divider_probe_run.txt`, `divider_run.txt`)

Divider = a word with the item stem `daiin` or `aiin` (`daiin`, `dain`, `aiin`, `ain`). For each word of a line with a word on both sides the two neighbouring words are compared (a neighbour that is itself a divider is left out). Value = share of pairs of neighbours that differ when a divider stands in the middle, minus the same share when another word stands there. Null: positions of the dividers in the line redrawn (the same number per line), 1,000 draws, p upper. Registered measures: (1) edit = prefix, longest run of `e`, ending, all words; (3) first gallows (both neighbours must have it). Verdict in advance: "divides" when p < 0.01 and the check passes.

**Result B: does not divide, neither (1) nor (3) (check passed).** The edit changes across `daiin` more rarely than across another word (0.848 against 0.900, p upper 0.999), the gallows equally often (0.489 against 0.466, p 0.22).

| B, 882 dividers in 23,150 words | differ across a divider / across another word | pairs across a divider | difference | p upper | p lower |
|---|---|---|---|---|---|
| (1) edit | 0.848 / 0.900 | 673 | −0.051 | 0.999 | 0.002 |
| (3) gallows | 0.489 / 0.466 | 141 | +0.024 | 0.222 | 0.780 |
| run of `e` | 0.550 / 0.546 | 673 | +0.004 | 0.482 | 0.520 |
| prefix | 0.409 / 0.495 | 673 | −0.086 | 1.000 | 0.001 |
| ending | 0.626 / 0.756 | 673 | −0.130 | 1.000 | 0.001 |
| edit, both neighbours with the stem `otey` / `ofchey` | 1.000 / 0.802 | 2 | +0.198 | 0.383 | 0.852 |
| edit, other neighbours | 0.839 / 0.892 | 623 | −0.052 | 0.999 | 0.002 |

The gate line in the output has p 1.000 for (1) and 0.218 for (3) (another draw of the same null).

- **By hands and f66r** (edit; gallows): hand 2 −0.069 (p 0.995); −0.036 (p 0.697). Hand 3 −0.034 (p 0.959); +0.069 (p 0.084). Hand 5 −0.035; +0.138 on 7 pairs. f66r has 8 dividers and 3 pairs, says nothing.
- **Check** (20 texts of each, shape of B with the same number of dividers per line; word = prefix + gallows + run of `e` + ending, held from the previous word with probability 0.6): a change exactly at the divider in half of the occurrences found by both measures in 20 of 20, in a quarter in 20 of 20; dividers only scattered 0 of 20.
- **(2) What stands around** (B, shares; `divider_run.txt`, section SEAM):

| last unit of the word BEFORE | before `daiin` / `dain` (292) | before `aiin` / `ain` (461) | before another word in `d` (869) | before any word (20,675) |
|---|---|---|---|---|
| `y` | 0.582 | 0.046 | 0.601 | 0.454 |
| `al` | 0.096 | 0.017 | 0.099 | 0.058 |
| `l` | 0.092 | 0.065 | 0.063 | 0.086 |
| `o` | 0.065 | 0.022 | 0.030 | 0.024 |
| `aiin` | 0.055 | 0.009 | 0.092 | 0.105 |
| `ain` | 0.027 | 0.030 | 0.041 | 0.061 |
| `ar` | 0.024 | 0.223 | 0.031 | 0.084 |
| `r` | 0.021 | 0.293 | 0.008 | 0.045 |
| `p` | 0.007 | 0.000 | 0.000 | 0.001 |
| `n` | 0.007 | 0.002 | 0.002 | 0.005 |

| first unit of the word AFTER | after a divider (821) | after another word in `-aiin` / `-ain` (2,606) | after any word |
|---|---|---|---|
| `o` | 0.328 | 0.335 | 0.238 |
| `ch` | 0.264 | 0.270 | 0.161 |
| `sh` | 0.150 | 0.140 | 0.093 |
| `d` | 0.054 | 0.037 | 0.056 |
| `y` | 0.046 | 0.045 | 0.030 |
| `q` | 0.039 | 0.079 | 0.186 |
| `al` | 0.033 | 0.020 | 0.016 |
| `ar` | 0.022 | 0.018 | 0.018 |
| `s` | 0.010 | 0.007 | 0.016 |
| `t` | 0.007 | 0.004 | 0.017 |

  First gallows of the word before `daiin` / `dain`: none 0.418, `k` 0.373, `t` 0.161, `p` 0.041 (before another word in `d` 0.360 / 0.383 / 0.188 / 0.056). The surroundings of the divider are almost entirely the known seam: before `daiin` stands the same as before another word in `d` (`-y` 0.582 against 0.601), before `aiin` stand `-r` and `-ar` (together 0.516, the seam `-s` / `-r` → `aiin` of I145), and after the divider the same as after another word in `-aiin` (only `q` more rarely, 0.039 against 0.079).
- **Example** (`divider_run.txt`, section CASES): f66r.61 `daly` (–/–/y) | `daiin` | `dalshedy` (–/1/edy); f66r.74 `qoky` (qo/–/y) | `daiin` | `otam` (o/–/–), gallows `k` → `t`; f66r.78 `dor` | `aiin` | `sheeol`. Both neighbours with the stem `otey` are in B only twice: f103r.24 `otey` (o/1/ey) | `dain` | `oteey` (o/2/eey) and f114v.40 `oteeey` (o/3/eeey) | `daiin` | `oteey` (o/2/eey); only the number of `e` changes.

**Limits B:** The group for whose sake the test arose (neighbours with the stem `otey` / `ofchey`) has 2 pairs in the whole of B; the registered measure (1) therefore stands on all the words. The edits of words with different stems differ almost always (0.90), the measure has little room upward. The negative difference at the ending and prefix (neighbours of `daiin` are more alike) is not a registered direction and goes with table (2): the seam forces the ending `-y` before `daiin` and `o` / `ch` / `sh` after it. The null draws positions uniformly along the line, it does not hold the position of `daiin` in the line. The planted text is artificial (four components of a word that hold together), not words of the manuscript.

### C. Does the nest of ring 3 write language A too? (`language_a_probe_run.txt`, `language_a_run.txt`)

Material on which the hypothesis did not arise. ONE variant written before the run, without correction for the number: ring 3, N4, exact match, share of neighbouring pairs of words with an item that go one item AGAINST the reading direction, first lines of paragraphs of A. Nulls (a) wheel dealt as `matched`, (b) items in random order (9,999 draws each), (d) words shuffled within thirds of the line (1,000 draws); valid when p < 0.01 against both (b) and (d). Nest pair = neighbouring words with the stems `daiin` and `otey`, or `otey` and `ofchey`, in either order. Verdict in advance one of three; "undecidable" when the first lines of A have fewer nest pairs than the median of the weakest planted text found in at least 18 of 20.

**Result C: A has the triple hardly at all, undecidable (check passed, the test has no strength).** The first lines of A have 7 nest pairs, 34 are needed. Against the direction go 9 of 35 pairs (0.257): against (b) 0.044 (p 0.003), against (d) 0.140 (p 0.015), against (a) 0.053 (p 0.004). The threshold against (d) was not crossed.

| A | lines, words | pairs with an item | against the direction | (a) | (b) | (d) | with the direction | (b) | (d) |
|---|---|---|---|---|---|---|---|---|---|
| first lines (verdict) | 234, 1,937 | 35 | 0.257 | 0.053 (0.004) | 0.044 (0.003) | 0.140 (0.015) | 0.029 | 0.043 (0.655) | 0.140 (0.992) |
| other lines | 1,323, 9,384 | 163 | 0.123 | 0.050 (0.050) | 0.045 (0.044) | 0.093 (0.064) | 0.067 | 0.045 (0.221) | 0.086 (0.865) |
| hand 1, first lines | 227, 1,874 | 35 | 0.257 | 0.053 (0.004) | 0.044 (0.003) | 0.136 (0.020) | 0.029 | 0.043 (0.655) | 0.138 (0.990) |
| hand 1, other lines | 1,250, 8,699 | 156 | 0.122 | 0.052 (0.057) | 0.045 (0.049) | 0.093 (0.059) | 0.071 | 0.046 (0.214) | 0.086 (0.836) |
| hand 3, other lines | 73, 685 | 7 | 0.143 | 0.022 (0.083) | 0.032 (0.156) | 0.081 (0.210) | 0.000 | | |

Hand 3 has 7 first lines in A and no pair. p against (d) in the verdict line is from the registered draw (0.015); the STEP table in the output has 0.025 from another draw.

**Counts (N4):**

| A | words | stem `daiin` | stem `otey` | stem `ofchey` | `otey` then `daiin` / `daiin` then `otey` | `ofchey` then `otey` / `otey` then `ofchey` |
|---|---|---|---|---|---|---|
| first lines | 1,937 | 68 | 28 | 36 | 4 / 1 | 2 / 0 |
| other lines | 9,384 | 529 | 117 | 3 | 9 / 3 | 0 / 0 |

- A has the stem `ofchey` almost only in the first lines (36 words, in the other lines 3), so the pairs `ofchey`–`otey`, which carry the first lines of B (14 against 4), number two in the whole of A.
- `otey` before `daiin` is written by A 13× against 4× the other way round (first and other lines together); the other lines of B write it 9 against 10.
- The order `p`/`f` against `t` in neighbouring pairs: first lines of A pairs with stems 2 / 0, other pairs 54 / 58 (0.482), exact test p 0.239; other lines of A pairs with stems none, other 20 / 27. The slope `p`/`f` before `t` that the first lines of B have (0.557) is not in A.

**Check** (20 texts of each, shape of the first lines of A, words from the first lines of A; after a word with the stem `ofchey` an edited `otey` with probability q, after a word with the stem `otey` a `daiin`): q 0.5 found in 20 of 20 (median 34 nest pairs), q 0.25 in 17 of 20 (16 pairs), q 0.1 in 7 of 20 (8 pairs); without a pair 0 of 20 (2 pairs).

**All nest pairs of A.** First lines (7): f10v.1 words 4 and 5 of 9 `pcheey qoty` and 5 and 6 `qoty daiin`; f16r.5 words 7 and 8 of 9 `opchy ty`; f28v.4 words 9 and 10 of 10 `daiin qoty` (with the direction); f44r.5 words 7 and 8 of 8 `ytey daiin`; f99v.10 words 9 and 10 of 10 `oteey dain`; f100v.14 words 7 and 8 of 9 `oteey daiin`. Other lines (12): f4r.4 `yty daiin`, f10r.7 `yty daiin`, f19v.5 `qoteey daiin`, f20r.12 `qoteey daiin`, f22r.8 `oty daiin`, f38v.5 `qoty daiin`, f38v.6 `tey daiin`, f56v.2 `qoteey daiin` and right after `daiin qoteey` (with the direction), f89v1.6 `dain yteey` (with the direction), f93v.3 `oty daiin`, f99v.12 `daiin oty` (with the direction).

**Limits C:** 7 nest pairs is fewer than a planted text has at q 0.1 (median 8, found in 7 of 20); a decision would need at least 34, so about five times more first lines than A has. The measure counts steps against the direction over all items of the ring (of the 9 steps of the first lines 6 are nest). The planted text has no slope along the line. All of A is ZL. The first probe fell on an error in counting nest pairs (a word without a stem) before anything was measured; the manuscript was measured once with this measure.

## How to run it

From `data/`; `stem_common.py` takes the nulls from `workbench/b0/2026-11-25_poradi/order_common.py`, so both folders must be in `PYTHONPATH`:

```
cd data
PYTHONPATH=../scripts:../workbench/b0/2026-11-25_poradi:../workbench/b0/2026-12-04_kmen timeout -s KILL 300 ~/voynich_venv/bin/python3 -m pytest ../workbench/b0/2026-12-04_kmen/test_stem_common.py ../workbench/b0/2026-12-04_kmen/test_stem_slope.py -q
PYTHONPATH=../scripts:../workbench/b0/2026-11-25_poradi:../workbench/b0/2026-12-04_kmen ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_kmen/stem_walk.py > results/2026-12-04_carrier_stem_walk/walk_run.txt
```

Likewise `stem_walk.py --only-plants` (→ `probe_run.txt`), `stem_beside.py` (→ `beside_run.txt`), `stem_show.py` (→ `show_run.txt`), `stem_slope.py --only-plants` (→ `slope_probe_run.txt`), `stem_slope.py` (→ `slope_run.txt`), `stem_divider.py --only-plants` (→ `divider_probe_run.txt`), `stem_divider.py` (→ `divider_run.txt`), `stem_language_a.py --only-plants` (→ `language_a_probe_run.txt`), `stem_language_a.py` (→ `language_a_run.txt`). The main run takes about 8 minutes, `stem_divider.py` 7, the others up to 2 minutes, all on one core.
