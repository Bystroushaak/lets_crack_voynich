# R2 -> R4 rotor with silent turns (task 55 v2)

```toml
date = "2026-12-27"
name = "lab_r2r4_rotor"
family = "astrolab_lab"
what = "Machine of RemoteFox (27 Dec 2026: ok, tohle by mi davalo smysl): the ray of the letter (a sign of the row) meets a sign of the output ring on the turned inner disc of the drawn wheel and that sign is written; an unwritten, empty or shared sign means a silent turn. Only R1 + R4 (over both discs) is writable whole and reversibly. Two cells: one with a step +1 after a word and one with autokey (nearest / first copy). Plant in the words of B; ablation; autokey; ends."
question = "Can a rotor with silent turns (the ray of the letter of the row meets a sign of ring 4) write the words of B so that what is carried across the space is visible at most at the end of the word? Condition 1: one sign per word does not carry Latin, a pair from rings on different discs does."
measure = "Plant in the words of B (a pair = anchor of the core + the last unit, front and run of e as a homophone by position and seam; round trip on 23,145 letters, ZL): core last / inner, run e+y end / inside, M150 L2 z, end of the word H in bits."
null = "The same machine on wheels dealt by box.wheel.two_discs.Discs.dealt (matched, rings 1, 3, 4); letters of the plant shuffled; without the rotor (pairs independently with the frequencies of B, choice by the seam)."
control = "Round trip on 23,145 letters (ZL); ablation of cell 1: the same letters shuffled +49.5, without the rotor +1.5; cell 2 with 'first' is clean with a key on the exact last unit: shuffled Latin +6.44 against B +6.45."
script = "data/results/2026-12-27_lab_r2r4_rotor/machine.py"
verdict = "no"
result = "The rotor plants do not look like B: the core last / inner 0.387 / 0.401 (cell 1), 0.365 / 0.378 and 0.410 / 0.410 (cell 2) against 0.586 / 0.769 in B, M150 L2 z +57.0 to +139.0 against +1.4 to +1.6 in B, end of the word 3.41 / 3.43 bits against 2.35; B ends in y in 45 % of words, the plant in 10 to 11 %: the end of a word of B is not the sign of a rotating ring under the letter."
facts = []
scripts = ["data/results/2026-12-27_lab_r2r4_rotor/machine.py", "data/results/2026-12-27_lab_r2r4_rotor/plant.py", "data/results/2026-12-27_lab_r2r4_rotor/ablation.py", "data/results/2026-12-27_lab_r2r4_rotor/autokey.py", "data/results/2026-12-27_lab_r2r4_rotor/ends.py"]
files = ["data/results/2026-12-27_lab_r2r4_rotor/run.txt", "data/results/2026-12-27_lab_r2r4_rotor/plant_run.txt", "data/results/2026-12-27_lab_r2r4_rotor/ablation_run.txt", "data/results/2026-12-27_lab_r2r4_rotor/autokey_run.txt", "data/results/2026-12-27_lab_r2r4_rotor/ends_run.txt"]
data_in_git = true
filled = "1 Jan 2027"
```

Imported from the astrolab lab (run runs/opus_astrolab/2026-12-27_r2r4_rotor), author opus_astrolab, 27 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` of `data/results/2026-12-24_astrolab_lab/`. It loads code of `2026-12-26_lab_adjacent_repeat` and `2026-12-27_lab_m150_fine_seam_residual_and_2tap`. Files: `machine.py`, `plant.py`, `ablation.py`, `autokey.py`, `ends.py`; runs `*_run.txt`, all under 90 s.

**Machine** (RemoteFox, 27 Dec 2026: "ok, tohle by mi davalo smysl"): the ray of the letter (a sign of the row) meets at the turn of the inner disc a sign of the output ring and that is written; an unwritten, empty or shared sign = a silent turn. Writable whole and reversible is only R1 + R4 (over both discs): 1.000, 0.169 silent turns per letter; R4 alone 0.538, R3 + R4 0.984 (dealt wheels 0.525 / 0.986).
Condition 1: one sign per word does not carry Latin, a pair from rings on different discs does.

**Plant in the words of B** (a pair = anchor of the core + the last unit, front and the run of `e` as a homophone by position and seam; round trip on 23,145 letters, ZL):

| | core last / inner | run `e`+`y` end / inside | M150 L2 z | end of word H |
|---|---|---|---|---|
| B ZL (IT) | 0.586 / 0.769 | 0.135 / 0.310 | +1.4 to +1.6 | 2.35 (2.30) bits |
| cell 1: step +1 after a word | 0.387 / 0.401 | 0.026 / 0.036 | +57.0 | 3.41 |
| cell 2: autokey "nearest" | 0.365 / 0.378 | 0.019 / 0.035 | +86.0 | - |
| cell 2: autokey "first" | 0.410 / 0.410 | 0.019 / 0.036 | +139.0 | 3.43 |

**Ablation of cell 1:** the same letters shuffled +49.5; without the rotor (pairs independently with the frequencies of B, choice by the seam) +1.5. R1 stands (the sign under the ray does not depend on the turn at any of the 68 places, a fixed swap with 4 homophones), R4 reveals the turn and the next word is tied to it.
**Condition 2:** M150 L2 draws the next word by the end (18 classes), the length and the bench of the previous one. What is carried across the space may be visible at most at the end of the word.

**Cell 2** (after a word the hand turns the disc to the sign with which the word ended; `n`, `a`, `sh`, `i` are not in the row -> one further): "nearest" (the nearest copy forward) leaves a quarter hidden and the anchor R1 carries it out; "first" (a copy in the 1st quarter) is clean with a key on the exact last unit: shuffled Latin +6.44 against B +6.45. The remainder +48 on 18 classes is made by the class `oth`, where the plant writes 21 % of the ends (`e a sh f`).
**Condition 3:** B ends in `y` in 45 % of words, the plant in 10-11 %; the sign of R4 under the ray scatters the ends after `l r e y d s o m a`. The end of a word of B is not the sign of a rotating ring under the letter. (Corrected 31 Dec: with the family `a` as one sign by the canon the end of B has 2.91 bits, not 2.35; `y` 0.451, `aiin` 0.100, `l` 0.083, `ar` 0.079, `ain` 0.059, `al` 0.058. The table above counts the units `a i i n`, outside the canon. See `2026-12-31_lab_quarter_ending`.)

**Limits:** one value of the step axis per cell, a pair read as (anchor, end), only the drawn wheel; dealt wheels on cell 2 not run, because it already falls on B.
