# 2026-10-12 quarter_graph_walk

```toml
name = "quarter_graph_walk"
date = 2026-10-12
datum_zdroj = "git: commit 998d344b, which added the oldest file"
family = ""
what = "Is the transition graph of the centre a step of the device, and is the word an output of the transition, or of the state?"
question = "The transition graph in the centre of the wheel as the step of the device: does the text along the line walk the quarters by jumps of the graph, and is the word an output of the transition (Mealy) or of the state (Moore)? (RemoteFox, 12 Oct 2026: \"maybe it jumps over those quarters and at the same time over the angles of the turns\"; \"my theory originally was that a state machine does it, a Mealy machine\".)"
measure = "not written"
null = "not written"
control = "not written"
script = "scripts/archive/analysis/quarter_graph_walk.py"
scripts = ["scripts/archive/analysis/quarter_graph_walk.py"]
commit = "998d344b"
verdict = "no"
result = "no. The kinds of steps differ from the null by 1 to 2 points. Class 0.19 to 0.24 bit, seam 0.11 to 0.23, class + seam 0.28 to 0.46; the class of the word before adds nothing over the seam. The word is an output of the state and of the last sign of the word before, not of the transition. `t` grows with the place in the line (0.29 → 0.39), with the place in the run of a class it does not."
zdroj_vysledku = "remotefox/remotefox_analyza_kola_pokusy.md: Is the transition graph of the centre a step of the device, and is the word an output of the transition, or of the state?"
facts = []
files = ["quarter_graph_walk_run.txt"]
data_in_git = true
filled = "auto"
```

Is the transition graph of the centre a step of the device, and is the word an output of the transition, or of the state?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [quarter_graph_walk_run.txt](quarter_graph_walk_run.txt).
