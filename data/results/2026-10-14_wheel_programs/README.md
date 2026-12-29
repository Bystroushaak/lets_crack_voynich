# 2026-10-14 wheel_programs

```toml
name = "wheel_programs"
date = 2026-10-14
datum_zdroj = "git: commit aef81825, which added the oldest file"
family = ""
what = "Brute force over procedures on the wheel: does any procedure read the manuscript better than no wheel?"
question = "Brute force over PROCEDURES on the wheel of f57v (RemoteFox, 14 Oct 2026, 3 a.m.: \"I find a letter on ring 2, find the opposite on ring 4, pick half a word from ring 3 and add the second half of a word from ring 1 ... EVERYTHING\"). A procedure is a small program over the wheel; every program up to a given length is enumerated, programs that give the same table are merged, and each table is a device for the wheel breaker (lamac_hruba.py)."
measure = "not written"
null = "not written"
control = "not written"
script = "scripts/archive/wheel_programs.py"
scripts = ["scripts/archive/wheel_programs.py"]
commit = "aef81825"
verdict = "no"
result = "no. Program = a letter on ring 1 to 4, up to two moves (below, above, opposite, by a quarter, mirrored, beside, twin), a copy (whole item, half, sign, projection onto the neighbouring ring), possibly a second path merged; 384,564 programs give 111,859 different tables. Annealed 3,909 (all 1,031 simple paths, pairs with a coverage of at least 40 %), null = the same program on the wheel with the text of the items shuffled. Above the reading without a wheel positive 0 of 3,909; above the null median −0.02. The machine by the page of the theory (`lamac_teorie.py`, 6 pages) and row → row with the page + line: where the check passed, the wheel reads 0.9 to 1.4 bits worse than without the wheel."
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Brute force over procedures on the wheel: does any procedure read the manuscript better than no wheel?"
facts = []
files = ["wheel_programs_run.txt"]
data_in_git = true
filled = "auto"
```

Brute force over procedures on the wheel: does any procedure read the manuscript better than no wheel?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [wheel_programs_run.txt](wheel_programs_run.txt).
