# 2026-11-24 wordwise_null

```toml
name = "wordwise_null"
date = 2026-11-24
what = "The bare value E 0.60 to 0.62 that in the families untwist_sweep and untwist_tongues the members without a turn (`cut:… none`) have on the manuscript, judged by two nulls that see a cipher word for word; the nulls added to `box.battery.decrypt` (`inside`, `chain`)"
question = "Is the bare E 0.60 to 0.62 for the members `none` of the manuscript a reading, or a trap (short symbols give short Latin words even out of nonsense)?"
measure = "bare C_latin, d2, E_covered, E_bits and `long` (share of letters in Latin forms of 4 or more letters) after the path of a member: search of the rows of symbols (untwist.searched, Latin, triples, 20 starts) and the battery solver (decrypt.solve, one key, the whole text one section); z against the null (decrypt.z_against) and the rank among draws; read = both C and E z >= 5 against both nulls (recorded beforehand)"
null = "by the same code, 20 draws each, drawn on the symbols before the search: `inside` (symbols inside each word in a new order) and `chain` (each symbol drawn according to the symbol before it, separately inside a word and across a space; word lengths kept)"
control = "prediction in `wordwise_null_plan.txt` before the run. Positive: Latin word for word without a state read (lower z 13.9; above 20 of 20 draws of both nulls in all measures); planted Latin of a member (shape of the manuscript, across word boundaries, without filler, without scribe errors; 1.00 letters back) above 20 of 20 draws of both nulls in C, E, E_bits and `long`, z against `chain` E 6.2 and C 4.2 (below the threshold 5: by the rule recorded beforehand narrowly not read). Negative: noise not read (z −2.4), a text from a chain of pairs not read (z against `chain` −1.2). Texts of the limits on the substitution path: prose read (12.7), noise no, Hungarian no (E z 0.0), syllables by 200 no"
script = "workbench/b0/2026-11-24_slovo/slovo_wordwise_null.py; nulls scripts/box/battery/decrypt.py (Reading.shuffled_inside, Reading.drawn_by_pairs), tests tests/box/battery/test_decrypt.py"
commit = "see git log"
verdict = "no: the manuscript members `none` are not above the null `chain` where planted Latin is; the bare E 0.60 is a trap, every text with the same pairs of symbols gives it"
result = "manuscript (the two highest members and one from the median): E 0.600 / 0.608 / 0.593 against the median of the null `chain` 0.587 / 0.607 / 0.596, z +0.5 / 0.0 / −0.1; C z +0.3 / +0.3 / +0.8; above 15 / 11 / 9 of 20 draws. Planted Latin of the same member: E 0.826 against 0.588 (highest draw 0.622), z +6.2, above 20 of 20. Letters in forms of 4 or more letters: manuscript 0.34 to 0.38, its null `chain` 0.36 to 0.39, planted Latin 0.70. The bare E of the same stored lines moves by the solver seed alone by up to 0.11 (values 0.52 to 0.65); the margin of the highest members from the median is 0.06"
facts = ["I397", "I386"]
files = ["wordwise_null_plan.txt", "wordwise_null_run.txt", "wordwise_null_part0.jsonl", "wordwise_null_part1.jsonl", "wordwise_null_limits.jsonl", "wordwise_null_fitted.jsonl", "wordwise_null_spread.jsonl"]
data_in_git = true
filled = "subagent of the wheel agent (worktree slovo_1124), 24 Nov 2026 07:34 CET"
```

**Question.** RemoteFox on 20 Nov 2026: "how the fuck do you tell that you found something or not?"; on 13 Nov: "I want to have confirmed that we will be able to find it when we find it". The battery with the null `words` (words of a line in a different order) does not recognise even a perfectly read Latin when the cipher keeps the plaintext word as a cipher word (`data/results/2026-11-24_battery_limits/`). Members without a turn are exactly such a cipher and in both families they hold the highest bare E of the manuscript (0.59 to 0.62; planted Latin that comes back, 0.74). The question is one: is it a reading, or a trap.

**Path** (the same for the text and for each draw of the null). The text is lines of words made of symbols; for these cuts a word is the first and the second piece (`cut:Pbt|Beaidy`: 7,638 symbols of 85 kinds, 2,848 words, of which 1,958 of two symbols, 813 of four). The search puts each symbol on one of 17 rows, the places go to the battery solver and to the tests. The null is drawn on the symbols before the search, so each draw is tuned to Latin the same as the text.

