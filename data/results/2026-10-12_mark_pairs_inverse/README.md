# 2026-10-12 mark_pairs_inverse

```toml
name = "mark_pairs_inverse"
date = 2026-10-12
datum_zdroj = "git: commit e3166345, which added the oldest file"
family = ""
what = "Are the pairs of marks a substitution that can be seen in the lexicon?"
question = "The pairs of marks on the wheel read as rewrite rules, through the lexicon (RemoteFox, 12 Oct 2026: \"honestly I think those are the rewrite rules\"; and 11 Oct: a rule is a pair, and the replaced side is not in the text)."
measure = "the overlap |A and B| against its expectation under independence (hypergeometric over the N rests that occur with any edge sign), as a z-score, for every pair among the 18 commonest edge signs, at the word start and at the word end. The pairs written on the wheel as marks (`o d`, `l o`, `s y`, `a r`, `o k`, `l m`, `f o`, `d o`, `o l`, `vs`, `yf`, `vo`, `ar`) are placed in that distribution."
null = "not written"
control = "not written"
script = "scripts/archive/analysis/mark_pairs_inverse.py"
scripts = ["scripts/archive/analysis/mark_pairs_inverse.py"]
commit = "e3166345"
verdict = ""
result = "The pairs from the wheel are of two kinds and the strongest complementary pairs are not from the wheel. At the front `o d` (3rd of 153, z −7.0) and `o k` (8th, −4.8) do not meet on the remainders, `l o` (+5.5) and `y f` (+5.8) alternate; at the back `l m` (+15.9) and `o d` (+15.0) alternate most strongly (`dal`/`dam` 84×). The most complementary in the book: `o`/`q` at the front (−17.7) and `y` against `n`, `r`, `l`, `m` at the back (−32 to −15)."
zdroj_vysledku = "remotefox/remotefox_analyza_kola_pokusy.md: Are the pairs of marks a substitution that can be seen in the lexicon?"
facts = []
files = ["mark_pairs_inverse_run.txt"]
data_in_git = true
filled = "auto"
```

Are the pairs of marks a substitution that can be seen in the lexicon?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [mark_pairs_inverse_run.txt](mark_pairs_inverse_run.txt).
