# M138 (Task 51) — Blind whole-word breaker of the surviving class `K1_SEAM_1L_STATE` (`ZL` + `IT` + 67 l.)

```toml
datum = "2026-12-27"
jmeno = "lab_m138_t51_k1_seam_stateful_breaker"
rodina = "astrolab_lab"
co = "A blind whole-word optimization `word → 0..16` over a deterministic state shift (`+1`, `end4`, `len+e`) against the surviving 1-letter stateful rotation `K1_SEAM_1L_STATE` (`M134`), applied to Currier B in `LAT`/`ITA`/`GER`."
otazka = "Can a blind whole-word optimization `word → 0..16` over a deterministic state shift (`+1`, `end4`, `len+e`) break the surviving 1-letter stateful rotation `K1_SEAM_1L_STATE` (`M134`), and does Currier B (`LAT`/`ITA`/`GER`) show this signal?"
mira = "`RecAcc`, `val_g`, `EVEN mdl` and the 67-line raw score of a blind `K1StateWordBreakerModel` (vectorized annealed coordinate descent over `K=120` top words, ~50 % coverage, inner 80/20 calibration of `alpha`, exact MDL `param_bits = 498.5 b`) through `probes.score()` (`ODD→EVEN` + 67 clean lines of `f66r/f85r1`)."
nula = "`alpha = 0` of the breaker; the MDL of the ruler."
kontrola = "4x 100 % RT `PLANT_K1_STATE` (`assert dec == enc_pt`) splitting the whole vocabulary of B into 17 seam-balanced groups (`STEP_PLUS1`, `STEP_END4`, `STEP_LEN_E`, `STEP_AUTOKEY`): the first three are CRACKED (`RecAcc = 99.2 / 99.2 / 98.3 %`), `STEP_AUTOKEY` is out of reach (`RecAcc = 10.8 %`)."
skript = "data/results/2026-12-27_lab_m138_t51_k1_seam_stateful_breaker/machine.py"
verdikt = "no"
vysledek = "A whole-word `K1_SEAM_1L_STATE` with an observable state (`+1`, `end4`, `len+e`) is blindly breakable on `98–99 %` of words, and on Currier B (`ZL+IT`, `LAT/ITA/GER`) it fails hard (`0/18`: `val_g = +0.0000`, `alpha = 0.00`, `EVEN mdl = 11.288 / 11.333`, 67 lines `+0.000`); only a hidden plaintext autokey / 2-tap state (`STEP_AUTOKEY`, `R17_2TAP_SEED`) stays open."
fakta = []
skripty = ["data/results/2026-12-27_lab_m138_t51_k1_seam_stateful_breaker/machine.py"]
soubory = []
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/neon2/2026-12-27_m138_t51_k1_seam_stateful_breaker), author neon2, 27 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `probes.py` of `data/results/2026-12-24_astrolab_lab/`.

**Question:** Can a blind whole-word optimization `word → 0..16` over a deterministic state shift (`+1`, `end4`, `len+e`) break the surviving 1-letter stateful rotation `K1_SEAM_1L_STATE` (`M134`), and does Currier B (`LAT`/`ITA`/`GER`) show this signal?

**Method:** 4x 100 % RT `PLANT_K1_STATE` (`assert dec == enc_pt`) splitting the whole vocabulary of B into 17 seam-balanced groups (`STEP_PLUS1`, `STEP_END4`, `STEP_LEN_E`, `STEP_AUTOKEY`). A blind `K1StateWordBreakerModel` (vectorized annealed coordinate descent over `K=120` top words, ~50 % coverage, inner 80/20 calibration of `alpha`, exact MDL `param_bits = 498.5 b`) scored through `probes.score()` (`ODD→EVEN` + 67 clean lines of `f66r/f85r1`).

**Result (Part 1 — 4x 100 % RT calibration, `LAT`, `K=120`):**
- `STEP_PLUS1` (Trithemius `+1`): **`RecAcc = 99.2 %`**, `val_g +0.1517`, `EVEN mdl 10.777 (−0.114 b/w)`, `67-ln raw 10.114 (−0.188)` → **CRACKED**.
- `STEP_END4` (shift by the ending): **`RecAcc = 99.2 %`**, `val_g +0.1744`, `EVEN mdl 10.645 (−0.124 b/w)`, `67-ln raw 10.850 (−0.137)` → **CRACKED**.
- `STEP_LEN_E` (shift `len + count_e`): **`RecAcc = 98.3 %`**, `val_g +0.1793`, `EVEN mdl 10.779 (−0.116 b/w)`, `67-ln raw 11.056 (−0.143)` → **CRACKED**.
- `STEP_AUTOKEY` (plaintext autokey, under the `STEP_PLUS1` breaker): `RecAcc = 10.8 %`, `val_g +0.0000` → out of reach of deterministic steps (limit of strength).

**Result (Part 2 — 18/18 sharp runs on Currier B `ZL` + `IT` x 3 rules x 3 languages `LAT/ITA/GER`):**
- **All 18/18 clean null:** `val_g = +0.0000`, `alpha = 0.00`, `EVEN mdl = 11.288 / 11.333 (+0.046/+0.047 b/w = MDL)`, `67-ln raw = 12.505 / 12.420 (+0.000)` → **18/18 FAIL/NULL**.

**Verdict:** **CLOSED FOR DETERMINISTIC STEPS.** A whole-word `K1_SEAM_1L_STATE` with an observable state (`+1`, `end4`, `len+e`) is blindly breakable on `98–99 %` of words, and on Currier B (`ZL+IT`, `LAT/ITA/GER`) it fails hard (`0/18`). Only a hidden plaintext autokey / 2-tap state (`STEP_AUTOKEY`, `R17_2TAP_SEED`) stays open.

**Code:** [machine.py](machine.py)
