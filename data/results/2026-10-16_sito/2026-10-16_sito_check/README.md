# 2026-10-16 sito_check

```toml
name = "sito_check"
date = 2026-10-16
datum_zdroj = "git: commit 8ed53a97, which added the oldest file"
family = "sito"
what = "Check of the sieve on an unseen text and against the manuscript (I127)"
question = "Does the sieve (lamac_sito.py, measures v3: both sides in the alphabet of the wheel) know the right program when it sees one? Test 2 of the audit (docs/studie/e_audit_testu_lamacu.md); RemoteFox, 16 Oct 2026."
measure = "not written"
null = "not written"
control = "not written"
script = "scripts/archive/analysis/sito_check.py"
scripts = ["scripts/archive/analysis/sito_check.py"]
commit = "8ed53a97"
verdict = "holds"
result = "the sieve recognises the program; French does not fall around into the shape of the manuscript. Unseen text (reference = cipher P from another sample of ofr): P first of 201, 29/36 against a null of 21, 7 measures ahead of the second. Shuffled reference: P third, no program by more than +5. Manuscript: odd pages B in the ranges of the even ones 36/36; P against the manuscript 5/36 at a null of 9, the best of 200 programs 8/36, gain at most +3. Interpretation: the family \"letter = item, the wheel turned only per page and line\" does not produce from French a text of the shape of the manuscript in 36 measures; I122 and I124 thereby hold as \"no\" for this family, not for the wheel in general. · I127: The sieve recognises the right program on an unseen text, but a French cipher does not fall around into the ranges of the manuscript: the planted `k2 below proj_below` first of 201, 29/36 against a null of 21, 7 measures ahead of the second; against the manuscript 5/36 at a null of 9, the best of 200 programs 8/36, gain ≤ +3; odd pages B in the ranges of the even ones 36/36 (the family \"letter = item, turn per page/line\" does not produce from ofr a text of the shape of the manuscript in 36 measures; I122 and I124 = no for this family; only ofr, 36 measures do not see turning (I128))"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Check of the sieve on an unseen text and against the manuscript (I127); docs/fakta/fakta.toml I127"
facts = ["I127"]
files = ["sito_check_run.txt"]
data_in_git = true
filled = "auto"
```

Check of the sieve on an unseen text and against the manuscript (I127)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [sito_check_run.txt](sito_check_run.txt).
