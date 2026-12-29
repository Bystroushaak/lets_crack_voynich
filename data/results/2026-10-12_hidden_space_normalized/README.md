# 2026-10-12 hidden_space_normalized

```toml
name = "hidden_space_normalized"
date = 2026-10-12
datum_zdroj = "git: commit 19029872, which added the oldest file"
family = ""
what = "Does some glyph behave like a space?"
question = "Is there a glyph that behaves like a space, so that the visible spaces could be steps of the device and the boundaries of the plaintext words lie inside the written words? (RemoteFox, 12 Oct 2026: a sign on the wheel that is never written could be the space; then the visible spaces are not the spaces of the plaintext.)"
measure = "not written"
null = "not written"
control = "not written"
script = "scripts/archive/analysis/hidden_space.py"
scripts = ["scripts/archive/analysis/hidden_space.py"]
commit = "19029872"
verdict = "the prediction did not come out"
result = "the prediction did not come out. The prediction that a space interrupts memory the most did not come out. Across a space the glyph after it keeps 5.8 % of its entropy, across `a` 2.2 %, `sh` 3.4 %, `t` 3.7 %, `k` 4.3 %, `p` 5.4 %, `ch` 5.6 %; `o`, `d`, `y`, `s`, `e` carry memory (10 to 37 %)."
zdroj_vysledku = "remotefox/remotefox_analyza_kola_pokusy.md: Does some glyph behave like a space?"
facts = []
files = ["hidden_space_normalized_run.txt"]
data_in_git = true
filled = "auto"
```

Does some glyph behave like a space?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [hidden_space_normalized_run.txt](hidden_space_normalized_run.txt).
