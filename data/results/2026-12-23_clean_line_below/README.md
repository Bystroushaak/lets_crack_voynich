# The first sign of a line avoids the first sign above it, only at the margin (I670)

```toml
datum = "2026-12-23"
jmeno = "clean_line_below"
rodina = "clean_extract"
co = "Pairs of lines one under the other inside a paragraph of Currier B (without the first line): how often the first sign of a word repeats the first sign of the word at the same place in the line above; and a model where the first sign of a line is a step along the row of seventeen from the first sign above."
otazka = "Does the left margin carry a dependency between lines, and is it a step along the row?"
mira = "Same first sign at the line start and at words 2, 4 and last; irregularity of the steps along the row."
nula = "Lines dealt within the page (1,000); other orders of the row (2,000); planted Latin."
kontrola = "The per-sign table and the per-word counts recounted on box.sources by the wheel agent on ZL and IT; the model not rerun here. One interpretive line of the write-up was reworded here (a habit of the eye or of the scribe is set aside under the project axiom)."
skript = "data/results/2026-12-23_clean_line_below/counts_line_below.py"
verdikt = "a description that holds; the step along the row: no"
vysledek = "160 same first signs of 1,510 against 260 with lines dealt within the page (0 of 1,000; IT 161 of 1,490 against 258); q, o, d, y avoid each other, s does not; the step model 21.5 against 25.2 in other row orders (1,453 of 2,000)."
fakta = ["I670"]
skripty = ["data/results/2026-12-23_clean_line_below/counts_line_below.py", "data/results/2026-12-23_clean_line_below/models/f85r1_19_line_below.py"]
soubory = ["docs/line_below.md", "docs/margin.md", "counts_margin.py", "wheel.py", "writing.py", "data/"]
data_v_gitu = true
vyplneno = "23 Dec 2026"
```

From the small clean extract of this project. `counts_line_below.py` reads the manuscript through `box.sources` and needs `PYTHONPATH=../../../scripts`. Write-up: [docs/line_below.md](docs/line_below.md).

Addendum, same day: [docs/margin.md](docs/margin.md) compares the line start with the restart behind a drawing on the same pairs of lines (`counts_margin.py`).
