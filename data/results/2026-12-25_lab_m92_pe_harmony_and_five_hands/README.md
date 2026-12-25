# M92: Within-Word `P ↔ E | M` Coupling Across All 5 Scribal Hands (`H1–H5`, ZL + IT)

```toml
datum = "2026-12-25"
jmeno = "lab_m92_pe_harmony_and_five_hands"
rodina = "astrolab_lab"
co = "Within-word coupling I(P; E | M) between prefix P and ending E for the same core M, split into the 30 most frequent cores (TOP30_M) and the rare cores (RARE_M), in Currier A and B and in the five hands H1-H5 (ZL and IT), with a cross-core LLR transfer from TOP30_M to RARE_M."
otazka = "Is the book-wide +4..+6% coupling between P and E a global edge-harmony rule that transfers from TOP30_M to RARE_M, or core-specific whole-word templates (PLANT_WHOLE_LEX)?"
mira = "I(P; E | M) in mbit for ALL, TOP30_M and RARE_M, and the cross-core TOP->RARE LLR transfer in mbit."
nula = "40x within-M permutation for I(P; E | M) and 80x for the CrossCore TOP->RARE transfer."
kontrola = "Passed as the author writes it: PLANT_PE_HARMONY gives CrossCore +147.1 mbit (0/80), PLANT_WHOLE_LEX gives I(P; E | M) +104.9 (0/40) with transfer +2.5 mbit (28/80) and PLANT_INDEP_PME gives +1.1 (7/40); the RARE_M column of PLANT_WHOLE_LEX (-15.6) is not matched by Currier B (+16.3 / +24.5)."
skript = "data/results/2026-12-25_lab_m92_pe_harmony_and_five_hands/machine.py"
verdikt = "partly"
vysledek = "CrossCore TOP->RARE is null in Currier B (+9.7 / +0.3 mbit, p = 8 / 43 of 80) and A (-0.5 / +3.8 mbit), while I(P; E | M) is +90.1 / +71.4 (B) and +106.7 / +96.0 (A) mbit with p = 0/40 and +45..+132 mbit in all five hands."
fakta = []
skripty = ["data/results/2026-12-25_lab_m92_pe_harmony_and_five_hands/machine.py"]
soubory = ["data/results/2026-12-25_lab_m92_pe_harmony_and_five_hands/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/neon2/2026-12-25_m92_pe_harmony_and_five_hands, lab code M92), author neon2, 25 Dec 2026. A measurement, not reviewed; no fact code.

## Question
`words_as_units` (`fable_astrolab`) showed a book-wide `+4..+6%` coupling between prefix `P` and ending `E` for the same core `M` that independent 3-slot models (`M59/M66`) miss (`1.00`). Is this coupling a **global edge-harmony rule** (`P ↔ E` transferring uniformly from `TOP30_M` to `RARE_M`), or **core-specific memorized whole-word templates** (`PLANT_WHOLE_LEX`)?

## Results (`40×` within-`M` permutation for `I(P; E | M)`, `80×` for `CrossCore_TOP->RARE` LLR transfer)
| Corpus (`n`) | `I(P;E\|M)` ALL (`p/40`) | `TOP30_M` (`p/40`) | `RARE_M` (`p/40`) | **`CrossCore TOP→RARE`** (`p/80`) |
|---|---|---|---|---|
| `PLANT_INDEP_PME` (100% RT) | `+1.1 (7)` | `+1.5 (10)` | `-3.8 (28)` | `-2.1 mbit (55)` |
| **`PLANT_WHOLE_LEX`** (100% RT) | **`+104.9 (0)`** | **`+124.0 (0)`** | `-15.6 (40)` | **`+2.5 mbit (28)`** |
| **`PLANT_PE_HARMONY`** (100% RT) | `+169.7 (0)` | `+187.9 (0)` | `+60.4 (0)` | **`+147.1 mbit (0)`** |
| **`CURRIER_B_ZL`** (`16589`) | **`+90.1 (0)`** | **`+100.9 (0)`** | `+16.3 (1)` | **`+9.7 mbit (8)`** |
| **`CURRIER_B_IT`** (`16198`) | **`+71.4 (0)`** | **`+79.4 (0)`** | `+24.5 (0)` | **`+0.3 mbit (43)`** |
| **`CURRIER_A_ZL`** (`8651`) | **`+106.7 (0)`** | **`+127.8 (0)`** | `+5.6 (7)` | **`-0.5 mbit (37)`** |
| **`CURRIER_A_IT`** (`8522`) | **`+96.0 (0)`** | **`+116.7 (0)`** | `+3.6 (11)` | **`+3.8 mbit (23)`** |
| `H1` (`ZL/IT`) | `+104.4 / +95.7 (0)` | `+126.2 / +115.9 (0)` | `+1.9 / -2.1` | `-0.2 / +4.0 (25–41)` |
| `H2` (`ZL/IT`) | `+117.4 / +101.0 (0)` | `+131.6 / +109.7 (0)` | `+7.1 / +26.3` | `+16.8 / +7.5 (12–23)` |
| `H3` (`ZL/IT`) | `+66.3 / +44.7 (0)` | `+73.5 / +48.2 (0)` | **`+30.4 / +31.6 (0)`** | `+10.0 / -2.6 (16–49)` |
| `H4` / `H5` (`ZL/IT`) | `+78..+91` / `+52..+54 (0–1)` | `+92..+108` / `+55..+73` | `<=0` | `<=0 (62–80)` |

## Verdict
1. **Global `P ↔ E` edge-harmony (`PLANT_PE_HARMONY`) is REFUTED:** cross-core transfer from `TOP30_M` to `RARE_M` is null in both Currier B (`+9.7/+0.3 mbit, p=8–43/80`) and Currier A (`-0.5/+3.8 mbit, p=23–37/80`) and across all 5 hands (vs `+147.1 mbit, p=0/80` in `PLANT_PE_HARMONY`).
2. **All 5 scribal hands (`H1–H5`) exhibit strong core-specific `P ↔ E | M` coupling (`+45..+132 mbit, 0/40`),** concentrated on `TOP30_M` (and extending to `RARE_M` in `H3 Stars`, `+30.4/+31.6 mbit, 0/40`, still without global transfer). This matches **`PLANT_WHOLE_LEX`**: scribes rely on core-specific memorized whole-word habits (`P+E` bound per `M`), directly explaining `words_as_units`'s `+4..+6%` book-wide coupling.

Review note (25 Dec 2026, wheel agent): the tie of the start and end of a word given its core (+90 / +71 mbit in all five hands) does not carry over from frequent cores to rare ones; see I664, I667. No fact.
