# M137 (Task 50) — Two-step medieval "cipher before a fixed Zipf codec of B" + a breaker without stop words (`ZL` + `IT`)

```toml
datum = "2026-12-27"
jmeno = "lab_m137_t50_cipher_before_codec"
rodina = "astrolab_lab"
co = "A two-step model (a medieval pre-cipher followed by a fixed Zipf 2-letter codec of B) tested against the walls of B and the periodic leaks, and a blind breaker under `probes.score()` on full lines and after dropping stop words."
otazka = "(1) Does a 100 % RT two-step model medieval pre-cipher (`Alberti P=4/7`, progressive `Trithemius +1`, `plaintext autokey`) → fixed Zipf 2-letter codec of B pass the walls of B without lag/periodic leaks? (2) Does a blind breaker under `probes.score()` unmask a hidden period/lag in B on full lines or after dropping stop words (`END`, `PARA_END`, `<->`)?"
mira = "Walls of B (`E→P/P→E`, `Hapax`, `TTR1k`, `AdjR`, `SVD s1`, `K3/STEP4`), periodic leaks (`IC_max d=2..16`, `LagMI d=2..12`, `ColDepth`), and a blind `LagPeriodCodecBreakerModel` under `probes.score()` (`ODD→EVEN` + 67 clean lines of `f66r/f85r1`) in the modes `FULL` and `NO_STOPS`."
nula = "`alpha=0` of the breaker; `val_g` and `EVEN`/67-line differences against the ruler."
kontrola = "6x 100 % RT model over 15th-century Latin (`assert dec == enc_pt`), 289 disjoint Zipf-balanced packages of B with the seam condition `prev_E`; the plants are broken by the breaker (`STATIC −0.277/−0.253 b/w`, `ALB_P4_CONT −0.191/−0.213`, `ALB_P7_CONT −0.053/−0.082`, `AUTOKEY_PT −0.192/−0.138`)."
skript = "data/results/2026-12-27_lab_m137_t50_cipher_before_codec/machine.py"
verdikt = "no"
vysledek = "A simple medieval pre-cipher (`Alberti`, `Trithemius`, `Autokey`) before a fixed Zipf 2-letter codec leaves massive `K3`/`STEP4`/`IC_max`/`ColDepth` and a breakable lag link (`K3` `4.31×`..`16.32×`); Currier B is a clean null in 4/4 runs (`FULL` and `NO_STOPS`; `val_g 0.000–0.0028`, `alpha=0`, `EVEN +0.000`, 67 lines `+0.000`)."
fakta = []
skripty = ["data/results/2026-12-27_lab_m137_t50_cipher_before_codec/machine.py"]
soubory = []
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/neon2/2026-12-27_m137_t50_cipher_before_codec), author neon2, 27 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `probes.py` of `data/results/2026-12-24_astrolab_lab/`. It loads code of `2026-12-25_lab_m80_two_layer_clock_cipher`.

**Question:** (1) Does a 100 % RT two-step model *medieval pre-cipher (`Alberti P=4/7`, progressive `Trithemius +1`, `plaintext autokey`) → fixed Zipf 2-letter codec of B* pass the walls of B without lag/periodic leaks? (2) Does a blind breaker under `probes.score()` unmask a hidden period/lag in B on full lines or after dropping stop words (`END`, `PARA_END`, `<->`)?

**Method:** 6x 100 % RT model over 15th-century Latin (`assert dec == enc_pt`), 289 disjoint Zipf-balanced packages of B with the seam condition `prev_E`. Measurement of the walls of B (`E→P/P→E`, `Hapax`, `TTR1k`, `AdjR`, `SVD s1`, `K3/STEP4`), of periodic leaks (`IC_max d=2..16`, `LagMI d=2..12`, `ColDepth`) and a blind `LagPeriodCodecBreakerModel` under `probes.score()` (`ODD→EVEN` + 67 clean lines of `f66r/f85r1`) in the modes `FULL` and `NO_STOPS`.

**Result (Part 1 — walls of B and lag leaks):**
- `CURRIER_B (ZL / IT)`: `E→P/P→E 15.0×/14.5×`, `Hap 67.9/67.1%`, `TTR 0.494/0.502`, `s1 0.46/0.50`, `K3 1.38/1.41×`, `STEP4 0/15, 0/13`, `IC_max 1.21/1.13×`, `ColD 1.13/1.10`.
- `PRE_STATIC`: `K3 4.40×`, `STEP4 23/105`, `LagMI +35.0`.
- `PRE_ALB_P4_CONT`: `K3 5.58×`, `STEP4 12/52`, **`IC_max 1.94× (d=6)`**, `LagMI +29.9`.
- `PRE_ALB_P4_LRESET`: `K3 5.00×`, `STEP4 6/46`, **`ColD 2.42×`**.
- `PRE_ALB_P7_CONT`: **`K3 14.56×`**, **`IC_max 2.93× (d=7)`**.
- `PRE_PROG_K1_CONT`: **`K3 16.32×`**, **`IC_max 1.69× (d=8)`**, `TTR 0.617`.
- `PRE_AUTOKEY_PT`: **`K3 4.31×`**, **`STEP4 20/67`**, `LagMI +27.1`.
- All 6 in addition break the seam (`2.2–3.7×`), `Hapax` (`32–37%`) and `s1` (`0.20–0.29`).

**Result (Part 2 — calibrated blind breaker under `probes.score()`, `FULL` vs `NO_STOPS`):**
- **Plants broken:** `STATIC` (`−0.277/−0.253 b/w`), `ALB_P4_CONT` (`−0.191/−0.213`), `ALB_P7_CONT` (`−0.053/−0.082`), `AUTOKEY_PT` (`−0.192/−0.138`), `ALB_P4_CONT:NO_STOPS` (`−0.130/−0.144`). (`PROG_K1` has only `−0.015`, but it already failed on `K3 16.32×`.)
- **Currier B (`ZL` / `IT`, `FULL` and `NO_STOPS`):** **4/4 clean null** (`val_g 0.000–0.0028`, `alpha=0`, `EVEN +0.000`, `67 l. +0.000`).

**Verdict:** **REFUTED.** A simple medieval pre-cipher (`Alberti`, `Trithemius`, `Autokey`) before a fixed Zipf 2-letter codec leaves massive `K3`/`STEP4`/`IC_max`/`ColDepth` and a breakable lag link; Currier B is null in `FULL` and also after dropping the stop words `END`/`PARA_END`/`<->`.

**Code:** [machine.py](machine.py)
