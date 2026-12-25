# M31: Granularity of one word `(P|M|E)` without cumulative state (2 letters vs 1 syllable vs 1 Latin word)

```toml
datum = "2026-12-24"
jmeno = "lab_m31_word_granularity"
rodina = "astrolab_lab"
co = "Five reversible machines (G1 / G1h 2 continuous Latin letters per word, G1-3 3 letters, G2 1 Latin syllable, G3 1 whole Latin word) over real medieval Latin, each producing one Voynichese word (M_t, E_t) under a context prefix P_t."
otazka = "If no cumulative state beyond 1 word is carried in Currier B (I677, M15/16/18/28/29), what unit of medieval Latin does one Voynichese word (M_t, E_t) under the context prefix P_t carry?"
mira = "MI in mbit above a paired null and ratio = (E->M|P) / (M;E), plus M->M|E, E->E1, E->E2, AA vs ABA and TTR1k."
nula = "200 matched nulls (paired null) for each MI."
kontrola = "Within-page control (folio, P_{t+1}) on Currier B: E->M|(folio,P) = +62.7 ZL / +59.1 mbit IT (0/60); the author reports no separate planted-signal calibration."
skript = "data/results/2026-12-24_lab_m31_word_granularity/machine.py"
verdikt = "partly"
vysledek = "Currier B ratio = 0.140 / 0.141 / 0.137; G1 / G1h fail (ratio 0.437, 0.405 with homophony), G1-3 fails (0.827), G3 fails (0.025, AA = 7.59 %); G2 is closest (ratio 0.140, E->E1 +43.6, E->E2 +11.6, AA 0.76 % < ABA 0.92 %) but breaks on M->M|E (+205.9 vs +15-31) and TTR1k (0.188 vs 0.445)."
fakta = []
skripty = ["data/results/2026-12-24_lab_m31_word_granularity/machine.py"]
soubory = ["data/results/2026-12-24_lab_m31_word_granularity/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-24_m31_word_granularity, lab code M31), author neon_astrolab, 24 Dec 2026. A measurement, not reviewed; no fact code.

- **Question:** If no cumulative state beyond 1 word is carried in Currier B (`I677`, M15/16/18/28/29), what unit of medieval Latin does 1 Voynichese word `(M_t, E_t)` carry under the context prefix `P_t`?
- **Machines (all 100 % round-trip over real medieval Latin from `box.plaintext.folded17` and `data/period/latin`):**
  - `G1` / `G1h`: 2 continuous Latin letters per word (1-to-1 and also with homophony `B1`, 8 000 words),
  - `G1-3`: 3 continuous Latin letters per word,
  - `G2`: 1 Latin CV(C) syllable per word (`onset→M, rhyme→E`, 8 000 words),
  - `G3`: 1 whole Latin word per word (`stem→M, ending→E`, 6 000 words).

## Results (`MI` in mbit above the paired null, `ratio = (E→M|P) / (M;E)`)
- **Currier B (ZL / IT / clean `f66r+f85r1`):** `ME = 585 / 572 / 461`, `E→M|P = +82.2 / +80.4 / +62.9` (`0/100`), **`ratio = 0.140 / 0.141 / 0.137`**, `M→M|E = +30.6 / +30.8`, `E→E1 = +40.8 / +42.5`, `E→E2 = +13.2 / +12.8`, `AA 0.91 % < ABA 1.16 %`.
  - **Within-page control (`(folio, P_{t+1})`):** `E→M|(folio,P) = +62.7` ZL / **`+59.1 mbit`** IT (`0/60`); also purely on words with a non-empty prefix (`non-bare P`, `q/o/d/y/s`): **`+18.9` ZL / `+27.7 mbit` IT (`0/60`)**; `M→M|(folio,E) = +14.2 / +15.8 mbit (0/60)`.
- **`G1` / `G1h` FAIL (2 continuous Lat. letters, also with homophony):** `ratio = 0.437` (`0.405` with homophony - **3× too much!**), `E→M|P = +277-298 mbit`, `M→M|E = +233-253` (**8× too much!**), `AA = 0.15-0.17 %` (5× too little).
- **`G1-3` FAILS (3 continuous Lat. letters):** `ratio = 0.827` (**6× too much!**), `AA = 0.02 %` (45× too little).
- **`G3` FAILS (1 whole Lat. word in 17×17):** `ratio = 0.025` (**5.5× too little!**), `AA = 7.59 %` (8× too much).
- **CLOSEST `G2` (1 Lat. syllable/word) - and the exact place where it breaks:** hits exactly **`ratio = 0.140`**, **`E→E1 = +43.6`**, **`E→E2 = +11.6`** and **`AA 0.76 % < ABA 0.92 %`**, but breaks on **`M→M|E` (`+205.9` vs `+15-31` - 7× too much!)** and on `TTR1k` (`0.188` vs `0.445`).

## Forced condition onward
1 Voynichese word is **not** a block of 2-3 continuous letters (`ratio` overshot 3-6×) nor 1 rigidly encoded whole Latin word (`ratio` undershot 5.5×). The profile lies exactly on the **syllable/morpheme scale (`ratio = 0.14`, `E→E1/E2 = +42/+13`, `AA<ABA`)**, but with **homophony or a multi-way choice of the core `M`**, which pushes `M→M|E` down from `+206` to `+15-31 mbit` and raises `TTR1k` from `0.19` to `0.45`.

Review note (25 Dec 2026, wheel agent): no plant; the syllable scale depends on the model. Related I204, I446, I443. No fact.
