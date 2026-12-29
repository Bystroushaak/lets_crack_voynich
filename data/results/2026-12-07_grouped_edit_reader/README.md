# 2026-12-07 grouped_edit_reader

```toml
name = "grouped_edit_reader"
date = 2026-12-07
what = "Grouped edit reader: the stem of a word is only a carrier, the edit of a word (prefix, number of `e`, ending) gives a small digit and k digits of neighbouring words (k = 2, 3, 4) give one of 17 letters by a many-to-1 key; the key searched on the odd pages of a section, the even ones read through the battery"
question = "Can 12 pages of hand 2 and 12 pages of hand 3 be read as a language when one letter of the plaintext is spread over the edits of 2, 3 or 4 neighbouring words?"
measure = "C (bits of Latin per letter after the battery solver) and E (share of letters in Latin forms of 3 or more letters) on held-out pages; alongside the reader's own value `order` (trigram minus unigram per held-out letter), which does not decide"
null = "same code, 20 draws each, every draw with its own key search over all k phases and its own solver run: `stem` (edits dealt among words of the same stem N4 on a page), `line` (words within a line in a new order, the edge ones in place)"
control = "strength probe and gate with planted Latin before the manuscript, the plant in two forms (stems in place / whole words dealt anew, which keep the profile of the manuscript): the probe found the plant in 351 of 360 cells (3, 6 and 12 pages), the gate read the clean plant in 117 of 117 cells, with 5% errors in 58 of 60; `k4ending` undecided (in hand 2 the digit is given by the stem and the null `stem` is identical with the text)"
script = "workbench/b0/2026-12-07_skupiny/grouped_run.py (demo grouped_show.py, description grouped_repeats.py); component scripts/box/battery/edit_digits.py; further box.battery.many_to_one, box.control.dealt_values, box.control.line_nulls, box.plaintext.folded17"
commit = "see git log"
verdict = "no (27 views in Latin, every word carries a digit; and 25 views of the addendum: Italian, Occitan, Middle High German and an axis with skipped words): no view reads, both hands lie in the nulls; `k4ending` and 29 views of the addendum undecided (the gate did not recognise the plant there, not measured)"
result = "manuscript: C and E above all 20 draws of both nulls in 0 of 54 cells of the base and in 0 of 50 cells of the addendum; C −4.28 to −4.90 (nulls around −4.6, plants −3.2 to −3.5), E 0.36 to 0.54 (nulls 0.42, plants 0.67 to 0.85); z against the nulls for C −2.5 to +2.3, for E −2.0 to +3.1 (weakest read plant: C 4.0, E 2.5)"
facts = ["I421"]
files = ["registration.json", "registration_void_1.json", "registration_addition.json", "probe.jsonl", "gate.jsonl", "manuscript.jsonl", "verdict_run.txt", "verdict_addition_run.txt", "show_run.txt", "repeats_run.txt", "profile_run.txt"]
data_in_git = true
filled = "builder (branch skupiny_1207), 7 Dec 2026"
```

**Where the assignment came from.** A hypothesis of the outer reader, written in `remotefox/remotefox_otoceni_a_uprava.md`, section 7; it is not RemoteFox's thesis, on 7 Dec 2026 he gave the go-ahead to try it ("well, can we try this then? and what she wrote"). It starts from his sentence "the wheel gives a carrying stem, the message sits in its edit" and develops it: an edit carries about 1.8 bits per word (I412), so a letter is spread over 2 to 4 neighbouring words; a reader one word at a time is blind to that (I413). The outer reader tried it with a probe outside the repo; her numbers are not used here, this is an independent build. It follows I419 (the same 12 + 12 pages, the same key search and gate rule).

## How it is read

