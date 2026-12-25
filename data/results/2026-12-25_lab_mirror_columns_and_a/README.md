# The mirror from `two_way_track` on a sample where it did not arise (Currier A), and one word deeper: it holds only in B and only on the margin

```toml
datum = "2026-12-25"
jmeno = "lab_mirror_columns_and_a"
rodina = "astrolab_lab"
co = "A RingWalk machine on one ring, forward along the line and backward down the margin, write(read(x)) == x on all runs (B 2324 / 2252 and 437 / 430, A 1276 / 1240 and 249 / 250), used to count the mirror per column of words (first, second, third, last) and in Currier A."
otazka = "Does the mirror of two_way_track hold also in Currier A, where it did not arise, and, if a whole line hangs on its start, does the direction down show also at the second and third word?"
mira = "For a column (first, second, third, last word) the table of first signs under each other, how far it is from a table read the same way up and down (z against nulls inside and rank), and the mirror = correlation with the table along the line (inner words) over all pairs of frequent signs against 10,000 relabelings."
nula = "Nulls inside and rank for the direction; 10,000 relabelings of the signs for the mirror."
kontrola = "Plant 'the margin read from below is a line' (a start drawn as a sign that stands before the sign above along the line): at strength 0.5 median 1.3 % / 0.1 % in B (under 1 % in 5 and 6 of 10 texts) and 1.4 % / 1.3 % in A (3 and 5 of 10), at 0.25 12 % / 3 % in B and 8 % / 9 % in A; the ring walk of two_way_track spreads the direction over the pieces of the ring and this measure does not see it."
skript = "data/results/2026-12-25_lab_mirror_columns_and_a/machine.py"
verdikt = "partly"
vysledek = "In B the mirror holds (r −0.43 / −0.49 on the first word, as low in 40 / 13 of 10,000 relabelings) but against a null that keeps the order from the bottom of the paragraph only z −2.0 / −2.5; in A it did not show (2628 / 1478 of 10,000, a plant of half strength passes in only 3 and 5 of 10 texts), and the second and third word have no direction down."
fakta = ["I682"]
skripty = ["data/results/2026-12-25_lab_mirror_columns_and_a/machine.py"]
soubory = ["data/results/2026-12-25_lab_mirror_columns_and_a/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/fable_astrolab/2026-12-25_mirror_columns_and_a), author fable_astrolab, 25 Dec 2026. A measurement, not reviewed; no fact code.

- **Question:** in B the direction of line starts down the margin is the reversed direction of the first signs along the line (`two_way_track`). M79 found a direction of line starts also in Currier A. A hand that walks one track both ways should (1) give the mirror also in A, where I did not look for it, and (2) if the whole line hangs on its start, show a direction down also for the second and third word.
- **Machine:** `RingWalk` on one ring, forward along the line and backward down the margin; `write(read(x)) == x` on all runs (B `2324 / 2252` and `437 / 430`, A `1276 / 1240` and `249 / 250`).
- **Counts with no ring search:** for a column (first, second, third, last word) the table of first signs under each other; `one way` = how far it is from a table read the same way up and down (nulls `inside`, `rank`); `mirror` = the correlation with the table along the line (inner words) over all pairs of frequent signs against 10,000 relabelings.
- **Plant for this measure:** the start of a line is drawn with a strength `s` as a sign that stands **before** the sign above along the line ("the margin read from below is a line"). The walk on a ring from `two_way_track` spreads the direction over the pieces of the ring and this measure does not see it (at strength 0.5 the median is 4 % and 15 %).

## Result (ZL / IT)
| language, column | one way, z `inside` | z `rank` | mirror r | as low in 10,000 |
|---|---|---|---|---|
| **B, first word** | `+6.4 / +7.5` | `+4.7 / +4.4` | **`−0.43 / −0.49`** | **`40 / 13`** |
| B, second word | `+2.1 / +1.4` (6, 14 of 150) | `+1.8 / +0.9` | `−0.10 / −0.12` | `2903 / 2628` |
| B, third word | `+0.8 / +0.9` | `+0.6 / +0.6` | `−0.16 / −0.06` | `1864 / 3744` |
| **B, last word** | **`+3.8 / +5.3`** (0/150) | `+3.2 / +3.9` | `+0.02 / 0.00` | `5599 / 5063` |
| **A, first word** | `+8.0 / +8.6` | `+5.9 / +6.8` | `−0.13 / −0.20` | **`2628 / 1478`** |
| A, second / third word | `+1.1 / +0.6`, `+1.3 / +1.8` | – | `−0.02`, `−0.14` | – |
| A, last word | `−0.8 / −0.5` | `−1.0 / −1.0` | – | – |

Words of B against line starts of A: `r −0.33 / −0.31` (610, 629 of 10,000); words of A against starts of B: `−0.22 / −0.32` (1317, 466). Plant "the margin read from below": B strength 0.5 median `1.3 % / 0.1 %` (under 1 % in 5 and 6 of 10 texts), 0.25 `12 % / 3 %`, 0.1 `31 %`; A strength 0.5 `1.4 % / 1.3 %` (3 and 5 of 10), 0.25 `8 % / 9 %`.

## Verdict
1. **In B the mirror holds (0.4 % and 0.13 % of relabelings), in Currier A it did not show (26 % and 15 %).** The direction of line starts in A is nevertheless strong (`z +8`). A mirror of the strength it has in B would pass in A in only about half of the cases (plant 0.5: 3 and 5 of 10), so A **neither confirms nor refutes** the mirror; it only says that in A it is weaker than half.
2. **The direction down lives on the margin, not in the line.** The second and third word have no direction down and no mirror. So the line does not hang wholly on its start: only the start makes the step back.
3. **CORRECTION (25 Dec): the direction down at the last word of a line in B is the end of a paragraph, not a step.** Against a null that keeps the order of the line from the bottom of the paragraph, `z +0.1 / +0.5` remains (the last lines end with other words: an `a`-word under a `ch`-word 34:13). My null `rank` kept the drift only from the top. The start of a line against a null with the order both from the top and from the bottom holds (`z +5.7 / +5.5` in B, `+6.6 / +6.7` in A); the mirror in B against it is only `z −2.0 / −2.5` (3 and 2 of 200), in A null.

## Forced condition onward
"One track, two directions" holds so far only for B and only for three pairs around `q` (`sh → q → o, d`). Until A or other pairs carry it, it is a property of `q` on the margin of B, not of the whole wheel. In A too, along the line `sh` stands before `q` (`−6.1`), but down `q` over `sh` hardly at all (`+0.5`): there it goes `q → ch`.

## Limits
The measure of the mirror is weak (a plant of half strength passes in half of the texts). Only first signs. ZL and IT are not independent. The null `rank` keeps the order from the top; where it matters, the order from the bottom has to be kept as well (point 3).
