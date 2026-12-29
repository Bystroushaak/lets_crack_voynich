# Are the cores after each word ending the same letters counted from another place? (I672)

```toml
date = "2026-12-23"
name = "clean_same_letters"
family = "clean_extract"
what = "Following I671: under the model of a letter as a move of the wheel, the cores after each word ending should be the same letters counted from a different place; the ratio of each next core against its usual frequency and the irregularity of the next core per ending, against planted Latin."
question = "Do the cores after each ending stay within what a letter-as-move model with Latin allows?"
measure = "Ratio of the next core after an ending to its usual frequency; irregularity of the next core per ending."
null = "Words dealt within the line (200); planted Latin as the ceiling (2.03x)."
control = "Ratios recounted on box.sources by the wheel agent on ZL and IT, with the pairs above the ceiling taken apart; the model, the plant and the irregularity not rerun there."
script = "data/results/2026-12-23_clean_same_letters/counts_same_letters.py"
verdict = "undecided"
result = "five of eight endings behave as the model allows; -y is more irregular than planted Latin (0.14 vs at most 0.11); aiin after -r and -s stands 4.7x and 4.8x more often than usual, largely from split words (s aiin, or aiin, r aiin)."
facts = ["I672"]
scripts = ["data/results/2026-12-23_clean_same_letters/counts_same_letters.py"]
files = ["docs/same_letters.md", "counts_turning.py", "counts_core_as_move.py", "models/core_as_move.py", "models/f66r_54_turning_disc.py", "wheel.py", "writing.py", "data/"]
data_in_git = true
filled = "23 Dec 2026"
```

From the small clean extract of this project. `counts_same_letters.py` reads the manuscript through `box.sources` and needs `PYTHONPATH=../../../scripts`. Write-up: [docs/same_letters.md](docs/same_letters.md).