**Result** (`wordwise_null_run.txt`; text | median of the null `chain` | z | above how many of 20 draws):

| text | C_latin | E_covered | `long` (forms ≥ 4) | read |
|---|---|---|---|---|
| Latin word for word (check) | −3.151 \| −3.817 \| +13.9 \| 20 | 0.818 \| 0.525 \| +20.8 \| 20 | 0.691 \| 0.272 \| +33.7 \| 20 | ano |
| planted Latin of member `Pbt\|Beaidy` | −3.154 \| −3.511 \| +4.2 \| 20 | 0.826 \| 0.588 \| +6.2 \| 20 | 0.697 \| 0.371 \| +10.8 \| 20 | narrowly ne (C z 4.2) |
| noise (symbols of the member in random order) | −4.911 \| −4.786 \| −2.0 \| 0 | 0.371 \| 0.413 \| −2.4 \| 0 | 0.130 \| 0.149 \| −1.5 \| 0 | ne |
| text from a chain of pairs | −3.461 \| −3.470 \| +0.1 \| 13 | 0.557 \| 0.595 \| −1.2 \| 1 | 0.324 \| 0.365 \| −1.0 \| 2 | ne |
| manuscript `cut:Pbt\|Beaidy none` (highest in untwist_tongues, stored E 0.617) | −3.461 \| −3.490 \| +0.3 \| 11 | 0.600 \| 0.587 \| +0.5 \| 15 | 0.341 \| 0.364 \| −0.7 \| 4 | ne |
| manuscript `cut:tBea\|idcy none` (highest in untwist_sweep, stored E 0.615) | −3.360 \| −3.405 \| +0.3 \| 13 | 0.608 \| 0.607 \| 0.0 \| 11 | 0.361 \| 0.388 \| −0.7 \| 5 | ne |
| manuscript `cut:PbtB\|eicy none` (median, stored E 0.555) | −3.437 \| −3.525 \| +0.8 \| 19 | 0.593 \| 0.596 \| −0.1 \| 9 | 0.379 \| 0.366 \| +0.5 \| 13 | ne |

Against the null `inside` the manuscript stands higher (C z 7.0 to 10.6, E z 4.5 to 5.9), but a text from a chain of pairs stands there too (C z 9.9, E z 4.2): that says only that pairs of symbols in a word have an order. That is why it is judged against both nulls.

- **The manuscript is indistinguishable from its own chain of pairs.** E, C, the score of the search and the distribution of the lengths of Latin forms are the same as in a text that holds from the symbols of the manuscript only the pairs. Planted Latin in the same shape stands above it entirely (above all 20 draws, E higher by 0.24).
- **Distribution of the lengths of forms** (share of letters by the length of the Latin form into which E divides the text; text / median of the null `chain`): manuscript `Pbt|Beaidy` outside forms 0.15 / 0.14, forms of 2 letters 0.25 / 0.27, of 3 0.26 / 0.23, of 4 0.22 / 0.23, of 5 0.10 / 0.10, of 6 and more 0.02 / 0.03. Planted Latin has in forms of 6 and more letters 0.48 (null 0.03).
- **What the solver reads on f66r** (the first line of text is in this reading `f66r.50`; the assignment named `.54` and `.55`, both are printed):
  - `Pbt|Beaidy`: `.50` "inal is is otim opeb eg is orig itatum", `.51` "ud epen isat it in is it in is", `.54` "is id id it epec is in esab", `.55` "is oraper id oped ir acec er amil"
  - `tBea|idcy`: `.50` "more gi gi romo domi li gu capo corapo", `.51` "ne doci sore sa ci si sa ci so", `.54` "pi ni ni se dosi pi ci moru", `.55` "pi codosi ni doni si lisi co tete"
  - `PbtB|eicy`: `.50` "cosa pa me noco nume pe do nido tusido", `.51` "di tume rusi ti te ra ri te ro", `.54` "ra re re ri tume ra te mosu", `.55` "ca nosuma te nume ra leme fo sipa"
  - a text from a chain of pairs reads in the same voice: "rise de to lana gime co lu limi cumano / pi tuos rise to ta ti se ca tu".
