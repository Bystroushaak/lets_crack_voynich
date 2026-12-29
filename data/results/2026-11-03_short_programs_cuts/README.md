# 2026-11-03 short_programs_cuts

```toml
name = "short_programs_cuts"
date = 2026-11-03
what = "Fixed cuts as families: an item under the thread is always cut in a program by one rule (34 rules without a choice, each a separate family); control numbers on f58r, cuts driven by state, list of programs and cost, practical test; neighbouring words of f58r differing only in the count of e/i."
question = "How many words of f58r do programs with a fixed cut write, in how many ways, are oil, okain, qokain, daiin, chol, shol writable, and does the cracker read a plant with a fixed cut?"
measure = "Writable word = some program (1 to 3 steps, P-A, gap letter) under some setting in one quadrant has pieces that compose it; share of the 373 words of f58r. In one way = some / every such program and setting composes it by a single decomposition. Practical test: threshold of practical.py (except for duplicates >= 0.85, exactly >= 0.70)."
null = "None: a count of what the rule can write; free cuts (thread, free) alongside as a comparison that reads anything."
control = "Whole items over all pieces of the wheel 0.614 = 61.4 % from the README of the cracker (agrees). Practical test: 12 plants of the program of the gate with a fixed cut unit, afterx, last2, favourable and valid draw, without scribe errors."
script = "scripts/bruteforcers/short_programs/cut_families.py"
commit = "5617b356"
verdict = "holds as a count; partly as a reading"
result = "No fixed rule alone writes oil next to okain/qokain except the sign under the thread (sign), which composes a word sign by sign. Rules by the thread write many words: unit 95 %, wprev2 93 %, before 83 %; whole items 42 %. A cut driven by state 'first piece of the word from the beginning of the item to the thread, the rest sign under the thread' writes 97 % of words and with one setting oil, okain, qokain and qokaiin. Practical test: legible on the screen 10 of 12 plants (unit 4/4, afterx 4/4, last2 favourable 2/2, valid 0/2 with a legible true key). f58r has 2 pairs of neighbouring words differing only in e/i (ar/air, chal/cheal), 5 up to a distance of 3."
facts = ["I263", "I264"]
files = ["coverage_run.txt", "list_run.txt", "cost_run.txt", "practical_cuts_run.txt", "practical_cuts_rows.jsonl", "ei_neighbours.tsv"]
data_in_git = true
filled = "by hand (agent blind_v2, cuts, 3 Nov 2026)"
```

**What was done.** RemoteFox 3 Nov: "I agree we should use a fixed cut, I just do not know which", "I do not know how you will take things like oil in the text when you cannot make weird cuts", "in the text then around it there will be okains and so on, where it again uses almost whole words". A fixed cut is the output of a program: the item on which the thread falls is cut in the whole program by one rule (`steps.FIXED_CUTS`). All the rules that can be stated without a choice are listed; none is chosen. Text: his reading of f58r, `sh` and `ch` signs of the wheel.

**Rules** (length by the thread first, then a window around the thread, then a fixed length from the edge of the item):

