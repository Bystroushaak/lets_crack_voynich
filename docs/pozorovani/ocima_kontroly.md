# Three checks by eye on the scans

Written 2 Oct 2026. Three things that cannot be computed from the transcription and must be inspected on the scans. The images are in `images/ocima/`.

In brief:

1. **Plant pieces with the same label are not similar.** Of 19 pairs with the same word 3 are similar, of 19 random pairs 4.
2. **[The signs in the column on f66r](rada_znacek.md#f66r-the-same-signs-the-order-inconclusive) stand by lines of text, almost one per line, but have nothing to do with the line.** They are neither the first letters of lines nor letters from the lines.
3. **Of the ten strongest [parallel places](../gramatika/PARALELY.md) none looks like a copy.** Three are "maybe", seven nothing.

## 1. Are plant pieces with the same label similar?

### What I took

The pharmaceutical section (f88r–f89v2, f99r–f102v2) has in `docs/popisky/` [225 labels](../archiv/SIFRA_2026-10-13.md#popisky): 189 by a plant piece, 36 by a vessel. Five of them have no rectangle in `data/labels/` and dropped out (none is a repeated word).

Words that stand here at least twice number twelve. I count also a word inside a multi-word label, as `docs/popisky/SLOVA.md` does:

| word | how many times | where |
|---|---|---|
| `okol` | 4 | f88r 10, f89r2 7 (`okol shol dy`), f101v 10, f102v2 7 |
| `otoldy` | 3 | f89r1 4, f99r 14, f99v 2 |
| `otaldy` | 2 | f101v 2, f88r 7 (by a vessel) |
| `otory` | 2 | f102v2 8, f89v2 7 (by a vessel) |
| `okeody` | 2 | f102v1 2, f102v1 3 |
| `oky` | 2 | f99r 4, f99r 19 |
| `otaly` | 2 | f88r 6, f99v 6 |
| `otoky` | 2 | f88r 5, f99v 9 |
| `okaiin` | 2 | f88v 9, f89r1 9 (`okaiin dan`) |
| `chor` | 2 | f102v2 4, f99v 20 (`chor olekor`) |
| `dar` | 2 | f99r 26, f99v 5 (`dar ary`) |
| `otor` | 2 | f88r 14 (`otor am`), f99v 3 (`otor chy`) |

That gives 19 pairs (`okol` 6, `otoldy` 3, the others one each).

### How I judged

The script cut out the surroundings of each label (the label covered by a grey rectangle), for each pair with the same word it drew one random pair from the same two pages and the same kind (plant piece / vessel), shuffled all 38 pairs and numbered them. I judged all 38 blind: same / similar / different by the shape of the root, colour and leaves. I opened the key only afterwards.

The blindness is not complete: I had seen the list of words before judging. During judging, however, I did not know which pair was which, and the label was covered.

### Result

| | pairs | same | similar | different | same or similar |
|---|---|---|---|---|---|
| same label | 19 | 1 | 2 | 16 | 3 (16%) |
| random pairs | 19 | 0 | 4 | 15 | 4 (21%) |

Pairs with the same label are not more similar than random ones. The roots in this section are often similar by themselves (a brown or orange root with fingers), so "similar" comes out for every fifth pair regardless of the word.

The only pair I marked "same" is `dar` (f99r 26) and `dar ary` (f99v 5): on both a dark red cap with trickling fingers. They are the recto and verso of the same folio.

![dar on f99r and dar ary on f99v: twice a dark red root with trickling fingers](../../images/ocima/dvojice_dar.jpg)

Two "similar":

![otoldy on f99r and f89r1: two greenish roots bent into an arch](../../images/ocima/dvojice_otoldy.jpg)

![otaly on f88r and f99v: two pale roots with long fingers](../../images/ocima/dvojice_otaly.jpg)

Three "different". Two of them are the same word twice on the same page, and yet a different thing stands by it:

![okol on f88r and f101v: a stump with orange rootlets and a small tuber with a leaf](../../images/ocima/dvojice_okol.jpg)

![oky twice on f99r: a comb of pale rootlets and a dark brown root](../../images/ocima/dvojice_oky.jpg)

![okeody twice on f102v1: a fan with a pink bulb and orange-striped roots](../../images/ocima/dvojice_okeody.jpg)

For comparison two random pairs (different words) that came out as similar:

![random pair cheody and orald: two orange-brown roots](../../images/ocima/nahodna_podobna_1.jpg)

![random pair osain and cheody: two orange-red roots](../../images/ocima/nahodna_podobna_2.jpg)

`okol` stands four times and all six pairs are different: a stump with orange rootlets (f88r), a lying olive root (f89r2), a small orange tuber with a leaf (f101v), green leaves (f102v2). `otoldy` stands three times: two pairs different, one similar.

### Pairs with the same label

The number is the order in the shuffled set. "No." is the number of the label on the page (heading `## N.` in `docs/popisky/<page>.md`).

| # | word | first piece | second piece | verdict | what is seen |
|---|---|---|---|---|---|
| 22 | `chor` | f99v no. 20 `chor olekor` | f102v2 no. 4 `chor` | **different** | an ochre fringed root against a dark little leaf and a hairy root |
| 28 | `dar` | f99r no. 26 `dar` | f99v no. 5 `dar ary` | **same** | both a dark red cap with trickling fingers |
| 1 | `okaiin` | f89r1 no. 9 `okaiin dan` | f88v no. 9 `okaiin` | **different** | both pale long roots, one coiled into a loop, the other knotty with a leaf |
| 14 | `okeody` | f102v1 no. 3 `okeody` | f102v1 no. 2 `okeody` | **different** | a fan-like white root with a pink bulb against orange-striped roots |
| 3 | `okol` | f89r2 no. 7 `okol shol dy` | f88r no. 10 `okol` | **different** | a lying olive root against a stump with orange rootlets |
| 12 | `okol` | f88r no. 10 `okol` | f101v no. 10 `okol` | **different** | a stump with orange rootlets against a small orange tuber with a large leaf |
| 20 | `okol` | f102v2 no. 7 `okol` | f101v no. 10 `okol` | **different** | leaves of different shapes; on the right in addition an orange tuber |
| 21 | `okol` | f89r2 no. 7 `okol shol dy` | f102v2 no. 7 `okol` | **different** | a lying olive root against green leaves |
| 25 | `okol` | f88r no. 10 `okol` | f102v2 no. 7 `okol` | **different** | a stump with rootlets against green leaves |
| 29 | `okol` | f89r2 no. 7 `okol shol dy` | f101v no. 10 `okol` | **different** | a lying olive root against an orange tuber with a leaf |
| 7 | `oky` | f99r no. 19 `oky` | f99r no. 4 `oky` | **different** | a comb of pale rootlets against a dark brown root |
| 33 | `otaldy` | f101v no. 2 `otaldy` | f88r no. 7 `otaldy` | **different** | large green leaves against orange tangled roots (one by a vessel) |
| 19 | `otaly` | f88r no. 6 `otaly` | f99v no. 6 `otaly` | **similar** | both pale to olive roots with many long fingers |
| 4 | `otoky` | f99v no. 9 `otoky` | f88r no. 5 `otoky` | **different** | a red-striped cone against a brown spindle |
| 2 | `otoldy` | f99r no. 14 `otoldy` | f89r1 no. 4 `otoldy` | **similar** | both greenish, bent into an arch |
| 6 | `otoldy` | f99r no. 14 `otoldy` | f99v no. 2 `otoldy` | **different** | a light green tuber against a red stake |
| 37 | `otoldy` | f99v no. 2 `otoldy` | f89r1 no. 4 `otoldy` | **different** | a red stake with hairs against a green-brown arch |
| 5 | `otor` | f88r no. 14 `otor am` | f99v no. 3 `otor chy` | **different** | a stump with orange rootlets against a red stake with hairs |
| 26 | `otory` | f89v2 no. 7 `otory` | f102v2 no. 8 `otory` | **different** | an orange looped root against green leaves (one by a vessel) |

### Random pairs

| # | first piece | second piece | verdict | what is seen |
|---|---|---|---|---|
| 8 | f99v no. 18 `okechy` | f99r no. 22 `cheotchy` | **different** | a pink stump against a pale tuft of long fibres |
| 9 | f101v no. 18 `olaran` | f102v2 no. 13 `sarol` | **different** | long narrow leaves against a lobed leaf |
| 10 | f88r no. 6 `otaly` | f102v2 no. 9 `okody` | **different** | a pale tangled root against a brown tuft and a toothed leaf |
| 11 | f99r no. 31 `dam` | f99v no. 21 `okeodor` | **similar** | both light brown, two-part, with fringes |
| 13 | f99v no. 6 `otaly` | f102v2 no. 8 `otory` | **different** | an olive spider-like root against green leaves |
| 15 | f99r no. 5 `salo` | f99r no. 24 `okos` | **different** | a ribbed root against a dotted tangled one |
| 16 | f89r2 no. 12 `cheody` | f88r no. 3 `orald` | **similar** | both orange-brown roots with several thick fingers |
| 17 | f102v1 no. 3 `okeody` | f102v1 no. 7 `ypcholdy` | **different** | a fan and a pink bulb against an ochre root between two leaves |
| 18 | f88r no. 1 `otorchety` | f101v no. 1 `sairaly` | **different** | a pale bundle of rootlets against red flowers on a stem (one by a vessel) |
| 23 | f99v no. 13 `sary` | f88r no. 4 `oldar` | **different** | a dark brown starfish against a brown root with pale rootlets |
| 24 | f88r no. 9 `dary` | f99v no. 11 `oeeesary` | **different** | a brown root with long fibres against a pale ribbed one |
| 27 | f89r1 no. 3 `oldam` | f99r no. 26 `dar` | **different** | a light orange hairy root against a dark red one |
| 30 | f88v no. 8 `cheosdy` | f89r1 no. 9 `okaiin dan` | **different** | a green leaf and a red root against a pale coiled root |
| 31 | f102v2 no. 16 `osain` | f89r2 no. 12 `cheody` | **similar** | both orange-red roots with a thick body and fingers |
| 32 | f88r no. 2 `osal` | f101v no. 10 `okol` | **different** | a pale bundle against an orange tuber with a leaf |
| 34 | f99v no. 6 `otaly` | f89r1 no. 2 `qkol` | **different** | an olive spider-like root against a thick pink carrot |
| 35 | f89r2 no. 17 `ofakal` | f101v no. 17 `odor` | **similar** | both have a green leaf with a toothed edge |
| 36 | f99v no. 5 `dar ary` | f88r no. 14 `otor am` | **different** | a small dark red root against a stump with orange rootlets |
| 38 | f102v2 no. 13 `sarol` | f89v2 no. 7 `otory` | **different** | a lobed leaf against an orange looped root (one by a vessel) |

### Words that stand by a plant piece and elsewhere at the same time

There is nothing to inspect here, a list is enough. 44 words stand by a plant piece or a vessel and at the same time as a label outside the pharmaceutical section. Of the twelve repeated words above it is nine:

| word | by a plant / vessel | elsewhere |
|---|---|---|
| `otaly` | 2 | 7: six figures in the zodiac (f70v1, f70v2, f72v3 twice, f73r twice), one pipe (f84r) |
| `oky` | 2 | 6: a star (f68r3), four figures in the zodiac, a rosette |
| `okol` | 4 | 3: f67v1, a figure in the zodiac (f73v), a figure in a bath (f82v) |
| `okeody` | 2 | 3: figures in the zodiac (f72v2, f73r, f73v) |
| `dar` | 2 | 3: f67v1, f69r, a pipe (f78r) |
| `okaiin` | 2 | 3: two figures in the zodiac, a pipe (f83v) |
| `otaldy` | 2 | 1: a figure in the zodiac (f70v2) |
| `otoldy` | 3 | 1: a rosette |
| `otor` | 2 | 1: a star (f68r1) |

Of those that stand by a plant only once: `otar` is also by a star and four figures in the zodiac, `otal` by five figures and a pipe, `okary` by three figures and in a rosette, `otol` by a star, two pipes and in a rosette.

The same word thus stands by a root, by a star, by a woman in the zodiac and by a pipe. Almost all these words begin with `ok-` or `ot-` (the exception is `dar`), so they belong to the most common type of label in the whole book.

### What follows

A word by a plant piece does not behave like a name of the plant or a name of a shape ("root", "leaf"): the same word stands by things that are not similar to each other, even on the same page. The sample is small (19 pairs) and almost only words of the type `ok-`/`ot-` repeat; about rare words that stand only once this check says nothing.

## 2. The column of signs on f66r

![f66r, the left part of the page: on the left a column of words, beside it a column of signs, on the right the text; the red numbers are lines of text](../../images/ocima/f66r_sloupec_radky.jpg)

The text has 32 lines in five paragraphs (loci f66r.50–81; paragraphs begin at lines 1, 8, 14, 18, 21). The column of signs has in the transcription 34 signs (f66r.16–49), the column of words 15 words (f66r.1–15).

### Do the signs stand by lines?

Yes. **By the first seventeen lines exactly one sign stands at the height of each line.** Between paragraphs (after line 13) the column has the same gap as the text. The column was thus written by lines, not as a separate list.

In the lower half (lines 18–32) there are 17 signs for 15 lines, that is, two more:

- by line 18 two stand: `o` at the top at the height of the large initial sign of the paragraph and `d` under it at the base of the line;
- between lines 23 and 26 there are four signs (`x`, `t`, `o`, `@195;`) for three lines. `@195;` is a small faint hook right under `o`; I assigned both to line 25.

From line 23 down the signs stand somewhat higher than the line and the assignment may be shifted by one line.

[The words in the left column](rada_znacek.md#the-column-of-words-on-f66r) have a step of their own, roughly one per two lines (spacing 130–180 points of the scan, lines 60–80). They do not keep to the lines exactly: five of fifteen stand between two lines. They pay no regard to the gaps between paragraphs.

### Table

"Word" is the word from the left column, if it stands at that height (in italics a note when it stands between two lines).

| line | locus | sign | word | first word of the line | first sign | sign = first sign? | is the sign in the line? | last word |
|---|---|---|---|---|---|---|---|---|
| 1 ¶ | f66r.50 | `y` | `rary` | `pdaiin` | `p` | no | yes | `okedals` |
| 2 | f66r.51 | `o` | | `sair` | `s` | no | yes | `qokshd` |
| 3 | f66r.52 | `s` | `rals` | `ykshedy` | `y` | no | yes | `chckhy` |
| 4 | f66r.53 | `sh` | | `shdy` | `sh` | **yes** | yes | `ar` |
| 5 | f66r.54 | `y` | `qor` | `qokeeody` | `q` | no | yes | `kodary` |
| 6 | f66r.55 | `d` | | `ykeeody` | `y` | no | yes | `rotaiin` |
| 7 | f66r.56 | `o` | | `dsheol` | `d` | no | yes | `sheodaiin` |
| 8 ¶ | f66r.57 | `f` | `dary` | `tocpheey` | `t` | no | no | `okyd` |
| 9 | f66r.58 | `@169;` | | `dsholdaiir` | `d` | no | no | `ykol` |
| 10 | f66r.59 | `x` | `ykeol` | `qo` | `q` | no | no | `dard` |
| 11 | f66r.60 | `air` | | `shor` | `sh` | no | no | `kardy` |
| 12 | f66r.61 | `d` | | `qokchey` | `q` | no | yes | `okedy` |
| 13 | f66r.62 | `sh` | `saly` *(between 12 and 13)* | `ol` | `o` | no | no | `daiin` |
| 14 ¶ | f66r.63 | `y` | | `pchof` | `p` | no | yes | `ofaram` |
| 15 | f66r.64 | `f` | `salf` *(between 14 and 15)* | `dalcheeeky` | `d` | no | no | `cheal` |
| 16 | f66r.65 | `f` | | `dor` | `d` | no | yes | `ry` |
| 17 | f66r.66 | `y` | `fary` | `shor` | `sh` | no | yes | `shes` |
| 18 ¶ | f66r.67 | `o`, `d` | | `psheody` | `p` | no | yes | `dair` |
| 19 | f66r.68 | `s` | `qotesy` *(between 18 and 19)* | `sair` | `s` | **yes** | yes | `dor` |
| 20 | f66r.69 | `f` | | `tosheo` | `t` | no | no | `oly` |
| 21 ¶ | f66r.70 | `c` | `ykaly` | `todeeey` | `t` | no | yes | `daly` |
| 22 | f66r.71 | `@172;` | | `saiir` | `s` | no | no | `kechody` |
| 23 | f66r.72 | `x` | `doly` | `sshedy` | `s` | no | no | `chey` |
| 24 | f66r.73 | `t` | | `ysheeod` | `y` | no | yes | `dor` |
| 25 | f66r.74 | `o`, `@195;` | `saiin` | `ydaiin` | `y` | no | yes | `otam` |
| 26 | f66r.75 | `l` | | `tcheo` | `t` | no | yes | `ol` |
| 27 | f66r.76 | `r` | `qokal` *(between 26 and 27)* | `daiin` | `d` | no | no | `otchdy` |
| 28 | f66r.77 | `t` | | `qokey` | `q` | no | no | `ldy` |
| 29 | f66r.78 | `o` | `qolsa` | `dor` | `d` | no | yes | `lodaiin` |
| 30 | f66r.79 | `x` | | `sheol` | `sh` | no | no | `cphedy` |
| 31 | f66r.80 | `p` | | `daiin` | `d` | no | no | `dkar` |
| 32 | f66r.81 | `d` | `raral` *(between 31 and 32)* | `lchey` | `l` | no | yes | `shckhar` |

¶ = beginning of a paragraph.

### Is the sign identical to the first sign of the line?

No. It agrees for 2 lines of 32 (line 4 `sh`, line 19 `s`). When I shuffle the signs of the column, on average 2.2 agreements come out. It is exactly chance. A shift by one or two lines up or down does not help (2 to 3 agreements, with shuffling 2.1).

### Is the sign anywhere in the line at least?

For common signs (`o`, `y`, `d`, `s`) this says nothing, they are in almost every line. The rare ones decide:

- `f` stands by four lines (8, 15, 16, 20). In the line itself it is only in one (16). In the text `f` is on 5 lines of 32.
- `x` stands by three lines (10, 23, 30). It is in none. In the text `x` is on two lines (15 and 13), by which it does not stand in the column.
- `p` stands by line 31, which has no `p`. The lines that begin with `p` (1, 14, 18) have in the column `y`, `y`, `o`.

A sign in the column is thus not pulled out of the line.

### Do lines with the same sign have anything in common?

I found nothing.

| sign | lines | first words | last words |
|---|---|---|---|
| `y` | 1, 5, 14, 17 | `pdaiin`, `qokeeody`, `pchof`, `shor` | `okedals`, `kodary`, `ofaram`, `shes` |
| `o` | 2, 7, 18, 25, 29 | `sair`, `dsheol`, `psheody`, `ydaiin`, `dor` | `qokshd`, `sheodaiin`, `dair`, `otam`, `lodaiin` |
| `d` | 6, 12, 18, 32 | `ykeeody`, `qokchey`, `psheody`, `lchey` | `rotaiin`, `okedy`, `dair`, `shckhar` |
| `f` | 8, 15, 16, 20 | `tocpheey`, `dalcheeeky`, `dor`, `tosheo` | `okyd`, `cheal`, `ry`, `oly` |
| `x` | 10, 23, 30 | `qo`, `sshedy`, `sheol` | `dard`, `chey`, `cphedy` |
| `s` | 3, 19 | `ykshedy`, `sair` | `chckhy`, `dor` |
| `sh` | 4, 13 | `shdy`, `ol` | `ar`, `daiin` |
| `t` | 24, 28 | `ysheeod`, `qokey` | `dor`, `ldy` |

No group has the same first word or the same ending of the last word. Closest is `o`: two of five lines end in `-daiin`. But `-aiin` also ends lines 6 and 13, which have a different sign.

Two lines begin with `dor` (16 and 29): in the column `f` and `o`. Two begin with `daiin` (27 and 31): `r` and `p`. Two begin with `shor` (11 and 17): `air` and `y`. Two `sair` (2 and 19): `o` and `s`. The same line beginning thus does not determine the sign.

The beginnings of paragraphs have `y`, `f`, `y`, `o` + `d`, `c`. Twice `y`, otherwise nothing. The double sign by line 18 is the only place where the column reacts in some way to the beginning of a paragraph.

### Summary

The column of signs is a marking of lines: one sign per line, at the height of the line, with a gap where there is a gap in the text. The value of the sign, however, is unrelated to the content of the line in any way I tried (first sign, sign in the line, first word, end of the line, beginning of a paragraph). The column of words on the left has a step of its own and adjoins the lines only loosely.

## 3. The ten strongest parallel places

For each pair I found both lines on the scan and inspected the surroundings (three lines above and below, the whole page reduced). I looked for three things: the same place on the page, a similar drawing, the same layout on the line.

**Result: copy 0, maybe 3, nothing 7.**

| # | pair | weight | verdict |
|---|---|---|---|
| 1 | f82r.6 ↔ f83v.4 | 35 | nothing |
| 2 | f76v.8 ↔ f78r.23 | 33 | nothing |
| 3 | f106r.19 ↔ f113v.49 | 33 | nothing |
| 4 | f79r.2 ↔ f81r.12 | 33 | maybe |
| 5 | f76v.18 ↔ f79r.24 | 32 | nothing |
| 6 | f46v.6 ↔ f76r.23 | 31 | nothing |
| 7 | f82r.1 ↔ f102v2.35 | 31 | maybe |
| 8 | f108v.4 ↔ f111r.40 | 30 | nothing |
| 9 | f76r.17 ↔ f83r.24 | 30 | maybe |
| 10 | f75r.42 ↔ f108r.9 | 30 | nothing |

### 1. f82r.6 ↔ f83v.4: nothing

Both places are in the middle of the first paragraph of the page (f82r lines 6–7 of 9, f83v lines 4–5 of 8) and both pages have at the top left a woman with a pipe. But that holds for most pages of the baths. The layout does not agree: on f82r the line is divided by a vertical pipe in the middle and the series begins in the left half of line 6; on f83v it begins only at the end of line 4 with two words and continues across the whole line 5. The break falls elsewhere (after `chedol` against after `qol oly`). Of fourteen aligned places four are literally the same (`qol`, `chedol`, `shedy`, and the similar `qokal`), all ordinary words of the baths.

![line f82r.6](../../images/paralely/f82r.6.jpg)

![line f83v.4](../../images/paralely/f83v.4.jpg)

### 2. f76v.8 ↔ f78r.23: nothing

On f76v the series is inside one long line (the second to last line of the first paragraph). On f78r it is in a narrow column to the left of the drawing of the pool and breaks across two short lines (`roiin okeedy` | `qokeedy kedy qokeey qokedy olol`). The drawing beside is different (a woman at the edge against a pool with women). Common is the rare `roiin` and after it words in `-keedy`, of which there is a full page here.

![line f76v.8 with a series of words](../../images/paralely/f76v.8.jpg)

![line f78r.23 with a series of words](../../images/paralely/f78r.23.jpg)

### 3. f106r.19 ↔ f113v.49: nothing

Both pages are recipes with stars at the margin and nothing else is on them, so the drawing does not distinguish. f106r.19 is the second line of a paragraph and the series stands there from the beginning of the line. f113v.49 is the third line of the last paragraph and at the same time the last line of the page; the series begins only with the third word. Common is the rare `ltal` at the end and `qokeey` at the beginning, between them three words in `-aiin`/`-ain`, each different.

### 4. f79r.2 ↔ f81r.12: maybe

![f79r, lines 1–3, and f81r, lines 11–13](../../images/ocima/paralela_f79r2_f81r12.jpg)

The only pair where the line break agrees: **on both pages `loly` is the last word of a line and the series continues at the beginning of the next.** On f79r `… qol sheey qoteey loly` | `yshealdy rshedy qoteedy …`, on f81r `… ol sheedy qokeey loly` | `dchol shedy qotedy …`. `loly` is a rare word and stands at the line end in both cases.

Against: the lines are of different length (f79r nine words, f81r six, because the text flows around a pipe), so the same break did not arise by copying the line word for word. On f79r the place is on the second line of the page, on f81r in the middle of the first paragraph. The three words before `loly` are only similar, not the same. Both pages have on the left a vertical row of women and pipes, but a different one.

### 5. f76v.18 ↔ f79r.24: nothing

Four words in `qo-` in a row (`qockhedy qodeey qolkeedy qokedy` against `qokshedy qolkeey qolkeedy qokedy`). On f76v it stands from the second word of the third line of the paragraph, on f79r at the beginning of the second to last line of the paragraph. By both there is a woman at the margin, as almost everywhere. A series of words in `qo-` is an ordinary thing in the baths; the weight is made by the rare `qolkeedy`.

![line f76v.18 with four words in qo-](../../images/paralely/f76v.18.jpg)

![line f79r.24 with four words in qo-](../../images/paralely/f79r.24.jpg)

### 6. f46v.6 ↔ f76r.23: nothing

A different kind of page: f46v is a herbal with a large plant, f76r is a page of text alone with a column of signs at the margin. On f46v the series is inside the sixth line (the last full line before the text is divided around the flowers). On f76r it breaks across the end of line 23 onto line 24. The same words are `shedy olaiin` and `sheedy qokaldy`, between them on f76r three extra words.

![line f46v.6](../../images/paralely/f46v.6.jpg)

![line f76r.23](../../images/paralely/f76r.23.jpg)

### 7. f82r.1 ↔ f102v2.35: maybe

![f82r, the first line of the page, and f102v2, lines 35–36](../../images/ocima/paralela_f82r1_f102v2_35.jpg)

The most literal of the ten: `qokeol daiin` … `okeeor cheey`, four words the same letter by letter, only on f82r there is an extra `shckhy` between them. **In both places the series is divided into two and two at the same point:** on f82r by a pipe that passes through the line, on f102v2 by the end of a line (`… qokeol daiin` | `okeeor cheey …`).

Against: these are two different sections and two different [hands](../../SCRIBES.md) (baths, hand 2; pharmacy, hand 1). f82r.1 is the very first line of the page under the drawing of women, f102v2.35 is the sixth line of the lower paragraph under the plant pieces. The drawings have nothing in common. `daiin` and `cheey` are ordinary words; rare are `qokeol` and `okeeor`. If one place copies the other, then across the boundary of sections and scribes, and that would be the only such case.

### 8. f108v.4 ↔ f111r.40: nothing

On f108v the series passes across the boundary of paragraphs: `al keedy` are the last two words of the first paragraph and `polaiin okedain okal otchedy qokeedy` is the beginning of the second (with an asterisk and a large initial sign). On f111r the whole series stands at the beginning of one line inside a paragraph (`saiin al keey okedain otedy qokeokedy`). What is an end and a beginning on one page is a continuous piece on the other. It does not look like a copy.

### 9. f76r.17 ↔ f83r.24: maybe

![f76r, lines 17 and 19, and f83r, the end of a paragraph and the beginning of the right column](../../images/ocima/paralela_f76r17_f83r24.jpg)

The alignment from the script shows this place worse than it looks on the scan. **On both pages five words stand at the beginning of a line:**

- f76r: `dcheedy qolchey qokeey qokeey chedy` (the beginning of the line under line 17)
- f83r: `qokeedy qolchey qokeey qokedy chedy` (the first line of the right column, f83r.25)

The second, third and fifth words are the same, the first and fourth differ by one to two signs. The same place on the line, the same order. Of the ten pairs this is closest to a copy.

Against: on f83r a new block of text begins with it (the column to the right of the drawing of women and the arch), on f76r it is a line in the middle of a long paragraph on a page without drawings. `qokeey` and `chedy` belong to the most common words of the baths; only `qolchey` is rare. Five ordinary words in the same order at the beginning of a line may be a scribe's habit of how to begin a line just as well as a copy.

### 10. f75r.42 ↔ f108r.9: nothing

Different sections and hands (baths, hand 2; recipes, hand 3). On f75r the series is in short lines to the left of the drawing of the pool and breaks after `dar` (`dshedy qokedy qokeedy qoteey qoteedy dar` | `yshedy chekar …`). On f108r it begins with the last word of line 9 and continues with line 10. Two words are the same (`qoteey`, `chekar`), the others only similar. Neither the break nor the place on the page agree.

![line f75r.42](../../images/paralely/f75r.42.jpg)

![line f108r.9](../../images/paralely/f108r.9.jpg)

### What follows

The computation in `docs/gramatika/PARALELY.md` says that copied series number in the book at most about ten. The inspection lowers that ceiling: **none of the ten looks like a line copied together with its layout.** Three deserve attention (4, 7, 9) and in all three it is the same thing: a short series of four to five words that stands the same way relative to the end or beginning of a line. This can be read in two ways. Either it is a short copy, or a habit of which words stand at the edge of a line. The second reading fits with [what is known about lines from elsewhere](../../PROPERTIES.md#line-and-paragraph) (a line behaves as a unit and its edges have words of their own).

A similar drawing around both places is for no pair beyond the fact that pages of the same section look alike.

## What I am not sure about

- **Part 1: blindness.** I knew the list of repeated words in advance. I judged by the numbers of pairs with the label covered, but it is not entirely blind. The boundary between "similar" and "different" is my estimate; another judge would swap a few pairs. It would change nothing in the conclusion until he swapped most of them.
- **Part 1: which piece belongs to the label.** I took the piece nearest to the label in the crop. By several labels two pieces stand close (a root and a leaf, or a vessel and a root) and I may have taken the wrong one.
- **Part 1: size.** 19 pairs, of them six from the single word `okol`. A difference of 3 against 4 means nothing in either direction.
- **Part 2: lines 23–31.** The signs here stand between lines and the assignment may be off by one line. Lines 1–17 are certain. This changes nothing in the conclusion (no relation to the content), I tried a shift by a line too.
- **Part 2: reading of the signs.** I take the signs of the column from the transcription, not from my own reading. On the scan some are faint (lines 9, 10, 11, 25).
- **Part 3: f76r.17 ↔ f83r.24.** I read the series on the scan aligned differently from what the script gives (five words at the beginning of a line instead of eight words across a break). I rely on the transcription of lines f76r.19 and f83r.25; it would be worth verifying that the script joins both places correctly.
- **Part 3: "maybe".** I have no comparison of how often four to five identical words meet at the edge of a line by chance. Without it I cannot say whether three "maybe" of ten is a lot or a little.
