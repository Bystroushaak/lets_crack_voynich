# 2026-11-24 run_length

```toml
name = "run_length"
date = 2026-11-24
what = "S13 (wall P10; I219, I220): the length of a run of `e` and the number of `i` in family `a` as a carrier, or spelling determined by the surroundings; how much entropy of the length remains after the neighbouring units and the place in the word, measured on held-out pages"
question = "Is the length of a run of `e` (1 / 2 / 3 / 4+) and the number of `i` in family `a` (0 to 3) determined by the sign before, the sign after and the place in the word, or is it a choice that the surroundings do not tell? What do the page, the rest of the word and the run of the previous word in the line add to it?"
measure = "Cross entropy of the length on held-out pages (model on every second page, counts with a backoff to a shorter surrounding, both sides); free share = H(L | before, after, place) / H(L). Alongside: I(L; page | surroundings), I(L; rest of the word | surroundings), I(L; length of the run of the previous word in the line | surroundings) as the excess above the null and z."
null = "lengths dealt anew among runs of the same surroundings (before, after, place in the word) over the whole text, 200 draws"
control = "registration box.control beforehand (sha 02e538a1…, 05:01:34Z), rule free share >= 0.5 for runs of `e` in the canon; plants on runs of ZL A / B (runs and surroundings kept, lengths set): carrier (length = 1 + index of the Latin letter mod 3) free share 1.03 to 1.07, 4 of 4; spelling (the most frequent length of the surroundings) 0.05 to 0.16, 0 of 4; page setting (spelling + on each page a third of the surroundings with an own length) page z 30 to 140, 4 of 4; passed. The probe before (775c6c15) had the page check wrong (free share instead of page z), see changes in the registration"
script = "workbench/b0/2026-11-24_znak/run_length.py (common.py); first word of a line line_start_runs.py"
commit = "see git log"
verdict = "holds (with a limit): neighbours and place in the word say little about the length of a run of `e` (free share 0.84 to 0.96 canon, 0.74 to 0.88 ee), more about the count of `i` (0.50 to 0.57); the length after a gallows is free, after `ch`/`sh` there is almost always one `e`; in B the length carries the page, the previous run in the line and the start of the line"
result = "e canon free share his pages / A / B 1.19 / 0.96 / 0.84 (H(L) 0.87 / 1.03 / 1.04 bit), hands 1 / 2 / 3 0.96 / 0.89 / 0.85; page z 1.3 / 0.6 / 8.8, rest of the word z 0.1 / 0.4 / 3.1, previous run in the line z −0.6 / 0.3 / 3.5; e ee free share 0.95 / 0.87 / 0.76, page z 2.8 / 9.9 / 14.7, previous run 7.9 (A); i free share 0.70 / 0.54 / 0.50, page z 0.4 / 0.8 / 18.0; after `ch` before `d` 1,508 / 123 runs of 1 / 2 `e` (B), after `k` before `y` 202 / 592 / 81; run 2+ after `k`/`t` in the first word of a line B 0.146 above the other words (z +5.5), A +0.10 (z +2.0), only among runs of 1+ `e`; among all words with `k`/`t` (run 0 counted) B +0.029, A −0.029"
facts = ["I382"]
files = ["run_length_run.txt", "line_start_runs_run.txt", "first_word_defs_run.txt"]
data_in_git = true
filled = "subagent of the wheel agent (worktree znak_1124), 24 Nov 2026"
```

**Question.** The wheel agent (`odstup.md`, S13, wall P10) at his instruction on 24 Nov 2026: "don't go in just one direction, make sure they all get tried". The canon today takes a run of `e` as a repeated sign and does not handle the number of `i` outside family `a`. I219 and I220 showed that the number of `e` and `i` goes with the page. Here I ask how much the nearest surroundings say about the length.

**Result.**

- **The length of a run of `e` is hardly determined by neighbours.** On held-out pages the surroundings (before, after, place in the word) take off only 4 to 16 % of the entropy of the length: free share A 0.96, B 0.84. A planted carrier has 1.03 to 1.07, spelling 0.05 to 0.16. For the number of `i` in family `a` the surroundings (mainly the ending `n` / `r`) take off half: 0.50 to 0.57.
- **The freedom sits after a gallows, not everywhere** (`run_length_run.txt`, CONTEXTS):
  - after `ch`/`sh` the run is almost always one `e`: B `ch_d` 1,508 / 123, `ch_o` 568 / 79; A `ch_o` 393 / 27; entropy 0.2 to 0.6 bit;
  - after `k`/`t` the length varies: B `k_d` 651 / 718 / 35, `k_y` 202 / 592 / 81; A `k_y` 85 / 163 / 19; entropy 0.9 to 1.26 bit.
- **What carries the length above the surroundings (B, canon):**
  - page z 8.8 (hands 2 and 3 z 6.1 and 5.2; in A z 0.6), so I219 even after counting the neighbours;
  - previous run in the line z 3.5 (babble, I213);
  - rest of the word z 3.1.

  In the reading ee (`ch` = `ee`) everything is stronger and the previous run carries even in A (z 7.9).
- **Start of a line** (`line_start_runs_run.txt`, a description with a null of lengths dealt in the same surroundings): in the first word of a line a run 2+ after `k`/`t` is more frequent. B: by 0.146 (z +5.5), for example `k_d` 0.70 against 0.52 and `k_o` 0.64 against 0.45. A: by 0.10 (z +2.0). His pages: 0.06 (z +0.1, only 81 runs).

**Sample f66r** (his reading), runs between `k` and `o`:

| locus | word in the line | word | run |
|---|---|---|---|
| f66r.54 | 1 | `qokeeody` | 2 |
| f66r.54 | 2 | `qokeody` | 1 |
| f66r.54 | 3 | `qokeody` | 1 |
| f66r.54 | 6 | `qokeeody` | 2 |
| f66r.55 | 1 | `ykeeody` | 2 |
| f66r.55 | 3 | `okeody` | 1 |
| f66r.55 | 4 | `chekeody` | 1 |

Between `k` and `d`: `okedy` 1 (f66r.51, f66r.54), `qokeedy` and `qokeedar` 2 (f66r.51), `qokedy` 1 (f66r.76).

The surroundings, the page and the line are the same for `qokeeody` and `qokeody`, so nothing of the measured surroundings decides the one. Nor does the previous run: after 2 comes 1, after 1 come both 1 and 2. Two `e` stand on the first word of both lines (f66r.54 and .55) and on the sixth word of f66r.54.

**New hypothesis from the anomaly.** The length of a run of `e` after a gallows is free with respect to the surroundings, but in B it goes with the first word of a line (z +5.5), with the page and with the previous run. Hypothesis: the number of `e` after a gallows is a state carried by the line (S11, the line as a unit). At the start of a line the state is set ("long") and during the line it returns, as if the wheel were moved back by a step after each word. To try: length of the run by the order of the word in the line (1st, 2nd, 3rd, …) and by the distance from the last long run, with a null of shuffling words within the line.

**Axes decided by the subagent (not him):**
- surroundings = unit before, unit after, place in the word (0, 1, 2, 3+);
- lengths 4+ merged;
- `i` only in family `a` (a bare `i` outside it left out), the end of a unit (`n r l m`) as a part of the surroundings;
- leaving out every second page with a backoff β = 2;
- free share ≥ 0.5 as the boundary of "free" (the carrier as well as the page setting are free with respect to neighbours; they are distinguished by the page measure).

**Disagreement with `line_plan` (d), resolved** (`first_word_defs_run.txt`, `workbench/b0/2026-11-24_znak/first_word_defs.py`). Both probes change by one difference at a time on the same text, with the same null (words in a line or piece shuffled, 200 draws).

| step | definition | B | A |
|---|---|---|---|
| D0 | mine: runs between `k`/`t` and `o`/`y`/`d`, lines, first word against all others | +0.146 (z +5.9) | +0.103 (z +2.2) |
| D1 | every run immediately after `k`/`t` | +0.128 (z +4.7) | +0.102 (z +2.1) |
| D2 | D1, against inner words (without the last) | +0.124 (z +5.4) | +0.092 (z +2.2) |
| D3 | D2, line pieces (`word.part`) instead of lines | +0.104 (z +4.8) | +0.100 (z +2.6) |
| D4 | `meze_e_run`: words with `k`/`t`, run after the first `k`/`t`, **run 0 is counted**, pieces, against inner | +0.029 (z +2.8) | −0.029 (z −0.6) |
| D4' | D4 only for words where at least one `e` is after `k`/`t` | +0.108 (z +5.5) | +0.107 (z +2.4) |

- **The difference is made by a single thing: words with `k`/`t` without `e` after it.** D4 counts them as 0, my probe leaves them out. There are 58 to 61 % of such words, in the first word of B a little more (0.61 against 0.58). Examples of first words of lines in B that D4 counts as 0 and D0 not at all: `psheoky` (f26r.1), `tchedy` (f26v.8), `qotar` (f31r.4), `tol` (f31r.10), `ytchedy` (f33r.2), `taiin` (f33r.4).
- Lines against pieces, inner against all others and the condition on the sign after the run move the number only by 0.02 to 0.04.
- The units are the same in both probes: canon, `ch` a unit (not `ee`), a bench `ckh`/`cth` is not `k`/`t`. Neither probe removes the extra sign at the start of a line.
- **Which number holds for which question:**
  - "When a run of `e` is after a gallows, is it longer in the first word?" Yes: B +0.10 to +0.15 (z 4.7 to 5.9), A +0.09 to +0.11 (z 2.1 to 2.6, borderline), his pages nothing (z 0.2, 116 runs). My number holds, also in the definition D4'.
  - "Does a word with a gallows in the first word of a line have more often two or more `e` immediately after it?" Hardly: B +0.029 (z 2.8), A −0.029. The number of `line_plan` (d) holds. The first word, namely, has somewhat more often no `e`.
  - Both together: the first word in B is rather at the extremes (no `e`, or a long run), not simply "more `e`".
- **By place in the line** (D4', share of 2+ at the 1st to 6th word): B 0.65 / 0.57 / 0.55 / 0.54 / 0.50 / 0.53 falls from the first word; A 0.53 / 0.51 / 0.37 / 0.33 / 0.42 / 0.42, so the first and second word high, then a jump down. "The second word is the highest" from `line_plan` is in D4 in A and on his pages (0.09 / 0.14 and 0.09 / 0.21), so in the version with zeros.
- My probe has no error, it only answers a conditional question; this is now said in the header and the result above. The earlier z +5.5 was with a null of lengths dealt in the same surroundings, with a null of shuffled words it is z +5.9.

**Limits:**
- "Free with respect to the surroundings" does not mean a carrier of the plaintext: a random choice of the scribe gives the same. A carrier would be recognised only after reading.
- On his pages there are few runs (406) and the model of the surroundings on held-out pages loses (free share 1.19).
- The excesses in bits are in the listing only as z.

**Files:** (in this folder; scripts in `workbench/b0/2026-11-24_znak/`) `run_length_run.txt` (registration, check, lines, surroundings, sample f66r), `line_start_runs_run.txt` (first word of a line), `first_word_defs_run.txt` (disagreement with `line_plan` (d)).
