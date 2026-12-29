# One beak of the row set to the letter, three beaks copy one word (f85r1 and f66r, I654)

```toml
date = "2026-12-22"
name = "clean_four_beaks"
family = "clean_extract"
what = "A model after an idea of RemoteFox (22 Dec 2026, paraphrased by the agent): ring 2 is turned so that one beak points at the cleartext letter; the three other beaks write the start, middle and end of the items under them on rings 1, 3 and 4 as one word. Fixed beak roles, one fixed cut of every item and rings at rest for a whole line are the agent's additions."
question = "With the best setting per line, does this write more words of f85r1 and f66r than a wheel with dealt items or lines shuffled within the page?"
measure = "Words of 67 lines (634 words) written at the best setting per line, in four variants (same quarter, next quarter per word, any quarter, same quarter with a repeated word counted once)."
null = "Items dealt among places of equal length (200); words shuffled among the lines of the page (200)."
control = "Writer and reader with a round trip; tests 39 of 39. A first control (free dealing, 1 of 300) measured the make-up of the wheel, not the order of items, and was replaced by dealing among equal-length places."
script = "data/results/2026-12-22_clean_four_beaks/models/f66r_51_four_beaks.py"
verdict = "no"
result = "same quarter 158 of 634 vs 151.6 dealt (16 of 200) and 149.1 shuffled; any quarter 189 vs 183.3 and 183.2; next quarter at chance; 318 of 634 words are written at no setting."
facts = ["I654"]
scripts = ["data/results/2026-12-22_clean_four_beaks/models/f66r_51_four_beaks.py", "data/results/2026-12-22_clean_four_beaks/tests/test_f66r_51_four_beaks.py"]
files = ["docs/f66r_51_four_beaks.md", "wheel.py", "writing.py", "data/wheel_items.tsv", "data/wheel_signs.tsv", "data/f85r1.tsv", "data/f66r.tsv"]
data_in_git = true
filled = "22 Dec 2026"
```

From the small clean extract of this project, with its own copy of the wheel as it was when measured. Run from this folder: `python3 models/f66r_51_four_beaks.py`. Write-up: [docs/f66r_51_four_beaks.md](docs/f66r_51_four_beaks.md).
