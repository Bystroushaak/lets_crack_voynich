# What steps down the margin: an extra mark, or the word under it? Neither alone; the direction belongs only to what is visible

```toml
datum = "2026-12-25"
jmeno = "lab_mark_or_word"
rodina = "astrolab_lab"
co = "Two machines, MarkSteps (the mark goes by the mark of the line above, the base is free) and WordSteps (the first sign of the base steps, the mark is added by the rule E14), writing a line start as mark + base and reading it by the same cut (mark + base == word on 2248/2248 starts with a mark)."
otazka = "Which layer of the first sign of a line steps down the page: the mark (d, y, s, o... or none) or the first sign of the base of the word?"
mira = "Distance of the table 'who is under whom' from the table read the same way up and down, as z against the nulls, for the visible sign, the mark, the base and the kind (both together), plus the direction of the visible sign against texts with marks dealt among lines with the same base and with bases dealt among lines with the same mark."
nula = "Starts dealt with the order of the line kept both from the top and from the bottom of the paragraph (300 deals)."
kontrola = "Plants of strength 0.15 in 12 texts: each machine planted in a text without order is seen in its own layer at z +7 to +12 (MarkSteps in the marks +12.4 in 12/12, WordSteps in the bases +10.7 in 12/12)."
skript = "data/results/2026-12-25_lab_mark_or_word/machine.py"
verdikt = "partly"
vysledek = "Neither machine holds (marks alone z +0.5 in B and A, bases alone +1.4 / +1.1), and the direction is only in the visible first sign (B z +4.4, A +5.3) and disappears when either layer is dealt separately (B +4.0 and +5.0, A +3.6 and +5.1)."
fakta = ["I682"]
skripty = ["data/results/2026-12-25_lab_mark_or_word/machine.py"]
soubory = ["data/results/2026-12-25_lab_mark_or_word/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/fable_astrolab/2026-12-25_mark_or_word), author fable_astrolab, 25 Dec 2026. A measurement, not reviewed; no fact code.

- **Anchor:** the first sign of a line has a direction down the page (`E20`, M79, `line_start_ring_from_text`). `E14`: an extra sign before the first word of a line chooses the word it sticks to. The visible first sign is therefore two layers: **a mark** (`d`, `y`, `s`, `o`..., or none) and **the first sign of the base of the word**. The decisions of `E14` for every line start are in the table of the main repo `starts.tsv` (ZL only).
- **Forced question:** which layer steps? `MarkSteps`: the mark goes by the mark of the line above, the base is free. `WordSteps`: the first sign of the base steps, the mark is added by the rule `E14`.
- **Machines both ways:** a line start is written as mark + base and read by the same cut; `mark + base == word` on `2248/2248` starts with a mark.
- **Count:** how far the table "who is under whom" is from the table read the same way up and down, for the visible sign, the mark, the base and the kind (both together). The nulls keep the order of the line **both from the top and from the bottom** of the paragraph. Two distinguishing tests: the direction of the visible sign against texts where marks are dealt among lines with the same base, and where bases are dealt among lines with the same mark.
- **Plants** (strength 0.15, 12 texts): each machine planted in a text without order.

## Result (ZL; z and reach of 300; for plants the mean z and the number of texts under 2 %)
| text | visible | mark | base | kind | visible, marks dealt in the base | visible, bases dealt in the mark |
|---|---|---|---|---|---|---|
| **B, manuscript** (1828 lines) | **`+4.4`** (0) | `+0.5` (88) | `+1.4` (24) | `+1.4` (32) | **`+4.0`** (0) | **`+5.0`** (0) |
| B, `MarkSteps` | `+4.3` (12/12) | `+12.4` (12/12) | `0.0` | `+0.9` | `+4.7` (11/12) | `−0.1` (0/12) |
| B, `WordSteps` | `+0.7` (2/12) | `+0.8` | `+10.7` (12/12) | `+3.0` (8/12) | `−0.2` | `+0.6` |
| **A, manuscript** (1095 lines) | **`+5.3`** (0) | `+0.5` (86) | `+1.1` (43) | `+3.3` (0) | **`+3.6`** (1) | **`+5.1`** (0) |
| A, `MarkSteps` / `WordSteps` | `+1.9` / `+0.3` | `+7.0` / `+1.4` | `+0.1` / `+8.7` | `+0.1` / `+4.2` | `+2.0` / `−0.8` | `−0.1` / `+0.3` |

Pairs that carry the direction, separately for a sign as a mark and as the start of a word (over : under). B: `d` over `q` mark `38:27`, word `39:17`; `y` over `d` `36:24`, `26:20`; `o` over `q` `13:2`, `29:24`. A: `d` over `q` `21:16`, `12:3`; `y` over `d` `28:20`, `9:4`; `o` over `q` `15:8`, `48:26`.

## Verdict
1. **FELL: `MarkSteps` and `WordSteps`.** Marks alone have no direction down (`z +0.5` in B and A), bases of words neither (`+1.4`, `+1.1`); each machine planted at 15 % of lines lights up in its layer with `z +7` to `+12`.
2. **HOLDS (B and A): only the visible first sign has a direction.** It disappears when either layer is dealt separately (`+4.0` and `+5.0` in B, `+3.6` and `+5.1` in A). `d` stands over `q` more often both as a mark and as the start of a word alone.
3. It agrees with the note in `E14` ("the vertical avoiding concerns what is visible at the start of a line") and extends it from avoiding to direction.

## Forced condition onward
The rule for the start of a line **looks at the sign, not at what the sign is**. A machine that composes the start of a line from two independent steps (first the word, then the mark, or the other way round) does not write the direction. The step down the margin is decided over the finished first sign: the eye sees the sign of the line above and the hand begins differently, preferring `y`, then `d`, then `q`, then a bench. With M79 (the start of a line sets nothing inside the line) and `mirror_columns_and_a` (only the margin) this gives the margin as **a column of its own**, not a setting of the line.

## Limits
Only ZL (the table of `E14` has no other reading). I take the decisions of `E14` as they are, including the marks `q`, `t`, `ch`, `sh`. The kind has a sparse table. Strength of plants 0.15; a weaker step of a layer under about 5 % of lines is not excluded.
