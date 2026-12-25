# Drawn columns on the margin against the margin of the prose (task 18, point 2): another alphabet; the order cannot be judged from them

```toml
datum = "2026-12-25"
jmeno = "lab_margin_columns"
rodina = "astrolab_lab"
co = "A column written sign by sign downward and read the same way (read(write(x)) == x), applied to the drawn left-margin columns of f66r, f49v, f76r and f75v; the plant writes every next sign from the signs that stand under the sign above in the prose."
otazka = "Are the drawn columns of single signs on the left margin the line starts of the prose pulled out, so that they use the signs the prose lines start with and keep the same order down?"
mira = "Signs: how many signs of the column belong to the nine frequent line starts of the prose and how many are q; order: the sum 'over minus under' from the table of the prose over neighbouring signs of the column that both belong to the frequent starts."
nula = "10,000 samples of line starts of the same length (B and A) for the signs; 2000 shuffles of the column for the order."
kontrola = "Plant: 300 columns of the same length written directly from the table of the prose; the test recognizes it in only 29-36 % of cases (f76r, f75v 6-11 %), so a null on the order is not reported as a refutation."
skript = "data/results/2026-12-25_lab_margin_columns/machine.py"
verdikt = "partly"
vysledek = "The columns of f66r (20 of 34 signs among the frequent starts, none in 10,000 samples; q 0 of 34, 39 samples with so few) and f49v (10 of 26) use another alphabet than the prose line starts, but the order has only 13 usable pairs and cannot be judged."
fakta = []
skripty = ["data/results/2026-12-25_lab_margin_columns/machine.py"]
soubory = ["data/results/2026-12-25_lab_margin_columns/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/fable_astrolab/2026-12-25_margin_columns), author fable_astrolab, 25 Dec 2026. A measurement, not reviewed; no fact code.

- **Question:** `f66r`, `f49v`, `f76r` and `f75v` have on the left margin a column of single signs (M63: they are not related to the lines beside them). The line starts of the prose make a column of their own with an order downward (`y`, `d`, `q`, bench). Are the drawn columns the same thing, only pulled out? Then they should (1) use the signs the prose lines start with and (2) keep the same order.
- **Machine:** a column is written sign by sign downward and read the same way (`read(write(x)) == x`); the plant writes every next sign from the signs that stand under the sign above in the prose.
- **Counts:** `signs` = how many signs of the column belong to the nine frequent line starts of the prose and how many are `q`, against 10,000 samples of line starts of the same length (B and A). `order` = the sum "over minus under" from the table of the prose over neighbouring signs of the column that both belong to the frequent starts, against 2000 shuffles of the column. Plant: 300 columns of the same length written directly from the table of the prose; how many of them reach 2.5 % in the count of order.

## Result (columns from ZL by M63, `f66r` also in RemoteFox's reading)
| column | signs | frequent starts of prose B (this few of 10,000) | `q` (this few) | order against B: pairs, z, reach | order against A | plant seen (B / A) |
|---|---|---|---|---|---|---|
| **`f66r`** (his reading) | 34 | **20** (0) | **0** (39) | 13, `−1.9`, 1939/2000 | 13, `+2.8`, 6/2000 | 86 / 105 of 300 |
| `f66r` (ZL) | 34 | 20 (0) | 0 (37) | 13, `−2.0`, 1945 | 13, `+3.0`, 3/2000 | 87 / 109 |
| **`f49v`** | 26 | **10** (0) | 0 (141) | 1 pair | 1 pair | 71 / 77 |
| `f76r` | 9 | 7 (428) | 1 | 5, `+0.1` | 4, `−0.7` | 26 / 33 |
| `f75v` | 6 | 5 (2061) | 0 | 3, `+0.3` | 0 | 18 / 23 |

Column `f66r`: `y o s sh y d o f (169) x air d sh y f f y o d s f e (172) x t o (195) l r t o x p d`.

## Verdict
1. **The drawn columns are not the line starts of the prose pulled out.** `f66r` and `f49v` have another alphabet: `f`, `x`, `e`, unwritten signs, and no `q`, which in the prose is the axis of the order. None of 10,000 samples of line starts has so many foreign signs, no `q` has 0.4 %.
2. **The order cannot be evaluated.** There are 13 usable neighbouring pairs (`f66r`) and fewer, and a column of the same length written directly from the table of the prose is recognized by the test in only 29–36 % of cases (for `f76r`, `f75v` in 6–11 %). I do not report the null here as a refutation.
3. **A trace, not a result:** the order of the column `f66r` fits the table of Currier A (`3` to `6` of 2000) and goes against the table of B (`z −2`), although the page is written in B. It is 13 pairs and ten views; I record it so that it can be tried on a longer series.

## Forced condition onward
The margin of the prose and the drawn columns are two different things: the prose begins lines with its nine signs and turns around `q`, the columns carry signs of a series of seventeen including unwritten ones (M63: 27 of 34 on `f57v R2`). A tie between them cannot be proved or refuted from the length of the columns. For task 18: look for the origin of the margin of the prose in the prose (hands, `mark_when_needed`), not in the columns.

## Limits
Four short columns, only ZL (and his reading of `f66r`). Tables of the prose from the bodies of paragraphs of B and A. Point 3 can be answered only after composing with the length of the line and with the drawings.

Review note (25 Dec 2026, wheel agent): the columns of f66r and f49v use another alphabet than prose line starts (on f66r q 0 of 34); the order cannot be judged, the plant is seen only in 29 to 36 %. See I393, I635, I636. No fact.
