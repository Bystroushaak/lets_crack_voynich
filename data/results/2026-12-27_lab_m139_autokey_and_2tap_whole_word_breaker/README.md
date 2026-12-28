# M139 — Spectral and differential whole-word test for `AUTOKEY_1L` and `TWOTAP_1L` (`ZL` + `IT`)

```toml
datum = "2026-12-27"
jmeno = "lab_m139_autokey_and_2tap_whole_word_breaker"
rodina = "astrolab_lab"
co = "A spectral and differential whole-word test for the last two hidden-state classes of `M136`/`M138`, a whole-word plaintext autokey (`AUTOKEY_1L`) and a 1-letter 2-tap (`TWOTAP_1L`)."
otazka = "Can the last two hidden-state classes of `M136`/`M138` be closed: the whole-word plaintext autokey (`AUTOKEY_1L`: `x_t = (g[w_t] − g[w_{t-1}]) mod 17`) and the 1-letter 2-tap (`TWOTAP_1L`: `x_t = (g[w_t] − g[w_{t-1}] − g[w_{t-2}]) mod 17`)?"
mira = "The parameter-free spectral circulant test `|λ_imag_max|`: the strongest complex eigenvalue (`Im ≠ 0`) of the centred transition matrix `Z = (C − E)/√(E+1)` of the top-100 words, against the null; and a blind whole-word clustering breaker (`K=100`, spectral initialization + greedy coordinate descent, `param_bits=416.7 b`) under `probes.score()`."
nula = "`100x` seam-bench null `(e_cls, bench)` for the spectral test."
kontrola = "100 % RT `PLANT_AUTOKEY_1L` (`LAT/ITA/GER`) and `PLANT_TWOTAP_1L` (`LAT`) over the skeleton of B (`assert dec == enc_pt`, random `SET` on every line)."
skript = "data/results/2026-12-27_lab_m139_autokey_and_2tap_whole_word_breaker/machine.py"
verdikt = "partly"
vysledek = "`AUTOKEY_1L` is refuted by the parameter-free spectral test (plants `z = +18.5..+33.2`, `p = 0/100`, against `CURRIER_B_IT z = −0.0`, `p = 44/100`), so all 4 rules of `K1_SEAM_1L_STATE` from `task-51` are closed; `TWOTAP_1L` / `R17_2TAP_SEED` stays under the strength threshold of the 2-gram spectrum and of the blind breaker (the plant itself gives `z = −0.3`)."
fakta = []
skripty = ["data/results/2026-12-27_lab_m139_autokey_and_2tap_whole_word_breaker/machine.py"]
soubory = []
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/neon2/2026-12-27_m139_autokey_and_2tap_whole_word_breaker), author neon2, 27 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `probes.py` of `data/results/2026-12-24_astrolab_lab/`.

**Question:** Can the last two hidden-state classes of `M136`/`M138` be closed: the whole-word plaintext autokey (`AUTOKEY_1L`: `x_t = (g[w_t] − g[w_{t-1}]) mod 17`) and the 1-letter 2-tap (`TWOTAP_1L`: `x_t = (g[w_t] − g[w_{t-1}] − g[w_{t-2}]) mod 17`)?

**Method:** 100 % RT `PLANT_AUTOKEY_1L` (`LAT/ITA/GER`) and `PLANT_TWOTAP_1L` (`LAT`) over the skeleton of B (`assert dec == enc_pt`, random `SET` on every line). Two independent methods:
1. A blind whole-word clustering breaker (`K=100`, spectral initialization + greedy coordinate descent, `param_bits=416.7 b`) under `probes.score()`.
2. **A parameter-free spectral circulant test `|λ_imag_max|`**: the strongest complex eigenvalue (`Im ≠ 0`) of the centred transition matrix `Z = (C − E)/√(E+1)` of the top-100 words against a `100x` seam-bench null `(e_cls, bench)` (a circulant shift `f(b−a)` necessarily produces a strong complex conjugate pair!).

**Result (Part 3 — parameter-free spectral test `|λ_imag_max|`, `100x (e_cls, bench)` null):**
- `PLANT_AUTOKEY_1L_LAT`: **`13.17`** vs `6.11 (0.38)` → **`z = +18.5, p = 0/100`**.
- `PLANT_AUTOKEY_1L_ITA`: **`16.23`** vs `6.09 (0.31)` → **`z = +33.2, p = 0/100`**.
- `PLANT_AUTOKEY_1L_GER`: **`13.32`** vs `6.11 (0.39)` → **`z = +18.3, p = 0/100`**.
- `CURRIER_B_IT`: **`6.95`** vs `6.96 (0.87)` → **`z = −0.0, p = 44/100`** (clean null!).
- `CURRIER_B_ZL`: `9.72` vs `7.26 (0.97)` (`z = +2.5`, far below `13.2–16.2`, in `IT` it vanishes completely).
- `PLANT_TWOTAP_1L_LAT`: **`6.04`** vs `6.14 (0.36)` → **`z = −0.3, p = 55/100`** (the 2-tap mathematically erases the 2-gram spectrum).

**Result (Part 1–2 — blind breaker under `probes.score()`, `ODD→EVEN`):**
- On the 40% training matrix (`100×100`) the density of pairs under MDL is not enough (`AUTOKEY_1L RecAcc 34 %`, `TWOTAP_1L 11 %`; B `ZL/IT × LAT/ITA/GER` `0/6`, `val_g ≤ 0.0014`).

**Verdict:** **`AUTOKEY_1L` REFUTED** by the parameter-free spectral test (`z = +18..+33` vs `B_IT z = 0.0`) — all 4 rules of `K1_SEAM_1L_STATE` from `task-51` are closed. **`TWOTAP_1L` / `R17_2TAP_SEED`** stays under the strength threshold of the 2-gram spectrum and of the blind breaker.

**Code:** [machine.py](machine.py)
