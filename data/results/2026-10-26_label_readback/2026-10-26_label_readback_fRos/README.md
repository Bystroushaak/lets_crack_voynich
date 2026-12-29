# 2026-10-26 label_readback_fRos

```toml
name = "label_readback_fRos"
date = 2026-10-26
datum_zdroj = "git: commit 8c2014e2, which added the oldest file"
family = "label_readback"
what = "Labels as the second witness of wave 1 (I227)"
question = "The labels as the second witness of wave 1 (RemoteFox 26 Oct 2026: \"my theory is that the first letter of a label dictates the setting of the wheel ... it stands alone, so you set it by its first letter as if it were a line of its own; this can make the deciphering simpler\"): the machines of geo_readback read the labels of a hand back into Latin with the key read off every label's own first glyph by the same rule sign -> setting as on f66r."
measure = "geo_readback.measure: G = the best machine's z against the dealt wheels, excess = the smallest margin of G over the null G of every family."
null = "signs = the first glyphs dealt among the labels (the set of settings kept, the tie label <-> setting broken); wheel = the items of rings 1, 3, 4 dealt among the slots of their ring. Each draw the whole search. \"lines\" of geo_readback is the same as \"signs\" here and is not run."
control = "plant = geo_readback.make_text(\"plant\"): Latin in the labels' shape (one cipher word per label, cut at the label's length, under its own drawn signs), the letter unit, half after, no step, rule place, F 0.1, 4 % slips: its machine must be first against the dealt wheels and read back; timm = self-citation on the labels' slots: must stay inside the nulls. Rule registered first through box.control. Prediction (written before any run) the plant's machine first and above its dealt wheels (as on f66r); timm inside; the labels of every hand inside the nulls unless the sign rule is the right one, in which case hand 1 (his hand, 270 labels) shows it first; the share of labels whose first glyph is a…"
script = "scripts/bruteforcers/label_readback/label_readback.py"
scripts = ["scripts/bruteforcers/label_readback/label_readback.py"]
commit = "8c2014e2"
verdict = "with reservations"
result = "hands 1 and 4 and the rosette map within the nulls (weak); the plants of hands 1 and 4 passed, on the map the check failed. Hand 1 (270 labels): G of the wheel 474 against the nulls' maximum 555 (excess −81), signs 107 / 181; above the floor −131. Hand 4 (669 labels): 1,195 against 1,608 (−413), above the floor −463. Plant of hand 1 +1,241 (the true machine first in its class, read back 0.44), of hand 4 +2,870. Rosette map (fRos, 137 labels, his reading from the scan `data/fRos_remotefox_readings.tsv`, elsewhere ZL): 238 against 341 (−104), above the floor −154, over all machines −306; plant +711, but its machine is 1.3 bits behind the twin `step one | block place`: the check fails on the identity of nested machines, 137 labels do not tell the machines apart. Wave 1 did not read the labels of hands 1 and 4, the same as f66r (I223); the map is a weaker witness. · I227: Wave 1 did not read the labels of hands 1 and 4 and of the rosette map with the key from the first letter (within the nulls, weak); the plants of hands 1 and 4 are found and read. On the map (his reading from the scan) the plant is read, but its machine is third behind the twins by one axis: the check fails on the identity of nested machines, the map is a weaker witness than the hands. (hand 1: G of the wheel 474 against max of nulls 555 (excess −81), above the floor −131; hand 4: 1,195 against 1,608 (−413), above the floor −463; plant of hand 1 +1,241 (back 0.44), of hand 4 +2,870; map (137 labels): 238 against 341 (−104), above the floor −154, over all machines −306; plant of the map +711, its machine third (by 1.3 bits))"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Labels as the second witness of wave 1 (I227); docs/fakta/fakta.toml I227"
facts = ["I227"]
files = ["label_readback_fRos_jobs.txt", "label_readback_fRos_run.txt"]
data_in_git = true
filled = "auto"
```

Labels as the second witness of wave 1 (I227)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [label_readback_fRos_jobs.txt](label_readback_fRos_jobs.txt), [label_readback_fRos_run.txt](label_readback_fRos_run.txt).
