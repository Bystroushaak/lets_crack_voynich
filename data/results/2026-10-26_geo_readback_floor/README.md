# 2026-10-26 geo_readback_floor

```toml
name = "geo_readback_floor"
date = 2026-10-26
datum_zdroj = "git: commit 04168bd4, which added the oldest file"
family = ""
what = "Geometric search with reading back, wave 1 on f66r (I223)"
question = "The verdict of wave 1 (geo_readback) with the unreadable machines left out and Timm as the floor: a second registration over the checkpoints of geo_readback (code 5e41c79a, locked), which it reads and does not change."
measure = "G = the best excess in bits over the dealt wheels among the readable machines (piece whole, before, after); the null G of every draw against the others (leave one out); margin = G minus the largest null G, per family; excess = the smallest margin over the families. floor = Timm's margin over the dealt wheels (one text, one point: weak, written so). The page holds when its excess is above floor + MARGIN. Checks: the plants (plant, plant2) above their dealt wheels, their machine first inside its unit, the best machine the plant's machine but for the unit (the unit is a nested model, undecidable by likelihood); Timm within 1 % of its G."
null = "not written"
control = "not written"
script = "scripts/bruteforcers/geo_readback/geo_readback_floor.py"
scripts = ["scripts/bruteforcers/geo_readback/geo_readback_floor.py"]
commit = "04168bd4"
verdict = "weak / with reservations"
result = "weak, page not read. Wave 1 (`geo_readback`, 10,368 machines: unit letter / letter → word, thread / ruler / no line, piece whole / half before / half after (piece sign dropped from the verdict: unreadable), step 9 values, setting per line / block, rule sign → setting 3, discs 12|34 and 1|2|34, direction 2) on f66r in his reading with the key from the column: the true wheel does not read the page better than shuffled wheels (G 830 against the nulls' maximum 925), shuffled signs (170 / 215) or shuffled lines (138 / 201); excess −94, below Timm's floor (−147). Plant of the same shape +1,855 and +1,395, true machine first, reads back 0.43 / 0.36; Timm +2.9. Power not declared, hence \"weak\", not \"no\". His bet (12|34, input row, whole item or half, step by a place) was inside the space and did not read the page. · I223: Wave 1 of the geometric search did not read f66r: in the space of 10,368 machines (key from the column, thread / ruler, whole item / half, step 9 values, discs 12|34 and 1|2|34) the true wheel does not read the page better than shuffled wheels, shuffled signs or lines. A plant of the same shape is found and read. This does not exclude the theory, only these combinations of axes. (G wheel 830 against max of nulls 925, signs 170 / 215, lines 138 / 201; excess −94, above Timm's floor −147; plant +1,855 / plant2 +1,395 (true machine first in its unit, back 0.43 / 0.36); Timm +2.9; glyph machines post hoc manuscript −233)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Geometric search with reading back, wave 1 on f66r (I223); docs/fakta/fakta.toml I223"
facts = ["I223"]
files = ["geo_readback_floor_run.txt"]
data_in_git = true
filled = "auto"
```

Geometric search with reading back, wave 1 on f66r (I223)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [geo_readback_floor_run.txt](geo_readback_floor_run.txt).
