# 2026-10-08 f66r_line_parts

```toml
name = "f66r_line_parts"
date = 2026-10-08
datum_zdroj = "git: commit 3484dd42, which added the oldest file"
family = ""
what = "What does the sign before a line do with the text of the line on f66r and f49v?"
question = "What does the sign before a line of leaf f66r (and the word of the column to the left of it) do with the words of the line? (theory 1 of remotefox_analyza_spojeni_dokumentu.md; RemoteFox, 8 Oct 2026: \"the sign of the wheel says what is not written in the lines beside the word\")"
measure = "not written"
null = "The signs dealt anew among the lines of the leaf, DEALS times (FORM_DEALS in the other forms). It keeps the lines whole, so what lines have in common by themselves is not counted as the sign's work."
control = "The signs are dealt at random and a rule is planted into the lines of the leaf: under one sign the final y is written as l; under every sign a word without a beginning gets the sign in front; under every sign a word ending with the sign loses it; each in all, half or a quarter of the words. The same measures are run CONTROL_RUNS times and the share of runs that see the rule (under 5 %) is printed; with nothing planted, and with the words dealt anew among the lines, they must see nothing."
script = "scripts/archive/analysis/f66r_line_parts.py"
scripts = ["scripts/archive/analysis/f66r_line_parts.py"]
commit = "3484dd42"
verdict = "weak / with reservations"
result = "weak. A table \"sign → what happens\" from the folios f66r (32 lines) and f49v (26 lines) does not come out: of 147 measures twelve came out under 5 % (by chance about 7.4), one under 1 % (by chance about 1.5) and the rarest (0.96 %) does not remain after multiplying by the number of measures. · I72: The sign before a line on f66r and f49v does nothing with the words of the line that could be read off (147 measures on the text as written (whole tables sign × part of word, substitutions, shared words, the sign itself in words, blocks, agreement between folios, candidates on lines of the book): under 5 % 12 (by chance about 7.4), under 1 % 1 (about 1.5), rarest 0.96 %. Words ending with the item of the 4th ring of their block 16 against 27.7 (3.7 % from one side, 7.4 % from both; without the item `y` 12 against 17.4). Pairs of words with the same core in lines of the same sign: f66r 50 against 79.4 (1.3 % from below), f49v 70 against 42.8 (0.96 % from above). Words in the line under a sign begin with it: f66r 25 against 15.6 (3.4 % from one side, 6.8 % from both), f49v 0 against 3.5 (1.7 % from below). Words ending with the sign of their line: f66r 18 against 25.2 (6.6 %), f49v 11 against 11.7)"
zdroj_vysledku = "remotefox/remotefox_analyza_kola_pokusy.md: What does the sign before a line do with the text of the line on f66r and f49v?; docs/fakta/fakta.toml I72"
facts = ["I72"]
files = ["f66r_line_parts_run.txt", "f66r_line_parts_run_first.txt"]
data_in_git = true
filled = "auto"
```

What does the sign before a line do with the text of the line on f66r and f49v?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [f66r_line_parts_run.txt](f66r_line_parts_run.txt), [f66r_line_parts_run_first.txt](f66r_line_parts_run_first.txt).
