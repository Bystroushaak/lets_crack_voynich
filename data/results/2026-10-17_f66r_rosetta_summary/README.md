# 2026-10-17 f66r_rosetta_summary

```toml
name = "f66r_rosetta_summary"
date = 2026-10-17
datum_zdroj = "git: commit 8ac098a7, which added the oldest file"
family = ""
what = "Stateful Wheel on f66r (I129)"
question = "Over the whole space (rings 2 and 4, cut 2/3, every program, every turning rule, every start), does any configuration encipher the Latin `u en mue clef` into the inscription `otcheodaiin chty ykeeschem` (or `ykeischem`), merged or by words, and does the manuscript compose more often than the nulls?"
measure = "configurations that compose the target (`configs`), summed over the shards, against `configs_tried`; per ring x target x mode (merged / words)."
null = "the same programs on three shuffled wheels (`shuffled wheel N <target>`) and the real wheel against five random manuscript targets (`random target N`); the verdict is the manuscript count against theirs."
control = "the shards carry no control; the planted configuration (`plant` in f66r_stateful_wheel_run.txt) is the control of this code. A shard that carries one (record label with `plant`) is counted here."
script = "scripts/archive/f66r_rosetta_summary.py"
scripts = ["scripts/archive/f66r_rosetta_summary.py"]
commit = "8ac098a7"
verdict = "rosetta no / with reservations"
result = "Rosetta no. Full run (715 pieces of 715: circle 2 625, circle 4 90; cut 2/3): 0 composing configurations of the manuscript of 3,881,740,016 tried merged and 7,309,770,160 by words (per target `ykeeschem` / `ykeischem` 1,940,870,008 / 3,654,885,080), shuffled wheels 0 of 11,645,220,048 / 21,929,310,480, random targets 0 of 9,704,350,040 / 18,274,425,400. Rosetta: the check found the planted configuration (`k2 below whole`, `char+17`, start 5) among 89 composing; a sample of every 2000th program (merged, circle 2: 544,544 configurations per target, circle 4: 434,588) 0 hits on the manuscript, shuffled wheels and random targets; the by-words half did not finish. Parallel Line: the check passed, a sample (44 pairs program × rule) 0 pairs on the manuscript, 0 on the null. Page Key: the language judge failed the check (it does not find a planted key: 5.95 bits per letter against 3.06 of the plaintext, 9 letters correct of 120). · I129: Stateful Wheel on f66r Rosetta no: 370,678 programs (circle 2 and 4, paths up to 5 moves) × 77 / 145 turn rules × 68 starts; Rosetta (`u en mue clef` → `ykeeschem` / `ykeischem`) full run 715/715 pieces: manuscript 0 of 3,881,740,016 merged / 0 of 7,309,770,160 by words, shuffled wheels 0 / 0, random targets 0 / 0; Parallel Line (13 pairs of lines) sample 0 / 0; Page Key without a passed check (Rosetta: the check found the planted configuration (run `plant`); Parallel Line: the check passed; the language judge of Page Key does not find a planted key (5.95 bits against 3.06))"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Stateful Wheel on f66r (I129); docs/fakta/fakta.toml I129"
facts = ["I129"]
files = ["f66r_rosetta_summary_run.txt"]
data_in_git = true
filled = "auto"
```

Stateful Wheel on f66r (I129)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [f66r_rosetta_summary_run.txt](f66r_rosetta_summary_run.txt).