- **The bare E is not a fixed number.** The stored lines of fifteen members (the six highest of each family, three from the median) re-run by the solver with five seeds: the same readings give 0.518 to 0.627 (`btB|eaicy`), 0.544 to 0.641 (`bt|Beidcy`); members from the median (stored E 0.555) here 0.54 to 0.62. The order "the six highest" is a selection from the scatter of the solver.

**Texts of the limits on the substitution path** (`meze_battery_limits.py` from the branch `meze_1124`, without search, `decrypt.measure` with the new nulls, 20 draws, the whole text one section; the lower z over C and E and both nulls):

| text | `inside`: C z, E z | `chain`: C z, E z | read |
|---|---|---|---|
| prose | 28.7; 12.7 | 16.1; 21.3 | ano |
| noise | 0.1; 0.0 | −1.7; −0.1 | ne |
| hungarian | 26.7; 2.0 | 6.8; 0.0 | ne |
| syll200 | 8.3; 2.4 | −0.3; 0.8 | ne |

Prose, which the null `words` did not see (C z 0.2, E z 0.2), is read above the new nulls. Hungarian has C above both nulls (it has its own structure of words), but E on the null: Latin forms are not in it. So the new nulls do not take it for Latin, unlike the null `words` on the path across word boundaries.

**Nulls in the component.** `decrypt.NULLS` has in addition `inside` and `chain` (`measure(null=…)`, `Reading.null`); `dealt` and `words` unchanged, the default is still `dealt`. The registration of the running family `last_orders` did not move (it hashes `untwist.py` and the reading layer, not `decrypt.py`; before the change and after it `726c05e4867400d3`).

**Limits.**
- The two highest members (one from each family) and one from the median, not twelve and three: a text and its 40 draws cost 13 minutes of a core. Planted Latin and negative checks only on the cut `Pbt|Beaidy` (a planted text comes out in the stored results for all cuts the same, 0.7401).
- For the cuts of both families the search by triples (untwist_tongues); untwist_sweep searched by pairs and planted Latin did not come back for it at these cuts (0.05 to 0.24).
- The solver got the whole text as one section, the families a line as a section (the solver goes over sections in a loop, 110 s against 2.3 s). The bare E moves by that: planted Latin 0.826 here, 0.740 in the stored results; manuscript 0.600 here, 0.617 stored.
- Planted Latin by the rule recorded beforehand narrowly failed in one of four cells (C against `chain` z 4.2): the null of C has for it a range of 0.19 bit, the text is 0.25 bit above the highest draw. The threshold 5 is taken over from `round_trip` (there 3 draws of the null `words`); I did not change it after the run, beside it is the rank among draws.
- One seed. The result is negative, a repeat with a different seed was wanted by the assignment only for a candidate.
- I expected that a null drawn only at the places that the search found would also accept noise. It does not (`fitted`: noise after the search, C z +0.4 and −1.0, E z −1.6 and −1.6). Drawing before the search is a stricter path, not a necessary one.
- These cuts make a word of two symbols, so a manuscript word here cannot be a Latin word (that does not have two letters); Latin would have to run in them across word boundaries, and the null `words` sees that. The test says that the bare E 0.60 is not a reading. It says nothing about a cipher word for word with a cut where a word holds as many symbols as a Latin word letters.

**From the anomaly.** Under these cuts the manuscript has exactly as much Latin as its own chain of pairs (first piece → second piece → first piece of the next word) and no more. Hypothesis (mine, not his): what the search sees on members `none` is the seam (the dependence of the second piece of a word on the first and of the first piece of the next word on the second), not a text; the test would be the same path with a cut where a word holds more symbols (by units), against the null `chain`, where Latin word for word could show (the check `wordwise` sees it there with z 13.9).

**Files.** `wordwise_null_plan.txt` (tasks and prediction, before the run), `wordwise_null_run.txt` (table), `wordwise_null_part0.jsonl` and `part1.jsonl` (each task: text, 20 + 20 draws, z, reading), `wordwise_null_limits.jsonl`, `wordwise_null_fitted.jsonl`, `wordwise_null_spread.jsonl`. The computation 2 processes, together about 2 core-hours (x86).
