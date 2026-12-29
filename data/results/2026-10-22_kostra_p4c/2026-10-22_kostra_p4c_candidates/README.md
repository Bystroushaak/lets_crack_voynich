# 2026-10-22 kostra_p4c_candidates

```toml
name = "kostra_p4c_candidates"
date = 2026-10-22
datum_zdroj = "git: commit efc3c828, which added the oldest file"
family = "kostra_p4c"
what = "Rosetta of f66r in the canon with one scribe's error, running (I155)"
question = "1 (explain) the Latin reading, the key (letter -> item of the input ring), the program and the pieces of the top hits, set against the target in the alphabet of the wheel; 2 (degeneracy) how free the copy devices are: distinct pieces over all settings, items writing per setting, the share of the target's unit stretches some piece writes (with the table and without), and the share of settings x patterns a key-free split exists for; 3 (nulls) the 8 combinations device x turn with NULL_TABLES fresh relabelled tables (seeds apart from the run's 3), on the configurations with a letter allowed to write nothing (every hit of the run is there); p = (#nulls >= manuscript + 1) / (N + 1) per combinati…"
measure = "configurations composing (pattern x start counted once per configuration), as kostra_p4c's summary."
null = "tables of random pairs, kostra_inscription_subst.random_table (same graph, units relabelled)."
control = "part 4's planted inscription (it composes at its own configuration, or the search is broken)."
script = "scripts/archive/kostra_p4c_candidates.py"
scripts = ["scripts/archive/kostra_p4c_candidates.py"]
commit = "efc3c828"
verdict = "no"
result = "for the device `copy4proj_above` on cut 34 no, the whole is running. Done 2,082 of 4,005 parts (782 merged), 3,774,773 configurations. The inscription is composed by 2,778, all on `k2c34copy4proj_above*` (176 + 484 + 484) and `k4c34copy4proj_above*` (718 + 718 + 198); with zero scribe errors none and with one local error (a wrong or omitted piece) also none. Every hit thus needs a slipped turn, a disturbed state, which the scribe must not make (errors only local). The device is a sliding window over ring 3: 317 to 340 different pieces against ~10 for the others; 30 fresh null tables compose the same or more with p 0.26 to 0.58 per combination, sum of p 0.77. · I155: Rosetta of f66r in the canon with one scribe's error (`kostra_p4c`), running: the device `copy4proj_above` on cut 34 does not compose the inscription without a slipped state; the whole is running (2,082 of 4,005 parts (782 merged), 3,774,773 configurations (the whole: I164); 2,778 compose, all on `k2c34`/`k4c34copy4proj_above*`; with zero errors 0, with one local error (a wrong or omitted piece) 0, every hit stands on a slipped turn; the device = a sliding window over ring 3 (317 to 340 pieces), 30 null tables p 0.26 to 0.58 per combination, sum 0.77)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Rosetta of f66r in the canon with one scribe's error, running (I155); docs/fakta/fakta.toml I155"
facts = ["I155"]
files = ["kostra_p4c_candidates_run.txt"]
data_in_git = true
filled = "auto"
```

Rosetta of f66r in the canon with one scribe's error, running (I155)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [kostra_p4c_candidates_run.txt](kostra_p4c_candidates_run.txt).
