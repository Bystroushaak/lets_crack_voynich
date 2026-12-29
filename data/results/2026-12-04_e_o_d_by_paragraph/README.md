# 2026-12-04 e_o_d_by_paragraph

```toml
name = "e_o_d_by_paragraph"
date = 2026-12-04
what = "The first paragraph of f57r (the verso of the folio with the wheel) has `o` between the run of `e` and `d` in all the words that have `e` + `d` there, the second paragraph in almost none (after looking in 2026-12-04_inserted_o_across_bodies). A view without a verdict: is it the only such paragraph of language B, where do the others lie, does it change by paragraph or by page, and what does the wheel say about those words (shape I290, one thread)."
question = "Is the first paragraph of f57r the only paragraph of B where the pattern (run of `e` + (`o`) + `d`) almost always has `o`? And can a human pattern be found on the wheel for the words of both paragraphs of f57r (thread stands, step by one sign)?"
measure = "Pattern of a word: a run of `e`, directly followed by `d` (without `o`), or exactly one `o` and `d` (with `o`), anywhere in the word and with any continuation. An `o` paragraph: at least 8 words with the pattern, at most one without `o`; `plain`: at most one with `o`. Part B: the turn of a word = two pieces from two different rings of 1, 3, 4 under one thread (the first `left` or `whole`, the second `right` or `whole`), via `box.wheel.thread`, discs 12|34; position in places of the row of seventeen."
null = "Only on the side, as orientation: `o` dealt among the words with the pattern within a hand and within a page (200 draws), the number of `o` paragraphs. Part B: wheel dealt as `matched` (`box.wheel.dealt_items.install_at_source`), 100 draws, median number of turns per word and the most words of a paragraph at one turn."
control = "None: nothing is registered and no number becomes a conclusion. The definition of the pattern is held by a test on the words of the brief."
script = "workbench/b0/2026-12-04_odstavec_o/paragraph_common.py (pattern, paragraphs, kinds of paragraphs, dealing `o`, runs of `e` outside the pattern), paragraph_show.py (parts counts, paragraphs, pages, beyond), wheel_table.py (table, null, dealt), test_paragraph_common.py; `install_at_source` was added to the component scripts/box/wheel/dealt_items.py with tests in tests/box/wheel/test_dealt_items.py"
commit = "see git log"
verdict = "Without a verdict (view). The first paragraph of f57r is the only paragraph of language B with at least eight signs and at most one exception in the direction of `o`; a dealt `o` does not give such a paragraph. The table on the wheel does not show a human pattern for the paragraph: of 15 words one pair of items composes three."
result = "The colleague's recount fits: f57r first paragraph 15 of 15, second 2 of 17. B: 5,264 words with the pattern, 473 with `o` (hand 2 100 : 2,472, hand 3 280 : 2,044, hand 5 76 : 176). Of 488 paragraphs of B 234 have at least 8 patterns: `o` 1 (f57r.1 to .5), `plain` 168, mixed 65. Dealing `o` within a hand gives `o` paragraphs 0 in 200 draws, within a page 1 in 3 draws of 200. Hand 5 by pages: f41r 4 : 42 against f41v 8 : 9, f48r 7 : 14 against f48v 4 : 34. A (on the side): 284 : 34, there `o` is the rule. Part B: median turns per word 2 (first paragraph) and 0 (second), 15 words of 32 have none; the wheel dealt as `matched` gives the same median by construction."
facts = ["I417"]
files = ["counts_run.txt", "paragraphs_run.txt", "pages_run.txt", "beyond_run.txt", "wheel_table_run.txt", "wheel_null_run.txt"]
data_in_git = true
filled = "builder (worktree odstavec_o_1204), 4 Dec 2026"
```

> !! A view without a verdict. Nothing here is registered, no number is a conclusion. f57r is a page chosen by what it showed; the numbers on the side (dealt `o`, dealt wheel) are orientation.

**Where this comes from.** The break on f57r between lines .5 and .6 is in the manual observation of 29 Oct 2026: [`docs/pozorovani/cast_2.md`](../../../docs/pozorovani/cast_2.md), paragraph "f57r (hand 5, B, quire H)", point 6 "Break within a page" (f57r between .5 and .6, `-eody` → `-edy`) and H8 "The ending depends on the paragraph/page", where next to f57r the pair f41r (`-edy`) × f41v (`-eody/-eol`), recto and verso of one folio, is also named. It was shown after looking in a measured way by [`2026-12-04_inserted_o_across_bodies`](../2026-12-04_inserted_o_across_bodies/README.md). f57r has no reading of his own, it is from ZL.

