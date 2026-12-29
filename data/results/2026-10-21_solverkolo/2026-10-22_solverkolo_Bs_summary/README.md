# 2026-10-22 solverkolo_Bs_summary

```toml
name = "solverkolo_Bs_summary"
date = 2026-10-22
datum_zdroj = "git: commit 02956504, which added the oldest file"
family = "solverkolo"
what = "Soft solver over the wheel: step k per word (I147)"
question = "not written"
measure = "not written"
null = "not written"
control = "not written"
script = "not written"
scripts = []
commit = "02956504"
verdict = "no / with reservations"
result = "no for step k per word; the trace in hand 2 is most likely chance. Check: a planted step (frame, F 0.5, 0.357 of words rewritten) finds stage 2 (k 1, turn by a quadrant next to it, wheel 19/19 above shuffled ones), at F 0.3 (0.216 of words) not. Variant B: hand 2 finding in 6 of 6 forms in stage 1 and 2 (true wheel above 19 shuffled ones and above the nulls), gain 0.028 to 0.048 bits out of 2.81 to 2.88, lead over the best shuffled wheel only 0.003 to 0.010; hands 1 and 3 without a finding (12 of 12; the turn per page passes by 0.0001 and 0.0002 in loose hand 3 and written hand 1). The best k 34 (once 17, once 0) and k a multiple of 17 also comes out for shuffled wheels (10 of 11 complete in the partial listings), so it is a property of the row of seventeen, not of the wheel. Variant Bs (+ L): no finding in 18 of 18, the true wheel in hand 2 in 8th to 13th place of 20 (stage 2), gains 0.031 to 0.081, but the same for shuffled wheels; the turn of hand 2 from B (57 to 58 in 4 forms) did not repeat in Bs (0, 26, 60). · I147: Soft solver over the wheel (HMM, position on ring 2 under every word, step k per word, reset on the line, emissions bound to the wheel): the manuscript does not have step k per word; the trace in hand 2 most likely chance (the check finds a planted step at F 0.5 (wheel 19/19), at F 0.3 not; B: hand 2 finding in 6 of 6 forms in stage 1 and 2, gain 0.028 to 0.048 bits/word out of 2.81 to 2.88, lead over the shuffled wheel 0.003 to 0.010; hands 1 and 3 without a finding; the best k 34 = a multiple of 17 also for shuffled wheels; Bs (+ head L): no finding 18 of 18, the true wheel in hand 2 in 8th to 13th place of 20)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Soft solver over the wheel: step k per word (I147); docs/fakta/fakta.toml I147"
facts = ["I147"]
files = ["solverkolo_Bs_summary_run.txt"]
data_in_git = true
filled = "auto"
```

Soft solver over the wheel: step k per word (I147)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [solverkolo_Bs_summary_run.txt](solverkolo_Bs_summary_run.txt).
