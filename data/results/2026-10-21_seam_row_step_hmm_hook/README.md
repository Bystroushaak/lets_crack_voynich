# 2026-10-21 seam_row_step_hmm_hook

```toml
name = "seam_row_step_hmm_hook"
date = 2026-10-21
datum_zdroj = "git: commit a0198e31, which added the oldest file"
family = ""
what = "Step +1 along the row of seventeen between the starts of neighbouring words (I146)"
question = "Does the first unit of a word stand k places along the row after the first unit of the word before it on the line more often than the seam, the place in the line and the page give? Which k, and from where does a line start?"
measure = "(1) direct: for neighbouring words inside a piece of writing (a line, or the part of a line on one side of a drawing: corpus part, A35, the scribe starts again behind a drawing) whose first units both stand on the row, the step d = (place(next) - place(before)) mod 17; the share of every d among the pairs on the row, and the share of pairs that fall on the row at all. A word whose first unit has several readings counts every reading with weight 1 / (number of readings of that unit) (a bench gallows k e e | e k e | e e k -> k 1/3, e 2/3; sh nine readings -> s r d 1/9 each, e 6/9; a bare c before a gallows -> e 3/4, the gallows 1/4); a pair counts the product of the two weights. The same rule…"
null = "the same code on: (a) the words dealt again inside every piece of writing; (b) holds the seam: words dealt among the places of the page whose word before has the same last unit (or none: the start of a piece) and whose own word has the same last unit, so that the sequence of last units and the table last unit -> next first unit stay exactly as they are (order_beyond_seam.seam_shuffle keeps the first unit of every place, the step cannot move under it, so this is its equivalent for a measure on first units); (c) holds the place in the piece and the page: words dealt among the places of the page with the same place in the piece. NULLS draws each for the direct measure, z of every share against…"
control = "the plant, in the shape of the manuscript: lines of the manuscript (the same form, hand, words, last units) where every word with probability F gets the first unit one place further along the row than the position of the word before (start: the extra sign when on the row, otherwise the first word), and is left as it is otherwise; scribal errors: the step is 0 or +2 with probability SLIP each instead of +1, and a word is left out with probability OMIT (the next one then stands two places on). A position on a sign the book does not write (v, x, 169, 170, 171, 172) changes nothing in the word (the step is invisible there). F = 0.15 and 0.3, and 0.02 and 0.05 for the edge. The prediction is pri…"
script = "scripts/analysis/sev/seam_row_step.py"
scripts = ["scripts/analysis/sev/seam_row_step.py"]
commit = "a0198e31"
verdict = "no / with reservations"
result = "no. The check finds a planted step directly from 2% of words (z above (b) 1.8 to 7.3, hand 1 at most 3.4; from 5% 6.6 to 13.6), by hidden position from 5% (z +37.3). The manuscript does not have d = 1 above (b) and (c) in any hand or form, with or without the hook (e.g. hand 3, standing: 5.4%, z 3.8 / 3.3 / 1.5 above (a) / (b) / (c)). Line start: from the extra sign to the first unit d = 1 in hand 3 24% against 19% (z +5.1), in hand 2 14% against 10%, it is carried mainly by the extra sign `y` before the bench gallows. The hidden position takes k = 13 in all hands and forms (standing hand 2: +0.0158 bits per word, z 14.7 / 17.9 above (b) / (c)), undecided. · I146: Step +1 along the row of seventeen between the first units of neighbouring words (front frames of ring 3 `o` → `l` → `d` → `r`): the manuscript does not have it (the check finds a planted step directly from 2% of words (z above the null with the seam 1.8 to 7.3, hand 1 at most 3.4; from 5% 6.6 to 13.6), by hidden position from 5% (z +37.3); the manuscript: d = 1 above the null with the seam and the null with the place in the line in no hand or form, with the hook `r`/`s` and without (hand 3, standing: 5.4%, z against shuffling / seam / place in the line 3.8 / 3.3 / 1.5); the hidden position takes k = 13 in all hands (standing hand 2: +0.0158 bits per word, z 14.7 / 17.9))"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Step +1 along the row of seventeen between the starts of neighbouring words (I146); docs/fakta/fakta.toml I146"
facts = ["I146"]
files = ["seam_row_step_hmm_hook.txt"]
data_in_git = true
filled = "auto"
```

Step +1 along the row of seventeen between the starts of neighbouring words (I146)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [seam_row_step_hmm_hook.txt](seam_row_step_hmm_hook.txt).
