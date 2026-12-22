# The level of `q` is shared by the two sides of a leaf (I660 and I661)

```toml
datum = "2026-12-23"
jmeno = "clean_q_pages"
rodina = "clean_extract"
co = "The page level of `q` (share of `q` in Currier B words of the form (q)o + gallows minus the share expected from the ending of the word before and the gallows) compared between the two sides of a leaf, facing pages and the two leaves of a sheet, in f75–f84 and f103–f116 separately; and whether it acts before `k` and `t` alike and goes with the share of `ot`."
otazka = "Which pages share their level of `q`, and is a low level a sign that the hand takes starts from rings 3 and 4?"
mira = "Mean absolute difference of the page level between paired pages; correlation of the level in `ok` with the level in `ot` and with the share of `ot`."
nula = "5,000 shuffles of pages within the section."
kontrola = "Recounted on box.sources by the wheel agent with independent code on ZL and IT; facing pages as a check against a smooth trend along today's order of pages."
skript = "data/results/2026-12-23_clean_q_pages/counts_q_pages.py"
verdikt = "the leaf: holds as a description; rings 3 and 4: no"
vysledek = "two sides of a leaf 0.053 to 0.058 against 0.151 to 0.164 shuffled in f75–f84 (0 of 5,000) and 0.091 to 0.095 against 0.136 in f103–f116 (162 to 243 of 5,000); facing pages not closer than chance; the level in ok and in ot correlate +0.78 / +0.76; the level does not go with the share of ot."
fakta = ["I660", "I661"]
skripty = ["data/results/2026-12-23_clean_q_pages/counts_q_pages.py"]
soubory = ["docs/f66r_54_joint.md", "counts_q_joint.py", "counts_q_memory.py", "models/f66r_51_q_home.py", "models/f66r_54_broken_joint.py", "wheel.py", "writing.py", "data/"]
data_v_gitu = true
vyplneno = "23 Dec 2026"
```

From the small clean extract of this project. `counts_q_pages.py` reads the manuscript through `box.sources` and needs `PYTHONPATH=../../../scripts`. Write-up: section "What the page changes" in [docs/f66r_54_joint.md](docs/f66r_54_joint.md).
