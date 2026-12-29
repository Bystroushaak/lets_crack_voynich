# 2026-11-06 null_power

```toml
name = "null_power"
date = 2026-11-06
what = "Calibration of the gauge of waves 1–4 of the short programs: a true program on a plant in the shape of f58r goes through the same `scoring.score_program` as the waves (text, nulls `atoms`, `dealt`, `words`); next to it the manuscript by the same program and from the checkpoints of waves 1–4 the difference text − atoms at every record."
question = "Would the wave have seen the true program? Which number tells it from the manuscript and up to what share of foreign pieces F?"
measure = "dV = V(text) − V(atoms), dW = words read of the text − of atoms (the atoms of the paragraph dealt among its words, the same straightener and freedom); next to it gain_words and gain_order, by which the floors select candidates."
null = "atoms inside the same record (the same code, the same program, the same freedom)."
control = "This is a check of the gauge, not of the manuscript: the true programs `q1+next2+thread4+item`, `q1+opposite+find4+thread1+item`, `q1+opposite+find4+thread1+unit`, `q1+below+bench2+sign`, favourable and valid draws (`practical.py`), clean and with 4 % of scribe errors at F 0.1 / 0.3 / 0.5. Without registration (a probe)."
script = "scripts/bruteforcers/short_programs/null_power.py, atoms_fit_scan.py"
commit = "3519cf8b"
verdict = "holds: in the model without filler (F = 0) the programs of waves 1–4 are excluded, the floor candidates were noise; the floor rule is always blind"
result = "In RemoteFox's model without filler the programs of waves 1–4 are excluded: a true program (a fixed piece per letter, with errors and without) has against `atoms` dW +0.25 to +0.60, the manuscript in none of the 57,978 records more than +0.158. A true program has against the nulls `words` and `dealt` only +6 to +525 bits (z of the family ~1.5), floor would not select it; against `atoms` at F ≤ 0.1 dW +0.25 to +0.60 and dV +3,092 to +8,685, the manuscript (57,978 records of waves 1–4 without `any`) at most +0.158 and +2,217, in the band of the truth 0. At F 0.3 the truth is at the edge of the tail of the manuscript, at F 0.5 in it; waves 1–4 are thus a \"no\" only for a cipher with little filler (F ≤ ~0.2)."
facts = ["I281"]
files = ["plant_shape_run.txt", "null_power_run.txt", "null_power_f03_run.txt", "null_power_f05_run.txt", "atoms_fit_scan_run.txt"]
data_in_git = true
```

**Main result (in RemoteFox's model without filler, 6 Nov: "the cipher contains no filler … a letter expands randomly into 1-10 letters").** The programs of waves 1–4 are excluded: a true program with a fixed piece per letter (F = 0, with scribe errors and without) has against the null `atoms` dW +0.25 to +0.60 and dV +3,092 to +8,685, the manuscript does not have a single one of the 57,978 records above +0.158 / +2,217. The floor candidates were noise. The error is in the list of programs, that is, in how the wheel is used. Limit: the plant writes a letter by a fixed piece of the cell (1–7 units, `plant_shape_run.txt`); a piece that differs in length at each occurrence of the same letter (a reading through the cuts `thread`/`free`) the waves did not have and it is not measured here (the test was stopped).

**The decision rule of floor does not see the truth.** A true program has against the nulls `words` and `dealt` +6 to +525 bits (16 plants at F ≤ 0.1, clean and with errors). The family `quarter` of wave 1 has `gain_order` median +145, MAD 159, so z ≥ 3 is not reached even by a clean favourable plant. The ordering by V and the reading by eye (practical test) find the truth, but only in a favourable draw without errors.

**The difference text − atoms sees the truth as long as the foreign pieces are few** (`null_power_run.txt`, `null_power_f03_run.txt`, `null_power_f05_run.txt`):

| true program | F 0 / 0.1 (favourable, valid, with errors and without) | F 0.3 + 4 % of errors | F 0.5 + 4 % of errors |
|---|---|---|---|
| `q1+next2+thread4+item` | dW +0.25 to +0.60, dV +3,092 to +8,685 | dW +0.10 to +0.15, dV +1,589 to +2,395 | dW +0.04 to +0.12, dV +1,089 to +1,324 |
| `q1+opposite+find4+thread1+item` | atoms do not read even 50 letters | | the truth is dropped by the filter (reads < 50 letters) |
| `q1+opposite+find4+thread1+unit` | | dW +0.15 to +0.26, dV +2,200 to +3,288 | dW +0.13 to +0.16, dV +1,473 to +1,926 |
| `q1+below+bench2+sign` | | | dW −0.01 to +0.05, dV −17 to +549 |

**Manuscript f58r** (`atoms_fit_scan_run.txt`, 59,952 records of waves 1–4 with both V; 57,978 without `any`, which reads the text and the null differently): dW median −0.032, p99 +0.056, max +0.158; dV median +170, p99 +1,207, max +2,217. Records in the band of the truth at F ≤ 0.1 (dW ≥ 0.25 or dV ≥ 3,000) are 0. By families of the cuts of wave 3 (`first`/`turns` × rules) the medians of dW are −0.10 to +0.03, no family stands out; the twelve best records (`first:…:unit`) are the tail. The program of the plant itself on the manuscript: dW −0.045, dV +335.

**What follows.** Waves 1–4 are a "no" for these programs only when the manuscript carries few foreign pieces (F ≤ ~0.2). At F 0.3 the truth lies at the edge of the upper tail of the manuscript, at F 0.5 in it. The exact reading of whole words loses a word with a foreign piece, so the truth and the null both read few words and the difference disappears. A program that writes one sign (`sign`) is invisible to the measure by itself. The practical test of the waves had F 0.1, the standard of `voynich-dev` is F 0.3 to 0.8.

**Postponed: power by the number of pages** (`2026-11-06_page_power/page_power_run.txt`, 48 of 52 cases, stopped when RemoteFox excluded filler). The only thing that holds even without filler: the best programs of wave 1 by dV hold dV per page and also on the real f58r + f58v (`q3+find4+opposite+thread1+unitafter` +1,807 → +1,736 per page, `q1+find4+thread1+wnext2` +1,207 → +1,431), so their lead over atoms is a property of the program (the cuts of the wheel look like pieces of Voynichese), not the luck of one page.

**A proposal for fixing floor (not built, by the result of the curve of pages).** Candidate = a program whose dV and dW against `atoms` lie above the upper tail of the same wave: z over the median / MAD of the whole wave (not of the family, the family is too small for a tail), both ≥ 3, `any` separately (it reads the text and the null differently). `gain_words` and `gain_order` stay as columns next to it, not as a gate. The threshold dW ≥ 0.25 / dV ≥ 3,000 from the plants is only for one page and F ≤ 0.1; for more pages and a higher F it will be given by the curve (`2026-11-06_page_power/`).

**Limits.** Four true programs, 2 draws per condition, one page, the model of foreign pieces is ours (`insert`, uniformly between letters) and the model of errors too. The checkpoints of the waves have the reading before `171'` and with `sh` as a bench, the plants the reading of today; the difference inside a record is compared, not V across. The estimate of how many pages with a common key would pull out the truth at F 0.5 (~6) is an extrapolation from the spread, not a measurement.
