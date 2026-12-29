# 2026-10-21 seam_table_canon

```toml
name = "seam_table_canon"
date = 2026-10-21
datum_zdroj = "git: commit a8325a35, which added the oldest file"
family = ""
what = "The seam table in the wheel alphabet (I145)"
question = "The seam table in the alphabet of the wheel: what the last unit of a word says of the first unit, the beginning and the ending of the next word, and the groups of marks of rings 1 and 3 of f57v read against it (I90 again)."
measure = "not written"
null = "the words dealt anew inside each line (same code, same filter), DEALS times; z of a cell = (lift - mean lift of the null) / its standard deviation (on the lift, not the count: dealing moves words off the line end and so changes the row sums, e.g. -am). Bits = mutual information of the table minus the mean of the null."
control = "none planted: the table is a description of the text; the check against chance is the z."
script = "scripts/analysis/sev/seam_table_canon.py"
scripts = ["scripts/analysis/sev/seam_table_canon.py"]
commit = "a8325a35"
verdict = "holds / with reservations"
result = "holds. The last split, hands 1 to 3: the first unit carries 0.212 bits, null 0.021, above the null 0.190. The strongest `-s`>`aiin` 7.53× (z 16.2), then `-air`>`al` 5.88×, `-ar`>`am` 5.28×, `-e`>`k` 4.87×, `-o`>`r` 3.66×, `-o`>`l` 2.95×. Hands 2 and 3: of the 15 strongest seams in EVA 13 hold (gone `-d`>`a`, `-y`>`r`), the merged cells fall apart and sharpen (`-s`>`a` 4.72 → `-s`>`aiin` 9.57, `-r`>`a` 3.28 → `-r`>`aiin` 5.84, `-e`>`k` 4.48 → 5.32, `-l`>`k` 2.61 → 4.07); in hand 1 newly `-o`>`l` 6.54× and `-o`>`r` 4.42×. The groups of marks of rings 1 and 3 (I90) fit 12 of 14 (hand 1 12 of 13), with the hook 13 of 15 (hand 1 10 of 12). · I145: The seam table in the wheel alphabet (family `a` one unit, `ee`, bench gallows `e`+X+`e`, `k` ≠ `t`, reading per occurrence): strong seams hold and sharpen, the groups of marks of rings 1 and 3 (I90) fit 12 of 14 (last split, hands 1 to 3, 28,393 pairs: first unit 0.212 bits, null 0.021, above the null 0.190; the strongest `-s`>`aiin` 7.53× (z 16.2), `-air`>`al` 5.88×, `-ar`>`am` 5.28×, `-e`>`k` 4.87× (z 10.2), `-o`>`r` 3.66× (z 12.2), `-o`>`l` 2.95× (z 11.9); hands 2 and 3: of the 15 strongest seams in EVA 13 hold (gone `-d`>`a`, `-y`>`r`), `-s`>`a` 4.72 → `-s`>`aiin` 9.57, `-e`>`k` 4.48 → 5.32, `-l`>`k` 2.61 → 4.07; I90 12 of 14 (hand 1 12 of 13), with the hook `r`/`s` 13 of 15 (hand 1 10 of 12))"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: The seam table in the wheel alphabet (I145); docs/fakta/fakta.toml I145"
facts = ["I145"]
files = ["seam_table_canon_run.txt"]
data_in_git = true
filled = "auto"
```

The seam table in the wheel alphabet (I145)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [seam_table_canon_run.txt](seam_table_canon_run.txt).
