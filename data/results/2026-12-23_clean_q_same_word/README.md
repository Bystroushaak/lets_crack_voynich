# The same word before does not give the same `q` (I662)

```toml
datum = "2026-12-23"
jmeno = "clean_q_same_word"
rodina = "clean_extract"
co = "Pairs of the word before and a word of the form (q)o + gallows that repeat on one page of Currier B: does the same pair always get or always lack `q`?"
otazka = "Is `q` a function of the page (leaf), the word before and the word itself?"
mira = "Repeated pairs that come out both ways; agreement of the choice of `q` for pairs of places on one leaf."
nula = "`q` dealt within the leaf, keeping the last mark of the word before and the gallows (1,000)."
kontrola = "Count of repeated pairs recounted by the wheel agent on box.sources on ZL and IT, cited examples checked in both transcriptions; the agreement table not rerun there."
skript = "data/results/2026-12-23_clean_q_same_word/counts_q_same_word.py"
verdikt = "no"
vysledek = "49 of 166 repeated pairs come out both ways on one page (IT 53 of 170); agreement for the same word before and the same word 0.729 against 0.668 with q dealt within the leaf."
fakta = ["I662"]
skripty = ["data/results/2026-12-23_clean_q_same_word/counts_q_same_word.py"]
soubory = ["docs/f66r_54_joint.md", "counts_q_joint.py", "counts_q_memory.py", "models/f66r_51_q_home.py", "models/f66r_54_broken_joint.py", "wheel.py", "writing.py", "data/"]
data_v_gitu = true
vyplneno = "23 Dec 2026"
```

From the small clean extract of this project; one sentence of the write-up was reworded here to say only what is measured. `counts_q_same_word.py` reads the manuscript through `box.sources` and needs `PYTHONPATH=../../../scripts`. Write-up: section "The same word before does not give the same choice" in [docs/f66r_54_joint.md](docs/f66r_54_joint.md).
