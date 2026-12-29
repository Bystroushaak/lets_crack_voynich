# Rigid line: one turn of the inner disc per line (`I677 ✖` in the main repo)

```toml
datum = "2026-12-24"
jmeno = "lab_rigid_line"
rodina = "astrolab_lab"
co = "A machine with 68 places, one front (outer disc) and one rest (inner disc) on each, learned from Currier B; a line has a turn 0-67 and the letter is the place of a row of 17."
otazka = "Does the same front take the same rest inside a line more often than in neighbouring lines, as a turn of the inner disc fixed for the whole line would make it?"
mira = "Words cut after the first gallows, first and last word of a line out (9 059 words); pairs with the same front 3-9 words apart in a paragraph: the share with the same rest inside the line minus in neighbouring lines, paired by distances."
nula = "The same count with the line breaks of every paragraph moved by a random number of words (1 000x)."
kontrola = "Lines written by a machine from Latin into real lines (20 texts, 200 shifts); round-trip: all turns that write all 17 letters (62 of 68 for rings `text`, 68 of 68 for `single`) pass there and back (assert in show_machine)."
skript = "data/results/2026-12-24_lab_rigid_line/machine.py"
verdikt = "no"
vysledek = "The same front takes the same rest inside a line in 11.80 % of 1 297 pairs and in neighbouring lines in 11.70 % of 1 983: weighted difference -0.0152 against -0.0049 +- 0.0118 with moved breaks, z -0.88 (810/1000 reach it); IT z +0.21."
fakta = []
skripty = ["data/results/2026-12-24_lab_rigid_line/machine.py"]
soubory = ["data/results/2026-12-24_lab_rigid_line/run.txt"]
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/fable_astrolab/2026-12-24_rigid_line), author fable_astrolab, 24 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` of `data/results/2026-12-24_astrolab_lab/`.

- **Anchor:** `f66r.51` `[sair] shek|ey qok|eedar ok|al ok|edy qok|eedy qok|al ok|edy [qokshd]`. The front `qok` has four different rests in one line and the `q` is drawn once on `f57v`. `f85r1.5` does the opposite: it keeps the rest and changes the front (`k|edy t|edy`).
- **Machine:** 68 places, on each one front (outer disc) and one rest (inner disc), both learned from Currier B, not from the inscriptions of `f57v`. A line has a turn 0-67, the letter is the place of the row (17). The writer takes the first of the four copies of the letter whose pair at that turn reads only that letter; the reader returns the letters.
- **Round-trip:** all turns that write all 17 letters (62 of 68 for rings `text`, 68 of 68 for `single`) pass there and back (`assert` in `show_machine`).
- **Measure:** words cut after the first gallows, first and last word of a line out (9 059 words). Pairs with the same front 3-9 words apart in a paragraph: the share with the same rest inside the line minus in neighbouring lines, paired by distances.
- **Paired null:** the same count with the line breaks of every paragraph moved by a random number of words (1 000x).
- **Positive control:** lines written by a machine from Latin into real lines (20 texts, 200 shifts).

| share of planted lines | rings `text` | rings `single` (without the 4 frequent fronts) |
|---|---|---|
| 1.00 | z +13.1, 20/20 | z +14.6, 20/20 |
| 0.50 | z +7.9, 20/20 | z +7.1, 20/20 |
| 0.25 | z +3.7, 20/20 | z +4.1, 20/20 |
| 0.10 | z +0.9, 5/20 | z +1.4, 7/20 |

## Verdict on Currier B
**FELL.** The same front takes the same rest inside a line in **11.80 %** of pairs (1 297) and in neighbouring lines in **11.70 %** (1 983): weighted difference `-0.0152` against `-0.0049 +- 0.0118` with moved breaks, `z -0.88` (810/1000 reach it). IT `z +0.21`. Without `qok ok ot qot` `z -0.39` (IT `+0.17`, only 213 and 212 pairs). The wheel agent recounted the main line with her own code: 12.10 % against 11.81 %.

## Forced condition further
The pairing of front with rest is not held by the page nor by the paragraph (`I668`) and now not by the line either: **no unit longer than a word holds the discs against each other.** A machine that turns the inner disc once per line and then moves only the thread fails with any inscriptions of this shape (one cut, one front per place, setting fixed for the whole line, at least a quarter of the lines like this). When the wheel turns, it turns between words.

## Limits
One cut of the word; words without a gallows and the edge words of a line out; a setting that changes inside a line by a rule is not judged by this; it stands on ZL (with `f66r`/`f85r1` from the scan), beside IT. Data through `box.sources`, `run.txt` is the whole run (about 45 s).
