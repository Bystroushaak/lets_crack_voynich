# 2026-10-22 quarter_automaton

```toml
[family]
id = "quarter_automaton"
date = 2026-10-22
title = "series of the script scripts/archive/analysis/quarter_automaton.py"
description = "The centre of the wheel as an automaton over the four quarters of the row (RemoteFox, 22 Oct 2026): the state is the quarter the scribe writes from (input, output or both: open)."
zdroj = "series of runs of the same script (scripts/archive/analysis/quarter_automaton.py)"
listy = ["2026-10-23_quarter_automaton_hmm_f49v_remotefox", "2026-10-23_quarter_automaton_hmm_f66r_seeded_remotefox", "2026-10-23_quarter_automaton_remotefox", "2026-10-23_quarter_automaton_seeded", "2026-10-23_quarter_automaton_seeded_remotefox"]
files = ["quarter_automaton_run.txt"]
verdict = "no"
result = "no or indistinguishable; the automaton stays an axis of the sieve. State = the quadrant of the row from which the scribe writes (RemoteFox 22 Oct); place 9 carries `f` in quadrants 1 and 2, `p` in 3 and 4. f/p as the visible half of the state: 81 occurrences on five pages, indistinguishable everywhere. HMM with four states tied to the wheel: true wheel 7th, 8th and 11th of 20 (axis unit, word, line; 19 shuffled wheels). Inscriptions of the center as conditions of Mealy: p 0.073, indistinguishable. Gallows K / FP / T carries the cell above the seam null (five pages from +12.8, f58r and f85r1 separately), order by line no. The inflow into quadrant 1 did not pass the check (the measure does not separate the start of a line from the return); normalized by occupancy it puts the manuscript rather high (20th, 18th and 11th of 20), test closed."
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Automaton of quadrants (I166)"
facts = []
filled = "auto"
```

Family wrapper: runs of one family of tasks or a series of the same script, each in its own folder.

| date | run | verdict | FAKTA |
|---|---|---|---|
| 2026-10-23 | [quarter_automaton_hmm_f49v_remotefox](2026-10-23_quarter_automaton_hmm_f49v_remotefox/README.md) | — | — |
| 2026-10-23 | [quarter_automaton_hmm_f66r_seeded_remotefox](2026-10-23_quarter_automaton_hmm_f66r_seeded_remotefox/README.md) | — | — |
| 2026-10-23 | [quarter_automaton_remotefox](2026-10-23_quarter_automaton_remotefox/README.md) | — | — |
| 2026-10-23 | [quarter_automaton_seeded](2026-10-23_quarter_automaton_seeded/README.md) | with a caveat | I166 |
| 2026-10-23 | [quarter_automaton_seeded_remotefox](2026-10-23_quarter_automaton_seeded_remotefox/README.md) | with a caveat | I166 |

Files: [quarter_automaton_run.txt](quarter_automaton_run.txt).