- **Text** only from `box.sources`, first reading of the word. Hand 2: f75r to f80v (4,481 words). Hand 3: f103r to f108v (5,589 words). Pages alternately: 1st, 3rd, … training, 2nd, 4th, … held-out part.
- **Stem and edit** (`box.battery.edit_digits`): stem N4 according to the probe `2026-12-04_kmen`; an edit has three components, the prefix (nothing, `o`, `qo`, `y`), the number of `e` after the prefix (3 and more is 3) and the ending without `e` (nothing, `y`, `dy`, `ain`, `aiin`). `qokeedy` = stem `k y`, edit `qo` / 2 / `dy`.
- **State rule, written in advance:** the values of a component are put into b bins so that the entropy of the bins is the largest (for the number of `e` only cuts that keep the order 0 < 1 < 2 < 3; ties are decided by a fixed order). The views are built separately for each hand from the frequencies of the edits of its training pages and are then a fixed function of the word (the same for the manuscript, plants and nulls). The full wording of the bins of both hands is in `registration.json`, field `views`.
- **Views** (10): `k2s4`, `k2s6`, `k2s8` (two words; the states are the product of the bins of the components, of all decompositions the one with the most even digit; 16, 36, 64 pairs), `k3prefix`, `k3e`, `k3ending` (three words, three bins of one component; 27 triples), `k3sum` (sum of three components mod 3), `k4ending`, `k4e`, `k4prefix` (four words, two bins; 16 quadruples). Hand 2, for example: `k2s4` = ending `-` | `y` | `dy` | `ain aiin`; `k3e` = 0 | 1 | 2 and more; `k4prefix` = no prefix | `qo o y`.
- **Reset and phase:** the phase of the grouping is zeroed at a line / paragraph / page (three forms, 30 views in all). The first k-tuple of a section starts at word 0 to k−1: one phase for the whole text, all k are searched and the one with the best score per letter in training is taken; likewise for plants and every draw of the nulls.
- **Every word is read.** The words of an incomplete k-tuple at the edge of a section carry nothing: for plants 0 to 16% of the words, for the manuscript 0 to 50% (most for `k4` by lines with phase 3).
- **Search** (`box.battery.many_to_one`): a k-tuple is a symbol, key symbol → one of 17 letters (`box.plaintext.folded17`), Latin trigram + homophone channel; 20 starts, 100 temperatures, 40 moves per symbol, 10 kicks. A symbol that training did not have is not read in the held-out part.
- **The end is the battery:** held-out letters as `decrypt.Reading` (section = page, letter = word at one place), `decrypt.solve(shifts=False)` and `decrypt.segment`.
- **Nulls** (20 draws, each with its own search and solver): `stem` = edits dealt among words of the same stem N4 on a page (`box.control.dealt_values`, null a; it keeps the stems and frequencies of edits, destroys the order; 75% of the words of hand 2 and 66% of hand 3 can move); `line` = words within a line in a new order, the edge ones in place (`box.control.line_nulls`).
- **Read** = C and E above all 20 draws of both nulls (rule of I419). z is alongside and does not decide; it is in σ of the nulls (the newer `z_against`), it is not compared with the numbers of I419 without recomputation.

## The plant and its profile

Latin written by the same rule to the shape of the manuscript (lines, paragraphs, pages), phase 0. The code gives every symbol a letter (symbols by expected frequency from the digits of the manuscript, the largest first to the letter that is most lacking). Two forms, because the first does not keep the profile of the manuscript:

- **`edits`** (the assignment: stems in place, edits rewritten; the symbol of a letter is drawn according to the share of digits within the stems of the k-tuple, the edit from the edits of the same stem, and when the stem has none, from all). The entropy of the edit after the stem comes out 1.8 to 2.8 bits against 1.39 (hand 2) and 1.38 (hand 3) in the manuscript; 19 to 59% of the words get an edit that their stem does not have in the text. The message forces the digit, in the manuscript the stem largely predetermines it.
- **`words`** (keeps the profile: whole words of a page are dealt anew so that the digits carry the message; the order of the stems is destroyed, not the binding of the edit to the stem). The entropy of the edit after the stem 1.34 to 1.52; foreign words 1 to 11%; frequencies of digits within 0.03 of the manuscript, except for the prefix views (the most frequent state of `k3prefix` 0.59 against 0.69, `k4prefix` 0.64 against 0.69: Latin wants the symbols more even than the prefix is dealt).
- Share of the same neighbouring edits in a line: manuscript 0.108 and 0.124, plants 0.054 to 0.102. The share of the same neighbouring digits is in `profile_run.txt`: the manuscript is mostly higher than the plant (up to 0.13 for `k3prefix`), for the views from the number of `e` about the same.
- Side form: 5% local errors (half a random edit, half swapped neighbouring words of a line).

