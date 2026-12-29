# 2026-10-12 f57v_index_setting_34

```toml
name = "f57v_index_setting_34"
date = 2026-10-12
datum_zdroj = "git: commit e3166345, which added the oldest file"
family = ""
what = "Is the row an alphabet in order and the beak of ring 4 a setting?"
question = "Alberti's index on the wheel: after every word the pointer `v` of the fourth ring is set under the last sign of the word just written (in the row of seventeen), and the next word is read as the row places above its signs on the fourth ring. Is the text then in one alphabet? (RemoteFox, 12 Oct 2026: \"maybe one letter is enough ... what would then be set is v, the beak on ring 4\".)"
measure = "index of coincidence of the output (row places 1..17 of all readable signs), and the share of signs that can be read. Null: the same text with the setting taken from a random other word of the same page (300 draws)."
null = "not written"
control = "a text of the same shape enciphered by this very device from random plaintext places with a skewed distribution (Zipf over 17 places), so that a right setting shows up as a high index."
script = "scripts/archive/analysis/f57v_index_setting.py"
scripts = ["scripts/archive/analysis/f57v_index_setting.py"]
commit = "e3166345"
verdict = "no"
result = "no, in all three."
zdroj_vysledku = "remotefox/remotefox_analyza_kola_pokusy.md: Is the row an alphabet in order and the beak of ring 4 a setting?"
facts = []
files = ["f57v_index_setting_34_run.txt"]
data_in_git = true
filled = "auto"
```

Is the row an alphabet in order and the beak of ring 4 a setting?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [f57v_index_setting_34_run.txt](f57v_index_setting_34_run.txt).
