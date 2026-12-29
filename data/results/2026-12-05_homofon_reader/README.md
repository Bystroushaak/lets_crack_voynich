# 2026-12-05 homofon_reader

```toml
name = "homofon_reader"
date = 2026-12-05
what = "A many-to-1 reader: each word carries one letter determined by the class of the word (stem N4 + edit, or word type), the K most frequent classes are folded into 17 letters; the key searched on the odd pages of a section, the reading of the even pages through the battery"
question = "Can a continuous section of one hand be read as language when each word carries one letter and the K = 48 or 64 most frequent word classes stand many-to-1 for 17 letters?"
measure = "C (bits of Latin per letter after the battery solver) and E (share of letters in Latin shapes of 3 or more letters) on held-out pages; on the side the reader's own value `order` (trigram minus unigram per held-out letter), which does not decide"
null = "by the same code, 20 draws each, every draw with its own key search and its own run of the solver: `line` (words within a line in a new order, first and last in place), `deal` (classes dealt among word types with the class sizes kept); supplement `all` (the whole section shuffled), on which the verdict does not stand"
control = "probe of strength and gate with a planted text before the manuscript: Latin on the shape of the manuscript passes from 12 pages (4,481 and 5,589 words), on 3 pages and on 376 words it does not; the axis \"words outside K as one common class\" never passes"
script = "workbench/b0/2026-12-05_homofon/homofon_run.py (common homofon_common.py; example homofon_show.py); components scripts/box/battery/many_to_one.py, scripts/box/control/line_nulls.py, scripts/box/plaintext/folded17.py"
commit = "see git log"
verdict = "no (on 12 pages of hand 2 and hand 3, axis \"skip\", Latin; Italian, Occitan and Middle High German on K64): none of the 11 registered views reads, both hands lie in the nulls; f57r + f66r and lengths 1,000 to 1,500 words undecided (the gate failed there, not measured)"
result = "manuscript: C above all 20 draws of both nulls and at the same time E above all 20 draws in none of the 22 cells; z against `line` for C −1.4 to +2.5, for E −0.9 to +2.1 (the weakest recognized plant: C 3.9 and 5.2, E 1.4 and 1.6). Hand 2 lies at the upper edge of the nulls (C above 16 to 20 draws of `line` in 7 of 8 Latin views), hand 3 in the middle (0 to 11)"
facts = ["I419"]
files = ["registration.json", "registration_void_1.json", "probe.jsonl", "gate.jsonl", "manuscript.jsonl", "verdict_run.txt", "show_run.txt"]
data_in_git = true
filled = "builder (branch homofon_1205), 5 Dec 2026"
```

**Where the brief comes from.** A brief relayed through the outer reader, wording not verified. In the background stand: F27 / F29 / F30 (a table word type → letter with a free key gives nothing above a shuffled text), I117 (7,000 types), I398 (word for word by units), I386 / I397 (what the blind null `words` is for), I412 (the edit of a word carries ~0.4 of a letter per word). New here is only a fixed small K and a many-to-1 key into 17 letters.

**Question.** Word → class → letter. The class is a pair (stem N4, edit) by `workbench/b0/2026-12-04_kmen/stem_common.py` (edit = prefix, runs of `e`, ending), or the whole word type. The K most frequent classes carry the letters of the alphabet `a b c d e f g i l m n o p r s t u` (`j y` → `i`, `v w` → `u`, `k q` → `c`, `x z` → `s`, no `h`), several classes may carry the same letter.

## How it is read

