# 2026-10-12 content_distance_profile

```toml
name = "content_distance_profile"
date = 2026-10-12
datum_zdroj = "git: commit 56a5f629, which added the oldest file"
family = ""
what = "Does the content of words in order along the line have a structure, without a language?"
question = "The order found in the core of the word along the line (content_sequence_mi: the core as a number, loops x count of e, keeps 0.04 bits between neighbours beyond the seam and the drift): is it a chain from word to word, or a state that holds for several words, or the line as a whole? (RemoteFox, 12 Oct 2026 evening.)"
measure = "not written"
null = "not written"
control = "not written"
script = "scripts/archive/analysis/content_distance_profile.py"
scripts = ["scripts/archive/analysis/content_distance_profile.py"]
commit = "56a5f629"
verdict = "yes, small and robust"
result = "yes, small and robust. Above the null that holds both the seam and the place, distance 1, hands 1/2/3: loops × number of `e` 0.042/0.038/0.050 bit (z +12/+10/+17), ending 0.029/0.051/0.038, core 0.030/0.047/0.046. The tie stays flat out to four words in hand 1, two words and then nothing in hands 2 and 3."
zdroj_vysledku = "remotefox/remotefox_analyza_kola_pokusy.md: Does the content of words in order along the line have a structure, without a language?"
facts = []
files = ["content_distance_profile_run.txt"]
data_in_git = true
filled = "auto"
```

Does the content of words in order along the line have a structure, without a language?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [content_distance_profile_run.txt](content_distance_profile_run.txt).
