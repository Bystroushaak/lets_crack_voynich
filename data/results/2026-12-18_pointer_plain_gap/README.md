# Can a second input survive the same end setting? (I597)

```toml
datum = "2026-12-18"
jmeno = "pointer_plain_gap"
rodina = "astra"
co = "Test I594 recovery with visible gaps, active or continuous motion and fixed actions."
otazka = "Can the same starting hand, spaces, input lengths and final hand give different inputs?"
mira = "Fixed-start collisions, lost uniqueness, spacing and transfer of a directional entry."
nula = "Frozen I594 with active spaces, nine word shuffles and shuffled input letters."
kontrola = "Two transcriptions, firm borders, letter counts, exact endpoints, I45 measurements and moved spaces."
skript = "data/results/2026-12-18_pointer_plain_gap/letters.py"
verdikt = "open"
vysledek = "At f108r.8 inputs 12 and 13 both give ch with identical endpoints. Outside the fitting folios 481 of 6013 admitted ZL spans have input collisions at one start. None preserves the full end with all gaps active."
fakta = ["I597"]
commit = "2af35708"
skripty = ["data/results/2026-12-18_pointer_plain_gap/check.py", "data/results/2026-12-18_pointer_plain_gap/clockwise.py", "data/results/2026-12-18_pointer_plain_gap/cues.py", "data/results/2026-12-18_pointer_plain_gap/letters.py", "data/results/2026-12-18_pointer_plain_gap/motion.py", "data/results/2026-12-18_pointer_plain_gap/survey.py", "data/results/2026-12-18_pointer_plain_gap/turn_check.py", "data/results/2026-12-18_pointer_plain_gap/turn_survey.py", "data/results/2026-12-18_pointer_plain_gap/widths.py"]
soubory = ["check.txt", "cue_plan.md", "cues.tsv", "letters.tsv", "letters.txt", "letters_plan.md", "lines.tsv", "matched.tsv", "plan.md", "replay.tsv", "same_actions.tsv", "scan.txt", "spans.tsv", "turn_examples.tsv", "turn_lines.tsv", "turn_pairs.tsv", "turn_plan.md", "turn_plant.tsv", "turn_proof.txt", "turns.tsv", "widths.tsv", "witnesses.tsv"]
data_v_gitu = true
vyplneno = "19 Dec 2026"
```

[I594](../2026-12-18_pointer_bench_entry/README.md) · [I595](../2026-12-18_pointer_constraints/README.md) · [Next test, I600](../2026-12-18_pointer_q_copy/README.md)

## Two messages, one mark on the page

