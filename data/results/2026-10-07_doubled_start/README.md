# 2026-10-07 doubled_start

```toml
name = "doubled_start"
date = 2026-10-07
datum_zdroj = "git: commit 22978709, which added the oldest file"
family = ""
what = "Is the start of a word missing where it would double the sign before it?"
question = "Is the start of a word left out where it would double the glyph before it?"
measure = "Neighbouring words inside a line. Every word is its start (word_parts: qo, o, q, d, y, s, or none) and its rest. For a start p and a last glyph x of the word before: the odds that a rest stands with the start p rather than bare, after x, against the same odds after every other last glyph, pooled over the rests that are seen both ways (Mantel-Haenszel). Below 1: after x the start p is left out. The claim is about the pairs where the start would repeat the glyph before it (o after -o, y after -y, d after -d, s after -s): they should be the lowest of their start, well under 1. The other pairs show what the seam does without any doubling."
null = "not written"
control = "not written"
script = "scripts/archive/analysis/doubled_start.py"
scripts = ["scripts/archive/analysis/doubled_start.py"]
commit = "22978709"
verdict = "holds"
result = "holds. It holds for `o` and `s` in all hands and in all forms of the text, for `y` only in hand 1, for `d` unsteadily; it is not the whole rule of the seam, equally strong avoidances are also where doubling is not involved. Odds ratio after the same sign (hands 2 and 3 / hand 1): `o` after `-o` 0.10 / 0.09 (28 of 227 instead of 117), `s` after `-s` 0.03 / 0.00, `y` after `-y` 0.70 / 0.27, `d` after `-d` 0.34 / 0.73. Outside doubling: `d` after `-r` 0.07, `qo` after `-o` 0.13, `d` after `-y` attracted 11.7 times. Checks: without a rule 0.85 to 1.42, with a planted rule 0.26 / 0.46 / 0.38. · I47: The start of a word is left out where it would double the sign before it, for `o` and `s`; for `y` only in hand 1, for `d` unsteadily; the seam also has equally strong avoidances without doubling (pooled odds ratio \"remainder with start p against bare\" after ending x against the other endings, text as written, hands 2 and 3 / hand 1: `o` after `-o` 0.10 (0.05 to 0.14) / 0.09, in counts 28 of 227 instead of the expected 117 / 29 of 229 instead of 126, so four times rarer; `s` after `-s` 0.03 / 0.00; `y` after `-y` 0.70 (0.55 to 0.89) / 0.27; `d` after `-d` 0.34 (0.06 to 0.67) / 0.73. Six forms: `o` 0.08 to 0.14 and always the lowest of its row. Without doubling: `d` after `-r` 0.07, after `-s` 0.01, after `-y` 11.7; `o` after `-n` 7.2; `qo` after `-l` 0.18; `y` after `-l` 0.19)"
zdroj_vysledku = "remotefox/remotefox_analyza_kola_pokusy.md: Is the start of a word missing where it would double the sign before it?; docs/fakta/fakta.toml I47"
facts = ["I47"]
files = ["doubled_start_run.txt"]
data_in_git = true
filled = "auto"
```

Is the start of a word missing where it would double the sign before it?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [doubled_start_run.txt](doubled_start_run.txt).
