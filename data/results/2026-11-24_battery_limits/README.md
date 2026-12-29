# 2026-11-24 battery_limits

```toml
name = "battery_limits"
date = 2026-11-24
what = "Limit of the battery and of the reader with a state (wall P4): texts that are not Latin prose by letters, encrypted by the simplest member (plain substitution into the 17 places of the row; the PLANTED member of the round_trip family), passed through the battery as the families use it at the end, and the `letters` reader"
question = "Does the battery recognise \"read\" for a correct reading of a text that is not prose by letters: Latin with unexpanded abbreviations, a recipe with numbers and apothecary marks, a text by syllables, a nomenclator, a language outside the list of 27? And does it recognise it for the prose itself?"
measure = "untwist.judged_by_battery (decrypt.measure, null `words`, one key): read = both C and E z >= 5 (round_trip.planted_holds); on the substitution path in addition the null `dealt` (default battery) and the `letters` reader without a turn (reader_sweep: beyond, letters returned)"
null = "battery null by the same code: `words` (words of a line in a different order, 3 draws) and `dealt` (places of the row dealt among its words); reader: shuffled lines and a text from its own chain of signs"
control = "positive: Latin prose (held-out text of the battery) on both paths; negative: noise (places drawn uniformly, word lengths of the prose). Prose on the round_trip path read (C z 13.4, E z 82.1), noise on both paths not"
script = "workbench/b0/2026-11-24_meze/meze_battery_limits.py (texts, paths, battery, reader), meze_limits_table.py (table)"
commit = "see git log"
verdict = "holds as a limit: with the null of the `words` families the battery sees no stateless cipher that keeps a plaintext word as a cipher word (not even perfectly read prose); it concerns the stateless members judged by this null (untwist_sweep and untwist_tongues with `none`, the reader `letters` without a turn, autokey_orders only with the key zeroed at the start of a word), not last_orders; it sees only language that runs across word boundaries, and there it reads even Hungarian and Old Czech as \"read\"; a syllabic code it never sees"
result = "substitution path, null words: 0 of 12 read, prose C z 0.2, E z 0.2 (the solver nevertheless reads \"in hoc libro contenta cui liber dicitur\"); null dealt: read 9 of 12 including syllables by 200, Old Czech and Cuman (the solver reads nonsense); round_trip path: read prose, abbreviations, contractions, recipe, nomenclator 50 and 200, Hungarian, Old Czech; not read syllables 60 and 200, Cuman, noise; E (share of letters in Latin forms) separates Latin 0.70 to 0.88 from the rest 0.37 to 0.50; on the round_trip path, on the untwist path planted Latin is 0.56 to 0.74; reading of the manuscript in round_trip 0.29 to 0.33"
facts = ["I386"]
files = ["battery_limits_run.txt", "limits_table_run.txt"]
data_in_git = true
filled = "subagent of the wheel agent (worktree meze_1124), 24 Nov 2026"
```

**Question.** Inventory of the load-bearing assumptions of the wheel agent (24 Nov): all the "ne with a check" since 13 Nov verify only one thing, Latin prose by letters in 17 classes. Here it is measured what they are blind to. The choices of texts are the agent's, not his.

**Texts** (all Latin except the recipe, from a text that the battery keeps outside its models, `latin_bacon_secretum_secretorum`):

- `prose`: prose, letters merged into 17 classes (positive check).
- `abbrev`: the same with unexpanded abbreviations after Cappelli: sigla `et est quod enim autem uel esse`, prefixes `per- pro- prae- con-`, endings `-rum -que -tur -us`, final `m`/`n` as a stroke; each mark its own symbol, the rule taken with probability 0.7.
- `contract`: the same abbreviations without a mark, only the omitted letters (`dns`, `scs`, `gra`, `oms`).
- `recipe`: sentences of Platearius (`latin_platearius_practica`) with a mark for ounce, drachm or scruple; Roman numerals as letters `i v x`, three marks as their own symbols. The text is in the Latin model of the battery (a bias towards "read").
- `syll60`, `syll200`: Latin by syllables (one consonant to the next syllable, two are divided, except a mute with a liquid; `ae oe au` one nucleus), the 60 or 200 most frequent syllables are a unit, another syllable by letters; each unit a code of two signs of the row (77 and 217 kinds of units).
- `nomen50`, `nomen200`: nomenclator, the 50 or 200 most frequent words a code of two signs, the others by letters.
- `hungarian`, `oldczech`, `cuman`: languages outside the 27 of the battery, in Latin script (Cuman `ɣ ı ŋ` as `g i n`).
- `noise`: noise (negative check).

**Result.**

Substitution path (words of the plaintext = words of the cipher, lines of his four pages, ~4,000 places per text):

