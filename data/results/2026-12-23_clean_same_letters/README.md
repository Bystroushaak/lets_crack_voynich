# Are the cores after each word ending the same letters counted from another place? (I672)

```toml
datum = "2026-12-23"
jmeno = "clean_same_letters"
rodina = "clean_extract"
co = "Following I671: under the model of a letter as a move of the wheel, the cores after each word ending should be the same letters counted from a different place; the ratio of each next core against its usual frequency and the irregularity of the next core per ending, against planted Latin."
otazka = "Do the cores after each ending stay within what a letter-as-move model with Latin allows?"
mira = "Ratio of the next core after an ending to its usual frequency; irregularity of the next core per ending."
nula = "Words dealt within the line (200); planted Latin as the ceiling (2.03x)."
kontrola = "Ratios recounted on box.sources by the wheel agent on ZL and IT, with the pairs above the ceiling taken apart; the model, the plant and the irregularity not rerun there."
skript = "data/results/2026-12-23_clean_same_letters/counts_same_letters.py"
verdikt = "undecided"
vysledek = "five of eight endings behave as the model allows; -y is more irregular than planted Latin (0.14 vs at most 0.11); aiin after -r and -s stands 4.7x and 4.8x more often than usual, largely from split words (s aiin, or aiin, r aiin)."
fakta = ["I672"]
skripty = ["data/results/2026-12-23_clean_same_letters/counts_same_letters.py"]
soubory = ["docs/same_letters.md", "counts_turning.py", "counts_core_as_move.py", "models/core_as_move.py", "models/f66r_54_turning_disc.py", "wheel.py", "writing.py", "data/"]
data_v_gitu = true
vyplneno = "23 Dec 2026"
```

From the small clean extract of this project. `counts_same_letters.py` reads the manuscript through `box.sources` and needs `PYTHONPATH=../../../scripts`. Write-up: [docs/same_letters.md](docs/same_letters.md).
