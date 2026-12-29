# 2026-10-16 fingerprints_report

```toml
name = "fingerprints_report"
date = 2026-10-16
datum_zdroj = "git: commit b6d6fee4, which added the oldest file"
family = ""
what = "Report of the full fingerprint run of the sieve with state (sito_stateful.py --measure fingerprints --fixed-start, shards sitostav_fp1_fs_<K>of8_ofr plus the control sitostav_fp1_fs_control_ofr): whi…"
question = "(1) why the rewrite seam_next has a null twice as far as the other rewrites, and does a softer seam_next fix it; (2) is the free rewrite held out; (3) what distance a piece of the manuscript has from the rest of it, and the planted cipher from itself (the scale for a distance of 2 to 3); (4) the closest configurations without the two artefacts, against their null and against the same program without state, and the share closer than the null and than static against the share static itself has."
measure = "fingerprints.distance: root mean square of the z of ten fingerprints in units of the spread of the manuscript's 8 page groups (a fingerprint the text cannot have counts as |z| = 10)."
null = "as in the run: the same program, rule, key and rewrite on the wheel with every ring shuffled."
control = "the planted cipher k2 below whole | word+2 against windows of itself (control checkpoint). Reference the manuscript against itself, at the size of a cipher: every page group (some 3,400 words) against the other seven, and the four groups of odd page index against the four of even index (half v. half)."
script = "scripts/archive/fingerprints_report.py"
scripts = ["scripts/archive/fingerprints_report.py"]
commit = "b6d6fee4"
verdict = ""
result = "not written"
zdroj_vysledku = ""
facts = []
files = ["fingerprints_report_run.txt"]
data_in_git = true
filled = "auto, výsledek nezapsán"
```

Report of the full fingerprint run of the sieve with state (sito_stateful.py --measure fingerprints --fixed-start, shards sitostav_fp1_fs_<K>of8_ofr plus the control sitostav_fp1_fs_control_ofr): whi…

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git. There is no result in FAKTA or in an experiment record that would name the files.

Files: [fingerprints_report_run.txt](fingerprints_report_run.txt).
