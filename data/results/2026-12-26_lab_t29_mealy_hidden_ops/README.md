# Task 29, step 2: Mealy machine with hidden operations, reconstructed backwards

```toml
datum = "2026-12-26"
jmeno = "lab_t29_mealy_hidden_ops"
rodina = "astrolab_lab"
co = "Writer: state = quarter q (shown by the prefix), a mode bit, ring-4 turn (+1 per line); word = prefix of the letter's place in q + ring-4 ending beside it; one unwritten mark per quarter. Blind detector: prefix -> state, ending -> target, kappa on in-line bigrams, then two tables with Viterbi mode (switch cost 3)."
otazka = "Is there a hidden mode in B that changes where an ending sends the hand, so that a second table improves the prediction of the next state?"
mira = "Kappa on in-line bigrams with one table and with two tables, and switches per 100 words; on the middle too (`state_in_middle.py`): gain over shuffled-in-line for prefix, middle class and prefix+middle."
nula = "B shuffled in line (one table 0.045-0.050, two tables 0.12-0.19)."
kontrola = "Round trip 23 145 Latin letters; the blind detector finds a mode in its own plant at 88 % (plant with marks 5 % of letters: one table 0.523, two tables 0.888, mode found 0.878); plant without marks 1.000 / 1.000."
skript = "data/results/2026-12-26_lab_t29_mealy_hidden_ops/machine.py"
verdikt = "no"
vysledek = "In B ZL / IT a second table adds +0.01 kappa (0.239 / 0.236 to 0.249 / 0.242, 0.1 / 0.0 switches per 100), less than on B shuffled in line (+0.08..0.13): a hidden mode that changes where an ending sends the hand is not in B; the visible Mealy is two states, the seam `{d, q, qo, s}` vs `{-, o, y}`."
fakta = []
skripty = ["data/results/2026-12-26_lab_t29_mealy_hidden_ops/aa_check.py", "data/results/2026-12-26_lab_t29_mealy_hidden_ops/machine.py", "data/results/2026-12-26_lab_t29_mealy_hidden_ops/state_in_middle.py"]
soubory = ["data/results/2026-12-26_lab_t29_mealy_hidden_ops/aa_check.txt", "data/results/2026-12-26_lab_t29_mealy_hidden_ops/run.txt", "data/results/2026-12-26_lab_t29_mealy_hidden_ops/state_in_middle.txt"]
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/opus_astrolab/2026-12-26_t29_mealy_hidden_ops), author opus_astrolab, 26 Dec 2026. A measurement, not reviewed; no fact code. It imports `harness.py` and `probes.py` of `data/results/2026-12-24_astrolab_lab/`.

**Verdict: a hidden mode that changes where an ending sends the hand is not in B.**
The blind detector finds such a mode in its own plant at 88 %. In B a second table adds +0.01
kappa, less than on B shuffled in line (+0.08..0.13). B's visible Mealy is two states, the seam: `{d, q, qo, s}` vs `{-, o, y}`.

**Writer** (`machine.py`): state = quarter q (shown by the prefix), a mode bit, ring-4 turn (+1 per
line). Word = prefix of the letter's place in q + ring-4 ending beside it; the ending's class gives the
next quarter, mode 1 one further. One unwritten mark per quarter: no word, hand steps on, mode flips.
Round trip 23 145 Latin letters. Reader conditions: four marks in a row are invisible (refused); a mark
at a line end shows only in the next line, so its side of the break is lost.

**Detector, blind:** prefix → state, ending → target, kappa on in-line bigrams; then two tables, Viterbi mode (switch cost 3).

| text | one table | two tables | switches /100 |
|---|---|---|---|
| plant, no marks | 1.000 | 1.000 | 0 |
| plant, marks (5 % of letters) | 0.523 | 0.888, mode found 0.878 | 1.7 |
| B ZL / IT | 0.239 / 0.236 | 0.249 / 0.242 | 0.1 / 0.0 |
| B ZL / IT, shuffled in line | 0.045–0.050 | 0.12–0.19 | 0.5–1.0 |

Trap: mode 1 = two quarters on hid in the quarter's parity (0.906 from one table); use a shift no coarser partition absorbs.

AA obey the seam like any pair (0.683/0.674 vs 0.693/0.689, `aa_check.txt`); three f66r doublets against it are n = 4.
**Limits:** sees only the seam (ending → prefix); untouched: operations that change the word but not
the seam (ring for the middle, rotation direction), and marks much rarer than 5 %.

**Middle too (`state_in_middle.py`):** plant with the quarter written in the middle: middle 1.000,
prefix 0.047. B, gain over shuffled-in-line, ZL/IT: prefix +0.193/+0.192, middle class (`col_collapse`)
+0.150/+0.106, prefix+middle +0.184/+0.138: the middle adds nothing; the state is not shown in the next word (hard 4-way). **Close of t29:** the hidden-quarter Mealy key search is M108's `M_SEAM_SWITCH`/`M_AUTOSHIFT` (plant 17/17, B fails). Open: which part of the word carries the sign (M109; the wheel, direction 1).
