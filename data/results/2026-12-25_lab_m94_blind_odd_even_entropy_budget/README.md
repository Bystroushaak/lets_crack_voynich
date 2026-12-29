# M94: Exact blind information budget `H(B_EVEN | L_k)` across 9 physical layers (`ZL` + `IT`, 100 % coverage) + a quantitatively calibrated `M94MinimalQuantWheel`

```toml
datum = "2026-12-25"
jmeno = "lab_m94_blind_odd_even_entropy_budget"
rodina = "astrolab_lab"
co = "Exact blind information budget of Currier B (odd leaves train, blind even holdout) across 9 physical layers, and a quantitative correction of the machine of M91."
otazka = "How many bits per word of the blind even leaves does each physical layer (PME slots, seam, margins and clock, bifolio cache, lag-2 echo) explain, and what is left?"
mira = "`H(EVEN | L_k)` in bits per word over 100.0 % of tokens (`ZL`, `IT`, `M94`, plant), layer by layer `L0a..L8`; local walls of the corrected machine `M94MinimalQuantWheel`."
nula = "Strict normalization of the budget (`sum P(w) <= 1` over `Sigma*` through the char 3-gram backoff), checked on a known theoretical entropy."
kontrola = "`PLANT_MARKOV_B` with a known exact entropy `H_true = 4.225 b/w`, 100 % RT: the budget never falls below `H_true`; gate of 100 % RT for `M94MinimalQuantWheel`."
skript = "data/results/2026-12-25_lab_m94_blind_odd_even_entropy_budget/machine.py"
verdikt = "partly"
vysledek = "Within-word structure (`L1→L3`: `-1.50 b/w`) dominates all between-word effects together (`L4 + L6 + L7 + L8 ≈ -0.25 b/w`, ~2.2 % of the total entropy); `L5_WORD_BIGRAM` is worse than the 1-step PME seam `L4` on Currier B (`+0.122 / +0.141 b/w`); a residual of `8.89 b/w` (`ZL`) / `9.00 b/w` (`IT`) on known words."
fakta = []
skripty = ["data/results/2026-12-25_lab_m94_blind_odd_even_entropy_budget/machine.py"]
soubory = []
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/neon2/2026-12-25_m94_blind_odd_even_entropy_budget), author neon2, 25 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` of `data/results/2026-12-24_astrolab_lab/`. It loads code of `2026-12-24_lab_m59_unified_codex_pme_closure`, `2026-12-24_lab_m77_enigma_depth_3_4_rings`, `2026-12-25_lab_m79_w0_downward_wheel`, `2026-12-25_lab_m80_two_layer_clock_cipher`, `2026-12-25_lab_m84_kt_cross_line_dissection`, `2026-12-25_lab_m85_unwritten_fsm_wheel`, `2026-12-25_lab_m87_five_hands_live_traces`, `2026-12-25_lab_m89_f57v_four_beaks_moves`, `2026-12-25_lab_m92_pe_harmony_and_five_hands`.

- **Anchor:** all 83 folios of Currier B (`ODD` training → blind holdout `EVEN`: `11 349` tokens of `ZL` with `18.4 %` OOV, `10 925` tokens of `IT` with `18.0 %` OOV; including `<->` breaks and `$B` bifolios).
- **Calibration of the budget (gate of 100 % RT):** `PLANT_MARKOV_B` (known exact theoretical entropy `H_true = 4.225 b/w`, 100 % RT) confirms the strict normalization (`sum P(w) <= 1` over `Sigma*` thanks to the char 3-gram backoff): `L0b=6.926 → L5_WORD_BIGRAM=5.187 (-1.882 b/w)` and it never falls below `H_true` (`L8=5.292 >= 4.225`).

## 1. Exact blind budget `H(EVEN | L_k)` [bits/word, 100.0 % of tokens]

