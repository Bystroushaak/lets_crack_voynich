# M105: does the hand carry the length of a run of `e` or a gallows over a line break? The finding of M101 (and M84) is largely carried by the null

```toml
datum = "2026-12-25"
jmeno = "lab_m105_e_over_line_break"
rodina = "astrolab_lab"
co = "Machine HeldRun: the first word of a line either takes over the length of a run of `e` from the last word above it, or has its own; write(read(x)) == x on all words of ZL and IT."
otazka = "Does the hand carry the length of a run of `e` or a gallows over a line break, or is the finding of M101 (and M84) made by the null?"
mira = "Pairs across a line break: both words with `e` and another skeleton, the same length against dealing among words of the same skeleton on the leaf; pairs of M101 by kind (`ee -> ee`); words without `e`; agreement of `ee` and `k/t` across the break against a null of whole lines and a null that keeps the places."
nula = "Null of whole lines (shuffling lines of a paragraph, lets the last line of the paragraph with its own ends into the middle) against a null that keeps the places (deals only the first words of the lower lines among the breaks of the same paragraph, so both sides have exactly their own words)."
kontrola = "write(read(x)) == x on all words of ZL and IT; the length test sees a 30 % copy only in 7 and 6 of 12, the test of `ee` agreement a 20 % copy in 12 and 10 of 12, 10 % in 5 and 1 of 12; no plant for `k/t`."
skript = "data/results/2026-12-25_lab_m105_e_over_line_break/machine.py"
verdikt = "no"
vysledek = "Both words with `e`, another skeleton: the same length in 94 of 162 against 91.9 dealt (ZL; IT 92 of 162 against 88.6); the excess of M101 is made by words without `e` (622 against 578.8 in ZL, z +4.7); `ee` agreement falls from 1/400 to 22/400 and `k/t` across the break (M84) from 3/400 to 37/400 under the null that keeps the places."
fakta = []
skripty = ["data/results/2026-12-25_lab_m105_e_over_line_break/by_kind.py", "data/results/2026-12-25_lab_m105_e_over_line_break/machine.py", "data/results/2026-12-25_lab_m105_e_over_line_break/null_check.py"]
soubory = ["data/results/2026-12-25_lab_m105_e_over_line_break/null_check.txt", "data/results/2026-12-25_lab_m105_e_over_line_break/run_it.txt", "data/results/2026-12-25_lab_m105_e_over_line_break/run_zl.txt"]
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/opus_astrolab/2026-12-25_m105_e_over_line_break), author opus_astrolab, 25 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` of `data/results/2026-12-24_astrolab_lab/`.

- **Anchor (clean reading):** `f85r1.33 -> .34` `olkeedy -> ysheedy`, `f66r.72 -> .73` `chey -> ysheeod`. The words stand at opposite ends of the page, so by eye it could not be copied: either the memory of the hand, or an error of the measure.
- **Machine `HeldRun`:** the first word of a line either takes over the length of a run of `e` from the last word above it, or has its own. `write(read(x)) == x` on all words of ZL and IT.

| question | ZL | IT |
|---|---|---|
| both words have `e`, another skeleton: the same length / dealt among words of the same skeleton on the leaf | `94` of 162 / `91.9` (96/300) | `92` of 162 / `88.6` (59/300) |
| pairs of M101 by kind: `ee -> ee` / null of whole lines | `19 / 17.0` | `17 / 15.9` |
| **neither word has `e`** / null of whole lines | **`622 / 578.8`** (`z +4.7`) | **`596 / 554.8`** (`z +4.3`) |
| `ee` agreement (M101): null of whole lines -> null that keeps the places | `1/400` -> **`22/400`** | `1/400` -> **`24/400`** |
| `k/t` across the break (M84), information: the same | `3/400` -> **`37/400`** | `26/400` -> **`87/400`** |

**Why:** shuffling whole lines in a paragraph lets the last line of the paragraph, which has its own ends, into the middle. The null "places" deals only the first words of the lower lines among the breaks of the same paragraph, so both sides have exactly their own words.

## Verdict
1. The carrying of the length of `e` across a line break **has no support**. The excess of M101 is made by words without `e`.
2. `k/t` across the break (M84) falls below the threshold. The remainder may be real, but it is not a live imprint.
3. **Condition:** whoever shuffles lines in a paragraph must keep the last line in place.

## Limits
It is not a refutation. The length test sees a 30 % copy only in 7 and 6 of 12, the test of `ee` agreement sees a 20 % copy in 12 and 10 of 12, 10 % in 5 and 1 of 12. I did not build a plant for `k/t`. I did not recount the wave of neighbouring lines (`I394`, M84 `r_mean`) with this null.
Running: `machine.py zl|it`, `null_check.py`, breakdown by kind of word `by_kind.py`.
