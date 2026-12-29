# 2026-10-26 sieve_word_length_gate

```toml
name = "sieve_word_length_gate"
date = 2026-10-26
datum_zdroj = "git: commit 35aacdf5, which added the oldest file"
family = ""
what = "Sieve measure 4: axis F into the manuscript's regime (I205)"
question = "over real cores of the space (l2xd, floor-1 survivors, a uniform sample by the space's permutation), for every unit C x null mode x F of sieve_grammar.F_GRID: the text's M22, and whether it lies inside the manuscript's band of its hand (sieve_axes.bands, the run's band: canon reading, hull over both bench readings). And the analytic floor: with inside nulls every letter's piece draws F/(1-F) null pieces on average, so a word of n pieces of mean length L has about n L / (1-F) coarse symbols."
measure = "share of texts inside the band per cell (C x null x F); min M22 over the cores per cell; the core's static mean piece length (sieve_axes.static \"length\")."
null = "none: a descriptive scan of what the generator writes."
control = "the manuscript's band itself (printed per hand)."
script = "scripts/archive/sieve_word_length_gate.py"
scripts = ["scripts/archive/sieve_word_length_gate.py"]
commit = "35aacdf5"
verdict = "check failed"
result = "check failed. Within the manuscript yes (the plant passes, negative machines fail in all three hands, the manuscript lies in the bands); within the plants no: a garbled machine passes 9 of 23, substitution 8 of 23, blind 3 of 23, foreign plants with the same scribe 43.5 % of pairs, with drawn scribes the plant passes only 10 of 23. The kept set (13 conditions) is selected only by the success of plants of the same scribe model, so exactly the discriminating conditions dropped out: a sieve of the scribe, not of the mechanism."
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Sieve measure 4: axis F into the manuscript's regime (I205)"
facts = []
files = ["sieve_word_length_gate_run.txt"]
data_in_git = true
filled = "auto"
```

Sieve measure 4: axis F into the manuscript's regime (I205)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [sieve_word_length_gate_run.txt](sieve_word_length_gate_run.txt).
