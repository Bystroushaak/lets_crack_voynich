# 2026-12-08 two_beats_two_pointers

```toml
name = "two_beats_two_pointers"
date = 2026-12-08
what = "Composition of the pieces of 4 to 8 Dec that did not fail into one procedure with two beats and two pointers on a wheel of two discs: the beat of the outer stem (a ray of a letter of the row: a piece of the item of ring 1 + the inner piece under it), the beat of the window (`ch` / `sh` + the end of an item of the inner disc from the narrow window of the second pointer), the state of a section (turn and skip of `o`) given at the start of a paragraph or of a block of f66r, the bench as a resetting within a line, alternation of beats by words. Only step 1: description with nulls, without a reader"
question = "Does the composed procedure at the best state of the section write more words than the same search on wheels with dealt items (also those that move `oteeody`), with shifted section boundaries and with benches laid on other words of the line, on held-out pages in hand 2 and 3? Do the numbers of the reader's probe outside the repo (f57r.1–5: 14 of 41, with the step on the bench 17) hold below a null that searches the same way?"
measure = "number of words that the procedure writes at the best state of each section, summed over the text; parameters of the book (anchor of the window, step of the bench) learned on training pages (1st, 3rd, … page of hand 2 and 3), the number reported on held-out (2nd, 4th, …) and on f57r, f88v, f66r; difference = drawn wheel minus mean of the null, and the words that carry the difference"
null = "same code and same search, 20 draws each, every draw learns its own anchor and its own step and takes its best states of sections: wheels `matched`, `slip`, `ring` (`two_discs.Discs.dealt`), `inner matched` and `inner slip` (ring 1 drawn, inner disc dealt); `borders` (words of a page shifted by one random shift against sections, lines and first lines); `benches` (marks of benches of a line on random words of the line); `order` (inner words of a line in a new order)"
control = "component `box.wheel.two_beats` in `tests/box/wheel/test_two_beats.py` (10 tests: window against the ray of `two_discs`, write / read pair, step at a bench, order of beats); the search of the probe against the component word by word in five combinations of axes, cut of `l`-words against the original function, the nulls give different texts and wheels (`test_beat_common.py`, 14 tests). There was no planted text: it is a description, no reader is built"
script = "workbench/b0/2026-12-08_slozeni/beat_measure.py (counts), beat_describe.py (tables), beat_show.py (demos, the reader's numbers, step, pairs `-y` `q-`, reading back), shared beat_common.py; component scripts/box/wheel/two_beats.py"
commit = "see git log"
verdict = "no: two beats in this form do not write more than a wheel with a dealt inner disc and the bench as a resetting of the turn adds nothing, on the drawn wheel or on a single one of 160 draws; the reader was not built. The three words of gain from the step at a bench in the reader's probe are given by the same search also to dealt wheels and to benches laid randomly"
result = "basic view (window 1 item, first line of a paragraph out, order of beats free): hand 2 held-out 796 of 1,934 words against 734.2 (`matched`, above 19 of 20), 748.8 (`slip`, 16), 769.4 (`inner matched`, 15), 806.4 (`inner slip`, 10); hand 3 held-out 642 of 2,180 against 638.2 (10), 641.6 (10), 650.8 (6), 662.0 (5). The learned step of the bench is 0 on the drawn wheel and on all draws; the best nonzero step writes on training pages 1,025 words against 1,191 without a step. f57r.1–5 without the beat of the window: statically 14 of 41 against 14.3, with a searched step 16 against 15.3 to 16.1, with benches on random words 16.4"
facts = ["I435", "I266"]
files = ["describe_run.txt", "show_lines_run.txt", "show_reader_run.txt", "show_plain_run.txt", "show_rest_run.txt", "sums_a.jsonl", "sums_b.jsonl", "sums_a.npz", "sums_b.npz"]
data_in_git = true
filled = "builder (branch slozeni_1208), 8 Dec 2026"
```

