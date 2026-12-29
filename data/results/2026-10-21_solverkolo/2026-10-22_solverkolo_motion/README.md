# 2026-10-22 solverkolo_motion

```toml
name = "solverkolo_motion"
date = 2026-10-22
datum_zdroj = "mtime of the oldest file (not versioned)"
family = "solverkolo"
what = "The motion of the wheel between words, learned, not prescribed (RemoteFox 21-22 Oct 2026: describe what is in the text as constraints and let the setting fall out; the seam is the imprint of the mech…"
question = "How does the position on the wheel move from one word to the next? (M1) one learned distribution of the shift, the same after every word; (M2) a learned distribution of the shift for every last unit of the word before (RemoteFox: the turn by the last letter of the word before). Which shifts dominate, and does the last unit choose them?"
measure = "bits per word; gain = bits of the free model (every word a jump, solver_kolo's) - bits of the motion model."
null = "solver_kolo's: (d) 19 shuffled wheels (the 17 places permuted alike in every quarter, rings 1, 3, 4 dealt), (b) the seam held, (c) the place in the line held, (a) words dealt in the line. A standing wheel is the same on a shuffled wheel (a permutation of places keeps \"the same place\"), so standing can never beat (d). For M2 null (b) keeps the pair \"last unit -> next first unit\" exactly: what the seam table alone carries is the same on (b), only the accumulation of shifts along the line is broken; so M2's verdict rests on the shuffled wheels and (b) says only whether more than the pair is there."
control = "(check) the lines of the manuscript, the first unit of a share F of the words (0.3, 0.5) rewritten by the sign of the row at the position of the machine, with slips of the scribe (shift - 1 or + 1, SLIP each; a word left out, OMIT; a wrong unit, COPY); the line starts at PLANT_START for START_SHARE of the lines. Mechanisms: step (k = 1 a word), table (the shift a random function of the last unit of the word before), stand (k = 0). M1 and M2 must read the planted motion off their table, the real wheel must beat the shuffled ones (not possible for stand, see Nulls). The prediction is printed before any number."
script = "scripts/archive/solver_kolo_motion.py"
scripts = ["scripts/archive/solver_kolo_motion.py"]
commit = "not written"
verdict = ""
result = "not written"
zdroj_vysledku = ""
facts = []
files = ["solverkolo_motion_jobs.txt"]
data_in_git = true
filled = "auto, výsledek nezapsán"
```

The motion of the wheel between words, learned, not prescribed (RemoteFox 21-22 Oct 2026: describe what is in the text as constraints and let the setting fall out; the seam is the imprint of the mech…

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git. There is no result in FAKTA or in an experiment record that would name the files.

Files: [solverkolo_motion_jobs.txt](solverkolo_motion_jobs.txt).
