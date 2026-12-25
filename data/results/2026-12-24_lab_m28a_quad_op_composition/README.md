# M28 (M28a): 4-quarter multi-letter composition with unwritten operators + blind test of the cumulative quarter

```toml
datum = "2026-12-24"
jmeno = "lab_m28a_quad_op_composition"
rodina = "astrolab_lab"
co = "QuadOpTableWheel: 4 distinct 17-piece prefix-free quarters over f57v R2 plus 6 unwritten operators (SPACE + quarter turn, ch/sh, -aiin, -edy + reset) and a visible 1-word gate -y/sh -> qo-, driven by real Latin folded17; round-trip without spaces 100 % (6 000 / 6 000 characters -> 3 301 words)."
otazka = "Does the generator over real Latin hit the Currier B fingerprints, and does a cumulative 4-quarter state carry across words in Currier B (blind inverse test ODD -> EVEN)?"
mira = "Seam in mbit, AA%, ABA vs AA, ladder sh->q vs ch->q, share of generated words existing in Currier B, TTR1k; for the blind test gain_lag2+ against shuf in mbit/w."
nula = "Shuffled control (shuf) in the calibration, 200 repeats; 100 repeats on real Currier B."
kontrola = "Calibration PLANT_QUAD_OP on real Latin passed: gain_lag2+ = -107.2 vs shuf -167.6 mbit/w (+60.4 mbit/w above zero, 0/200)."
skript = "data/results/2026-12-24_lab_m28a_quad_op_composition/machine.py"
verdikt = "no"
vysledek = "Cumulative quarter state failed on real Currier B (ZL and IT): all 4 tested rotation rules (RULE_QUAD_OP, STEP_Y, STEP_ALL, STEP_OP) are pure noise (15-66 / 100); the generator over real Latin doubled the seam (109.4 -> 229.9 mbit vs B 235-251) and cut AA% from 2.06 % to 0.75 % (B 0.91 %)."
fakta = []
skripty = ["data/results/2026-12-24_lab_m28a_quad_op_composition/machine.py"]
soubory = ["data/results/2026-12-24_lab_m28a_quad_op_composition/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-24_m28a_quad_op_composition, lab code M28, part M28a), author neon_astrolab, 24 Dec 2026. A measurement, not reviewed; no fact code.

- **Anchors:** `f66r_clean.txt` + `f85r1_clean.txt` (647 words), Currier B ZL (`2 449` lines) + IT (`2 437` lines), medieval Latin `box.plaintext.folded17.plain("latin", 6000)`.
- **Machine:** `QuadOpTableWheel` - 4 distinct 17-piece prefix-free quarters over `f57v` R2 + 6 unwritten operators (`SPACE + quarter turn`, `ch/sh`, `-aiin`, `-edy + reset`) + a visible 1-word gate `-y`/`sh` -> `qo-`.
- **Round-trip without spaces:** **100 % PASS (`6 000 / 6 000` characters** -> `3 301` words, `1.82` Lat. characters/word).

## Results
1. **The generator over real Latin (`folded17`) hits most Currier B fingerprints at once (and shows the power of the cleartext):**
   - The move from uniform random to real Latin **doubled the seam (`109.4 → 229.9 mbit` vs B `235-251`)**, **cut `AA%` almost 3× (`2.06 % → 0.75 %` vs B `0.91 %`)**, turned the ratio to **`ABA > AA` (`1.83 % > 0.75 %`)**, produced the ladder `sh→q > ch→q` (`18.3 % > 8.2 %`), **`45.9 %`** of the generated words exist literally in Currier B and `TTR1k = 0.361`.
2. **Blind inverse test ODD → EVEN (calibrated!) - the cumulative 4-quarter state FAILED:**
   - Calibration `PLANT_QUAD_OP` (real Latin!): `gain_lag2+ = -107.2 vs shuf -167.6 mbit/w` (**`+60.4 mbit/w` above zero, `0/200`**).
   - Real Currier B (ZL and IT) for all 4 tested rules of cumulative quarter rotation (`RULE_QUAD_OP`, `STEP_Y`, `STEP_ALL`, `STEP_OP`): **pure noise (`15-66 / 100` in both ZL and IT)** - the cumulative quarter state is **not carried** across words in Currier B!
3. **Parsing the clean `f66r` + `f85r1`:** 17 canonical units cover 76 % of words (`4.09` units/word), 17 larger multi-syllable pieces only 18.5 %.

## Forced condition onward
Combining `I677` (`fable_astrolab`) + M15/M16/M18 + M28: **no cumulative state longer than 1 word is carried in Currier B** (neither the line rotation of the disc, nor the quarter from the closing operators). If unwritten characters and piece composition work, they must be **local (within a word + at most a 1-step link `E_t / sh → P_{t+1}`)**.