## Strength probe and gate

Probe (`probe.jsonl`, only plants, search and the null `stem`; "found" = `order` above all 20 draws):

| length | words (hand 2 / 3) | found | letters back | held-out letters |
|---|---|---|---|---|
| 3 pages | 1,303 / 1,434 | 117 of 120 | 0.64 to 1.00, median 0.95 | 67 to 227 |
| 6 pages | 2,345 / 2,689 | 117 of 120 | 0.84 to 1.00, median 0.97 | 210 to 664 |
| 12 pages | 4,481 / 5,589 | 117 of 120 | 0.91 to 1.00, median 1.00 | 427 to 1,407 |

The nine cells not found are `k4ending` in hand 2 for the form `words`: the bins are `- ain aiin` against `y dy`, and that is a property of the stem N4 (the stem ends in `y`, or not). The null `stem` does not move such a digit, the draws are identical with the text (while the key returns from 0.85 to 1.00). `k4ending` is therefore **undecided** and was not run on the manuscript; that view in fact does not say "edit" but "stem".

Gate through the battery (`gate.jsonl`, 12 pages, both nulls):

- clean plant `edits`: read 60 of 60 (C −3.19 to −3.48, E 0.67 to 0.85, letters back 0.94 to 1.00);
- clean plant `words`: 57 of 57 (C −3.19 to −3.40, E 0.70 to 0.85, letters back 0.91 to 1.00);
- `edits` with 5% errors: 58 of 60 (letters back 0.76 to 0.93; unread `k4ending` by lines in hand 2, C above 19 draws of `stem`, and `k4e` by lines in hand 2, E above 13 and 18 draws);
- nulls of the plants: C around −4.5, E around 0.42. The weakest read plant: z for C 4.0, for E 2.5 (with errors; clean plants C 4.0, E 3.6).

## Registration

`registration.json` (sha256 `5539f0f4…`, 27 views, written after the gate and before the first run of the reader on the manuscript, with fingerprints of the script, six modules of the box and the reading layer; the manuscript run got a fingerprint of the environment and would refuse with another). A separate file with fingerprints as for I419, not `box.control.run`: the cells ran by pieces outside one process. `registration_void_1.json` is void: the fingerprint counted the C source of the search, which machines with the computation do not have; the rules, views and cells are the same and the manuscript did not run under it. The gate ran with a script that differs from the registered one only in the fingerprint function. `registration_addition.json` (sha256 `3d163a98…`): the addendum below, written after its own gate and before its own run.

## Manuscript

`manuscript.jsonl`, `verdict_run.txt`. Value | above how many of 20 draws `stem` / `line`:

| view | reset | hand 2 C | hand 2 E | hand 3 C | hand 3 E |
|---|---|---|---|---|---|
| `k2s4` | line | −4.55 \| 12 / 11 | 0.39 \| 4 / 3 | −4.64 \| 10 / 10 | 0.44 \| 19 / 19 |
| `k2s4` | paragraph | −4.46 \| 19 / 17 | 0.41 \| 4 / 7 | −4.74 \| 1 / 1 | 0.42 \| 12 / 15 |
| `k2s4` | page | −4.60 \| 6 / 6 | 0.37 \| 1 / 1 | −4.46 \| 20 / 18 | 0.40 \| 7 / 9 |
| `k2s6` | line | −4.54 \| 19 / 18 | 0.44 \| 17 / 16 | −4.75 \| 0 / 5 | 0.43 \| 12 / 16 |
| `k2s6` | paragraph | −4.59 \| 18 / 16 | 0.45 \| 18 / 14 | −4.75 \| 4 / 6 | 0.37 \| 2 / 1 |
| `k2s6` | page | −4.56 \| 14 / 20 | 0.46 \| 16 / 20 | −4.78 \| 2 / 5 | 0.42 \| 16 / 14 |
| `k2s8` | line | −4.77 \| 2 / 0 | 0.39 \| 2 / 3 | −4.90 \| 0 / 0 | 0.37 \| 3 / 0 |
| `k2s8` | paragraph | −4.78 \| 4 / 0 | 0.44 \| 13 / 15 | −4.77 \| 7 / 9 | 0.39 \| 8 / 5 |
| `k2s8` | page | −4.71 \| 17 / 11 | 0.42 \| 14 / 11 | −4.82 \| 5 / 8 | 0.42 \| 15 / 12 |
| `k3prefix` | line | −4.33 \| 19 / 12 | 0.42 \| 4 / 2 | −4.47 \| 3 / 9 | 0.39 \| 1 / 3 |
| `k3prefix` | paragraph | −4.28 \| 17 / 20 | 0.41 \| 3 / 3 | −4.40 \| 11 / 16 | 0.47 \| 13 / 16 |
| `k3prefix` | page | −4.39 \| 11 / 8 | 0.47 \| 17 / 15 | −4.44 \| 8 / 10 | 0.45 \| 11 / 8 |
| `k3e` | line | −4.45 \| 13 / 17 | 0.40 \| 5 / 4 | −4.53 \| 16 / 19 | 0.45 \| 13 / 14 |
| `k3e` | paragraph | −4.56 \| 16 / 18 | 0.44 \| 14 / 14 | −4.65 \| 6 / 6 | 0.41 \| 6 / 2 |
| `k3e` | page | −4.60 \| 6 / 11 | 0.44 \| 16 / 16 | −4.60 \| 14 / 14 | 0.49 \| 20 / 20 |
| `k3ending` | line | −4.56 \| 11 / 3 | 0.46 \| 14 / 18 | −4.57 \| 8 / 14 | 0.38 \| 1 / 4 |
| `k3ending` | paragraph | −4.62 \| 5 / 2 | 0.49 \| 20 / 20 | −4.56 \| 17 / 19 | 0.42 \| 15 / 12 |
| `k3ending` | page | −4.75 \| 0 / 0 | 0.41 \| 10 / 11 | −4.64 \| 4 / 8 | 0.36 \| 2 / 0 |
| `k3sum` | line | −4.57 \| 6 / 5 | 0.40 \| 8 / 7 | −4.61 \| 6 / 7 | 0.39 \| 4 / 5 |
| `k3sum` | paragraph | −4.47 \| 18 / 18 | 0.40 \| 7 / 4 | −4.69 \| 3 / 2 | 0.38 \| 2 / 3 |
| `k3sum` | page | −4.58 \| 10 / 12 | 0.38 \| 1 / 0 | −4.55 \| 14 / 16 | 0.38 \| 3 / 2 |
| `k4e` | line | −4.41 \| 7 / 3 | 0.37 \| 6 / 6 | −4.62 \| 2 / 5 | 0.44 \| 15 / 12 |
| `k4e` | paragraph | −4.49 \| 16 / 18 | 0.41 \| 8 / 8 | −4.58 \| 10 / 13 | 0.40 \| 7 / 8 |
| `k4e` | page | −4.64 \| 3 / 6 | 0.40 \| 6 / 12 | −4.47 \| 18 / 20 | 0.45 \| 13 / 16 |
| `k4prefix` | line | −4.30 \| 10 / 8 | 0.42 \| 6 / 5 | −4.49 \| 4 / 1 | 0.39 \| 2 / 1 |
| `k4prefix` | paragraph | −4.34 \| 11 / 16 | 0.46 \| 17 / 13 | −4.40 \| 15 / 14 | 0.44 \| 13 / 11 |
| `k4prefix` | page | −4.48 \| 1 / 1 | 0.54 \| 20 / 20 | −4.56 \| 1 / 1 | 0.36 \| 0 / 1 |