**Where the assignment came from.** RemoteFox on 8 Dec 2026 20:59 to the outer reader: "well then it needs to be done". The sentence belongs to her list of pieces that did not fail from the line of 4 to 8 Dec and that nobody composed together. The list and the proposal of the build (two beats, two pointers, state of the section, the bench as a resetting) are hers, not his. On the bench his sentence of 14 Nov 2026 (`remotefox/loupani_obalky_teorie.toml`): "you keep ignoring cth and other benches; they're telling you something. a setting, a different disc than normal, another quadrant, something like that. it needs to be evaluated and taken into account"; what the bench does here is an axis. It composes: I424 and I425 (the wheel of two discs, turn 65, where `oteeody` lies under `qokar`), I427 (`ch` / `sh` as the first sign of the ending), I429 (alternation of two kinds of words), I417 and I418 (the switch `-eody` / `-edy` by paragraphs), I396 (the first line of a paragraph), I374 (stuck-together `l`-words), I330 and I385 (the bench).

**Result:** ne. The composed procedure writes 41% of the words of the held-out pages of hand 2 and 29% of hand 3, which is the same as a wheel that has ring 1 drawn and the inner disc dealt (hand 2: 796 against 806.4; hand 3: 642 against 662.0). Above the wheels `matched` it stands only in hand 2 (+61.8, above 19 of 20) and that difference is carried by pieces after the cut of `l`-words (`l` 80 against 29.4, `qol` 60 against 28.1), not by the words for which the procedure was composed. The bench as a resetting of the turn does not: the best step for the book is no step, on the drawn wheel, on all 100 dealt wheels and on the 60 draws of the nulls of the text. Alternation of beats by words stands a quarter of the written words and does not differ from the shuffled order of words in a line. Step 2 (reader, planted text, pool) was not built, as the assignment says.

