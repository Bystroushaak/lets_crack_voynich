# Sorted rows: B's commonest cores barely depend on the previous core, so they do not mark places

```toml
datum = "2026-12-26"
jmeno = "lab_sorted_rows"
rodina = "astrolab_lab"
co = "Letters on B ZL core slots; MOVE = move_pairs' fitted key, FIXED = place = letter; place p writes B's p-th commonest core with probability `dom`, else a rare core of its pool; pairs = consecutive core slots in a line, both among the 17 commonest; D_u = mean L1 between conditional rows, D_s = the same on sorted rows."
otazka = "If B's 17 commonest cores each mark one place of a move wheel, are the rows of the transition matrix shifts of one vector (sorted, they agree), as under a move wheel, or plain bigram rows, as under a fixed key?"
mira = "D_u / shuffle and (D_s/D_u) / shuffle for pairs of the 17 commonest cores, each against its own in-line slot shuffle (`matched.txt`)."
nula = "In-line slot shuffle."
kontrola = "Round trip; MOVE and FIXED writers at dom 0.50, 0.35 and 1.0 (`run.txt`, raw ratio 0.176 / 0.364)."
skript = "data/results/2026-12-26_lab_sorted_rows/machine.py"
verdikt = "partly"
vysledek = "B ZL / IT has D_u / shuffle x1.18 / x1.21 on 4135 / 4142 pairs against x1.68-2.13 for MOVE and x2.13-2.69 for FIXED, so the commonest cores do not mark the places; shifted against unshifted rows is not evaluable at B's size (B x0.91 / x0.89 against MOVE x0.79-0.88 and FIXED x0.64-0.78)."
fakta = []
skripty = ["data/results/2026-12-26_lab_sorted_rows/machine.py", "data/results/2026-12-26_lab_sorted_rows/matched.py"]
soubory = ["data/results/2026-12-26_lab_sorted_rows/matched.txt", "data/results/2026-12-26_lab_sorted_rows/run.txt"]
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/opus_astrolab/2026-12-26_sorted_rows), author opus_astrolab, 26 Dec 2026. A measurement, not reviewed; no fact code. It loads code of `2026-12-26_lab_copy_move`.

Anchor: move_pairs left a 17-place move wheel (Latin, s = 0) that writes B's core curve if each place writes
one dominant core ~2/3 of the time (B's 17 commonest: ka kee ta che she ke tee te cheo chee shee ch cho k
pche sheo tche, half of all cores). Forced: under a move wheel P(next place | place) depends only on the
difference, so the rows of the transition matrix are shifts of one vector (sorted, they agree); under a fixed
key they are plain bigram rows.
Machine (`machine.py`, round trip): letters on B ZL core slots; MOVE = move_pairs' fitted key, FIXED =
place = letter; place p writes B's p-th commonest core with probability `dom`, else a rare core of its pool.
Pairs = consecutive core slots in a line, both among the 17 commonest. D_u = mean L1 between conditional
rows, D_s = the same on sorted rows; each against its own in-line slot shuffle (`matched.txt`).

| text | pairs | D_u / shuffle | (D_s/D_u) / shuffle |
|---|---|---|---|
| **B ZL / IT** | 4135 / 4142 | **x1.18 / x1.21** | x0.91 / x0.89 |
| MOVE dom 0.50 / 0.35 | 3807 / 1883 | x2.13 / x1.68 | x0.79 / x0.88 |
| FIXED dom 0.50 / 0.35 | 3958 / 2236 | x2.69 / x2.13 | x0.64 / x0.78 |
| MOVE / FIXED dom 1.0 (`run.txt`, raw ratio) | 14795 | | 0.176 / 0.364 |

**Verdict:** (1) **holds:** at B's number of pairs, any writer whose commonest cores mark the places (move)
or letters (fixed) of a Latin letter chain makes the rows differ 1.7-2.7x the shuffle; B's differ 1.2x. So
"one dominant core per place" (move_pairs' reading of B's concentration) falls: the core says little about
the place, and B's global concentration of cores (0.027) comes from elsewhere (line / page weather).
(2) **unevaluable:** shifted against unshifted rows (move vs fixed) at B's size: x0.79-0.88 against
x0.64-0.78, and B at x0.89-0.91 sits near independence.
**Condition:** a writer may not let the commonest cores track the plain text's letter chain; whatever
carries the letter, the core's dependence on the previous core must stay ~1.2x the shuffle (part of it seam).
**Next:** the same dependence test on the other parts (P, E, P+E) and on pairs (core, next prefix): which
part of the word does depend on its neighbour as a letter chain would?
Limits: Latin only; one fitted key; the seam (E -> M, M40) is inside B's x1.2; ZL and IT not independent.
