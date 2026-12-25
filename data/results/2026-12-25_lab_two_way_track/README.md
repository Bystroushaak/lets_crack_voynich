# One track walked two ways: forward along the line, back down the margin. The mirror holds, the ring does not

```toml
datum = "2026-12-25"
jmeno = "lab_two_way_track"
rodina = "astrolab_lab"
co = "A RingWalk machine on one ring of the nine frequent starts, forward for the first signs of the words of a line and backward for the first signs of the lines, write(read(x)) == x on 2390 / 2323 runs along lines and 437 / 430 down (ZL / IT)."
otazka = "Does a hand that walks one ring of starts forward from word to word and goes one step back for every new line write both the order of starts along a line and the order of line starts down the margin?"
mira = "Correlation of the two 'forward minus backward' tables over all 36 pairs of signs, and the sum of the ring learned on inner words only, turned round, judged on the line starts, as z against the nulls inside and rank and as the number of the 40,320 rings at least as good."
nula = "Relabelings of the signs of the margin table (20,000), nulls inside (dealt inside the paragraph) and rank (dealt among lines with the same place in their paragraphs), and all 40,320 directed rounds through nine signs."
kontrola = "Plants mirror at strength 0.25 / 0.10 are seen in 14/20 and 13/20 texts (ZL, IT; mean z +6.7 / +2.6 and +6.7 / +3.0), but a plant of a foreign ring (a direction with no mirror) is above +2.5 in 5/20 texts, so the nulls inside and rank alone do not suffice and the judgment is made against rings and relabelings."
skript = "data/results/2026-12-25_lab_two_way_track/machine.py"
verdikt = "partly"
vysledek = "Mirror holds without a ring search (r −0.42 as low in 96/20000 relabelings in ZL, r −0.47 in 41/20000 in IT, carried by three pairs around q), but the ring over all nine signs does not: the turned ring is among the best 0.8 % of rings in ZL (326 of 40,320) and 11 % in IT (4517)."
fakta = ["I682"]
skripty = ["data/results/2026-12-25_lab_two_way_track/machine.py"]
soubory = ["data/results/2026-12-25_lab_two_way_track/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/fable_astrolab/2026-12-25_two_way_track), author fable_astrolab, 25 Dec 2026. A measurement, not reviewed; no fact code.

- **Anchor:** the line starts of B have a direction down the page (`line_start_ring_from_text`): under `d` and `o` comes `q`, under `q` a bench. Along a line the order of the same signs goes the other way round: a word on `sh` stands before a word on `q`, a word on `q` before a word on `o` or `d`.
- **Forced question:** a hand that walks one ring of starts from word to word forward and goes one step back for every new line writes both.
- **Machine:** `RingWalk` on one ring of nine frequent starts, forward for the first signs of the words of a line, backward for the first signs of the lines; `write(read(x)) == x` on `2390 / 2323` runs along lines and `437 / 430` down (ZL / IT).
- **So that the eyes do not choose:** the track is learned **only from the inner words of lines** (first and last left out), turned round and judged on the line starts. Nulls `inside` and `rank` as last time. **A null with the same freedom, exact:** how many of all 40,320 rings have a sum on the line starts at least as high; and with no ring: the correlation of the two "forward minus backward" tables over all 36 pairs of signs against 20,000 relabelings of the signs of the vertical table.
- **Plants:** starts dealt in the paragraph and with a strength written by a backward walk on the track of the words (`mirror`), or by a walk on a foreign ring (a direction with no mirror).

## Result (ZL / IT)
| what | ZL | IT |
|---|---|---|
| **the two tables against each other, 36 pairs** | **`r −0.42`, as low in `96/20000`** | **`r −0.47`, `41/20000`** |
| turned track of words on the line starts, `z inside` / `rank` | `+3.4 / +3.3` (0/300) | `+2.0 / +1.6` (6, 17) |
| rings at least as good (of 40,320) | `326` (0.8 %) | `4517` (11 %) |
| words from half of the folios → starts of the other half | `1303` and `193` | `2532` and `387` |
| plant `mirror` 0.25 / 0.10 (20 texts), mean z | `+6.7` / `+2.6` (14/20 above `+2.5`) | `+6.7` / `+3.0` (13/20) |
| plant foreign ring 0.25 / 0.10 | `+0.2` (5/20 above `+2.5`) / `+0.1` (1/20) | `+0.5` (5/20) / `+0.5` (3/20) |

Strongest pairs along the line and the same down (ZL): `q>sh` line `−9.5`, margin `+2.6`; `q>o` `+4.9` / `−2.4`; `d>q` `−4.7` / `+3.2`. Learned tracks: ZL `d y ch l s t o sh q`, IT `d sh q s y t o ch l`.

## Verdict
1. **HOLDS (ZL + IT): the vertical direction of line starts is a mirror of the direction along the line.** With no ring search `r −0.42 / −0.47`, a random relabeling gives this in `0.5 %` and `0.2 %` of cases. It is carried by three pairs around `q`: along the line `sh → q → o, d`, down the margin `o, d → q → sh`.
2. **DOES NOT HOLD as a ring over all nine signs:** the track learned from words is rearranged between readings and in IT the turned track is only in the top 11 % of rings (ZL 0.8 %). What is stable is the stretch around `q`, not the whole wheel.
3. **Trap:** nulls `inside` and `rank` are not enough. A direction of line starts unrelated to the words hits the turned track by chance (plant of a foreign ring: 5/20 above `+2.5`). One must judge against rings or relabelings.

## Forced condition onward
The piece of track `sh → q → o / d` is **the same** along the line and along the margin, only in the opposite direction. A machine that draws the line start separately from how words go along the line does not write this; the machine must have one order and two directions of walking (along the line onward, to a new line back). On `f57v` `q` stands only in `qokar`; before it `daram`, `dal`, `okeey`, `opaiin`, after it `okal okal d o` and only then `shkeal`, `sher`. The surroundings of `qokar` therefore contain both directions and do not decide; ring 1 as a whole does not carry the order (`line_start_ring_walk`).

## Limits
Only first signs (of words and of lines), only B. The mirror is carried by three pairs; the other 33 are weak. ZL and IT are not independent. The strength corresponds to about a tenth of the lines.