**Limits:** only the wheel `12|34` and the mark `drawn`; the beat of the outer stem only by a cut by the row with a tolerance of ± half a place (the shape that writes `qokeody` and `qokeeody` from one ray), the second shape (a cut by the sign under the ray) only in the view `plain`; first reading of the word from `box.sources` (on f66r RemoteFox's reading); a word with a bench is read without the bench or as `e` + sign + `e` and the new turn holds from the word with the bench inclusive (from the following word it was not tried); the anchor of the window is learned statically and with a free order, the step only after it (search by steps, not at once; the same for every wheel and draw); the step by the sign by climbing by one sign, two wheels; 20 draws per null; the null `ring` changes the widths of signs and the drawn wheel stands above it always, it is reported and does not weigh. The turn is free for each section, so a shift of the whole ring 4 (`slip`) moves only the relation of rings 3 and 4, not what may lie under `qokar`: "`oteeody` under `qokar`" can do at some turn every wheel with a drawn ring 1 (section Where it breaks). There was no planted text.

## The procedure that was measured

Component `scripts/box/wheel/two_beats.py` (a new module above `two_discs`; `two_discs.py` was not changed, its fingerprint is in the finished registrations), a pair encipherer / decipherer `Cipher.write(beat, symbol, setting)` / `Cipher.read(beat, word, setting)`.

- **State of a section** (`Setting`): the turn of the inner disc (0 to 67, mark on a row sign) and whether the `o` of the inner piece is skipped. Holds for a paragraph, on f66r for a block at a margin word. Each section takes the state that writes most of its words.
- **Beat of the outer stem:** the table of `two_discs` at the given turn: the ray of a row sign, the head of an item of ring 1 by the number of row signs + the end of an item of ring 3 or 4 under it. The symbol is a letter of the row.
- **Beat of the window:** the second pointer stands at a place of the row (`anchor`, one for the book) and sees the item of the inner disc that lies there at the turn of the section (width 1, 2 or 3 neighbouring items, rings 3 and 4). The word is `ch` or `sh` + the end of an item cut anywhere; the symbol is the cut. At turn 65 and an anchor on the ray `qokar` (place 54, `r` of the fourth quadrant) there is `oteeody` in the window and the beat writes `cheody sheody cheeody`, with `o` skipped `chedy sheedy`; alongside, the same ray writes by the beat of the outer stem `qokeody qokeeody` / `qokedy qokeedy`.
- **Axes:** width of the window 1 / 2 / 3; the first line of a paragraph counted / not counted; bench nothing / one step of turn for the book / step by the gallows / switches the skip of `o`; bench in a word left out / written out `e` + sign + `e`; order of beats free / alternation with a searched phase of the line / phase given by the class of the first word, the bench holds the phase / turns it; words of the third class (`daiin`, `ol`, `dal`) as a bare end of an item in the window (take a beat) / aside (take no beat); the whole item of ring 1 as a word (`qokar`); anchor learned / 54 / 0.
- **Text:** f57r and f88v by paragraphs, f66r.50–81 by 15 blocks, 12 pages of hand 2 (f75r–f80v) and hand 3 (f103r–f108v) by paragraphs; stuck-together `l`-words cut canonically (pair of signs inside the items of the wheel; test against the original function). 11,571 words, of which on first lines of paragraphs 2,577.

## Coverage against the nulls

`describe_run.txt`. Difference = drawn wheel minus mean of the null, in parentheses above how many of 20 draws the drawn wheel stands. Views without a step of the bench; with the step the numbers are the same, because the learned step is 0.

Held-out pages of hand 2:

| view | words | drawn | `matched` | `slip` | `ring` | `inner matched` | `inner slip` | boundaries | order of words |
|---|---|---|---|---|---|---|---|---|---|
| basic (window 1, free order) | 1,934 | 796 | +61.8 (19) | +47.2 (16) | +137.5 (20) | +26.6 (15) | −10.4 (10) | +26.8 (20) | 0 |
| alternation, searched phase | 1,934 | 579 | +31.3 (18) | +20.3 (14) | +82.1 (19) | +3.5 (10) | −20.5 (8) | +14.8 (20) | +3.2 (13) |
| alternation, phase given by the first word | 1,934 | 429 | +22.9 (18) | +12.4 (13) | +63.4 (18) | −0.1 (11) | −25.2 (8) | +2.4 (11) | −6.9 (5) |
| bench switches the skip of `o` | 1,934 | 746 | +54.0 (18) | +39.9 (16) | +125.1 (20) | +21.6 (15) | −9.7 (9) | +20.5 (20) | +1.2 (14) |
| window 3 items | 1,934 | 876 | +35.9 (14) | +53.5 (18) | +114.5 (20) | −11.2 (5) | −8.5 (11) | +25.5 (20) | 0 |
| first line counted | 2,314 | 917 | +71.8 (19) | +57.0 (16) | +158.9 (20) | +29.5 (15) | −5.2 (10) | −1.9 (2) | 0 |
| bench written out `e` + sign + `e` | 1,934 | 751 | +65.9 (18) | +47.3 (16) | +132.6 (20) | +28.5 (16) | −12.0 (11) | +25.2 (20) | 0 |
| third class aside | 1,934 | 695 | −1.7 (10) | +7.5 (14) | +76.2 (20) | −35.5 (1) | −43.1 (1) | +27.4 (20) | 0 |
| anchor 54 (ray `qokar`) | 1,934 | 737 | +47.8 (19) | +25.7 (16) | +119.0 (20) | −18.7 (5) | −49.0 (4) | +21.1 (20) | 0 |
| anchor 54, window 3, whole items | 1,934 | 935 | +44.2 (19) | +55.4 (18) | +111.1 (20) | −7.3 (9) | −11.1 (10) | +34.2 (20) | 0 |

Held-out pages of hand 3:

| view | words | drawn | `matched` | `slip` | `ring` | `inner matched` | `inner slip` | boundaries | order of words |
|---|---|---|---|---|---|---|---|---|---|
| basic | 2,180 | 642 | +3.8 (10) | +0.4 (10) | +72.3 (20) | −8.8 (6) | −20.0 (5) | +36.1 (20) | 0 |
| alternation, searched phase | 2,180 | 495 | −3.4 (7) | −0.6 (9) | +50.9 (20) | −9.8 (4) | −15.6 (2) | +25.9 (20) | −3.3 (6) |
| alternation, phase given by the first word | 2,180 | 411 | +16.7 (18) | +14.0 (15) | +59.1 (20) | +5.4 (16) | −1.2 (10) | +33.1 (20) | +20.8 (20) |
| window 3 items | 2,180 | 752 | +4.6 (10) | +13.5 (15) | +69.5 (19) | −17.9 (2) | −4.9 (10) | +39.0 (20) | 0 |
| first line counted | 3,041 | 810 | +0.5 (11) | −3.1 (10) | +90.8 (20) | −12.8 (7) | −29.8 (2) | −6.2 (0) | 0 |
| anchor 54 | 2,180 | 634 | +23.7 (19) | +14.9 (14) | +90.9 (20) | −11.3 (2) | −15.2 (5) | +48.4 (20) | 0 |

f57r, f88v, f66r (basic view; by lines in `describe_run.txt`, section "the tutorial line by line"):

| text | words | drawn | `matched` | `slip` | `inner matched` | `inner slip` | boundaries |
|---|---|---|---|---|---|---|---|
| f57r.1–11 | 70 | 20 | +0.9 (10) | +0.7 (12) | +0.1 (8) | −0.3 (6) | +2.4 (14) |
| f88v | 113 | 29 | −2.4 (1) | −2.0 (2) | −2.4 (3) | −2.9 (0) | −2.3 (2) |
| f66r.50–81 | 265 | 96 | +7.3 (19) | +5.5 (18) | +3.0 (14) | +1.7 (13) | +5.9 (20) |

What follows from the tables:

- **Nulls that keep ring 1 and deal the inner disc are not beaten by the drawn wheel.** Over all 20 views without a step the drawn wheel stands above `inner slip` at most in 12 of 20 draws (hand 2) and 14 of 20 (hand 3), above `inner matched` at most in 16 and 18; above all 20 draws it does not stand on the held-out pages of the hands in any view against any null of wheels except `ring` (on f66r it stands above `matched` in 20 of 20 in four views: window 3 items, first line counted, anchor 0, anchor 54 with window 3 and whole items; with window 3 also above `slip`; above the `inner` nulls in none). Closest is the window of 2 items against `slip`: hand 2 +54.7 (above 19), hand 3 +15.0 (above 18); the same window against `inner slip` −1.7 and −6.0 (above 10 and 10). What the drawn wheel can do above `matched` and `slip` is therefore ring 1 (where `qokar` lies and how many row signs cut it), as in I425.
- **Section boundaries:** the drawn text stands above shifted boundaries in all views where I do not count the first line of a paragraph (+26.8 and +36.1), and with the first line counted not (−1.9 and −6.2). The difference is made by the shift sending into the body of a word the first lines (another regime, I396), which the procedure writes worse; a section as a unit of state is not visible in it. The null `borders` is honest only with the first line counted.
- **Alternation of beats** (I429 as two beats): a searched phase by line costs 27% of the written words of hand 2 (579 instead of 796) and does not differ from the shuffled order of inner words of a line (+3.2, above 13 of 20; hand 3 −3.3). A phase given by the class of the first word differs from the shuffled order in hand 3 (+20.8, above 20 of 20) and in hand 2 has the opposite sign (−6.9, above 5). Between the hands it disagrees; the alternation of classes that is visible in the text is not carried by these two beats.
- **f66r.54** (`qokeeody qokeody qokeody qokar sheky qokeeody okedy kodary`): the drawn wheel writes 4 words, wheels `matched` 0.5, wheels with a drawn ring 1 and a dealt inner disc 3.9 and 3.3.

### What carries the differences

Basic view, how many times the word is written on the drawn wheel / on average of the null:

| text, null | difference | more on the drawn wheel | less on the drawn wheel |
|---|---|---|---|
| hand 2, `matched` | +61.8 | `l` 80 / 29.4; `qol` 60 / 28.1; `chedy` 95 / 86.6; `sol` 8 / 3.2 | `chey` 0 / 14.6; `daiin` 2 / 13.3; `dain` 0 / 6.1 |
| hand 2, `slip` | +47.3 | `l` 80 / 49.3; `qol` 60 / 31.4; `shey` 35 / 29.5 | `daiin` 2 / 14.7; `dain` 0 / 7.1; `chey` 0 / 5.9 |
| hand 2, `inner slip` | −10.4 | `l` 80 / 49.0; `qol` 60 / 46.2 | `qokedy` 0 / 22.1; `qokeedy` 0 / 18.3; `qokal` 0 / 10.1 |
| hand 3, `matched` | +3.8 | `qokeedy` 20 / 1.2; `l` 76 / 61.2; `qokedy` 6 / 0.3 | `chey` 15 / 31.4; `chedy` 17 / 25.7; `aiin` 36 / 42.4 |
| hand 3, `inner slip` | −20.1 | `qokeedy` 20 / 13.4; `l` 76 / 70.3 | `chedy` 17 / 28.7; `aiin` 36 / 43.3; `ain` 6 / 11.6 |
| f66r, `matched` | +7.3 | `chedy` 6 / 3.5; `l` 14 / 11.6; `qokeody` 2 / 0.1; `qokeeody` 2 / 0.1 | `daiin` 4 / 6.2; `okedy` 0 / 2.2 |

The difference in hand 2 is `l` and `qol`: a single-sign piece after the cut of a stuck-together `l`-word, written as a bare end of an item in the window, and `q` + `ol`. The words for which the procedure was composed (`chedy`, `shedy`, `sheedy`) are written by the drawn wheel and the dealt ones almost equally often (95 against 86.6 to 90.8), because `ch` / `sh` + the end of `oteeody` can be done by every wheel that has `oteeody` in the window. With the learned anchor (48) the drawn wheel in hand 2 does not write `qokedy` and `qokeedy` at all; with anchor 54 it writes them (`qokeedy` 29, `qokal` 14), and then loses `l` and `qol` (9 and 19 against 48.4 and 37.5).

### Learned parameters of the book

Anchor of the window: drawn wheel 48 (`y` of the third quadrant; window 2: 56, window 3: 50; with the third class aside 8). The sum on training pages changes little with the anchor (1,345 to 1,561 of 4,432; anchor 54: 1,476, anchor 0: 1,453), so the anchor is not determined by the text. Wheels with a drawn ring 1 learn anchor 54 more often than another (`inner slip` 8 of 20, `inner matched` 4 of 20).

Step of the bench (one for the book): 0 on the drawn wheel and on all 160 draws, in all 15 views with a step. Training pages have 57 sections with a bench (3,215 words, 172 with a bench); without a step 1,191 written words, the best other steps 67: 1,025, 1: 1,007, 66: 992, 34: 989; the mean over 67 steps 952.8 (`show_rest_run.txt`). Words before a bench and after it want the same turn. A step by the gallows: drawn wheel (0, 0, 0, 0); on dealt wheels it comes out nonzero for 3 to 12 draws of 20 (in the nulls of the text for 0 to 8: `borders` 8 and 7, `order` 2 and 6, `benches` 0), with a gain of 1 to 8 words on training pages that does not carry over to held-out pages (−5 to +1 word). Bench switches the skip of `o`: 746 against 796 (hand 2), 626 against 642 (hand 3), less than nothing. Bench on random words of the line: for views without a step the same as the text (the marks do nothing), for "bench switches `o`" +0.2 (9 of 20).

## Numbers of the reader's probe

`show_reader_run.txt`, `show_plain_run.txt`. The probe itself is not in the repo; it is reproduced by the shape that its static count gives.

**f57r.1–5 (41 words, 6 with a bench), without the beat of the window** (`two_discs` itself: nest of two items to each side, a cut by the row, a cut by the sign under the ray, the whole item of ring 1, the whole item of the inner disc; bench in a word left out). Each wheel searches its start and its step (68 × 68 × 2):

| | static | with a step at the bench | gain |
|---|---|---|---|
| drawn wheel | 14 | 16 (start 65, step 16) | +2 |
| the reader's pair (start 4, step 66) | | 12 | |
| `matched` | 14.3 (at most 16) | 15.4 | +1.1 (at most +2) |
| `slip` | 14.2 | 15.3 | +1.1 |
| `inner matched` | 14.8 | 15.9 | +1.2 |
| `inner slip` | 14.6 | 16.1 | +1.4 |
| bench on random words of the line | 14.0 | 16.4 (at most 18) | +2.4 (at most +4) |

The static 14 against 14.3 matches her 14 against 13.8. The gain from the step (her 17 against 14.5) does not stand below a null that searches the same way: two to three points are given by the search of the start and the step to every wheel, and six marks laid anywhere in the paragraph give more than six benches where they are. Her pair (4, 66) in this shape does not come out (12 words); the best step is different in every shape that I went through when searching for her probe (16, 17, 32, 33; exploration outside the outputs), which is a sign of a searched parameter.

**The same with the composed procedure** (window on the ray `qokar`): static 12 (window 3 items and whole items of ring 1: 16) against 10.5 / 10.3 (`matched`, `slip`) and 12.6 / 11.6 (`inner`); the best step is 0, gain 0, nulls +0.0 to +0.2.

**f66r.54–56 at turn 65** (19 words): 4 (`qokeeody qokeody qokeody qokeeody`); with a window of 3 items and whole items of ring 1 6 (`qokar` and `sheky`, which lies on ring 4 before `oteeody`, are added). Her 8 of 19 I do not get; unwritten remain `okedy kodary` and the whole lines 55 and 56. Wheels `inner slip` at their best state 3.5 and 5.1.

**`cheody sheody` (l. 1–5) and `chedy sheedy` (l. 6–11)** the beat of the window writes at turn 65, the first without the skip of `o`, the second with it: that is what the composition added. But every wheel writes them.

## Demo word by word

`show_lines_run.txt`: f57r.3–6, f66r.50–56, f88v.15–16 in three views (anchor 54, first line counted so that it is visible): the word, class, beat, state of the section, what it is copied from, or why it cannot be. An excerpt, free order:

```
f57r.3 | stretch f57r.1-5 | turn 65 (dial on y q4), o kept | window shows daiin oteeody | written 4 of 8
    qokeeody   T | outer  | qok<qokar + eeody<oteeody r4 on r q4
    cheooky    C | -      | in no table
    qokeody    T | outer  | qok<qokar + eody<oteeody r4 on r q4
    sheey      C | -      | not here; outer at turns 61,62,64
    okeody     T | -      | in no table
    cheody     C | window | ch + eody<oteeody r4
    cheeody    C | window | ch + eeody<oteeody r4
    cheekeody  C | -      | in no table
f66r.53 | stretch f66r.52-53 sals | turn 62 (dial on s q4), o left out | window shows oteeody | written 5 of 11
    shdy       C | window | sh + dy<oteeody r4
    qotedy     T | -      | in no table
    chdy       C | window | ch + dy<oteeody r4
    chedy      C | window | ch + edy<oteeody r4
```

Across the boundary of the paragraph of f57r (l. 5 → 6) the turn does not change (65), only the skip of `o`; l. 6 is the first line of a paragraph and the procedure writes from it 1 word of 9 (`dy`). With the alternation of beats the line `f66r.54` does not go: `qokeeody qokeody qokeody` are three words of the beat of the outer stem in a row from the same ray, so the block `qor` takes another turn (8) in the alternation and writes 1 word of 8.

## Reading back

Share of the words of the table of one state that fall on more symbols (drawn wheel, mean over 68 turns; `describe_run.txt`, end):

| axis | beat of the outer stem (letters) | beat of the window (cuts) | a word in both tables |
|---|---|---|---|
| window 1, only `ch` / `sh` | 0.396 | 0.006 | 0.004 |
| window 1, also bare ends (third class) | 0.396 | 0.020 | 0.008 |
| window 2 | 0.396 | 0.045 to 0.059 | 0.009 to 0.016 |
| window 3 | 0.396 | 0.101 to 0.119 | 0.012 to 0.021 |

The ranges in the table are for anchors 48 and 54; anchor 0 gives for the beat of the window 0.010 to 0.121 and for words in both tables 0.007 to 0.027, the picture does not change. The beat of the outer stem is ambiguous by the tolerance of the ray (I425: without it `qokeody` and `qokeeody` from one ray do not go). On the words of the text (`show_rest_run.txt`, held-out pages, basic view): hand 2 of 1,934 words written 796; the beat of the outer stem writes 437, of those on a single letter fall 165 (13 different letters, 2.62 bits per word); the beat of the window 413, on a single cut 362 (19 cuts, 3.10 bits); 54 words are written by both beats. Hand 3: 642 of 2,180; 390 / 204 (3.36 bits), 294 / 265 (4.25 bits). Unambiguously readable are thus about 27% of the words of hand 2 and 22% of hand 3, each carrying one symbol of 2.6 to 4.3 bits. That is below one letter per word and deep below what RemoteFox assumes (2 to 4 letters per word).

## Reader

Not built. The condition of the assignment (coverage above nulls that also move `oteeody`, on held-out pages in both hands) is not met: in the basic view `slip` 16 and 10 of 20, `inner slip` 10 and 5 of 20; in the best of 37 views (window 2) `slip` 19 and 18, `inner slip` 10 and 10. Planted text, strength probe, gate, registration and manuscript did not run; of the 250 core-hours of step 2 nothing.

## Where it breaks

- **A free turn swallows the position of `oteeody`.** A section takes the turn itself, so what the composition was to bind (`oteeody` under `qokar` and at the same time in the window) can be done by every wheel that has `qokar` cut after `qok` and `oteeody` somewhere. The geometry of the drawn wheel would show only in the binding of TWO inner items to TWO stems at one turn, and the procedure does not have that: in one section it writes from the inner disc almost only one item.
- **The bench does not change the turn.** Words before a bench and after it are best written at the same turn; every fixed step takes away 14 to 23% of the words of sections with a bench. After the null result of "a new free turn from the bench" (I425, 983 against 998.5) this is the second "no" for the bench as a resetting, this time on cut `l`-words, with three forms of what the bench does and with both readings of the bench.
- **Two beats are not an alternation.** The tutorial line `f66r.54` has three words of the same beat in a row. The classes of words alternate in the text (I429), but a beat that would write a word of class `ch` / `sh` from the window and a word with a gallows from the ray is no more related to the order of words than a shuffled line.
- **The pair "a word in `-y`, after it a word in `q-`"** (hand 2 after the cut of `l`-words: 855 pairs of 2,079 after `-y`, 1.91× above the product of shares; `show_rest_run.txt`): the procedure does not produce it. A word chooses a letter and a beat, the end of the previous word does not matter. In the text, however, it is carried exactly by the end of the previous word, in every class: after a `ch` / `sh` word in `-y` there follows `q-` in 0.467 (without `-y` 0.156), after a word with a gallows 0.372 (0.044), after the others 0.330 (0.029).
- **What the procedure does not write at all:** words with the stem `ok` / `ot` above the ending `oteeody` (`okeody okeeody qoteeody okedy`: `ok` and `ot` do not lie above `oteeody` when `qok` lies there), words with `ch` in the middle (`okchdy opchey dchos`), words with `e` + gallows after `ch` (`cheekeody chekeody`), first lines of paragraphs (of the 9 words of `f57r.6` one).

> ?? The pair `-y` → `q-` is carried by the ending of the previous word, not by the beat. I read it so that the beginning of a word is not a choice of a letter but a state after the previous word: whoever has written the ending `…y` of `oteeody` stands with the pointer at the end of that item, and above it at the turn of the section there lies the item of ring 1 with which the next word begins; at the turn that writes `qokeody` it is `qokar`. A prediction that can be measured without a reader and that a dealt wheel does not have: in a section where after words in `-y` there come `q-`, after words in `-n`, `-l`, `-r` (endings `daiin`, `aiin`, `dal`, `otodal`) there must come the stem of the item of ring 1 that at the SAME turn lies above their item of the inner disc. Two inner items and two stems at one turn is a binding that a free turn does not swallow (`matched` and `inner matched` move it), and it is the rule of the seam (I330: the bench at the start of a word by the ending of the previous) said by positions on the wheel. The builder's hypothesis, not measured.

**Files:** `describe_run.txt` (sizes, differences against the nulls for 37 views and 6 texts, learned anchors and steps, words carrying the difference, f57r + f88v + f66r by lines, reading back), `show_lines_run.txt` (demo word by word), `show_reader_run.txt` (f57r.1–5 and f66r.54–56 with the composed procedure), `show_plain_run.txt` (f57r.1–5 by the shape of the reader's probe), `show_rest_run.txt` (step of the bench on training pages, pairs `-y` `q-`, reading back on words), `sums_a.jsonl` + `sums_b.jsonl` (a line per view and draw: anchor, step, counts, states of sections of f57r + f88v + f66r), `sums_a.npz` + `sums_b.npz` (sums by words and by places). Run `beat_measure.py` 2 × 35 min, `beat_show.py reader` and `plain` 10 min each, together about 1.6 core-hours locally.
