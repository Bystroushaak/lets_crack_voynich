# Reverse solver and the ladder of freedom

## The idea

Instead of enciphering forward, take a word of the manuscript and ask the wheel: from which pieces that a wheel program can write can this word be composed, and at which turn of the wheel? When the words of one line arose at one setting of the wheel, they must find a common turn. This is a hard constraint: a line that cannot be composed at any turn kills the program.

## How

- The words of hands 2 and 3 (2,328 lines) are chopped into the texts that a wheel program writes; for every piece the turns at which it could arise are searched, and the words of a line must have at least one in common.
- Measure: the share of lines that have at least one reading, and the median number of turns per line.
- **Two nulls**: the words shuffled across the whole text (keeps the dictionary, not the order) and a wheel with shuffled rings.
- **Ladder of freedom** (I126): when one program is not enough, allow more step by step and look for the tier where the manuscript separates from the nulls. Tier 1 one program for the whole text, 2 a program per line, 3a a table of at most ten programs from which each word picks one (annealed), 4 free for every piece.
- **Canon of `cXh`**: the wheel does not have `ckh`, `cth`, `cph` as one sign, it has their parts. The alphabet canon reads them as `e` + gallows + `e`, in the order `ete`, `eet` or `tee`; the solver tries all three. Without it 708 of 2,328 lines (30%) could not be composed at all and it looked like a signal; with the canon every word can be composed and all three orders give the same.

## Check

French enciphered by a program with a fixed turn of the line. The planted text holds its turn on 67 of 67 lines (tier 1), the planted pair of program and turn 66 of 66 (tier 2), the planted cipher holds in all 144 runs of the ladder. **Passed.**

## What came out

- **One program for the whole text** (I125, 25 programs): one program explains at most 78.1% of the words and a single unexplained word kills the line. With a reading at most 1.7% of the manuscript's lines remain, for the nulls 0 to 4.1%; median 0 everywhere. Between "a sparse program kills the manuscript" and "a dense program cuts nothing" there is no band where the constraint would measure.
- **Ladder, table of ten programs** (I126, 144 runs: three cuts × three orders inside `cXh` × two lists of programs × eight seeds): on cut 2/3 with list v1 the reading covers 90.9 to 94.6% of the manuscript's lines and 88.8 to 94.3% of the lines of the shuffled words. List v2 explains 100% of lines for every text, even for the shuffled wheel. Separated is 1 run of 144, and that is a stuck search on the null.

Verdict: **weak, being recomputed**: the manuscript through `corpus` `merged` (`t`→`k`, a bench with `s`/`r`/`d` → `ee`), one unexplained word kills the line ([audit](../../../data/results/2026-10-21_remeasure_audit_2026-10-21/remeasure_audit_2026-10-21.md) line 15). It is replaced by a soft solver over the wheel (`scripts/archive/solver_kolo.py`): step k per word no ([I147](../../archiv/EXPERIMENTY_do_2026-10-29.md#mekky-solver-nad-kolem-krok-k-po-slove-i147)); a solver with a learnt motion (`scripts/archive/solver_kolo_motion.py`) weak, the end of the previous word does not drive the motion ([I156](../../archiv/EXPERIMENTY_do_2026-10-29.md#solver-s-naucenym-pohybem-kola-i156)).

## What follows for the machine

On every cut the manuscript behaves like shuffled words: the solver sees only the dictionary of the manuscript, not the order. That the wheel can write the words of the manuscript says nothing, it can do it for a shuffled text too. The decision must come from the forward measure (what the enciphered text looks like), not from the question "can it be composed".

## Limits

- One turn per line; state inside a word and homophones are out.
- Of the ladder only tier 3a was annealed; tier 3b (a transcription table of endings and substitutions) was not run.

## Files and codes

- Scripts: `scripts/archive/reverzni_solver.py` (`--ladder`, `--bench`), `scripts/archive/lamac_solver.py`.
- Printouts: `data/results/2026-10-16_reverzni_solver/reverzni_solver_run.txt`, `data/results/2026-10-16_reverzni_solver_ladder/reverzni_solver_ladder_run.txt`.
- FAKTA: I125, I126 in the [measurement tables](../../FACTS.md).
- Write-ups: [reverse solver](../../archiv/EXPERIMENTY_do_2026-10-29.md#reverzni-solver-slova-rozsekana-na-polozky-kola-otoceni-sdilene-na-radku-i125-brana), [ladder of freedom](../../archiv/EXPERIMENTY_do_2026-10-29.md#reverzni-solver-zebrik-volnosti-i126); alphabet canon `../../remotefox/remotefox_abeceda.md`.

Status: **done** (16 Oct).
