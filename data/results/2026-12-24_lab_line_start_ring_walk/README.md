# Line start as a walk along a drawn ring of f57v: in full form it falls, a weaker test does not see

```toml
datum = "2026-12-24"
jmeno = "lab_line_start_ring_walk"
rodina = "astrolab_lab"
co = "Machine RingWalk, both ways: the hand keeps its place on a drawn ring of f57v and the next line starts with the first sign of the nearest item ahead; the message is the steps, the writing the first signs of the items."
otazka = "Is the sequence of line starts one under the other a short walk along ring 1, 3 or 4 in the drawn order of the items?"
mira = "Mean step (in items) between the starts of lines one under the other in paragraph bodies of B, a line whose start is not on the ring breaks the run."
nula = "The same ring with its items dealt into another order, 300 deals; it keeps the number of copies of every sign and judges only the order."
kontrola = "A planted walk (steps with a mean of three items) is seen at strength 1.0 (z -6.0 / -6.4, reach 0/300) but not at 0.3 or 0.1 (z -0.2 / -0.5 and +1.1 / +1.2), so only a walk writing all line starts is excluded."
skript = "data/results/2026-12-24_lab_line_start_ring_walk/machine.py"
verdikt = "no"
vysledek = "Ring 1 forward step 15.85 / 15.99 against dealt 14.62 ± 0.69 / 14.89 ± 0.74 (z +1.8 / +1.5); ring 3 forward z +2.4 / +2.6; ring 4 backward z -1.6 / -1.7 (6 and 7 of 300)."
fakta = []
skripty = ["data/results/2026-12-24_lab_line_start_ring_walk/machine.py"]
soubory = ["data/results/2026-12-24_lab_line_start_ring_walk/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/fable_astrolab/2026-12-24_line_start_ring_walk), author fable_astrolab, 24 Dec 2026. A measurement, not reviewed; no fact code.

- **Anchor (from the table in `line_start_beaks`):** the avoidance of the sign above is carried almost entirely by `q` (`q` under `q` 13 against 49 dealt, `s` under `s` 51 against 52), under `d` and `o` comes `q` (80 against 46, 48 against 29), under `q` a bench (`sh` 30 against 11, `ch` 29 against 11). On the wheel `q` stands at a single place (`qokar`, ring 1) and right before it `daram`, `okeey`, `dal`, `opaiin`.
- **Forced question:** the hand keeps its place on the ring and the next line starts with the sign of the nearest item ahead. A sign with one copy then cannot repeat without a full turn, a sign with many copies can.
- **Lookup:** a walk along ring 1, 3, 4 from line to line was never tried (`I670` only a series of seventeen, `E21` an abstract circle, `I404` a walk between words in a line ✖).
- **Machine `RingWalk`, both ways:** the message is the steps (how many items ahead), the writing the first signs of the items; `write(read(x)) == x` on all runs of lines whose starts stand on the ring (420, 443, 429).
- **Count:** the mean step between the starts of lines one under the other (paragraph bodies of B). **Null with the same freedom:** the same ring with its items dealt into another order (300x); it keeps the number of copies of each sign and judges only the order.

## Result (ZL / IT; `z` below zero = shorter steps than the dealt rings)
| ring, direction | pairs on the ring | step | dealt | z | reach |
|---|---|---|---|---|---|
| 1 forward | 1201 / 1187 (80 %) | `15.85 / 15.99` | `14.62 ± 0.69 / 14.89 ± 0.74` | `+1.8 / +1.5` | 285, 273 |
| 1 backward | | `15.65 / 15.75` | `14.68 / 14.83` | `+1.4 / +1.3` | 277, 266 |
| 3 forward / backward | 927 / 902 (61 %) | `11.85 / 11.93` | `10.58 / 10.54` | `+2.4 / +2.6` and `+2.1 / +2.3` | 293, 297 |
| 4 forward / backward | 894 / 872 (59 %) | `8.70`, backward `8.20` | `9.59 ± 0.85` | `-1.0 / -0.9` and `-1.6 / -1.7` | 44, 6 / 52, 7 |
| planted walk, strength 1.0 | 1509 | `5.71` | `9.78 ± 0.68` | `-6.0 / -6.4` | 0 |
| planted walk, strength 0.3 / 0.1 | | | | `-0.2 / -0.5` and `+1.1 / +1.2` | 151, 256 |

## Verdict
1. **FELL in full form:** line starts are not a short walk along ring 1 or 3 in the drawn order; the steps are rather longer than on the dealt rings. Ring 4 backward `z -1.6 / -1.7` (6 and 7 of 300), with six looks nothing.
2. **Limit:** the test sees only a walk that writes all the starts; a third of them it no longer sees. Weaker forms are **not evaluable** by this count, not refuted.

## Forced condition further
The order "what under what" at line starts is not the order of the items of the drawn wheel. But the table has a direction (`q → ch → t → y → d → q`, each link forward above `1.25x`, backward below `1.1x`): the circle has to be read off the text, not off the drawing (direction 1), and tried on folios where it did not arise (`line_start_ring_from_text`).

## Limits
The mean step is a rough measure (signs with many copies always have a short step). Only the first sign of a line, only B.
