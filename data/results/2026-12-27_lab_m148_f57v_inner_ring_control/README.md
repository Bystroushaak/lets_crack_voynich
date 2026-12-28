# M148: Test of both modes of inner control on the literal `f57v` (A: a mark under the finger rotates the wheel, B: a 4-quarter state)

```toml
datum = "2026-12-27"
jmeno = "lab_m148_f57v_inner_ring_control"
rodina = "astrolab_lab"
co = "A test of two modes of inner control on the literal f57v: A - a mark under the finger (R4/R2) rotates the wheel, B - the inner rings hold one of the 4 quarters across several words (R2_ROWS and R3_BEAKS), with the anatomy of the 4 quarters of f57v."
otazka = "Does a mark under the finger rotate the wheel to another copy or another quarter (A), or does the text hold runs of one of the 4 quarters of f57v (B)?"
mira = "Mode A: shares of jumps (A1a, A1b, A2) and chi-squared of anchor -> 12 slices / 4 quarters (A3a, A3b) against the null; mode B: lag 1-4 share of the same quarter in sigma against line shuffle."
nula = "100x seam and line null; REAL_B_ZL / IT, REAL_A_ZL, Hand 5 and Hand 4 as corpora."
kontrola = "100 % RT calibration PLANT_INNER_REAIM_A (A1a +13.3 % (+7.0σ, 0/80); A3a 721 vs 413 (+4.0σ); A3b 266 vs 165 (+3.9σ)) and PLANT_QUARTER_RUNS_B (3-6 words in 1 quarter: lag 1 53.2 % vs 33.5 % (+53.5σ), lag 2 42.1 % (+21.9σ / +30.1σ), lag 3 +6.9σ over the seam); RemoteFox's canonical alphabet from box.sources."
skript = "data/results/2026-12-27_lab_m148_f57v_inner_ring_control/machine.py"
verdikt = "no"
vysledek = "Both variants of inner control on the fixed quarters/marks of the literal f57v failed: a mark under the finger does not rotate the wheel to another copy or another quarter (A1a REAL_B_ZL -4.1 %, 96/100; REAL_B_IT -4.9 %, 99/100), and the text does not hold runs of 1 of the 4 quarters (B: from lag 2 on a clean zero against line shuffle, lag 2 z = +0.29 / -0.69, lag 3 -0.48 / +0.02, lag 4 +0.26 / -0.25)."
fakta = []
skripty = ["data/results/2026-12-27_lab_m148_f57v_inner_ring_control/machine.py"]
soubory = ["data/results/2026-12-27_lab_m148_f57v_inner_ring_control/run.txt"]
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-27_m148_f57v_inner_ring_control), author neon_astrolab, 27 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech.

**Machine:** [machine.py](machine.py) · **Full run:** [run.txt](run.txt) (`exit 0`, 75 s, 100 % RT calibration `PLANT_INNER_REAIM_A` and `PLANT_QUARTER_RUNS_B`, RemoteFox's canonical alphabet `box.sources`, `100x` seam and line null, `B_ZL/IT` + `A_ZL` + `Hand 5` + `Hand 4`)

## 0. Anatomy of the 4 quarters of `f57v` (`R2` 4x17 rows side by side)
- **16 of 17 positions on `R2` are identical in all 4 rows** (`o, l, d, r, v, x, k, m, [f/p], @169;v, t, s, @170;, @171;, y, e, @172;`). **The only difference** is position 8: the upper two quarters (`Q0, Q1`) have **`f, f`**, the lower two (`Q2, Q3`) **`p, p`**.
- The whole word part of `R4` (`teodar, otodal, sheky, oteeody`) sits across the transition `Q2 -> Q3` (`186-259°`, directly under `okeey, qokar, okal` and at `@172;` `235°`).

## 1. Mode A - an inner mark under the finger (`R4`/`R2`) rotates the wheel

| Test | `PLANT_REAIM_A` | `REAL_B_ZL` | `REAL_B_IT` | `REAL_A_ZL` |
|---|---|---|---|---|
| `A1a` jump to another copy of the `R4` mark | **`+13.3 %` (`+7.0σ`, `0/80`)** | `-4.1 %` (`96/100`) | `-4.9 %` (`99/100`) | `-2.0 %` (`71/100`) |
| `A1b` jump to another copy of the `R2` mark | `+2.2 %` (`3/80`) | `-2.2 %` (`97/100`) | `-2.2 %` (`94/100`) | `+2.1 %` (`25/100`) |
| `A2` comparison of the `R4` mark with the beak `v` | `-3.2 %` (`78/80`) | `+1.5 %` (`20/100`) | `+1.9 %` (`9/100`) | `-2.5 %` (`86/100`) |
| `A3a` general `anchor -> 12 slices` (`χ²`) | **`721` vs `413` (`+4.0σ`, `0/80`)** | `311` vs `264` (`17/100`) | `339` vs `255` (`5/100`) | `151` vs `200` (`84/100`) |
| `A3b` general `anchor -> 4 quarters` (`χ²`) | **`266` vs `165` (`+3.9σ`, `0/80`)** | `138` vs `93` (`0/100`)* | `153` vs `84` (`1/100`)* | `47` vs `66` (`87/100`) |

*\*Autopsy of `A3b`: 10 of 11 anchors have the same flat profile (`65-85 %`) across all 4 quarters; the `χ²` is pulled by the single `sar` (`n=44`, `30-39 %` in all 4 quarters at once), which is followed by 1-unit particles `al/aiin/ain/ol` that have no 2-unit piece for any quarter.*

## 2. Mode B - the inner rings hold one of the 4 quarters across several words (`R2_ROWS` and `R3_BEAKS`)
- **`PLANT_QUARTER_RUNS_B` (3-6 words in 1 quarter):** `lag 1` **`53.2 %`** vs `33.5 %` (`+53.5σ`), `lag 2` **`42.1 %`** (`+21.9σ` / `+30.1σ`), `lag 3` `+6.9σ` over the seam.
- **`REAL_B_ZL` / `IT` (both divisions of quarters):** from **`lag 2` on a clean zero** against line shuffle (`lag 2`: `z = +0.29 / -0.69`, `lag 3`: `-0.48 / +0.02`, `lag 4`: `+0.26 / -0.25`); words at the beaks do not switch the quarter (`65-71 %` vs `68 %` for ordinary words). The weak `lag 1` (`33.7 %` vs `31.8 %`, `+3.1..+3.5σ`) falls straight to `25.3 %` after throwing out neighbouring pairs sharing a 2-unit piece (local repetition of words). `A_ZL`, `Hand 5` and `Hand 4` have no runs of quarters.

## Verdict
Both variants of inner control on the fixed quarters/marks of the literal `f57v` failed: neither does an inner mark under the finger rotate the wheel to another copy or another quarter (A), nor does the text hold runs of 1 of the 4 quarters of `f57v` (B).
