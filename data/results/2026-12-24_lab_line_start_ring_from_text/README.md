# Ring of line starts read off the text: the direction downwards exists and is not a paragraph drift; a closed ring not proven

```toml
datum = "2026-12-24"
jmeno = "lab_line_start_ring_from_text"
rodina = "astrolab_lab"
co = "Machine RingWalk on a ring with one place for each frequent line start (d y s q o t sh ch l), the ring searched in the table of what stands under what on every other folio and judged on the rest."
otazka = "Does the order of line starts one under the other, read off the text, have a direction down the page that is not a paragraph drift, and does it close into a circle through all nine frequent starts?"
mira = "Distance of the table from one reading the same upward and downward (sum of (n_ab - n_ba)^2 / (n_ab + n_ba)), and the sum of forward minus backward counts on the best circle found on one half of the folios and judged on the other, as z against the nulls."
nula = "Two nulls, 300 deals each: `inside` (starts dealt inside the paragraph) and `rank` (starts dealt among lines with the same place in their paragraph, which keeps the drift 'other signs at the top than at the bottom')."
kontrola = "Plant with strength s: a line start written by a walk on a hidden ring (steps of 1 to 3 places); seen as the one-way table at 0.5 and 0.25 and at 0.1 (z +7.5 / +2.3), but the closed ring is not seen at 0.1, the strength of the manuscript, so the control passes only for a ring walked at a quarter of lines and more."
skript = "data/results/2026-12-24_lab_line_start_ring_from_text/machine.py"
verdikt = "partly"
vysledek = "One-way table z +7.6 / +7.2 against inside (0/300) and +4.5 / +4.6 against rank (0/300); the circle found on one half holds on the other only weakly (inside z +3.1 and +1.8 in ZL, +1.0 and +1.4 in IT; reach 0, 14, 53, 26 of 300)."
fakta = ["I682"]
skripty = ["data/results/2026-12-24_lab_line_start_ring_from_text/machine.py"]
soubory = ["data/results/2026-12-24_lab_line_start_ring_from_text/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/fable_astrolab/2026-12-24_line_start_ring_from_text), author fable_astrolab, 24 Dec 2026. A measurement, not reviewed; no fact code.

- **Anchor:** the table "what stands under what" at the starts of lines of B has a direction: under `q` comes `ch`, under `ch` `t`, under `t` `y`, under `y` `d`, under `d` `q` again; each link forward above `1.25x` the deal, backward at most `1.1x`. The drawn rings do not carry that order (`line_start_ring_walk`). Direction 1: read the real wheel off the text.
- **Machine:** `RingWalk` on a ring with one place for each frequent start (`d y s q o t sh ch l`): the hand keeps its place and for the next line goes forward to the wanted sign; both ways as in `line_start_ring_walk`.
- **I picked the circle by eye from the whole table, therefore:** (1) the best circle (the sum of "forward minus backward" on the links, each divided by the root of the sum) is searched on every other folio and judged on the rest; (2) two nulls: `inside` (starts dealt inside the paragraph) and `rank` (dealt among lines with the same rank in the paragraph; keeps the drift "other signs at the top than at the bottom", which gives a direction but does not close a circle); (3) the whole table: how far it is from a table that reads the same upward and downward; (4) plant: with strength `s` a line start is written by a walk on a hidden ring (step of 1 to 3 places).

## Result (300 deals; ZL / IT)
| text | table in one direction, z from `inside` | z from `rank` | circle from half 1 → half 2, sum: z from `inside` (reach) | half 2 → 1 |
|---|---|---|---|---|
| **manuscript B** | **`+7.6 / +7.2`** (0/300) | **`+4.5 / +4.6`** (0/300) | `+3.1` (0) / `+1.0` (53) | `+1.8` (14) / `+1.4` (26) |
| planted `0.5` | `+62 / +57` | `+62 / +60` | `+10.0 / +8.4` (0) | `+9.6 / +9.4` (0) |
| planted `0.25` | `+20 / +17` | `+20 / +16` | `+4.6 / +3.6` (0) | `+4.0 / +4.6` (0) |
| planted `0.1` | `+7.5 / +2.3` | `+7.4 / +1.7` | `+2.2` (7) / `+0.6` (77) | `+1.1` (36) / `-0.1` (165) |

Against the `rank` null the sum of the manuscript comes out `+2.3` (2/300) and `+1.8` (7/300) in ZL, `+1.0` and `+1.5` in IT. Circles found: ZL `d q ch t s l sh o y` and `d o q ch l sh s t y`, IT `d q y ch s l sh o t` and `d o s q sh ch l t y`. The step of the walk against circles in another order is a weak judge even for the plant (`z -2` at strength `0.5`); manuscript `-1.4 / -0.4` and `-1.6 / -1.3`.

## Verdict
1. **HOLDS: the order of line starts has a direction down the page.** The table reads differently downward than upward (`z +7.6 / +7.2`) and to a large part it is not a drift along the paragraph (`z +4.5 / +4.6` against the null that keeps the drift). In size like a one-way walk at about a tenth of the lines. Individual pairs were already known to `E20` (`q` above `ch` 37:12, `y` above `d` 58:33); new is that it holds for the table as a whole and that it is not a drift.
2. **NOT PROVEN: a closed ring through all nine signs.** A circle from one half of the folios holds weakly on the other (ZL 0/300 and 14/300, IT 53/300 and 26/300) and it is rearranged between the halves. Only the core is stable: **`y → d → q → bench (ch, sh)`**. At the strength the manuscript has (plant `0.1`) this test does not see a circle either; only a circle walked at a quarter of the lines and more can be excluded.

## Forced condition further
The start of a line is not only "somewhere other than last time" (`line_start_beaks`), but **"onward in one direction"**: `d`, then `q`, then a bench. A machine that draws the start of a line from the favourite signs of the paragraph and only avoids the line above does not write the table. On the drawn wheel, `d` items (`daram`, `dal`) stand right before the single `q` (`qokar`) and `shkeal`, `sher` after it; but as a whole ring 1 does not carry the order.

## Limits
Only the first sign of a line, only language B, 1509 pairs. The `rank` null keeps the rank of a line from the top, not from the bottom (last lines of paragraphs have starts of their own). ZL and IT are not independent. A ring with one place per sign; copies of signs (as on `f57v`) not tried.
