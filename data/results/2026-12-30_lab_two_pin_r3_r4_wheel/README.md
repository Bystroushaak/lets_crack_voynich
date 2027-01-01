# Two pins on R3+R4 (TWOTAP) and substitution for ^ on the wheel f57v

```toml
date = "2026-12-30"
name = "lab_two_pin_r3_r4_wheel"
family = "astrolab_lab"
what = "A check of two cells proposed for exclusion: f57v-beak-template-r4-sub (the literal f57v, where ^ (v) and pairs of marks are templates into which the inner ring R4 substitutes a character) and two-pin-r3-r4-memory-wheel (the memory rotor TWOTAP: two movable pins on R3 and R4 holding the past and pre-past hand position over the 17 places of R2, on genuine 17-character Latin in the seam envelope of B)."
question = "Can the literal ^-template of f57v with R4 substitution write the clean words of f66r+f85r1, and does a 2-pin sum/difference rotor R3+R4 run across the space in Currier B?"
measure = "Part 1: coverage of 564 clean words by the ray table (68 places + R4) and by the whole generous envelope (15,365 types). Part 2: 3-word wall I(slot_{t-1}; slot_{t+1} | slot_t, fine_end_t) in W17, M17, PE17 and the bridge(w) statistic, against Currier B ZL & IT."
null = "80x permutation inside the class, without d=2 identical bodies; within-folio z for the real B."
control = "2-pin wheels CT_ADD, CT_SUB, PT_ADD round-trip 200/200 on genuine Latin; the planted machines are caught by the 3-word wall at +15..+44 sigma (0/80) although d=1 (M150 style) is blind to them (z=+0.3..+1.7)."
script = "data/results/2026-12-30_lab_two_pin_r3_r4_wheel/machine.py"
verdict = "no"
result = "Part 1: the ray table of 68 places + R4 gives 275 types (70.3% uniqueness) and covers only 15/564 (2.7%); even the whole generous envelope of 15,365 types covers only 176/564 (31.2%); Part 2: real Currier B is exactly null on the 3-word wall after fixing the folio (z = -0.6 ZL & IT), so neither a 1-pin nor a 2-pin sum/difference R3+R4 runs across the space; both cells are proposed for exclusion."
facts = []
scripts = ["data/results/2026-12-30_lab_two_pin_r3_r4_wheel/machine.py"]
files = ["data/results/2026-12-30_lab_two_pin_r3_r4_wheel/run.txt"]
data_in_git = true
filled = "1 Jan 2027"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-30_two_pin_r3_r4_wheel), author neon_astrolab, 30 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `probes.py` of `data/results/2026-12-24_astrolab_lab/`.

**Cell:** f57v-beak-template-r4-sub - proposed for exclusion (`f66r.54`, `f85r1.3`, `f85r1.5`); two-pin-r3-r4-memory-wheel - proposed for exclusion (`f66r.51`, `f66r.54`, `f85r1.3`, `f85r1.5`)

**Question.** Two hitherto untried physical ideas of the wheel `f57v` without a SAT solver: (1) the literal `f57v`, where `^` (`v`) and pairs of marks (`o d`, `l o`, `s y`...) are templates into which the inner ring `R4` (a 12-character alphabet identical to `R2`) substitutes a character; (2) the last surviving memory rotor `TWOTAP` - two movable pins on `R3` and `R4` holding the past and pre-past hand position over the 17 places of `R2` with genuine 17-character Latin (`probes.load_latin_stream`) in the seam envelope of B.

**Part 1 - the literal `^`-template on `f57v` (`f66r` + `f85r1`, 564 clean words):**
- The ray table of `68` places + `R4` gives `275` types (`70.3 %` uniqueness) and covers only **`15/564` (`2.7 %`)**.
- Even the whole generous envelope of `15,365` types (all `v->X`, 8 frames `o_d, l_o, s_y...` and all `R1_head + R4_sign + R3_tail`) covers only **`176/564` (`31.2 %`)**: `f66r.54` `1/8`, `f85r1.3` `1/11`, `f85r1.5` `2/10` (`-dy`/`-edy` is entirely missing on `R3`).

**Part 2 - the 2-pin wheel `R3 + R4` (`CT_ADD`, `CT_SUB`, `PT_ADD`, `200/200` RT on genuine Latin) vs Currier B (`ZL` & `IT`, `80x` permutation inside the class, without `d=2` identical bodies):**

| Corpus / machine | `W17` `d1\|fe` | `W17` 3-word `3w(sl,fe)` | `W17` `bridge(w)` | `M17` `3w(sl,fe)` | `PE17` `bridge(w)` |
|---|---|---|---|---|---|
| `PLANT_CT_ADD` (`L+p1+p2`) | `z=+0.3` (hidden!) | **`+92 mbit` (`z=+22.0`, 0/80)** | **`z=+13.5` (0/80)** | **`+201 mbit` (`z=+41.5`)** | **`z=+20.7` (0/80)** |
| `PLANT_CT_SUB` (`L+p1-p2`) | `z=+1.7` (hidden!) | **`+92 mbit` (`z=+20.3`, 0/80)** | **`z=+11.5` (0/80)** | **`+215 mbit` (`z=+44.5`)** | **`z=+20.4` (0/80)** |
| `PLANT_PT_ADD` (`L+L1+L2`) | `z=+6.0` | **`+72 mbit` (`z=+15.1`, 0/80)** | **`z=+10.6` (0/80)** | **`+127 mbit` (`z=+24.7`)** | **`z=+16.5` (0/60)** |
| `PLANT_SEAM_ONLY` (0 pins) | `z=+0.2` | `+8 mbit` (`z=+1.6`) | `z=+0.6` | `z=-1.1` | `z=-1.0` |
| **`REAL CURRIER B (ZL)`** | `z=+6.1` | **`+8 mbit` (`z=+1.4`, 8/80)** | `z=+2.2` | `within-fol z=-0.6` | **`z=+0.5` (18/60)** |
| **`REAL CURRIER B (IT)`** | `z=+8.8` | **`+2 mbit` (`z=+0.5`, 26/80)** | **`z=-1.2` (68/80)** | `within-fol z=-0.6` | **`z=-0.1` (30/60)** |

**Conclusion and forced condition.** While `d=1` (`M150` style) was blind to the 2-pin wheels `CT_ADD/CT_SUB` (`z=+0.3..+1.7`), the 3-word wall `I(slot_{t-1}; slot_{t+1} | slot_t, fine_end_t)` breaks **all three** (`+15..+44 σ`) across `W17`, `M17` and `PE17`. Real Currier B is exactly zero on the same wall after fixing the folio (`z = -0.6` ZL & IT). So neither a 1-pin nor a 2-pin sum/difference `R3+R4` runs across the space; if the wheel rotates from letters, the rotation must run **inside the word with a reset at the space** (at most 2 bits of the ending go across the space).
