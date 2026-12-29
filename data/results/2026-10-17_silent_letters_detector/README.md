# 2026-10-17 silent_letters_detector

```toml
name = "silent_letters_detector"
date = 2026-10-17
datum_zdroj = "git: commit 09353142, which added the oldest file"
family = ""
what = "Fixed silent letters (RemoteFox, 17 Oct 2026): the scribe drops a fixed small set of letters (say the vowels) before enciphering the rest with the wheel."
question = "Fixed silent letters (RemoteFox, 17 Oct 2026): the scribe drops a fixed small set of letters (say the vowels) before enciphering the rest with the wheel. Does our language detector still see such a text as a language?"
measure = "per window: gap = mean null bits - real bits, z = gap / sd of the null draws. Over the windows: mean gap, median z, the 5th percentile of z, and the share of windows the p3 verdict would pass (real below each of 3 null draws by MARGIN 0.05, `p3ok`) and below all NULL_DRAWS draws by MARGIN (`all`, the best of 30 wrong keys or shuffles). Reliable from = the shortest length from which on (to 4000) at least 95 % of windows have z >= 3."
null = "per window NULL_DRAWS draws of each: `inword` = the same modified window with the letters shuffled inside every word (keeps the letters and the word lengths, loses the order); `subst` = the window under a random permutation of the model's alphabet (what a wrong key gives; floor 3's null of random letter orders on the row). Under (a) the permutation runs over all 17 letters, so it can put vowels back into the text."
control = "not written"
script = "scripts/archive/analysis/silent_letters_detector.py"
scripts = ["scripts/archive/analysis/silent_letters_detector.py"]
commit = "09353142"
verdict = ""
result = "not written"
zdroj_vysledku = ""
facts = []
files = ["silent_letters_detector_run.txt"]
data_in_git = true
filled = "auto, výsledek nezapsán"
```

Fixed silent letters (RemoteFox, 17 Oct 2026): the scribe drops a fixed small set of letters (say the vowels) before enciphering the rest with the wheel.

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git. There is no result in FAKTA or in an experiment record that would name the files.

Files: [silent_letters_detector_run.txt](silent_letters_detector_run.txt).
