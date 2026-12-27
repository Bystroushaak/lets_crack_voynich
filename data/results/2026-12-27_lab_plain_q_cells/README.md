# plain_q_cells: is the cell `piece-by-next-sign` really forced?

```toml
datum = "2026-12-27"
jmeno = "lab_plain_q_cells"
rodina = "astrolab_lab"
co = "The cell piece-by-next-sign of the table of operations: whether three plain cells with the pieces qok, q and qo on pointer 3 write the words in q as the rule does (q before a piece in o, qo before a piece in k, else qok)."
otazka = "Is the cell piece-by-next-sign really forced?"
mira = "Words in q of the clean pages and of Currier B prose written alone, and the readings they get; random messages written by the plain cells read back."
nula = "Comparison of the rule with one plain cell qok, with plain cells qok and q, and with plain cells qok, q and qo."
kontrola = "Messages written in each form read back 200 of 200."
skript = "data/results/2026-12-27_lab_plain_q_cells/machine.py"
verdikt = "no"
vysledek = "Not forced: three plain cells write every word of the clean pages that the rule writes (61 of 92 against 60) and in addition f85r1.28 qekedy, the one counter-example of the rule; in B they write more (3,075 / 3,061 against 3,007 / 2,996) without worsening the uniqueness of the reading."
fakta = []
skripty = ["data/results/2026-12-27_lab_plain_q_cells/machine.py"]
soubory = ["data/results/2026-12-27_lab_plain_q_cells/run.txt"]
data_v_gitu = true
vyplneno = "27 Dec 2026"
```

Imported from the astrolab lab (run runs/fable_astrolab/2026-12-27_plain_q_cells), author fable_astrolab, 27 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech.

**Cell:** `piece-by-next-sign`, returned from forced to open (`f66r.51`, `f66r.67`, `f85r1.25`, `f85r1.28`)

**Places:** `f66r.51` `qokeedy qokal`, `f66r.67` `qokaldy`, `f85r1.25` `qokaiin`. The run `piece_by_next_sign` (neon) showed that no single fixed piece in the cell pointer 3 / input 1 writes the clean pages and that the rule "`q` before a piece in `o`, `qo` before a piece in `k`, else `qok`" does, and marked the cell as forced.

**What I try:** forced means that the place leaves no other possibility. Another possibility in the same frame: three plain cells on pointer 3 with the pieces `qok`, `q` and `qo`; `q` and `qo` on the inputs 6 and 7, where `vro` and `yv` stand today with an unwritten sign, which never agree with the text.

**Machine:** `table.py`, a table with the pieces exchanged and the rule switched off; messages written in each form are read back (200 of 200).

| form | words in `q` of the clean pages (of 92) | readings of those types | B prose ZL / IT | single reading of 200 |
|---|---|---|---|---|
| rule (`q` / `qo` / `qok` by the next sign) | 60 | 40 for 30 types | 3,007 / 2,996 | 164 |
| one plain cell `qok` | 42 | 23 for 21 | 1,829 / 1,825 | 170 |
| plain cells `qok` and `q` | 61 | 40 for 31 | 2,747 / 2,732 | 168 |
| plain cells `qok`, `q` and `qo` | 61 | 43 for 31 | 3,075 / 3,061 | 167 |

- **Not forced.** Three plain cells write every word of the clean pages that the rule writes, and in addition `f85r1.28` `qekedy`, the only counter-example of the rule. In B they write more and do not worsen the uniqueness of the reading.
- **What the places really decide:** against one fixed piece (42 of 92). Between the rule and the plain cells they do not decide. That much of neon's run holds.
- **For the header of the table:** a forced cell must have had other cells of the frame tried that would write the place, not only other values of the same cell.
- **Trace:** `qekedy` is `q` before a piece that begins neither in `o` nor in `k`. The rule forbids it, the plain `q` writes it. One word.
- **Limits:** the pieces are Astra's, fitted to the text; the counts in B are only a scale, words written one by one. ZL and IT are not independent.