## The pattern (exact; `paragraph_common.py`, test `test_paragraph_common.py`)

The first (canonical) reading of a word from `box.sources` is read: `ch` and `sh` are signs of the wheel (one unit, never `e`), a gallows bench is a unit, family `a` one unit (`am`, `aiin`, `al`), a bare `h` is `e`.

- **A word has the pattern** when its units contain a run of one or more `e` directly followed by `d` (value: without `o`), or exactly one `o` and then `d` (value: with `o`). Anywhere in the word, with any continuation after `d`.
- **`eo` in the middle of a longer word** counts when `d` follows `o` (`cheodaiin`, `tcheodal`, `qokeeodain`). When anything else follows `o`, it is not the pattern (`cheol`, `cheooky`, `okeeo`). Two `o` between `e` and `d` are not the pattern.
- **`ch` / `sh` / bench directly before `d` without `e`** are not the pattern (`chdy`, `shdy`, `okchdy`, `octhody`).
- **Several places in one word:** the last (nearest the end of the word) holds, and the continuation is taken from it too. Words whose places disagree are counted separately: in B there are two (`cheodkedy` f105r.25, `qoeedeody` f105v.32), in A none.
- **Continuation:** `dy`, `dam`, `daiin`, `dal`, bare `d` (nothing after `d`), others.
- The test holds: `qokeeody` with `o` / `dy`, `qokedy` without / `dy`, `eodam` with / `dam`, `cheeodam` with / `dam`, `tcheodal` with / `dal`, `oteeod` with / bare `d`, `kedaiin` without / `daiin`, `shedaiin` without / `daiin`, `qokedam` without / `dam`, `chedy` without / `dy`, `chdy` does not have the pattern.

**The colleague's recount fits.** First paragraph of f57r (lines 1 to 5): 15 words with the pattern, all 15 with `o` (13 in `-eody`, `eodam`, `cheeodam`). Second (lines 6 to 11): 17 words, 2 with `o` (`tcheodal`, `oteeod`), 15 without (among them `kedaiin`, `shedaiin`, `qokedam`, `cphedam`).

## Part A: counts (`counts_run.txt`)

Language B, 83 pages, 23,179 words, 5,264 with the pattern: **473 with `o` : 4,791 without** (0.09).

| hand | with `o` : without | share | `dy` | `dam` | `daiin` | `dal` | bare `d` | others |
|---|---|---|---|---|---|---|---|---|
| 2 | 100 : 2,472 | 0.04 | 75 : 2,220 | 1 : 7 | 3 : 24 | 1 : 27 | 10 : 74 | 10 : 120 |
| 3 | 280 : 2,044 | 0.12 | 175 : 1,560 | 0 : 19 | 26 : 74 | 6 : 59 | 20 : 96 | 53 : 236 |
| 5 | 76 : 176 | 0.30 | 53 : 145 | 3 : 2 | 3 : 3 | 4 : 4 | 9 : 9 | 4 : 13 |
| 4 | 0 : 5 | 0.00 | 0 : 4 | | | | | 0 : 1 |
| no hand | 17 : 94 | 0.15 | 9 : 71 | 0 : 1 | 0 : 3 | | 3 : 3 | 5 : 16 |
| **B whole** | 473 : 4,791 | 0.09 | 312 : 4,000 | 4 : 29 | 32 : 104 | 11 : 90 | 42 : 182 | 72 : 386 |

- `o` is most frequent before `daiin` (0.24) and at a bare `d` (0.19), rarest before `dy` (0.07). Hand 5 has `o` at roughly half for continuations other than `dy` (23 : 31).
- **By pages** (all 83 with the source of the reading, quire and double leaf are in `counts_run.txt`): f66r and f85r1 have his reading, the other pages are ZL. Most `o`: f104r 34 : 62, f113r 27 : 63, f66r 26 : 48, f105r 22 : 73, f111r 19 : 168, f57r 17 : 15, f115r 17 : 94.
- **A on the side** (114 pages, 11,321 words, 318 with the pattern): 284 : 34 (0.89), hand 1 275 : 27. In A `o` between `e` and `d` is the rule and the pattern itself is rare (2.8 % of words against 22.7 % in B).

