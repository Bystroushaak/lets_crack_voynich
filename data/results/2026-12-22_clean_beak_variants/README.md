# Three more forms of the four beaks on the drawn angles (f85r1 and f66r, I655)

```toml
datum = "2026-12-22"
jmeno = "clean_beak_variants"
rodina = "clean_extract"
co = "Pieces of a word taken at fixed distances, one under each beak on the drawn angles, in three forms: (a) the first `q` and the last `dy` as marks no beak writes; (b) one setting writes the end of a word and the start and middle of the next; (c) three letters per word, the disc set before each piece, each beak seeing only its quarter of one ring, the same for the page."
otazka = "Does any form write f85r1 and f66r better than a wheel with items dealt among places of equal length?"
mira = "Share of words written at the best setting per line (per page in c), a word repeated in a line counted once."
nula = "60 wheels with items dealt among equal-length places; 60 shuffles of words between the lines of a page."
kontrola = "Writer and reader with a round trip; tests 44 of 44. The 60-draw runs are the extract's, not rerun here."
skript = "data/results/2026-12-22_clean_beak_variants/models/f66r_51_beak_variants.py"
verdikt = "no"
vysledek = "whole word 0.213 vs 0.209 dealt; a 0.267 vs 0.273; b 0.245 vs 0.244; c 0.177 vs 0.210, the drawn wheel below every one of 60 dealt wheels, cause untested."
fakta = ["I655"]
skripty = ["data/results/2026-12-22_clean_beak_variants/models/f66r_51_beak_variants.py", "data/results/2026-12-22_clean_beak_variants/tests/test_f66r_51_beak_variants.py"]
soubory = ["docs/f66r_51_four_beaks.md", "models/f66r_51_four_beaks.py", "wheel.py", "writing.py", "data/wheel_items.tsv", "data/wheel_signs.tsv", "data/f85r1.tsv", "data/f66r.tsv"]
data_v_gitu = true
vyplneno = "22 Dec 2026"
```

From the small clean extract of this project, with its own copy of the wheel as it was when measured. Run from this folder: `python3 models/f66r_51_beak_variants.py`. Write-up (extended four-beaks document): [docs/f66r_51_four_beaks.md](docs/f66r_51_four_beaks.md).
