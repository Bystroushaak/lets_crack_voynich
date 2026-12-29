# 2026-10-06 seam_as_shift

```toml
name = "seam_as_shift"
date = 2026-10-06
datum_zdroj = "git: commit 026d6f0c, which added the oldest file"
family = ""
what = "Is the seam a turn of the wheel? (one distribution of starts shifted around a circle)"
question = "Is the seam a wheel being turned: are the starts of words after different endings one distribution, shifted?"
measure = "For every common last glyph of a word (at least FLOOR pairs) the entropy of the first glyph of the next word inside the line, with its spread over RESAMPLES resamplings; and for every two endings the distance of their sorted shares (half the sum of absolute differences), against the same distance for two samples of those sizes drawn from one sorted distribution (their pooled one): the share of draws at least as far apart. A small share means the two endings cannot be one distribution shifted."
null = "not written"
control = "not written"
script = "scripts/archive/analysis/seam_as_shift.py"
scripts = ["scripts/archive/analysis/seam_as_shift.py"]
commit = "026d6f0c"
verdict = ""
result = "it falls reliably: the seam is not one distribution shifted around a circle. After different word endings the starts of the next word are unequal in different ways: entropy from 2.21 (`-n`, 3,487 pairs) to 3.19 bit (`-o`, 302 pairs), at an uncertainty of about ±0.05 for frequent endings; a planted shift gives 2.83 to 2.97. The range is 0.3 to 1.3 bit in all forms and in all hands. The closest pair of endings `-y` and `-l` (distance 0.03 to 0.09) is not one distribution even there. Every setting therefore has its own table, not the same one turned. · I43: The seam is not one distribution of starts shifted around a circle (entropy of the first sign of the next word after a word ending, hands 2 and 3, as written: `-n` 2.21, `-s` 2.29, `-r` 2.39, `-l` 2.77, `-y` 2.78, `-d` 2.83, `-o` 3.19 (spread from ±0.03 for `-y` to −0.20 / +0.11 for `-d`); range in the other forms and in the other hands 0.28 to 1.32 bit. `-y` and `-l`: distance of the sorted shares 0.03 to 0.09 for hands 2 and 3, mildest rejection in the text into separate words and in the bucket of the corpus (1.5 to 3 %), it is not one distribution even there; for hand 1 0.18 to 0.21)"
zdroj_vysledku = "remotefox/remotefox_analyza_kola_pokusy.md: Is the seam a turn of the wheel? (one distribution of starts shifted around a circle); docs/fakta/fakta.toml I43"
facts = ["I43"]
files = ["seam_as_shift_run.txt"]
data_in_git = true
filled = "auto"
```

Is the seam a turn of the wheel? (one distribution of starts shifted around a circle)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [seam_as_shift_run.txt](seam_as_shift_run.txt).
