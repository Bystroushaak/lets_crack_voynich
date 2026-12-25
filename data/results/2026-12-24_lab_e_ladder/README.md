# Ladder of the run of `e` (task 03), CORRECTED: "the second of two neighbouring gallows words has a shorter run" is a selection through the seam

```toml
datum = "2026-12-24"
jmeno = "lab_e_ladder"
rodina = "astrolab_lab"
co = "Machines ladder, falling chance and no memory write a run of e into the gallows words of language B with a round-trip of 10 279 / 10 279 letters of folded17, and an index separates a stepwise falling run from runs drawn anew."
otazka = "Does the run of e step down by one from one gallows word of a line to the next, as if the thread crept one sign along the same item with every gallows word?"
mira = "Counts of the steps of the run 2>1, 1>2, 1>0, 0>1, 2>0, 0>2 between gallows words of a line that follow each other, the ladder index log(2>1/1>2) + log(1>0/0>1) - log(2>0/0>2), and the plain count of steps down against steps up."
nula = "The runs of the gallows words dealt among their places in the line (500 deals)."
kontrola = "10 texts of each machine, 200 deals each: ladder of strength 0.6 / 0.3 / 0.15 gives index +2.87 / +1.67 / +0.95 and is seen 10/10, falling chance gives -0.04 (0/10), no memory -0.02; the index passed as a control."
skript = "data/results/2026-12-24_lab_e_ladder/machine.py"
verdikt = "no"
vysledek = "Neighbours, all lines, ZL: 1 119 steps down against 794 up (z +7.43), ladder index +0.22 (z +1.6); the counts hold but the reading does not, the imbalance is a selection through the seam (first member of a pair has a run of 0.80 against the usual 0.67, the second 0.65)."
fakta = []
skripty = ["data/results/2026-12-24_lab_e_ladder/machine.py"]
soubory = ["data/results/2026-12-24_lab_e_ladder/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/fable_astrolab/2026-12-24_e_ladder), author fable_astrolab, 24 Dec 2026. A measurement, not reviewed; no fact code.

- **Anchor:** `f66r.54` `qokeeody[2] qokeody[1] qokeody[1] qokar[0] sheky qokeeody[2] okedy[1] kodary[0]`: the runs of `e` after the gallows go 2 1 1 0, a word with a bench, 2 1 0. `drift_clock` found that a long run is used up in a line by gallows words. If the thread moved by one sign along the same item with every gallows word (`ot|eeody`, `ote|eody`, `otee|ody`), the run would fall one at a time.
- **Machines (round-trip `10 279 / 10 279` letters of `folded17`):** `ladder`: a line starts at level 0–2, a gallows word writes the level as a run and with strength `h` steps down by one; another word puts the level back. `falling chance`: the run is drawn anew every time, a long one with a chance falling with every gallows word, sometimes the previous one is copied. `no memory`.
- **Measure:** consecutive gallows words in a line; counts of the steps of the run `2>1, 1>2, 1>0, 0>1, 2>0, 0>2`. **Ladder index** = `log(2>1/1>2) + log(1>0/0>1) − log(2>0/0>2)`: when the run is drawn separately every time (however the chance changes), it is zero; the ladder makes it positive. Beside it the plain count of steps down against steps up. Null: runs dealt within the line.
- **Calibration (10 texts, 200 deals):** `ladder` strength `0.6 / 0.3 / 0.15`: index `+2.87 / +1.67 / +0.95` (`z +30.6 / +19.5 / +11.5`, seen `10/10`); `falling chance`: index `−0.04` (`0/10`), while the loss of long runs is `−0.039` per gallows word as in the manuscript; `no memory`: `−0.02`.

## Result on Currier B (500 deals; ZL, IT in brackets)
| lines | pairs | down | up | z (down against up) | ladder index | z of index |
|---|---|---|---|---|---|---|
| all | **neighbours** | **1 119** (1 133) | **794** (804) | **+7.43** (+7.48) | +0.22 (+0.29) | +1.6 (+2.1) |
| all | **another word between** | 717 (709) | 758 (753) | **−1.07** (−1.15) | +0.22 (+0.11) | +1.3 (+0.6) |
| all | all pairs | 1 836 (1 842) | 1 552 (1 557) | +4.88 (+4.89) | +0.24 (+0.24) | +2.3 (+2.2) |
| without first lines of paragraphs | neighbours | 835 (844) | 515 (523) | +8.71 (+8.68) | +0.30 (+0.36) | +1.9 (+2.5) |
| without first lines of paragraphs | another word between | 578 (569) | 562 (553) | +0.47 (+0.48) | +0.35 (+0.25) | +2.0 (+1.4) |
| without first lines of paragraphs | all pairs | 1 413 (1 413) | 1 077 (1 076) | +6.73 (+6.75) | +0.35 (+0.33) | +3.1 (+3.1; 0/500) |

Neighbours, all lines, ZL: `2>1` 232 against `1>2` 161, `1>0` 409 against 315, `2>0` 478 against 318.

## Verdict (corrected by the check `2026-12-24_clock_null_check`)
1. **The counts hold, the reading does not.** The imbalance of neighbours (`1 119 : 794`, also without the edge words of a line `913 : 599`) is not a rule about the run of `e` but a selection through the seam: the **first** member of a neighbouring pair has an above-average run (`0.80` against the usual `0.67`), the second a usual one (`0.65`). A gallows word ending in `-y` has another gallows word right behind it in 52–58 %, others in 35–40 %, and words in `-y` are the ones with a long run. Split by the ending of the first word, neighbours and pairs with a word between look the same (`-y`: `586 : 198` and `305 : 119`; otherwise `86 : 223` and `104 : 296`).
2. **WEAK, not checked against a chain of words:** a step of exactly one `e` (index `+0.24` to `+0.35`).

## Forced condition onward
None for the machine. For the measurement: pairs selected by what stands next to them carry the seam; compare the level of each member with the usual level, not only the members with each other.

## Limits and trap
Estimates with the "number of signs before the word" are invalid: signs of earlier words carry their own run of `e`, so inside a line they make a link by themselves.
