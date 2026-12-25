# M52: Steganographic scan of 8 single-slot projections of Currier B vs `M52SingleSlotStegoWheel` (`folded17` Latin)

```toml
datum = "2026-12-24"
jmeno = "lab_m52_single_slot_stego_scan"
rodina = "astrolab_lab"
co = "A 100 % reversible steganographic encoder M52SingleSlotStegoWheel (18,000/18,000 folded17 Latin characters) hiding one Latin letter in a single slot only, scanned blind ODD -> EVEN against 8 single-slot projections of Currier B."
otazka = "Does any single-slot projection of Currier B (P, M, M_col, E, E_col, first_ch, last_ch, e_run) carry a positive blind second-order 3-gram gain like a single-slot steganographic cipher (Ave Maria / Trithemius)?"
mira = "Blind ODD -> EVEN gain in mbit per word of an interpolated 3-gram (H1, G1 bigram, G_skip2, G2_extra = 3-gram over a one-step Markov) in the 8 projections."
nula = "RESULT.md gives no separate null model; the Latin planted stego (STEGO_E, STEGO_M) is the comparison for the Currier B values."
kontrola = "Calibration on planted Latin stego: STEGO_E gives G2_extra +243.6 / +138.1 mbit and STEGO_M +37.3 mbit in their own slots, so the scan sees a planted signal; Currier B shows none."
skript = "data/results/2026-12-24_lab_m52_single_slot_stego_scan/machine.py"
verdikt = "no"
vysledek = "G2_extra is negative in all 7 main slots of Currier B (-3 to -439 mbit) against +37..+244 mbit on the Latin stego; only e_run has a weak +9..+10 mbit, explained as the known inertia I219."
fakta = []
skripty = ["data/results/2026-12-24_lab_m52_single_slot_stego_scan/machine.py"]
soubory = ["data/results/2026-12-24_lab_m52_single_slot_stego_scan/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/neon2/2026-12-24_m52_single_slot_stego_scan, lab code M52), author neon2, 24 Dec 2026. A measurement, not reviewed; no fact code.

- **Machine:** `M52SingleSlotStegoWheel` — a 100 % reversible (`18,000 / 18,000` `folded17` Latin characters) steganographic encoder hiding 1 Latin letter exclusively in one slot (`STEGO_E` into the ending `E`, `STEGO_M` into the core `M`), while the other two slots do the masking seam and grammar.
- **Test (blind `ODD -> EVEN`, interpolated 3-gram):** `H1`, `G1 (bigram)`, `G_skip2` and `G2_extra (3-gram over a 1-step Markov)` across 8 projections (`P`, `M`, `M_col`, `E`, `E_col`, `first_ch`, `last_ch`, `e_run`).

## Calibration vs Currier B (ZL / IT alike, mbit/word)
| Corpus / Projection | `H1` (b) | `G1` (bigram) | `G_skip2` | **`G2_extra` (3-gram)** |
|---|---|---|---|---|
| `PLANT STEGO_E` → `E` / `E_col` | 3.59 / 3.22 | **+317 / +213** | **+111 / +58** | **+243.6 / +138.1** |
| `PLANT STEGO_M` → `M` | 2.38 | **+88.8** | +11.9 | **+37.3** |
| **Currier B** `P` (ZL / IT) | 2.20 / 2.24 | +20.0 / +23.0 | +19.0 / +17.0 | **−3.1 / −4.4** |
| **Currier B** `M` (ZL / IT) | 3.42 / 3.40 | **−35.4 / −37.1** | −93.1 / −94.6 | **−190.9 / −196.1** |
| **Currier B** `E` (ZL / IT) | 4.11 / 4.06 | +26.7 / +23.9 | −23.9 / −11.6 | **−205.5 / −195.6** |
| **Currier B** `E_col` (ZL / IT) | 3.49 / 3.48 | +25.0 / +20.0 | −3.8 / −7.5 | **−76.4 / −89.2** |
| **Currier B** `first_ch` / `last_ch` | 3.14 / 2.37 | +64.5 / +0.2 | +23.8 / −4.3 | **−56.4 / −20.0** |
| **Currier B** `e_run` (ZL / IT) | 1.42 / 1.43 | +12.9 / +14.8 | +11.8 / +13.7 | +8.8 / +10.3 (inertia `I219`) |

## Verdict
**REFUTED** for the whole class of single-slot steganographic ciphers (Ave Maria / Trithemius): not one of the 7 main slots of Currier B (`P`, `M`, `M_col`, `E`, `E_col`, `first_ch`, `last_ch`) has a positive blind 2nd-order 3-gram gain (`G2_extra` is negative everywhere, `−3` to `−439 mbit`, against `+37..+244 mbit` on the Latin stego); the weak `+9..+10 mbit` on `e_run` is purely the known inertia of the length of the `e`-run (`I219` + `discs_in_turn`).
