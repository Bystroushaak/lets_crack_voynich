# 2026-10-13 wheel_pair_rules

```toml
name = "wheel_pair_rules"
date = 2026-10-13
datum_zdroj = "git: commit 3898f9e0, which added the oldest file"
family = ""
what = "Primitive rewrite rules from the pairs of marks on the wheel"
question = "Primitive rewrite rules from the pairs of marks on the wheel (RemoteFox, 13 Oct 2026: \"completely primitive moronic rewrite rules, like when you run into `o d` then replace `o` with `d` ... from the start of the word to the endings ... with other pairs that are ±6 boxes beside in the same wheel\")."
measure = "Of the words a rule changes, the share whose rewritten form is a word of the book (the types of the paragraphs of all hands). A rule that turns words of the book into other words of the book is a rule the text \"knows\"; one that turns them into nothing is not. Null: 200 random ordered pairs drawn from the fifteen commonest glyphs (the wheel's pairs are all common glyphs; with rare glyphs the null is skewed to zero) with the same statistic; the rank of the wheel's pair among them."
null = "not written"
control = "none needed for the null (it is the same statistic on random pairs); a planted check is the trivial rule A -> A (share 1.0 by construction) and is not run."
script = "scripts/archive/analysis/wheel_pair_rules.py"
scripts = ["scripts/archive/analysis/wheel_pair_rules.py"]
commit = "3898f9e0"
verdict = "no"
result = "no. `d` → `o`, `s` → `y`, `m` → `l` in the top 10 % of random pairs, the rest in the middle of the null; windows of ±6 places add nothing. · no. The best `d` → `o` 0.50 (20th of 200 random), `s` → `y` 0.55 (12th), `m` → `l` 0.61 (6th, only 105 words); with 24 tests two below 5 % are expected. The other pairs 0.01 to 0.28, in the middle of the null (mean 0.19). Windows of ±6 places add nothing."
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Primitive rewrite rules from the pairs of marks on the wheel; remotefox/remotefox_analyza_kola_pokusy.md: Are the pairs of marks on the wheel primitive rewrite rules?"
facts = []
files = ["wheel_pair_rules_run.txt"]
data_in_git = true
filled = "auto"
```

Primitive rewrite rules from the pairs of marks on the wheel

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [wheel_pair_rules_run.txt](wheel_pair_rules_run.txt).
