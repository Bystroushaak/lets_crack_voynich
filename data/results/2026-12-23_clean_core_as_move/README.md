# A letter as a move of the wheel, the word core as the place (I671)

```toml
datum = "2026-12-23"
jmeno = "clean_core_as_move"
rodina = "clean_extract"
co = "A model where a letter moves the wheel over 17 places and the core of a word (the word without qo, o or y before the gallows) is the place it stands; three predictions tested in Currier B: core to next core, the rest of the core beside the last signs, and the flow of cores around the wheel."
otazka = "Does the text carry the traces of letter-as-move, and are they more than the seam between words leaves?"
mira = "Bits of the next core given the core over words shuffled within the line; rest of the core given the last one or two signs; flow of cores around the wheel."
nula = "Words shuffled within the line (100); randomly turned lines (1,000); texts with only a last-sign seam; planted Latin with manuscript cores."
kontrola = "Items 1 and 2 recounted on box.sources by the wheel agent on ZL and IT, fitting to three places; the model, the plant and the seam-only texts not rerun there."
skript = "data/results/2026-12-23_clean_core_as_move/counts_core_as_move.py"
verdikt = "undecided"
vysledek = "core to next core +0.076 bit (IT +0.065), one apart +0.005; rest of the core beside the last sign +0.033, beside the last two +0.015; core flow 2.11 vs 0.72 for turned lines, but seam-only texts give 2.33 (72 of 96 reach 2.11)."
fakta = ["I671"]
skripty = ["data/results/2026-12-23_clean_core_as_move/counts_core_as_move.py", "data/results/2026-12-23_clean_core_as_move/models/core_as_move.py"]
soubory = ["docs/core_as_move.md", "wheel.py", "writing.py", "data/"]
data_v_gitu = true
vyplneno = "23 Dec 2026"
```

From the small clean extract of this project; one attribution in the write-up was reworded here to separate RemoteFox's words from the agent's paraphrase. `counts_core_as_move.py` reads the manuscript through `box.sources` and needs `PYTHONPATH=../../../scripts`. Write-up: [docs/core_as_move.md](docs/core_as_move.md).
