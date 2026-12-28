# 2026-10-05 machines_selfsync

```toml
jmeno = "machines_selfsync"
datum = 2026-10-05
datum_zdroj = "git: commit 586858b2, which added the oldest file"
rodina = ""
co = "Do the regularities of the manuscript fall out by themselves from a cipher that aligns itself by the last sign?"
otazka = "A cipher that sets itself by the last glyph on the page: do the regularities of the manuscript fall out of the procedure by themselves? (RemoteFox, 5 Oct 2026)"
mira = "metrics.measured on the text taken through the layers of each of the four corpora (metrics.in_stack), the number of the 36 measures inside the range of B and the list of those outside, per text and by medians. Compared with the stored rows of O2, O10, S1, Naibbe, the recipe and the shuffled letters (metrics/machines_<corpus>.tsv). Reading back: the written text alone is read with the table (the row from the last glyph of the word before); the share of the letters of the input that return, the share of units whose \"opens a word\" mark returns, and the units lost for one damaged glyph (one glyph in every ERRORS-th word replaced). The edge of the line (docs/FACTS.md A25): the share of words wit…"
nula = "not written"
kontrola = "N0 (no state: no seam), P1x (no rest: seam across the break), P1s (shuffled input)."
skript = "scripts/archive/machines_selfsync.py"
skripty = ["scripts/archive/machines_selfsync.py"]
commit = "586858b2"
verdikt = ""
vysledek = "the seam falls out of the procedure by itself, the speech order does not; no variant fits. The seam inside a line grows from 0.02 to 0.35 bit (manuscript B 0.245) and arises only when the state is changed by the start of a word itself (a disc of whole words 0.012). What does not fall out is the speech order (word linkage 1.19 bit, after the skip 0.036 against 0.005), the share of words once (at most 52 % against 65 %) nor the popularity of endings by sheets (36 millibits against 169). · the popularity of the sheet falls out of the procedure, but does not go together with word frequencies; the edges of the line and words written once do not fall out. A list per sheet gives the popularity exactly (176 millibits against 169), but the four most frequent cores drop from 40 to 25 to 30 % (manuscript 54 %) and the number of measures from 19 to 10 to 14. Words once at most 56.9 % against 65.8 %."
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Do the regularities of the manuscript fall out by themselves from a cipher that aligns itself by the last sign?; docs/archiv/EXPERIMENTY_do_2026-10-29.md: Does a machine with self-alignment give the start of a line, the popularity of the sheet and words written once as a side effect? (second round)"
fakta = []
soubory = ["machines_selfsync_run.txt", "machines_selfsync_run2.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Do the regularities of the manuscript fall out by themselves from a cipher that aligns itself by the last sign?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [machines_selfsync_run.txt](machines_selfsync_run.txt), [machines_selfsync_run2.txt](machines_selfsync_run2.txt).
