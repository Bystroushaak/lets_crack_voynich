# Ten measurements from the clean extract, 23 Dec 2026 (I664 to I669)

```toml
datum = "2026-12-23"
jmeno = "clean_batch"
rodina = "clean_extract"
co = "Ten models and counts on Currier B from the small clean extract: q across the line end, the e-run and the word end, a turning disc, the laziest hand, three touches on rings 1, 3, 4 and one ring position per page, beak on beak, inscriptions computed from the text, rings reset per page, and a mark sign at the line start."
otazka = "Which of these procedures or dependencies hold against dealt wheels, shuffles and planted text?"
mira = "Per item: bits per word over within-page dealing, writable words, agreement of signs, cost in degrees; see each write-up."
nula = "Within-page dealing, dealt wheels, rotated lines, random-word wheels, planted Latin; see each write-up."
kontrola = "Items 1, 2 and 9 recounted independently on box.sources by the wheel agent on ZL and IT; the models (items 3 to 8) and the line-mark count not rerun here. Tests 74 of 74."
skript = "data/results/2026-12-23_clean_batch/counts_frames.py"
verdikt = "mostly no; the e-run goes with the word end (a description); the line mark open"
vysledek = "see the table below and the facts"
fakta = ["I664", "I665", "I666", "I667", "I668", "I669"]
skripty = ["data/results/2026-12-23_clean_batch/counts_frames.py", "data/results/2026-12-23_clean_batch/counts_turning.py", "data/results/2026-12-23_clean_batch/counts_three_touches.py", "data/results/2026-12-23_clean_batch/counts_ring_position.py", "data/results/2026-12-23_clean_batch/counts_rings_from_text.py", "data/results/2026-12-23_clean_batch/counts_page_settings.py", "data/results/2026-12-23_clean_batch/counts_line_mark.py", "data/results/2026-12-23_clean_batch/counts_over_the_line.py"]
soubory = ["docs/", "models/", "wheel.py", "writing.py", "data/"]
data_v_gitu = true
vyplneno = "23 Dec 2026"
```

From the small clean extract of this project, with its own copy of the wheel as it was when measured. Models run from this folder (`python3 models/<name>.py`); the `counts_*.py` scripts read the manuscript through `box.sources` and need `PYTHONPATH=../../../scripts`. RemoteFox's thought of 23 Dec, paraphrased: f57v may be another configuration of the same cipher than the one the text was written with; then comparisons with dealt wheels judge the inscriptions, not the procedure (items 4 to 7).

| | what | write-up | where |
|---|---|---|---|
| 1 | q state across the line end | [f85r1_19_model.md](docs/f85r1_19_model.md) | I656 (addendum) |
| 2 | the e-run goes with the word end | [f66r_80_frames.md](docs/f66r_80_frames.md) | I664 ✔ |
| 3 | disc turning 0 to 3 tails per word | [f66r_54_physical_model.md](docs/f66r_54_physical_model.md) | I665 ✖ |
| 4 | the laziest hand (cost of motion) | [f66r_54_physical_model.md](docs/f66r_54_physical_model.md) | machine registry |
| 5 | three touches on rings 1, 3, 4 | [f85r1_19_three_touches.md](docs/f85r1_19_three_touches.md) | I666 ⚠ |
| 6 | one position of rings 3 and 4 per page | [f66r_ring_position.md](docs/f66r_ring_position.md) | I666 ⚠ |
| 7 | beak on beak | [f57v_beaks.md](docs/f57v_beaks.md) | I666 and machine registry |
| 8 | inscriptions computed from the text | [f57v_rings_from_text.md](docs/f57v_rings_from_text.md) | I667 ✖ |
| 9 | rings reset per page or paragraph | [page_settings.md](docs/page_settings.md) | I668 ✖ |
| 10 | a mark sign at the line start | [line_mark.md](docs/line_mark.md) | I669 ⚠ |