**Verdict according to the registration: no.** Reads 0 of 27 views. None of the 54 cells has C above all 20 draws of both nulls (plants all); E above all draws of both nulls is in three cells and in each of them C lies within the nulls or below them (`k3ending` by paragraph and `k4prefix` by page in hand 2, `k3e` by page in hand 3). The median of the number of draws below the text is for C 11 (hand 2) and 8 (hand 3), for E 9 and 8: the manuscript is one of the draws. The phase that the search on the manuscript takes is scattered (hand 2: phase 0 nine times, 1 nine times, 2 seven times, 3 twice); for plants it is always 0. False pass of the rule estimated from the stored draws of the manuscript (each draw as a text against the others): 0 of 2,160.

It holds for 12 pages of each hand, Latin, one key per section and an edit delimited by N4. `k4ending` undecided.

## Addendum: other languages and an axis with skipped words

Added after the base registration and before the run on the manuscript, at the suggestion of the outer reader (languages, axis of carrying stems), with its own gate (`gate.jsonl`, 108 cells, clean plant `words`) and its own registration before the run (`registration_addition.json`, `verdict_addition_run.txt`). The field `addition` in `registration_addition.json` speaks of "controller's word" and this suggestion is meant.

- **Languages.** The key search rests on the trigram of the target language and the battery solver is Latin, so the base is "only a Latin model". The addendum searches the key under Italian, Occitan and Middle High German (the plant is a text of that language, the battery stays Latin as in I419) on a narrower choice `k2s4`, `k3sum`, `k4e` × three resets. The key returns whole for the plant (letters back 0.98 to 1.00), but the Latin battery recognises the plant of a foreign language in both hands only for 11 of 27 views (Italian 4, Occitan 6, Middle High German 1); the remaining 16 are undecided.
- **Axis `carriers`, with skipped words.** A digit is given only by a word whose stem has at least two different edits in training (a carrying stem as in I413); the other words are skipped and do not shift the phase. The carrying words are 64% (hand 2) and 58% (hand 3). It is an axis that does not read part of the words; RemoteFox does not assume filler, so it stands beside the base, not instead of it. The gate recognises it in both hands for 14 of 27 views, mainly with reset by line and paragraph; by page only for `k2s6`. The reason is visible on the plant: the reader determines the carrying stems from the text, and where it disagrees with the writer by one word, the rest of the section is thrown off (letters back per page 0.00 to 1.00).
- **Manuscript:** 0 of 25 views reads. Closest is `k2s4` by line on the axis `carriers`: E above all draws in hand 2 (0.52) and above 20 / 19 in hand 3 (0.50), but C within the nulls (above 12 / 7 and 12 / 17 draws).

## Description beside the registration: the same k-tuple twice in a row

`repeats_run.txt` (without search, not registered; k-tuples from word 0 of each line). How often a k-tuple is the same as the k-tuple before it:

| view | hand 2 manuscript | null `stem` | null `line` | plant `words` | hand 3 manuscript | plant `words` |
|---|---|---|---|---|---|---|
| `k2s4` | 0.100 | 0.094 | 0.098 | 0.025 | 0.110 | 0.029 |
| `k2s8` | 0.043 | 0.037 | 0.040 | 0.010 | 0.047 | 0.010 |
| `k3prefix` | 0.157 | 0.144 | 0.164 | 0.019 | 0.142 | 0.023 |
| `k3e` | 0.092 | 0.083 | 0.082 | 0.012 | 0.103 | 0.013 |
| `k3sum` | 0.064 | 0.055 | 0.053 | 0.013 | 0.054 | 0.014 |
| `k4prefix` | 0.137 | 0.125 | 0.122 | 0.027 | 0.110 | 0.023 |

