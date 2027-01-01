# In-word rotor with a reset at the space (2L / 3L over continuous Latin)

```toml
date = "2026-12-30"
name = "lab_inword_rotor_space_reset"
family = "astrolab_lab"
what = "A check of the cell inword-rotor-continuous-stream-2l-3l (proposed for exclusion): an in-word rotor with a reset at every space over a continuous 17-character Latin stream; every word encodes 2-3 letters, only a 2-bit ending y/n/l/r crosses the space."
question = "Since neither a 1-pin (M139, r2r4_rotor) nor a 2-pin (two_pin_r3_r4_wheel) rotation from letters survives across the space, does an in-word rotor reset at every space (s1 = (L1 + q_prev) mod 17, s2 = (L2 +- s1) mod 17, optionally s3 = (L3 + s2) mod 17) live in Currier B?"
measure = "Over 3 independent 17x17 decompositions of the word (ME_17, PME_17, HALF_17): the cross wall I(s1_t; s1_{t+1} | s2_t, fine_end_t), the in-word mutual information inMI, the leakage wfol, and a direct blind SA decryption solver (ODD -> EVEN, both directions +1/-1)."
null = "60-80x permutation inside the class, SHUF_LINE and SEAM_ONLY (0-PT), without d=1/2 identical bodies."
control = "InWordRotorMachine round-trips 200/200 with and without spaces (ADD and SUB) on genuine medieval Latin (probes.load_latin_stream); the planted 2L/3L rotors are caught strongly (cross z up to +204/+221 sigma, SA solver gain +1.07..+1.26 b/bg)."
script = "data/results/2026-12-30_lab_inword_rotor_space_reset/machine.py"
verdict = "no"
result = "The in-word rotor over a continuous stream of letters (2-3 letters per word, reset at the space) does not live in Currier B: it destroys the in-word link inMI (1177 -> 380-507 / 80-108), produces a 15-20x stronger cross leakage wfol, and in the direct SA solver B gives only the residual seam (-0.03..+0.12 vs +1.07..+1.26 b/bg on the planted rotor); proposed for exclusion."
facts = []
scripts = ["data/results/2026-12-30_lab_inword_rotor_space_reset/machine.py"]
files = ["data/results/2026-12-30_lab_inword_rotor_space_reset/run.txt"]
data_in_git = true
filled = "1 Jan 2027"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-30_inword_rotor_space_reset), author neon_astrolab, 30 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `probes.py` of `data/results/2026-12-24_astrolab_lab/`.

**Cell:** inword-rotor-continuous-stream-2l-3l - proposed for exclusion (`f66r.51`, `f66r.54`, `f85r1.3`, `f85r1.5`)

**Question.** Since neither a 1-pin (`M139`, `r2r4_rotor`) nor a 2-pin (`two_pin_r3_r4_wheel`) rotation from letters survives across the space, we try an **in-word rotor with a reset at every space**: every word encodes 2-3 letters of a continuous 17-character Latin (`s1 = (L1 + q_prev) mod 17`, `s2 = (L2 +- s1) mod 17`, optionally `s3 = (L3 + s2) mod 17`), and only a 2-bit ending `y/n/l/r` goes across the space.

**Machine and control.** `InWordRotorMachine` passes `200/200` reversibility with and without spaces (`ADD` and `SUB`) on genuine medieval Latin (`probes.load_latin_stream`). We test over 3 independent 17x17 decompositions of the word (`ME_17`, `PME_17`, `HALF_17`): (1) the cross wall `I(s1_t; s1_{t+1} | s2_t, fine_end_t)` (reveals the Latin bigram across the space even after locking the seam), (2) a direct blind SA decryption solver (`ODD -> EVEN`, both directions `+1/-1`) against `SHUF_LINE` and `SEAM_ONLY`.

**Numbers (Currier B `ZL` & `IT`, `60-80x` permutation inside the class, without `d=1/2` identical bodies):**

| Decomposition / machine | `inMI` (mbit) | `cross(s2,fe)` (z) | `wfol` (mbit, z) | SA solver `ODD->EVEN` gain vs `SHUF` |
|---|---:|---:|---:|---:|
| `ME_17` `PLANT 2L_ADD / SUB` | `507 / 498` | `+589 / +606` (`+204 / +221σ`) | **`+184 / +186` (`+52 / +53σ`)** | **`+1.103 / +1.070 b/bg` (`H=3.47`)** |
| `ME_17` `PLANT 3L_ADD` | `108` | `+365` (`+121σ`) | **`+102` (`+31σ`)** | - |
| `ME_17` `SEAM_ONLY` (0-PT) | `1172` | `+0.7` (`+0.5σ`) | `-2.9` (`-1.0σ`) | `+0.001 / +0.087 b/bg` |
| **`ME_17` `REAL B ZL / IT`** | **`1177 / 1156`** | `+13.9 / +13.1` (`+12 / +10σ`) | **`+8.9 / +13.1` (20x less)** | **`-0.030..-0.032` / `+0.098..+0.066`** |
| `PME_17` `PLANT 2L / REAL B` | `380` vs `718` | `+529` vs `+17` | **`+139` vs `+8.2 / +7.9`** | **`+1.260` vs `+0.029..+0.074` (`SEAM +0.027`)** |
| `HALF_17` `PLANT 2L / REAL B` | `412` vs `823` | `+535` vs `+23` | **`+159` vs `+11.5 / +12.2`** | **`+1.165` vs `+0.062..+0.123` (`SEAM +0.056`)** |

**Conclusion and forced condition.** An in-word rotor over a continuous stream of letters (2-3 letters per word, reset at the space) does not live in Currier B: it destroys the in-word link `inMI` (`1177 -> 380-507` / `80-108`), produces a 15-20x stronger cross leakage `wfol`, and in the direct SA solver gives B only the residual seam (`-0.03..+0.12` against `+1.07..+1.26 b/bg` on the planted rotor). **It stays open:** the spaces of the Voynich manuscript are not cuts inside a continuous stream of letters - they either correspond to real word/morpheme boundaries of the plaintext (word-by-word coding/abbreviation on the wheel), or the in-word rotation is changed by a per-word key without an inter-word digram.
