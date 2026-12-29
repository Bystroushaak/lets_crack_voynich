# 2026-10-25 wheel_letter_turn_counter

```toml
name = "wheel_letter_turn_counter"
date = 2026-10-25
datum_zdroj = "git: commit fc5cf1b5, which added the oldest file"
family = "wheel_letter_turn"
what = "Wheel turned after every letter, generators without cracking (I189)"
question = "The wheel of f57v turned after every letter (RemoteFox's theory otoceni_po_pismenu; I188: the wheel's unit inventory covers 98 to 99 % of the manuscript's units while the programs of I140 that turn once a page or word write only 0.11 to 0.18, so if the wheel writes the text it writes it by units, one unit a letter, the wheel turned between letters). Two machines, generators only (no breaking): does a text written by them hold the manuscript's blocks at all?"
measure = "not written"
null = "not written"
control = "of the path (controller 25 Oct: without it \"0 of n\" cannot be told from thresholds the reading path never reaches): (a) hand 2 written back through the writer and the reader (frame copy, core copied: the ceiling), (b) hand 2 with its words shuffled over the text, through the same path; both must hold everything."
script = "scripts/analysis/kolo/wheel_letter_turn.py"
scripts = ["scripts/analysis/kolo/wheel_letter_turn.py"]
commit = "fc5cf1b5"
verdict = "no"
result = "no. Letter machine: 0 of 13,824 texts hold the blocks of the manuscript (`qok` at the beginning, `dy` and `ody` at the end, `daiin` as a whole word) together with the entropy within the word; without a frame it loses `qok`, `dy`, `ody` and `daiin` (Vigenère and in general), with a frame from the core it holds the frame blocks only by copying and H(unit | before) never falls below 2.81 (hands 2.25 to 2.40); variant `oneafter` weak. The counter holds blocks, H and I in 13,809 of 36,864 texts, but has 9 to 25 core types per 1,000 cores against 58.5 to 86.0 for the hands: no for the alphabet of cores gallows × `e`. A frame from the seam or from the place holds the blocks. · I189: Wheel turned after every letter (letter machine: letter → unit of the ring behind the cut, turn by a step or by the beak, reset at page / line / word; machine with a counter: gallows by letter, run of `e` by turn): the text with the word structure of the manuscript cannot be written (letter machine: 0 of 13,824 texts hold the blocks of the manuscript (`qok` at the beginning, `dy`/`ody` at the end, `daiin` the whole word) together with H and I within the word; without a frame it loses `qok`, `dy`, `ody`, `daiin` (Vigenère and in general); with a frame from the core (cut `lamac_ramstav`) it holds the frame blocks only by copying, H(unit | before) never below 2.81 against 2.25 to 2.40, no for this cut; `oneafter` weak; counter: blocks + H + I 13,809 of 36,864, core types 9 to 25 per 1,000 cores against 58.5 to 86.0, no for the alphabet of cores gallows × `e`; a frame from the seam or from the place holds the blocks)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Wheel turned after every letter, generators without cracking (I189); docs/fakta/fakta.toml I189"
facts = ["I189"]
files = ["wheel_letter_turn_counter_run.txt"]
data_in_git = true
filled = "auto"
```

Wheel turned after every letter, generators without cracking (I189)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [wheel_letter_turn_counter_run.txt](wheel_letter_turn_counter_run.txt).
