# 2026-10-23 marker_position_seeded

```toml
name = "marker_position_seeded"
date = 2026-10-23
datum_zdroj = "git: commit 1cf09888, which added the oldest file"
family = "marker_position"
what = "Setting markers in the manuscript: is a unit at a fixed place of the line or word written by the scribe as a mark of the wheel's setting rather than by the wheel?"
question = "for each position P (line_first: the first unit of a line; word_first: the first unit of a word that has a word before it in the line; word_last: the last unit of a word of two or more units) two things: (a) independence of the PREVIOUS context: I(X; previous), X the unit at P; (b) the marker determines what FOLLOWS: I(X; following). A pseudorandom marker: (a) about zero AND (b) above zero. A state marker: (a) above zero (the state it copies came from what was written before) and (b) above zero. Text without a marker: both as the language and the machine give, i.e. (a) and (b) above zero in a text with word structure. So the test separates \"pseudorandom\" from \"state or no marker\"; state and…"
measure = "mutual information in bits over the pooled pairs (line_start_state.mi), minus the mean of NULL_DRAWS nulls (excess), z against the nulls' spread."
null = "permute X among positions of the same stratum, every context left in place: page = within (page, place: line_first first line of a paragraph or not, words the place in the line 1, 2, 3, 4+); holds the page (topic, a page's setting, a hand's habits) and the place in the line. For (b) also both = within (page, class of the symbol before the following context: line_first the last symbol of word 1 as line_start_state's null both, word_first the last symbol of the word before, i.e. the seam into X held); word_last's next context starts with the seam itself, so it has only the page null. The seam is NOT held in (a): for word_first (a) IS the seam (the seam is strong in the manuscript; read it as…"
control = "planted texts of sieve_grammar.generate in the SHAPE OF EACH PAGE SET (its lines and words per line), latin, nulls F 0.3 inside words, the generator's 4 % scribe errors, program in2sign twin out4spoke, drivers line k1, word k1, prevword k1, each without a marker and with every marker x mode (sieve_grammar Setting), PLANT_REPS texts each, then transcription errors 3 % and r <-> s, i n <-> n swaps at 25 % (line_start_state.garble). Must read pseudorandom: a pseudorandom plant at P. Must not: a state plant at P where the driver carries the state from unit to unit (line_first: line; word_first, word_last: word, prevword), and a plant without a marker at word_first or word_last. A position of a…"
script = "scripts/archive/analysis/marker_position.py"
scripts = ["scripts/archive/analysis/marker_position.py"]
commit = "1cf09888"
verdict = "with reservations"
result = "I165: Setting mark (a sign that the wheel does not write, it only sets): no place is a pseudorandom mark; the first and last sign of a word are \"driven\" on five pages (state, or no mark, indistinguishable), the first sign of a line is distinguishable only with 30 plants and is carried only by the rest of the first word (most likely the construction of the word, undecided) (5 pages together: word_first and word_last distinguishable, `driven` 12 of 12 readings; line_first with 30 plants distinguishable (strength 90 / 91 %), the manuscript pseudorandom in 8 of 12 readings (ZL) / 7 of 12 (RemoteFox's readings), carried only by `rest_w1` (before with 20 plants indistinguishable, check 78 %); sieve (200 machines, floors 1 to 3): 15 pass without a mark, 31 with some mark (18 new), most line_first pseudorandom 23 and state 17, word_last state 0)"
zdroj_vysledku = "docs/fakta/fakta.toml I165"
facts = ["I165"]
files = ["marker_position_seeded_run.txt"]
data_in_git = true
filled = "auto"
```

Setting markers in the manuscript: is a unit at a fixed place of the line or word written by the scribe as a mark of the wheel's setting rather than by the wheel?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [marker_position_seeded_run.txt](marker_position_seeded_run.txt).
