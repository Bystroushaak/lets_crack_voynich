# 2026-10-21 solver_kolo_check

```toml
name = "solver_kolo_check"
date = 2026-10-21
datum_zdroj = "git: commit 54f26b19, which added the oldest file"
family = "solver"
what = "Soft solver over the wheel: step k per word (I147)"
question = "Is there a position on the wheel under every word of a line, moving k places a word, starting again on every line, such that the frames of the words show what stands on the wheel there? Which k, which start, which turn of the inner wheel?"
measure = "bits per word (all heads); gain = bits of the free model - bits of the model with k. The statistic of a text is the best gain over its family (stage 1: over k; stage 2: over k x r; page turn: over k): the same maximum is taken on every null, so the scan over k x start x turn is paid for as in s3 (a candidate is an outlier against the distribution of its own family)."
null = "the same code on (a) words dealt again inside every piece; (b) holds the seam: words dealt among the places of the page whose word before has the same last unit (or none) and whose own word has the same last unit, so that the sequence of last units and the table last -> next first stay exactly; (c) holds the place in the piece and the page: words dealt among the places of the page with the same place in the piece; (d) the wheel with its items shuffled: the 17 places of the row permuted (one permutation for the four quarters, so the four copies stay copies), the items of rings 1, 3, 4 dealt among their arcs; 19 of them. A finding = the real wheel above all 19 shuffled wheels AND the manuscri…"
control = "the plant in the shape of the manuscript (check): lines of the manuscript (hand, form, words, letters as they are) whose first units (or front and back units: --plant frames) are rewritten by the machine \"position on the wheel + step k a word, start again on every line\" for a share F of the words, with the slips of a scribe (step k - 1 or k + 1, SLIP each; a word left out, OMIT: the next stands two steps on; a wrong unit, COPY). The start: the same position (the line of the start) for START_SHARE of the lines, anywhere else. The planted unit: the sign of the row or the front of the inner ring's item on the ray after the planted turn, whichever the wheel has there, written by a unit the cano…"
script = "scripts/archive/solver_kolo.py"
scripts = ["scripts/archive/solver_kolo.py"]
commit = "54f26b19"
verdict = "no / with reservations"
result = "no for step k per word; the trace in hand 2 is most likely chance. Check: a planted step (frame, F 0.5, 0.357 of words rewritten) finds stage 2 (k 1, turn by a quadrant next to it, wheel 19/19 above shuffled ones), at F 0.3 (0.216 of words) not. Variant B: hand 2 finding in 6 of 6 forms in stage 1 and 2 (true wheel above 19 shuffled ones and above the nulls), gain 0.028 to 0.048 bits out of 2.81 to 2.88, lead over the best shuffled wheel only 0.003 to 0.010; hands 1 and 3 without a finding (12 of 12; the turn per page passes by 0.0001 and 0.0002 in loose hand 3 and written hand 1). The best k 34 (once 17, once 0) and k a multiple of 17 also comes out for shuffled wheels (10 of 11 complete in the partial listings), so it is a property of the row of seventeen, not of the wheel. Variant Bs (+ L): no finding in 18 of 18, the true wheel in hand 2 in 8th to 13th place of 20 (stage 2), gains 0.031 to 0.081, but the same for shuffled wheels; the turn of hand 2 from B (57 to 58 in 4 forms) did not repeat in Bs (0, 26, 60). · I147: Soft solver over the wheel (HMM, position on ring 2 under every word, step k per word, reset on the line, emissions bound to the wheel): the manuscript does not have step k per word; the trace in hand 2 most likely chance (the check finds a planted step at F 0.5 (wheel 19/19), at F 0.3 not; B: hand 2 finding in 6 of 6 forms in stage 1 and 2, gain 0.028 to 0.048 bits/word out of 2.81 to 2.88, lead over the shuffled wheel 0.003 to 0.010; hands 1 and 3 without a finding; the best k 34 = a multiple of 17 also for shuffled wheels; Bs (+ head L): no finding 18 of 18, the true wheel in hand 2 in 8th to 13th place of 20)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Soft solver over the wheel: step k per word (I147); docs/fakta/fakta.toml I147"
facts = ["I147"]
files = ["solver_kolo_check_run.txt"]
data_in_git = true
filled = "auto"
```

Soft solver over the wheel: step k per word (I147)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [solver_kolo_check_run.txt](solver_kolo_check_run.txt).