Take [f108r.8, words 7–9](https://voynich.rfox.eu/site/g/i/data/scans/f108r.jpg.html#f108r.8.8).
Start on P3 at follower position 0. Treat both spaces as real.
The two inputs below give the same visible text under I594.

| Written word | Input A | Input B |
|---|---|---|
| qokar | 1 6 11 10 | 1 6 11 10 |
| ch | 13 | 12 |
| okeey | 2 4 16 | 2 4 16 |

The hand leaves qokar at P4 / 10 / 9. A special entry for 13
chooses P1. The ordinary mark at 9 chooses P4 for 12. Both cells
say ch. A one-contact word leaves the follower at 9. The next
word therefore starts on P4 in both readings and ends at **P2 / 16 / 6**.
Even a reader given both endpoint settings, all spaces and all
input lengths cannot decide between them. The next word cannot
recover a distinction the machine has already erased.

The preceding line supplies a stronger test. In
[f108r.7, words 3–9](https://voynich.rfox.eu/site/g/i/data/scans/f108r.jpg.html#f108r.7.6),
qokchedy chedy qokedy **okar** chdy **okar** char, two of six
active paths exchange 6 11 10 and 10 6 3 between the two copies
of okar. Both have the same counts of every input, the same word
lengths and the same final P3 / 12 / 16. Adding chkaiin at the
right fails. See [both traces](replay.tsv). Both examples agree
at firm boundaries in ZL and IT. **Folio 108 was used for fitting.**

The 34 relative rotations and reflections of P1 and P4 cannot
erase both differences by changing their alignment. One example
requires P1/11 to equal P4/6, the other P1/13 to equal P4/12.
The two separations are 2 and 6 on a ring of 17. This argument
concerns these two traces with distinct input labels.

## What happens at a visible space

An **A** starts a fresh input word with the I594 rule. A **C** is a
pen lift between complete contacts of one input word. At C the
pointer moves back one row and the follower counts the turn between
inputs, just as inside a word. The test for exactly 10 16 sees the
entire input word. The I586 q spelling can look across gaps.

A three-contact constructed example from P1 at phase 0 is enough.
14 / 7 / 13 with AA and 14 / 14 / 13 with CA both give **t l ch**
and end at P1 / 13 / 0. An exhaustive comparison finds no such
different inputs with one or two contacts under the same test.
With 500 messages from the folded Latin control, all original
paths were recovered. The input was unique in 463 with supplied
actions and 326 with hidden actions. Shuffling letters gives 464
and 334. See [checks](check.txt) and [initial plan](plan.md).

In [f108r.7, words 5–10](https://voynich.rfox.eu/site/g/i/data/scans/f108r.jpg.html#f108r.7.8)
the second okar can change from ok · a · r to o · k · ar. The
ordinary path AAAAA and AACAA both give P4 / 8 / 5 at the end.
This six-word window differs from the seven-word comparison above.

## Counts outside folios 40, 58, 80 and 108

Complete paragraph lines from the project source interface exclude
unknown characters and the pages f57v, f66r, f108v and fRos. Test
every overlapping within-line excerpt of at least two words, starting
at phase zero with each possible first pointer. Close the last word
at the right edge. Each occurrence counts once. A unique path
requires one route across all four starts. A fixed-start collision
requires two different input strings at the same start.

| Source | Tested | All A | A or C | Unique all A | Unique A or C | Different inputs at one start, all A |
|---|---:|---:|---:|---:|---:|---:|
| ZL | 127390 | 6013 | 8706 | 4831 | 4902 | 481 |
| IT | 127311 | 5700 | 8108 | 4656 | 4680 | 417 |

Allowing C gains 1967 unique ZL readings and costs 1896. Of the
4831 old unique cases, 724 acquire different inputs even at their
old start, 422 with identical lengths and 10 with identical lengths
and end settings. None of those ten meets the firm two-transcription
test. With every space active, 197 of the 481 conflicts preserve
lengths and **zero** preserve the full end outside the fitting folios.
See [span counts](spans.tsv), [fixed actions](letters.tsv),
[examples](witnesses.tsv) and [collision checks](letters.txt).

### Does the gap itself tell the reader?

On [f54v.4](https://voynich.rfox.eu/site/g/i/data/scans/f54v.jpg.html#f54v.4.8)
both transcriptions give dar chor cheky chol okaiin chody chol dy.
ZL marks two uncertain spaces, after dar and before dy. IT has
firm spaces. Starting on P2, **I592 already produces the same 23
inputs** using AAAAAAC. I594 allows AAAAAAA. The final follower
changes from 5 to 9. Continuing at both ZL commas and nowhere
else fails. The I45 projection cannot align this line reliably.
See the [comparison](../2026-12-18_pointer_first_read/f54v.tsv).

Leave out folio 54 as well. In ZL at phase zero 175/1153 C-only
pairs have a comma against 238/2524 A-only pairs. After matching
the adjacent edges and lengths, 47 C-only sites have a comma vs
48.208 expected. On 56 clear lines with both kinds of firm space,
C-only gaps are narrower in 30 and wider in 26.
See [matching](matched.tsv), [widths](widths.tsv) and [scan notes](scan.txt).

### Could opposite turns signal the difference?

The [direction test](turn_plan.md) uses clockwise entry on 10 after
P2 or P4 and P1 after an odd pointer. A lift before 10 takes the
opposite turn after P2 or P4. A short permission inspects one more
input. After P2 exclude P4 pieces starting with d or k. After P4
exclude P2 pieces ar and ka. This separates the written beginnings
locally. It leaves the other ambiguities of the table in place.

The short rule covers 14/15 I595 sites, missing ykeey okey.
A whole-word check covers all 15. Outside the 20 selected folios
the short rule admits 4107/93148 ZL spans, the whole-word rule
4142 and I594 4162. Both new rules also admit the moved space
on f40r.5. See [transfer](turns.tsv), [controls](turn_plant.tsv)
and [moved spaces](turn_pairs.tsv).

**Result.** I594 has genuine equal-end input collisions. Giving the
reader more possible lifts greatly increases coverage with very
little net gain in unique readings.

**Limits.** Inputs are positions in a trial table. The existence of
a collision disproves universal recovery under these rules. A
restricted vocabulary or additional signal could prevent its use.
Overlapping excerpts and two transcriptions of one page are
dependent. Counts refer to clipped excerpts, without an inherited
setting from the previous word. The header commit identifies the
starting checkout.

**Files.** [Gap plan](plan.md), [known-action plan](letters_plan.md),
[spacing plan](cue_plan.md), [direction plan](turn_plan.md).
From `data/` with the project environment, run these separately.

```sh
PYTHONPATH=../scripts python results/2026-12-18_pointer_plain_gap/motion.py "qokar ch okeey" --start 3
PYTHONPATH=../scripts python results/2026-12-18_pointer_plain_gap/check.py > results/2026-12-18_pointer_plain_gap/check.txt
PYTHONPATH=../scripts python results/2026-12-18_pointer_plain_gap/survey.py
PYTHONPATH=../scripts python results/2026-12-18_pointer_plain_gap/letters.py
PYTHONPATH=../scripts python results/2026-12-18_pointer_plain_gap/cues.py
PYTHONPATH=../scripts python results/2026-12-18_pointer_plain_gap/widths.py
PYTHONPATH=../scripts python results/2026-12-18_pointer_plain_gap/turn_check.py
PYTHONPATH=../scripts python results/2026-12-18_pointer_plain_gap/turn_survey.py
```
