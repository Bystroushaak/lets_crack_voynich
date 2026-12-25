# The margin by hand and section (task 18, point 1): the direction is the same for all hands, the strength and the sticking of marks are not

```toml
datum = "2026-12-25"
jmeno = "lab_margin_by_hand"
rodina = "astrolab_lab"
co = "The machines of mark_or_word and mark_when_needed (a line start = a mark + a base, cut E14, checked on every row of the table) counted for every hand (Davis 1-5, starts.tsv, ZL) and every kind of page."
otazka = "Is the rule of the aid for line starts (avoiding the start above, the order of who is under whom, the mark when needed) the same for all hands, with only the habit of the scribe allowed to differ?"
mira = "For every group: the direction of the visible sign (z against starts dealt among lines with the same place from the top and from the bottom), the carrying pairs, the avoiding (matches under each other against dealt ones) and the mark at a collision (against marks dealt inside the base)."
nula = "Line starts dealt among lines with the same place from the top and from the bottom (200 deals); marks dealt inside the base."
kontrola = "A plant of strength 0.15 in the geometry of each group (a line takes the start whose sign is next on the fixed wheel after the sign above) is seen in 10/10 for hand 1, 9/10 for hands 2 and 3, but in sections under 300 lines only in 2-3 of 10 (A pharmacy 2/10, B herbal 3/10)."
skript = "data/results/2026-12-25_lab_margin_by_hand/machine.py"
verdikt = "partly"
vysledek = "All five carrying pairs go the same way for hands 1, 2 and 3 (15 of 15; direction z +4.8, +2.5, +1.7), but the matches under each other are 0.42, 0.66 and 0.83 of the expected, and the mark at a collision is only hand 1 (z +6.2; hands 2 and 3 +1.0, +1.7)."
fakta = ["I684"]
skripty = ["data/results/2026-12-25_lab_margin_by_hand/machine.py"]
soubory = ["data/results/2026-12-25_lab_margin_by_hand/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/fable_astrolab/2026-12-25_margin_by_hand), author fable_astrolab, 25 Dec 2026. A measurement, not reviewed; no fact code.

- **Question:** we know three things about the start of a line: it avoids the start above itself, the order "who is under whom" has a direction (`y`, then `d`, then `q`, then a bench), and in Currier A the mark `E14` is given when the word would repeat the start above (`mark_when_needed`). The rule of the aid should be the same for all hands, the habit of the scribe may differ.
- **Machines:** as in `mark_or_word` and `mark_when_needed` (a line start = a mark + a base, cut `E14`, checked on every row of the table).
- **Counts for every hand (Davis 1–5, `starts.tsv`, ZL) and kind of page (`picture` in `box.sources`):** the direction of the visible sign (against starts dealt among lines with the same place from the top and from the bottom), the carrying pairs, the avoiding (matches under each other against dealt ones), the mark at a collision (against marks dealt inside the base).
- **Plant in the geometry of each group:** starts dealt, with a strength 0.15 a line takes the start whose sign is next on a fixed wheel after the sign above. It says where the count of direction has power.

## Result (ZL; 200 deals)
| group | lines | direction z (reach) | plant: z, seen | matches under each other / dealt | mark at a collision (z) | `y:d` | `d:q` | `o:q` | `q:ch` | `q:sh` |
|---|---|---|---|---|---|---|---|---|---|---|
| **hand 1** (A) | 1033 | `+4.8` (0) | `+7.7`, 10/10 | `48 / 115` (0.42) | 59 of 76 (`+6.2`) | 34:23 | 32:19 | 62:34 | 22:13 | 14:11 |
| **hand 2** (B) | 993 | `+2.5` (0) | `+5.0`, 9/10 | `79 / 120` (0.66) | 17 of 43 (`+1.0`) | 31:16 | 54:35 | 26:19 | 19:10 | 20:7 |
| **hand 3** (B) | 794 | `+1.7` (16) | `+4.5`, 9/10 | `68 / 82` (0.83) | 21 of 46 (`+1.7`) | 31:26 | 18:5 | 17:6 | 6:1 | 8:4 |
| A, herbal | 868 | `+2.6` (3) | 9/10 | `38 / 99` | `+5.5` | 23:14 | 24:18 | 58:32 | 21:13 | 12:11 |
| A, pharmacy | 143 | `+2.8` (2) | 2/10 | `4 / 16` | – | 8:9 | 8:1 | 4:2 | 1:0 | 2:0 |
| B, baths | 601 | `+1.0` (31) | 8/10 | `48 / 85` | `+0.2` | 11:4 | 43:29 | 17:11 | 13:8 | 11:6 |
| B, herbal | 297 | `+1.2` (28) | 3/10 | `20 / 32` | `+0.6` | 16:9 | 7:4 | 6:4 | 3:1 | 3:0 |
| B, stars | 712 | `+1.6` (13) | 8/10 | `67 / 76` | `+2.1` | 27:26 | 16:5 | 16:6 | 7:1 | 6:3 |

## Verdict
1. **The direction is the same for all three big hands:** all five carrying pairs go the same way for hand 1, 2 and 3 (15 of 15). Hand 1 is Currier A, where the pairs did not arise, so this is an independent confirmation. The direction is therefore not the habit of one scribe.
2. **The strength of avoiding differs between hands:** matches under each other are `0.42` of the expected for hand 1, `0.66` for hand 2, `0.83` for hand 3; in the stars there is almost no avoiding (`67 / 76`), even though the pairs `d:q`, `o:q`, `q:ch` keep the direction.
3. **"A mark when needed" is only hand 1** (`z +6.2`; hands 2 and 3 `+1.0`, `+1.7`). Sections go with the hand, they have no pattern of their own.

## Forced condition onward
There are two things of different origin on the margin. The **order** (`y → d → q → bench`) is shared by all hands, so it belongs to the procedure or the aid. The **consistency** with which a line differs from the line above and the **tool** by which this is done (an extra mark for hand 1, a choice of word for hands 2 and 3) are a matter of the scribe. A machine for the margin should have a shared order and a free strength.

## Limits
Only ZL. The carrying pairs are chosen from the table of B (hands 2 and 3 are a part of it, hand 1 is not). The direction of hand 3 alone is weak (`16/200`); for sections under 300 lines the plant passes in only 2–3 of 10. Hands by the column `hand` of the table. Hands 4 and 5 have under 80 lines of body and I leave them out.
