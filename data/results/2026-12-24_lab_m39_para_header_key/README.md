# M39: Paragraph key in `w0` (`p/f`), lexical distinctness of the `FIRST` line and the cause of `P31`

```toml
datum = "2026-12-24"
jmeno = "lab_m39_para_header_key"
rodina = "astrolab_lab"
co = "Paragraph-header key machine (w0 carries a p/t key for the paragraph body) tested on Currier B, together with the lexical separation of the first paragraph line and the root cause of P31."
otazka = "Does the initial character of a paragraph (p/f vs the rest) act as a key switching the vocabulary of the body, is the FIRST line lexically separate from the body, and what causes P31?"
mira = "Blind ODD -> EVEN gain of header_key -> BODY ME_col, within-folio shuffle of p/f-opened vs other paragraphs on five body features, FIRST vs BODY ME_col match rate, and q- on w0 stratified by -m at the end of the previous line."
nula = "Within-folio shuffle of p/f-opened vs other paragraphs, 200 times."
kontrola = "Calibration on PLANT_PARA_KEY passed: blind gain +527.6 mbit/word and within-folio shuffle 0/200 on all 5 body features, with 100 % round-trip on 100/100 paragraphs."
skript = "data/results/2026-12-24_lab_m39_para_header_key/machine.py"
verdikt = "partly"
vysledek = "The p/f key is refuted (blind gain -253.7 / -255.0 mbit, body features p = 67 to 172/200), while the FIRST line is confirmed as a separate lexical layer (FIRST <-> BODY 2.80 % ZL / 3.03 % IT against 4.66 % / 4.77 % within the body)."
fakta = ["I682"]
skripty = ["data/results/2026-12-24_lab_m39_para_header_key/machine.py"]
soubory = ["data/results/2026-12-24_lab_m39_para_header_key/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/neon2/2026-12-24_m39_para_header_key, lab code M39), author neon2, 24 Dec 2026. A measurement, not reviewed; no fact code.

- **Corpora:** Currier B ZL (`477` multi-line paragraphs) + IT (`475`).
- **Machine:** `M39ParaHeaderKeyWheel` (`w0` carries the key `p/t` for the paragraph body; 100 % round-trip, `100/100` paragraphs).
- **Calibration (`PLANT_PARA_KEY`):** blind `ODD -> EVEN` gain `header_key -> BODY ME_col` = **`+527.6 mbit/word`**; within-folio shuffle `0/200` on all 5 body features.

## Verdict on Currier B (ZL and IT alike)
1. **REFUTED - the initial character of a paragraph (`p/f` vs the rest) is NOT a key switching the vocabulary of the body (`lines 1..end`):**
   - Blind `ODD -> EVEN` gain `header_key -> BODY ME_col` = **`−253.7 / −255.0 mbit`**.
   - Within-folio shuffle of `p/f`-opened vs other paragraphs on the body (`lines 1..end`): `q-`, `ee`, `-aiin`, `-edy` all pure zero (`p = 67 to 172/200`; only a weak shift of `t/(k+t)` `−3.9 / −4.8 pp`, `p = 6 to 8/200`).
2. **CONFIRMED - the 1st line of the paragraph (`FIRST`) is a lexically separate layer from the body (`BODY`, purely interior words `w1..w_{-2}`):**
   - `BODY <-> BODY (same paragraph)`: **`4.66 %` ZL / `4.77 %` IT**.
   - `BODY <-> BODY (another paragraph of the same folio)`: **`3.82 %` ZL / `4.01 %` IT**.
   - **`FIRST <-> BODY (1st line vs body of the same paragraph)`**: only **`2.80 %` ZL / `3.03 %` IT** (`−1.0 pp` below other paragraphs of the same folio and `−1.8 pp` below its own body!).
3. **CAUSE OF `P31` - two independent, multiplicative blockers of `q-` on `w0` (`SECOND` × `-m`):**
   - `FIRST` ends in `-m` as often as `MIDDLE` (`19.1 % vs 20.2 %` ZL; `20.0 % vs 21.7 %` IT), so `P31` is NOT caused by `-m`.
   - `w0` is `q-` (ZL / IT): `3rd+ | !m` = **`19.9 / 20.5 %`** → `3rd+ | -m` = **`8.6 / 9.1 %`** → `SECOND | !m` = **`7.2 / 7.4 %`** → **`SECOND | -m` = `2.5 % (2/79)` / `3.7 % (3/81)`**! The body of the 2nd line (`w1..end`) has normal `q-` (`18.7 vs 18.2 %`).

## Forced condition going forward
The 1st line of the paragraph (`FIRST`) is not a cipher key for the body, but has a distinct lexical layer (`2.8 %` vs `4.7 %` in the body) and, independently of `-m`, blocks `q-` on `w0` of the following 2nd line (`7.2 %`, and together with `-m` down to `2.5 %`).

Review note (25 Dec 2026, wheel agent): the paragraph key from `p`/`f` is refuted with a calibrated plant, as in I642 and I631 in another form. "The first line is lexically separate" is most likely the known `p`/`f` of the first line (I255, I396) until `p` to `k` and `f` to `t` are folded. The `q` on the second line is recounted in I682.