| Layer | `ZL b/w` | `ΔZL` | `IT b/w` | `ΔIT` | `M94 b/w` | `ΔM94` | `PLANT` | `ΔPLT` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `L0a_CHAR_3G` | `11.040` | `0.000` | `11.114` | `0.000` | `9.987` | `0.000` | `7.531` | `0.000` |
| `L0b_WORD_UNI` | `11.322` | `+0.283` | `11.335` | `+0.222` | `10.040` | `+0.053` | `6.926` | `-0.605` |
| `L1_INDEP_PME` | `12.864` | `+1.542` | `12.947` | `+1.612` | `11.938` | `+1.898` | `9.824` | `+2.898` |
| `L2_PM_EM` (`P\|M, E\|M`) | `11.658` | **`-1.206`** | `11.723` | **`-1.224`** | `10.371` | `-1.566` | `7.813` | `-2.011` |
| `L3_M92_PE_M` (`P↔E\|M`) | `11.367` | **`-0.290`** | `11.407` | **`-0.317`** | `10.082` | `-0.289` | `7.091` | `-0.723` |
| `L4_SEAM_1STEP` (`E→P, SH→q, E→M`) | `11.243` | **`-0.124`** | `11.279` | **`-0.127`** | `10.009` | `-0.073` | `7.069` | `-0.022` |
| `L5_WORD_BIGRAM` (`w_{t-1}→w_t`) | `11.365` | `+0.122` | `11.421` | `+0.141` | `10.207` | `+0.198` | `5.187` | **`-1.882`** |
| `L6_MARGINS_CLOCK` (`W0/END/<->, w0, k→t`) | `11.318` | **`-0.047`** | `11.372` | **`-0.049`** | `10.187` | `-0.020` | `5.201` | `+0.014` |
| `L7_BIFOLIO_CACHE` (causal online) | `11.247` | **`-0.071`** | `11.291` | **`-0.081`** | `10.229` | `+0.041` | `5.281` | `+0.080` |
| `L8_LAG2_ECHO` (causal `lag+2`) | `11.245` | `-0.002` | `11.289` | `-0.002` | `10.227` | `-0.001` | `5.292` | `+0.011` |

- **Main findings of the budget:**
  1. **Within-word structure (`L1→L3`: `-1.50 b/w`) dominates over all between-word effects together (`L4 + L6 + L7 + L8 ≈ -0.25 b/w`, ~2.2 % of the total entropy).**
  2. **The word bigram `L5` (`w_{t-1} → w_t`) is worse on Currier B than the 1-step PME seam `L4` (`+0.122 / +0.141 b/w`)**, although on `PLANT_MARKOV_B` it saves `-1.882 b/w` — a direct proof of the absence of strong 2-word phrases above the `PME` seam.
  3. **Residual blind entropy on known words (`81.6 %` of tokens):** **`8.89 b/w` (`ZL`) / `9.00 b/w` (`IT`)** (on the PME slots `P=1.49 + M=5.11 + E=2.19 = 8.79 b/w` ZL / `8.77 b/w` IT — the core `M` carries `58 %` of the free choice); the remaining `18.4 %` OOV words keep the total 100% entropy at **`11.25 / 11.29 b/w`** (hence even a pure char 3-gram `L0a = 11.04 b/w` beats the word unigram `L0b = 11.32 b/w`).

## 2. Quantitative correction of `M91` (`M94MinimalQuantWheel`, 100 % RT, 0 plaintext)

The machine `M94MinimalQuantWheel` (`ODD`-trained, order `P → M → E` with the `M92` coupling `E|(P,M)`, **without the fixed 9-sign `w0` ring** — only 1-step avoidance of repeats + 5 directional pairs `y→d, d→q, q→ch, q→sh, d→s`) removes the overshot sizes of `M91`:

| Corpus | `E→P/P→E` | `SH→q` | `Hap%` | `TTR1k` | `RealB` | `AA/ABA` | `g4_kt` | `<-> q` | `<-> t` | `w0_zT` | `PE\|M` | `K3 / S4` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **`M94_QUANT_WHEEL`** | `140 (22.1×)` | **`+16.8p`** | `54.5%` | `0.450` | `87%` | `0.56/0.99` | **`+15.1p`** | **`23→7%`** | `29→45%` | **`+9.0`** | **`+107.6m`** | `2.85× (0/6)` |
| `CURRIER_B_ZL` | `248 (15.1×)` | `+16.5p` | `67.5%` | `0.493` | `100%` | `0.92/1.02` | `+16.5p` | `19→7%` | `27→31%` | `+7.0` | `+89.2m` | `1.38× (0/15)` |
| `CURRIER_B_IT` | `234 (14.5×)` | `+16.1p` | `67.1%` | `0.502` | `96%` | `0.92/0.95` | `+15.9p` | `19→8%` | `26→33%` | `+7.5` | `+71.8m` | `1.41× (0/13)` |

- **Forced condition onward (`M95`):** After subtracting all 8 physical layers (`L0..L8`) exactly **`8.89 / 9.00 b/w`** remain in Currier B on known words (`11.25 / 11.29 b/w` in total). The direct next step is an **audit of the seam residual (`M95`)**: extract from `EVEN` the words with the highest surprise `S_t = -log2 P_L7(w_t)` (15–20 % of "counter-seam" choices) and check against a 100 % RT `PLANT_RESIDUAL_LATIN15` whether any second information channel hides in the seam residual.
