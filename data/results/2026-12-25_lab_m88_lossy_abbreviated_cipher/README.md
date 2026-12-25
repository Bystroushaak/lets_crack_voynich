# M88 (Wave 4 — Family H5): Lossy / consonant-skeleton abbreviation cipher (*abbreviaturae*) inside the live local `P+E` seam skeleton (`ZL` + `IT`)

```toml
datum = "2026-12-25"
jmeno = "lab_m88_lossy_abbreviated_cipher"
rodina = "astrolab_lab"
co = "Four 100% RT consonant-skeleton modes of M88AbbreviatedSkeletonCipher (ABJ_1_STATIC_1C, ABJ_2_AUTO_2C, ABJ_3_FSM_2C, ABJ_4_STEM_CB; a 13-consonant abjad of medieval Latin from Circa Instans / Trotula / De Balneis, 23,084 decoded consonant units, 169 = 13x13 canonical cores M_col) dressed by the live LiveBSeamFrame with authentic P/E, the SH->q seam, folio weather and AA avoidance, tested against ABJ_NULL_0PT and M66."
otazka = "Does a lossy consonant-skeleton encoding of medieval Latin into the core M_col, with the live P+E seam around it, pass the unmasked M_col cryptanalysis and the local walls of Currier B?"
mira = "K4_SD, SH->q, Hapax, TTR1k, AA/ABA on the surface; K3_W / S4W and K3_M / S4M, PF5_M (30x), T10_M and MI_M (mbit) on the unmasked M_col core."
nula = "ABJ_NULL_0PT and the live 0-PT baseline M66_0PT_CODEX, with Currier B ZL + IT as the reference."
kontrola = "No planted-signal detection check is reported in this run (only the null ABJ_NULL_0PT and M66_0PT_CODEX and the 100% RT consonant-skeleton recovery), so the verdict is left open."
skript = "data/results/2026-12-25_lab_m88_lossy_abbreviated_cipher/machine.py"
verdikt = "open"
vysledek = "The live P+E seam fixes AA < ABA (0.16-0.20 < 0.27-0.53) and TTR1k (0.443-0.449), but all 4 abbreviation modes fail on the unmasked M_col and the local walls of B: ABJ_1 MI_M = +154.1 mbit (0/25) and PF5_M = +1.32 (0/30), ABJ_4 MI_M = +422.7 mbit (0/25), PF5_M = +3.48 (0/30), K3_M = 4.87x and K3_W = 3.66x, ABJ_2 K3_W = 4.93x and K3_M = 2.93x, ABJ_3 K3_W = 4.27x and K3_M = 1.69x, with K4_SD 1.06-3.30x vs B 1.78x and Hapax 10.3-14.0% vs B 68%."
fakta = []
skripty = ["data/results/2026-12-25_lab_m88_lossy_abbreviated_cipher/machine.py"]
soubory = ["data/results/2026-12-25_lab_m88_lossy_abbreviated_cipher/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-25_m88_lossy_abbreviated_cipher, lab code M88), author neon_astrolab, 25 Dec 2026. A measurement, not reviewed; no fact code.

- **Anchor:** all 83 folios of Currier B (`23,084` decoded consonant units of medieval Latin *Circa Instans* / *Trotula* / *De Balneis*, a 13-consonant abjad), `ZL` + `IT`.
- **Machine (`M88AbbreviatedSkeletonCipher`, 100.0% RT from the surface words of B back to the consonant skeleton):** the core `M_col` (`169 = 13×13` canonical cores from `ODD` B) carries the encrypted consonant skeleton, while `LiveBSeamFrame` (trained on `ODD` B) dresses each core in authentic `P`/`E`, the `SH→q` seam, folio weather and `AA` avoidance — in 4 modes: `ABJ_1_STATIC_1C` (1 consonant), `ABJ_2_AUTO_2C` (2-disc autokey), `ABJ_3_FSM_2C` (`M85` FSM `dir±1` + `ring swap` = `676` states), `ABJ_4_STEM_CB` (3-consonant word stem), against `ABJ_NULL_0PT` and `M66`.
- **Result — the live `P+E` seam did fix `AA < ABA` (`0.16–0.20 < 0.27–0.53`) and `TTR1k` (`0.443–0.449`), but all 4 abbreviation modes failed on the unmasked `M_col` and on the local walls of B:**
  1. **`ABJ_1_STATIC_1C`:** blows up on the core bigram **`MI_M = +154.1 mbit (0/25)`** (Currier B `+5.6 / +17.4`) and **`PF5_M = +1.32 (0/30)`** (B `+0.15/+0.03`).
  2. **`ABJ_4_STEM_CB` (3-consonant stems):** blows up on everything — **`MI_M = +422.7 mbit (0/25)`**, **`PF5_M = +3.48 (0/30)`**, **`K3_M = 4.87×` (`S4M = 206/697 = 29.6 %` vs B `10.9 %`)**, **`K3_W = 3.66×` (`S4W = 4/33`)**, `K4_SD = 3.30×`.
  3. **`ABJ_2_AUTO_2C` (2-disc consonant autokey):** blows up on **`K3_W = 4.93×`**, **`K3_M = 2.93×` (`S4M = 6/19 = 31.6 %`)** and destroys `K4_SD = 1.09×` (B `1.78×`), `Hapax = 11.3 %` (B `68 %`).
  4. **`ABJ_3_FSM_2C` (consonant FSM + live `P+E` seam):** the smaller 13-consonant state space (`676` states) revives **`K3_W = 4.27×`** (null `0.00×`, B `1.38–1.41×`) and **`K3_M = 1.69×`** (B `1.08–1.11×`), and without the core folio weather and glued words it still falls on `K4_SD = 1.19×` (B `1.78×`), `SH→q = +10.5` (B `+16.5 pp`) and `Hapax = 10.5 %` (B `68 %`).
- **Forced condition going on:** Not even a semi-lossy encoding of only the consonant skeleton of medieval Latin into the core `M_col` (with a live `P+E` seam around it) passes: reducing the alphabet to 13 consonants either exposes giant `MI_M/PF5_M` (`+154..+423 mbit`), or in the autokey/FSM mode shrinks the state space and brings `K3` back (`4.27–4.93×`), while the core folio weather and the 68% hapax of glued words stay out of reach of a 100% RT `M_col` decoder.
