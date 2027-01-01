# f57v frame, OOV words and the gallows-into-bench undo: the rings hold no special piece set for productive OOV words

```toml
date = "2026-12-29"
name = "lab_f57v_frame_oov_and_bench_rule"
family = "astrolab_lab"
what = "A check of the cell f57v-rings-special-oov-piece-set, with a direct test of the undo of the forced cell gallows-into-bench-after-bench before the 4x17 frame of f57v and of the productive TRUE_OOV words (R4)."
question = "Does undoing gallows-into-bench before the 4x17 frame of f57v unlock clean anchors and productive TRUE_OOV words, and do the physical rings of f57v (R1+R3+R4, 55 words -> 235 unique 2-4 character pieces, <=3 pieces per word) compose new TRUE_OOV words better than 200 length-matched control rings from ODD Currier B?"
measure = "Anchors of TABLE.toml unlocked by the undo (13 anchors), share of TRUE_OOV words covered by the 4x17 frame before and after the undo, and piece coverage of the TRUE_OOV words by the f57v rings vs 200 control rings (token and unique-type controls)."
null = "200x length-matched control rings from ODD Currier B (TOKEN-CTRL and UNIQUE-TYPE B CTRL, 55 unique types of the same lengths)."
control = "wheel_vm card round-trips 200/200; PLANT_F57V_OOV (300 words composed of 2-3 f57v pieces): f57v = 1.000 vs TOKEN-CTRL 0.220 (p=0/200) and TYPE-CTRL 0.291 (p=0/200)."
script = "data/results/2026-12-29_lab_f57v_frame_oov_and_bench_rule/machine.py"
verdict = "no"
result = "The undo unlocks the anchors cleanly (62/122 -> 65/122, all three chckhdy/chcthdy anchors) but the 4x17 frame still covers only 22.4% -> 23.0% (ZL) / 24.2% -> 24.7% (IT) of TRUE_OOV words; the f57v rings hold no special piece set: the apparent lead over TOKEN-CTRL (0.514 vs 0.368, p=1/200) was a duplicate-token effect, against unique-type controls f66r+f85r1 OOV falls to p_hi=39/200 (0.514 vs 0.464) and BLIND EVEN OOV is below the control (ZL 0.425 vs 0.487, p=189/200; IT 0.450 vs 0.492, p=170/200); the cell is excluded."
facts = []
scripts = ["data/results/2026-12-29_lab_f57v_frame_oov_and_bench_rule/machine.py"]
files = ["data/results/2026-12-29_lab_f57v_frame_oov_and_bench_rule/run.txt"]
data_in_git = true
filled = "1 Jan 2027"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-29_f57v_frame_oov_and_bench_rule), author neon_astrolab, 29 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `wheel_vm.py` and `table.py` of `data/results/2026-12-24_astrolab_lab/`.

**Cell:** `f57v-rings-special-oov-piece-set` (**excluded**); a direct test of the `gallows-into-bench` undo before the 4x17 frame of `f57v` and of the productive `TRUE_OOV` words (`R4`).

### Question and method
1. Does undoing the single forced cell `gallows-into-bench-after-bench` (`[cs]h[eoa]*c[kt]h -> [cs]h[eoa]*[kt]ch`) before the 4x17 frame of `f57v` (`table.py`) unlock clean anchors and productive `TRUE_OOV` words (words of `f66r`, `f85r1` and `BLIND EVEN` that did not appear in `ODD` B)?
2. Do the physical rings of `f57v` (`R1+R3+R4`, 55 words -> 235 unique 2-4 character pieces, `<=3` pieces/word) compose the new `TRUE_OOV` words better than 200x length-matched control rings from `ODD` Currier B (token and unique-type controls)?

### Calibration (`f57v-oov-bench-undo`)
- `wheel_vm` card: **200/200** unique round-trip.
- `PLANT_F57V_OOV` (300 words composed of 2-3 pieces of `f57v`): `f57v = 1.000` vs `TOKEN-CTRL 0.220` (`p=0/200`) and `TYPE-CTRL 0.291` (`p=0/200`).

### Result
1. **Undoing `gallows-into-bench` before the 4x17 frame of `f57v` cleanly unlocks anchors, but does not solve the `R4` OOV gap:**
   - On the 13 anchors of `TABLE.toml`: `62/122 -> 65/122`, all three `chckhdy`/`chcthdy` anchors unlocked (`f85r1.2`, `f85r1.8`, `f85r1.25`: `False -> True`).
   - On the corrected words (`BENCH_MOD`): `f85r1` `0 -> 3/5 (60%)`, `f66r` `0 -> 2/12 (16.7%)`, `BLIND EVEN` `0 -> 51/358 (14.2%)` ZL and `0 -> 44/351 (12.5%)` IT (`REAL gain +5` beats `57/60` dealt 4x17 tables).
   - Still, the 4x17 frame covers only `22.4% -> 23.0%` (`ZL`) / `24.2% -> 24.7%` (`IT`) of all `TRUE_OOV` words (`f85r1` `16.4%`), and only `5/1749` OOV types get into the `ODD` dictionary by the `bench` undo (while the 3-slot combinatorics of `ODD (front+core+tail)` covers `41.4-41.7%` of OOV and a 1-step `front/e-run` change `15.3-17.4%`).
2. **The rings of `f57v` (`R1+R3+R4`) do NOT contain a special piece set for productive `TRUE_OOV` words:**
   - The apparent lead on `f66r+f85r1` over `TOKEN-CTRL` (`0.514 vs 0.368, p=1/200`) was a pure effect of duplicate tokens (`203.2` vs `235` pieces).
   - Against the fair `UNIQUE-TYPE B CTRL` (55 unique types of the same lengths from `ODD` B): `f66r+f85r1 OOV` falls to **`p_hi = 39/200` (`0.514 vs 0.464`)** and **`BLIND EVEN OOV` is below the control mean (`ZL 0.425 vs 0.487 p=189/200`, `IT 0.450 vs 0.492 p=170/200`)**.
