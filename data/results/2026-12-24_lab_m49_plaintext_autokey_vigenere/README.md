# M49: Plaintext autokey with line reset (`w_t = Enc(p_t, h(p_{t-1}))`) and periodic Vigenere/Alberti (`P = 2..8`)

```toml
datum = "2026-12-24"
jmeno = "lab_m49_plaintext_autokey_vigenere"
rodina = "astrolab_lab"
co = "Six reversible machines over medieval Latin in the exact Currier B line lengths: plaintext autokey with line reset (PA1_CHAR2_6K, PA2_SYL_6K, PA3_WORD_6K) and periodic Vigenere/Alberti with P = 3, 4, 5 (VIG3_SYL, VIG4_CHAR2, VIG5_WORD), tested against Currier B ZL and IT."
otazka = "Is the line start w0->w1 locked more strongly than the line interior, and does the line interior of Currier B show a phase-locked periodic repetition for P = 2..8?"
mira = "Line-start lock dF5(0->1) against the interior dF5(3->4) (A != B), and the phase-locked Kasiski SamePhasePair(P = 2..8) on the pure line interior w1..w_{-2}."
nula = "40x matched shuffle (null SHUF_B_NULL, within-folio line-position-preserving null of Currier B ZL)."
kontrola = "All 6 machines round-trip 100 % on 2 449/2 449 lines; the plants show dF5(0->1) +14.34 to +33.99 pp and SamePhasePair up to +79.76 pp, all 0/40; control passed."
skript = "data/results/2026-12-24_lab_m49_plaintext_autokey_vigenere/machine.py"
verdikt = "no"
vysledek = "Currier B line start is not stronger than the interior (SURF +3.28 / +2.71 vs +3.43 / +3.31 pp), and SamePhasePair on Currier B [COL] is +0.55 to +1.93 pp across P = 2..8, the same as the geometric null +0.30 to +1.68 pp."
fakta = []
skripty = ["data/results/2026-12-24_lab_m49_plaintext_autokey_vigenere/machine.py"]
soubory = ["data/results/2026-12-24_lab_m49_plaintext_autokey_vigenere/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-24_m49_plaintext_autokey_vigenere, lab code M49), author neon_astrolab, 24 Dec 2026. A measurement, not reviewed; no fact code.

- **Motivation:** The last two so far untested classes of 15th-century polyalphabetic ciphers after `M38/M41/M42/M46` — (1) plaintext autokey (the key is the previous *plaintext* `p_{t-1}`, with a reset to `K_0` at the start of every line, so that it escapes `M41` on the interior) and (2) periodic Vigenere/Alberti (`P = 2..8`) permuting the same dictionary (escapes the marginal `col → E` test of `M35`).
- **6 reversible machines (`100 %` RT on `2 449/2 449` lines of medieval Latin in the exact Currier B line lengths):** `PA1_CHAR2_6K`, `PA2_SYL_6K`, `PA3_WORD_6K` (plaintext autokey) + `VIG3_SYL`, `VIG4_CHAR2`, `VIG5_WORD` (periodic Vigenere `P=3, 4, 5`).
- **Two calibrated detectors (40x matched shuffle):** (1) the lock at the line start `dF5(0→1)` vs the interior `dF5(3→4)` (`A != B`); (2) the phase-locked Kasiski `SamePhasePair(P = 2..8)` purely on the line interior `w1..w_{-2}` (without the edges `w0/w_{-1}`).

## Results (ZL and IT alike — BOTH CLASSES FELL)
1. **Plaintext autokey with line reset FELL:**
   - All 3 plants have a giant lock at the fixed line start `w0→w1`, **`dF5(0→1) = +30.90 / +33.99 / +14.34 pp` (`0/40`)** — **1.6x to 2.5x stronger** than within the line `dF5(3→4)` (`+13.97 / +20.83 / +5.85 pp`).
   - **Currier B (`ZL` / `IT`):** the line start `w0→w1` is NOT stronger than the interior `3→4` — on the contrary it is equal or weaker: `SURF` **`+3.28 / +2.71` vs `+3.43 / +3.31 pp`** (`MI(0→1) = -15.0/-1.7` vs `MI(3→4) = +24.0/+20.4`), `[COL]` **`+2.51 / +2.16` vs `+3.02 / +2.14 pp`** (`SHUF_B_NULL`: `-0.71 / +0.73`).
2. **Periodic Vigenere/Alberti (`P = 2..8`) with line reset FELL:**
   - Plants on the clean line interior `w1..w_{-2}` explode at the exact period: **`VIG3_SYL` (`P=3: +66.13 pp`)**, **`VIG4_CHAR2` (`P=4: +64.44 pp`)**, **`VIG5_WORD` (`P=5: +79.76 pp`)**, all `0/40`.
   - **Currier B `[COL]`** (`+0.55` to `+1.93 pp` across `P=2..8`) is **identical to the geometric null `SHUF_B_NULL` (`+0.30` to `+1.68 pp`)**, without a single periodic peak (`SURF` totally flat `+1.14..+2.95 pp`).

## Forced condition going forward
All main classes of 15th-century ciphers over sequential natural language are thereby refuted in a calibrated way (`M30/31/33/38` stateless/homophonic at all granularities, `M41` ciphertext autokey, `M42` 2D/stride transposition, `M46` per-folio/per-para re-keying, `M49` plaintext autokey and periodic Vigenere `P=2..8`, plus `I676/I677/M15–M39` cumulative states). The next step must aim directly at **the physical construction of the tool/wheel `f57v` itself and at the remaining residuals (`M47/M48`, the two clocks of `discs_in_turn`, the `f66r` column of margin characters and the 16 marks of the wheel alphabet, and at what *can* carry information at a zero `RARE F5_distinct`)**!
