# 2026-10-18 silent_vowels_calibration

```toml
name = "silent_vowels_calibration"
date = 2026-10-18
datum_zdroj = "git: commit f0e2509a, which added the oldest file"
family = ""
what = "Silent letters for floor 3 of the skeleton: Latin without vowels (I132)"
question = "Scribes left out vowels only now and then, not all of them. Do the plain models without a silent set still see such a text as a language?"
measure = "not written"
null = "per model and text the 5 % quantile of the bits over DRAWS shuffles of the same letters (language_model.threshold); the text is above the threshold (looks like a language) when its bits are below it. Margin = threshold - bits."
control = "p = 0 under (a) and (b) must be well below its threshold (the detectors work on the full text). Prediction (before the run): p = 0.1 still clearly a language for both, p = 0.3 still below the threshold with a smaller margin, p = 0.6 near or at the threshold for (b), still below for (a); p = 1 without the set barely or not, with the set clearly."
script = "scripts/archive/analysis/silent_vowels_calibration.py"
scripts = ["scripts/archive/analysis/silent_vowels_calibration.py"]
commit = "f0e2509a"
verdict = "holds"
result = "holds. With the silent set of vowels the check passed in 12 of 13 seam forms (letters correct 31 to 57%, bits on odd pages 2.76 to 3.26 against the lowest null 2.90 to 3.43; `seamrevov80` failed, 45% of letters, margin from the hand's null under 0.05). Without the set the same planted text passed in none of the 4 measured seams (letters correct 2 to 13%). Calibration on 4,000 letters of Latin held aside: both detectors without the set hold the text as a language even with each vowel dropped with probability 0.1 / 0.3 / 0.6 (margin from the 5% quantile of nulls trigram +1.16 / +0.96 / +0.69, bigrams of floor 3 +0.95 / +0.85 / +0.72 against +1.24 / +0.99 without dropping) and even without all vowels (+0.29 / +0.59); with the set at a complete omission +0.38 / +0.30. Sparse dropping thus does not need the set, a full omission breaks the reading of letters without the set, not the language detector itself. · I132: Floor 3 of the skeleton recognises Latin without vowels only with the silent set: the check with `--silent vowels` 12 of 13 seams (letters correct 31 to 57%), without the set 0 of 4 (2 to 13%); the detector without the set holds Latin as a language even with vowel dropping 0.1 / 0.3 / 0.6 / 1 (margin trigram +1.16 / +0.96 / +0.69 / +0.29, bigrams +0.95 / +0.85 / +0.72 / +0.59) (one device `k2c23copy4wholernearest` g2-4 B, Latin, nearest; the run without the set shortened to 4 of 13)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Silent letters for floor 3 of the skeleton: Latin without vowels (I132); docs/fakta/fakta.toml I132"
facts = ["I132"]
files = ["silent_vowels_calibration_run.txt"]
data_in_git = true
filled = "auto"
```

Silent letters for floor 3 of the skeleton: Latin without vowels (I132)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [silent_vowels_calibration_run.txt](silent_vowels_calibration_run.txt).
