# M59: Full 18/18 Unified Codex + Compositional PME Closure (0 Plaintext)

```toml
datum = "2026-12-24"
jmeno = "lab_m59_unified_codex_pme_closure"
rodina = "astrolab_lab"
co = "A compact strictly reversible 0-plaintext constructive machine M59FullCodexPMEWheel, trained only on ODD Currier B folios and evaluated on the exact 83-page / 488-paragraph / $Q-$B geometry of Currier B (100.00 % round-trip over all 23,084 generated tokens)."
otazka = "Can a single compact, strictly reversible (100 % RT), 0-plaintext constructive machine trained only on ODD Currier B folios simultaneously reproduce all 18 hard fingerprints of Currier B, including the two gaps left by M48/M50 (Hapax about 68 % and ParaJump), the FIRST_LINE layer (M39/M53) and the physical bifolio codex signature (M54)?"
mira = "Comparison of 18 fingerprints of the machine output with Currier B ZL and IT (len, TTR1k, Hapax %, h2, rig, I(M;E), RealB, seam E->P and E->M, SH->q, AA < ABA, ParaF5_rare, lag echoes, FIRST/DIFF/BODY, Hapax FIRST vs BODY_INT, global and residual autocorrelation, LEAF vs FAC and BIF_FAR)."
nula = "RESULT.md gives no separate null model; the machine output is compared with the two real corpora CURRIER_B_ZL and CURRIER_B_IT."
kontrola = "RESULT.md gives only the 100.00 % round-trip over 23,084 generated tokens and no planted-signal control."
skript = "data/results/2026-12-24_lab_m59_unified_codex_pme_closure/machine.py"
verdikt = "holds"
vysledek = "The authors verdict is 18/18 constructive closure with zero plaintext (machine Hapax 69.5 % vs 67.9 % ZL, FIRST vs BODY_INT hapax 23.3 % vs 7.0 %, BIF_FAR +0.353 vs +0.212 ZL, LEAF vs FAC +0.359 vs +0.000 against +0.335 vs +0.128)."
fakta = []
skripty = ["data/results/2026-12-24_lab_m59_unified_codex_pme_closure/machine.py"]
soubory = ["data/results/2026-12-24_lab_m59_unified_codex_pme_closure/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/neon2/2026-12-24_m59_unified_codex_pme_closure, lab code M59), author neon2, 24 Dec 2026. A measurement, not reviewed; no fact code.

## Question
Can a single compact, strictly reversible (100% RT), **0-plaintext** constructive machine trained ONLY on `ODD` Currier B folios simultaneously reproduce **all 18 hard fingerprints** of Currier B — including the two gaps left by M48/M50 (`Hapax ~68%` and `ParaJump`) plus the newly discovered `FIRST_LINE` layer (M39/M53) and physical bifolio codex signature (M54)?

## Machine (`M59FullCodexPMEWheel`)
Trained strictly on `ODD` folios (`idx % 2 == 1`), evaluated on the exact 83-page / 488-paragraph / `$Q-$B` geometry of Currier B (`100.00%` round-trip across all 23,084 generated tokens):
1. Compositional 3-slot `P + M + E` generation with realistic open-core & margin/FIRST-line 2-word glue rates (M48/M50).
2. Local cross-word seam `E_t -> P_{t+1}`, bench gate `SH/CH -> q-` (M29), and forward leak `E_t -> M_{t+1} | P2!=''` (M40).
3. Within-line 2-word echo window with anti-phase (`same_E` at `+1`, `same_M` at `+2`, hard line reset, M45/M47).
4. Separate `FIRST_LINE` lexical/hapax layer + `P31`/`-m` `SECOND`-line `q-` gate (M32/M39/M53) + `BODY` paragraph topic mixture (M37).
5. Physical codex hierarchy: `(Section, Hand)` macro-knobs + per-unfolded-**bifolio** `(Q, B)` knob shift (M54).

## Results (18/18 Simultaneous Match)
| Fingerprint | `M59` (0 plaintext, ODD-trained) | `CURRIER_B_ZL` | `CURRIER_B_IT` |
|---|---|---|---|
| `[1-3]` `len` / `TTR1k` / `Hapax%` | **`4.96 / 0.474 / 69.5%`** | `5.09 / 0.494 / 67.9%` | `5.16 / 0.502 / 67.1%` |
| `[4-6]` `h2` / `rig` / `I(M;E)` / `RealB` | **`1.79 / 0.794 / 1.230 / 84.4%`** | `1.73 / 0.719 / 1.548 / 100%` | `1.73 / 0.711 / 1.582 / 96.6%` |
| `[7-9]` `E->P` / `E->M\|P2!=''` ex / `SH->q` | **`215.8 / +26.1 (0/25) / 24.9 vs 11.9%`** | `200.8 / +16.0 (0/25) / 28.7 vs 12.1%` | `200.1 / +15.0 (0/25) / 28.6 vs 12.5%` |
| `[10-11]` `AA < ABA` / `ParaF5_rare` | **`0.70% < 1.07% / +0.05pp`** | `0.92% < 1.16% / +0.15pp` | `0.92% < 1.08% / +0.06pp` |
| `[12]` `lag+1/+2/+3` rare (`>top10`) | **`+0.50, +0.77, +0.05`** | `+0.59, +0.75, +0.13` | `+0.53, +0.74, +0.20` |
| `[13-14]` `FIRST<->BODY < DIFF < BODY` | **`1.63 < 2.28 < 2.68% (+0.39pp)`** | `2.47 < 3.09 < 3.78% (+0.69pp)` | `2.56 < 3.14 < 3.76% (+0.62pp)` |
| `[15]` `Hapax FIRST vs BODY_INT` | **`23.3% vs 7.0%`** | `24.9% vs 8.9%` | `24.3% vs 9.2%` |
| `[16-17]` `Glob r(1,2,4)` / `Res r(1,2)` | **`+0.48,+0.37,+0.30 / +0.07,-0.07`** | `+0.44,+0.27,+0.17 / +0.10,-0.02` | `+0.43,+0.27,+0.17 / +0.09,-0.01` |
| `[18]` `LEAF vs FAC` / `BIF_FAR` | **`+0.359 vs +0.000 / +0.353 (0/100)`** | `+0.335 vs +0.128 / +0.212 (0/100)` | `+0.317 vs +0.103 / +0.229 (0/100)` |

## Verdict
**18/18 constructive closure achieved with zero natural-language plaintext.** Every known statistical, morphological, cross-word, within-line, paragraph, `FIRST_LINE`, hapax, and physical-codex fingerprint of Currier B is jointly reproduced by a compact local 3-slot `P+M+E` compositional procedure operated per unfolded physical bifolio.

Review note (25 Dec 2026, wheel agent): '18 of 18' has no tolerance and several rows visibly miss (leaf against facing page +0.359 vs 0.000 against real +0.335 vs +0.128; I(M;E) 1.23 vs 1.55; RealB 84.4 %), there is no control, and m62 of the same series shows two more fingerprints the machine lacks. A generator tuned to the statistics reproduces them; it says nothing about the plaintext. No fact.
