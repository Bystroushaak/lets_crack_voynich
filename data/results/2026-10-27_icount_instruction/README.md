# 2026-10-27 icount_instruction

```toml
name = "icount_instruction"
date = 2026-10-27
datum_zdroj = "git: commit adce4112, which added the oldest file"
family = ""
what = "Count of `i` and the ending `n` / `r` as a wheel instruction (I239, I240)"
question = "Does the inside of the a family (the number of i, the ending n / r) carry an instruction for the wheel?"
measure = "not written"
null = "not written"
control = "not written"
script = "scripts/analysis/slovo/icount_instruction.py"
scripts = ["scripts/analysis/slovo/icount_instruction.py"]
commit = "adce4112"
verdict = "partly / with reservations / holds"
result = "partly. Ending per page z 1.8 / 4.2 / 10.9 (`rs_hook` 1.7 / 5.3 / 9.6), check on the plant 0.2 failed (0.4 passed): weak, like I220. Together or separately: hands 2+3 rather by one setting (r 0.72 against the null 0.27, z 4.3; plant of one knob 0.4 r 0.58, of two 0.23; check passed), hands separately z 2.8 / 3.0 weak, hand 1 −1.4: undecided (I239). On the wheel the count of `i` does not determine the ring of the next word in hands 1 and 2 (z −1.05 / −0.50, power 0.90 / 0.93, check passed); hand 3 z 3.68, excess 0.013 bits against 0.058 for the plant (a quarter), weak. Shift mod 17: the plant of the step failed (z 0.27), manuscript −1.8 / −1.1 / 1.6, weak (I240). Recomputed 28 Oct under the canon `sh` = s/r/d/y (344b63a8): I239 unchanged, I240 new numbers, same verdicts. The agent's prediction (\"two knobs\", K below 3) does not hold, one came out rather. · I239: The ending `n` / `r` of family `a` changes with the page (wheel configuration) with the stem and the count of `i` held, formally weak like I220. The count of `i` and the ending move per page in hands 2+3 rather together (one setting) than separately; hands separately weak, hand 1 nothing: undecided. (E z 1.8 / 4.2 / 10.9 (`rs_hook` 1.7 / 5.3 / 9.6), plant 0.2 z 1.7 (failed), 0.4 z 6.0; K hands 2+3 weighted r 0.72 against the null 0.27 (z 4.3, power 0.29), hand 1 / 2 / 3 z −1.4 / 2.8 / 3.0; plant of one knob 0.4 r 0.58 (z 3.3), of two 0.23) · I240: The count of `i` does not determine the ring of the next word on the wheel in hands 1 and 2 (no); hand 3 weak (effect a quarter of the plant). The wheel step by the count of `i` (shift mod 17) is not seen by the test: step…"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Count of `i` and the ending `n` / `r` as a wheel instruction (I239, I240); docs/fakta/fakta.toml I239; docs/fakta/fakta.toml I240"
facts = ["I239", "I240"]
files = ["icount_instruction_run.txt"]
data_in_git = true
filled = "auto"
```

Count of `i` and the ending `n` / `r` as a wheel instruction (I239, I240)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [icount_instruction_run.txt](icount_instruction_run.txt).
