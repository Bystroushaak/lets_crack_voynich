# 2026-10-16 kostra_inscription

```toml
name = "kostra_inscription"
date = 2026-10-16
datum_zdroj = "git: commit 5b336548, which added the oldest file"
family = ""
what = "The inscription in Latin alphabet on f66r by the skeleton of the wheel with a state (I130)"
question = "Floor 4 of the stateful breaker with the skeleton of the wheel (kostra.py): the inscription of f66r as a TEST of the hypothesis, not a filter (nothing is ruled out here). Under which configurations of the skeleton does a reading of the Latin words under the arrow encipher to the Voynich inscription above it, and do as many configurations do so on shuffled wheels and for random targets?"
measure = "not written"
null = "the same on NULL_WHEELS shuffled wheels, and NULL_TARGETS random targets: manuscript words with the glyph lengths of `otcheo daiin chty ykees chem`, grouped 2 + 1 + 2."
control = "one composing configuration planted: a random reading enciphered by a random configuration of the shard with a random key (seam rule applied) is the target; the search must list the planted configuration."
script = "scripts/archive/kostra_inscription.py"
scripts = ["scripts/archive/kostra_inscription.py"]
commit = "5b336548"
verdict = "no"
result = "no. 0 of 2,950,272 configurations compose the inscription from any reading for any target, 0 searches unfinished; for 64,524 configurations part of the readings does not fit (more different letters than items that write them). Check: the planted inscription found 14,011×, missed 0×, in 1,004 branches planting was not possible. Tier 0 of the skeleton (the seam table, `seam_constraints.py`, 30 listings × 4 ways of setting): the whole word as a unit cut off in all 120 families in at least 1 of 5 splits (81 in 5 of 5), the check passed in 115 of 120; the letter 0 of 120 in a blind check."
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: The inscription in Latin alphabet on f66r by the skeleton of the wheel with a state (I130)"
facts = []
files = ["kostra_inscription_run.txt"]
data_in_git = true
filled = "auto"
```

The inscription in Latin alphabet on f66r by the skeleton of the wheel with a state (I130)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [kostra_inscription_run.txt](kostra_inscription_run.txt).
