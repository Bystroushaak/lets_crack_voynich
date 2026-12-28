# Four copies of one sign: reconstructing the 4 x 17 layout from the text

```toml
datum = "2026-12-26"
jmeno = "lab_four_copies"
rodina = "astrolab_lab"
co = "Every stem (prefix + middle) sits in a cell (sign, quarter); the chain of signs is the letter chain and the ending of a word points to the quarter of the next one; exchange algorithm on ODD, bits per next stem on blind EVEN."
otazka = "Can the 4 x 17 layout be reconstructed from the text, and does B lose to the seam under it?"
mira = "Bits per next stem on blind EVEN for the models class 17, class 68, seam 4, seam 17 and 17 x 4, with sign / quarter purity in plants."
nula = "The seam models and the class models started the same way."
kontrola = "Plant: hidden-quarter Mealy writer, one Latin letter per word, ring 4 turns per line; round trip holds on every line; plants with 1 stem per cell (68) and 12 variants per cell (812)."
skript = "data/results/2026-12-26_lab_four_copies/machine.py"
verdikt = "open"
vysledek = "Unevaluable on B: the method finds the layout in its own plant only when each cell writes one stem (17 x 4 gives 5.088 bits against the seam 5.353), while at B's density the search fails (B ZL 17 x 4 6.883 against seam 6.700; B IT 6.916 against 6.731); the later correction says the wall is the solver."
fakta = []
skripty = ["data/results/2026-12-26_lab_four_copies/machine.py"]
soubory = ["data/results/2026-12-26_lab_four_copies/run.txt"]
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/opus_astrolab/2026-12-26_four_copies), author opus_astrolab, 26 Dec 2026. A measurement, not reviewed; no fact code. It imports `harness.py` and `probes.py` of `data/results/2026-12-24_astrolab_lab/`.

**Verdict: unevaluable on B.** The method finds the layout in its own plant only when each cell
writes one stem. At B's density the search fails (corrected in 2026-12-26_pieces: in a plant of the same density the true assignment
beats the seam by 0.33 b, so the power is there). B's loss of the 17 × 4 model
(+0.18 / +0.20 bits against the seam) therefore says nothing.

**Hypothesis:** every stem (prefix + middle) sits in a cell (sign, quarter). The chain of signs is
the letter chain, and the ending of a word points to the quarter of the next one:
`P(stem_b | a) = P(sign_b | sign_a) · P(quarter_b | ending_a) · P(stem_b | cell_b)`.
Exchange algorithm on ODD, bits per next stem on blind EVEN; every model starts the same way (quarters by the endings a stem stands after, signs by successors per quarter).

**Plant:** hidden-quarter Mealy writer, one Latin letter per word, ring 4 turns per line. Round trip holds on every line.

| bits / next stem (EVEN) | class 17 | class 68 | seam 4 | seam 17 | **17 × 4** | sign / quarter purity |
|---|---|---|---|---|---|---|
| plant, 1 stem per cell (68) | 5.525 | 5.545 | 5.361 | 5.353 | **5.088** | 0.70 / 0.98 |
| plant, 12 variants per cell (812) | 8.654 | 8.951 | 8.265 | 8.304 | **8.267** | 0.37 / 0.86 |
| B ZL | 6.806 | 6.943 | 6.720 | 6.700 | 6.883 | — |
| B IT | 6.819 | 6.962 | 6.716 | 6.731 | 6.916 | — |

Trap on the way: from a random start the exchange algorithm stalls (plant, sign purity 0.19–0.48). The
start from ending profiles finds the quarters at purity 1.0.

**Condition (corrected, see 2026-12-26_pieces):** at B's density the exchange search finds the quarters
(0.86) but not the signs (0.37); the true layout scores better than anything found. The wall is the
solver: aligning the 17 signs across the four quarters needs block moves, not single exchanges.
