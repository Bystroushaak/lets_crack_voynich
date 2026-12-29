# 2026-11-24 wordwise_units

```toml
name = "wordwise_units"
date = 2026-11-24
what = "The manuscript as a cipher without a state word for word, a word cut into canon units (as many symbols per word as a Latin word has letters), on the path of members without a turn (search of the rows of symbols, battery solver, tests) against the nulls `inside` and `chain`"
question = "Is the manuscript read as a cipher without a state, word for word, where a manuscript word holds as many symbols as a Latin word letters?"
measure = "bare C_latin, d2, E_covered, E_bits, share of letters in Latin forms of 4 and of 6 or more letters after the path: untwist.searched (Latin, triples, 20 starts), decrypt.solve (one key, the whole text one section); z against the null and the rank among 20 draws. Read = both C and E z >= 5 against both nulls; candidate = read, C and E above all 20 draws of both nulls and forms of 6 or more letters above all draws of `chain`"
null = "by the same code, 20 draws each, drawn on the symbols before the search: `inside` (symbols of a word in a new order) and `chain` (a symbol drawn according to the symbol before it, separately inside a word and across a space; word lengths kept)"
control = "prediction in `wordwise_units_plan.txt` before the run; passed entirely. Latin word for word (own word lengths on the lines of the manuscript): read, lower z 8.2, letters back 1.00. Latin chopped into the words of the manuscript (across word boundaries): read, 13.8. Latin word for word with 2 to 3 homophones by the neighbouring letter (42 kinds of symbols): read, 5.8, letters back 0.99. All three above all 20 draws of both nulls and they fulfil the rule of a candidate. Noise: ne (z 1.6 and −0.1). A text from a chain of pairs: ne against `chain` (z 0.2 and 0.9)"
script = "workbench/b0/2026-11-24_slovo/slovo_wordwise_null.py (`--set units`); nulls scripts/box/battery/decrypt.py"
commit = "see git log"
verdict = "no: the manuscript is not read as a stateless cipher word by word by units of the canon on any of the four axes; no candidate"
result = "lower of (C and E, both nulls): canon 1.35, cut after `l` 0.45, bench spelled out 0.62, without first lines of paragraphs −1.27; Latin checks 5.8 to 13.8. Bare E of the manuscript 0.45 to 0.59 against the median of `chain` 0.50 to 0.51 (Latin 0.79 to 0.82). Letters in forms of 6 or more letters: manuscript 0.01 to 0.04, Latin 0.43 to 0.47. Canon units stand narrowly above all 20 draws of `chain` (E 0.589 against the highest 0.580), after the cut after `l`, with the bench spelled out and without first lines this vanishes. The score of the search is on all axes above all draws of `chain` (by 0.11 to 0.31 bit per symbol)"
facts = ["I398"]
files = ["wordwise_units_plan.txt", "wordwise_units_run.txt", "wordwise_units_part0.jsonl", "wordwise_units_part1.jsonl"]
data_in_git = true
filled = "subagent of the wheel agent (worktree slovo_1124), 24 Nov 2026 08:49 CET"
```

**Question.** Continuation of `2026-11-24_wordwise_null`: there the cuts of members `none` made a word of two symbols, so a manuscript word could not be a Latin word. Here a word holds canon units (4 per word on average). The question and the axes were assigned by the wheel agent, not RemoteFox; his words on which it relies: on 20 Nov 2026 "how the fuck do you tell that you found something or not?", on 13 Nov "I want to have confirmed that we will be able to find it when we find it".

**Text and kinds of symbols** (`wordwise_units_plan.txt`, recorded at 07:47 before the run). The eight pages read by the families (`box.sources`, his reading where it exists): 300 lines, 2,866 words.

| axis | symbols | kinds | what is different |
|---|---|---|---|
| `canon` | 11,329 | 35 (25 at least twenty times) | canon units: `ch`, `sh` signs of the wheel, a bench gallows one unit, family `a` one unit |
| `ljoint` | 11,329 | 35 | a word cut after a unit ending in `l`, where no item of the wheel has the pair of signs (joints from `l_joints.py`): 317 cuts, 3,183 words |
| `bench` | 11,649 | 30 | a bench as `e` + sign + `e` (`sources.BENCH_BEFORE_9NOV`, order `ete`) |
| `nofirst` | 9,761 | 35 | without the first line of each of the 39 paragraphs (261 lines) |

