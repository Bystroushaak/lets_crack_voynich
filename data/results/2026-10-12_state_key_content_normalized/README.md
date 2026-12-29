# 2026-10-12 state_key_content_normalized

```toml
name = "state_key_content_normalized"
date = 2026-10-12
datum_zdroj = "git: commit 19029872, which added the oldest file"
family = ""
what = "Do repeated words hold on to a state, and which features of the word are the key and which the content?"
question = "Two tests of the state of the device within the line, state = (quarter of the line, last glyph of the word before) (RemoteFox, 12 Oct 2026: the place in the line is only the coarse part of the state, the sharp part is the seam)."
measure = "not written"
null = "not written"
control = "not written"
script = "scripts/archive/analysis/state_key_content.py"
scripts = ["scripts/archive/analysis/state_key_content.py"]
commit = "19029872"
verdict = ""
result = "Repeated words hold on to a state almost only through the seam: the whole state 0.193 against a null of 0.172 (z +11.6), only the end of the word before 0.464 against 0.420 (z +16.4), only the quarter 0.385 against 0.371. The key is the start and the gallows (the first glyph 0.194 bit with the end of the word before), the content rather the end; the least bound are the last glyph (0.009), the count of `e` (0.006) and the ending (0.023)."
zdroj_vysledku = "remotefox/remotefox_analyza_kola_pokusy.md: Do repeated words hold on to a state, and which features of the word are the key and which the content?"
facts = []
files = ["state_key_content_normalized_run.txt"]
data_in_git = true
filled = "auto"
```

Do repeated words hold on to a state, and which features of the word are the key and which the content?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [state_key_content_normalized_run.txt](state_key_content_normalized_run.txt).
