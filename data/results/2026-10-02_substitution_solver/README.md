# 2026-10-02 substitution_solver

```toml
name = "substitution_solver"
date = 2026-10-02
datum_zdroj = "mtime of the oldest file (in git only since the initial import 3c3488a4)"
family = ""
what = "Strict-substitution cracker against 463 texts"
question = "Simple substitution, solved by brute search, against every text of the corpus. (RemoteFox, 2 Oct 2026: \"map the glyphs to our alphabet, rotate letters until it starts to sound like a language\")"
measure = "not written"
null = "not written"
control = "not written"
script = "scripts/archive/substitution_solver.py"
scripts = ["scripts/archive/substitution_solver.py"]
commit = "3c3488a4"
verdict = "holds"
result = "holds only for strict 1:1 substitution with word spaces. The cracker cracks every text (worst 96.5 % of letters), Voynich under none (lowest 3.77–3.88; another book of the same language 2.8–3.7). Latin with free forms and ligatures gives 3.4–5.9, so such a script is not excluded."
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Lamač přísné záměny proti 463 textům"
facts = []
files = ["substitution_solver.tsv"]
data_in_git = true
filled = "auto"
```

Strict-substitution cracker against 463 texts

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [substitution_solver.tsv](substitution_solver.tsv).
