# M96: Audit of the seam residual after subtracting `M94` (`S_t = -log2 P_L7(w_t)` and `S_P(t)`) on the blind `EVEN` of Currier B (`ZL` + `IT`)

```toml
datum = "2026-12-25"
jmeno = "lab_m96_seam_residual_channel"
rodina = "astrolab_lab"
co = "Audit of the seam residual of the blind even leaves of Currier B after the causal subtraction of the 7-layer model `M94`, calibrated on three 100 % RT Latin plants."
otazka = "Is there a hidden second (language) channel in the counter-seam or highly surprising choices that remain after `M94` is subtracted?"
mira = "Condensed bigrams in `TOP-20% S_t` (`D1`, `D2`), cross-bifolio company `TOP-20% S_P`, violations of the seam `q-` after `-n/-m/<->` (`D4`), and the sequential structure of the surprise stream `Q(S_t)` (`D3_QMI`, `D3_LZMA`)."
nula = "`M94_NULL_0PT` (the 0-plaintext machine `M94MinimalQuantWheel`), 40-50 repeats."
kontrola = "3x 100.0 % RT Latin plants over the 0-PT `M94MinimalQuantWheel`: `PLANT_RARE_LAT15`, `PLANT_ANTI_SEAM15`, `PLANT_SEAM_VIOL`, each lights up at `0/50`."
skript = "data/results/2026-12-25_lab_m96_seam_residual_channel/machine.py"
verdikt = "no"
vysledek = "After subtracting `M94` the condensed bigrams in `TOP-20% S_t` (`-0.4/-0.2`, `50/50`), the explicit seam violations `q-` after `-n/-m/<->` (`-1.4/+0.2`) and the cross-bifolio company `TOP-20% S_P` (`-4.11/-2.35`) on Currier B are a clean zero, while all 3 plants light up at `z = +5.0..+11.1 (0/50)`; `Q(S_t)` has 3.2-3.7x stronger 1-step mutual information than `M94` (`+5.10 / +4.43 mbit, 0/40`) but no global `LZMA` compressibility."
fakta = []
skripty = ["data/results/2026-12-25_lab_m96_seam_residual_channel/machine.py"]
soubory = []
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/neon2/2026-12-25_m96_seam_residual_channel), author neon2, 25 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` of `data/results/2026-12-24_astrolab_lab/`. It loads code of `2026-12-24_lab_m59_unified_codex_pme_closure`, `2026-12-25_lab_m80_two_layer_clock_cipher`, `2026-12-25_lab_m94_blind_odd_even_entropy_budget`.

- **Anchor:** blind `ODD → EVEN` holdout of all 83 folios of Currier B (`ZL` + `IT`) after the causal subtraction of the 7-layer model `M94` (`PME + M92 P↔E|M + 1-step seam + margins/clock + online bifolio cache`).
- **Calibration gate (3x 100.0 % RT Latin plants over the 0-PT `M94MinimalQuantWheel`):**
  1. `PLANT_RARE_LAT15` (`3 502` tokens of Latin in 15 % of positions across rare real words of B): passes **`D1_St_XBif = +3.74 (0/50)`** and **`D2_St_BG = +4.8, z = +11.1 (0/50)`**.
  2. `PLANT_ANTI_SEAM15` (`3 459` tokens of Latin in counter-seam prefixes after `sh/ch/-y`): passes **`D2_Sp_BG = +18.6, z = +5.0 (0/50)`**.
  3. `PLANT_SEAM_VIOL` (`2 580` tokens of Latin in explicit violations of `q-` after `-n/-m/<->`): passes **`D4_BG = +35.6, z = +10.0 (0/50)`**.

## 1. Extracted residual channels (`TOP-20% S_t`, `TOP-20% S_P`, `q-` after `-n/-m/<->`)

