# 2026-10-06 variant_code

```toml
name = "variant_code"
date = 2026-10-06
datum_zdroj = "git: commit bf736773, which added the oldest file"
family = ""
what = "Is there a message in free forms when read without alignment?"
question = "Is there a message in the free variants (k/t, ch/sh, ain/aiin, e/ee), read without any alignment?"
measure = "The stream of a variant over the words that have it, in reading order inside the page; plug-in H(bit | k bits before) for k up to ORDER; gain(k) = H(bit | 1 before) - H(bit | k before)."
null = "(a) chains of the first order (the inertia of the hand, FAKTA B3) with the transitions of each page; pages with few bits use the transitions of the hand. (b) The bits of every line in random order: what the make-up of the line gives (a line has its own share of t, of aiin) without any order."
control = "not written"
script = "scripts/archive/analysis/variant_code.py"
scripts = ["scripts/archive/analysis/variant_code.py"]
commit = "bf736773"
verdict = ""
result = "it fell reliably for a code of letters in bits in eight long streams, even with slips; in four shorter ones only weakly; it replaces the weak result B8. The manuscript has against lines with shuffled bits −0.006 to +0.006 bit (−2.4 to +1.4 deviations); a planted code there +0.073 to +0.085 (27–46 deviations). The gain is made by the composition of the line, not by the order of bits. · B9: In free forms there is no code of letters in bits, even when read without alignment: the gain from a longer context is made by the composition of the line, not by the order. Reliably in eight long streams, weakly in four shorter ones (gain(k) = H(bit | 1 before) − H(bit | k before), four choices (`k`/`t`, `ch`/`sh`, `ain`/`aiin`, `e`/`ee`) × hands 1 to 3, raw transcription. Over first-order chains with six preceding bits: `k`/`t` +0.029 / +0.012 / +0.008 (9.0 / 4.9 / 3.6 deviations), `ain`/`aiin` for hand 2 +0.059 (6.6), `ch`/`sh` at most +0.009, `e`/`ee` at most +0.008. Against lines with bits in random order in 48 comparisons −2.4 to +1.8 deviations; in eight long streams (3,896 to 5,633 bits) −0.006 to +0.006 bit)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Is there a message in free forms when read without alignment?; docs/fakta/fakta.toml B9"
facts = ["B9"]
files = ["variant_code_run.txt"]
data_in_git = true
filled = "auto"
```

Is there a message in free forms when read without alignment?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [variant_code_run.txt](variant_code_run.txt).
