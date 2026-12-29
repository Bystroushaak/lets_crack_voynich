# 2026-10-19 kostra_gate_summary

```toml
name = "kostra_gate_summary"
date = 2026-10-19
datum_zdroj = "git: commit f93d88c0, which added the oldest file"
family = ""
what = "The forward gate of the skeleton lets no device through (I135)"
question = "The parts of a kostra_gate.py run (the outputs of `--all --part i/n`, one file per part) joined into one summary: how many device runs are IN and OUT, the coverage bands, the IN devices with their coverage, threshold and shape, which copied piece the IN devices share, and the best shape counts of the whole run against the manuscript's ceiling. No measurement of its own: a reading of the parts."
measure = "not written"
null = "not written"
control = "not written"
script = "scripts/archive/kostra_gate_summary.py"
scripts = ["scripts/archive/kostra_gate_summary.py"]
commit = "f93d88c0"
verdict = "no"
result = "no. IN 0 of 1,536 runs, 0 of 384 devices. 280 runs do not have enough writing items for 20 letters; 1,202 do not write 16.2 to 100.0% of the manuscript's words (coverage under the threshold); 54 pass the coverage (0.760 to 0.969), but have a shape of 4 to 9 of 36 at nulls 2 to 10 and a manuscript ceiling of 36/36. All 54 are a projection of the neighbouring ring (`proj_above`/`proj_below`, cut 3/4): a short arbitrary piece that writes anything; of them 26 with coverage 0.902 to 0.969 (shape 4 to 8). The best shape at all 20/36 (`k4c34copy3last2`, form B, merged, nulls 11 and 12) at coverage 0.135; a shape ≥ 18 has 8 runs, all with coverage at most 0.174. Above both nulls by shape are 478 of 1,256 runs with planting. Floors 1 to 3 over these devices have nothing to measure; I133 and I134 remain unmeasurable (coverage of floor 2 at most 0.479). The coverage of words is however a property of the shape of the skeleton (group 2 to 4, the pieces the device writes): for the best devices it is exactly the same on the shuffled wheel (I133, recomputation of 19 Oct), so nothing follows from it about the content of the wheel; it is these shapes of the skeleton that are closed, not the wheel."
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: The forward gate of the skeleton lets no device through (I135)"
facts = []
files = ["kostra_gate_summary_run.txt"]
data_in_git = true
filled = "auto"
```

The forward gate of the skeleton lets no device through (I135)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [kostra_gate_summary_run.txt](kostra_gate_summary_run.txt).
