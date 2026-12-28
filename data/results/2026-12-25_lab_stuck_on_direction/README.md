# Is the one-way direction of line starts a sign glued on at a collision? No: with the glued signs taken off the direction stays

```toml
datum = "2026-12-25"
jmeno = "lab_stuck_on_direction"
rodina = "astrolab_lab"
co = "Machine StuckOn: the hand has a word; when it starts like the written line above it and a flag says so, it glues on the mark of that sign; the reader sees the mark and after it the sign the line above starts with, and takes the mark off."
otazka = "Is the one-way direction of line starts (o above q more often than q above o) produced by gluing a sign on at a collision?"
mira = "A line is 'glued' when its second sign is the first sign of the line above it and the first is not; `taken off` reads every such line without its first sign; direction = distance 'above minus below' over pairs of frequent signs; counts without a table of marks."
nula = "What the same code gives on the first words dealt in the paragraph (what taking off does to any text is thus in the null); 300 dealings."
kontrola = "write(*read(lines)) == lines on all bodies (B 419/419 and 413/413, A 232/232 and 235/235) and on plants; control StepDown (the hand takes another word that starts two places further on the circle; nothing is glued); plants median of 12 texts."
skript = "data/results/2026-12-25_lab_stuck_on_direction/machine.py"
verdikt = "no"
vysledek = "In B gluing at every collision writes no direction (+0.3 / +0.3 against +10.7 / +12.0 of the text); in A it writes at most half to two thirds (+5.4 / +7.0 against +10.5 / +11.2) and after taking off +2.0 / +1.0 remains against +8.1 / +9.2 of the text; glued lines 153 / 155 against 113.3 and 114.7 +- 7.5 in A (z +5.3 / +5.3, 0 of 300)."
fakta = []
skripty = ["data/results/2026-12-25_lab_stuck_on_direction/machine.py"]
soubory = ["data/results/2026-12-25_lab_stuck_on_direction/run.txt"]
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/fable_astrolab/2026-12-25_stuck_on_direction), author fable_astrolab, 25 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` of `data/results/2026-12-24_astrolab_lab/`. It loads code of `2026-12-25_lab_step_or_turning_disc`.

- **Anchor:** `f85r1.14-16` (`darar` / `qokeeodain` / `shoiin`). The step down is visible and remembers a single line (`step_or_turning_disc`). Gluing on a sign is a step that goes in one direction only: a hand whose word starts like the line above it puts a sign in front of it (`qo...` under `o...`) and never takes one away, so `o` stands above `q` more often than `q` above `o`.
- **Machine `StuckOn` both ways:** the hand has a word; when it starts like the written line above it and a flag says so, it glues on the mark of that sign. The reader sees the mark and after it the sign the line above starts with, and takes the mark off. `write(*read(lines)) == lines` on all bodies (B 419/419 and 413/413, A 232/232 and 235/235) and on plants.
- **Control `StepDown`:** the hand takes another word that starts two places further on the circle; nothing is glued.
- **Counts without a table of marks:** a line is `glued` when its second sign is the first sign of the line above it and the first is not. `Taken off` reads every such line without its first sign. Direction = distance "above minus below" over pairs of frequent signs, against what the same code gives on the first words dealt in the paragraph (what taking off does to any text is thus in the null).

## Result (ZL / IT; z and how many of 300 dealings reach it; plants median of 12 texts)
| text | glued lines | direction as written | direction after taking off |
|---|---|---|---|
| **B, manuscript** | 88 / 92 against 74.2 and 77.6 +- 6.9 (`z +2.0 / +2.1`) | `+10.7 / +12.0` (0, 0) | **`+8.0 / +9.4`** (0, 0) |
| B, `StuckOn` at every collision | glues 138 / 134 signs | **`+0.3 / +0.3`** (seen 1/12, 0/12) | `-0.5 / -0.5` |
| B, `StepDown` (0.15) | | `+12.7 / +10.0` (12/12) | `+11.1 / +9.6` (12/12) |
| **A, manuscript** | **153 / 155 against 113.3 and 114.7 +- 7.5** (`z +5.3 / +5.3`, 0 of 300) | `+10.5 / +11.2` (0, 0) | **`+8.1 / +9.2`** (0, 0) |
| A, `StuckOn` at every collision | glues 130 / 125 signs | `+5.4 / +7.0` (12/12) | `+2.0 / +1.0` (seen 3/12, 4/12) |
| A, `StuckOn` at every other | glues 63 / 64 | `+1.1 / +1.8` (3/12, 2/12) | `+0.5 / +0.8` |
| A, `StepDown` (0.15) | | `+7.3 / +7.2` (12/12) | `+4.7 / +5.5` (11/12, 10/12) |

The most frequent gluing: in A `q+o` under `o` 78x (then `sh+o` 15, `t+o` 11), in B `q+o` under `o` 48x.

## Verdict
1. **FELL (B and A): the direction from gluing.** In B gluing even at every collision writes no direction (`+0.3` against `+10.7 / +12.0` of the text): `o` rarely starts a line there and the other marks go against each other (`y` under `d`, `d` under `y`). In A it writes at most half to two thirds (`+5.4 / +7.0` against `+10.5 / +11.2`) and after taking off `+2.0 / +1.0` of it remains, while `+8.1 / +9.2` remains of the text.
2. **HOLDS only as a side matter in A:** there are 40 more glued lines than after dealing (`z +5.3`, almost all `qo...` under `o...`). It agrees with `mark_when_needed` (a mark at a collision for hand 1), this time without the table of marks `E14`.
3. **The machine is lossy:** on plants the reader takes a sign off even in 41 to 52 lines per text where the hand glued nothing (plain `qo...` under `o...`). By a rule the mark cannot be taken off.

## Forced condition further
The one-way step down does not arise by adding something in front of the word; it is a choice of the whole start of the line by the start above. Already closed: the circle of the wheel, the place in the paragraph, the carried pointer, the seam, the order of signs in a word, gluing. What remains is the knot `q`: under `d...` and `o...` stands `qo...`, under `qo...` a bench, and otherwise the direction does not hold (`y` above `d` is the only other pair).

## Limits
The nine (A eight) most frequent signs. In B the take-off test has no positive plant (gluing writes no direction there), the verdict stands on that. In A taking off does not remove everything from a plant (3-4 of 12 still seen). ZL and IT are not independent.
