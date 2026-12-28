# A step from the line above, or a disc that keeps turning under the paragraph? The disc fell: the margin remembers a single line

```toml
datum = "2026-12-25"
jmeno = "lab_step_or_turning_disc"
rodina = "astrolab_lab"
co = "Two machines: StepDown (the hand looks at the start of the line above, moves on along a circle of signs and writes what stands there; carries nothing that is not on the page) and TurningDisc (a disc with the same signs turns by one place every `pace` lines whatever was written; the carried pointer)."
otazka = "Is the one-way order of line starts (d -> q -> bench in three lines one under another at f85r1.14-16) a step from the visible line above, or a disc that keeps turning under the paragraph?"
mira = "For distances 1 to 5 lines the table 'start of line, start of the line `lag` below' and how far it is from a table read the same way up and down (`one way`); `far` = sum of `one way` over distances 2 to 5."
nula = "`inside` (starts dealt in the paragraph), `place` (dealt among paragraphs at the same place: first six lines, last six, a third of the body), `chain` (a text written line by line from its own first-order table, that is everything the sign above can write and nothing more)."
kontrola = "write(*read(starts)) == starts on all bodies of paragraphs (B 419/419 and 413/413, A 232/232 and 235/235) and on all planted texts; plants 12 texts per machine, strength matched to `one way` of the text at distance 1."
skript = "data/results/2026-12-25_lab_step_or_turning_disc/machine.py"
verdikt = "partly"
vysledek = "At distance 1 `one way` is z +7.4 / +7.2 against `inside` (B, ZL / IT), at distances 2 to 5 nothing above the chain (`far` 148 and 147 of 300 in B; 114 and 89 of 300 in A) while a planted TurningDisc is seen 12/12 and 12/12: every pointer carried from line to line outside the page FELL, StepDown HOLDS."
fakta = []
skripty = ["data/results/2026-12-25_lab_step_or_turning_disc/machine.py"]
soubory = ["data/results/2026-12-25_lab_step_or_turning_disc/run.txt"]
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/fable_astrolab/2026-12-25_step_or_turning_disc), author fable_astrolab, 25 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` of `data/results/2026-12-24_astrolab_lab/`.

- **Anchor:** `f85r1.14-16` (clean reading) start with `darar` / `qokeeodain` / `shoiin`, that is `d -> q -> bench` in three lines one under another.
- **Forced question, two machines:** `StepDown`: the hand looks at the start of the line above, moves on along a circle of signs and writes what stands there; it carries nothing that is not on the page. `TurningDisc`: a disc with the same signs turns by one place every `pace` lines whatever was written, and the start of a line is a sign a little way from the pointer; the pointer is carried.
- **Machines both ways:** `write(*read(starts)) == starts` on all bodies of paragraphs (B 419/419 and 413/413, A 232/232 and 235/235) and on all planted texts.
- **Count without the circle:** for distances 1 to 5 lines the table "start of line, start of the line `lag` below" and how far it is from a table that reads the same way up and down (`one way`). Nulls: `inside` (starts dealt in the paragraph), `place` (dealt among paragraphs at the same place: first six lines, last six, a third of the body), `chain` (a text written line by line from its own first-order table, that is everything the sign above can write and nothing more). `far` = sum of `one way` over distances 2 to 5.
- **Plants:** 12 texts per machine, strength matched to `one way` of the text at distance 1.

## Result (z against the null; ZL / IT; plants in A: step seen 0/12 and 1/12, disc pace 1 12/12 and 10/12, pace 3 12/12)
| text | lag 1 | lag 2 | lag 3 | lag 4 | lag 5 | `far` against `chain` |
|---|---|---|---|---|---|---|
| **B**, against `inside` | **`+7.4 / +7.2`** | `-0.4 / -0.2` | `+0.9 / +1.3` | `+1.1 / +1.7` | `+1.9 / +1.2` | |
| **B**, against `place` | `+6.0 / +5.8` | `-1.6 / -1.8` | `-0.5 / -0.3` | `+0.7 / +0.9` | `+1.2 / +0.3` | |
| **B**, against `chain` | `-1.8 / -1.9` | `-2.0 / -1.7` | `+0.1 / +0.5` | `+0.7 / +0.9` | `+1.5 / +0.7` | **148 and 147 of 300** |
| **A**, against `inside` | **`+7.7 / +8.0`** | `+1.1 / +2.1` | `+1.1 / +1.1` | `+1.6 / +1.6` | `+1.0 / +1.3` | |
| **A**, against `chain` | `-1.4 / -1.4` | `-1.0 / -0.6` | `+0.1 / +0.1` | `+1.2 / +1.0` | `+0.7 / +0.9` | 114 and 89 of 300 |
| plant `StepDown` (0.15), against `chain`, B | `-1.5 / -1.3` | `-0.6 / -0.7` | `+0.1 / 0.0` | `-0.5 / -0.2` | `-0.5 / -0.2` | seen 0/12 and 0/12 |
| plant `TurningDisc` pace 1 (0.42), B | `-1.5 / -1.5` | `+7.0 / +6.5` | `+6.8 / +5.1` | `+1.0 / +0.6` | `+0.5 / +0.4` | **seen 12/12 and 12/12** |
| plant `TurningDisc` pace 3 (0.70), B | `-1.7 / -1.8` | `+7.6 / +7.5` | `+20.8 / +22.9` | `+17.4 / +17.0` | `+13.5 / +14.0` | **seen 12/12 and 12/12** |

## Verdict
1. **FELL (calibrated, B and A): `TurningDisc`,** that is every pointer carried from line to line outside the page. The direction `y -> d -> q -> bench` is in the text only between neighbouring lines; two lines below it is not there (`-0.4 / -0.2`) and further it stays at `+1`. At distances 2 to 5 the text has nothing beyond what the sign above writes by itself.
2. **HOLDS: `StepDown`.** A first-order chain from the text's own table writes the whole profile; a planted step from a visible sign does not differ from its chain either (negative control 0-1/12).
3. **The direction is not a place in the paragraph:** against dealing among paragraphs at the same fine place `+6.0 / +5.8` (B) and `+7.0 / +7.2` (A) remain.

## Forced condition further
The setting of the line start is **not carried on the wheel**: what the hand knows about the line above it, it reads from the page, from its first sign, and two lines up it knows nothing. A machine with a slow circle that goes on from line to line (direction 6) and a series of lines in depth with the same shift at the margin both fall. What remains is the question why the step goes in one direction: all three leading signs of the order (`y`, `d`, `q`) are detachable prefixes and `q` always stands before `o`, so `o` above `q` may be an `o-` word to which the hand glued a `q` at a collision.

## Limits
The nine (A eight) most frequent signs, the others merged. Pace of the disc only 1 and 3; a disc weaker than half of the strength of the text need not be seen. At distance 2 the text in B is below its own chain (`-2.0 / -1.7`), not judged. ZL and IT are not independent.
