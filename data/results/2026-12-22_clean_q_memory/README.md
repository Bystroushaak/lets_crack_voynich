# `q` remembers one word; a finger passing `q` on ring 1 (f66r.54, I656 and I657)

```toml
datum = "2026-12-22"
jmeno = "clean_q_memory"
rodina = "clean_extract"
co = "Two measurements on words of the form (q)o + gallows in Currier B: how far back and forward the ending of a word acts on `q`, and a model where the finger on the last written sign moves along ring 1 to the start of the next word and the word gets `q` if the finger passes the only `q` (anchor f66r.54)."
otazka = "Does the ending of a word act on `q` beyond the next word, and does a finger passing `q` on ring 1 explain where `q` stands?"
mira = "Difference in the share of `q` when the word at distance d ends in `y` against the `a` family, within the same gallows and the same ending just before; share of words with `q` right under the model."
nula = "Words shuffled within a line (memory); wheels with dealt items (500 on f85r1 + f66r, 200 on the other B pages) and the plain rule q after y (model)."
kontrola = "Memory recounted independently on box.sources by the wheel agent on ZL and IT; model with writer, reader and round trip, tests 48 of 48; model runs not rerun here."
skript = "data/results/2026-12-22_clean_q_memory/counts_q_memory.py"
verdikt = "memory: a description that holds; passing_q: no"
vysledek = "the y ending raises q only in the next word (+0.39 / +0.40), at 2 to 4 words and backwards at most +0.03, and does not choose the gallows; passing_q does not write its anchor and stays below the plain rule (0.45 vs 0.64 to 0.68)."
fakta = ["I656", "I657"]
skripty = ["data/results/2026-12-22_clean_q_memory/counts_q_memory.py", "data/results/2026-12-22_clean_q_memory/models/f66r_54_passing_q.py", "data/results/2026-12-22_clean_q_memory/tests/test_f66r_54_passing_q.py"]
soubory = ["docs/f66r_54_model.md", "wheel.py", "writing.py", "data/wheel_items.tsv", "data/wheel_signs.tsv", "data/f85r1.tsv", "data/f66r.tsv"]
data_v_gitu = true
vyplneno = "22 Dec 2026"
```

From the small clean extract of this project, with its own copy of the wheel as it was when measured. The model runs from this folder (`python3 models/f66r_54_passing_q.py`); `counts_q_memory.py` reads the manuscript through `box.sources` and needs `PYTHONPATH=../../../scripts`. Write-up: [docs/f66r_54_model.md](docs/f66r_54_model.md).