| rule | what the scribe copies | words of f58r: fixed quadrant / quadrant per letter / all pieces | in one way for some / for every | oil okain qokain qokaiin daiin chol shol | programs | core-hours |
|---|---|---|---|---|---|---|
| `item` | whole item | 0.421 / 0.483 / 0.614 | 0.421 / 0.383 | − − − − + − + | (wave w1) | |
| `sign` | sign under the thread | 0.981 / 0.997 / 1.000 | 0.979 / 0.920 | + + − − + + + | (wave w1) | |
| `run` | run of marks | 0.268 / 0.268 / 0.456 | 0.260 / 0.249 | − − − − + − − | (wave w1) | |
| `before` | from the beginning to the thread inclusive | 0.831 / 0.895 / 0.992 | 0.828 / 0.531 | − − − − + + + | 517 | 4.9 |
| `after` | from the thread to the end | 0.582 / 0.606 / 0.692 | 0.579 / 0.263 | − − − − + − + | 517 | 4.2 |
| `beforex` | before the thread, without the sign under the thread | 0.295 / 0.517 / 0.786 | 0.287 / 0.279 | − − − − − − + | 157 | 0.4 |
| `afterx` | after the thread to the end | 0.349 / 0.362 / 0.397 | 0.349 / 0.322 | − − − − + − − | 153 | 0.8 |
| `unit` | unit under the thread (the `a` family whole) | 0.952 / 0.957 / 0.957 | 0.952 / 0.491 | − − − + + + + | 501 | 6.8 |
| `unitbefore` | from the beginning to the end of the unit under the thread | 0.729 / 0.812 / 0.954 | 0.724 / 0.523 | − − − − + + + | 301 | 1.7 |
| `unitafter` | from the beginning of the unit under the thread to the end | 0.576 / 0.592 / 0.665 | 0.576 / 0.263 | − − − − + − + | 513 | 6.2 |
| `wnext2` | sign under the thread and the next | 0.863 / 0.877 / 0.933 | 0.861 / 0.386 | − + + + + + + | 516 | 6.3 |
| `wprev2` | previous and sign under the thread | 0.925 / 0.968 / 1.000 | 0.925 / 0.397 | − + + + + + + | 517 | 6.3 |
| `waround3` | previous, under the thread, next | 0.735 / 0.775 / 0.845 | 0.735 / 0.456 | − + + − + − + | 518 | 7.0 |
| `first1` .. `first6` | first n signs | 0.694, 0.496, 0.418, 0.440, 0.421, 0.421 (fixed quadrant) | | `first1`: chol, shol; `first2`, `first3`: shol; `first4` to `6`: daiin, shol | 3,066 | 20.3 |
| `last1` .. `last6` | last n signs | 0.375, 0.520, 0.493, 0.437, 0.424, 0.421 | | `last1`: shol; `last2`: okain, shol; `last3` to `6`: daiin, shol | 3,065 | 19.5 |
| `dropfirst1` .. `6` | without the first n | 0.000 to 0.193 | | nothing except daiin at n = 2 | 844 | 1.2 |
| `droplast1` .. `6` | without the last n | 0.003 to 0.123 | | nothing | 844 | 0.0 |
| `thread` (comparison) | every stretch across the thread | 1.000 / 1.000 / 1.000 | 0.992 / 0.029 | all | | |
| `free` (comparison) | every stretch | 1.000 / 1.000 / 1.000 | 0.791 / 0.029 | all | | |

Full rows with the median of decompositions over all pieces in `coverage_run.txt`. "Fixed quadrant" is exactly what some program with a fixed quadrant writes; "quadrant per letter" allows each letter a different quadrant, it is the upper bound of all paths and `any`. `first5`, `first6`, `last6` are almost a whole item (items have at most 7 signs).

**One rule, `oil` and `okain` at the same time** (some program under one setting and quadrant): of the fixed ones only `sign`, which composes every word sign by sign (and free cuts). `oil` is not written at all by any other fixed rule: a lone `i` gives only the sign under the thread from `aiin`; `unit` takes the `a` family whole. `qokain` is written by `wnext2`, `wprev2`, `waround3`, `qokaiin` in addition by `unit`.

**Cuts driven by state** (like paths by quadrants; main rules `item`, `sign` and 7 by thread = 9). Two families measured, fixed quadrant:

| family | how many | most words of f58r | writes oil with okain/qokain with one setting |
|---|---|---|---|
| first piece of the word A, the rest B (return at the beginning of the word) | 72 | `unit`→`sign` 0.981; `before`→`sign` 0.968; `unitbefore`→`sign` 0.968 | `before`→`sign` and `unitbefore`→`sign`: oil, okain, qokain, qokaiin; with `sign` as B another 5: oil and okain |
| A and B alternate per letter, free start | 36 | `sign`/`unit` 0.976; `sign`/`before` 0.938 | `sign`/`after`: oil and okain |