## Part A: paragraphs (`paragraphs_run.txt`)

Of 488 paragraphs of B 234 have at least 8 words with the pattern: **`o` 1, `plain` 168, mixed 65.**

The only `o` paragraph in the whole of B:

```
f57r.1 až f57r.5, odstavec 1 ze 2, řádky 1 až 5 stránky; ruka 5, složka H, dvojlist H1 (týž dvojlist jako f57v s kolem a f66r), čtení ZL; s o 15, bez 0
    f57r.1     poeeockhey odain cheop sheody[o] shocfhey dy sheep sheody[o] eodam[o]
    f57r.2     daiir air chety cheo ckhy chockhy cheotey sh kchey s odaiin shey
    f57r.3     qokeeody[o] cheooky qokeody[o] sheey okeody[o] cheody[o] cheeody[o] cheekeody[o]
    f57r.4     dchos cheocthy cheody[o] qoteeody[o] octhody okeeody[o] chteody[o] cheody[o] s
    f57r.5     qokcho daiin cheeodam[o]
před: na stránce nic
po: f57r.6 až f57r.11, odstavec 2 ze 2, řádky 6 až 11; s o 2, bez 15 (smíšený)
    f57r.6     tcheodal[o] okam chckhey okchdy doctho opchey dy kedaiin[-] oforam
    f57r.7     daiis sheedy[-] qokeedy[-] chetey oteeod[o] shekey tedy[-] okaldg
    f57r.8     tair sheedy[-] ochedy[-] ckhhhdy[-] okchy chedy[-] dal qokedam[-]
    f57r.9     adair sheeo ckhy sar al daiidy dcheckhey daiin chedy[-] cthedy[-]
    f57r.10    qoetchey kedy[-] shedaiin[-] s cheos ykeos qcthhy tcfhy
    f57r.11    dshedy[-] ctechy cphedam[-]
```

- **On the side, not a verdict:** `o` dealt among the words with the pattern within a hand gives `o` paragraphs 0 in all 200 draws; within a page on average 0.01, at most 1, at least one in 3 draws of 200.
- **`plain` paragraphs** number 168. Seven of them neighbour a paragraph that has at least 4 words with `o` (none with the `o` paragraph; f57r.6 to .11 is mixed): f41r.1 to .5 (0 : 16, next to it f41r.6 to .11 with 4 : 26), f43v.1 to .5 (1 : 10, next to it 4 : 11), f85r1.7 to .10 (1 : 7, next to it 6 : 4), f111r.1 to .5 (0 : 13) and f111r.36 to .43 (1 : 34), both next to f111r.6 to .35 (18 : 102), f115r.13 to .18 (1 : 14, next to it 4 : 8), f115v.21 to .23 (0 : 12, next to it 5 : 10). The whole lines are in the output.
- **Close under the threshold** (at least 5 words with the pattern, at least 0.6 with `o`, 8 paragraphs): f104r.36 to .38 (5 : 0, hand 3), f113r.10 to .12 (5 : 1, hand 3), f104r.12 to .15 (4 : 1, hand 3), f86v3.15 to .17 (4 : 2, hand 2), f66r.67 to .69 (3 : 2, hand 5), f85r1.11 to .16 (6 : 4, hand 2), f105r.14 to .16 (6 : 3, hand 3), f105v.32 to .38 (6 : 4, hand 3). None has eight words with the pattern.

```
f104r.36 až f104r.38, odstavec 11 ze 13; ruka 3, složka T, dvojlist T2; s o 5, bez 0
    f104r.36   psheody[o] qotar chopar qotaly qotsheod[o] qotechy kaiin okar qopchar opam
    f104r.37   okaiin cheodal[o] qoaiin okar oraiin okar oteody[o] qokaiin okal qotir
    f104r.38   okaiin orcheol qokchol kcheody[o] qotchdy
f113r.10 až f113r.12, odstavec 4 ze 16; ruka 3, složka T, dvojlist T4; s o 5, bez 1
    f113r.10   pcheody[o] qokeody[o] cheoar chy kcheeor ety sheody[o] sheodaiin[o] qoteoar otam otchedy[-] qoty
    f113r.11   daiin cholchey okecheey chokeo l sheo qoaiin shoo keeeol keody[o] chor chor kal laram
    f113r.12   y shoain qoeey qoaiin shol lkeeoar chodaiin otam chos aiin
```

