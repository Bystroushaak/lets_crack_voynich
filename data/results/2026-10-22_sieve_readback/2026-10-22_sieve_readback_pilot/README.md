# 2026-10-22 sieve_readback_pilot

```toml
name = "sieve_readback_pilot"
date = 2026-10-22
datum_zdroj = "git: commit 1fe1a020, which added the oldest file"
family = "sieve_readback"
what = "Readback as a condition of the sieve (I158)"
question = "a reader who knows the wheel, the program, the key and the setting (the turn at the start of a line, the page's turn, the indicator) gets a text of the machine; does he cut every word into the pieces of the wheel and get the plain letters (the cells of the key) back in one way, deciding each piece with a short look ahead?"
measure = "amb2 = the share of written letters ambiguous at L = 2, pooled over a text; lost = the share of letters the machine cannot write at their turn (the reader never sees them; floor 1's F1w only asks for >= 50 %). Cells, not letters: when the language has more letters than the input ring cells, the rarest letters share a cell (key_of) and the reader resolves them from the language, as with u/v; that is printed as information (letters sharing), not counted. Condition a machine fails when amb2 > TAU in every one of KEYS texts (a key and language each): the true machine has one key, and the brute force picks it, so SOME key must read back. TAU = 0.10 (a letter in ten in doubt is every second or th…"
null = "not written"
control = "(check) planted machines: a machine that writes the sign of the row itself (in2sign . out2spoke, every cell one unit, a prefix code) must read back with amb2 = 0 and pass; an artificially ambiguous machine (every cell writes, at every turn, a fixed random string of 1 or 2 units over o, l, d: twelve strings for ~17 cells, collisions and cuts both) must fail. The plants of sieve_grammar.plants() are printed beside."
script = "scripts/archive/analysis/sieve_readback.py"
scripts = ["scripts/archive/analysis/sieve_readback.py"]
commit = "1fe1a020"
verdict = "cuts strongly / with reservations"
result = "cuts hard. A reader with the wheel, the key and the setting cuts the text into pieces; a machine whose text cannot be read back unambiguously (more readings at 2 units ahead above 0.10 in all 3 keys) fails. Of the 15 survivors of floors 1 to 3 it cuts out 13, of the survivors of floor 1 344 of 381 (90.3 %). Arithmetic from the pilot: the rest of the grammar 2.42e5 to 3.32e5 machines, ~18 to 25 days of computation instead of 188. · I158: Readback as a condition of the sieve (a reader with the wheel, the key and the setting must cut the text unambiguously): cuts 13 of 15 survivors of floors 1 to 3 (survivors of floor 1: 344 of 381 (90.3 %); arithmetic from the pilot: the rest 2.42e5 to 3.32e5 machines, ~18 to 25 days instead of 188)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Readback as a condition of the sieve (I158); docs/fakta/fakta.toml I158"
facts = ["I158"]
files = ["sieve_readback_pilot_run.txt"]
data_in_git = true
filled = "auto"
```

Readback as a condition of the sieve (I158)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [sieve_readback_pilot_run.txt](sieve_readback_pilot_run.txt).
