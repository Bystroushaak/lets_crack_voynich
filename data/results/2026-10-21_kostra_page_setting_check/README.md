# 2026-10-21 kostra_page_setting_check

```toml
name = "kostra_page_setting_check"
date = 2026-10-21
datum_zdroj = "git: commit f9cbc9b7, which added the oldest file"
family = ""
what = "Floor 2, measure v3, k 0, seamnone, form B: the true wheel k4c23signs2signrnearest gives d -0.392, its null wheels about -0.05, with the same 59 settings each."
question = "Floor 2, measure v3, k 0, seamnone, form B: the true wheel k4c23signs2signrnearest gives d -0.392, its null wheels about -0.05, with the same 59 settings each. Which of two explanations holds? (a) freedom: the 59 substitution tables of the true wheel differ more among themselves than those of the null wheels, so the free setting per page has more real choice and fits noise; (b) pages: the tables of the true wheel really fit single pages (a page has its own turn)."
measure = "1 diversity per device: distinct tables of the 59, mean pairwise distance of two tables (share of the items writing a different piece), distinct pieces per setting; and on the manuscript the mean number of settings tied at a page's best coverage (the choice the hard EM of kostra.align_by_coverage gets). 2 held-out halves: every page split into two halves, alternately by words inside every line (A the 1st, 3rd ... word, B the 2nd, 4th ...; seamnone at k 0 parses a word the same wherever it stands). Each half is aligned alone as the run aligns a text (kostra_unwind.bits_cut: coverage, ties by hard EM). Bits per cut letter of B (EM over B's letters) at: B@A the page settings chosen on A; B@B c…"
null = "the null wheels of the run (kostra.shuffled_device, seeds 1..NULLS), and the shuffled text of the run (kostra_unwind.texts_v3: the words shuffled across all lines and pages) for every device."
control = "(b) needs transfer of the true wheel on the manuscript above every null wheel's and above its own on the shuffled text, where no page has anything of its own. The predictions are printed before measuring."
script = "scripts/archive/kostra_page_setting_check.py"
scripts = ["scripts/archive/kostra_page_setting_check.py"]
commit = "f9cbc9b7"
verdict = ""
result = "not written"
zdroj_vysledku = ""
facts = []
files = ["kostra_page_setting_check_run.txt"]
data_in_git = true
filled = "auto, výsledek nezapsán"
```

Floor 2, measure v3, k 0, seamnone, form B: the true wheel k4c23signs2signrnearest gives d -0.392, its null wheels about -0.05, with the same 59 settings each.

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git. There is no result in FAKTA or in an experiment record that would name the files.

Files: [kostra_page_setting_check_run.txt](kostra_page_setting_check_run.txt).
