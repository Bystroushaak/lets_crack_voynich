# 2026-10-26 wheel_vm_known_overlap

```toml
name = "wheel_vm_known_overlap"
date = 2026-10-26
datum_zdroj = "git: commit 1658c7d1, which added the oldest file"
family = ""
what = "Interpreter `wheel_vm` on a known answer (I230)"
question = "Why does the true program of phase C in wheel_vm_known not read back? The same program, the same plain text and the same drawn settings (wheel_vm_known's seed and draws), written by four scribes: (a) none, (b) 4 % local slips only, (c) F 0.1 foreign units only, (d) both (wheel_vm_known's); and as the control of the hypothesis the same program without its marker (count none) under (d)."
measure = "per scribe and draw, at the drawn settings: letters back (geo_readback.letters_back) over all words, over the words of a line before its first word whose final run of e differs from the clean word's, and after it; the share of words whose run differs. The search (wheel_vm_known's: 17 starts x B 68 per line, raw score of the true program alone): start found, letters back at the found settings, raw score at the drawn settings minus at the found ones (bits; < 0: the score prefers wrong settings)."
null = "not written"
control = "not written"
script = "scripts/wheel_vm_known_scribe.py"
scripts = ["scripts/wheel_vm_known_scribe.py"]
commit = "1658c7d1"
verdict = "two defects fixed, remeasurement weak / with reservations"
result = "two defects fixed, re-measurement weak. (1) Header overflow: the page block overwrote the registers of rings 2 and 3; after the fix phase A reads back 0.70 of the letters at a drawn setting instead of 0.37. (2) Holes of ring 4: ring 4 has no sign for the row places 10 and 17 (`169v`, `172`); the encryption silently wrote a piece of the previous letter there, the reading forbade it, so the plant of phase C was 20 % defective and its \"failure\" was a defect of the plant. The interpreter now rejects such a letter and `find` on a ring is out (no ring has all 17 signs of the row, I236): 132,192 of 347,004 live programs of tier 1 (38.1 %). Re-measurement with valid plants on one draw: the true program by excess A 3rd, B 7th, C 4th; reads back 0.44 / 0.30 / 0.11 (chance 0.07 / 0.05 / 0.10); start of the alphabet right in A and B, not in C. The nulls passed (shuffled wheel: true program 5th to 7th, random words 9th to 35th). · I230: Interpreter `wheel_vm` on a known answer: two defects fixed, re-measurement weak. The header overflow overwrote the registers of rings 2 and 3; holes of ring 4 (row places 10 and 17, `169v`, `172`): the encryption silently wrote the previous piece there, the reading forbade it (plant C 20 % defective). `find` on a ring is therefore out. With valid plants on one draw: the true program by excess A 3rd, B 7th, C 4th, C does not find the start of the alphabet. (header fix: A reads back 0.70 instead of 0.37; `find` out: 132,192 of 347,004 live programs of tier 1 (38.1 %); A rank 3 of 120, back 0.44 (chance 0.07); B 7th of 80, 0.30 (0.05); C 4th of 80, 0.11 (0.10); nulls: shuffled wheel true program 5th to 7…"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Interpreter `wheel_vm` on a known answer (I230); docs/fakta/fakta.toml I230"
facts = ["I230"]
files = ["wheel_vm_known_overlap_run.txt"]
data_in_git = true
filled = "auto"
```

Interpreter `wheel_vm` on a known answer (I230)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [wheel_vm_known_overlap_run.txt](wheel_vm_known_overlap_run.txt).
