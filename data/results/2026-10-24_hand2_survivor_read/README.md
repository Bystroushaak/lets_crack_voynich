# 2026-10-24 hand2_survivor_read

```toml
name = "hand2_survivor_read"
date = 2026-10-24
datum_zdroj = "git: commit b2a6fbd5, which added the oldest file"
family = ""
what = "Survivors of `l2xd` of hand 2 (I179)"
question = "The six cores of the sieve l2xd that survive for hand 2 with M11 as a cut (summary of 24 Oct 2026 03:29): do they read hand 2? Three questions."
measure = "not written"
null = "not written"
control = "not written"
script = "scripts/archive/analysis/hand2_survivor_read.py"
scripts = ["scripts/archive/analysis/hand2_survivor_read.py"]
commit = "b2a6fbd5"
verdict = "none reads hand 2 / with reservations"
result = "none reads hand 2. Six cores that survived for hand 2 even with M11 as the cut (measure 1). The readback 0.0 at the three cores `in3sign` is real on cells, but blind to the key: 10 cells, each writes a single piece, 9 of 19 letters of Latin fall on a shared cell, the core is blind to the rule of turn; in total readback 0.0 has 671 of 914 survivors, of which 615 blind with fewer cells than 19 letters. Planted Latin is read only at cores 4 and 6 (key 100 and 91 %), at 1 to 3 and 5 not. Hand 2 comes out with a gain of +0.31 to +0.40 (random cores median +0.164, max +0.378), but reads repeated mush (`ein nin nin en`), below the gain of a plant (+0.669, +0.429). · I179: Survivors of `l2xd` of hand 2 (6 cores with M11 as the cut, measure 1): none reads hand 2; readback 0.0 is blind to the key (`in3sign`: 10 cells with one piece each, 9 of 19 letters on a shared cell, blind to the rule; in total readback 0.0 at 671 of 914 survivors (615 blind with < 19 cells); Latin plant read at cores 4 and 6 (key 100 / 91 %), at 1–3 and 5 not; hand 2 gain +0.31 to +0.40 (random median +0.164, max +0.378), mush `ein nin nin`)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Survivors of `l2xd` of hand 2 (I179); docs/fakta/fakta.toml I179"
facts = ["I179"]
files = ["hand2_survivor_read_run.txt"]
data_in_git = true
filled = "auto"
```

Survivors of `l2xd` of hand 2 (I179)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [hand2_survivor_read_run.txt](hand2_survivor_read_run.txt).
