# A broken joint sends the hand to `qokar`; what is left of the choice of `q` (f66r.54, I658 and I659)

```toml
datum = "2026-12-22"
jmeno = "clean_q_joint"
rodina = "clean_extract"
co = "A model where the hand stands after the item whose end matches the end of the written word longest, reads on if the next item starts with `o` and otherwise jumps to `qokar` (anchors f66r.54, f66r.51); and a decomposition of the choice of `q` in Currier B words of the form (q)o + gallows into bits explained by the word before, the gallows, the place in the line and the page."
otazka = "Does the joint of the wheel decide `q`, and how much of the choice of `q` is left after the known factors?"
mira = "Share of words with `q` right under the model; bits per word of the choice of `q`, cross-validated by words, for nested additive models."
nula = "Wheels with items dealt among places of equal length (2,000 on f85r1 + f66r, 1,000 on the other B pages); the plain rule q after y."
kontrola = "Writer and reader with a round trip; tests 54 of 54. The decomposition recounted on box.sources by the wheel agent (entropy from the table, without cross-validation); the model not rerun here."
skript = "data/results/2026-12-22_clean_q_joint/models/f66r_54_broken_joint.py"
verdikt = "model: no; decomposition: a description"
vysledek = "broken_joint writes f66r.51 7 of 7 and f66r.54 4 of 5 but stays below q after y (0.575 vs 0.679 on the other B pages); of one bit of the choice of q the ending before and the gallows explain 0.15 bit and the page 0.05 more, the share of q after y and after the a family moving together with the page."
fakta = ["I658", "I659"]
skripty = ["data/results/2026-12-22_clean_q_joint/models/f66r_54_broken_joint.py", "data/results/2026-12-22_clean_q_joint/counts_q_joint.py", "data/results/2026-12-22_clean_q_joint/counts_q_choice.py", "data/results/2026-12-22_clean_q_joint/tests/test_f66r_54_broken_joint.py"]
soubory = ["docs/f66r_54_joint.md", "counts_q_memory.py", "models/f66r_51_q_home.py", "wheel.py", "writing.py", "data/wheel_items.tsv", "data/wheel_signs.tsv", "data/f85r1.tsv", "data/f66r.tsv"]
data_v_gitu = true
vyplneno = "22 Dec 2026"
```

From the small clean extract of this project, with its own copy of the wheel as it was when measured. The model runs from this folder (`python3 models/f66r_54_broken_joint.py`); the `counts_*.py` scripts read the manuscript through `box.sources` and need `PYTHONPATH=../../../scripts`. Write-up: [docs/f66r_54_joint.md](docs/f66r_54_joint.md).