- **A on the side:** of 234 paragraphs only 7 have at least 8 words with the pattern; 6 are `o` (f51r, f87r, f88v.15 to .20, f93r, f96r, f102v1.19 to .24), 1 mixed, none `plain`. Dealing gives there `o` paragraphs on average 5.35 (within a hand) and 5.36 (within a page): in A an `o` paragraph is ordinary.

**Answer.** In language B the first paragraph of f57r is the **only** paragraph with at least eight patterns and at most one exception in the direction of `o`. It lies on the verso of the folio with the wheel, hand 5, quire H, double leaf H1. f66r has no such paragraph (the paragraph with lines .54 and .55 is entirely 8 : 13). The nearest are short clusters of hand 3 in quire T (f104r.36 to .38, f113r.10 to .12, f104r.12 to .15), all under the threshold of eight words.

## Part A: pages and folios (`pages_run.txt`; addendum to the brief: the unit may be a page)

Hand 5 (all 7 pages, 4 folios); recto next to verso of the same folio, with `o` : without:

| folio | double leaf | recto | verso |
|---|---|---|---|
| f41 | F1 | f41r 4 : 42 (0.09) | f41v 8 : 9 (0.47) |
| f48 | F1 (the second folio of the same double leaf) | f48r 7 : 14 (0.33) | f48v 4 : 34 (0.11) |
| f57 | H1 | f57r 17 : 15 (0.53); paragraphs 15 : 0 and 2 : 15 | f57v is the wheel |
| f66 | H1 (the second folio of the same double leaf) | f66r 26 : 48 (0.35) | f66v 10 : 14 (0.42) |

- Hand 5: the shares of recto and verso differ by 0.38 (f41), 0.23 (f48) and 0.07 (f66). On double leaf F1 the pages that lie on the same side of the unfolded sheet (f41v and f48r, inner) have the higher share of `o`.
- Hand 2 (26 folios, 12 with the most patterns listed): quire M is without `o` altogether (f75r 0 : 114 to f84v 0 : 118; the only `o` on f83v); recto and verso differ by at most 0.09 (20 folios with at least 5 patterns on both sides, median 0.00).
- Hand 3 (14 folios, 12 listed): shares 0.04 to 0.35; recto and verso differ by at most 0.23 (f104r 34 : 62 against f104v 14 : 91), median 0.04; no folio over 0.3.
- Hand 5 thus jumps more between recto and verso than hands 2 and 3 (one folio of three over 0.3, median 0.23), but it stands on three folios.

f41r and f41v whole, by lines:

```
f41r, odstavec 1: s o 0, bez 16
    f41r.1     pshey kedaleey[-] oked[-] seekeeey opshes opchd qotchedy[-] shkakeedy[-]
    f41r.2     ykeeo alshey ykedy[-] kesh dy dy dor ycheoky qokeed[-] chpy qokedy[-] dy
    f41r.3     qok say qokedy[-] ychdykchdy qokedy[-] qokedy[-] shekchy cheky daly
    f41r.4     chdchy ytcheeky ypchedy[-] schdy ytedy[-] cthhy chees oteey otal dam
    f41r.5     qotchy sal yteedy[-] kchdy dchedy[-] keedy[-] dchedy[-] dalain
f41r, odstavec 2: s o 4, bez 26
    f41r.6     shedey[-] polchedy[-] qokeey chekedy[-] ytey chkeeod[o] ypchedpy[-] shepy shedy[-]
    f41r.7     parchdy kchey yteedy[-] qokeodo[o] okedy[-] chkedy[-] qokedy[-] chedy[-] qokedy[-]
    f41r.8     dair chedy[-] chckhy qokey lchdy qokedy[-] qokal chekedy[-] qodar ag
    f41r.9     qokeedy[-] okedy[-] chekedy[-] chedy[-] chckheody[o] chekol daiin cheo al otedy[-]
    f41r.10    sshok shedy[-] qekchdy dchdaldy ykedy[-] qokeedy[-] qokedy[-] qokeg
    f41r.11    ykeod[o] ykeedy[-] chekeedy[-] cheked[-]
f41v, odstavec 1: s o 8, bez 9
    f41v.2     pcheody[o] qofcheepy ofchdy cfhekchdy ypchedy[-] chepchefy shdchdy qotal dar
    f41v.3     dshedy[-] tchey s aiin shekey okedy[-] okaly daiin okedy[-] ykeeody[o] choy keoy dam
    f41v.4     qokeody[o] okey qokeody[o] oleeol lkedy[-] lkeeody[o] qokeedy[-] okeey qokol sheols
    f41v.5     ycheos olchey daiin or cholalaiin oteedy[-] qoteol oteodar[o] orain
    f41v.6     tadaiin ol cheos yteedy[-] okal old oteol qokal or oteody[o]
    f41v.7     ykeey okey ykeeol ckhdy chdal ykeo aiin okeody[o] oly
```

