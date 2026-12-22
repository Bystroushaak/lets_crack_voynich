# A word ending in `dy` as the start of an item plus the marks `d y` (f85r1.22, I652)

```toml
datum = "2026-12-22"
jmeno = "clean_close_with_dy"
rodina = "clean_extract"
co = "A model of the scribe's procedure: a word ending in `dy` is the start of an item of ring 1, 3 or 4 (it may run into the next item) followed by the marks `d y` of ring 4; anchor f85r1.22 (`chedy … ychedy okedy`)."
otazka = "Does this procedure write the `dy` words of the two pages read by RemoteFox better than a wheel whose items are random words or dealt?"
mira = "Number of words ending in `dy` (longer than bare `dy`) the model can write."
nula = "2,000 wheels with every item of two or more signs replaced by a random equally long word of the other page; 2,000 wheels with dealt items."
kontrola = "The model writes and reads the three anchor words (round trip); tests 26 of 26."
skript = "data/results/2026-12-22_clean_close_with_dy/models/f85r1_22_close_with_dy.py"
verdikt = "no"
vysledek = "f85r1 26 of 100 dy-words, f66r 25 of 87; random-word wheels write more (28.9 and 29.9); dealt items 20.7 on f85r1 (5 of 2,000 reach 26) and 26.7 on f66r."
fakta = ["I652"]
skripty = ["data/results/2026-12-22_clean_close_with_dy/models/f85r1_22_close_with_dy.py", "data/results/2026-12-22_clean_close_with_dy/tests/test_f85r1_22_close_with_dy.py"]
soubory = ["docs/f85r1_22_model.md", "wheel.py", "writing.py", "data/wheel_items.tsv", "data/wheel_signs.tsv", "data/f85r1.tsv", "data/f66r.tsv"]
data_v_gitu = true
vyplneno = "22 Dec 2026"
```

From the small clean extract of this project; it carries its own copy of the wheel (`wheel.py`, `data/`) as it was when measured. Run from this folder: `python3 models/f85r1_22_close_with_dy.py`. Write-up: [docs/f85r1_22_model.md](docs/f85r1_22_model.md).
