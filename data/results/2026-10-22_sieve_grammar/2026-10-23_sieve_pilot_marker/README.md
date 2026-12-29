# 2026-10-23 sieve_pilot_marker

```toml
name = "sieve_pilot_marker"
date = 2026-10-23
datum_zdroj = "git: commit b1736327, which added the oldest file"
family = "sieve_grammar"
what = "Setting mark, pilot (I165)"
question = "The sieve of machines, floors 1 and 2 (catalog of conditions 22 Oct 2026, section 7b; RemoteFox: all fixed findings as conditions at once, machines from a grammar of human operations, the ones that cannot meet them out, the brute force only over the rest, \"from years to days\"). A sieve of NECESSARY conditions, not a proof."
measure = "not written"
null = "not written"
control = "(before the pilot) planted machines from the grammar, RemoteFox's examples among them: one text of the machine is the \"manuscript\" (its own key, language, F), its values the centre, tol of sieve_targets.json around it; then DRAWS draws of a new key and language, each written at every F of F_GRID. Two readings of F: literal (one F of the grid per draw, F drawn) and axis (the draw passes when the text at ANY F passes: F is an axis the sieve scans, not a nuisance). A condition stays in floor 2 when every planted machine passes it in >= 95 % of the draws under the axis reading, else it is dropped (printed why); the literal reading is printed beside it. Then the conditions kept, jointly at one F…"
script = "scripts/archive/analysis/sieve_grammar.py"
scripts = ["scripts/archive/analysis/sieve_grammar.py"]
commit = "b1736327"
verdict = "no position is a pseudorandom mark / with reservations"
result = "no place is a pseudorandom mark. Mark = a sign that the wheel does not write, the scribe only uses it to set the wheel (state mark: copies the sign of the row at the turn; pseudorandom: picks a sign and sets the wheel by it). On five pages together the first and the last sign of a word are distinguishable and are read `driven` in 12 of 12 readings (state, or no mark; these cannot be told apart); the first sign of a line is not distinguished by the check. On single pages almost everything is indistinguishable. In the sieve (200 machines, floors 1 to 3) 15 pass without a mark, 31 with some mark (18 new), most with a pseudorandom (23) and a state (17) mark at the start of a line; state at the end of a word 0. The survivors go to `scripts/archive/sieve_marker_survivors.json`. · I165: Setting mark (a sign that the wheel does not write, it only sets): no place is a pseudorandom mark; the first and last sign of a word are \"driven\" on five pages (state, or no mark, indistinguishable), the first sign of a line is distinguishable only with 30 plants and is carried only by the rest of the first word (most likely the construction of the word, undecided) (5 pages together: word_first and word_last distinguishable, `driven` 12 of 12 readings; line_first with 30 plants distinguishable (strength 90 / 91 %), the manuscript pseudorandom in 8 of 12 readings (ZL) / 7 of 12 (RemoteFox's readings), carried only by `rest_w1` (before with 20 plants indistinguishable, check 78 %); sieve (200 machines, floors 1 to 3): 15 pass without a mark, 31 with some mark (18 new), most line_first pseudorandom 23 and state 17, word_last state 0)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Setting mark, pilot (I165); docs/fakta/fakta.toml I165"
facts = ["I165"]
files = ["sieve_pilot_marker_run.txt"]
data_in_git = true
filled = "auto"
```

Setting mark, pilot (I165)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [sieve_pilot_marker_run.txt](sieve_pilot_marker_run.txt).
