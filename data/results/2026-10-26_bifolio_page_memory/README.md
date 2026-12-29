# 2026-10-26 bifolio_page_memory

```toml
name = "bifolio_page_memory"
date = 2026-10-26
datum_zdroj = "git: commit d2637175, which added the oldest file"
family = ""
what = "Page memory across double leaves (I209)"
question = "I202 by bifolia: is the page's number of e at the gallows (and bare / k-t) set per bifolium, per page, or does it follow the order of reading? (RemoteFox 26 Oct 2026: the pages were rebound, Layfield & Davis 2026b see the bifolium as the unit; I202 measured its memory on the neighbouring page in today's foliation.)"
measure = "page_turn_jump.page_values (the I202 measure: per page the mean over the words with a high sign, core of lamac_ramstav.core_span: e = the number of e in the core capped at 4, bare = the share of cores without e, k/t = the share of k among cores with k or t first); D = the squared difference of two pages' means. raw z of a category = (null mean - mean D) / null sd (positive: more alike than two random pages). matched (the rule's statistic, z Bn): for every pair of the category the mean D of the hand's pairs of DIFFERENT bifolia at the same distance in today's order (+-1, +-2 ... up to MAX_WIDEN pages when none), minus its own D, averaged: a bifolium alike beyond what the order of reading giv…"
null = "the page means permuted among the hand's pages (NULL_DRAWS), the categories fixed."
control = "box.control, plants on the lines and pages of each hand (plant W, Latin of every latin_* text of data/period long enough to cover the whole hand, 4 % local errors), in a share SHARE of the words with a high sign the e of the core set per bifolium, per page (gallows_e_setting.set_core_e), drifting along the lines in writing order (page_turn_jump.drifted), or not at all (base). Checks per hand: the bifolium plant z Bn >= 3 in at least 0.9 of the texts; page, drift and base in at most 0.1."
script = "scripts/analysis/stranka/bifolio_page_memory.py"
scripts = ["scripts/analysis/stranka/bifolio_page_memory.py"]
commit = "d2637175"
verdict = "no"
result = "no for hands 1 and 2, hand 3 undecided. z +0.5 / +1.3 / +0.1, power 1.00 (check: plant across the double leaf 19 and 18 of 20, page and drift 0 of 20); hand 3 failed the check (12 of 20, 16 pairs). The unit of the setting is the page or the order of writing, not the folio; support for drift in the order of writing (RemoteFox 6 Oct: \"they turned the page wheel by a small number\"). The prediction voynich-24 (the sides of a double leaf similar like neighbouring pages) not met. · I209: Page memory does not go across double leaves: non-adjacent sides of the same double leaf are not more similar in the count of `e` at a gallows than pairs of other double leaves at the same distance (hands 1 and 2); the unit is the page or the order of writing. Hand 3 undecided. (z Bn of the hands +0.5 / +1.3 / +0.1, power 1.00; mean D the same folio 0.152 / 0.092 / 0.129, the same double leaf non-adjacent 0.185 / 0.087 / 0.158, adjacent pages of other double leaves 0.171 / 0.135 / 0.060)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Page memory across double leaves (I209); docs/fakta/fakta.toml I209"
facts = ["I209"]
files = ["bifolio_page_memory_run.txt"]
data_in_git = true
filled = "auto"
```

Page memory across double leaves (I209)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [bifolio_page_memory_run.txt](bifolio_page_memory_run.txt).
