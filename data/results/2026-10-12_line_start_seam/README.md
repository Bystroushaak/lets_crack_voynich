# 2026-10-12 line_start_seam

```toml
name = "line_start_seam"
date = 2026-10-12
datum_zdroj = "git: commit a0ac4b5d, which added the oldest file"
family = ""
what = "Is the extra letter at the start of a line the same as the last sign of the word before?"
question = "Is the extra letter in front of the first word of a line the same thing as the last glyph of the word before, i.e. does it set the next word by the same table as the seam? (RemoteFox, 12 Oct 2026: on the leaves f49v and f76r the sign before the line is written out; in the text it is glued to the first word, and it is there so that there is something to set the wheel by.)"
measure = "bits saved per pair by a table of first glyphs given the key (part_attention.gain, add-alpha), with the table learned on SEAM and tested on EXTRA (and on LEAVES). Ceilings: the table learned on half of EXTRA tested on the other half (what the extra letters themselves support), and SEAM learned on half of SEAM tested on the other half. Null: the extra letters shuffled among the EXTRA pairs before testing, 200 draws (and the same for LEAVES). Side by side, for the keys both have: the distribution of the first glyph after the key in SEAM and in EXTRA. By language A and B (the seam differs by hand). Prediction before measuring: if the extra letter plays the part of the last glyph of a previous…"
null = "not written"
control = "not written"
script = "scripts/archive/analysis/line_start_seam.py"
scripts = ["scripts/archive/analysis/line_start_seam.py"]
commit = "a0ac4b5d"
verdict = "partly"
result = "partly. The seam on the extra pairs saves 0.24 bit (A) and 0.36 (B), null −0.11 and −0.09, ceiling 0.51 and 0.62. After the extra letter `q` never stands (after `-y` inside a line in 33 %). On f49v the sign before the line does not predict the first sign (−0.13, null −0.12), on f76r weakly (0.08, null −0.6)."
zdroj_vysledku = "remotefox/remotefox_analyza_kola_pokusy.md: Is the extra letter at the start of a line the same as the last sign of the word before?"
facts = []
files = ["line_start_seam_run.txt"]
data_in_git = true
filled = "auto"
```

Is the extra letter at the start of a line the same as the last sign of the word before?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [line_start_seam_run.txt](line_start_seam_run.txt).
