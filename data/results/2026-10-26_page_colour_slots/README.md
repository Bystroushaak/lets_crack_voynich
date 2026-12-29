# 2026-10-26 page_colour_slots

```toml
name = "page_colour_slots"
date = 2026-10-26
datum_zdroj = "git: commit 9616e679, which added the oldest file"
family = ""
what = "Where the page colour lives: frame or core (I201)"
question = "Where in the word does the colour of the page live: in the frame (start + end) or in the core?"
measure = "word_order_operations.page_colour, imported unchanged, on the text with every word replaced by one of its parts (whole / start / end / frame / core); the measure picks the three commonest units of that part. Null of the place the same number of units per word picked at random places of the word (RANDOM_SPLITS draws): \"rnd frame\" has as many units as the frame, \"rnd core\" as the core. A colour spread evenly over the word gives frame = rnd frame and core = rnd core; a colour in the frame gives frame > rnd frame and core < rnd core, a colour in the core the opposite. The excess frame - rnd frame and core - rnd core is the verdict. Null of the page the manuscript's words dealt across the hand (…"
null = "not written"
control = "not written"
script = "scripts/analysis/stranka/page_colour_slots.py"
scripts = ["scripts/analysis/stranka/page_colour_slots.py"]
commit = "9616e679"
verdict = "holds"
result = "holds, the page changes the core outside the path through the frame. Colour lies in the frame and in the core in all hands; after shuffling the cores between words with the same front frame only 0.20 to 0.26 of the core colour remains, exactly as much as the channel front frame ↔ core carries (0.18 bit). The page chooses mainly whether the gallows is bare or with `e`, and how many `e`. The hands differ: hand 1 front frame and core, hand 2 core, hand 3 back frame. · I201: The page colour lies in the frame and in the core of the word; the page changes the core outside the path through the frame; whether as a setting or as the vocabulary of the page, the test does not distinguish (split `lamac_ramstav` (front frame / gallows with runs of `e` / back frame), page null of 20 draws with gate 3× spread: whole colour z +27 to +43; frame excess +0.042 / +0.022 / +0.034, core +0.047 / +0.048 / +0.019; cores shuffled between words with the same front frame across hands: core colour 0.131 → 0.034, 0.117 → 0.026, 0.112 → 0.023 (0.20 to 0.26 remains, as much as the channel front frame ↔ core of 0.18 bit carries); checks: a setting in the frame with a core depending on the frame holds 0.85 / 0.82, a setting of the core 0.08 / 0.07; the hands differ: hand 1 front frame + core (0.135 / 0.132), hand 2 core (0.118), hand 3 back frame (0.162 against front 0.082; I57); the page chooses mainly bare gallows against gallows with `e` and the count of `e`: cores `k` (hand 2 0.153; f40r 0.36 / f31r 0.01), `ke`, `kee`, `eee`, `ee`)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Where the page colour lives: frame or core (I201); docs/fakta/fakta.toml I201"
facts = ["I201"]
files = ["page_colour_slots_run.txt"]
data_in_git = true
filled = "auto"
```

Where the page colour lives: frame or core (I201)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [page_colour_slots_run.txt](page_colour_slots_run.txt).