A language written by the code gives a doubled symbol in 1 to 3% of neighbours; the manuscript in 4 to 16%, that is as many as the frequencies of the digits themselves give without any order (the nulls), and a bit more (above 16 to 20 draws of `stem` for 15 of 20 cells). The stream of digits of the manuscript behaves in this like a draw from frequencies, not like a code of a text.

## Demo on words

`show_run.txt` (all views; key of hand 2, f66r and f57r are not pages of the hand, they are read with a foreign key; the letters are classes of letters, the solver relabels them). The letter stands under the first word of its k-tuple.

`k2s4` by line (ending `-` 0 | `y` 1 | `dy` 2 | `ain aiin` 3), phase 0:

```
f66r.54  qokeeody qokeody qokeody qokar sheky qokeeody okedy kodary
číslice  2 2 2 0 1 2 2 1
klíč     u.s.i.r.     řešič: i.s.e.m.
f57r.3   qokeeody cheooky qokeody sheey okeody cheody cheeody cheekeody
číslice  2 1 2 1 2 2 2 2
klíč     r.r.u.u.     řešič: m.m.i.i.
f57r.4   dchos cheocthy cheody qoteeody octhody okeeody chteody cheody s
číslice  0 1 2 2 2 2 2 2 0
klíč     t.u.u.u..    řešič: t.i.i.i..
f76r.5   qokedy qokeey or or or chkorol otey qokedy lkedy chdy qokchdy qokal chdam
číslice  2 1 0 0 0 0 1 2 2 2 2 0 0
klíč     r.i.i.i.u.s..   řešič: m.e.e.e.i.s..
f75v.1   pchedar opchedy qokedy opchedy qopdy dain chetas chcphhy qotam   (odložená stránka)
číslice  0 2 2 2 2 3 0 1 0
klíč     e.u.m.t..    řešič: u.i.l.t..
```

`k3e` by line (number of `e`: 0 | 1 | 2 and more), phase 2, and `k4e` by line (0 | 1 and more), phase 3:

```
f66r.54  qokeeody qokeody qokeody qokar sheky qokeeody okedy kodary
k3e      2 1 1 0 1 2 1 0      klíč ..n..d..    řešič ..t..m..
k4e      1 1 1 0 1 1 1 0      klíč ...e....    řešič ...t....
f76r.3   yshey qokeey qokey qokeed okedy shky qotedy otedy shol qoty ol chedy aiiny
k3e      1 2 1 2 1 0 1 1 0 0 0 1 0   klíč ..d..a..s....   řešič ..m..u..i....
k4e      1 1 1 1 1 0 1 1 0 0 0 1 0   klíč ...a...i.....   řešič ...a...e.....
```

What the solver writes from the held-out pages of hand 2 (`k2s4` by line): "uilttnuuttunuiseesiuesiummttecstorciitiameeutuusilessepaueetutiiuueaeleemeiuueac…"; `k3e`: "suiaiecmcusucuectinusseuciiecietureaioneeaemulaatracmaaidenniueiinsciett…"; `k4e`: "rctesesauueesraenimusinrrireiacuossomie…". Plant of the same view: "…cuasaristotilesintellesitaentueritatempilosopieundetranslatoresaristotilis…".

## Where it breaks and one hypothesis from the place in the text

