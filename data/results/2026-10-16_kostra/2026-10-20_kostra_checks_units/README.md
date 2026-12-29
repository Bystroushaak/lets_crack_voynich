# 2026-10-20 kostra_checks_units

```toml
name = "kostra_checks_units"
date = 2026-10-20
datum_zdroj = "git: commit 7acabcd0, which added the oldest file"
family = "kostra"
what = "Checks of the skeleton tiers in the alphabet of units (I139)"
question = "The skeleton of the wheel cipher (RemoteFox, 16 Oct 2026): one module that enciphers a plain text and unwinds a Voynich text for every branch of the skeleton read off the wheel of f57v, the floors 1 to 5 of the stateful breaker build on it (kostra_fingerprints, kostra_unwind, kostra_alphabet, kostra_inscription, kostra_anneal). Everything below is a hypothesis of RemoteFox: it sets the order of the runs, never what is ruled out; only a measurement with a passed control rules out."
measure = "not written"
null = "not written"
control = "check(skeleton): a plain text enciphered by the skeleton itself (random key and page settings) must unwind at its true settings with every word parsed and the true items among the candidates; run for every branch by tests/test_kostra.py."
script = "scripts/archive/kostra.py"
scripts = ["scripts/archive/kostra.py"]
commit = "7acabcd0"
verdict = "holds"
result = "holds. Tier 1 (fingerprints) passed in all 13 branches for a turn per word and per letter (power 11 to 12 %, the same as in the old reading). Tier 2 (unrolling onto places of the wheel, measure v2 without a penalty) passed in 13 of 13: the planted text 3.23 to 3.93 bits per letter against nulls of 4.02 to 4.54, power 100 % (one branch 75 %). Tier 3 (Latin alphabet on the row, Viterbi) passed in 10 of 13: the planted text reads 44 to 57 % of letters correctly and the bits lie below all nulls; three branches did not pass (7 %, 33 %, and 44 % above one null). In the old reading tier 3 passed in 7 to 8 of 13 (I132). Tier 1 cuts off only 11 to 12 % of bad steps (that is its power), so it is left out as a sieve; into the queue go, after the brute force, tier 2 over all configurations (`--all`, 3,072 jobs, suffix `_sb`) and after it tier 3 (1,776 jobs, without the three seam branches whose check did not pass). · I139: Checks of the skeleton tiers in the alphabet of units: tier 1 13 of 13 branches (power 11 to 12 %), tier 2 without a penalty 13 of 13 (3.23 to 3.93 bits against nulls of 4.02 to 4.54, power 100 %), tier 3 10 of 13 (44 to 57 % of letters) (one device, plant coverage 1.0)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Checks of the skeleton tiers in the alphabet of units (I139); docs/fakta/fakta.toml I139"
facts = ["I139"]
files = ["kostra_checks_units_run.txt"]
data_in_git = true
filled = "auto"
```

Checks of the skeleton tiers in the alphabet of units (I139)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [kostra_checks_units_run.txt](kostra_checks_units_run.txt).
