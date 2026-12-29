# 2026-10-21 kostra_identity_check_seamnone

```toml
name = "kostra_identity_check_seamnone"
date = 2026-10-21
datum_zdroj = "git: commit 7208487c, which added the oldest file"
family = ""
what = "Why does floor 2, measure v3, single out k 0 (the wheel does not turn) of k4c23signs2signrnearest and k4c34..."
question = "Why does floor 2, measure v3, single out k 0 (the wheel does not turn) of k4c23signs2signrnearest and k4c34... (d -0.33 to -0.39 against null wheels -0.05 to 0.00)? Hypothesis to test: at k 0 the device is nearly the identity (a sign of ring 4 writes the same sign of the row under it), so the unwound text is nearly the manuscript itself and carries its own seam (I90), which the shuffled words break."
measure = "kostra_unwind's v3 on the same text: d = bits per cut letter on the manuscript minus the same on its words shuffled across all lines (texts_v3, bits_cut: every page at the setting that cuts the most of its words, ties by EM), turn vword, step 0, the five SEAMS_PLAIN. Printed per seam: wheel the true device, as the run (reproduces the run's d); in-page the true device, the reference words shuffled only inside every page (the page's words kept): what is left of d when only the place of a word inside its page moves; common the true device, every page at one common setting (all 59 tried; the setting cutting the most words shown, and the range): d without the free setting per page; identity a de…"
null = "the identity on a shuffled copy of the manuscript (texts_v3 with text shuffled); the run's null wheels are not repeated."
control = "the wheel row must reproduce the run's d (data/lamac_kostra_p2v3_k4c23signs2signrnearest_g2-4_B_s8_nul25_*_run.txt). From the code, before measuring: under seamnone at k 0 a word parses the same wherever it stands on its page, so in-page and common give d = 0 exactly and the identity d = 0 exactly."
script = "scripts/archive/kostra_identity_check.py"
scripts = ["scripts/archive/kostra_identity_check.py"]
commit = "7208487c"
verdict = ""
result = "not written"
zdroj_vysledku = ""
facts = []
files = ["kostra_identity_check_seamnone_run.txt"]
data_in_git = true
filled = "auto, výsledek nezapsán"
```

Why does floor 2, measure v3, single out k 0 (the wheel does not turn) of k4c23signs2signrnearest and k4c34...

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git. There is no result in FAKTA or in an experiment record that would name the files.

Files: [kostra_identity_check_seamnone_run.txt](kostra_identity_check_seamnone_run.txt).