- The break is visible on `f57r.4` and `f76r.5`: `cheody qoteeody octhody okeeody chteody cheody` has the ending `dy` six times, so three pairs in a row are the same pair and are read "u u u"; `or or or chkorol` gives "i i i". The word ending holds in the manuscript by stretches (description above: a doubled symbol 4 to 16% against 1 to 3% for a language). A digit taken from the **value** of the edit therefore carries mainly what holds still, not what changes.
- > ?? Hypothesis (mine, not measured): if the edit carries anything, it carries it by the **change against the word before**, not by the value: `qokeeody qokeody qokeody qokar` are not the digits 2, 1, 1, 0, but the steps "one `e` fewer, the same, one fewer and another ending". A held ending is then a setting of the section (like the inserted `o` in I419) and only the step is read. A test in place: write `f66r.54` and its twin from the bath section `f75r.38` (`qokeedy qokeedy qokedy qokedy qokeedy ldy`) as sequences of steps and find one key step → digit that reads both; then the same key unchanged one line below (`f66r.55`, `f75r.39`). If the key does not fit the second line, the hypothesis fails. As an axis of the same reader it is the view "digit = difference of state against the previous word of the line"; it did not run here, it is a new view and belongs to RemoteFox's decision.
- The second place of the break is the plant itself: a message written into the edits with the stems in place raises the entropy of the edit after the stem from 1.4 to 1.8 to 2.8 bits. The manuscript does not have that freedom; the stem and the edit in it are not an independent carrier and message (I414 the same from another side).

## What I did not do or narrowed

- **Languages** other than Latin only on 3 views × 3 resets and only where the Latin battery recognised the plant; the battery (solver, dictionary) is Latin.
- **Gate of the addendum** only on the plant form `words`, without the form with errors.
- **One seed** of the search and one plant per cell. The rule "above all 20 draws" has a resolution of 1 / 21.
- **One phase for the whole text** and one key per 12 pages. A key or phase that changes per page or paragraph the reader does not see.
- **States** are "the most even bins"; another division of the same components (say the ending `y dy` against `ain aiin`, or number of `e` 0 1 | 2 3) did not run here. For `k3sum` the numbering of the bins (which is 0, 1, 2) is a choice of the rule.
- **Length** only 12 pages; the probe says that the reader finds the plant already on 3 pages, I did not run the gate through the battery on shorter lengths.
- **f57r + f66r** not measured as a separate text; the demo reads them with the key of hand 2.
- The probe on 12 pages for the form `edits` ran with the version of the script before the addition of selecting cells by name (the measuring code the same).

## How to run it

From `data/`, one process; each command processes the cells that are not yet in `.jsonl` and ends after `--minutes` (run again):

```
X="PYTHONPATH=../scripts"; R=../workbench/b0/2026-12-07_skupiny/grouped_run.py
env $X ~/voynich_venv/bin/python3 $R probe
env $X ~/voynich_venv/bin/python3 $R gate
env $X ~/voynich_venv/bin/python3 $R register --note '...'
env $X ~/voynich_venv/bin/python3 $R manuscript
env $X ~/voynich_venv/bin/python3 $R verdict > results/2026-12-07_grouped_edit_reader/verdict_run.txt
env $X ~/voynich_venv/bin/python3 $R gate --addition          # then register, manuscript, verdict with --addition
env $X ~/voynich_venv/bin/python3 $R profile > results/2026-12-07_grouped_edit_reader/profile_run.txt
env $X:../workbench/b0/2026-12-07_skupiny ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-07_skupiny/grouped_show.py > results/2026-12-07_grouped_edit_reader/show_run.txt
env $X:../workbench/b0/2026-12-07_skupiny ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-07_skupiny/grouped_repeats.py > results/2026-12-07_grouped_edit_reader/repeats_run.txt
```

By pieces elsewhere: `--rows --names "cell;cell"` prints the rows to the output, `collect <output>` adds them to `.jsonl`; the manuscript run wants `--expect <fingerprint from the registration>`.

Tests: `timeout -s KILL 300 ~/voynich_venv/bin/python3 -m pytest tests/box/battery/test_edit_digits.py -q` from the root with `PYTHONPATH=scripts` (5), and from `data/` with `PYTHONPATH=../scripts:../workbench/b0/2026-12-07_skupiny` `../workbench/b0/2026-12-07_skupiny/test_grouped_run.py` (9).

Computation: probe 4.6, gate 14.9, manuscript 4.5, gate of the addendum 8.0, manuscript of the addendum 3.1; about 35 core-hours in total (x86).
