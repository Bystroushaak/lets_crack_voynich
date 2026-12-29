# 2026-10-26 page_autocorrelation

```toml
name = "page_autocorrelation"
date = 2026-10-26
datum_zdroj = "git: commit 8df8e394, which added the oldest file"
family = ""
what = "Count of `e` at a gallows as a setting, experiment 28 (I202)"
question = "Does the page's number of e at the gallows follow the order of the pages (a drift or sections) or is it free per page?"
measure = "r(L) = sum (m_i - mean)(m_i+L - mean) / (n - L) over sum (m_i - mean)^2 / n, for the distances L in LAGS (steps in the list of kept pages); n - L pairs at distance L."
null = "the pages' means permuted inside the hand (NULL_DRAWS draws): z(L) = (r(L) - null mean) / null sd, and the fall z(1 - 16) = (r(1) - r(16) - null mean of the same) / its null sd."
control = "Latin from every latin_* text of data/period in the fixed substitution of word_order_operations (plant W: seam start by rule phi 0.5, local errors) on the lines and pages of each hand in its order; in a share 0.5 of the words with a high sign the e of the core set (ii) free per page, drift (page_turn_jump.drifted: a level walking along the lines in writing order, step 0.1 a line), (iii) per word. What is merged the numbers of e from 4 up."
script = "scripts/analysis/stranka/page_autocorrelation.py"
scripts = ["scripts/analysis/stranka/page_autocorrelation.py"]
commit = "8df8e394"
verdict = ""
result = "the count of `e` is a property of the page, not of the line; setting or vocabulary, not distinguished. It holds also for the same word without `e`, shifts different words of the page together and has memory only for the neighbouring page; the choice of `k`/`t` goes with it, so the page sets the core as a whole. The turn of a folio is neither a jump nor a continuity above the resolution."
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Count of `e` at a gallows as a setting, experiment 28 (I202)"
facts = []
files = ["page_autocorrelation_run.txt"]
data_in_git = true
filled = "auto"
```

Count of `e` at a gallows as a setting, experiment 28 (I202)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [page_autocorrelation_run.txt](page_autocorrelation_run.txt).
