# 2026-10-26 wheel_e_inverse

```toml
name = "wheel_e_inverse"
date = 2026-10-26
datum_zdroj = "git: commit 73036b9b, which added the oldest file"
family = ""
what = "Which use of the wheel produces the per-page count of `e` and `i` (I224)"
question = "Which setting of the wheel writes how many e (and i) per word on a page, and does that fit the manuscript?"
measure = "exactly the measure of I219 / I220 (f66r_column_e): e = e_state_mark.parse(written).total, key = its skeleton; i = the number of i of the a family (ai+n) as i_state_mark, key = the word with the run blanked. The machine's units are joined into a string (ch is e e in the canon, a bench e X e; parse counts them as it counts the manuscript's ch / bench). sigma = f66r_column_e.page_sigma: the sd of the true page means of the excess per word over the key's mean, sqrt(var of the page means - mean sampling variance); for the machine a \"page\" is a setting. Beside: the same without a key (the raw number per word), for both. Manuscript: hands 2 and 3 (I220 holds there), hand 1 beside; his reading whe…"
null = "the pages' excesses permuted among the pages of the hand (NULL_DRAWS); f66r: the signs permuted."
control = "box.control, registered before anything is measured: plant walk = hand-shaped pages written by the machine at settings walking +-2 positions a page (every page its own Latin chunk), plant random = the same pages at settings drawn uniformly. K1 plant walk median z >= 3; K2 plant random z >= 3 in at most 0.1; K3 plant walk recovery (mean distance of the estimated to the true setting against the truth permuted) median rz >= 3. What is merged bench orders and s / r / d of sh (e_state_mark.parse counts the e of every reading alike); the plain letters into the 17 classes of the row (geo_readback)."
script = "scripts/analysis/stranka/wheel_e_inverse.py"
scripts = ["scripts/analysis/stranka/wheel_e_inverse.py"]
commit = "73036b9b"
verdict = "holds"
result = "no wave 1 machine repeats it (0 of 544 for `e` and `i`); copying pieces of the wheel cannot change the count of `i`. The wheel knows the family `a` with `n` only as `aiin` (`opaiin`, `saiin`, `aiin`, `chedaiin`, `daiin`), so the copying never gives `ain` or `aiiin`: σ_i = 0 for all machines from the build of the wheel. The count of `e` relative to the skeleton is not changed by copying a whole item either (σ_e = 0 exactly); nonzero only with a truncated half, a single sign or `e` from ring 4 (36 machines in the manuscript's band, mainly the step \"none\"). The inversion to per-page settings is below resolution (check failed: one number per page does not determine the setting). · I224: Copying pieces of the wheel cannot produce the per-page count of `i`, and the count of `e` only by truncating an item: the wheel knows the family `a` with `n` only as `aiin`, so σ_i = 0 for all wave 1 machines; copying a whole item has σ_e relative to the skeleton 0. None of the 544 machines repeats the per-page fluctuation of `e` and `i` of the manuscript. (σ_i = 0 for 544 / 544; σ_e: 507 below the band, 36 in the band, 0 above (manuscript σ_e 0.143 / 0.164, σ_i 0.155 / 0.149); `e`+`i` in the band 0 / 544)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Which use of the wheel produces the per-page count of `e` and `i` (I224); docs/fakta/fakta.toml I224"
facts = ["I224"]
files = ["wheel_e_inverse_run.txt"]
data_in_git = true
filled = "auto"
```

Which use of the wheel produces the per-page count of `e` and `i` (I224)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [wheel_e_inverse_run.txt](wheel_e_inverse_run.txt).
