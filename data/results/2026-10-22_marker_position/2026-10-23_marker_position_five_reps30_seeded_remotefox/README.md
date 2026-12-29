# 2026-10-23 marker_position_five_reps30_seeded_remotefox

```toml
name = "marker_position_five_reps30_seeded_remotefox"
date = 2026-10-23
datum_zdroj = "git: commit 1cf09888, which added the oldest file"
family = "marker_position"
what = "Fixed chance per page and recount under RemoteFox's readings (I174)"
question = "for each position P (line_first: the first unit of a line; word_first: the first unit of a word that has a word before it in the line; word_last: the last unit of a word of two or more units) two things: (a) independence of the PREVIOUS context: I(X; previous), X the unit at P; (b) the marker determines what FOLLOWS: I(X; following). A pseudorandom marker: (a) about zero AND (b) above zero. A state marker: (a) above zero (the state it copies came from what was written before) and (b) above zero. Text without a marker: both as the language and the machine give, i.e. (a) and (b) above zero in a text with word structure. So the test separates \"pseudorandom\" from \"state or no marker\"; state and…"
measure = "mutual information in bits over the pooled pairs (line_start_state.mi), minus the mean of NULL_DRAWS nulls (excess), z against the nulls' spread."
null = "permute X among positions of the same stratum, every context left in place: page = within (page, place: line_first first line of a paragraph or not, words the place in the line 1, 2, 3, 4+); holds the page (topic, a page's setting, a hand's habits) and the place in the line. For (b) also both = within (page, class of the symbol before the following context: line_first the last symbol of word 1 as line_start_state's null both, word_first the last symbol of the word before, i.e. the seam into X held); word_last's next context starts with the seam itself, so it has only the page null. The seam is NOT held in (a): for word_first (a) IS the seam (the seam is strong in the manuscript; read it as…"
control = "planted texts of sieve_grammar.generate in the SHAPE OF EACH PAGE SET (its lines and words per line), latin, nulls F 0.3 inside words, the generator's 4 % scribe errors, program in2sign twin out4spoke, drivers line k1, word k1, prevword k1, each without a marker and with every marker x mode (sieve_grammar Setting), PLANT_REPS texts each, then transcription errors 3 % and r <-> s, i n <-> n swaps at 25 % (line_start_state.garble). Must read pseudorandom: a pseudorandom plant at P. Must not: a state plant at P where the driver carries the state from unit to unit (line_first: line; word_first, word_last: word, prevword), and a plant without a marker at word_first or word_last. A position of a…"
script = "scripts/archive/analysis/marker_position.py"
scripts = ["scripts/archive/analysis/marker_position.py"]
commit = "1cf09888"
verdict = "no verdict of a fact was reversed / with reservations"
result = "no FAKTA verdict was reversed. The streams of chance are derived from (seed, page or group, purpose), not from one stream across pages; the draw of a page does not move with the text of another page (test: f49v cut out, the other pages bit by bit the same). Analyses of five pages recounted under ZL and under RemoteFox's readings (f49v, f66r): shifts only at the thresholds of the checks. I159: planted indicator +0.0207 (before +0.0247), hands 1 / 2 / 3 above the seam null +0.0044 to +0.0056 / +0.0071 to +0.0079 / +0.0005 to +0.0017 bit, that is a fifth to two fifths of the plant. I164: read 0.646 against null tables 0.606 and random keys 0.611 (RemoteFox's readings 0.646 / 0.607 / 0.611), planted Latin with the full key from −0.37 (−0.40). I165: the first sign of a line is distinguishable with 30 plants on five pages (strength 90 / 91 %), the manuscript comes out pseudorandom in 8 of 12 readings (ZL) and 7 of 12 (RemoteFox's readings), but it is carried only by the rest of the first word, so most likely the construction of the word, not a mark. I166: Mealy p 0.092 (0.089), gallows K/FP/T in the cell from +12.5 (+13.0); HMM of quadrants on f66r 18th, 7th and 7th of 20, on f49v 5th, 9th and 3rd of 20 (indistinguishable). · I165: Setting mark (a sign that the wheel does not write, it only sets): no place is a pseudorandom mark; the first and last sign of a word are \"driven\" on five pages (state, or no mark, indistinguishable), the first sign of a line is distinguishable only with 30 plants and is carried only by the rest of the first word (most likely the construction of the word, undecided) (5 pages together: word_first and word_last distinguishable, `driven` 12 of 12 readings; line_first…"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Fixed chance per page and recount under RemoteFox's readings (I174); docs/fakta/fakta.toml I165"
facts = ["I165"]
files = ["marker_position_five_reps30_seeded_remotefox_run.txt"]
data_in_git = true
filled = "auto"
```

Fixed chance per page and recount under RemoteFox's readings (I174)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [marker_position_five_reps30_seeded_remotefox_run.txt](marker_position_five_reps30_seeded_remotefox_run.txt).
