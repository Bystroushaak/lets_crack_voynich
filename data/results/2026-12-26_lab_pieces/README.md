# Pieces: four copies with the stem cut into front + middle (direction 1)

```toml
datum = "2026-12-26"
jmeno = "lab_pieces"
rodina = "astrolab_lab"
co = "Beak on sign s in quarter q (q pointed to by the previous ending, 0 at line start); front from ring F (24) at (s + 7q) mod 24, middle from ring M (34) at (2s + j) mod 34, ending e[(17q + s + r) mod 68]; 692 stems, 23145 words, B's density."
otazka = "If the four-copy layout is read with the stem cut into front + middle, can a search recover it at B's density, and does B score better than the seam?"
mira = "Bits per next stem on blind EVEN, top 600 stems of ODD, for the seam, the 17x4 stem, the 17x4 pieces, carrier P and carrier M models; sign / quarter purity on the plant."
nula = "A null text for B ZL and IT (seam 4 6.972 / 7.034)."
kontrola = "Round trip on every line; `truth_check.py`: fitted from the true assignment the pieces model stays there (0.96 / 0.96, train 8.064 vs 8.479 from the smart start); in the plant the true assignment beats the seam by 0.33 b."
skript = "data/results/2026-12-26_lab_pieces/machine.py"
verdikt = "open"
vysledek = "Unevaluable on B: in the plant no search recovers the truth (17x4 pieces 8.571 against truth 7.940 and seam 8.274) although the truth beats the seam by 0.33 b; B ZL has seam 6.735, 17x4 stem 6.884, 17x4 pieces 7.950 and carrier M 6.885 against a null 7.126, so nothing is seen."
fakta = []
skripty = ["data/results/2026-12-26_lab_pieces/machine.py", "data/results/2026-12-26_lab_pieces/truth_check.py"]
soubory = ["data/results/2026-12-26_lab_pieces/run.txt", "data/results/2026-12-26_lab_pieces/truth_check.txt"]
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/opus_astrolab/2026-12-26_pieces), author opus_astrolab, 26 Dec 2026. A measurement, not reviewed; no fact code. It imports `harness.py` and `probes.py` of `data/results/2026-12-24_astrolab_lab/`. It loads code of `2026-12-26_lab_four_copies`.

Machine (`machine.py`): beak on sign s in quarter q (q pointed to by the previous ending, 0 at line start).
Front from ring F (24) at (s + 7q) mod 24, all 17 distinct inside a quarter; middle from ring M (34)
at (2s + j) mod 34, j = ring turn (Zipf 0..11). Ending e[(17q + s + r) mod 68]. Round trip on every line.
692 stems, 23145 words: B's density. Scored in bits per next stem on blind EVEN, top 600 stems of ODD.

| text | seam 4 | 17x4 stem | 17x4 pieces | carrier P | carrier M | truth |
|---|---|---|---|---|---|---|
| plant | 8.274 | 8.395 | 8.571 | 8.422 | 8.431 | **7.940** |
| B ZL / null | 6.735 / 6.972 | 6.884 / 7.152 | 7.950 / 8.263 | — | 6.885 / 7.126 | — |
| B IT / null | 6.720 / 7.034 | 6.921 / 7.236 | 8.022 / 8.390 | — | 6.884 / 7.149 | — |

Sign / quarter purity on the plant: 17x4 stem 0.28 / 0.85, pieces 0.39 / 0.70, carrier P 0.44 / 0.78.
`truth_check.py`: fitted from the true assignment the pieces model stays there (0.96 / 0.96, train 8.064
vs 8.479 from the smart start). Carrier = all stems sharing (quarter, piece) move between signs together.

Verdict: **unevaluable on B.** The plant is not recovered by any search, but its true assignment beats the
seam by 0.33 b: the power is in a text of B's size, the search does not reach it.
**Correction to four_copies (#250):** "no power at B's density" is wrong; the v12 plant's truth was never
scored there. It is a search failure, the same as here.

Where the search breaks: (1) quarters from the ending profile are only 0.78 pure with 692 stems (0.98 with
68); (2) with right quarters, the signs of the four quarters still have to be aligned, a permutation of
17 per quarter that single exchange moves cannot make.
On B the prefix P has 7 values (13102 of 23145 empty): it cannot carry 17 signs, only the seam state.
Carrier M loses to the seam on B exactly as on the null (−0.15 both), so nothing is seen, and with the
plant failing that says nothing.
Next: a solver with block moves (permute the 17 labels of one quarter by Hungarian against the other three,
plus quarter swaps), calibrated on this plant until truth is reached; only then B with carrier M.
