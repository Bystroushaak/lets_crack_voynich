# M71 (task-08, Family F4): Cross-Space Unit & Differential Rotation Cipher

```toml
datum = "2026-12-24"
jmeno = "lab_m71_cross_space_diff"
rodina = "astrolab_lab"
co = "A reversible cipher over folded17 Latin with plaintext across spaces (Branch A) or in the differential step (Branch B): four such machines, run through legacy and second-order detectors on Currier B."
otazka = "Can such a cipher slip past ParaF5_rare, explain the forward leak E->M|(f, P2!='') of M40, and survive dedicated second-order detectors on ZL and IT?"
mira = "Permutation-invariant second-order mutual information in mbit: D_DIFF_W = I(C_{t-1}; C_{t+1} | w_t) and D_CROSS_EM = I(E_{t-1}; M_{t+1} | M_t, E_t), excluding literal ABA, with p as the count of nulls reaching the value out of 30."
nula = "Matched first-order Markov nulls CHAIN_WORDS_GLOBAL and CHAIN_WORDS_FOLIO with exact line lengths, real Currier B transitions and zero second-order carry."
kontrola = "Round-trip was verified at 100% on all four machines over all 2,478 Currier B lines; no planted-signal calibration other than the Markov nulls is stated in RESULT.md."
skript = "data/results/2026-12-24_lab_m71_cross_space_diff/machine.py"
verdikt = "no"
vysledek = "Both branches slip past ParaF5_rare (-0.18 to +0.26 pp) and produce the M40 leak (+9 to +58 mbit), but F4_A1 leaves D_CROSS_EM +167.4 mbit (0/30) against Currier B +13.1 / +17.8 and the null +14.7 / +16.3, and F4_B1/B2 leave D_DIFF_W +20.1 / +49.0 mbit (0/30) with E->P and TTR1k destroyed."
fakta = []
skripty = ["data/results/2026-12-24_lab_m71_cross_space_diff/machine.py"]
soubory = ["data/results/2026-12-24_lab_m71_cross_space_diff/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/neon2/2026-12-24_m71_cross_space_diff, lab code M71), author neon2, 24 Dec 2026. A measurement, not reviewed; no fact code.

## Question
Can a 100% reversible cipher over medieval `folded17` Latin where plaintext lives **across spaces** (`Branch A: c_t = (E_t + M_{t+1}) mod 17`) or in the **differential step** (`Branch B: pos_{t+1} = (pos_t + Delta(c_t)) mod N`) slip past legacy killers (`ParaF5_rare`), explain `M40`'s forward leak `E->M|(f, P2!='')`, and survive dedicated 2nd-order detectors on ZL + IT?

## Setup
- 4 strictly reversible machines verified 100% RT across all 2,478 Currier B lines:
  - `F4_A1_CROSS_1CH` (17×17 cross-space `(E_t, M_{t+1})`), `F4_A2_CROSS_HOM` (4× homophonic cross-space).
  - `F4_B1_DIFF_RING17` (17-class real-B ring, 12 homophones/slot), `F4_B2_DIFF_RING68` (68-slot real-B ring, 6 homophones/slot).
- Matched 1st-order Markov nulls: `CHAIN_WORDS_GLOBAL` and `CHAIN_WORDS_FOLIO` (exact line lengths, real Currier B transitions + folio weather, zero 2nd-order carry).
- Permutation-invariant 2nd-order detectors (excluding literal `ABA` and `ME_0 == ME_2`):
  - `D_DIFF_W = I(C_{t-1}; C_{t+1} | w_t)` (sees `c_{t-1} -> c_t` through `pos_{t-1} -> pos_t -> pos_{t+1}`).
  - `D_CROSS_EM = I(E_{t-1}; M_{t+1} | M_t, E_t)` (sees `(E_{t-1}, M_t) -> (E_t, M_{t+1})` chaining).

## Results
| Corpus | `TTR1k` | `E->P` vs `P->E` | `M40 E->M\|P2!=''` | `ParaF5_rare` | `D_DIFF_W` (no ABA) | `D_CROSS_EM` (no ABA) |
|---|---|---|---|---|---|---|
| `F4_A1_CROSS_1CH` | `0.723` | `+1.6 / -2.2` | `+58.1 (0/30)` | `+0.05 (4/30)` | `-5.8 (24/30)` | **`+167.4 (0/30)`** |
| `F4_A2_CROSS_HOM` | `0.932` | `-2.7 / +0.7` | `+11.7 (0/30)` | `+0.04 (2/30)` | `+3.4 (10/30)` | `+9.0 (8/30)` |
| `F4_B1_DIFF_RING17` | `0.186` | `-0.2 / -1.0` | `+9.3 (1/30)` | `-0.18 (26/30)` | **`+20.1 (0/30)`** | `+8.3 (0/30)` |
| `F4_B2_DIFF_RING68` | `0.292` | `+7.8 / +2.7` | `+25.2 (0/30)` | `+0.26 (1/30)` | **`+49.0 (0/30)`** | `+22.2 (0/30)` |
| `CHAIN_WORDS_GLOBAL` | `0.521` | `+61.2 / +7.1` | `+22.5 (0/30)` | `+0.38 (0/30)` | `+4.5 (2/30)` | `+16.3 (0/30)` |
| `CHAIN_WORDS_FOLIO` | `0.506` | `+65.9 / +17.3` | `+44.8 (0/30)` | `+1.42 (0/30)` | `+2.5 (9/30)` | `+14.7 (0/30)` |
| **Currier B ZL** | `0.494` | `+68.7 / +13.4` | `+16.8 (0/30)` | `+0.15 (2/30)` | `+10.6 (0/30)` | **`+13.1 (0/30)`** |
| **Currier B IT** | `0.502` | `+68.0 / +9.9` | `+14.5 (0/30)` | `+0.06 (3/30)` | `+9.4 (0/30)` | **`+17.8 (0/30)`** |

## Verdict
1. **Both Family F4 branches slip past `ParaF5_rare` (`-0.18..+0.26 pp`) and naturally generate `M40`'s forward `E->M|(f, P2!='')` (`+9..+58 mbit`),** confirming `ParaF5_rare` is blind to cross-space and differential encodings.
2. **Branch A (`CROSS_1CH`) is REFUTED by `D_CROSS_EM`:** `F4_A1` leaves `+167.4 mbit (0/30)`, whereas Currier B (`+13.1 / +17.8 mbit`) is identical to the 1st-order Markov null `CHAIN_WORDS` (`+14.7 / +16.3 mbit`, zero excess). Heavy homophony (`F4_A2`) hides `D_CROSS_EM` only by exploding `TTR1k` to `0.932`, collapsing `AA/ABA` to `0.01%`, and killing `E->P`.
3. **Branch B (`DIFF_RING17/68`) is REFUTED by `D_DIFF_W` + seam/TTR:** `F4_B1/B2` produce `+20.1 / +49.0 mbit (0/30)` on `D_DIFF_W` while destroying `E->P` (`-0.2..+7.8` vs B `+68.7`) and `TTR1k` (`0.19–0.29` vs B `0.50`). Currier B shows only a small `+7–8 mbit` excess over `CHAIN_WORDS_FOLIO` (`+9.4..+10.6` vs `+2.5`), consistent with paragraph/section topic clustering rather than differential Latin steps.