H8 of 29 Oct ("f41r (`-edy`) × f41v (`-eody/-eol`)") holds on the pattern as a shift, not as a switch: f41v is mixed (8 : 9), words with `o` and without `o` stand on the same lines (`okedy ... okedy ykeeody`, `qokeody ... lkedy lkeeody qokeedy`). Only the first paragraph of f57r is clean.

## Part B: the words of f57r on the wheel (`wheel_table_run.txt`, `wheel_null_run.txt`)

The path is the module by which I290 was computed under one thread: `box.wheel.thread` (`thread.compositions` over the decompositions of `box.wheel.envelope`, the thread interval of each piece from `box.wheel.cut.where`; the script then was `scripts/analysis/kolo/thread_extract.py`). Discs 12|34: ring 1 and the row stand, rings 3 and 4 turn together. The position of the thread is in the places of the row under which the thread lies; the turn as the places of the row at which the beak points (bare `v` of ring 3).

**Condition in advance** (median turns per word at most 2):

| | median | words by number of turns | without a turn |
|---|---|---|---|
| first paragraph (15) | 2 | 0: 5, 1: 2, 2: 4, 6: 2, 9: 1, 23: 1 | 5 of 15 |
| second paragraph (17) | 0 | 0: 10, 2: 1, 5: 1, 6: 2, 12: 1, 15: 2 | 10 of 17 |
| both (32) | 1 | | 15 of 32 |
| wheel dealt as `matched`, 100 draws | 2 / 0 / 1 in all draws | words with a turn 10 to 11 / 7 / 17 to 18 | |

The condition formally passed, the table is built. Two reservations:

- The median is low because the shape does not write almost half the words at all, not because the words had one or two turns. The words that have turns have either 1 to 2 (`qokeeody`, `qokeody`, `qoteeody`, `cheody`, `tedy`), or 5 to 23 (`okeody`, `okeeody`, `sheody`, `chedy`, `kedy`).
- The number of turns per word is by construction the same on the drawn and on the dealt wheel: a piece from the standing disc and a piece from the turning disc get under one thread at some turn always, wherever the items stand. `oteeody` moreover stays in its place in all 100 draws (ring 4 has no other item of seven signs). The null `matched` therefore says nothing about the median; what depends on the position is how many words of a paragraph have a turn at ONE turn of the disc: drawn wheel 4 of 15 and 5 of 17, dealt median 5 (4 to 7) and 4 (3 to 6). The drawn wheel does not differ from the dealt one here.

**Table, first paragraph** (words with at most two turns in full; the others are in the output):

| line | word | front + rest | thread above the place of the row | beak on |
|---|---|---|---|---|
| .3 | `qokeeody` | `qok` from r1 `qokar` + `eeody` from r4 `oteeody` | `d` q4 | `169v` to `t` q4 |
| .3 | `qokeody` | `qok` from r1 `qokar` + `eody` from r4 `oteeody` | `d` q4 | `169v` to `t` q4 |
| .4 | `qoteeody` | `qo` from r1 `qokar` + `teeody` from r4 `oteeody` | `d` q4 | `169v` to `t` q4 |
| .4 | `qoteeody` | `q` from r1 `qokar` + the whole r4 `oteeody` | `l` q4 | `m` to `169v` q4 |
| .3, .4, .4 | `cheody` | `che` from r3 `chety` or `chedaiin` + `ody` from r1 `karody` | `t` q3 | `k` to `f/p` q1, or `s` to `170` q1 |
| .1, .3, .3, .4, .5 | `eodam`, `cheeody`, `cheekeody`, `chteody`, `cheeodam` | nothing | | |

