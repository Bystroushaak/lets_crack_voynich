# 2026-10-22 sieve_pilot3_noM20

```toml
name = "sieve_pilot3_noM20"
date = 2026-10-22
datum_zdroj = "git: commit a92fdbb5, which added the oldest file"
family = "sieve_grammar"
what = "Sieve of machines, floors 1 to 3 (I152)"
question = "The sieve of machines, floors 1 and 2 (catalog of conditions 22 Oct 2026, section 7b; RemoteFox: all fixed findings as conditions at once, machines from a grammar of human operations, the ones that cannot meet them out, the brute force only over the rest, \"from years to days\"). A sieve of NECESSARY conditions, not a proof."
measure = "not written"
null = "not written"
control = "(before the pilot) planted machines from the grammar, RemoteFox's examples among them: one text of the machine is the \"manuscript\" (its own key, language, F), its values the centre, tol of sieve_targets.json around it; then DRAWS draws of a new key and language, each written at every F of F_GRID. Two readings of F: literal (one F of the grid per draw, F drawn) and axis (the draw passes when the text at ANY F passes: F is an axis the sieve scans, not a nuisance). A condition stays in floor 2 when every planted machine passes it in >= 95 % of the draws under the axis reading, else it is dropped (printed why); the literal reading is printed beside it. Then the conditions kept, jointly at one F…"
script = "scripts/archive/analysis/sieve_grammar.py"
scripts = ["scripts/archive/analysis/sieve_grammar.py"]
commit = "a92fdbb5"
verdict = "holds"
result = "the grammar of machines does not reach the share of `q` at the start of a word or the share of hapaxes of the manuscript. Floor 1 removes 21.8 %, floor 2 72.4 % of the rest (mainly the seam M1), 340 of 1,576 survive (21.6 %). Floor 3 over 150 survivors removes 150 of 150: M20q (share of `q` at the start of a word) fails in all; without M20 60 of 60, M27x (share of hapaxes) fails in 65 % and is the only reason for 30. The finding is about the mechanism: the scribe must write `q-` only at the start of a word and the vocabulary more closed than the grammar gives. · I152: Sieve of machines over the grammar (input, move, edit, output, rule of turn): floors 1 and 2 let through 21.6 %, floor 3 nothing; the grammar does not reach the share of `q` at the start of a word or the share of hapaxes of the manuscript (floor 1 removes 343 of 1,576 (21.8 %), floor 2 893 of 1,233 (72.4 %, mainly the seam M1); 340 of 1,576 survive; floor 3 over 150 survivors: 150 of 150 out, M20q (`q` at the start of a word) fails in all; without M20 60 of 60 out, M27x (share of hapaxes) the only reason for 30)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Sieve of machines, floors 1 to 3 (I152); docs/fakta/fakta.toml I152"
facts = ["I152"]
files = ["sieve_pilot3_noM20_run.txt"]
data_in_git = true
filled = "auto"
```

Sieve of machines, floors 1 to 3 (I152)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [sieve_pilot3_noM20_run.txt](sieve_pilot3_noM20_run.txt).