The search puts each kind of symbol on one of 17 rows; kinds that share a row are homophones of its letter. It is the same as in `untwist`: 35 kinds on 17 rows means on average two kinds per letter.

**Result** (`wordwise_units_run.txt`; text | median `chain` | z; "above" = above how many of 20 draws of `chain`):

| text | C_latin | E_covered | forms ≥ 6 (text / `chain`) | search score above | candidate |
|---|---|---|---|---|---|
| Latin word for word | −3.155 \| −3.877 \| +8.2 | 0.815 \| 0.511 \| +20.8 | 0.47 / 0.02 | 20 | (fulfils) |
| Latin, homophones by the neighbour | −3.153 \| −3.889 \| +6.0 | 0.789 \| 0.540 \| +5.8 | 0.43 / 0.02 | 20 | (fulfils) |
| Latin chopped into words of the manuscript | −3.152 \| −3.899 \| +13.8 | 0.811 \| 0.501 \| +20.1 | 0.46 / 0.02 | 20 | (fulfils) |
| noise | −4.729 \| −4.819 \| +1.6 | 0.394 \| 0.392 \| +0.1 | 0.01 / 0.00 | 0 | ne |
| text from a chain of pairs | −4.065 \| −4.097 \| +0.2 | 0.567 \| 0.510 \| +0.9 | 0.03 / 0.02 | 6 | ne |
| manuscript `canon` | −3.869 \| −4.101 \| +2.1 | 0.589 \| 0.509 \| +1.4 | 0.04 / 0.02 | 20 | ne |
| manuscript `ljoint` | −3.906 \| −4.120 \| +1.9 | 0.523 \| 0.505 \| +0.5 | 0.02 / 0.02 | 20 | ne |
| manuscript `bench` | −3.912 \| −4.087 \| +1.8 | 0.528 \| 0.497 \| +0.6 | 0.03 / 0.02 | 20 | ne |
| manuscript `nofirst` | −3.747 \| −4.078 \| +3.4 | 0.448 \| 0.510 \| −1.3 | 0.01 / 0.02 | 20 | ne |

- **Against `inside` the manuscript always stands** (C z 7.4 to 14.9), but a text from a chain of pairs stands there too (C z 7.9, E z 5.3: against `inside` alone it would be "read"). That says only that units in a word have an order.
- **The manuscript has more than pairs, but Latin is not it.** The search score is on all four axes above all draws of `chain` (−3.86 to −4.04 against the highest draw −4.12 to −4.17), C also almost always (20, 20, 19, 20 of 20). It does not carry over into Latin forms: E is above the null by 0.08 only for `canon`, elsewhere on the null or below it; Latin is above the null by 0.25 to 0.31. Forms of 6 or more letters the manuscript has 0.01 to 0.04, Latin 0.43 to 0.47.
- **`canon` is the only axis above all draws** (C, E and forms ≥ 6; E 0.589 against the highest draw 0.580). It is not a candidate: z 2.1 and 1.4 is below the threshold 5 and the margin from the highest draw is 0.009. On the other three axes it does not hold.
- **What the solver reads** (f66r):
  - `canon`: `.50` "cri esuura ectura tpc tusta trra actul tenctr esuril", `.51` "lc tusua desuuri esi esura desuura desi esura destr", `.54` "desuuera desuera desuera desi tusa desuuera esura seria", `.55` "asuuera teusuua esuera tusuera desuua rasa tre sesi"
  - `ljoint`: `.50` "den tassec tdisec ild ispic eeec cdise ita die tusere", `.51` "ep esusc itussed tur tusec itussec itur tusec ituee", `.54` "itusstec itustec itustec itud esuc itusstec tusec utedc", `.55` "cusstec itsussc tustec isustec itussc ecuc iet atan"
  - `bench`: `.50` "ian tessac tiesac eii esuec oaac ciesu etiiea tusalu", `.51` "ur osusc itussam tul tusac itussac itul tusac ituoa", `.54` "itusstac itustac itustac itum osuc itusstac tusac utamc", `.55` "cusstac etsussc tustac esustac itussc acuc esest iten"
  - `nofirst` (`.50` is the first line of a paragraph, it is not in the text): `.51` "al osast fiassec iar iaset fiasset fiar iaset fiaoe", `.54` "fiassiet fiasiet fiasiet fiac osat fiassiet iaset aiect", `.55` "tassiet uisasst iasiet usasiet fiasst etat uei diam"
  - The reading is the babble of the manuscript transcribed into Latin letters (`.54`: `qokeeody qokeody qokeody qokar sheky qokeeody` → "desuuera desuera desuera desi tusa desuuera"), not words.