**The pattern, in words.**

- The thread stands on `d` of the fourth quadrant and the beak on `169v` to `t` of the fourth quadrant: from the pair of items `qokar` (ring 1) and `oteeody` (ring 4) come `qokeeody`, `qokeody` (line 3, next to each other across `cheooky`) and `qoteeody` (line 4). That is the setting of I290 from f66r.54 unchanged. Three words of fifteen, all in `qo-`.
- Words in `ok-` and `sh-` take the same ending from `oteeody`, but the front from the neighbouring items of ring 1 in the fourth quadrant: `ok` from `okal` (thread above `v` or `k` q4, beak `t` to `s`, or `170` to `171` q4), `sh` from `shkeal` (thread above `169v` q4, beak `e` to `172` q4). The thread moves by 2, 4 and 7 places and the beak by about as much (by 1, 3 and 6): the cut on `oteeody` stays and the neighbouring items of ring 1 `qokar`, `okal`, `okal`, `shkeal` are slid under it. Between neighbouring words of the text this is not a step by one sign, though: from `qokeody` to `okeody` it is 2 places and a turned disc, and `okeody` and `okeeody` have 9 and 23 turns, so I am the one choosing the "pattern".
- On words in `ch-` it breaks: ring 1 has no item beginning with `ch`. `cheody` (three times) goes only the other way round, `che` from ring 3 and `ody` from `karody` (thread above `t` q3), and `cheeody`, `cheekeody`, `chteody`, `cheeodam`, `eodam` do not go at all. Eight words of fifteen are outside.
- The second paragraph is the reversed shape and even sparser: the wheel has no item in `…edy`, so `chedy`, `kedy`, `tedy` come out as a front from ring 3 or 4 (`ched` from `chedaiin`, `ked` from `kedar`, `te` from `teodar`) + `y` or `dy` from anywhere on ring 1 (`chedy` 15 turns, `kedy` 12, `tedy` 2); `sheedy` (twice), `qokeedy`, `ochedy`, `ckhhhdy`, `qokedam`, `cthedy`, `dshedy`, `cphedam`, `tcheodal` do not go. The setting of I290 (thread above `d` q4 and beak on `169v` to `t` q4) writes no word of the second paragraph; at the same turn of the disc only `kedy` goes, with the thread elsewhere (above `s` q3, `ke` from `kedar` + `dy` from `karody`).

**Items of the wheel with `e o d` and with `e d`** (drawn position; ring 1 stands with the row, 3 and 4 turn against it):

| | ring, item | item above the places of the row | signs `e (o) d` above |
|---|---|---|---|
| `e o d` | r3 `okeeod` | `s`, `170` q1 | `170` q1 |
| `e o d` | r3 `deeodal` | `v` to `m` q3 | `x` q3 |
| `e o d` | r4 `teodar` | `f/p` to `170` q3 | `169v` to `s` q3 |
| `e o d` | r4 `oteeody` | `m` to `t` q4 | `f/p` to `t` q4 |
| `e d` | r1 `rkedam` | `o`, `l` q2 | `o` q2 |
| `e d` | r3 `dkedar` | `l`, `d`, `r` q2 | `d` q2 |
| `e d` | r3 `chedaiin` | `170`, `171`, `y` q2 | `170` q2 |
| `e d` | r3 `kedar` | `y`, `e`, `172` q3, `o` q4 | `e` q3 |
| `e d` | middle `olkeedal` | | |

Ring 1 has `e o d` in no item. The items with `e o d` all lie in the middle of the quadrants (places 5 to 13). Three of the four items with `e d` lie above the seam of the row: `rkedam` and `dkedar` above `o`, `l`, `d` of the second quadrant, `kedar` above `e`, `172` of the third and `o` of the fourth.

**What lies above the seam of the row** (places `e`, `172` of one quadrant and `o`, `l`, `d` of the next; thread through the middle of the place, the sign under the thread in brackets):

