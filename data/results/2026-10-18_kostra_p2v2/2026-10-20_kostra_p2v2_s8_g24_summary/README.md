# 2026-10-20 kostra_p2v2_s8_g24_summary

```toml
name = "kostra_p2v2_s8_g24_summary"
date = 2026-10-20
datum_zdroj = "git: commit 216e7c8e, which added the oldest file"
family = "kostra_p2v2"
what = "Floor 2 of the skeleton on a small grid, group 2 to 4 (I142)"
question = "did any configuration of the group 2-4 small grid stand out, and was any of them measured at all?"
measure = "per configuration of the manuscript: bits per letter of the unwound text and the word coverage; a configuration is measured when coverage >= kostra_unwind.MIN_COVERAGE (0.5), and stands out when it is measured and has fewer bits than each of its null wheels (kostra_unwind.verdict_v2)."
null = "the shuffled wheels stored with every configuration (5 per configuration on this grid)."
control = "the planted text of every seam (kostra_unwind.control_v2): counted as passed / failed. Control rows are left out of the coverage maximum (their plant is unwound in full)."
script = "scripts/archive/kostra_p2v2_s8_g24_summary.py"
scripts = ["scripts/archive/kostra_p2v2_s8_g24_summary.py"]
commit = "216e7c8e"
verdict = "undecided / with reservations"
result = "undecided, nothing measurable. 512 of 512 parts finished (256 devices), 334 of 512 branches do not have enough writing items, 1,530 configurations of the manuscript; the highest coverage 0.4665 (`k2c34copy3proj_belowrnearest`, without seam, step 0), no configuration reached 0.5, so none is measured and \"stands out\" 0. The summary lines of the parts nevertheless mark them \"ruled out\" (1,206, the seam check passed) or \"weak\" (324, the check failed), because the summary does not take coverage into account; both groups are unmeasured. Seam checks in the parts: 220 of 476 passed. The counts of \"stands out\" in listings named `g2-4` belong to other families (the old floors `lamac_kostra_p2_*` with measure v1, the old grid p2v2 without the tag `_s8`, the joined devices `kostra_p2v2_join_*`), not to this one. · I142: Floor 2 of the skeleton on a small grid, group 2 to 4: nothing measurable, the grid does not decide (512 of 512 parts, 1,530 configurations, highest coverage 0.4665 < 0.5; measured 0, stands out 0)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Floor 2 of the skeleton on a small grid, group 2 to 4 (I142); docs/fakta/fakta.toml I142"
facts = ["I142"]
files = ["kostra_p2v2_s8_g24_summary_run.txt"]
data_in_git = true
filled = "auto"
```

Floor 2 of the skeleton on a small grid, group 2 to 4 (I142)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [kostra_p2v2_s8_g24_summary_run.txt](kostra_p2v2_s8_g24_summary_run.txt).