For every family with `sign` the freedom is mainly in the sign under the thread (a word composed sign by sign), not in the cut. Not measured, only counted: first piece of a line A, the rest B (72); alternation per word and per line (72; per word a word is whole by one rule, the coverage of a word = the union of two fixed ones); sequences of length 2 from the beginning of a word or line (216); cycles of length 3 (720, with a return 2,160); a cut by the last copied piece (length 1 or more → A / B: 72; a gallows in the piece → A / B: 72); a rule by the quadrant of the path (9^4 = 6,561); by place of the row 9^17 cannot be enumerated. The reading of cuts driven by state in the VM is not built (it wants a register of the phase of the cut as a path by quadrants).

**List of programs** (`list_run.txt`, `scripts/short_programs_w1cut.json`): 12,029 programs with a fixed cut, books different from one another and from wave w1 (whole items), fixed quadrant and `any`; 2,629 bases for paths. Gap `letter`, P-A.

**Cost** (`cost_run.txt`, one x86 core, sample: cheap stage on 10 programs of a family, full reading 1 per family, the time of the full reading averaged over families of the same kind: 48 s fixed quadrant and `any`, 84 s paths; rough): all rules with a fixed quadrant and `any` 86 core-hours, of which the rules by thread and windows 45. Paths by quadrants over bases with a cut: paragraph 25.5; +1/−1/+2 per letter, word, line 173; driven 221; cycles up to period 4 4,199; sequences from the beginning of a word or line 25,703. In total 30,407.

**Wave 1** (RemoteFox 3 Nov: "yeah, run it. we will try"; "copy two or three signs under the thread, basically cut off with the thread to the right or to the left"): rules by the thread and windows (`before`, `after`, `beforex`, `afterx`, `unit`, `unitbefore`, `unitafter`, `wnext2`, `wprev2`, `waround3`) in one quadrant (2,581 programs) and `any` (1,629), plus one quadrant per paragraph over their 903 bases; rules from the edge of the item (`first`, `last`, `drop…`) not. Jobs, cost and measured time are in the [README of paths](../2026-11-03_short_programs_walks/README.md), section "Wave 1".

**Practical test** (`practical_cuts_run.txt`; plant = program of the gate `q1+next2+thread4` with the output cut by the rule, the cracker searches the family of that rule and does not know the program, key or setting):

| plant | legible on the screen | place | true key legible |
|---|---|---|---|
| `unit`, favourable | 2/2 | 1, 1 | 2/2 |
| `unit`, valid | 2/2 | 1, 1 (true program 1st and 4th) | 2/2 |
| `afterx`, favourable | 2/2 | 1, 1 | 2/2 |
| `afterx`, valid | 2/2 | 1, 1 | 2/2 |
| `last2`, favourable | 2/2 | 1, 1 | 2/2 |
| `last2`, valid | 0/2 | | 2/2 (cracker 0.900 / 0.620 and 0.848 / 0.691, below the threshold exactly) |

Example (`unit`, favourable 1): truth `tre tpu resai iepecer unt prpt ercu`, read `tre tou resai ieoener unt orot ercu`.

**Limits.** The cracker in the test searches only the family of the rule with which it was written; whether the true rule wins among 34 families the test does not say. Without scribe errors. The cost has one full reading per family. Decompositions count also alternative spellings of a word (bench) as different paths.

**Neighbouring words differing only in the count of `e` or `i`** (`ei_neighbours.tsv`, material for the e/i step; the word without all `e` and `i` the same, the words different, in a paragraph one after another also across the end of a line): next to each other 2 pairs, `ar` / `air` (f58r.16, words 1 and 2) and `chal` / `cheal` (f58r.29, words 9 and 10); up to a distance of 3 words also `shar` / `sheear` (f58r.12 / f58r.13), `cheal` / `chal` (f58r.13), `cheky` / `cheekey` (f58r.24 / f58r.25).
