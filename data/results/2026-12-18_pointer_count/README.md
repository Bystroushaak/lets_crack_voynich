# Hide the i count before setting the pointers (I587)

```toml
datum = "2026-12-18"
jmeno = "pointer_count"
rodina = "astra"
co = "Hide every i count between a and n. Refit I586 on lines containing no such run."
otazka = "Can the reader recover one, two or three i signs from the remaining writing?"
mira = "Unique completions and correct calls versus constant and masked-word baselines at the same sites."
nula = "Always two, other-folio frequencies, frozen and refitted readers, isolated words and complete lines."
kontrola = "ZL and IT, individual reviewed corrections, both fold directions, every positive-width nearest-centre interval, all completions of short examples and planted counts."
skript = "data/results/2026-12-18_pointer_count/train.py"
verdikt = "no"
vysledek = "The frozen demonstration gets 2022 of 2836 decisions right versus 2021 for always two, abstaining at another 2219 sites. All 527 qoka?n sites admit both short and double versions. The target-free refits perform worse than always two."
fakta = ["I587"]
commit = "ef19a230"
skripty = ["data/results/2026-12-18_pointer_count/continuous.py", "data/results/2026-12-18_pointer_count/grade.py", "data/results/2026-12-18_pointer_count/masked.py", "data/results/2026-12-18_pointer_count/revisions.py", "data/results/2026-12-18_pointer_count/ties.py", "data/results/2026-12-18_pointer_count/train.py", "data/results/2026-12-18_pointer_count/verify_masks.py"]
soubory = ["baseline.tsv", "calls.tsv", "contexts.tsv", "continuous.tsv", "continuous.txt", "grade.txt", "grades.tsv", "limits.tsv", "local.tsv", "masked.txt", "plan.md", "revisions.tsv", "revisions.txt", "sites.tsv", "ties.tsv", "ties.txt", "train.tsv", "train.txt", "verify_masks.txt"]
data_v_gitu = true
vyplneno = "18 Dec 2026"
```

**The [I586 example](../2026-12-17_pointer_cost/README.md) explains
how a writer could produce both qokain and qokaiin. It gives the
reader no way to choose between them from the masked writing.**
Both inputs start on pointer 3, take four turns and return to 3.
Even knowing both endpoint pointers leaves the choice open.

## Give the reader qoka?n

Replace each nonempty run of i between a and n with one question
mark. In this experiment the question mark always hides one, two
or three signs. Each word has at most one target. Try each count
and ask whether any initial pointer gives a complete reading
with the published lookahead table. Use the complete prose lines
of I586. The example had already seen the manuscript.

| Frozen reader on ZL | Actual i | Actual ii | Actual iii | Total |
|---|---:|---:|---:|---:|
| Only i | 7 | 6 | 1 | 14 |
| Only ii | 725 | 2,015 | 82 | 2,822 |
| Only iii | 0 | 0 | 0 | 0 |
| Both i and ii | 348 | 395 | 8 | 751 |
| No reading | 445 | 1,005 | 18 | 1,468 |

All **527** qoka?n occurrences land in the fourth row. ZL gives
270 single, 255 double and two triple forms there. Both ordinary
forms are possible every time. The triple form fails every time.

Of 5,055 total sites the reader decides 2,836 and gets 2,022 right.
Always choosing two on those same sites gets 2,021. On even folios
alone it is 960 versus 963. The most frequent count for the same
masked word from odd folios gets 942 there. On IT the pooled
comparison is 2,043 versus 2,040 on 2,880 decisions. IT and ZL
are two transcriptions of one manuscript. They are not independent.
Of 3,932 positions with the same locus, token index, masked word and
count in both, the reader gets 1,603 of 2,215 decisions right
versus 1,602 for always two.

[Counts](calls.tsv) · [Masked words](contexts.tsv) · [Per-site scores](sites.tsv)
· [Other-folio baseline](baseline.tsv) · [Comparisons](grades.tsv)

## Select the setting without the target words

The [plan](plan.md) excludes every line with a target from the
geometry search. This leaves 560 odd and 608 even ZL lines. Fit
on one parity and test on the other. IT uses the corresponding
ZL settings. For comparison the word-frequency baseline uses
the opposite parity in the same source, breaking ties by the
training marginal. Fold 0 means even. The train tables name the
training fold and the grade tables name the test fold.

