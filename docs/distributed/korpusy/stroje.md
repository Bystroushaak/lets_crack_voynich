# Machines: how they are tried against the tables

One of the text sources in the [measurement system](../system.md). A machine is anything that can write a text similar to the manuscript: discs, grilles, a sheet with a word list, a cipher over a real text, a manual for the scribe. They are described in [`docs/archiv/hypotezy_agenti/mechanismus.md`](../../archiv/hypotezy_agenti/mechanismus.md).

## Procedure

1. **The machine writes a text.** Most machines encipher real texts in languages; each machine is run on several texts (4 to 25) and the median is taken.
2. **The text goes through the same edit as the corpus.** See below.
3. **It is measured by the same set.** The same [38 measures](miry.md) as the manuscript, by the same function. 36 of them are compared with the table; the word count and the share of words known from B have no range.
4. **It is compared with the table of that corpus.** For each measure: is the median of the machine in the range of language B?

## The same edit as the corpus

Against the table "carefully split" an unsplit output of a machine cannot be set; a cut manuscript would be compared with an uncut machine. The text of a machine therefore goes through the same layers:

| layer | for the manuscript | for a machine |
|---|---|---|
| noise | words with a rare or unreadable sign are left out | nothing; the machine does not write noise |
| free variants | merged on reading | merged after the other layers (until 5 Oct they were not merged for a machine; fixed) |
| extra sign | a rule learned on the manuscript | the same rule, learned on the text of the machine |
| cut of fused words | pieces learned on the manuscript | pieces of the manuscript, standalone words from the text of the machine |
| cut into standalone words | words that the manuscript writes separately at least ten times | words that the machine writes separately at least ten times |

A machine that does not write an extra sign at the beginning of a line loses nothing: the rule hits it only as often as the second words of a line.

## When a machine fits

For each measure the table has a range for language B and for language A.

- **Where the range comes from:** from the lowest to the highest value of the language and its two halves, widened on both sides by their spread, by at least 5 % of the value. It says how much two pieces of the same manuscript differ.
- **What is counted:** how many of the 36 measures the machine has in the range of B and which are outside. Two measures have no range: the word count and the share of words known from B.
- **What "fits" means on this scale:** three references, the results page gives them at the top for each corpus. (1) A homogeneous sample of the same text, every second page of B: 36 of 36 against the ranges from the table, 30 to 35 against the range from the other pages only. (2) Another part of the manuscript, a half of B against the range from the other half: 21 to 28; the halves follow one another and differ in hand and section. (3) Language A against the range of B: 17 to 24. A machine with 25 measures is thus as close as another part of the manuscript, not as a sample of the same text (the [review](../../pozorovani/recenze_2026-10-05_b.md) measured reference 2).
- **Order of machines:** by the number of measures in range. The results are in the [machine results](vysledky_stroju.md) (822 runs: 66 machines, two forms of the Naibbe cipher, the scribe's manual and four controls; the overview of machines in `docs/archiv/hypotezy_agenti/mechanismus.md` has 74 rows, seven of them were not measured this way and one is there twice).

## What is stored for a run

- **Measures by forms.** Each run (a machine and a text) has one line in `data/metrics/machines.jsonl` with the measures for every form. When a form is added, `metrics.py machines` computes only it; the old ones are not computed again.
- **The text of a machine.** It lies in `data/metrics/texts/` (37 MB, outside git) and is not produced again next time.
- **Verification.** `metrics.py verify` writes the text again and measures it in the old forms; the numbers must come out exactly. They did for the first text of each of the 73 machines (`data/metrics/verify_run.txt`).

## Languages by the same route

Texts of real languages have gone through the system like machines since 5 Oct; it is described by the [page about languages](jazyky.md), the results are in the [language results](vysledky_jazyku.md).

## What to know about it

- **A range from continuous text.** The results also give the number of measures in a range taken only from continuous text of B (lines without a drawing in recipes, on text pages and in baths). The order of machines hardly changes by it.
- **The count of measures in range is a rough number.** The measures are not independent (the seam is measured in four ways) and are not equally important. The list of measures outside the range is more important.
- **A range from halves is narrow for measures that do not differ between halves,** and wide for those that depend on the length of the text. A machine can thus fall out on a measure where it is a hair away from the manuscript.
- **The cut of a machine uses pieces of the manuscript.** Ciphers whose tables are read off the fused manuscript are therefore cut more than they should be.
- **The earlier comparison:** [66 machines against the split manuscript](../../pozorovani/odlity_korpus.md) from 4 Oct measured four bands chosen by hand. This system replaces them with ranges from the data.
