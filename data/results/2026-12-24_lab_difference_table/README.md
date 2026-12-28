# Difference table: a letter as the turn between the place of the front and the place of the rest

```toml
datum = "2026-12-24"
jmeno = "lab_difference_table"
rodina = "astrolab_lab"
co = "A machine in which every front and every rest has a class 0-16 and the letter is the difference of the places in a row of seventeen; the classes are learned from the text, not from f57v."
otazka = "If nothing longer than a word holds the discs (I677), must the turn say the word itself: front = place of one disc, rest = place of the other, letter = difference of the places?"
mira = "Bits of the rest about the front for the eight frequent fronts (qok ok ot qot k lk t olk, 6 916 words), and the number of classes the learned machine gives them."
nula = "Rests dealt among the words (0.000 bits); PLANT: a difference machine from Latin and a free table of classes, 20 texts each."
kontrola = "Round-trip: a machine learned on 8 119 words (69 fronts, 105 rests) writes all 17 letters and reads back 200 letters (assert). The learning of classes on half of the leaves and reading on the other half did not pass its own control (cyclic +0.0199 against latin +0.0211 bits/word on a text the difference machine wrote)."
skript = "data/results/2026-12-24_lab_difference_table/machine.py"
verdikt = "partly"
vysledek = "The eight frequent fronts carry 0.047 bits of the rest in Currier B ZL (IT 0.046) and the learned machine holds all eight in 1 class, against 0.090 to 0.161 bits and 2 to 6 classes in the plants of the difference machine and 0.070 to 0.113 bits in the free table: it FELL for a machine whose frequent fronts stand at different places; the weaker sense of a difference table is not evaluable."
fakta = []
skripty = ["data/results/2026-12-24_lab_difference_table/machine.py"]
soubory = ["data/results/2026-12-24_lab_difference_table/run.txt"]
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/fable_astrolab/2026-12-24_difference_table), author fable_astrolab, 24 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It loads code of `2026-12-24_lab_rigid_line`.

- **Anchor:** `f66r.51` `shek|ey qok|eedar ok|al ok|edy qok|eedy qok|al ok|edy`. When nothing longer than a word holds the discs (`I677`), the turn must be said by the word itself: front = place of one disc, rest = place of the other, letter = difference of the places in the row of seventeen.
- **Machine:** every front and every rest has a class 0-16. The writer takes any front, adds the letter and writes the rest from the resulting class; the reader subtracts. The classes are learned from the text (take a piece out and put it where the likelihood of the whole is highest; first by lot, then only towards better), not from `f57v`.
- **Round-trip:** a machine learned on 8 119 words (69 fronts, 105 rests) writes all 17 letters and reads back 200 letters (`assert`).

## What decided: eight frequent fronts (`qok ok ot qot k lk t olk`, 6 916 words)
| text | bits, front about rest | classes for those eight in the learned machine |
|---|---|---|
| Currier B, ZL (+ scan) | **0.047** | **1** |
| Currier B, IT | **0.046** | **1** |
| `PLANT` difference machine from Latin, 20 texts | 0.117 (0.090-0.161) | 4.2 (2-6) |
| `PLANT` free table of classes, 20 texts | 0.087 (0.070-0.113) | 4.8 (3-7) |
| rests dealt among the words | 0.000 | - |

**FELL** for a machine whose frequent fronts stand at different places and whose letters are uneven like Latin ones: such a machine ties the rest to the front by at least 0.090 b (20/20), the text has 0.047 b and the learned machine keeps all eight fronts in one class.

## What is NOT EVALUABLE (the control did not pass, do not report as a refutation)
Learning the classes on half of the leaves and reading on the other (`ODD -> EVEN`), three machines with the same freedom: `cyclic` (difference), `latin` (random Latin square), `block` (free table 17x17). On a text the difference machine wrote itself, `cyclic +0.0199` comes out against `latin +0.0211` b/word (difference -0.027 to +0.025 over 20 texts), both below the counted table (+0.0356). Half of the leaves is not enough for the classes of 69 fronts and ~250 rests. The question "is the front x rest table a table of differences in some weaker sense" stays open. On the manuscript only: a pair of classes predicts the rest better than the counted table (`+0.10` against `+0.07` b).

## Forced condition further
**Frequent fronts are interchangeable with respect to the rest** (0.047 b): the front is not one of the two coordinates whose difference is the letter. What remains: all frequent fronts at one place of the row (the letter only in the rest, the front chooses something else), or almost equally frequent letters.

Beside it (not a new finding): for neighbouring words of a line with both fronts from the eight frequent ones (2 483 pairs), the rest of the previous word says 0.108 b about the front, the front about its own rest 0.050 b. Of that, 0.067 b is the choice of `q` after `-y` alone (`D1`, `I536`); without `q` 0.051 against 0.035. Over all fronts the tie inside a word is stronger (0.187 against 0.130).

## A look at the drawing: discs `12|3|4`, one thread, at most three pieces (anchors only, not measured)
`okedy` has 1 109 placements, `okal` 742, `tedy` 442: the trap of free rings (`I666`). The only sharp place is `f66r.54` (`qok` from `qokar` + `eeody`/`eody` from `oteeody` on R4, `sheky` the whole item R4), and that is the known thread (`I290`, `I296`, `I628-I631`). Two turning discs help only with a rule from which the reader recognizes the turn of each one separately.

## Limits
Only 17 classes; one cut of the word; the search for classes does not always reach the best; the count on frequent fronts was chosen only after the halves failed the control. `run.txt` is the whole run from the main repo (about 15 min, over the lab limit of 90 s); the short run in the lab: see the header of `machine.py`. In the main repo it waits for a fact number.
