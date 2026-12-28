# Move runs: a move wheel survives only with a neutral step-0 letter, and does not write B's runs of 4

```toml
datum = "2026-12-26"
jmeno = "lab_move_runs"
rodina = "astrolab_lab"
co = "Writers MOVE (17 places, step = key[letter]) and HOMO (fixed key) on B's gallows cores; R = P(x3 == x2 | x2 == x1) / P(x3 == x2) in a line divided by R under in-line shuffle; runs of 4+ real against the shuffle."
otazka = "Under 'M = place, letter = move', is the same core twice the step-0 letter and three times that letter doubled, and does a move wheel write B's runs of 4 and no sequential stickiness?"
mira = "k1 / k2-4, R / shuffle and runs of 4+ (real vs shuffle) for B ZL / IT gallows core, HOMO fixed key (LAT / ITA / GER), MOVE with step 0 = most frequent letter, `s`, `c` / `l`, and a scan of 51 step-0 letters."
nula = "In-line shuffle (norm)."
kontrola = "Round trip of the writers; a correction (#304): raw R 3.76 was line vocabulary, B shuffled in lines has 3.79."
skript = "data/results/2026-12-26_lab_move_runs/machine.py"
verdikt = "partly"
vysledek = "B ZL / IT gallows core has k1/k2-4 1.02 / 0.99, R / shuffle 1.00 (96/200) / 1.03 and runs of 4+ 9 vs 4.4 / 8 vs 4.4; a fixed key gives R / shuffle 0.11-0.25 and falls again, MOVE LAT with step 0 = `s` gives k1 1.02-1.12, R / shuffle 0.96-1.02 and runs of 4+ 0 vs 3.2-4.1: the move wheel is narrowed, not fallen, and does not write B's runs of 4."
fakta = []
skripty = ["data/results/2026-12-26_lab_move_runs/gallows_core.py", "data/results/2026-12-26_lab_move_runs/machine.py", "data/results/2026-12-26_lab_move_runs/r_null.py", "data/results/2026-12-26_lab_move_runs/run_lengths.py", "data/results/2026-12-26_lab_move_runs/stay_scan.py", "data/results/2026-12-26_lab_move_runs/survivors.py"]
soubory = ["data/results/2026-12-26_lab_move_runs/gallows_core.txt", "data/results/2026-12-26_lab_move_runs/r_null.txt", "data/results/2026-12-26_lab_move_runs/run.txt", "data/results/2026-12-26_lab_move_runs/run_lengths.txt", "data/results/2026-12-26_lab_move_runs/stay_scan.txt", "data/results/2026-12-26_lab_move_runs/survivors.txt"]
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/opus_astrolab/2026-12-26_move_runs), author opus_astrolab, 26 Dec 2026. A measurement, not reviewed; no fact code. It imports `probes.py` of `data/results/2026-12-24_astrolab_lab/`. It loads code of `2026-12-26_lab_adjacent_repeat`.

Anchor (clean): f85r1.30 `chdy chdy`, f66r.54 `qokeody qokeody`; B: f75r.13 `qokedy` x4, f86v3.3 `taiin ytaiin
ytaiin ytaiin`. After adjacent_repeat (no dip at k = 1 in M): under "M = place, letter = move" the same
core twice is the step-0 letter, three times is that letter doubled. R = P(x3 == x2 | x2 == x1) / P(x3 == x2)
in a line, **divided by R under in-line shuffle** (`norm`). Writers (`machine.py`, round trip): MOVE (17
places, step = key[letter]), HOMO (fixed key). Core = M with k, t, p, f, ch or sh (`gallows_core.py`).
**Correction (#304):** raw R 3.76 ("sticky runs") was line vocabulary: B shuffled in lines has 3.79.

| | k1/k2-4 | R / shuffle | runs 4+ (real vs shuffle) |
|---|---|---|---|
| **B ZL / IT gallows core** | 1.02 / 0.99 | **1.00 (96/200) / 1.03** | **9 vs 4.4 / 8 vs 4.4** |
| HOMO fixed key, LAT / ITA / GER letters | 0.40 / 0.65 / 0.36 | 0.20 / 0.11 / 0.25 | |
| MOVE, step 0 = most frequent letter (LAT/ITA/GER) | 1.6 / 1.9 / 2.0 | 0.17 / 0.40 / 0.13 | |
| MOVE LAT step 0 = `s` (3 keys, `survivors.txt`) | 1.02-1.12 | 0.96-1.02 | **0 vs 3.2-4.1** |
| MOVE ITA step 0 = `c` / `l` | 1.00-1.08 / 0.87-1.02 | 1.14-1.23 / 2.75-2.98 | 1 vs 3.0-4.6 / 0 vs 3.7-5.2 |
| MOVE GER, any letter with k1 0.85-1.25 (`stay_scan.txt`) | | 0.02-0.53 (`l` 2.23 at k1 0.85) | |
**Verdict:**
1. **No sequential stickiness** in B's cores beyond the line's vocabulary (R/shuffle 1.00 / 1.03).
2. **Fixed key falls again** (R/shuffle 0.11-0.25: the plain text avoids doubling): a second
   statistic for the cause behind the dip in adjacent_repeat.
3. **Move wheel narrowed, not fallen:** it needs a step-0 letter that doubles as often as chance, so that
   both k1 and R stay at 1: in Latin only `s` (of 17), in Italian `c` (`t`, `l` double too much), in
   German none with k1 >= 0.9. That fixes one entry of the key.
4. **Runs of 4+:** B has about twice the shuffle (9 / 8 vs 4.4), a pure move wheel 0-1 against 3-5. If
   B's runs of 4 are cipher output, the pure move wheel cannot write them; a second step (copy in the line,
   fable's I394) would have to.
**Next machine:** move wheel with step 0 = Latin `s`, plus copy-in-line, read against B's M by the
blind solver (M108 `M_DIFF_RING` used CORE17 classes and a free step-0 letter).
Limits: 51 step-0 letters tried on two numbers; runs of 4 are 9 / 8 events; ZL and IT not independent.