| text | null `words` (families) | null `dealt` | `letters` reader: beyond, letters back |
|---|---|---|---|
| prose | ne (C z 0.2; E 0.83 z 0.2) | ano (C z 281; E z 120) | −0.122; 0.986 |
| abbrev | ne (C z −9.0; E 0.78 z −3.7) | ano (61; 65) | −0.108 |
| contract | ne (0.3; E 0.78 z 0.2) | ano (4,086; 10.3) | −0.107; 0.957 |
| recipe | ne (5.6; E 0.88 z 0.5) | ano (81; 16) | −0.145 |
| syll60 | ne (0.7; E 0.40 z −0.6) | ne (76; 0.4) | −0.080 |
| syll200 | ne (0.6; E 0.43 z 0.0) | ano (40; 9.7) | −0.075 |
| nomen50 | ne (−5.0; E 0.76 z −0.7) | ano (50; 12) | −0.106 |
| nomen200 | ne (3.4; E 0.76 z 0.1) | ano (88; 106) | −0.129 |
| hungarian | ne (11.4; E 0.49 z 0.3) | ne (80; 1.6) | −0.090; 0.136 |
| oldczech | ne (−0.1; E 0.50 z 2.3) | ano (25; 6.0) | −0.097; 0.376 |
| cuman | ne (0.7; E 0.48 z 0.6) | ano (487; 22) | −0.090; 0.150 |
| noise | ne (0.5; E 0.39) | ne (−1.8; 0.7) | −0.005 |

round_trip path (member `q4+thread4+thread2+item|none|f0|aim:plain.q1|page`, text written into the shape of his four pages across word boundaries, backward reading 1.000 for all texts, null `words`):

| text | read | C z | E (z) |
|---|---|---|---|
| prose | ano | 13.4 | 0.76 (82) |
| abbrev | ano | 17.1 | 0.74 (56) |
| contract | ano | 10.6 | 0.72 (19) |
| recipe | ano | 27.8 | 0.81 (19) |
| syll60 | ne | 2.4 | 0.47 (0.7) |
| syll200 | ne | 4.6 | 0.40 (0.1) |
| nomen50 | ano | 14.5 | 0.72 (18) |
| nomen200 | ano | 221 | 0.70 (28) |
| hungarian | ano | 8.0 | 0.44 (11) |
| oldczech | ano | 33.6 | 0.46 (5.6) |
| cuman | ne | 4.5 | 0.48 (28) |
| noise | ne | −1.3 | 0.37 (0.2) |

**Table of limits** (what the battery sees):

- **Word for word (the cipher keeps the plaintext word): it sees nothing.** With the null of the families `words`, even a perfectly read prose is "not read" (C z 0.2, E z 0.2), although the solver prints `in hoc libro contenta cui liber dicitur secretum secretorum`. A null that shuffles whole words leaves the solver the same Latin forms, so the gain is zero. The same for the reader: beyond −0.12 for prose, although it returns 0.986 letters. Blind to every cipher where a manuscript word is a plaintext word are therefore the **members without a state** judged by the null `words`: members without a turn (`none`) in `untwist_sweep` and `untwist_tongues`, the `letters` reader without a turn and `autokey_orders` only in the variant where the key is zeroed at the start of a word. `last_orders` is not blind: there the state is a property of the preceding word, shuffling the words breaks it and the planted texts are found (a refinement of the original wheel agent, 24 Nov).
- **The null `dealt` does not discriminate.** It says "read" even to nonsense (syllables by 200, Old Czech, Cuman; the solver reads `n t c tu uel uie`). It sees only that the words have an internal structure. That is why the families do not use it, and rightly.
- **Text across word boundaries (round_trip): it sees a language, not Latin.** It sees Latin with abbreviations, without them, a recipe and a nomenclator up to 200 words (C z 10 to 221). Hungarian and Old Czech it marks "read" (C z 8 and 34, E z 11 and 5.6), although the Latin of the solver is nonsense. Cuman narrowly not (C z 4.5).
- **Syllable as a unit (code of two signs): it never sees** (C z 0.6 to 4.6 on both paths).
- **What discriminates: the bare value of E, but the boundary is a property of the path.** The share of letters in Latin forms separates here the Latin texts (0.70 to 0.88) from the rest (0.37 to 0.50) on both paths and without a null. The boundary 0.70 holds for `round_trip`, not for `untwist`. Numbers from checkpoints from the original wheel agent: planted Latin on the untwist path (back > 0.9) has E median 0.658, lower end 0.56 to 0.60, at most 0.74. The manuscript in `untwist_tongues` (n 2,050) median 0.362, q90 0.488, at most 0.617; in `untwist_sweep` (n 799) at most 0.615. The six highest manuscript members are all `none`, 0.60 to 0.62. So the sentence "an overlooked hit is not" holds only for `round_trip`: there the readings of the manuscript (`summary_s12_run.txt`, best members) have 0.29 to 0.33, below all texts here. For `untwist` only a null that sees word for word will decide; the original wheel agent is building it in `box.battery` and takes the texts `prose`, `noise`, `hungarian` and `syll200` from here as a check.

**Limits.** One text per kind, one key, 3 draws of the null (as the families); the syllable and nomenclator codes are random pairs of signs; the recipe in the model of the battery; the reader only on the substitution path, without a turn; d1, d2 are not read (as `round_trip`). It is a limit of the tool, not a finding about the manuscript.

**New hypothesis from the anomaly.** Members without a state were judged only by the null `words`, blind to a cipher word for word. Hypothesis: a manuscript word is an encrypted plaintext word (substitution or code without carry across the space). It will be decided by a null that sees word for word (symbols inside a word in a new order, a chain of pairs; the original wheel agent is building it), or by the bare E against planted Latin of the same path: on `untwist` the highest manuscript members `none` (0.60 to 0.62) stand at the lower end of planted Latin (0.56 to 0.60).

**Files.** `battery_limits_run.txt` (listings of 24 runs, one text and path per run, ~4 to 7 min on a core), `limits_table_run.txt` (table).
