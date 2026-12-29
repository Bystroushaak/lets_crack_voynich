# 2026-10-26 e_i_one_knob

```toml
name = "e_i_one_knob"
date = 2026-10-26
datum_zdroj = "git: commit 863bcd56, which added the oldest file"
family = ""
what = "One setting of the page, or two knobs: does a page that shifts its number of e also shift its number of i?"
question = "One setting of the page, or two knobs: does a page that shifts its number of e also shift its number of i?"
measure = "Pearson r over the pages between the e shift and the i shift, both centred inside every hand, so the pooled unit \"hands 2+3\" never correlates the levels of the hands."
null = "the i shifts permuted among the pages of every hand (the e shifts stay), NULL_DRAWS draws; excess = r - null mean, z = excess / null sd."
control = "box.control, free flow, on the manuscript itself: in each hand the e values and the i values dealt inside every key (nothing of the page left), then planted, then 4 % scribal slips (bench_shape_page.slips) on both. \"one state s\": every page draws one rank q in [0, 1) and prefers the e value and the i value at that rank among the hand's distinct values; the minority page plant of I219 / I220 (bench_shape_page.page_plant, minority: share s of the tokens whose key has the value and where it is not the key's dominant one) with these coupled preferences. \"two states s\": the same with one rank for e and another for i. \"0 dealt\". Shares 0.2 and 0.4 (the page plants of I219 / I220). REPLICATES text…"
script = "scripts/analysis/stranka/e_i_one_knob.py"
scripts = ["scripts/analysis/stranka/e_i_one_knob.py"]
commit = "863bcd56"
verdict = "with reservations"
result = "I222: The shift of the count of `e` and the shift of the count of `i` across pages are almost unrelated: one common state of the strength of I219 / I220 is not there, partial sharing the test does not exclude (weak). (hands 2+3 r +0.16 (z 1.38, power 0.61), hand 2 +0.26, hand 3 +0.01, hand 1 −0.02; plant of one state 0.4 r 0.64 to 0.86)"
zdroj_vysledku = "docs/fakta/fakta.toml I222"
facts = ["I222"]
files = ["e_i_one_knob_run.txt"]
data_in_git = true
filled = "auto"
```

One setting of the page, or two knobs: does a page that shifts its number of e also shift its number of i?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [e_i_one_knob_run.txt](e_i_one_knob_run.txt).