| place | ring 1 | ring 3 | ring 4 |
|---|---|---|---|
| `e` q1 | gap `defo` / `f` | `l[k]eeol` | `[l]` |
| `172` q1 | `[o]` | `lkee[o]l` | gap `l` / `k` |
| `o` q2 | `r[k]edam` | gap `lkeeol` / `dkedar` | `[k]` |
| `l` q2 | `rkeda[m]` | `[d]kedar` | gap `k` / `x` |
| `d` q2 | `[sh]` | `dked[a]r` | `[x]` |
| `e` q2 | `d[sh]dy` | `[k]` | gap `t` / `l` |
| `172` q2 | gap `dshdy` / `dkals` | `[ch]ety` | gap `l` / `s` |
| `o` q3 | `d[k]als` | `che[t]y` | `[s]` |
| `l` q3 | `dkal[s]` | `chet[y]` | gap `s` / `d` |
| `d` q3 | `o[t]y` | gap `chety` / `x` | `[d]` |
| `e` q3 | gap `okeey` / `daram` | `ke[d]ar` | `ot[o]dal` |
| `172` q3 | `dar[a]m` | `ked[a]r` | `oto[d]al` |
| `o` q4 | gap `daram` / `qokar` | gap `kedar` / `dal` | `otoda[l]` |
| `l` q4 | `[q]okar` | gap `kedar` / `dal` | `otoda[l]` |
| `d` q4 | `qok[a]r` | `d[a]l` | gap `otodal` / `sheky` |
| `e` q4 | `she[r]` | `[v]` | gap `l` / `o` |
| `172` q4 | `[s]aiin` | gap `v` / `daiin` | gap `l` / `o` |
| `o` q1 | `[v]` | `d[a]iin` | gap `v` / `l` |
| `l` q1 | `s[a]ly` | `daii[n]` | `[l]` |
| `d` q1 | `sal[y]` | `o[t]ey` | gap `l` / `r` |

On the colleague's hypothesis (between `e` and `d` stands on the row across the seam `172`, `o`, `l`): no item with `e o d` lies above the seam; items with `e d` without `o` lie there. The only place where both meet is the seam of the first and second quadrant: `rkedam` of ring 1 has its `e d` above `o` of the second quadrant of the row, a ring lower `dkedar` stands with its `e d` above `d` of the same quadrant, and ring 3 has one place earlier `lkee[o]l` with `o` above `172`.

## Where it breaks and a new hypothesis

- The pattern as "`o` before `d`" is too narrow. In the first paragraph of f57r `o` stands after a run of `e` even where `d` does not follow (`cheo`, `cheop`, `cheotey`, `cheooky`, `cheocthy`), and the short clusters of hand 3 (f104r.36 to .38, f113r.10 to .12) are full of `o` everywhere (`chopar`, `orcheol`, `qokchol`, `cheoar`, `kcheeor`, `chokeo`, `shoo`, `chor chor`). That is what a text of language A looks like, where `o` between `e` and `d` is in 89 % of the words with the pattern.
- On the wheel the table gives no pattern for the paragraph: three words from one pair of items, eight words of fifteen the shape does not write, and the items with `e o d` do not lie above the seam of the row.

> ?? Builder's hypothesis (from `beyond_run.txt`, only a look): what switches on f57r between lines .5 and .6 is not an `o` inserted before `d` but `o` after a run of `e` altogether, and the unit for hand 5 is the side of a folio, on f57r the paragraph. Runs of `e` outside the pattern followed by `o`: f57r first paragraph 6 of 15, second 3 of 15; f41r 3 of 30 against f41v 10 of 23; f48r 13 of 35 against f48v 2 of 18. Every time in the same direction as the pattern (f41r 4 : 42, f41v 8 : 9, f48r 7 : 14, f48v 4 : 34). By hands: hand 2 0.15 outside the pattern and 0.04 in the pattern, hand 3 0.25 and 0.12, hand 5 0.27 and 0.30, A hand 1 0.38 and 0.91. It can be read so that the first paragraph of f57r is written in the setting of language A by a hand that otherwise writes B.
>
> Test, unchanged by a paragraph further: (1) for the paragraphs under the threshold (f104r.36 to .38, f113r.10 to .12, f104r.12 to .15, f86v3.15 to .17) and for their neighbours before and after, the share of `o` after a run of `e` outside the pattern should go with the share of `o` in the pattern; in `beyond_run.txt` there are so far only the pages of hand 5. (2) The other known differences of A against B (`cho-` against `che-`, `-ol` / `-or` against `-edy`) should go with it too, measured only on words WITHOUT the pattern, so that it is not the same number twice; `o` dealt among the paragraphs of a page is the null. (3) On f66r it does not work: there the pattern and `o` outside the pattern do not go together by paragraphs (the paragraph from .57 has 0 of 10 outside the pattern and 3 : 6 in the pattern), which fits with `o` on f66r being a dose of one body (`qok` + `eeody`), not a setting.

