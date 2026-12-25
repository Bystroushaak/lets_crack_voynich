# M89 (Wave 4 — Family H8): Physical moves over the 4 beaks of the literal `f57v` and of `51`-word rings (without seam tables)

```toml
datum = "2026-12-25"
jmeno = "lab_m89_f57v_four_beaks_moves"
rodina = "astrolab_lab"
co = "Seven purely physical 4-beak moves without a single learned seam table (MOVE1_LIT_3BEAK_SLICE, MOVE2_LIT_ROT_BEAK, MOVE3_LIT_LEAST_EFF, MOVE4_M51_3BEAK_SLICE, MOVE5_M51_BEAK_SEAM, MOVE6_M51_UNWR_FLIP, MOVE7_M51_ZERO_PT_WALK) on the exact geometry of f57v (R1=51, R2=4x17, R3=47, R4=36, 4 beaks at 90 degrees) and on the ODD 51/68-word rings (M69), judged against Currier B (ZL + IT)."
otazka = "What physical role does the suspiciously large number of beaks (4x17 on f57v) play, and do the 4-beak moves alone reproduce the forward E->P / P->E asymmetry, SH->q, AA < ABA and the open vocabulary of Currier B?"
mira = "RT%, E->P and P->E (mbit) and their Ratio, SH->q (pp), AA/ABA, RealB, Hapax, TTR1k and K3/STEP4 (S4 counts)."
nula = "The blind rotation moves MOVE1/2/4/6 and the 0-PT walk MOVE7_M51_ZERO_PT_WALK, with Currier B ZL + IT as the reference."
kontrola = "No planted-signal detection check is reported in this run (only the blind-rotation moves and MOVE7_M51_ZERO_PT_WALK as nulls), so the verdict is left open."
skript = "data/results/2026-12-25_lab_m89_f57v_four_beaks_moves/machine.py"
verdikt = "open"
vysledek = "All blind 4-beak rotations (MOVE1/2/4/6) are symmetric (E->P / P->E = 0.8x-1.0x, SH->q = -1.2..+1.0 pp), whereas choosing one of the 4 quarters of the same letter by the previous ending gives Ratio = 3.2x (54.3 vs 16.9 mbit), SH->q = +12.4 pp, AA 0 < ABA 3.0%, RealB = 67.7% on the literal f57v (MOVE3) and Ratio = 28.7x (532 vs 18.6 mbit), SH->q = +49.8 pp, AA 0 < ABA 2.25% on the 100% RT MOVE5, against Currier B 15.0x / 14.5x, but all 7 moves have a closed vocabulary (TTR1k = 0.014-0.101, Hapax = 0.0% vs B 0.50 / 68%) and a massive STEP4 (9/147 to 334/2,492)."
fakta = []
skripty = ["data/results/2026-12-25_lab_m89_f57v_four_beaks_moves/machine.py"]
soubory = ["data/results/2026-12-25_lab_m89_f57v_four_beaks_moves/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-25_m89_f57v_four_beaks_moves, lab code M89), author neon_astrolab, 25 Dec 2026. A measurement, not reviewed; no fact code.

- **Anchor:** the exact geometry of `f57v` (`R1=51, R2=4×17, R3=47, R4=36`, 4 beaks at `90°`) and the `ODD` `51/68`-word rings (`M69`), judged against Currier B (`ZL` + `IT`).
- **Machines (7 purely physical 4-beak moves without a single learned seam table):**
  - Blind deterministic moves: `MOVE1_LIT_3BEAK_SLICE`, `MOVE2_LIT_ROT_BEAK`, `MOVE4_M51_3BEAK_SLICE`, `MOVE6_M51_UNWR_FLIP` (unwritten characters of `R2` flip the reading order of the 3 remaining beaks).
  - Selection from the 4 beaks of the same letter (`0/90/180/270°`) by 3 simple physical continuity rules (`sh/ch/-y → q-`, no `q-` at the start, no `AA`): `MOVE3_LIT_LEAST_EFF` (literal `f57v`), `MOVE5_M51_BEAK_SEAM` (100% RT!), `MOVE7_M51_ZERO_PT_WALK` (0-PT).
- **Key finding — the physical role of the "suspiciously many beaks" (4×17 on `f57v`):**
  1. **All blind rotations of 4 beaks (`MOVE1/2/4/6`) are exactly SYMMETRIC (`E→P / P→E = 0.8×–1.0×`, `SH→q = -1.2..+1.0 pp`)** — turning the rings alone with copying from 3 beaks **never** produces the `15×` forward asymmetry of Currier B (`248.7/16.6 = 15.0×` ZL, `234.0/16.1 = 14.5×` IT)!
  2. **As soon as the hand selects one of the 4 quarters of the same letter by the local continuity with the previous ending (`MOVE3`, `MOVE5`, `MOVE7`), the forward asymmetry, `SH→q` and `AA < ABA` appear immediately by themselves without a single seam table:** already on the literal `f57v` (`MOVE3`) **`Ratio = 3.2×` (`54.3 vs 16.9 mbit`), `SH→q = +12.4 pp`, `AA 0 < ABA 3.0 %`, `RealB = 67.7 %`**; on the 100% RT `MOVE5` **`Ratio = 28.7×` (`532 vs 18.6 mbit`), `SH→q = +49.8 pp`, `AA 0 < ABA 2.25 %`**!
- **Where all 7 pure 1-ring moves broke (forced condition going on):**
  - All 7 have a closed vocabulary (`TTR1k = 0.014–0.101`, **`Hapax = 0.0 %`** vs B `0.50` / `68 %`) and a massive `STEP4` (`9/147` up to `334/2,492`).
  - **Conclusion:** the 4-quarter geometry of `f57v` (`4×17`) naturally explains the `15×` forward seam `E→P >> P→E`, `SH→q` and `AA < ABA` (selection of a quarter by the past ending), but to reach `TTR1k = 0.50` and `Hapax = 68 %` a word must be composed combinatorially from 3 independently selectable pieces `P + M + E` (plus the marginal glued words `GLUED_2`).

Review note (25 Dec 2026, wheel agent): the move by the quarter chosen by the end of the word before is a seam built into the construction; I640 and I438 find the drawn quarters steer transitions no more than another wheel of the same items. No plant. No fact.