Keep both start rules, 17 slots, four pointers, both directions
and all I586 schedules. Give an escape the cost of one supplied
sign and a free restart. Permit free resets between words and
allow pieces to cross spaces. With every target hidden, try
each completion and minimize the total line cost over all other
counts as well. Call only a unique minimum. Each missing i costs
nothing by itself. A longer completion can expose more signs to
escapes, so this scoring rule may favour short forms. It measures
what this reader and cost can discriminate.

| Test on even ZL, 2,443 targets | Calls | Correct | Always ii on calls |
|---|---:|---:|---:|
| Shortest fixed pieces, isolated | 1,745 | 470 | 1,222 |
| Shortest fixed pieces, full line | 1,734 | 469 | 1,212 |
| Free distinguishing lengths, isolated | 2,002 | 605 | 1,342 |
| Free distinguishing lengths, full line | 2,003 | 607 | 1,341 |
| Keep 17.5°, free lengths, full line | 9 | 4 | 4 |

For the refitted free-length reader, line context breaks only
eight isolated ties on even ZL, two correctly. On odd ZL the same
comparison gives one correct out of eight. This says little about
models that carry more state across spaces.

The lattice branches after the first and second i. Each full path
marks the count exactly once per run. Prefix and suffix costs at
the marked transition give the minimum for each count. The check
enumerates all completions on 96 example lines or words for each
of four tables and also recovers all three planted lengths.

[Settings](train.tsv) · [Verification](verify_masks.txt) ·
[Earlier move-probability experiment with a different reader](../2026-12-15_icount/README.md)

## Why a tenth of a degree changes the answer

This part follows up the fitted marks. With free lengths, both
target-free folds choose 17.4° on the standard grid. Pointer 2
and slot 12 then land at cell 1692. The centres of p and a in
opaiin have indices 1682 and 1702 in angular cells. The nearest
search takes p on a tie. The sign arc at the cell assigns a.
At 17.5° the nearest rule also takes a. This changes two slot
menus on pointer 2. At 17.4° the shortest entries for slots 12
and 14 are p and a. At 17.5° they are ai and ar.

Reassigning every tie clockwise or by the containing arc and
refitting moves the free-length optimum to 17.3° on both folds.
The shortest model on the standard grid ties at 17.3° and 17.4°.
Their shortest pieces agree. The full vector of 68 selected sign
indices at 17.3° cannot occur at a single physical mark under
the unrounded nearest-centre model. Pointer 4 slot 11 needs at
least 17.3625°, while pointer 1 slot 2 needs at most 17.2875°.

For a separate check, work directly from the centres stored in
the project. They lie on a grid of 1/40 degree. The midpoint
between neighbouring centres therefore falls on a grid of 1/80
degree. Subtract the pointer angle and add the input angle to
each midpoint. Between these breakpoints all 68 nearest signs
stay constant. Test every open interval in all eight quarter
schedules and both directions, keeping 21,332 eligible cases.
This check concerns the nearest rule only and omits isolated ties.

* Using all lines, both parities and both length rules select
  **17.4375° to 17.6000°**. The I586 setting does exist as a common
  interval. Its performance depends strongly on the training text.
* Excluding target lines, free lengths select **17.2000° to
  17.2250°** on both folds. On even ZL that gives 595 correct
  out of 1,935 decisions versus 1,288 for always two. The interval
  is absent from the positive-width interiors sampled by the
  tenth-degree grid. The numerical precision describes the
  stored model. It gives no estimate of the precision of the drawing.

[Tie rules](ties.tsv) · [Local geometry](local.tsv) ·
[Contact intervals](limits.tsv) · [Continuous search](continuous.tsv)

## Reviewed readings

A separate sensitivity check keeps the fitted tables unchanged.
Apply the individual certain and nearly certain replacements from
[the review file](../../remotefox_word_readings.tsv) to eligible
ZL lines. Fourteen replacements qualify. The line f20r.5 is
outside the complete-line sample. This is a limited correction
check, not the full REVA transformation. It adds four targets
including qokain at f35v.18. That word still admits both counts.
There is one extra wrong call on odd folios. The I586 even-folio
escape total and isolated coverage are unchanged. [Changes](revisions.tsv)

## Reproduction

In the repository environment with scripts on PYTHONPATH run
train.py, masked.py, grade.py, verify_masks.py, ties.py,
continuous.py and revisions.py. Use a separate process for each
script. Pass the same existing directory with --out and capture
standard output to its matching .txt file. The tie test temporarily
changes the nearest-cell arrays in its own process. Inputs include
the neighbouring I581–I586 code and the 18 December review file.