> ?? Second, from the wheel (not measured): above the seam of the first and second quadrant lies `e d` of ring 1 (`rkedam`) directly above `o` of the row. Whoever copies `…ed…` from ring 1 and between `e` and `d` reaches a ring lower to the row writes `e o d`; one place further (above `l`, where ring 1 has `m` and ring 3 `d` of `dkedar`) he gets `e d`. Test: words with `o` should have before `e` and after `d` what `rkedam` has around (`k` before, family `a` after: `…keodam`, `…keodar`, `…keodaiin`), words without `o` what `dkedar` has. On f57r the first paragraph does not meet this (`cheody`, `sheody`, `qoteeody` have no `k` before `e`), so I take it as the weaker of the two.

## Limits

- A view without a verdict; f57r is a page chosen by what it showed. The threshold of 8 words and one exception is from the brief; with a threshold of 5 and "at least 0.6" there are nine paragraphs.
- The paragraphs are those given by `box.sources` (`page.paragraphs`); on pages with one long paragraph (f111r.6 to .35 has 120 words with the pattern) a shorter section with `o` is lost.
- All pages except f66r and f85r1 are ZL. Quire and double leaf are from the ZL page variables (`analysis.stranka.bifolio_page_memory.bind`); fold-out folios (f85r1, f86v3) and fRos have no binding.
- Part B: only the shape I290 (two pieces from two rings of 1, 3, 4 under one thread, discs 12|34). Other groupings of the discs, a piece from the row, three pieces and a piece from inside an item were not tried. The turns are all listed, the "pattern" is a reading of the builder and for words with 9 to 23 turns it is a selection.
- The null `matched` leaves `oteeody` in place in all draws and does not change the number of turns per word by construction.
- The table of recto and verso for hand 5 stands on three folios.

## How to run it

From `data/`, one process; parts A in seconds, `null` about 3 minutes (100 processes one after another):

```
cd data
export PYTHONPATH=../scripts:../workbench/b0/2026-12-04_odstavec_o
R=results/2026-12-04_e_o_d_by_paragraph
W=../workbench/b0/2026-12-04_odstavec_o
timeout -s KILL 300 ~/voynich_venv/bin/python3 -m pytest $W ../tests/box/wheel/test_dealt_items.py -q
~/voynich_venv/bin/python3 $W/paragraph_show.py --part counts > $R/counts_run.txt
~/voynich_venv/bin/python3 $W/paragraph_show.py --part paragraphs > $R/paragraphs_run.txt
~/voynich_venv/bin/python3 $W/paragraph_show.py --part pages > $R/pages_run.txt
~/voynich_venv/bin/python3 $W/paragraph_show.py --part beyond > $R/beyond_run.txt
~/voynich_venv/bin/python3 $W/wheel_table.py table > $R/wheel_table_run.txt
~/voynich_venv/bin/python3 $W/wheel_table.py null > $R/wheel_null_run.txt
```

**Files:** `counts_run.txt` (pattern with `o` : without by hands, by continuation, words with disagreeing places, all pages with the source of the reading, quire and double leaf; B, then A), `paragraphs_run.txt` (kinds of paragraphs, dealt `o` on the side, the `o` paragraph whole with its neighbours, `plain` paragraphs next to a paragraph with at least 4 `o`, paragraphs close under the threshold; B, then A), `pages_run.txt` (folios by hands, recto next to verso, paragraphs of the pages of hand 5, f57r, f41r and f41v by lines), `beyond_run.txt` (runs of `e` outside the pattern with `o` and without, by hands and by pages and paragraphs of hand 5; for the new hypothesis), `wheel_table_run.txt` (condition, table word → turn, neighbouring words, turns with the most words, items with `e o d` and `e d`, seam of the row), `wheel_null_run.txt` (median of turns and most words at one turn on 100 dealt wheels).
