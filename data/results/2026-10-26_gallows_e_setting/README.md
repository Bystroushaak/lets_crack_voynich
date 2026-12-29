# 2026-10-26 gallows_e_setting

```toml
name = "gallows_e_setting"
date = 2026-10-26
datum_zdroj = "git: commit 8ef06b16, which added the oldest file"
family = ""
what = "Count of `e` at a gallows as a setting, experiment 28 (I202)"
question = "Is the number of e at the gallows a setting (held between words for a line or a page, the same word another core) or part of the page's vocabulary? A setting changes per line or per page and holds between words; content does not."
measure = "P(the same value) over pairs of words with a high sign: (a) next to each other in a line, (a2) the same line two or more words apart, (b) the same page, different lines, (c) the same hand, different pages (exact pair counts). Line excess = (a)/(b), at a distance (a2)/(b); page excess = (b)/(c). Added after the test run (see the changes of the tool): (b1) neighbouring lines of the page, (bp) the same paragraph in other lines; the line against its neighbour line (a2)/(b1), the drift of the page (b1)/(b), the paragraph (bp)/(b). Every ratio also over pairs of different words only (P(same feature, another word))."
null = "line: the words dealt anew inside their page (NULL_DRAWS draws): the line goes, the page stays; the line excess is reported as real / null mean and z. page: the words dealt across the hand (NULL_DRAWS draws). Inner: the same with the first and the last word of every line left out (the place in the line)."
control = "Latin from every latin_* text of data/period in the fixed substitution of word_order_operations (as plant W of core_vocabulary: the seam start by rule phi 0.5, local errors) on the lines and pages of hand 2; in a share of the words with a high sign the e of the core replaced by a number drawn from the hands' pooled numbers of e in the core, set (i) per line, (ii) per page, (iii) per word; the e stand after the first high unit (the cut gives back exactly the number set). Shares SHARES; the pass rules on the first. Added after the test run: (iv) per paragraph (it must give (bp)/(b) and leave (a2)/(b1) at 1); (v) content: the number fixed per word type (the word without the e of its core), in…"
script = "scripts/analysis/stranka/gallows_e_setting.py"
scripts = ["scripts/analysis/stranka/gallows_e_setting.py"]
commit = "8ef06b16"
verdict = ""
result = "the count of `e` is a property of the page, not of the line; setting or vocabulary, not distinguished. It holds also for the same word without `e`, shifts different words of the page together and has memory only for the neighbouring page; the choice of `k`/`t` goes with it, so the page sets the core as a whole. The turn of a folio is neither a jump nor a continuity above the resolution."
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Count of `e` at a gallows as a setting, experiment 28 (I202)"
facts = []
files = ["gallows_e_setting_run.txt"]
data_in_git = true
filled = "auto"
```

Count of `e` at a gallows as a setting, experiment 28 (I202)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [gallows_e_setting_run.txt](gallows_e_setting_run.txt).
