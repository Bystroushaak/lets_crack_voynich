# M37: Alternating 2-stream machine (`A, B, A, B`), dissection of the `ABA` peak (`lag +2`) and the scope of `ME_col` clustering

```toml
datum = "2026-12-24"
jmeno = "lab_m37_aba_parity_and_line_scope"
rodina = "astrolab_lab"
co = "Alternating two-stream wheel machine (even words Stream A, odd words Stream B) tested on Currier B, together with a measurement of the scope (line, paragraph, folio) of ME_col clustering."
otazka = "Do two streams or two rings alternate by word parity in the line (A, B, A, B), and is the unit of ME_col vocabulary clustering the line or the paragraph?"
mira = "Blind ODD -> EVEN gain of idx % 2 -> ME_col on w2..w_{-3} in mbit/word, and the ME_col match rate of interior words w1..w_{-2} by scope (same line, adjacent line, far line, other paragraph of the same folio)."
nula = "The blind ODD -> EVEN gain is compared with the planted machine, and the match rates are compared across scopes with margin words w0/w_{-1} excluded."
kontrola = "Calibration on PLANT_ALT_AB passed: the blind ODD -> EVEN parity gain is +985.9 mbit/word, with 100 % round-trip on 200/200 lines."
skript = "data/results/2026-12-24_lab_m37_aba_parity_and_line_scope/machine.py"
verdikt = "no"
vysledek = "Parity gain is -28.4 mbit ZL and -33.8 mbit IT; ME_col matches are 3.82 % (same line), 4.06 % (adjacent line), 4.30 % (far line), 3.25 % (other paragraph of the same folio) in ZL, so the step lies at the paragraph boundary (+0.8 to +1.05 pp)."
fakta = []
skripty = ["data/results/2026-12-24_lab_m37_aba_parity_and_line_scope/machine.py"]
soubory = ["data/results/2026-12-24_lab_m37_aba_parity_and_line_scope/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/neon2/2026-12-24_m37_aba_parity_and_line_scope, lab code M37), author neon2, 24 Dec 2026. A measurement, not reviewed; no fact code.

- **Corpora:** Currier B ZL (`6,041` test interior words `w2..w_{-3}`) + IT (`5,914`).
- **Machine:** `M37AlternatingTwoStreamWheel` (even words Stream A, odd words Stream B; 100 % round-trip, `200/200` lines).
- **Calibration (`PLANT_ALT_AB`):** blind `ODD -> EVEN` gain of parity `idx % 2 -> ME_col` on `w2..w_{-3}` = **`+985.9 mbit/word`**.

## Verdict on Currier B (ZL and IT alike)
1. **REFUTED - alternating 2 streams / 2 rings by word parity in the line (`A, B, A, B`):**
   - The blind `ODD -> EVEN` gain from `idx % 2` is strongly negative (**`−28.4 mbit` ZL / `−33.8 mbit` IT**).
2. **SCOPE OF `ME_col` CLUSTERING (purely interior words `w1..w_{-2}`, without the margins `w0/w_{-1}`):**
   - `SAME_LINE (dist >= 3)`: `3.82 %` ZL / `3.91 %` IT.
   - `ADJ_LINE_SAME_PARA`: `4.06 %` ZL / `4.15 %` IT.
   - `FAR_LINE_SAME_PARA (>= 2 lines)`: **`4.30 %` ZL / `4.43 %` IT**.
   - `DIFF_PARA_SAME_FOLIO` (another paragraph of the same folio): **`3.25 %` ZL / `3.38 %` IT**!
   - **The step lies at the PARAGRAPH boundary (`+0.8 to +1.05 pp`), not at the end of the line** (`SAME_LINE - ADJ_LINE = −0.23 pp`). The low `w_last -> w0` in M36 was only a marginal effect, and the flat `+0.45 pp` up to `lag +6` in M36 was paragraph clustering against the whole folio!
3. **Middle word `B` in `A · B · A` (`n = 682` ZL / `694` IT):** has normal length (`5.03 vs 5.08`), but more often ends in **`-y` (`51.0 to 52.3 % vs 46.3 to 46.8 %`)** and begins with **`q-` (`23.2 to 24.1 % vs 19.5 to 19.8 %`)** (`chedy, ol, shedy, qokain` between the frames `k|ain, k|edy, CH|edy`).

## Forced condition going forward
The unit of vocabulary clustering of the `ME_col` bodies is the **PARAGRAPH** (`+0.8 to +1.05 pp` above another paragraph of the same folio, and it even grows at `FAR_LINE_SAME_PARA`), not the line, nor one-step copying of the neighbour, nor the alternation `A, B, A, B`.