| Corpus | `D1_St_XBif (p)` | `D2_St_BG z (p)` | `D1_Sp_XBif (p)` | `D2_Sp_BG z (p)` | `D4_Viol_BG z (p)` |
|---|---:|---:|---:|---:|---:|
| **`PLANT_RARE_LAT15`** | **`+3.74 (0/50)`** | **`+4.8 (+11.1, 0/50)`** | `+0.68 (11/50)` | `+4.8 (+1.9, 2/50)` | `+0.0 (+0.0, 31/50)` |
| **`PLANT_ANTI_SEAM15`** | `+1.40 (5/50)` | `-0.5 (-0.6, 50/50)` | `+1.53 (2/50)` | **`+18.6 (+5.0, 0/50)`** | `-2.1 (-1.6, 49/50)` |
| **`PLANT_SEAM_VIOL`** | `+0.25 (22/50)` | `-0.4 (-0.6, 50/50)` | `+0.36 (18/50)` | `+7.1 (+2.0, 3/50)` | **`+35.6 (+10.0, 0/50)`** |
| `M94_NULL_0PT` | `+0.64 (12/50)` | `+0.7 (+1.2, 14/50)` | `+1.53 (3/50)` | `+5.4 (+1.6, 5/50)` | `-0.5 (-0.5, 42/50)` |
| **`CURRIER_B_ZL`** | `+3.29 (0/50)*` | **`-0.1 (-0.4, 50/50)`** | **`-4.11 (50/50)`** | **`+0.6 (+0.1, 27/50)`** | **`-1.2 (-1.4, 50/50)`** |
| **`CURRIER_B_IT`** | `+1.17 (6/50)` | **`-0.0 (-0.2, 50/50)`** | **`-2.35 (50/50)`** | `+9.6 (+2.4, 1/50)` | **`+0.2 (+0.2, 29/50)`** |

*\*`D1_St_XBif` on `ZL` is driven by OOV words; restricted to `ODD`-known words it falls to a clean zero (`+0.53, 16/50` ZL; `-1.13, 47/50` IT).*

## 2. Sequential structure of the surprise stream `Q(S_t)` itself (`D3_QMI` & `LZMA`)

| Corpus | `D3_ALL_QMI (p)` | `D3_ALL_LZMA (p)` | `D3_BODY_KNOWN_QMI (p)` | `D3_BODY_KNOWN_LZMA (p)` |
|---|---:|---:|---:|---:|
| `M94_NULL_0PT` | `+0.67 mbit (1/40)` | `+7.3m (6/40)` | `+1.38 mbit (0/40)` | `+5.2m (17/40)` |
| **`CURRIER_B_ZL`** | **`+3.89 mbit (0/40)`** | `+6.8m (12/40)` | **`+5.10 mbit (0/40)`** | `+22.3m (3/40)` |
| **`CURRIER_B_IT`** | **`+3.77 mbit (0/40)`** | `-5.6m (36/40)` | **`+4.43 mbit (0/40)`** | `-13.6m (37/40)` |

- **Conclusion:**
  1. **There is no hidden 15% language channel in the counter-seam or highly surprising choices:** after subtracting `M94` the condensed bigrams in `TOP-20% S_t` (`-0.4/-0.2`, `50/50`), the explicit seam violations `q-` after `-n/-m/<->` (`-1.4/+0.2`) and the cross-bifolio company `TOP-20% S_P` (`-4.11/-2.35`) on Currier B (`ZL`+`IT`) are a clean zero, although all 3 100 % RT Latin plants light up at `z = +5.0..+11.1 (0/50)`.
  2. **Independent confirmation of the trace `B_AC1` (`M93`/`M95`) through the causal surprise `L7`:** on clean known body words without margins (`W0/END/FIRST_LINE/<->`) and without `OOV` the quantized surprise `Q(S_t)` shows 3.2–3.7x stronger 1-step mutual information `I(Q(S_{t-1}); Q(S_t))` than the 0-PT `M94` (**`+5.10 / +4.43 mbit, 0/40`** on `ZL`+`IT` vs `M94 +1.38`), but without global `LZMA` compressibility.
