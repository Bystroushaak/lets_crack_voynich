# `q` as the place the hand returns to after a word ending in `y` (f66r.51, I653)

```toml
datum = "2026-12-22"
jmeno = "clean_q_home"
rodina = "clean_extract"
co = "A model of the scribe's procedure: `q` stands on the wheel only in `qokar`, the place where the hand starts again; a word ending in `y` lifts it there, after another ending it goes on along the ring to an item starting with `o`; anchor f66r.51."
otazka = "Does `q` before `o` + a gallows follow the ending of the word before as this procedure says, and only before `ok` as the wheel says?"
mira = "Agreement of words of the form (q)o + gallows, not first in a line, with the rule; share of words with `q` by gallows and by the ending of the word before."
nula = "Words shuffled within a line (2,000 on f85r1 + f66r, 200 on the other B pages)."
kontrola = "Writes and reads its anchor 6 of 6; tests 29 of 29; the table by gallows recounted independently on box.sources by the wheel agent."
skript = "data/results/2026-12-22_clean_q_home/models/f66r_51_q_home.py"
verdikt = "no as a rule"
vysledek = "f85r1 + f66r 105 of 163 (64 %) vs 52 % shuffled; other B pages 4,203 of 6,190 (68 %) vs 53 %; breaks on f66r.54 and on `qot`, which the wheel lacks but half the t-words after y have."
fakta = ["I653"]
skripty = ["data/results/2026-12-22_clean_q_home/models/f66r_51_q_home.py", "data/results/2026-12-22_clean_q_home/counts_q_home.py", "data/results/2026-12-22_clean_q_home/tests/test_f66r_51_q_home.py"]
soubory = ["docs/f66r_51_model.md", "wheel.py", "writing.py", "data/wheel_items.tsv", "data/wheel_signs.tsv", "data/f85r1.tsv", "data/f66r.tsv"]
data_v_gitu = true
vyplneno = "22 Dec 2026"
```

From the small clean extract of this project, with its own copy of the wheel as it was when measured. The model runs from this folder (`python3 models/f66r_51_q_home.py`); `counts_q_home.py` reads the manuscript through `box.sources` and needs `PYTHONPATH=../../../scripts`. Write-up: [docs/f66r_51_model.md](docs/f66r_51_model.md).
