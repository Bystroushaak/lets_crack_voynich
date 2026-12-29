# 2026-11-19 bench_sides

```toml
name = "bench_sides"
date = 2026-11-19
what = "Words around a word with a bench (`ckh`, `cth`, `cph`, `cfh`) against words around a word with the same gallows bare: is it visible in the text that a bench changes the quarter or the setting of the wheel?"
question = "RemoteFox 19 Nov 2026 (the wheel agent's chat): \"are we able to see in the text whether the cth signs in a bench somehow change quadrants? … have we tried it on more pages and do we see some patterns?\""
measure = "A word with one gallows is a pivot; a pivot with a bench against a bare pivot of the same page, the same gallows and the same last sign (`same_start` additionally the same first sign). The distance (half of the sum of differences of shares) of the start of the word after the pivot and one further, of the end of the word before the pivot and one further; the starts of all words of a line before the pivot against all after it; `p` against `f` on both sides of a bench `ckh` / `cth`; by pages."
null = "The label of a bench dealt anew within groups (500 dealings), z and the number of dealings as far."
control = "Without a planted text: every \"ne\" is weak."
script = "scripts/analysis/kolo/bench_sides.py sides | split | same_start"
commit = "see git log"
verdict = "weak no: the influence of the bench reaches only one word, the lines before and after a bench do not differ, `p`/`f` does not switch across a bench; what changes on the neighbouring word is the known seam (I330) or the spelling of the word; the only new trace (after a word with a bench inside, `ch` does not start) is only in language A and on four pages and was selected after viewing"
result = "The word one further before and after the pivot nothing (A z −0.5 and +1.2, B z −0.2 and −0.4), the line before against the line after nothing (A z 0.0, B z +1.7). `p`/`f` across a bench `ckh`/`cth` the same letter A 13 of 16, B 19 of 25 (without a bench between 0.64 and 0.67). After `-n` a bench only at the start of a word (A z +12.5, B z +5.3); for a bench inside a word after matching the first sign of the word B z +1.1. After a word with a bench inside the next word begins with `ch` in A 0.09 against 0.32 (5 of 500), on four pages 1 of 27 against 17 of 69, in B not (0.15 against 0.13)."
facts = ["I343"]
files = ["sides_run.txt", "split_run.txt", "same_start_run.txt"]
data_in_git = true
filled = "by hand (write-up, 20 Nov 2026)"
```

## Why

A bench gallows is according to him a flag (L33): a setting, a different disc than normal, another quadrant. If a bench changed the quarter or the setting of the wheel, the words after it (or the whole rest of the line) should look different than after a word with the same gallows without a bench. Measured on his four pages (f66r, f58r, f49v, f85r1 in his reading) and on the rest of the manuscript in the ZL transcription by languages A (114 pages) and B (83 pages).

## What came out

**Result:** weak ne. The influence of a bench reaches only the neighbouring word and even there it is a known seam or the spelling of the word.

`sides_run.txt`, the distance of pivots with a bench and bare ones, in brackets the dealt (z; dealings as far of 500):

| what | four pages | language A | language B |
|---|---|---|---|
| start of the word after the pivot | 0.246 (z +0.8; 109) | 0.126 (z +3.5; 0) | 0.094 (z +3.7; 0) |
| start of the word one further after | 0.189 (z −0.7) | 0.102 (z +1.2; 54) | 0.050 (z −0.4) |
| end of the word before the pivot | 0.080 (z −1.1) | 0.157 (z +5.8; 0) | 0.243 (z +19.4; 0) |
| end of the word one further before | 0.143 (z −0.3) | 0.049 (z −0.5) | 0.035 (z −0.2) |
| line before against line after (difference bench − bare) | −0.002 (z −1.5) | +0.011 (z 0.0) | +0.015 (z +1.7; 21) |

Pivots with a bench: four pages 51 (`t` 23, `k` 15, `p` 10, `f` 3), A 989, B 928.

- **Only one word.** One word further before or after nothing differs, and the line before a bench does not differ from the line after it more than for a bare gallows.
- **`p` and `f` do not switch across a bench.** The two nearest words with `p` or `f` in a line, between which stands a bench `ckh` or `cth`, have the same letter in A 13 of 16 and in B 19 of 25; without a bench between them A 156 of 243 (0.64), B 447 of 668 (0.67).
- **The end of the word before is the seam from I330.** Split by the place of the gallows in the word (`split_run.txt`): a bench at the start of a word A z +12.5, B z +5.3 (after `-n` almost always, I330); after `o` / `qo` / `y` A z +0.2, B z +1.8; inside a word A z −0.1, B z +8.7. For a bench inside a word in B it is carried by the first sign of the word: when the groups are also split by it (`same_start_run.txt`), z +1.1 remains (words in `ch` after `-n`: with a bench 129 of 332, bare 85 of 278).
- **The only new trace, selected after looking.** After a word with a bench inside the next word begins with `ch` rarely: A 0.09 against 0.32 (`same_start`, z +2.3, 5 of 500), four pages 1 of 27 against 17 of 69 (`split`), by pages (all pivots, at least 8 with and without a bench) in A after a word with a bench less `ch` on 39 pages and more on 14. In B not: 0.15 against 0.13.

**Limits:** without a planted text, so the "no" is weak; the distance of distributions is a coarse measure that sums all starts of words; the trace with `ch` was selected from the printout after looking and did not repeat in B; a pivot is a word with exactly one gallows, words with two are not counted; a bench is not read as a bare gallows, it is the measured thing.

**Files:** `sides_run.txt` (neighbouring words, the line before and after, `p`/`f`, by pages), `split_run.txt` (by the place of the gallows in the word and by pages), `same_start_run.txt` (A and B, a bench inside a word, groups also by the first sign).

The probe was run on 19 Nov outside the repo; the script in the repo gives the same numbers (the difference is only in the order of items with the same share in the printout of shares).

**Commands** (from `data/`):

```
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/bench_sides.py sides
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/bench_sides.py split
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/bench_sides.py same_start --words A,B
```