**Checks and what the path carries.**
- The word lengths of the manuscript cannot be kept for Latin word for word (a Latin word has its own length). My axis: Latin words with their own lengths, a line takes as many of them as to hold as many symbols as a manuscript line (12,295 symbols); kinds of symbols like the manuscript (35: every letter two homophones, the most frequent letter three, drawn uniformly). The second check is the same Latin chopped to the word lengths of the manuscript; it came out as predicted as read (it runs across word boundaries, d2 on the null).
- Homophones by the neighbouring letter (the eight most frequent letters three homophones, the others two, 42 kinds; which one is written is told by the letter before it in the word, the first letter of a word always the first homophone): in the live run it came back at the first attempt (0.99) and is read. In the test of starts before the run, however, it came back only in 2 attempts of 6 (0.987; otherwise 0.00 to 0.50), even at 20 starts. So the path carries it, but not reliably: at 20 starts it came back in 2 attempts of 3 (test 1 of 2, live run 1 of 1), at 4 and 8 starts in 1 of 4. That is the limit of the verdict.

**Limits.**
- Hand 2 of ZL (41,967 symbols, 37 kinds) left out: it did not fit within an hour of computation (a text and its 40 draws would cost about four times more than an axis on eight pages). A repeat on another text is thus missing.
- The manuscript was searched once (20 starts). For a cipher with homophones by the neighbour a single search can miss the truth (2 returns of 3); "ne" is weak for it, for a cipher with independently drawn homophones it holds (Latin comes back at 4 starts of 4).
- Only Latin (the solver and the battery dictionary are Latin), only symbol = one letter. A canon unit as two letters, a syllable or a nomenclator are not judged here (`2026-11-24_battery_limits`: the battery does not see syllables).
- The solver got the whole text as one section (as in `wordwise_null`). One seed; there is no candidate, a repeat with a different seed was not needed.
- `nofirst` has E below the null `chain` (0.448 against 0.510) with C above it: the solver ended at a key that gives a higher likelihood and fewer forms. The bare E moves by the solver seed (`wordwise_null`, by up to 0.11).
- The threshold of 20 starts and leaving out hand 2 I recorded in the plan at 07:50, the first result landed at 08:06. I saw the intermediate results at 08:08 and 08:22; I changed nothing after them.
- The cut after `l` cuts every joint after `l` / `al` (317), not only the first in a word; `l_joints.py` measured the first.

**From the anomaly.** The manuscript by units is not indistinguishable from its chain of pairs as in the cuts of two symbols: the search finds in it 0.11 to 0.31 bit per symbol more, and Latin forms do not arise from that. Hypothesis (mine, unmeasured): what is above pairs is the rigid order of units in a word (triples inside a word, `qo`-`k`-`e`-`e`-`d`-`y`), that is the construction of a word, not a language. Test: the same path against a null that keeps the triples of units inside a word; if the manuscript also stood above it and Latin too, there is something longer than the construction of a word.

**Files.** `wordwise_units_plan.txt` (axes, kinds of symbols, tasks, prediction, test of starts, decisions before the results), `wordwise_units_run.txt` (table), `wordwise_units_part0.jsonl` (checks), `wordwise_units_part1.jsonl` (four axes of the manuscript; each record text, 20 + 20 draws, z, reading). The computation 2 processes, 59 minutes, about 1.8 core-hours (x86).