- **Text** only from `box.sources`, the first reading of a word (`ch`, `sh` signs of the wheel, a gallows bench one unit). Hand 2: f75r to f80v (12 pages of the quire with the baths, 4,481 words). Hand 3: f103r to f108v (12 pages of the section with stars, 5,589 words); hand 3 has no page in the quire with the baths.
- **Split** by pages in turn: the 1st, 3rd, 5th … page of the section is for learning, the 2nd, 4th, … the held-out part. K classes are the K most frequent classes of the learning part. A word of the held-out part whose class is not among them is a word outside K like any other (the same rule for the manuscript, the plant and the nulls).
- **Axes** (16): K 48 / 64; unit pair / type; words outside K omitted / one common class with a letter of its own; with the merging `e o d y` → `e d y` (the inserted `o` taken out, the rule of the probe `2026-12-04_vlozene_o`) / without.
- **Search** (`box.battery.many_to_one`): score = trigram of the language over letters + a channel of homophones (a class by its frequency among the classes of the same letter); 20 starts, annealing by single moves (100 temperatures, 40 moves per class), climbing, 10 kicks. The same budget for the manuscript, the plants and every draw of every null.
- **The end is the battery.** The held-out letters go as `decrypt.Reading` (section = held-out page, every read word of the manuscript is a word of one place) into `decrypt.solve(shifts=False)`, which freely relabels the 17 classes of letters (the order of the alphabet is the solver's business), and `decrypt.segment`. On the text itself also `decrypt.measure(null="words")`.
- **How I deal with the blindness of the null `words`** (I386 / I397): there the null `words` leaves the solver whole Latin words. Here every word has one place, so `words` scatters single letters: it is not blind, on the contrary it is lenient (any order passes it). The verdict therefore stands on the nulls of this experiment, which hold the words of each line and go the same way including the solver.
- **Plant** (`homofon_common.planted`): a held-out text of a language written on the shape of the manuscript. The homophones are the K most frequent classes of the section with their frequencies; letters get them so that the sums fit the language. A word of the section that is in K carries another letter; a word outside K stays as the manuscript has it. Lines, pages, places of words outside K and the entropy of classes are the manuscript's (hand 2, K48: 5.30 bits manuscript, 5.26 plant). A repeated letter is written by the same class and a word is moreover doubled so often that the share of equal neighbours among the read words fits the manuscript (hand 2: manuscript 0.054, plant 0.048). Forms: the class drawn by frequency (`free`) / preferably the nearest after the class before it on a fixed circle (`near`); clean / 5 % local errors (half a wrong class, half a swapped neighbouring word).

## Probe of strength and gate

Probe (`probe.jsonl`, only search and null `line`, Latin; "passes" = `order` above all 20 draws and z ≥ 5):

| length | axis outside K | hand 2 | hand 3 | letters back | held-out letters |
|---|---|---|---|---|---|
| f57r + f66r, 376 words | omit | 0 of 8 | | 0.00 to 0.35 | 20 to 25 |
| f57r + f66r, 376 words | common class | 0 of 8 | | 0.00 to 0.21 | 87 |
| 3 pages, 1,303 / 1,434 words | omit | 1 of 8 | 0 of 8 | 0.24 to 0.91 | 149 to 220 |
| 6 pages, 2,345 / 2,689 words | omit | 6 of 8 | 1 of 8 | 0.22 to 0.90 | 418 to 554 |
| 12 pages, 4,481 / 5,589 words | omit | 8 of 8 | 8 of 8 | 0.91 to 1.00 | 941 to 1,145 |
| 3, 6 and 12 pages | common class | 0 of 8 | 0 of 8 | 0.00 to 0.34 | 324 to 2,817 |

Gate through the battery (`gate.jsonl`, both nulls; 45 cells):

- **376 words:** no. Letters back 0.09, held-out part 23 letters, C and E under the median of the nulls. **f57r + f66r is not measured as a separate text.**
- **3 pages:** no. For hand 2 the search returns the key (0.92), but the battery on 149 letters does not see (E above 3 and 1 of 20 draws). **The lengths of 1,000 to 1,500 words from the original brief the gate did not recognize**, no verdict is given for them.
- **12 pages, "omit":** the basic plant read in 16 of 16 cells (C −3.53 to −3.98 against nulls around −4.6; E 0.50 to 0.70 against 0.42). Forms `near` and 5 % errors: 11 of 12 (hand 2, K48, `free` with errors: E above 19 of 20 draws of `deal`). Other languages: hand 2 6 of 6, hand 3 only K64 (at K48 E above 19 of 20). That is why Italian, Occitan and Middle High German are registered only at K64.
- **12 pages, "common class":** no (letters back 0.22 and 0.07; C above 18 and 15 draws). That axis contradicts itself: words outside K are 41 to 59 % of the words, so the text would have almost half the letters the same; Latin cannot be written so and the plant carries the message in it only in the words in K. It is not run on the manuscript.

> !! **Change of the gate rule, made on the plants before registration and before the manuscript.** I had put into the code in advance the rule from `2026-11-24_wordwise_units`: read = C and E above all draws and z ≥ 5 against both nulls. On the plants it turned out that E stands above all 20 draws but with a small z (the draws of E have a large variance): the rule would have read 7 of 16 basic plants even though the key comes back at 0.91 to 1.00. I took the rank rule: **read = C and E above all 20 draws of both nulls**. A false pass estimated from the stored draws (each draw as a text against the other draws of both nulls): 4 of 1,680. The old rule stays in every row as `read_z5`.

## Registration

`registration.json` (sha256 `e424f716…`, written after the gate and before the first run on the manuscript, with fingerprints of eight files and of the reading layer; the manuscript run verifies it and refuses after a change of a file). `registration_void_1.json` is void: the shell erased one word from its note; the rules, cells and fingerprints are the same and the manuscript did not run under it.

Verdict in advance: "reads" = a view (axis × language) read in both hands and each of (C and E against `line` and `deal`) at least as good as the weakest plant that the gate recognized has on that hand; "no" = the hands are not read and the gate recognized the plant of the same view, hand and length; "undecided" = the gate did not pass there, and such axes and lengths are not run on the manuscript. There are 11 views (8 axes "omit" in Latin, three more languages at K64), each needs both hands.

## Manuscript

`manuscript.jsonl`, `verdict_run.txt`; 22 cells. Text | z against `line` / `deal` | above how many of 20 draws:

| view | hand 2 C | hand 2 E | hand 3 C | hand 3 E |
|---|---|---|---|---|
| K48 pair, Latin | −4.52 \| +0.8 / +1.9 \| 18 / 20 | 0.45 \| +0.7 / +0.7 \| 18 / 19 | −4.73 \| −0.1 / +0.4 \| 8 / 15 | 0.39 \| −0.2 / −0.4 \| 8 / 6 |
| K48 pair with merging | −4.57 \| +1.1 / +1.4 \| 18 / 20 | 0.45 \| +0.9 / +0.6 \| 20 / 16 | −4.74 \| −0.2 / +0.8 \| 8 / 17 | 0.44 \| +0.7 / +0.6 \| 16 / 16 |
| K48 type | −4.60 \| +0.6 / +1.6 \| 17 / 20 | 0.43 \| +0.3 / +0.6 \| 16 / 16 | −4.81 \| −0.5 / −0.2 \| 5 / 6 | 0.44 \| +0.7 / +0.5 \| 16 / 14 |
| K48 type with merging | −4.47 \| +2.5 / +2.5 \| 20 / 20 | 0.42 \| +0.4 / +0.0 \| 14 / 10 | −4.73 \| +0.1 / +0.5 \| 11 / 16 | 0.43 \| +0.5 / +0.1 \| 15 / 11 |
| K64 pair, Latin | −4.65 \| +0.6 / +0.8 \| 16 / 17 | 0.44 \| +1.0 / +0.2 \| 17 / 13 | −4.82 \| −1.4 / −0.2 \| 0 / 9 | 0.43 \| +1.0 / +0.6 \| 18 / 17 |
| K64 pair with merging | −4.63 \| +1.3 / +1.4 \| 19 / 19 | 0.41 \| +0.2 / +0.0 \| 11 / 10 | −4.80 \| −1.0 / +0.1 \| 2 / 12 | 0.40 \| −0.3 / −0.4 \| 8 / 5 |
| K64 type | −4.77 \| −0.9 / −0.2 \| 3 / 4 | 0.39 \| −0.7 / −0.5 \| 3 / 5 | −4.84 \| −0.8 / −0.5 \| 3 / 3 | 0.37 \| −0.9 / −1.5 \| 3 / 1 |
| K64 type with merging | −4.59 \| +0.9 / +1.2 \| 20 / 20 | 0.41 \| +0.0 / −0.2 \| 10 / 8 | −4.83 \| −0.6 / −0.2 \| 5 / 6 | 0.39 \| −0.1 / −0.7 \| 9 / 3 |
| K64 pair, Italian | z +0.1 / +0.3 \| 11 / 12 | z −0.6 / −0.5 \| 7 / 7 | z −0.6 / −0.2 \| 3 / 9 | z +0.8 / +1.1 \| 18 / 19 |
| K64 pair, Occitan | z −0.1 / +0.1 \| 8 / 10 | z +2.1 / +1.7 \| 20 / 20 | z −1.4 / −0.5 \| 0 / 7 | z +0.2 / +0.0 \| 13 / 10 |
| K64 pair, Middle High German | z −0.3 / +0.3 \| 9 / 12 | z −0.1 / −0.4 \| 9 / 6 | z −0.6 / +0.1 \| 2 / 14 | z +1.7 / +1.9 \| 20 / 20 |

The weakest plant that the gate recognized (z): hand 2 C 3.9 / 2.4 and E 1.4 / 1.7; hand 3 C 5.2 / 3.0 and E 1.6 / 1.1. Plants have C −3.5 to −4.0 and E 0.50 to 0.70.

**Verdict by registration: no.** Literally: "no: the hands are not read and the gate read the plant of that axis, language, hand and length". It reads 0 of 11 views. It holds for 12 pages of each hand, the axis "omit" and four languages of the search; for f57r + f66r and for sections of 1,000 to 1,500 words it is **undecided** (the instrument is blind at that length).

- **The cheaper explanation first:** how much the distribution of frequencies of the K classes alone gives without order is said by the null `all`. Hand 2, K48: text C −4.52, `all` −4.66, `line` −4.62; E 0.45 / 0.41 / 0.41. Hand 3: text −4.73, `all` −4.65, `line` −4.72; E 0.39 / 0.43 / 0.40. The nulls `all` and `line` lie on each other: almost all that the battery sees in the manuscript is given by the frequencies of the classes, and a many-to-1 key brings them to Latin for free (C around −4.6 and E around 0.41 is had by a completely shuffled text too).
- **Hand 2 is not exactly in the middle of the nulls.** C is above 16 to 20 draws of `line` in 7 of 8 Latin views and the own `order` above 17 to 20 draws in 7 of 8; hand 3 lies in the middle. The shift is small (C by 0.04 to 0.21 bit above the median of the null, the plant by 0.7 to 1.0) and does not hold in E. It is the order of words within a line of hand 2 that the null `line` destroys; language according to the battery it is not.
- **The battery on the reading itself** (`measure(null="words")`, the lenient null): hand 2 K48 C z 2.1, E z 1.1, the best language in 27 "Catalan" z 2.3; hand 3 C z 0.1, E z 0.0. The best language is different in every cell (Catalan, Navarrese, Low German, Leonese, Lombard …), z 0.8 to 2.5.
- **What the solver writes** (hand 2, K48, held-out pages): "iaacummiariucercdstueecsiusespsueruascuiitseetaaurauemauuuseeoacuuenenaraieieis…". Share of letters in Latin shapes of 3 or more letters 0.45 (nulls 0.41, plant 0.54).

## A finding about the brief: two axes are almost empty

- **The unit.** Pair (stem N4, edit) and word type give almost the same classes: hand 2 (3 pages) 452 against 454, hand 3 665 against 667, f57r + f66r 282 against 282. The edit together with the stem determines the word except for `f` / `p`. "Pair" and "type" are not two views but almost one twice.
- **Merging `e o d`.** In hand 2 it does not reach the K most frequent classes (coverage of K48 0.537 with it and without); in hand 3 it raises the coverage from 0.414 to 0.421. Words in `-eody` are not among the frequent ones in the baths and stars.

## Example on words

`show_run.txt`. f57r and f66r are not pages of the hands on which the keys were searched: the key is class → letter and reads every word whose class is among K; the others are outside K (`.`). On f57r + f66r nothing was searched. The letters are classes of letters (the solver relabels them), not a claim that `a` is a. On the side the key of one draw of the null `line` of the same cell.

Key of hand 2 (K48, pair, Latin; highest lowest of hand 2, 0.69):

```
f66r.54   slovo      třída (kmen + úprava)   klíč  nula
          qokeeody   keoy + qo/e2/dy         .     .
          qokeody    keoy + qo/e1/dy         .     .
          qokeody    keoy + qo/e1/dy         .     .
          qokar      kar + qo/e-/-           u     n
          sheky      sheky + -/e1/y          .     .
          qokeeody   keoy + qo/e2/dy         .     .
          okedy      ky + o/e1/edy           .     .
          kodary     kodary + -/e-/y         .     .
          klíč: ...u....      nula: ...n....
f57r.1    poeeockhey odain cheop sheody shocfhey dy sheep sheody eodam
          klíč: .....t...     nula: .....r...        (jen `dy`)
f57r.2    daiir air chety cheo ckhy chockhy cheotey sh kchey s odaiin shey
          klíč: ...........i  nula: ...........e     (jen `shey`)
f57r.3    qokeeody cheooky qokeody sheey okeody cheody cheeody cheekeody
          klíč: ...m....      nula: ...d....         (jen `sheey`)
f57r.4    dchos cheocthy cheody qoteeody octhody okeeody chteody cheody s
          klíč: .........     nula: .........
f57r.5    qokcho daiin cheeodam
          klíč: .e.           nula: .i.              (jen `daiin`)
```

Key of hand 3 (K48, type with merging, Latin; highest lowest of hand 3, 0.07), where `qokeody` is read as the class `qokedy`:

```
f66r.54   qokeeody qokeody qokeody qokar sheky qokeeody okedy kodary
          klíč: tssr.tu.      nula: orro.ou.
f57r.1    klíč: ...e...e.     nula: ...e...e.        (`sheody` dvakrát)
f57r.3    qokeeody cheooky qokeody sheey okeody cheody cheeody cheekeody
          klíč: t.suue..      nula: o.rtui..
```

The key of the baths reads 5 of the 49 words of these six lines. Not because the letter would not fit, but because words in `-eody` are not among the 48 classes of the baths at all. With the merging the line `f66r.54` reads as "t s s r . t u .": babble rewritten into letters, as in I398.

## Where it breaks and one hypothesis from the place in the text

- The reader stands on the class of a word being a stable unit across pages. `f66r.54` shows that it is not: `qokeeody qokeody qokeody qokar sheky qokeeody` has in the baths a twin `f75r.38` `qokeedy qokeedy qokedy qokedy qokeedy ldy`. After taking out `o` it is the same frame (two `e`, one, one, …, two `e`), only f66r has `o` before `dy` on every word and the baths on none.
- > ?? Hypothesis (mine, not measured): the inserted `o` before `dy` is not a part of a unit that would carry a letter, but a setting of a stretch; the unit is the stem with the count of `e`, and the babbling frame `ee e e … ee` is the same sequence of steps written on f66r with `o` and on f75r without it. A test in place, not statistics: take the frame of `f75r.38` and `f66r.54` word by word and find in the VM a setting under which the same program of three steps writes both lines and they differ only by one switch (`o` before `dy`); then the same unchanged one line further (`f66r.55`, `f75r.39`). If the switch had to be different for every word, the hypothesis falls.

## What I did not do or narrowed

- **Length.** The brief wanted 1,000 to 1,500 words per hand; the gate did not pass there, the verdict is for 12 pages (4,481 and 5,589 words). The gate through the battery on 6 pages I did not run (only the probe).
- **Hand 3** is not from the quire with the baths (it has no page there), but from the stars.
- **f57r + f66r** not measured (the gate on 376 words did not pass); the example reads them with foreign keys.
- **The null holding both neighbours through `dealt_values`** from the first wording of the brief is not there: the corrected brief replaced it with the nulls `line` and `deal`. `dealt_values` would deal the edit among words of the same stem; for a unit that is almost a word type it would be almost the null `deal`.
- **Languages other than Latin** only at K64 pair; the battery (solver and dictionary) is Latin, the other languages see only its test A.
- **One seed** of the search per cell, one plant per cell of the gate. The rule "above all 20 draws" has a resolution of 1 / 21.
- **A section as one key:** there is one key per 12 pages. A key that changes by page or paragraph (a setting of the wheel) this reader does not see; that is a limit of the verdict, not a part of it.
- 17 letters and folding the language model: an idea taken from the probe of another agent (`disc_offset_unrotator.py`), written again as `box.plaintext.folded17` with tests; her numbers not used.

## How to run it

From `data/`, one process; each command processes the cells that are not yet in the `.jsonl` and ends after `--minutes` (run again):

```
X="PYTHONPATH=../scripts:../workbench/b0/2026-11-25_poradi:../workbench/b0/2026-12-04_kmen:../workbench/b0/2026-12-05_homofon"
env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-05_homofon/homofon_run.py probe
env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-05_homofon/homofon_run.py gate --pages 12 --short
env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-05_homofon/homofon_run.py register --pages 12 --note '...'
env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-05_homofon/homofon_run.py manuscript
env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-05_homofon/homofon_run.py verdict > results/2026-12-05_homofon_reader/verdict_run.txt
env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-05_homofon/homofon_show.py > results/2026-12-05_homofon_reader/show_run.txt
```

Tests: `timeout -s KILL 300 ~/voynich_venv/bin/python3 -m pytest tests/box/battery/test_many_to_one.py tests/box/test_control_line_nulls.py -q` from the root with `PYTHONPATH=scripts` (11), and from `data/` with the paths up `../workbench/b0/2026-12-05_homofon/test_homofon_common.py` (9). After a change of `many_to_one_native.c` build again: `python -c "from box.battery import many_to_one; many_to_one.build()"`.

Computation: probe 57 min, gate 175 min, manuscript 121 min, one process; about 5.9 core-hours (x86).
