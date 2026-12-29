# Analysis of the wheel on f57v

Everything we know about the wheel on folio f57v from our own reading: what stands on it sign by sign, where we read it differently from the common transcription and why, and what stands on the folio opposite. What RemoteFox thinks about the wheel is on the page [RemoteFox's theory](remotefox_teorie.md); the measurements and all experiments are in the [experiment write-ups](remotefox_analyza_kola_pokusy.md).

> !! **RemoteFox:** Words in the Voynich do not link to each other: one word does not let you guess the next, as it works in every language ([Word order](PROPERTIES.md#word-order)). So it is clear that something randomizes them at the ciphertext level, so that the relations between words vanish. And because the last sign of the previous word influences the start of the next one by some rules ([seam between words](PROPERTIES.md#seam-between-words)), my theory from the beginning was that the key is always the last letter of the previous word. At the starts of lines, special letters are literally added to the words, so that there is something to encrypt with ([extra sign at the start of a line](../docs/archiv/EXPERIMENTY_do_2026-10-29.md#ma-prvni-slovo-radku-znak-navic)). What was unclear was which encryption algorithm was used ([overview of the machines tried](docs/archiv/hypotezy_agenti/mechanismus.md)). And then, given the task "find everything that could work as numbers", I run into this totally alien WTF page. It quite obviously describes an encryption machine: they repeat the alphabet four times and so on.
>
> In the whole Voynich absolutely nothing makes sense. Like nothing, it literally defies analysis: the same labels stand by different things ([labels and pictures](PROPERTIES.md#labels-and-pictures)), words have word grammar but no sentence grammar. And then this. On this, everything makes sense. And it literally has a tutorial on the opposite page, lol ([folio f66r](#folio-opposite-the-wheel-f66r)). And special signs that are used only in these two places ([five signs](#five-signs-that-are-only-here-in-the-whole-manuscript)).
>
> **My point: this is EXTREMELY suspicious and I bet it is literally the algorithm it is encrypted with.**

> ++ **What of RemoteFox's intuitions held up (21 Oct 2026).** The intuition often ran ahead of the measurement here, and where the measurement could refute it, it has not refuted it so far:
>
> - **The writing in a line goes the way the wheel is laid out** (box below; FAKTA I95, I96): words with `e` stand near the start of the line, words with the family `a` near the end, `k` before `t`, in all three hands. A null that shuffles the words within the line never gives this.
> - **A key from the last letter of the previous word** is not confirmed, but only now can it be tried honestly. Brute force could not find it up to 20 Oct, even if it held: the score counted as a win a program that writes almost everything, and thereby penalized a cipher that writes around only a part of the pieces. The planted text moreover had words four times longer than the manuscript (FAKTA I140). With the corrected score the check on 21 Oct finds a planted cipher of this type in the shape of the manuscript, even if it writes around only a fifth of the pieces and the rest is filler: it is first of 45 programs and returns 12 of 16 letters of the key. The recomputation on the manuscript is running.

> ++ **The writing goes with the place of the word in the line, and goes the way the wheel is laid out (12 Oct 2026).** Where in the line a word stands is not chance. Words with `e` and without the family `a` stand near the start of the line, words with the family `a` and without `e` near the end (33 % on the second word, 52 % on the second-to-last), and inside both groups `k` is near the start of the line and `t` near the end (27 → 38 %, the same in all three hands). A null that shuffles the words within the line never gives this; a null that leaves them in place always gives it. It is the place in the line, not the influence of the words before: on every new line it starts again ([quadrant by line](remotefox_analyza_kola_pokusy.md#does-a-quadrant-of-the-wheel-go-forward-along-the-line), [`k` against `t` by line](remotefox_analyza_kola_pokusy.md#does-the-count-of-e-and-the-loop-of-the-gallows-also-go-with-the-place-in-the-line); FAKTA I95, I96).
>
> The same lies on the wheel: words with `e` behind the start line, words with `a` before it, and in the row and on ring 3 too `k` stands before `t`. So the scribe, when writing a line, goes along the aid word by word from its start and with a new line returns it to the start. Nobody keeps such a regularity up from the head; it is kept by the turning of the wheel. This is the proof that the encryption goes around the wheel: not that the words fit together, but that the text behaves line by line the way the wheel is drawn.

## The wheel on the scan and in the transcription

![The wheel on f57v, scan](images/teorie/f57v_kolo_sken.jpg)

![The wheel on f57v, transcription into Latin letters](images/teorie/f57v_kolo_prepis.svg)

![The wheel on f57v, scan with Latin letters above every word](images/teorie/f57v_kolo_sken_s_prepisem.jpg)

Three pictures of the same thing: the scan, the transcription into Latin letters, and the scan with Latin letters written right outside each ring, above the word it belongs to, and for the inscriptions in the centre beside them (marks in red, words in blue, four signs that the transcription gives only under a number in violet). Four rings around the centre with four figures, read clockwise. In the tables below the number (169v, 170, 171, 172) is a rare sign that has no letter in the Latin transcription. At the top left outside the circle stands a single word, `dairal`.

## Where we read the wheel differently from the transcription

[toggle] Details: what we checked while reading and where our reading differs from the transcription

> !! The wheel on this page is our normalized version, not the common transcription. We went through it with RemoteFox on 7 Oct 2026 sign by sign.

What we did in the process:

- **Visual check of every sign against the scan.** For every item of all four rings and for the inscriptions in the centre we compared what stands in the transcription with what is on the parchment, including position (where exactly the item starts and ends).
- **Division into words and marks.** Where the transcription leaves the space uncertain, the width of the gap measured on the scan decided, and the rules of word construction that we measured on the text of the manuscript (what is a valid start, core and ending, whether the word stands elsewhere too).
- **Isolated forms we take as a slipped hand.** A sign that is in the whole manuscript once and stands in a place where another one regularly repeats otherwise, we read as that other one.

From the common transcription of the manuscript (ZL) the pictures and tables on this page therefore differ in these places:

The line numbers are the numbers of the blocks in the picture below the table; each block is that place cut out of the scan with its neighbours, our reading under it, the changed place in red.

| no. | place | transcription | our reading |
|---|---|---|---|
| 1 | outer ring, start | `sal`, `y` | `saly`: stands as a word in the column of folio f66r; written spread out, the gaps are on the edge ([gaps](remotefox_analyza_kola_pokusy.md#is-the-word-column-of-f66r-close-precisely-to-the-wheel-of-f57v-and-does-the-order-of-the-items-on-the-wheel-matter), I85) |
| 2 | outer ring, start | `vs`, `ar` as words | marks: `vs` is a little roof and a hook, `ar` by itself; after them `okees` |
| 3 | outer ring | `dy`, `das` | `dydas`: between `dy` and `das` 0.75°, around 1.8° and 2.25° |
| 4 | outer ring, end | `s`, `aiin` | `saiin`: between `s` and `aiin` 0.15°, written together; the same word stands in the column of folio f66r |
| 5 | outer ring, mark after `soefchees` and `l` (11.6° to 13.9°) | `g` | `m`: `g` and `m` are the same final stroke, on a little arc and on a little bar ([write-up](remotefox_abeceda.md#the-sign-b-is-probably-n-after-a-run-of-e)); `m` is in the row in the eighth place, `g` is not in it |
| 6 | third ring | `yf`, `vo` as words | marks: `yf` between `dkedar` and `aros`, `vo` between `deeodal` and `tchor`; `vo` is probably `v` and the loop of sign 169 in reversed order ([numbered signs](#numbered-signs-on-the-folio-and-on-the-wheel)) |
| 7 | third ring | `{ch'}` | `sh`: a bench and above it a short bar instead of a hook ([comparison](#the-sign-the-transcription-gives-as-ch-is-sh)). `sh` is one sign, two little arcs and a loop above them, that is `ee` with a hook (RemoteFox, 11 Oct 2026); it has nothing in common with the mark `s y` |
| 8 | centre | `ara?arar` | `aralarar` ([centre](#centre-four-figures-and-eight-inscriptions); not in the picture) |
| 9 | row, sixteenth place of the first quadrant | `I` | `e`, slipped hand: the same sign as in the other three quadrants ([crop](#the-sixteenth-sign-of-the-row-in-all-four-quadrants)) |
| 10 | row, sixteenth place in the second to fourth quadrant; fourth ring, first quadrant (7.7° to 12.35°, under sign 170); column of folio f66r, sign 22 | `c` | `e`: one little arc, the same as `e` in the text (RemoteFox, 11 Oct 2026 evening, after inspecting ten bare `c` in the book; [box](remotefox_abeceda.md#gallows-in-a-bench-as-a-compound)). In the picture beside them from the text of the folio `oteedy` (two `e`), `opchedy` (bench: two little arcs joined by a bar) and `cthdy` (gallows between two little arcs) |
| 11 | fourth ring, second quadrant (111° to 115°) | `[a:?]` | `y`: a little arc open downwards with a tail, without the loop that `a` has in `ar` two items beside ([crop](remotefox_analyza_spojeni_dokumentu.md#geometry-of-the-wheel)) |
| 12 | row, twelfth place in all quadrants; fourth ring, 104° to 108° | `r` | from 2 Nov 2026 as a trial `s` with a green question mark, `s?` (RemoteFox: "maybe try that r? = s", "we should probably try the simplest explanation first"); until then `r?`: RemoteFox takes it for neither `r` nor `s`, "something like a rotated 2" ([crops](remotefox_analyza_spojeni_dokumentu.md#geometry-of-the-wheel)). The twelfth place we have led from earlier as the "two" against the "question mark" on the fourth, and the same shape is written by the transcription in the column on f49v as `@192` ([column f49v](#folio-f49v-the-column-before-the-lines-and-the-row-of-five-in-it), E22); that sign (4× in the manuscript) proves nothing according to RemoteFox, "somebody's hand slipped" |
| 13 | third ring, 131° to 142° | `eeety` | `chety`: the first two little arcs are joined by a bar, it is a bench and after it `e` (RemoteFox, 12 Oct 2026). The word `chety` the book writes elsewhere too, among others on the folio opposite (f66r, line 81) |
| 14 | fourth ring, 160.6° to 172.4° | `dar` | `d` and `as` (RemoteFox, 2 Nov 2026: "let's count it as dar -> d as", "that d stands quite a way before it"): on the scan the ink of `d` ends at 163.8°, `a` starts at 165.2° and is faded |
| 15 | third ring, 207° to 220° | `kedar` | `tedar`: the gallows has the loop on the left, as the `t` of `tchor` and `chety` on the same ring; the `k` of `dkedar` has none (RemoteFox, 21 Dec 2026, on the scan) |

![Every place where we read the wheel differently from the transcription, cut out of the scan with its neighbours; under the band our reading, the changed place in red; beside e from the text of folio f66r two e, a bench and a gallows in a bench](images/teorie/f57v_cteni_jinak.jpg)

The script `scripts/figures/f57v_readings_figure.py`, the output `data/results/2026-10-11_f57v_readings_figure/f57v_readings_figure_run.txt`.

The sign of the fourth ring we read `y` and the question marks at the five `r` we draw from late evening of 8 Oct 2026; the row thereby has seventeen different signs. The start of the outer ring we read `saly` from 8 Oct 2026; until then `sa` and the marks `l`, `y`. The measurements cited on this page (join of the rings, two examples of the rule, reading direction and others, I67 to I87) were computed still with three items and have not been remeasured: hence 1,643 starts (53 × 31 items) and 15 groups of marks, among them `l y`. The mark `g` of the outer ring we read `m` from 9 Oct 2026 (RemoteFox: "there is no g there, there is m instead"); in the cited measurements and in older write-ups the same pair of marks still stands as `l g`.

**From 2 Nov 2026** we read the twelfth place of the row and the sign of the fourth ring after `ar` `o` provisionally `s` (the question mark stays; it is a trial, not a certainty) and the `dar` of the fourth ring as `d` `as`. The fourth ring thereby has 36 items instead of 35 and still 17 different marks (`s` was already there); the row has 17 different signs even without the question mark, with `r` in the twelfth place there were 16. The runs of marks of the fourth ring are `ovlrm`, `efsylkxlr`, `osytlsdyd`, `xsl`. On f66r 2 lines with the sign `s` moved from "outside the row" to the row. The pictures and outputs of the wheel on this page are on the new reading unless written otherwise; the measurements and conclusions from earlier stand on the reading of their time and have not been recomputed; where the change concerns them, there is a note "from 2 Nov" by them.

### The sixteenth sign of the row in all four quadrants

The row of seventeen signs stands in the second ring four times. In the sixteenth place the transcription has `I` in the first quadrant, `c` in the other three. We read `e`: one little arc, the same as `e` in the text, in all four quadrants. The reason is in the red box in the section [Gallows in a bench as a compound](remotefox_abeceda.md#gallows-in-a-bench-as-a-compound) (RemoteFox, 11 Oct 2026 evening, after inspecting ten bare `c` in the book); we likewise read `e` for the sign of the fourth ring that the transcription reads `c`.

From the left the first to the fourth quadrant, every sign turned so that it stands upright:

![The sixteenth sign of the row of seventeen on f57v in four quadrants](images/teorie/f57v_sestnacty_znak.jpg)

| quadrant | transcription | what is on the parchment |
|---|---|---|
| 1. | `I` | a horizontal little flag to the right at the top and from its left end a straight slanting stroke down, without a finish |
| 2. | `c` | the same little flag, but the stroke down curves into a little arc and ends with a hook back to the right |
| 3. | `c` | a little flag at the top, a short vertical stroke on the left, a short little foot to the right at the bottom; angular, faintly written |
| 4. | `c` | the same as in the third |

The skeleton is the same in all four: a stroke to the right at the top and from its left end a stroke down. The first quadrant differs only in that the sign has no lower finish. **The sign `I` stands in the whole manuscript only once, here, and it is in a row that otherwise repeats four times the same (except the ninth place, where the form gradually changes). Somebody's hand slipped: it is the same sign written for the first time not carried through, not a different sign and not a special letter.** Not even the form in the second quadrant is the same as in the third and fourth, so the scribe did not have that sign in his hand. The bare `c` of the transcription, that is `c` outside a bench and compound signs, the book writes 179 times, almost always fused with a gallows, and RemoteFox reads it at ten random places six times as `e` written from below and joined to a gallows ([box](remotefox_abeceda.md#gallows-in-a-bench-as-a-compound)): therefore we read `e`.

### The sign the transcription gives as `ch'` is `sh`

In the third ring before the word `tedar` stands an isolated sign that the transcription writes `{ch'}`: "`ch` with an extra comma", one unusual sign. In the whole manuscript it is written like this only here. I read it as `sh` and so it is in the table and in the pictures.

![From the left: the sign from the third ring, a standalone sh from the first ring, the words shes, chedaiin and sher](images/teorie/f57v_sh_srovnani.jpg)

From the left: that sign, the standalone `sh` from the first ring, the word `shes`, the word `chedaiin` (starts with an ordinary `ch`), the word `sher`. The construction is the same as with `sh`: a bench and something above it. From an ordinary `ch` it differs clearly. From `sh` only in execution: instead of a full hook there is a short bar above the bench, shifted to the right, and it does not touch the bench. That part of the ring is written entirely in paler ink.

**Nobody invents a special sign to write it once in the whole book. A hand slipped, just as with `I` in the row.** The four numbered signs are a different case: each stands four times and always in the same place of the row, those are deliberate.

One agreement follows from it: in both text rings there then stands exactly one isolated `sh` as a mark. In the first between the words `rkedam` and `ofol`, in the third between `tchor` and `tedar`.

## Rings 2 and 4: signs

The second and fourth ring (counted from outside) are made of individual signs, not of words. The second is one row of seventeen signs written four times around. The fourth, by the centre, is a different text: mostly individual signs and at the end a few words.

### Second ring: the row of seventeen

The row stands on the wheel four times in succession, that is four quadrants of seventeen places. It is enough to write it once:

| place | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| sign | `o` | `l` | `d` | `r` | `v` | `x` | `k` | `m` | `f` / `p` | `169v` ![sign 169](images/teorie/znak_169.jpg) | `t` | `s?` | `170` ![sign 170](images/teorie/znak_170.jpg) | `171` ![sign 171](images/teorie/znak_171.jpg) | `y` | `e` | `172` ![sign 172](images/teorie/znak_172.jpg) |

The numbers 169, 170, 171 and 172 are signs for which the transcription has no letter ([below](#five-signs-that-are-only-here-in-the-whole-manuscript)). Sign 169 always stands tight with the sign `v`.

> !! **Extremely suspicious: the sign `v` is not used in the text of the book. It is a sign of the wheel.**
>
> [toggle] Details: where all `v` stands and what could have stood on f3r
>
> In the whole transcription `v` stands fifteen times. Fourteen times on the wheel f57v, once elsewhere.
>
> | where on the wheel | how many times |
> |---|---|
> | row of seventeen, fifth place | 4 |
> | right by sign 169 (transcription `169v`) | 4 |
> | ring 1: `v` at the start, `vs`, `v` before `r` | 3 |
> | ring 3: `vo`, `v` at the end | 2 |
> | ring 4 | 1 |
>
> The only occurrence outside the wheel is on folio [f3r](data/scans/f3r.jpg), line 9, in the word `vor` (`sho vor sheoldam otchody ol`, herbal of hand 1):
>
> ![f3r, line 9; the second word from the left is read vor by the transcription](images/teorie/f3r_vor.jpg)
>
> The first sign of that word is a small little roof with a short shoulder on the left, similar in shape to the `v` from the wheel, only narrower. It is the only such sign in the ordinary text of the whole book: either really `v`, or a different sign not carried through. From a single occurrence it cannot be decided.
>
> **What could stand there instead of `v`:** words in `-or` with one sign in front, cut out of the pages of the same hand at the same scale.
>
> ![The word vor from f3r beside the words ror, lor and sor of the same hand](images/teorie/f3r_vor_kandidati.jpg)
>
> | word | how many times in form A | of which right after a word in `-o` | how many times would be expected after `-o` |
> |---|---|---|---|
> | `vor` | 1 | 1 | 0.1 |
> | `ror` | 1 | 1 | 0.1 |
> | `lor` | 4 | 0 | 0.2 |
> | `sor` | 20 | 0 | 1.2 |
>
> `vor` stands after the word `sho`, that is after a word in `-o`. The only `ror` in the whole book stands in the same surroundings: `shctheo ror sheol ol` (f90v1, line 6) against `sho vor sheoldam otchody ol`.
>
> To the numbered signs 169 to 172, which are only on the wheel and on the folio opposite, thus belongs a fifth: an ordinary-looking letter that has its own place in the row, on the wheel serves also as a mark before words, and that the book does not write with.

> ?? **RemoteFox, hypothesis:** Is the sign `v` a separator? This is what the alphabet looks like when the signs that are only on the wheel and nowhere else are split: twice four, twice two.
>
> | `o l d r` | `x k m f/p` | `t r` | `y e` |
> |---|---|---|---|
> | after them `v` | after them `169` | after them `170 171` | after them `172` |

From 2 Nov 2026 the `r` of the group `t r` in this hypothesis (twelfth place) is read provisionally `s?`; the hypothesis stands as RemoteFox stated it.

> ?? **RemoteFox, hypothesis:** Is the sign `v` a visual beak that points to the word above it? Maybe when the circles are rotated? On this: at the start of the rings `v` stands at the end of the third and at the start of the first ([join of rings 1 and 3](#the-join-of-rings-1-and-3)).

> ?? **RemoteFox, question: is it deliberate?** I don't know, but it is remarkable. From `o` in the row `l`, `r`, `k`, `t` stand 1, 3, 6 and 10 places further, the gaps between them grow by one (triangular numbers):
>
> | sign | `o` | `l` | `r` | `k` | `t` |
> |---|---|---|---|---|---|
> | place in the row | 1 | 2 | 4 | 7 | 11 |
> | from `o` | 0 | 1 | 3 | 6 | 10 |
> | gap | | 1 | 2 | 3 | 4 |
>
> These are precisely the four most frequent signs that stand after `o` in the text (`ol`, `or`, `ok`, `ot`). We noticed it in retrospect: a solver of the movement of the wheel between signs learned on the manuscript the shifts 1, 3, 6, 10 and it turned out that they are carried only by the position of these four signs from `o`. A growing step within a word (position of the sign from the start of the word 1, 3, 6, 10) the text does not have, although the same test finds a planted growing step; pairs of signs on the true row do not stand out above shuffled rows. So it is a property of the wheel, not of the text, and the probability of such a coincidence cannot be computed in retrospect. → `scripts/archive/analysis/row_shift_geometry.py`, `data/results/2026-10-22_row_shift_geometry/row_shift_geometry_run.txt`

**The four repetitions differ in a single place:** at the ninth it is `f` in the first and second quadrant, `p` in the third and fourth.

![The ninth sign of the row of seventeen on f57v in four quadrants](images/teorie/f57v_devaty_znak.jpg)

From the left the first to the fourth quadrant, the sign turned so that it stands upright. In the first and second it has one loop on the right, in the third and fourth a second one is added on the left.

> ++ **Confirmed:** Four of the five signs that are never written before a line are not in the row on the wheel: `q`, `ch`, `sh`, `n`. The fifth, `e`, stands in it in the sixteenth place.
>
> Before the first word of a line the manuscript additionally writes only `y`, `d`, `t`, `s` and `p` (at the start of a paragraph also `k` and `f`). The signs `q`, `ch`, `sh`, `e` and `n` never stand there, and in the row of seventeen of the second ring only `e` of them is present. Yet `ch`, `q` and `sh` belong to the most frequent starts of words inside a line: the alphabet on the wheel is thus not the alphabet of ordinary text, but rather a stock of signs with which a line is started.
>
> Limits: it holds for the row, that is for the second ring. `sh` as a standalone sign stands on the wheel twice, in the first and in the third ring. And in the opposite direction it does not hold: `o`, `l`, `r`, `m` and `e` are in the row, and moreover they are not written before a line.

**What experiment 27 added to it** (11 Oct 2026; the whole account is on the [working page](remotefox_analyza_spojeni_dokumentu.md#experiment-27-seven-regularities-of-the-text-sought-on-the-wheel-and-four-procedures-for-how-to-use-the-aid), hypothesis 3): **the row alternates a sign with which one starts with a sign with which one ends.**

![Seventeen signs of one copy of the row cut out of the scan side by side, under each the number of the place, the reading and four numbers from the text of the book: how many words start with it, how many end with it, how many first words of lines and how many first words of paragraphs start with it](images/teorie/f57v_rada_zacina_konci.jpg)

- **The exception to the box above has a rule.** `l`, `r` and `m`, which are in the row and are not written before a line, stand in even places (2, 4 and 8) and are the signs with which words end. In odd places stand the signs with which one starts: `o`, `d`, `k`, `f` or `p`, `t`, `y`. It fits 8 of the 10 signs of the row with which the book writes. It does not fit `y`, which stands in an odd place and mostly closes words, and `e`, which stands in the even, sixteenth place and with which the book almost neither starts nor ends a word (0.4 % and 0.3 % of words).
- **The signs for the start of a line and paragraph stand symmetrically around the ninth place:** `d` and `y` six places from it (3rd and 15th place), `k` and `t` two (7th and 11th), `f` or `p` right on it. The larger the start, the nearer to the centre: a label and text in a circle most often start with `o` (1st place), a line with `d` or `y`, a paragraph with `k`, `t`, `p` or `f`.
- **The fourth ring alternates the same way, by groups:** between two signs with which one starts it always has at least two others.
- **What does not fit:** `s`, the fourth most frequent sign of a line, is not in the row. Seven places carry signs with which the book does not write, and nothing can be said of those. The groups of marks of rings 1 and 3 do not keep the alternation. Seen only after the inspection and it stands on ten signs.
- **Recomputation by other agents:** the numbers fit. Both columns of signs before lines (f66r and f49v) take 34 signs of 37 from odd places, whereas the fourth ring takes from both (10 from odd, 8 from even). The marks of rings 1 and 3 as individual signs are also mainly from odd places (23 of 31). Against: hand 4 never starts a paragraph with a sign from the ninth place (0 of 29), and `q` with `s`, which are not in the row, open 27 % of lines.
- **On the question whether `v` is a separator:** the signs with which the book does not write stand in places 5, 6, 10, 12, 13, 14 and 17. Places 5 and 13 (`v` and 170) lie precisely between the pair for a line (`d`, `y`) and the pair for a paragraph (`k`, `t`).
- **From 2 Nov 2026** the twelfth place is provisionally `s?`: `s` is thus in the row, in an even place, and the book writes with it (a word inside a line starts with it 2.5 %, ends 3.2 %, the first word of a line 12.2 %, the first word of a paragraph 1.6 %; the picture above already has those numbers). The points above are computed on the reading of the time (`s` outside the row, the twelfth place without a letter) and have not been recomputed.

The script `scripts/figures/wheel_as_manual_figures.py`, the output `data/results/2026-10-11_wheel_as_manual_figures/wheel_as_manual_figures_run.txt`.

### Fourth ring: the whole text

Clockwise, from the start of the ring, divided into the same quadrants as the row above it. Individual signs in bold, words in plain. `s?` is the sign that the transcription reads `r` and RemoteFox does not, from 2 Nov 2026 provisionally `s` ([Where we read the wheel differently from the transcription](#where-we-read-the-wheel-differently-from-the-transcription)).

| quadrant | transcription clockwise | items | signs including those in words |
|---|---|---|---|
| 1. | **`v`** **`l`** **`r`** **`m`** `aiin` **`d`** **`170`** **`e`** **`f`** **`s`** **`y`** **`l`** | 12 | 14 |
| 2. | **`k`** **`x`** **`l`** **`r`** **`171`** `ar` **`o`** **`s?`** **`y`** **`t`** **`l`** | 11 | 12 |
| 3. | **`s`** **`d`** **`y`** **`d`** `as` `teodar` `otodal` | 7 | 18 |
| 4. | `sheky` `oteeody` **`x`** **`s`** **`l`** **`o`** | 6 | 15 |

A run of little bars `ii` is counted as one sign, a numbered sign too.

![The fourth ring of f57v straightened from the scan, four quadrants one under another](images/teorie/f57v_prstenec4_ctvrtiny.jpg)

The same ring straightened from the scan, quadrant by quadrant one under another, with the reading under each band. The word `otodal` lies on the boundary of the third and fourth quadrant, so it is cut between two bands.

The first half of the circle is almost entirely individual signs, in the third and fourth quadrant it passes into words (`as`, `teodar`, `otodal`, `sheky`, `oteeody`). The seventeen signs of the row do not repeat in it, neither in order nor by quadrants.

### How they lie against each other

Both rings straightened from the scan into bands, quadrant by quadrant. At the top is the second ring with the numbers of the places of the row, under it the fourth. What stands on the wheel at the same angle stands here one above the other; the vertical little bars lead from the gaps between the signs of the row. Under each band is its reading (signs in red, words in blue, numbered signs in violet). The fourth ring is nearer the centre, and therefore in the picture stretched more than the second. Neighbouring bands overlap slightly at the edges.

**First quadrant**

![Rings 2 and 4 straightened, first quadrant](images/teorie/f57v_pasy_1.jpg)

**Second quadrant**

![Rings 2 and 4 straightened, second quadrant](images/teorie/f57v_pasy_2.jpg)

**Third quadrant**

![Rings 2 and 4 straightened, third quadrant](images/teorie/f57v_pasy_3.jpg)

**Fourth quadrant**

![Rings 2 and 4 straightened, fourth quadrant](images/teorie/f57v_pasy_4.jpg)

What can be seen in the bands: the signs of the fourth ring do not stand regularly under the signs of the row. In some places a sign is right under a sign, elsewhere under a gap, and words take the width of two to four places of the row (`aiin` under places 7 and 8, `teodar` under 10 to 12, `oteeody` under 9 to 11). One sign of the fourth ring thus does not correspond to one place of the row.

## Rings 1 and 3: rewrite rules

> ?? **RemoteFox, hypothesis:** The first and third ring are one and the same thing. They are not part of the encryption, it is a set of rewrite rules that did not fit on one ring, so they added another. Maybe they also have a geometric use, maybe not. And that single inconspicuous word outside the circle, `dairal`, is the start.

The full transcription of both rings, divided into the same quadrants as the row of signs. Individual signs (marks) are in bold, words in plain. `vs` and `ar` at the start of the first ring and `yf` and `vo` in the third are in bold too: I read them as marks, not as words. `saly`, `dydas` and `saiin` in the first ring I read each as one word; the transcription divides them with an uncertain space (`sal,y`, `dy,das` and `s,aiin`). On the scan there is 0.75° between `dy` and `das`, whereas around them 1.8° and 2.25°; between `s` and `aiin` only 0.15°, so they are written together. `saly` at the start of the ring is written spread out: between `sa` and `l` there is 0.85° and between `l` and `y` 1.05° (16.7 and 20.6 points of the scan), around the word 1.55° and 2.5°; tight together are only `s` and `a` (7 points). Until 8 Oct I therefore read that place as `sa` and two marks `l` and `y`. We read it as one word because `saly` stands as a word in the column of words on f66r, on the second half of the same sheet ([folio opposite](#what-stands-on-it)); `saiin` stands there too. The mark after `soefchees` and `l` is written `g` by the transcription; we read it `m` (RemoteFox, 9 Oct 2026: there is no `g` on the wheel). `g` and `m` are the same final stroke, once on a little arc and once on a little bar ([write-up](remotefox_abeceda.md#the-sign-b-is-probably-n-after-a-run-of-e)), and `m` stands in the row of seventeen in the eighth place, whereas `g` is not in it.

> ?? **RemoteFox, hypothesis:** The first quadrant of the third ring reads
>
> `daiin otey ofchey shes` **`o d`** `okeeod` **`l o`** `lkeeol`
>
> I read it as a write-up of a rule: first a few words that say what is to be done, and then two examples, each as a pair of marks and the word that arises from them. Something like "…rewrite rules for `o d` `okeeod` ↔ `l o` `lkeeol`".
>
> Both words have the same middle and differ only in the edge, and that edge is precisely from the letters of the marks before the word:
>
> | marks | word | decomposition |
> |---|---|---|
> | `o d` | `okeeod` | `o` + `kee` + `od` |
> | `l o` | `lkeeol` | `l` + `kee` + `ol` |
>
> Why it matters to me: the wheel alone does not give statistics that would match what the text of the manuscript does ([first](docs/pozorovani/lamac_kola_2.md) and [second wheel cracker](docs/pozorovani/lamac_kola_3.md)). What would fix it? A small set of rewrite rules applied to the output of the wheel afterwards. And here stands a pair of letters with an explanatory text around, exactly where the instructions for the aid would have such rules. **It is extremely suspicious that this is it.**
>
> Measured 8 Oct: [two examples of the rule](#two-examples-of-the-rule). The examples are unique on the wheel and in the book they have twins when `k` and `t` are taken as one sign; elsewhere on the wheel the rule does not hold.

### The start, outside the circle

`dairal`

The only word outside the circle. In the whole book it stands five times: here and four times in the text of other folios. It opens a paragraph or a page nowhere; twice it stands first in a line and looks like `airal` with an extra sign from the start of a line. All places with links to the scans: [Where `dairal` stands](#where-dairal-stands).

### Ring 1 (outer)

| quadrant | transcription clockwise |
|---|---|
| 1. | **`v`** `saly` `soeos` **`vs`** **`ar`** `okees` **`o`** **`d`** `soefchees` **`l`** **`m`** `sos` `okey` `defo` **`f`** **`o`** |
| 2. | `rkedam` **`sh`** `ofol` `sar` `ddal` `yty` **`s`** **`y`** `daiir` `otey` `dshdy` |
| 3. | `dkals` `oty` `pchchy` **`a`** **`r`** `opaiin` `dal` `karody` **`v`** **`r`** `okeey` `daram` |
| 4. | `qokar` `okal` `okal` **`d`** **`o`** **`l`** `shkeal` `dydas` **`o`** **`k`** `sher` `saiin` |

### Ring 3

| quadrant | transcription clockwise |
|---|---|
| 1. | `daiin` `otey` `ofchey` `shes` **`o`** **`d`** `okeeod` **`l`** **`o`** `lkeeol` |
| 2. | `dkedar` **`yf`** `aros` **`s`** **`y`** `chedaiin` **`k`** `chety` |
| 3. | **`x`** `deeodal` **`vo`** `tchor` **`sh`** `tedar` |
| 4. | `dal` **`172`** `daiin` `aiin` `otal` `daro` **`v`** |

### What the measurement says about it

Without interpretation: `dairal` stands at 317°, right above the first items of the first ring, and the three inner rings have at the same place (299° to 309°) the largest gap, that is their start. Groups of marks always stand before a word in twos or threes (`o d`, `l m`, `f o`, `s y`, `a r`, `v r`, `d o l`, `o k` in the first ring; `o d`, `l o`, `s y` in the third; [write-up](remotefox_analyza_kola_pokusy.md#are-the-pairs-of-marks-a-substitution-and-are-they-signs-from-word-beginnings)), and twice there follows a word that starts and ends with them: `o d okeeod`, `l o lkeeol`. The pairs `o d` and `s y` stand in both rings. Whether rings 1 and 3 are one text written one after the other has not been measured.

### Hypothesis: the rings show frames around one core, and the pair of marks is a frame written separately

> ?? **Hypothesis (11 Oct 2026 evening, reading side by side with RemoteFox; not measured).** The words on rings 1 and 3 are not words that should be looked for in the book. They are examples of one core (a gallows and after it a run of `e`) in different frames: `o…od`, `l…ol`, `d…dar`, `r…dam`, `s…s`. The pair of marks before the word is that frame written separately: the first mark is what the word starts with, both marks together are what it ends with. And the frames are not arbitrary: they are the first places of the row of seventeen, `o l d r` at the front and `d l r m` at the back. The row would then not be an alphabet, but a stock of frames.

This is written for you from the start, because it arose in the chat above two lines and cannot be read from the chat. It stands on three readings from today, all yours: the bench `ch` is two little arcs joined by a bar, that is `ee` ([box](remotefox_abeceda.md#gallows-in-a-bench-as-a-compound)); `sh` is one sign, two little arcs and a loop above them, that is `ee` with a hook, and it has nothing in common with the mark `s y`; and the sign that the transcription reads `c` on the wheel is `e` ([line 10 of the table of readings](#where-we-read-the-wheel-differently-from-the-transcription)). When the words of both rings are rewritten this way, it is visible what is in them.

#### Two sections side by side

The start of the third ring right after the line (from `(sh)es` to `t(ch)or`) and the top of the first ring (from `okees` to `ofol`), items in succession as they go clockwise. The bench is in parentheses so that it is visible that it is one sign; pairs of marks are in backticks. The third line is the third ring in `e`-spelling: `(ch)` as `ee`, `(sh)` as `ee`, spaces divide frame, core and frame.

| step | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ring 1 | okees | `o d` | soef(ch)ees | `l m` | sos okey | defo | `f o` | rkedam | `(sh)` | ofol | | | | | | |
| ring 3 | (sh)es | `o d` | okeeod | `l o` | lkeeol | dkedar | `yf` | aros | `s y` | (ch)edaiin | `k` | (ch)ety | `x` | deeodal | `vo` | t(ch)or |
| ring 3 as `e` | eee s | `o d` | o kee od | `l o` | l kee ol | d ke dar | `yf` | aros | `s y` | eee d aiin | `k` | eee t y | `x` | d eeo dal | `vo` | t ee or |

![The third ring from (sh)es to t(ch)or in two bands from the scan; under each item the reading and under it the e-spelling, frame in red, core in blue, marks on grey](images/teorie/f57v_ramy_prstenec3.jpg)

#### What is on the third ring: one core, four frames

Four words in succession have the same in the middle, `k` and a run of `e`, and differ only in what is around:

| word | where | frame at the front | core | frame at the back | pair of marks before the word | does the book write it? |
|---|---|---|---|---|---|---|
| `okeeod` | ring 3, step 3 | `o` | `k ee` | `od` | `o d` | only here; `okeod` 3 times, `oteeod` 2 times |
| `lkeeol` | ring 3, step 5 | `l` | `k ee` | `ol` | `l o` | 2 times (f107r.35, f111r.8) |
| `dkedar` | ring 3, step 6 | `d` | `k e` | `dar` | none, stands right after `lkeeol` | only here |
| `rkedam` | ring 1, step 8, above `dkedar` | `r` | `k e` | `dam` | `f o` | only here |

- **The frame at the front goes along the row:** `o`, `l`, `d`, `r` are the first four places of the row of seventeen, in its order, and the start of the second copy of the row lies precisely between those words ([experiment 27, hypothesis 5](remotefox_analyza_spojeni_dokumentu.md#experiment-27-seven-regularities-of-the-text-sought-on-the-wheel-and-four-procedures-for-how-to-use-the-aid)).
- **The frame at the back ends in `d`, `l`, `r`, `m`:** those are places 3, 2, 4 and 8 of the row, that is the signs of the row with which the book closes words (the even places from hypothesis 3 of experiment 27, and `d`). The first eight places of the row are thus completely taken apart into frames: at the front `o l d r`, at the back `l d r m`. Places 5 to 7 (`v`, `x`, `k`) are the core and signs with which the book does not write.
- **The pair of marks is a frame written separately.** With `o d` `okeeod`: the first mark `o` is the start, both marks `od` are the end. With `l o` `lkeeol`: the first mark `l` is the start, both marks `ol` are the end, only reversed. That is what stands in the [note on hypotheses 3 and 4](#note-on-hypotheses-3-and-4-one-example-fits-forwards-the-other-backwards) as an inconsistency; in this reading it is the same rule, the order of the marks in the end is free. With `dkedar` and `rkedam` there is no pair and the frame is just the word itself; before `rkedam` stands `f o`, and `o` is inside it, not on the edge.
- **What changes between the steps is the number of `e`, not the core:** `k ee`, `k ee`, `k e`, `k e`; further `eee t`, `d eeo`, `t ee`. Experiment 27 counted it as the series 3 3 2 2 1 0 ([hypothesis 6](remotefox_analyza_spojeni_dokumentu.md#experiment-27-seven-regularities-of-the-text-sought-on-the-wheel-and-four-procedures-for-how-to-use-the-aid)); in `e`-spelling it is visible without counting.

#### What is on the first ring: the same core in the frame `s`, symmetrically around `o d`

![The first ring from soeos to sos from the scan; clamps above the band link what stands symmetrically around the pair o d](images/teorie/f57v_ramy_prstenec1.jpg)

The top of the first ring is a mirror around `o d`: from outside inwards `soeos` and `sos` (two words written the same from both ends), `vs ar` and `l m` (two pairs of marks), `okees` and `soef(ch)ees` (two words in `-ees`), in the middle `o d`. Experiment 14 saw this symmetry here ("template symmetric around 169"); new is what is inside the words. In `e`-spelling `soef(ch)ees` is `s o e f eeee s`: again a gallows and a run of `e`, only with `f` instead of `k`, and `s` wrapped around from both sides. `okees` is `o kee s`: the core `k ee` as on the third ring, frame `o…s`. The frame `s…s` also have `soeos` and `sos`. The first ring thus shows the same core in the frame `s`, the third in the frames `o…od`, `l…ol`.

| word | frame at the front | core | frame at the back | does the book write it? |
|---|---|---|---|---|
| `soeos` | `s` | `o e o` | `s` | only here |
| `okees` | `o` | `k ee` | `s` | 18 times |
| `soef(ch)ees` | `s` | `o e f eeee` | `s` | only here |
| `sos` | `s` | `o` | `s` | 4 times |

#### What follows if it held

- **Rings 1 and 3 are not a table of words, they are a table of frames.** A word from the book is not to be looked for on them; a frame is to be looked for, and the word is just a demonstration of how the frame looks on the core.
- **The pair of marks is a substitution pair, as you read it:** two sides, and both are on the wheel. One side is the frame (the pair), the other is the word with that frame. What of it is in the book and what is not is then a question about frames, not about words: `o…od` and `l…ol` the book writes (the table of twins in [two examples of the rule](#two-examples-of-the-rule)), `s…s` and `r…dam` almost not.
- **The row of seventeen is a stock of frames,** at least in the first half. This would match the wheel being turned "a bit from the start": 83 % of the marks by words are from the first seven places (I31).

#### What does not fit

- `aros`, `defo`, `ofol`, `okey`, `sos` are short words without a gallows; `aros`, `defo` and `ofol` the book does not write and I see no frame in them.
- `(ch)edaiin` and `deeodal` have `d` in the middle, not a gallows; `(ch)ety` has the gallows only after the bench and `e`, not before them.
- The frames of the first and third ring are different (`s…s` against `o…od`), and why, I do not know.
- Seen after inspection, on 16 and 10 items; against chance none of it is measured. That after `o d` there stands in both rings a word that the book does not have is computed ([where on the wheel stands what the book does not write](#substitution-rules-as-an-inversion-what-was-replaced-is-not-in-the-text)), but it is weak (3.5 % after correction for the number of views).

#### What would decide it, and it can be computed cheaply

1. **The core under frames in the book.** Take all words of the book with the core "gallows and a run of `e`" and count under which frames they stand: `o…od`, `l…ol`, `d…ar`, `r…am`, `s…s` against the usual `qo…y`, `o…dy`. If the frames from the wheel carry the same core that the book otherwise writes under `qo…y`, it is a demonstration of a frame swap. Part is done: `o…od` and `l…ol` share in the book the middles after merging `k` and `t` (I68).
2. **A frame as a pair.** Do words with the same core and a different frame stand near each other in the book (`okeey lkeey` seven times, experiment 27)? Count for all pairs of frames from the wheel, against dealing.
3. **The row as a stock of frames.** How many words of the book have the frame at the front and at the back from the first eight places of the row, against words with a frame from elsewhere.

The picture script `scripts/figures/f57v_frames_figure.py`, the output `data/results/2026-10-11_f57v_frames_figure/f57v_frames_figure_run.txt`.

### The join of rings 1 and 3

A check of [hypothesis 1](#hypotheses-to-verify) that rings 1 and 3 are one text read from the third, because it did not fit into it.

> ?? **RemoteFox, hypothesis:** That `v` is that it jumped from above, or the other way round, and it joins `saiin` and `daiin`.

![The start of the rings of f57v straightened and enlarged: in the first ring saiin, line, v; in the third v, line, daiin](images/teorie/f57v_zacatek_cary.jpg)

In the first ring stand `saiin`, line, `v`. In the third `v`, line, `daiin`. So the third ring ends with the sign with which the first starts, and the first ends with a word almost the same as that with which the third starts. Of 1,643 ways in which the two rings could start, this comes out in a single one (anything similar at both joins in three). And `v` stands at the start in the fourth ring too.

**The loop written out in succession** (marks in bold, as in the tables above):

| step | what is read |
|---|---|
| third ring, from the line around | `daiin` `otey` `ofchey` `shes` **`o`** **`d`** `okeeod` **`l`** **`o`** `lkeeol` `dkedar` **`yf`** `aros` **`s`** **`y`** `chedaiin` **`k`** `chety` **`x`** `deeodal` **`vo`** `tchor` **`sh`** `tedar` `dal` **`172`** `daiin` `aiin` `otal` `daro` |
| jump out | **`v`** at the end of the third ring, **`v`** at the start of the first |
| first ring, from the line around | `saly` `soeos` **`vs`** **`ar`** `okees` **`o`** **`d`** `soefchees` **`l`** **`m`** `sos` `okey` `defo` **`f`** **`o`** `rkedam` **`sh`** `ofol` `sar` `ddal` `yty` **`s`** **`y`** `daiir` `otey` `dshdy` `dkals` `oty` `pchchy` **`a`** **`r`** `opaiin` `dal` `karody` **`v`** **`r`** `okeey` `daram` `qokar` `okal` `okal` **`d`** **`o`** **`l`** `shkeal` `dydas` **`o`** **`k`** `sher` `saiin` |
| return inwards | `saiin` at the end of the first ring, `daiin` at the start of the third |

It is a circle, so it can be entered by the first ring too: then `saiin`, `daiin` is a jump inwards and `v`, `v` a return outwards. `dairal` outside the circle stands by the start of the first ring, right above its `v`. The third ring has 31 items, the first 51; together 82.

![The wheel on f57v: what rings 1 and 3 have in common, joined by a line; in violet saiin and daiin, in orange v and v, in yellow the free space at the end of the third ring](images/teorie/f57v_kolo_prstence_1_3.jpg)

- **The rings are tied into a loop:** from the end of the third through `v` and `v` to the first, from the end of the first through `saiin` and `daiin` back to the third. In the picture it is the cross at the top left.
- **The direction of the jump does not follow from it.** But every `v` stands tight by the text on its side of the line, that is at the end of the third ring and at the start of the first; this speaks rather for "from the third into the first".
- **That the text did not fit into the third ring does not fit.** It ends with a free space (yellow), twice as large as any other gap in it, and the writing does not narrow towards the end. In the first ring the writing even widens towards the end by 30 %, whereas the row of seventeen, which had to fit four times, the scribe compresses.
- **They are not parallel copies of the same thing.** On a single ray stand, of what the rings share, only `s y` and almost `o d` (short connections); that a chance gives too.

One folio and pairs that I noticed before I counted them. Numbers and limits: [write-up](remotefox_analyza_kola_pokusy.md#are-rings-1-and-3-one-text-read-from-the-third), I67.

### Two examples of the rule

A check of [hypothesis 4](#hypotheses-to-verify): are `o d` `okeeod` and `l o` `lkeeol` two examples of a rule, and does that rule hold elsewhere?

![Pairs of marks of the first and third ring of f57v with the word after them, crops from the scan](images/znacky/f57v_dvojice_tvary.jpg)

- **A word dressed in its marks have only those two groups.** Of 15 groups of two or more marks the word after them starts with the first mark and ends with both only with `o d` and `l o`. When the same words are dealt among the groups anew, two such cases come out once in two hundred.
- **With the other thirteen groups nothing fits,** not even the start of the word.
- **In the book both words have twins.** The same middles are carried there by both edges, `o…od` and `l…ol` (counts in paragraphs, `k` and `t` taken as one sign):

| middle | `o` + middle + `od` | `l` + middle + `ol` |
|---|---|---|
| `k` | `okod` 4 | `lkol` 3 |
| `ke` | `okeod` 3 | `lkeol` 5 |
| `kee` | `okeeod` 2 (written `oteeod`) | `lkeeol` 2 |
| `kche` | `okcheod` 1 | `lkcheol` 1 |
| `kal` | `okalod` 1 | `lkalol` 1 |
| `p` | `opod` 1 | `lpol` 1 |

- **The pair from the wheel is thus a piece of a family of words that the book has.** So many common middles has only every fiftieth pair of similar edges.
- **It is not a general rule of the writing.** Words that start with a sign from their end are in the book slightly fewer than chance gives, and two free signs before a word in ordinary text do not dress that word.

Limits: I merged `k` and `t` only after I had seen `oteeod` beside `lkeeol`, and in forms of the text that cut words there is no twin. Numbers: [write-up](remotefox_analyza_kola_pokusy.md#is-the-first-quadrant-of-the-third-ring-a-write-up-of-a-rewriting-rule-with-two-examples), I68.

**What experiment 27 added to it** (11 Oct 2026; [working page](remotefox_analyza_spojeni_dokumentu.md#experiment-27-seven-regularities-of-the-text-sought-on-the-wheel-and-four-procedures-for-how-to-use-the-aid), hypothesis 5): **the examples are not two, they are four, and they go along the row.**

![A crop of the wheel from 355° to 66°: the first ring with the word rkedam, under it the row with the end of the first copy and the start of the second (o l d r) and the third ring with the marks o d, the word okeeod, the marks l o and the words lkeeol and dkedar](images/teorie/f57v_o_l_d_r.jpg)

- **Right after `lkeeol` stands in the third ring `dkedar` and above it in the first `rkedam`.** Again `ke` in the middle, and before it `d` and `r`. The first signs of those four words are `o`, `l`, `d`, `r`: the first four places of the row in its order. The start of the second copy of the row stands precisely between them.
- **Against chance:** the words of both rings dealt anew give three neighbouring words that carry before the gallows neighbouring places of the row 249 times of 20,000, and with the fourth above the last too 9 times of 20,000.
- **`l`, `d` and `r` are the signs with which the text most likes to start a word after `-o`** (`r` 5.6 times, `l` 3.9 times and `d` 3.4 times more often than elsewhere). `rkedam` and `lkeeol` are the only two words of the wheel that start with `r` or `l`, and both stand right after the mark `o`.
- **Recomputation by another agent: the first step lives in the text too.** The same word under `o` and right after it under `l` stands in the book seven times: `okeey lkeey` (f79v.37 and f108r.37), `oky lky` (f81v.11), `oteey lteey` (f107r.6), `okedy lkedy` (f108r.9), `okeedy lkeedy` (f111r.43 and f114r.30); with the words of the line in a new order it would be 2.9 times. The steps to `d` and `r` the text does not make; the book has only one form each of a place beside (`lkedar` on f111r.43, `dkedam` on f108r.21).
- **What does not fit:** the text itself does not give `d` or `r` before a gallows (hand 1 `d` 9 times and `r` not once of 3,677 words). The endings of the words (`od`, `ol`, `dar`, `dam`) do not have a rule that could be stated; `o d` and `l o` state the first two, `f o` before `rkedam` states nothing. The fourth word was visible only after inspection.

### Note on hypotheses 3 and 4: one example fits forwards, the other backwards

Both pairs of marks in the third ring are from the last two signs of the word that stands after them. But each in a different direction:

| marks | word | last two signs of the word | how the marks fit |
|---|---|---|---|
| `o d` | `okeeod` | `od` | in order, as they stand |
| `l o` | `lkeeol` | `ol` | reversed |

If the ring were read entirely from right to left, both pairs would turn and the inconsistency would remain, only swapped. The reading direction thus does not explain it by itself.

What can be done with it, so far without measurement:

- **The marks are not the end of the word, but its edges.** The first mark is the first sign of the word (`o` in `okeeod`, `l` in `lkeeol`), the second is a sign from the end. Then the first mark fits the same in both and what differs is only which sign of the end the second mark takes: the last (`d`), or the second-to-last (`o`).
- **They are two different rules,** not two examples of one.
- **It is a coincidence of two places.** Two words are not enough for a decision; therefore the fourth hypothesis has a test over all groups of marks in both rings ([above](#two-examples-of-the-rule)).

### Marks and a word as an example of the rule

> ?? **RemoteFox, 10 Oct 2026:** "That wheel, its structure and setting must be directly visible in the statistics, no? How the last sign influences the next word should literally be visible as a table." And on the groups of marks: "Maybe something of it is before? Maybe the other way round? Maybe the pair is a list of signs that really say that nothing is done with them? What if it is already there and we just cannot read it."

![Seam table: the row is the last sign of the word, the column the start, the first sign and the ending of the word after it; in red more often, in blue less often than elsewhere](images/teorie/sev_jako_tabulka.png)

A table from the text. The row is the last sign of the word, the column the property of the word after it, the number says how many times more often than elsewhere it stands there. About the start of the next word the end says a lot, about its ending almost nothing.

**A group of marks and the word after it is an example of this table.** The last mark of the group is read as the end of what is already written, and the word after it has the start that the text most often gives after such an end:

| on the wheel | rule from the table | in the text |
|---|---|---|
| `a r` `opaiin`, `v r` `okeey`, `vs ar` `okees` | after `-r` before `k` and `p` one puts `o` | 58 and 59 % |
| `s y` `daiir` | after `-y` before `a` one puts `d` | 72 %, with hand 1 85 % |
| `s y` `chedaiin` | after `-y` before `ch` nothing | 93 % |
| `l o` `lkeeol`, `f o` `rkedam` | after `-o` before `l` and `r` nothing | 87 and 85 % |
| `d o l` `shkeal`, `o k` `sher` | after `-l` and `-k` before `ch` nothing | 95 and 98 % |
| `vo` `tchor` | after `-o` before `k` nothing | 58 % |

- **12 groups of 14 fit,** with hand 1, which wrote the wheel, 11 of 13 (groups for which the text has at least five pairs). It does not fit `o d` `okeeod` (the text rather gives `qo` after `-d` before `k`, 44 % against 30 %) and `sh` `tedar`.
- **The rule holds after a mark, not after a word.** In the first ring the word after a mark has the right start 8 times of 8, the word after a word 8 times of 19. So the first ring is not a continuous text; a mark is the place where one says "after this ending". In the third ring the difference is smaller (after a mark 4 of 6, after a word 6 of 9).
- **Not one step earlier and not backwards.** An ending taken from the item two back fits in the first ring 5 times of 12, from the item after the word (reading counterclockwise) once of 6.
- **A sign before a line on f66r does not work like this:** the first word of a line has a start according to the sign before it only in 8 lines of 21.

Other readings of the group that we tried:

| reading | fits |
|---|---|
| the first mark is the end, instead of the last | 4 of 9 |
| the marks belong to the word before them (they are its frame, or what follows it) | 0 of 12 and 1 of 5 |
| the marks are nothing and the end of the word before the group decides | 12 of 18; this way `shes` `o d` `okeeod` fits too (after `-s` before `k` there is `o`) |
| the marks are the frame of the word after them (the first starts, the last ends) | only `o d` `okeeod` |
| the marks are a list of signs after which nothing is added | no: after the signs of the marks there stands a word without a start about as often as after others |

**The pair itself is a pair from the seam, only the order on the wheel is not always the order in the seam.** Six pairs meet in the text across a space two to three times more often than by chance; three as they stand, three reversed. In each there is one sign from `o`, `y`, `a` and one from the others.

| pair on the wheel | in the text across a space |
|---|---|
| `o d` | `-o` and after it `d-`: 2.4 times |
| `s y` | `-s` and after it `y-`: 1.9 times |
| `o k` | `-o` and after it `k-`: 2.0 times |
| `l o` | reversed, `-o` and after it `l-`: 3.0 times |
| `a r` | reversed, `-r` and after it `a-`: 3.1 times |
| `f o` | reversed, `-o` and after it `p-`: 2.0 times |

**From the statistics to the wheel.** The 35 strongest rules of the text (at least a hundred pairs, one start in at least 55 % of them) I looked for on rings 1, 3 and 4. 14 of them have a place there, together 27 places, and 22 of those places carry the start of the rule:

- after `-y` before `a` is `d`: `y` `daiir`, `okeey` `daram`, `y` `dar`
- after `-n` before `k` is `o`: `daiin` `otey`, `aiin` `otal`
- after `-r` before `k` is `o`: `ar` `okees`, `daiir` `otey`, `r` `okeey`, `qokar` `okal`, `teodar` `otodal`
- after `-l` before `y` is `d`: `shkeal` `dydas`; after `-o` before `a` is `d`: `daro` `daiin`

What has no place on the wheel (21 rules): that before `ch` after `-n`, `-r`, `-s` and `-o` nothing is put, that before `l` and `r` after `-n`, `-r` and `-l` `o` is put, and everything with `qo`. The wheel has a single word in `q`.

How I read it (interpretation, not measurement): rings 1 and 3 are a list of entries "the end of what already stands" and "the next word in the form it gets after that end". The start of the word (`o`, `d`, `qo`, nothing) is the glue between two words, not part of the message.

**What experiment 26 added to it** (10 Oct 2026; three readers got this reading as given, the whole account is on the [working page](remotefox_analyza_spojeni_dokumentu.md#experiment-26-the-seam-rule-as-given-how-the-wheel-says-it-and-what-remains-after-it)):

- **The comparison with chance that was missing here.** Words after the groups dealt anew among the groups fit on average in 7.7 of 15, and in 13 or more in 0.3 % of 10,000 dealings. When only the words that have some start are counted (where "nothing" cannot fit by itself), it is 6 of 7 and dealt words give it in 7 %.
- **With `aiin` as a mark 13 groups of 15 fit.** `aiin` of the third ring stands under 169 of the fourth copy of the row, where the first three copies have the marks `o d`, `s y` and `vo`. Read as the end, `n` has `otal` after it, and after `-n` before `k` the text writes `o` in 62 %.
- **`o d` `okeeod`, which does not fit, is written the same way by the folio too.** The line f66r.50 goes along the third ring and in place of the marks `o d` has `cholpchd okedals`: a word that ends in `d`, and after it `o` before `k`. Hand 1 itself after `-d` before `k` writes `o`, `y` and `qo` equally often (30 % each of 23 pairs).
- **The same join stands in the first ring four times,** above 170 and 171 of each copy of the row, twice with words and twice with marks: the picture and account at [`v` as a variable](#v-as-a-variable).
- **The table on the wheel is not complete:** it has neither `qo` nor the ending `s`, and the four `qo` of line f66r.51 cannot be taken from it.

**What experiment 27 added to it** (11 Oct 2026; seven agents looked on the wheel for one regularity of the text each, the whole account is on the [working page](remotefox_analyza_spojeni_dokumentu.md#experiment-27-seven-regularities-of-the-text-sought-on-the-wheel-and-four-procedures-for-how-to-use-the-aid), hypotheses 1 and 2):

![The wheel f57v on the scan with the transcription. In green words before which no written mark stands and which start with d, y, s, t or p; in grey words without a mark that start otherwise; in orange words that stand right after a written mark](images/teorie/f57v_slova_bez_znacky.jpg)

- **The second half of the table: what if nothing stands.** A word of the wheel before which no written mark stands is written as the first word of a line: 22 of 37 start with `d`, `y`, `s`, `t` or `p` (in the book 56 % of first words of lines start so and 17 % of words inside lines). Of the words right after a written mark 5 of 18 start so (4 of 18 until 21 Dec 2026, when `kedar` became `tedar`). After the start line and after a sign with which the book does not write (`v`, `x`, 172, `vo`) it is 6 words of 6.
- **Why `qo` is missing on the wheel.** The wheel writes the seam the way the book writes it in circles and labels, and there `q` is not written in any hand: after `-y` before a gallows the circles have `o` in 75 % and `qo` in 7 %, paragraphs `qo` in 50 %. With the seam table from the circular texts 9 groups of 9 that can be judged fit, `o d` `okeeod` too.
- **The first mark of the group** changes nothing in any of the seven roles that the agent tried (second-to-last sign of the word before the group, its start, any of its signs, the end of the word two back, the end of the word after the group, a sign in it, the first sign of the word after it). Only the last mark decides.
- **What does not fit:** a word after a word, without a mark between them, fits the table no better than words dealt anew (15 of 30 against 14.6). Two forms without a mark the book does not write at the start of a line (`dkals`, `dkedar`; of words in `dk` it has 17 and none is first in a line). With the division of items according to the transcription dealt words give the same result in 8.6 % of cases, and when `v`, `x`, 172 and `vo` are counted as marks, it is 18 of 33 against 8 of 22 (dealing 19.7 %).
- **Recomputation by another agent:** the numbers fit and hold even under stricter dealing (the order of words stays, only the groups of marks are dealt anew: 95 of 20,000). Hand 1 does the same in ordinary text: a word after a separately written sign starts with a sign of a line in 15 % of cases, a word after a word in 25 %.
- **A mark as the end of what stands holds outside the wheel too.** A separate sign that stands as a word in the circles of the book behaves the same: the word after it has the most frequent start according to its last sign in 58 cases of 73 (after `s` 18 of 18, after `r` 9 of 9). In the paragraphs of hand 1 in 300 cases of 354. With the table from the circles 9 groups of 23 can be judged on the wheel and all nine fit.

Limits: eighteen groups; it is a view of which reading fits, not a test against chance; the wheel by our reading; `f` is taken as `p`, `sh` as `ch`, `t` as `k`. In detail: [write-up](remotefox_analyza_kola_pokusy.md#is-a-group-of-marks-with-a-word-an-example-of-the-seam-rule-and-how-is-the-group-read), I90.

**Files:** `scripts/archive/analysis/f57v_mark_readings.py`, `data/results/2026-10-10_f57v_mark_readings/f57v_mark_readings_run.txt`, the picture `scripts/figures/seam_table_figure.py`, `data/seam_table_figure_run.txt`

#### Neighbouring items of the wheel as a seam

An older view of the same (8 Oct 2026), without groups of marks: every item of the wheel and the item right after it taken as "end" and "start of the next". Until 10 Oct it stood on the [working page](remotefox_analyza_spojeni_dokumentu.md#is-the-wheel-a-seam-table).

> !! **RemoteFox, 8 Oct evening**, after I showed him the seam on three words in succession: "Good, and now look at that circle and see the rules there. What you describe is that somewhere there is some not entirely deterministic table, and I say that the wheel is that table."

The seam is the only link between neighbouring words in a line: the last sign of a word influences with which sign the next one starts. Here I take the wheel as a table that says it: an item of the wheel and the item beside it are "end" and "start of the next". The output is `data/results/2026-10-08_f57v_seam_on_wheel/f57v_seam_on_wheel_run.txt`, made by `scripts/archive/analysis/f57v_seam_on_wheel.py`.

**Three of the four strongest seams of the text stand on the wheel as neighbours.** In the text of form B (20,606 pairs of words side by side) the strongest are `s` → `a` (6.1 times more often than by chance), `o` → `l` (5.0 times), `r` → `a` (3.4 times) and `l` → `k` (3.0 times). On the wheel clockwise stand `vs` `ar`, `o` `l` (six times, also as `o` `lkeeol`), `l` `k` and `dal` `karody`. `r` → `a` is not on the wheel: the pair that the transcription reads in the fourth ring `r` `a` is a sign with a question mark and `y` ([Geometry of the wheel](remotefox_analyza_spojeni_dokumentu.md#geometry-of-the-wheel)). Until the correction of the reading on the evening of 8 Oct I counted it and wrote "four" here.

![The wheel f57v with marked neighbouring items that are a strong seam of the text](images/teorie/f57v_svy_na_kole.jpg)

The base is the scan of the wheel with our reading at every item. A coloured band is two items side by side, the arrow inside the ring shows the reading direction, on the right is for that colour the seam with an example of two words from the text. The three words on which I showed the seam (`dol kchody qokeody`, line 57 of folio f66r): the first seam, `l` → `k`, is on the wheel twice; the second, `y` → `q`, is not on the wheel.

**It is read along the circumference clockwise, not otherwise.** Of 97 pairs of neighbouring items clockwise 13 are strong seams (at least twice as frequent as by chance) and 11 go against (at most half). Counterclockwise it is 6 strong and 25 against, along a ray outwards 4 and 23, along a ray inwards 3 and 20. It comes out the same in all six forms of the text and also against the text of hand 1, which wrote the wheel (8 strong and 11 against clockwise, 2 and 20 against counterclockwise). If the wheel were a table, one would run a finger along it clockwise.

**The wheel read as a table, clockwise, all rings:**

| end | on the wheel the next item starts with | in the text the next word starts with (share, %) | share of seams of the text with that end whose pair stands on the wheel |
|---|---|---|---|
| `y` | `d` 6×, `e` 4×, `s` 2×, `o` 2×, `x` 2×, `p` 1×, `a` 1×, `v` 1×, `sh` 1×, `ch` 1×, `l` 1×, `t` 1× | `q` 32, `o` 20, `ch` 11, `l` 8, `d` 7, `sh` 5 | 59.1 % |
| `n` | `d` 2×, `o` 2×, `v` 1×, `k` 1×, `a` 1× | `o` 34, `ch` 27, `sh` 14, `q` 7, `a` 6, `y` 5 | 43.6 % |
| `r` | `o` 7×, `v` 4×, `d` 2×, `y` 2×, `s` 1×, `sh` 1×, `m` 1×, `t` 1× | `o` 30, `a` 24, `ch` 17, `sh` 13, `q` 5, `y` 4 | 48.9 % |
| `l` | `d` 8×, `o` 3×, `s` 2×, `k` 2×, `sh` 2×, `r` 2×, `m` 1×, `y` 1×, `v` 1× | `o` 21, `ch` 20, `sh` 14, `k` 10, `q` 9, `d` 7 | 56.7 % |
| `o` | `l` 6×, `d` 2×, `r` 2×, `v` 2×, `f` 1×, `k` 1×, `t` 1× | `l` 31, `r` 10, `d` 9, `q` 8, `o` 8, `k` 8 | 61.0 % |
| `s` | `o` 5×, `y` 3×, `l` 2×, `v` 1×, `a` 1×, `s` 1×, `d` 1× | `a` 43, `o` 24, `ch` 11, `sh` 8, `q` 4, `y` 3 | 75.4 % |
| `d` | `r` 4×, `o` 2×, `s` 1×, `l` 1×, `y` 1× | `q` 25, `o` 21, `ch` 11, `a` 10, `l` 9, `y` 9 | 41.8 % |

- After `o` and `s` the wheel says the same as the text: after `o` comes `l`, `d` or `r`, after `s` `o` and `a` (the pair on the wheel is had by 61 % and 75 % of seams with those ends). After `r` the wheel has mainly `o`; `a`, which in the text comes after `r` in a quarter of cases, is not on the wheel after `r`.
- The table is not deterministic in the same way as the seam: `l` stands on the fourth ring five times and every time has something different after it. What comes would then be determined by the place where the finger happens to be.

**What is missing on the wheel.** The most frequent seam of all, `y` → `q` (2,999 pairs), is not on the wheel, `n` → `ch` neither, and after the correction of the reading `r` → `a` (738 pairs) neither. The wheel has a single `q` (`qokar`, after `daram`) and a single word in `ch` (`chedaiin`), whereas in the text 18.6 % of words start with `q` and 16.1 % with `ch`. Of all seams of the text 54.0 % have a pair on the wheel. The wheel can thus be at most that part of the table that does not give `q-` and `ch-`.

**What against it.**

- A text written into a circle by a scribe who writes with a seam will show the seam clockwise by itself, without any table. Marks that are not words would decide, and precisely with them (`o` `l`, `o` `r`, `r` `a`, `l` `k`, `d` `y`) they are at the same time pairs common inside words (I74).
- The procedure "find the sign on the ring and go one step further" was measured on the text at night and with hands 2, 3 and 5 it is not visible (I75, I80); with hand 1 there is little text.
- I did not compare it against an equally large wheel with items dealt anew; it is a view, not a test.

**After decryption.** When the last sign of the previous word is taken as the key and every word is marked with the state in which it was written, the words do not depend on each other any more than before: [experiment 23](remotefox_analyza_spojeni_dokumentu.md#experiment-23-decryption-by-the-last-sign-of-the-previous-word-without-knowing-the-wheel).

**Files:** `scripts/archive/analysis/f57v_seam_on_wheel.py`, `data/results/2026-10-08_f57v_seam_on_wheel/f57v_seam_on_wheel_run.txt`, the picture `scripts/archive/f57v_seam_figure.py`, `data/results/2026-10-08_f57v_seam_figure/f57v_seam_figure_run.txt`

### Reading direction

A check of [hypothesis 3](#hypotheses-to-verify) that the text of rings 1 and 3 is read from right to left. Measured by an agent.

- **Letters in words backwards do not work.** Of 48 words of both rings 31 have a valid form forwards, one backwards. A test on words from other circular texts of the book, read forwards and backwards, recognizes the direction every time.
- **Items counterclockwise neither.** The last sign of a word and the first sign of the next belong together clockwise about as is usual in the text, counterclockwise less. Another text read backwards gives such a difference at most in 1.6 % of cases.
- **That the order clockwise really exists is itself weak:** for words that stand right beside each other the wheel does not differ from the same words dealt randomly. The difference is made by pairs of words across a group of marks.

About marks it says nothing; those are [above](#two-examples-of-the-rule). Numbers and limits: [write-up](remotefox_analyza_kola_pokusy.md#are-rings-1-and-3-read-right-to-left), I69.

## Five signs that are only here in the whole manuscript

Five places of the row of seventeen are not letters of ordinary text. For four of them (the tenth, thirteenth, fourteenth and seventeenth) the transcription has no letter and gives them under a number; in the pictures above they are in violet. The fifth is the sign `v` in the fifth place of the row: the transcription has a letter for it, but the book does not write with it ([box at the row](#second-ring-the-row-of-seventeen)).

| sign | number in the transcription | how many times in the whole manuscript | where |
|---|---|---|---|
| ![sign 169](images/teorie/znak_169.jpg) | 169 | 5 | f57v 4×, f66r 1× |
| ![sign 170](images/teorie/znak_170.jpg) | 170 | 5 | f57v 5× |
| ![sign 171](images/teorie/znak_171.jpg) | 171 | 5 | f57v 5× |
| ![sign 172](images/teorie/znak_172.jpg) | 172 | 6 | f57v 5×, f66r 1× |
| ![sign v](images/teorie/znak_v.jpg) | letter `v` | 15 | f57v 14×, f3r 1× |

f57v is this folio with the wheel, f66r is a column of individual marks on the other folio of the same sheet. Sign 169 always stands in the row tight with the sign `v` (in the transcription `169v`). **In the ordinary text of the book the four numbered signs do not stand even once:** they are only in the row on the wheel (each four times, in every quadrant in the same place), once more in the inner rings of the wheel (170 and 171 in the fourth, 172 in the third), and two of them once more in the column on f66r. **The sign `v` stands in the ordinary text once,** in the word `vor` on f3r, and on the scan it is not certain that it is the same sign; on the wheel it stands fourteen times, in the row also as a mark before words in all three other rings. In the column on f66r it is not.

From 8 Oct we read `169v` as two signs and one more 169 in the third ring (the transcription has `vo` there); the counts in the table are according to the transcription. The picture and the reasons are at [folio f66r](#numbered-signs-on-the-folio-and-on-the-wheel).

> ?? **RemoteFox, hypothesis:** Maybe they are not signs of the alphabet, but separators, or special marks with instructions what to do with the wheel. They are not written into the text because they are not part of it; they are part of the aid.

What can be said of it from the positions, without interpretation: in the row they do not stand regularly (places 5, 10, 13, 14 and 17), so they do not divide it into equally long sections. The seventeenth place, sign 172, is the last sign of the row before the next repetition starts; as a divider of quadrants precisely it would behave. The fourth ring is in the first half of the circle almost entirely individual signs, in the third and fourth quadrant it passes into words (`as`, `teodar`, `otodal`, `sheky`, `oteeody`).

### Sign 171 in all five places

![Sign 171 in the row in four quadrants and in the fourth ring, cut out of the scan and turned vertical](images/teorie/f57v_znak_171_kopie.jpg)

Five places where 171 stands on the wheel: four copies of the row (quadrants 1 to 4, 24°, 114°, 201°, 285°) and one in the fourth ring (80°). Each is cut out of the scan and turned vertical. All have a long stem with a hook to the left, like the gallows `f` and `p`, and loops on it.

- **In the fourth ring 171 has one more loop** (RemoteFox, 4 Nov 2026: "171 on row 2 looks different from row 4, huh. on row 2 it has three loops, on 4 four"). In the row there is an eyelet at the top, under it a bowl and a tail to the right ending in a small eyelet; in the fourth ring there is in addition an eyelet at the top right and the lower stroke curls into a large loop. Both the transcription and our reading of the wheel give both as the same sign `@171;`, so everything that looks for "the same sign on the row and on the fourth ring" is at this place built on merging two forms.
- **The lower bowl in the row is filled with ink in quadrants 1 and 2 and open in quadrants 3 and 4** (I noticed it on 4 Nov 2026); in the fourth ring it is open. The wheel is thereby divided the same as the ninth place of the row, which is `f` in quadrants 1 and 2 and `p` in 3 and 4. The copies of the row thus differ not in one place, but in two, and both divide the wheel into the same halves. Read by eye from the scan, nothing measured: of six ways to divide four copies into two filled and two open, one agrees with `f` and `p`, and the filling can be a chance of the pen. A larger scan would decide.

The picture script `scripts/figures/f57v_sign171_figure.py` (angles from `box.sources.wheel`).

### Sign 172 as an arrow

> ?? **RemoteFox, hypothesis (4 Nov 2026):** "172 is not a fork. my theory is that it is an arrow. what leads me to it? quadrant 2. when you look where the beak points as it is drawn, it is at oty on 1. but somebody realized he had made a mistake and corrected that beak with a further stroke so that it pointed to dkals, that is the word basically above it." And on the turning: "even when you rotate it you want it to point roughly at the word above that, not at the word to the right of it."

Measured from the ink of the scan (the top of the sign, the tip of the long arm, a line extended into ring 1):

- **In quadrants 2, 3 and 4 the long arm is inclined clockwise by 10 to 15°** (9.7°, 14.7°, 14.1°), that is two to three places of the row forward, to `d` of the next copy of the row. In quadrant 2 the inclination comes out as elsewhere; the correction the stroke does not distinguish. The arm is dark and strong in quadrants 2 and 3, weak in 1 and 4; quadrant 1 is too pale for measurement.
- Where the line lands in ring 1 (`dkals`, `qokar`, `saly`), nothing follows from it: ring 1 covers 71.5 % of the circle and the line always hits some item.

Without a null and without a plant, an observation. Output and limits: `data/results/2026-11-04_sign172_arm/README.md`, script `scripts/analysis/kolo/sign172_arm.py`.

## Words of the wheel: which are only here and which elsewhere too

On the wheel there are in our reading 60 different words: items of rings 1, 3 and 4 that are not marks, words of the inscriptions of the centre and `dairal`. Of them 23 stand in the whole book only here, 11 elsewhere at most five times and 26 are common.

[toggle] Details: tables of words, where dairal stands and on which pages the rare words of the wheel meet

### Words that are only here

| where on the wheel | words |
|---|---|
| ring 1 | `soeos`, `soefchees`, `defo`, `rkedam`, `ofol`, `ddal`, `dkals`, `pchchy`, `shkeal`, `dydas`, `sher` |
| ring 3 | `okeeod`, `dkedar`, `aros`, `deeodal`, `daro` |
| centre | `otodaram`, `oparairdly`, `otardaly`, `aralarar`, `okeely`, `ocfhor`, `arkaldy` |

In the fourth ring there is no such word.

### Words that stand elsewhere at most five times

| word | where on the wheel | how many times elsewhere | where |
|---|---|---|---|
| `saly` | ring 1 | 4 | f66r.6, f73v.22, f80v.7, f116r.3 |
| `sos` | ring 1 | 4 | f20v.2, f25v.1, f30v.7, f70v2.1 |
| `dshdy` | ring 1 | 3 | f39r.11, f76r.53, f79r.11 |
| `karody` | ring 1 | 1 | f105v.29 |
| `ofchey` | ring 3 | 3 | f8r.9, f44r.8, f107r.38 |
| `lkeeol` | ring 3 | 2 | f107r.35, f111r.8 |
| `tedar` | ring 3 | 1 | f75v.57 |
| `teodar` | ring 4 | 2 | f87r.12, f96v.6 |
| `otodal` | ring 4 | 2 | f70v1.12, f107r.13 |
| `olkeedal` | centre | 1 | f77v.3 |
| `dairal` | outside the circle | 4 | f66r.68, f67v1.27, [f86v6](data/scans/c_85r_part_86v_part_part_of_85_86_foldout.jpg).36, f115v.39 |

### Common words

| word | where on the wheel | how many times elsewhere | of which in ordinary text | first in a line | last in a line |
|---|---|---|---|---|---|
| `daiin` | ring 3 | 846 | 816 | 158 (19 %) | 128 (16 %) |
| `aiin` | ring 3, ring 4 | 501 | 459 | 0 (0 %) | 38 (8 %) |
| `ar` | ring 4 | 401 | 331 | 2 (1 %) | 25 (8 %) |
| `dar` | ring 4 | 322 | 286 | 37 (13 %) | 43 (15 %) |
| `dal` | ring 1, ring 3 | 240 | 214 | 5 (2 %) | 47 (22 %) |
| `okeey` | ring 1 | 183 | 159 | 12 (8 %) | 4 (3 %) |
| `qokar` | ring 1 | 158 | 157 | 7 (4 %) | 3 (2 %) |
| `okal` | ring 1 | 154 | 134 | 3 (2 %) | 13 (10 %) |
| `otal` | ring 3 | 136 | 125 | 1 (1 %) | 11 (9 %) |
| `saiin` | ring 1 | 127 | 122 | 56 (46 %) | 9 (7 %) |
| `oty` | ring 1 | 117 | 103 | 3 (3 %) | 25 (24 %) |
| `sar` | ring 1 | 80 | 69 | 30 (43 %) | 12 (17 %) |
| `okey` | ring 1 | 64 | 55 | 2 (4 %) | 4 (7 %) |
| `otey` | ring 1, ring 3 | 58 | 43 | 0 (0 %) | 1 (2 %) |
| `chedaiin` | ring 3 | 38 | 33 | 1 (3 %) | 2 (6 %) |
| `sheky` | ring 4 | 33 | 31 | 0 (0 %) | 1 (3 %) |
| `daiir` | ring 1 | 24 | 17 | 7 (41 %) | 1 (6 %) |
| `yty` | ring 1 | 22 | 20 | 2 (10 %) | 3 (15 %) |
| `chety` | ring 3 | 22 | 20 | 0 (0 %) | 0 (0 %) |
| `tchor` | ring 3 | 21 | 21 | 12 (57 %) | 0 (0 %) |
| `okees` | ring 1 | 18 | 9 | 1 (11 %) | 0 (0 %) |
| `opaiin` | ring 1 | 15 | 9 | 0 (0 %) | 1 (11 %) |
| `shes` | ring 3 | 13 | 5 | 0 (0 %) | 1 (20 %) |
| `oteeody` | ring 4 | 12 | 7 | 0 (0 %) | 0 (0 %) |
| `daram` | ring 1 | 8 | 7 | 0 (0 %) | 5 (71 %) |
| `okear` | centre | 8 | 6 | 0 (0 %) | 2 (33 %) |

From 2 Nov 2026 `dar` on the fourth ring does not stand by itself (we read `d` `as`); the table row is from the reading until then and `as` has not been recomputed in it. In the picture of words by occurrence in the book `as` is in blue, it stands elsewhere more than five times.

In ordinary text 12 % of words are first in a line and as many last. Against that `tchor`, `saiin`, `sar` and `daiir` stand first in a line in 41 to 57 % of cases and `daram` last in 71 %: they are forms of words from the edge of a line. `aiin`, `ar` and `otey`, on the contrary, almost never start a line.

### Where `dairal` stands

A check of [hypothesis 2](#hypotheses-to-verify) that `dairal` outside the circle means the start.

| where | kind of text | position in the line | does the line open a paragraph? |
|---|---|---|---|
| f57v | word outside the wheel | alone | – |
| f66r.68 | ordinary text | 10th word of 12 | no |
| f67v1.27 | text along a ray | 3rd word of 3 | no |
| [f86v6](data/scans/c_85r_part_86v_part_part_of_85_86_foldout.jpg).36 | ordinary text | 1st word of 10 | no |
| f115v.39 | ordinary text | 1st word of 9 | no |

- **It never opens a paragraph or a page.**
- **It opens a line two times of three.** That by itself proves nothing, and it has a more ordinary explanation:

| word | in ordinary text | first in a line |
|---|---|---|
| `air` | 64 | 0 (0 %) |
| `dair` | 93 | 26 (28 %) |
| `sair` | 26 | 12 (46 %) |
| `airal` | 2 | 0 (0 %) |
| `dairal` | 3 | 2 (67 %) |

- **`air` never starts a line, `dair` and `sair` often.** `dairal` at the start of a line is thus probably `airal` with a sign `d` that is added at the start of a line ([extra sign](../docs/archiv/EXPERIMENTY_do_2026-10-29.md#ma-prvni-slovo-radku-znak-navic)).
- **The word by the wheel is written in the form that a word has at the start of a line.** Labels by drawings otherwise start almost always with `o`. Whether it means "here it starts" cannot be told from five occurrences.
- On f66r, the folio opposite the wheel, right before it stands almost the same word written with a space: `cheody dair aly dairal dolarshy dor`.

### On which pages the rare words of the wheel meet

A rare word of the wheel here is one that stands elsewhere at most twenty times; there are 17 of them. The table has the pages where there are more of them than the length of the page corresponds to, and under them the pages where `dairal` stands.

| page | section | rare words of the wheel on it | how many times | expected | this much or more by chance |
|---|---|---|---|---|---|
| f68v1 | astronomy | `shes` 5× | 5 | 0.3 | 0.0 % |
| [f85r2](data/scans/c_85r_part_86v_part_part_of_85_86_foldout.jpg) | cosmology | `opaiin` 2×, `okees` 2× | 4 | 0.4 | 0.1 % |
| f70v1 | zodiac | `oteeody`, `shes`, `otodal` | 3 | 0.2 | 0.2 % |
| f73r | zodiac | `opaiin` 2×, `okees` | 3 | 0.3 | 0.2 % |
| f70v2 | zodiac | `oteeody`, `sos`, `okees` | 3 | 0.3 | 0.5 % |
| f68r1 | astronomy | `daram`, `okear` | 2 | 0.2 | 1.3 % |
| f66r | text | `saly`, `shes`, `dairal`, `okees` | 4 | 0.9 | 1.5 % |
| f67v1 | astronomy | `dairal` | 1 | 0.2 | 17.6 % |
| f115v | recipes | `dairal` | 1 | 1.1 | 66.3 % |
| [f86v6](data/scans/c_85r_part_86v_part_part_of_85_86_foldout.jpg) | text | `dairal` | 1 | 1.3 | 72.7 % |

- **The rare words of the wheel meet on pages with circles:** astronomy, zodiac, cosmology. Probably it says only that the circular texts of the book share a vocabulary and the wheel is one of them. About a link of the wheel precisely to these six pages it says nothing until it is remeasured against another circular text.
- **They do not go with the pages where `dairal` stands.** Only f66r, the folio opposite the wheel, has beside `dairal` also `saly`, `okees` and `shes`.
- **f85r2 is the page of the book nearest to the wheel in layout:** a circle, four figures around the centre, four rays, text in four sectors.

![Folio f85r2: a circle with four figures around the centre and four rays](images/teorie/f85r2_kruh.jpg)

A repetition of the same word on a page is counted every time, so f68v1 stands on a single word. The probabilities are rough and there are over two hundred pages; seven pages under two percent are more than would come out by chance counted from the whole book. Six of them are circles; the seventh is f66r, the folio opposite the wheel, and under two percent it was put only by `saly` (without it three words and 6.5 %).

**That chance, however, is a wrong null, and the right one is not measured.** In the book paragraphs predominate; text written into a circle and labels have a different vocabulary than paragraphs and the wheel is also a circular text. The same cluster would perhaps be given by any other circular text of the book, if it were taken instead of the wheel.

## Centre: four figures and eight inscriptions

> ?? **RemoteFox, hypothesis:** The centre describes when to use which rule. It is divided into quadrants, just as the alphabet goes four times around. The figures point at each other and literally say something about those quadrants: "when you are here, use this part", or "in the next step this one", something like that. Some have two hands, others only one. Maybe the hands determine which circle to use (two hands, the second circle?). I don't know.

### Hands of the figures and the quadrant boundaries

![The centre of the wheel on f57v: a rosette, four figures and eight inscriptions](images/teorie/f57v_stred_sken.jpg)

> !! **RemoteFox, reading of the hands (12 Oct 2026 afternoon):** The figure in quadrant 1 points to quadrants 2 and 4. The figure in quadrant 2 points to the centre, so probably to quadrant 4; in the hand it holds something round, maybe an apple, maybe an encryption circle. The figure in quadrant 3 points quite definitely to quadrant 4, maybe also to 2 or to the centre. The figure in quadrant 4 points unambiguously only to quadrant 3. The picture has no unambiguous interpretation, this is a reading by eye.
>
> As a graph: 1 → 2, 4; 2 → 4; 3 → 4 (maybe 2); 4 → 3. Nobody points to quadrant 1 and all paths converge into 4, from where it leads only back to 3. Quadrant 1 is thus only the start and the pair 3 ↔ 4 the end. That is the shape that the text has by line ([quadrant by line](remotefox_analyza_kola_pokusy.md#does-a-quadrant-of-the-wheel-go-forward-along-the-line), I95): words with `e` (the quadrant after the start line) at the start of the line, words with `a` at the end, and with a new line again from the start.

### Four quadrants and the line at the start

![The wheel on f57v divided into four quadrants of the row of seventeen](images/teorie/f57v_kolo_ctvrtiny.jpg)

A quadrant is one repetition of the row of seventeen in the second ring. The boundary is the middle of the gap between the last sign of one repetition and the first sign of the next, extended from the centre outwards (in black). The first boundary is led across the rings differently: along the line that is really drawn there (in pink, described below); the computed ray by it goes only from the centre to the fourth ring.

#### The line at the start is really drawn

[toggle] Picture: the start of the rings straightened from the scan and enlarged

The start of the rings straightened from the scan and enlarged; the red arrows point at strokes led across the band:

![The start of the rings of f57v straightened and enlarged, arrows at strokes drawn across the bands](images/teorie/f57v_zacatek_cary.jpg)

### Transition graph of the centre

> !! **RemoteFox, hypothesis:** The centre is a transition graph. The four figures are four states, one for each quadrant of the row, and the eight inscriptions are the transitions between them. When the boundaries of the quadrants are extended into the centre ([picture above](#four-quadrants-and-the-line-at-the-start)), it is visible: an inscription written along an arc lies on the boundary of two quadrants and leads from one to the other, an inscription written along a ray lies inside a quadrant and leads across the centre to the opposite one.

| from quadrant | to 1 | to 2 | to 3 | to 4 |
|---|---|---|---|---|
| **1** | – | `otodaram` | `arkaldy` | `otardaly` |
| **2** | `otodaram` | – | `oparairdly` | `aralarar` |
| **3** | `okeely` | `oparairdly` | – | `olkeedal` |
| **4** | `otardaly` | `ocfhor okear` | `olkeedal` | – |

![Transition graph of the centre of f57v: four quadrants as nodes, eight inscriptions as transitions](images/teorie/f57v_prechodovy_graf.svg)

Quadrant 1 is at the top and is numbered clockwise, as on the wheel. From every quadrant lead three paths, one to each other quadrant:

- **Along an arc to the neighbour, in both directions with the same word.** `otodaram` joins 1 and 2, `oparairdly` 2 and 3, `olkeedal` 3 and 4, `otardaly` 4 and 1.
- **Along a ray to the opposite, in each direction with its own word.** `arkaldy` from 1 to 3, `aralarar` from 2 to 4, `okeely` from 3 to 1, `ocfhor okear` from 4 to 2.

What follows from the graph and what does not:

- **The graph is complete:** from every state one can go in one step to every other. No sequence of states is thus forbidden and there is no forbidden pair in the text that could be looked for. A prediction will arise from it once it is clear what in the written word plays the role of a label of a transition.
- **Those eight words are not it by themselves:** each stands in the whole manuscript once, here.
- **The hands of the figures say something different from the inscriptions.** According to the hands ([above](#hands-of-the-figures-and-the-quadrant-boundaries)) nothing leads into the first quadrant: the top figure reaches to both its boundaries, the right and left only to the bottom one, the bottom to both. According to the inscriptions three paths lead into the first quadrant. Both need not hold at once; the graph in the table stands on the inscriptions.
- **It is a reading, not a measurement.** That an inscription means a transition does not follow from the folio; what follows from it is only where the inscriptions lie.

### Hands and gazes of the figures

> !! **RemoteFox, reading by eye (12 Oct 2026 afternoon), uncertain:** the picture has no unambiguous interpretation, the perspective is odd. The hands probably do not point at quadrants, but at what the figure in quadrant 2 holds in its hand: something round, maybe an apple, maybe an encryption circle.

Where the hands point:

| figure in quadrant | points |
|---|---|
| 1 | to 2 and to 4 |
| 2 | to the centre, so probably to 4; in the hand it holds something round |
| 3 | quite definitely to 4; maybe to 2, maybe to the centre (= to 1) |
| 4 | unambiguously only to 3 |

Where the figures look:

| figure in quadrant | looks |
|---|---|
| 1 | not visible; to 2 or to 3 |
| 2 | definitely at 3 |
| 3 | definitely at 4 |
| 4 | at 3 |

The gazes give the chain 1 → 2 → 3 → 4 → 3: forward by quadrants and at the end between 3 and 4. The hands to the centre fit with the rays of the inscriptions (2 → 4 `aralarar`, 3 → 1 `okeely`). Both go into the space of theories of the step as another set of jumps beside the graph from the inscriptions ([experiment write-ups](remotefox_analyza_kola_pokusy.md)).

## Quadrants straightened into lines

Every quadrant cut out of the scan and straightened: the angle runs to the right, the outer ring is at the top, the inner at the bottom. What stands on one ray on the wheel stands here one above the other. Above every item is its reading (marks in red, words in blue, numbered signs in violet), at the top a scale of angles, the vertical black lines are the boundaries of the quadrant. The crop starts 7° before the boundary and ends 3° after the next, so neighbouring pictures overlap at the edges.

**First quadrant**

![The first quadrant of the wheel f57v straightened into lines](images/teorie/f57v_ctvrtina_1.jpg)

**Second quadrant**

![The second quadrant of the wheel f57v straightened into lines](images/teorie/f57v_ctvrtina_2.jpg)

**Third quadrant**

![The third quadrant of the wheel f57v straightened into lines](images/teorie/f57v_ctvrtina_3.jpg)

**Fourth quadrant**

![The fourth quadrant of the wheel f57v straightened into lines](images/teorie/f57v_ctvrtina_4.jpg)

The scale of the angle is one for all rings, the natural one for the second ring. The writing of the first ring therefore comes out about a fifth narrower than on the scan, of the third a quarter wider and of the fourth six tenths wider; the height of the signs does not change. In the second quadrant the edge of the folio is visible at the top: the wheel reaches almost to the spine and a piece of the band outside the first ring is no longer on the scan (white).

## Graphic relations in the wheel

[toggle] Pictures: the same words, lines from the centre, spokes

What is visible on the wheel when the places that belong together are joined by a line. Only a drawing and positions, without interpretation.

### The same words

![The wheel on f57v, scan with Latin letters; words that stand twice in the rings are tinted and joined by a line](images/teorie/f57v_kolo_stejna_slova.jpg)

The same scan with Latin letters as above. Every word that stands more than once in the rings is tinted on the scan and its occurrences are joined by a line, each word in its own colour.

| word | colour | first place | second place | how many degrees apart |
|---|---|---|---|---|
| `ar` | pink | ring 1, 1st quadrant, 340° | ring 4, 2nd quadrant, 90° | 110° |
| `otey` | green | ring 1, 2nd quadrant, 117° | ring 3, 1st quadrant, 321° | 156° |
| `dal` | orange | ring 1, 3rd quadrant, 179° | ring 3, 4th quadrant, 227° | 48° |
| `okal` | turquoise | ring 1, 4th quadrant, 236° | ring 1, 4th quadrant, 244° | 8° |
| `daiin` | yellow | ring 3, 1st quadrant, 310° | ring 3, 4th quadrant, 248° | 62° |
| `aiin` | black | ring 3, 4th quadrant, 260° | ring 4, 1st quadrant, 343° | 82° |

The angles are the centres of the ink of an item (0° at the top, clockwise), the quadrants are quadrants of the row of seventeen.

What is visible in the picture:

- **Six words repeat and each exactly twice.** The words of the centre and `dairal` outside the circle do not stand in the rings.
- **Four pairs join two different rings** (`ar` the first with the fourth, `otey` and `dal` the first with the third, `aiin` the third with the fourth), **two lie in one ring:** `okal okal` right one after the other in the first and `daiin` twice in the third.
- **No pair lies on one ray.** Between different rings the nearest are both occurrences of `dal`, 48° apart. The pairs of marks `o d` and `s y` behave the opposite way: they stand in the first and third ring on the same ray (351° and 356°, 96° and 91°; [groups of marks](#rings-1-and-3-rewrite-rules)).
- **In the third ring all five occurrences of repeated words lie near its start,** within 103° of the circle: the end of the ring is `dal` `172` `daiin` `aiin` and the start `daiin` `otey`. In the first ring they are spread over the whole circle. I noticed it only in the picture, against chance it is not measured.

What the picture does not join:

- **Individual marks and the row of seventeen.** A word here means an item of two or more signs.
- **A word hidden in a longer word.** `aiin` stands also in `daiin`, `saiin`, `opaiin` and `chedaiin`, `dal` in `ddal`, `deeodal`, `otodal` and in the inscription `olkeedal` in the centre; joined are only items that agree entirely.
- **A mark and a word are distinguished only by the reading.** `ar` in the first ring I read as a mark ([why](#rings-1-and-3-rewrite-rules)), in the fourth it stands among individual signs as a word; the spelling is the same, therefore it is joined.

### Words inside longer words

![The wheel on f57v; words that stand separately and at the same time inside a longer word, tinted and joined by a line](images/teorie/f57v_kolo_slova_v_slovech.jpg)

A short word is here an item of two or more signs that stands on the wheel also alone; a longer word is another item of rings 1, 3 and 4, an inscription of the centre or `dairal`, that contains it as a continuous run of signs. In a longer word only the part where the short word lies is tinted and the line leads to the nearest place where the short word stands alone. One short word has one colour: `as` pink, `aiin` green, `dal` orange, `daiin` turquoise, `daram` yellow.

`ar` lies inside sixteen words and `dar` inside six; each has its own picture, otherwise the lines would merge.

From 2 Nov 2026 `dar` does not stand by itself, so its picture below is drawn with the `d` and `as` of the fourth ring joined to `dar`, the rest of it is on today's reading. The table and the points under it are also from that time; on the new reading the row `dar` drops out of the table, `ar` has 2 / 15 (without `dar` on the fourth ring) and `as` is added (ring 4, 169°) inside `dydas` (ring 1, 277°), 1 / 1. There are then six short words, 28 pairs, of which 15 on `ar`. The first two pictures are on the new reading.

![The wheel on f57v; where everywhere ar stands inside a longer word](images/teorie/f57v_kolo_slova_v_slovech_ar.jpg)

![The wheel on f57v; where everywhere dar stands inside a longer word](images/teorie/f57v_kolo_slova_v_slovech_dar.jpg)

| short word | where it stands alone (ring, angle) | in which longer words (word, ring or centre, angle) | count: alone / in longer words |
|---|---|---|---|
| `ar` | ring 1, 340°; ring 4, 90° | `sar` (ring 1, 73°); `karody` (ring 1, 186°); `daram` (ring 1, 215°); `qokar` (ring 1, 230°); `dkedar` (ring 3, 61°); `aros` (ring 3, 80°); `tedar` (ring 3, 218°); `daro` (ring 3, 285°); `dar` (ring 4, 168°); `teodar` (ring 4, 194°); `otodaram` (centre, 60°); `oparairdly` (centre, 135°); `otardaly` (centre, 271°); `aralarar` (centre, 57°, 3×); `okear` (centre, 227°); `arkaldy` (centre, 331°) | 2 / 16 |
| `aiin` | ring 3, 260°; ring 4, 343° | `opaiin` (ring 1, 172°); `saiin` (ring 1, 303°); `daiin` (ring 3, 311°); `chedaiin` (ring 3, 116°); `daiin` (ring 3, 249°) | 2 / 5 |
| `dal` | ring 1, 179°; ring 3, 227° | `ddal` (ring 1, 83°); `deeodal` (ring 3, 166°); `otodal` (ring 4, 219°); `olkeedal` (centre, 220°); `otardaly` (centre, 288°) | 2 / 5 |
| `dar` | ring 4, 166° | `daram` (ring 1, 214°); `dkedar` (ring 3, 60°); `tedar` (ring 3, 216°); `daro` (ring 3, 284°); `teodar` (ring 4, 192°); `otodaram` (centre, 59°) | 1 / 6 |
| `daiin` | ring 3, 310°; ring 3, 248° | `chedaiin` (ring 3, 114°) | 2 / 1 |
| `daram` | ring 1, 216° | `otodaram` (centre, 62°) | 1 / 1 |

- **There are six short words and 34 pairs "short word, longer word",** of which 16 fall on `ar`. `dairal` is in none, neither as a short nor as a longer word.
- **The words fit into each other in chains:** `ar` lies in `dar`, `dar` in `tedar`, in `dkedar` and in `daram`, and `daram` in `otodaram`. Likewise `aiin` in `daiin` and `daiin` in `chedaiin`.
- **Six of the eight inscriptions of the centre contain `ar`** (`otodaram`, `oparairdly`, `otardaly`, `arkaldy`, `okear` from the inscription `ocfhor okear` and `aralarar`, that three times); `olkeedal` and `okeely` do not have it.
- **Limits.** The position of the tinted part inside a word is an estimate proportional to the order of signs, not a measurement of the ink. The line leads only to the nearest separate occurrence; where two lines of the same colour go almost in the same direction, they overlap. `ar` in the first ring I read as a mark. Against chance none of it is measured: `ar` is in the whole manuscript a common ending and a common word.

The division of the wheel into four quadrants and the line drawn at the start are [at the centre](#four-quadrants-and-the-line-at-the-start); the boundaries of the quadrants are taken from there in the sections below.

### Lines from the centre through the inscriptions

Indy's suggestion: extend a line from the centre of the wheel through each of the four inscriptions written along a ray to the edge.

![The wheel on f57v with lines led from the centre through the four inscriptions written along a ray](images/teorie/f57v_kolo_cary_z_napisu.jpg)

The solid line leads exactly from the centre of the wheel through the middle of the ink of the inscription and further to the edge. The dashed one is the axis of the word itself, that is the direction in which the word is written; it need not pass through the centre of the wheel. The colour is the colour of the quadrant in which the inscription lies. "Misses centre o" is in points of the scan.

| inscription | line | angle at the inscription | angle at the edge | misses centre o | row | ring 1 | ring 3 | ring 4 |
|---|---|---|---|---|---|---|---|---|
| `aralarar` | from the centre through the middle of the word | 57.2° | 57.2° | 0 | 3rd place of the 2nd quadrant, `d` | `sh` | `dkedar` | `x` |
| `aralarar` | axis of the word | 58.5° | 59.6° | 5 | gap | gap | `dkedar` | gap |
| `okeely` | from the centre through the middle of the word | 134.6° | 134.6° | 0 | gap | `dkals` | `chety` | gap |
| `okeely` | axis of the word | 135.8° | 142.7° | 23 | gap | gap | gap | gap |
| `ocfhor okear` | from the centre through the middle of the word | 225.5° | 225.5° | 0 | 3rd place of the 4th quadrant, `d` | `qokar` | `dal` | gap |
| `ocfhor okear` | axis of the word | 226.3° | 236.2° | 45 | 5th place of the 4th quadrant, `v` | `okal` | `172` | `sheky` |
| `arkaldy` | from the centre through the middle of the word | 327.2° | 327.2° | 0 | gap | `soeos` | gap | `m` |
| `arkaldy` | axis of the word | 326.8° | 316.6° | 45 | gap | `saly` | `otey` | gap |

- **The solid lines end at 57°, 135°, 226° and 327°.** `aralarar` and `ocfhor okear` both cross in the row the third place, the sign `d`, one in the second and the other in the fourth quadrant. `okeely` falls into the gap between the second and third quadrant, that is on the boundary. `arkaldy` falls into the gap between the fourth and fifth place of the first quadrant.
- **The opposite lines do not lie on one straight line:** `aralarar` with `ocfhor okear` enclose 168° and `okeely` with `arkaldy` 167°.
- **Exactly from the centre is written only `aralarar`** (the axis misses centre o by 5 points). The axes of the other three miss it by 23 to 45 points and at the edge end 8° to 11° elsewhere than the solid line: `okeely` at 143° and `ocfhor okear` at 236°, both turned clockwise, `arkaldy` at 317°, turned counterclockwise.
- **Limits.** The centre of the ink is certain to about a degree. The axis of a short word only to a few degrees: with `okeely` the outline of the rosette gets into the ink and with all the loops of the gallows, and without trimming the axes came out 3° to 5° different. At the edge of the wheel it is the error of one place of the row. How many agreements would be given by four lines led randomly is not measured.

#### Lines that pass through the same sign and the inscriptions at once

RemoteFox's question: can it be done so that the lines are roughly at right angles and at the same time pass through the same letters? It can, if the lines do not start exactly from the centre of the circles and if they need not enclose exactly 90°.

![The wheel on f57v; four lines from one point, each through the inscription of its quadrant and through the sign d in the third place of the row](images/teorie/f57v_kolo_cary_jednim_znakem.jpg)

For every place of the row I led four lines, one in each quadrant: from the sign at that place through the middle of the ink of the inscription that lies in that quadrant. The table says whether those four lines meet in one point.

| place | sign | common point: points from the centre, direction | the lines miss it by (points of the scan, 1st to 4th quadrant) | angles between neighbouring lines |
|---|---|---|---|---|
| 1 | `o` | 44, 54° | 41, 42, 37, 34 | 100°, 93°, 83°, 85° |
| 2 | `l` | 41, 55° | 23, 24, 20, 20 | 100°, 92°, 81°, 87° |
| 3 | `d` | 40, 57° | 1, 1, 1, 2 | 100°, 92°, 78°, 90° |
| 4 | `r` | 36, 67° | 24, 23, 21, 19 | 98°, 92°, 79°, 91° |
| 5 | `v` | 33, 76° | 44, 44, 38, 38 | 97°, 92°, 79°, 92° |
| 6 | `x` | 30, 76° | 69, 68, 57, 60 | 97°, 91°, 78°, 94° |
| 7 | `k` | 29, 84° | 91, 92, 74, 81 | 97°, 91°, 78°, 95° |
| 8 | `m` | 25, 92° | 107, 108, 88, 98 | 96°, 91°, 78°, 95° |
| 9 | `f` | 23, 107° | 125, 134, 103, 121 | 96°, 90°, 80°, 93° |
| 10 | `169v` | 17, 116° | 145, 152, 121, 143 | 95°, 90°, 81°, 95° |
| 11 | `t` | 10, 131° | 161, 168, 138, 163 | 92°, 90°, 82°, 96° |
| 12 | `s?` | 3, 166° | 171, 179, 152, 182 | 90°, 89°, 85°, 96° |
| 13 | `170` | 4, 24° | 184, 188, 159, 198 | 90°, 87°, 85°, 98° |
| 14 | `171` | 9, 41° | 197, 197, 162, 212 | 91°, 84°, 86°, 99° |
| 15 | `y` | 10, 43° | 204, 204, 166, 220 | 92°, 83°, 87°, 98° |
| 16 | `e` | 15, 56° | 210, 203, 164, 226 | 92°, 81°, 86°, 101° |
| 17 | `172` | 17, 65° | 213, 202, 163, 229 | 90°, 82°, 85°, 103° |

- **At the third place of the row, the sign `d`, the four lines meet in one point to within 1 to 2 points of the scan.** At neighbouring places they miss by 20 and more, further along the row by tens to hundreds.
- **That point lies 40 points from the centre of the circles, in the direction of the inscription `aralarar`** (57°); the radius of the row is 925 points.
- **The angles between neighbouring lines are 100°, 92°, 78° and 90°,** so a cross, but not a right-angled one.
- **Limits.** The centre of the sign and the centre of the inscription I know to a few points, so an agreement to 1 to 2 points is better than the measurement itself; honestly it is "within the limits of measurement". That the lines nearly meet at some place at the start of the row follows already from where the inscriptions lie; that it comes out exactly on a sign, and not between two, is a coincidence of about one in five. It is a construction that can be made, not a proof that the scribe made it.

Two more things from the same counting. The straight lines led through a pair of opposite inscriptions are perpendicular to each other and both end at the second and fourth place of the row, that is tight on both sides beside `d`:

| straight line | end in the 1st or 2nd quadrant | end in the 3rd or 4th quadrant |
|---|---|---|
| inscriptions of the 1st and 3rd quadrant | 322.8°, nearest the 4th place of the 1st quadrant `r` (-1.9°) | 140.3°, nearest the 2nd place of the 3rd quadrant `l` (-0.2°) |
| inscriptions of the 2nd and 4th quadrant | 52.8°, nearest the 2nd place of the 2nd quadrant `l` (+1.3°) | 230.0°, nearest the 4th place of the 4th quadrant `r` (-1.2°) |

They enclose 89.8° and cross 30 points from the centre of the wheel.

And the row itself is laid out as a cross, only not around the centre of the circles. A straight line through the same place of the row in the first and third quadrant and a straight line through the same place in the second and fourth enclose at all seventeen places 86° to 90° and cross 55 to 108 points below the centre of the circles. A cross with arms of 90° led directly from the centre of the circles, on the contrary, does not pass through the same place in all four quadrants, because the quadrants are not equally wide.

| place | sign | angle between the straight lines | cross at: points from the centre, direction |
|---|---|---|---|
| 1 | `o` | 88.8° | 76, 181° |
| 2 | `l` | 89.8° | 86, 176° |
| 3 | `d` | 89.1° | 100, 177° |
| 4 | `r` | 88.4° | 94, 179° |
| 5 | `v` | 87.9° | 90, 180° |
| 6 | `x` | 87.3° | 103, 180° |
| 7 | `k` | 87.0° | 106, 187° |
| 8 | `m` | 86.6° | 99, 190° |
| 9 | `f` | 87.3° | 93, 199° |
| 10 | `169v` | 86.8° | 86, 201° |
| 11 | `t` | 86.0° | 73, 202° |
| 12 | `s?` | 86.3° | 55, 194° |
| 13 | `170` | 86.3° | 63, 185° |
| 14 | `171` | 87.1° | 80, 186° |
| 15 | `y` | 87.6° | 82, 194° |
| 16 | `e` | 87.3° | 101, 193° |
| 17 | `172` | 85.8° | 108, 198° |

### Lines from the centre to every `v`

The sign `v` the book does not use in the text ([box at the row](#second-ring-the-row-of-seventeen)). Here is a line from the centre of the wheel to each of the fourteen `v`, the sign itself in a little circle. In pink the `v` in the fifth place of the row, in violet the `v` by sign 169, in green the `v` as a mark between words.

![The wheel on f57v with a line from the centre to every sign v](images/teorie/f57v_kolo_cary_do_v.jpg)

| no. | ring | item | what it is | angle |
|---|---|---|---|---|
| 1 | 1 | `v` | mark | 309.1° |
| 2 | 1 | `vs` | mark | 333.4° |
| 3 | 1 | `v` | mark | 196.3° |
| 4 | 2 | `v` | row of seventeen | 329.8° |
| 5 | 2 | `169v` | by sign 169 | 358.0° |
| 6 | 2 | `v` | row of seventeen | 65.2° |
| 7 | 2 | `169v` | by sign 169 | 91.4° |
| 8 | 2 | `v` | row of seventeen | 155.0° |
| 9 | 2 | `169v` | by sign 169 | 181.9° |
| 10 | 2 | `v` | row of seventeen | 235.5° |
| 11 | 2 | `169v` | by sign 169 | 261.8° |
| 12 | 3 | `vo` | mark | 174.8° |
| 13 | 3 | `v` | mark | 294.0° |
| 14 | 4 | `v` | mark | 307.1° |

On one ray: 1 and 14 (2.0°).

On one straight line through the centre: 2 and 8 (1.6° from the line).

- **`v` by sign 169 stands on the axes of the folio:** at the top (358°), on the right (91°) and at the bottom (182°), exact to two degrees; the fourth, on the left, is eight degrees beside (262°). Almost where the heads of the figures of the centre are (12°, 93°, 182°, 270°).
- **Four of the six marks `v` stand at the start of the rings,** between 294° and 333°: the first item of the first ring, the second item of the fourth, the last item of the third (tight before the drawn line) and `vs` in the first. The remaining two are at the bottom (175° and 196°).
- **`v` at the start of the first and fourth ring lies on one ray** (309° and 307°).
- **Pairs on one ray and on one straight line through the centre are as many as chance gives:** of 91 pairs, within three degrees about one and a half of each kind is expected, one and one came out.
- **Limits.** With `169v`, `vs` and `vo` the angle of `v` is an estimate according to the order of signs in the item, not a measurement of the ink. The "axes of the folio" are the axes of the scan; by how much the folio is turned on the scan I did not measure.

### Spokes: what lies under which sign of the row

![The wheel on f57v with the spokes led through every sign of the row of seventeen](images/teorie/f57v_kolo_loukote.jpg)

Through each of the 68 signs of the row leads a ray from the fourth ring outwards to the first, in the colour of its quadrant (the first pink, the second green, the third orange, the fourth turquoise). Over the ink of the row itself it is left out. A spoke crosses an item when the middle of the sign of the row lies between the start and the end of its ink.

| ring | on a mark | of which on the same sign as the row has | on a word | into a gap |
|---|---|---|---|---|
| 1 | 9 | 0 (none) | 41 | 18 |
| 3 | 9 | 0 (none) | 37 | 22 |
| 4 | 24 | 3 (`l`, `r`, `d`) | 21 | 23 |

- **One sign of the row does not correspond to one thing under it.** In the first and third ring a spoke falls most often on a word (41 and 37 of 68) and the same word is crossed by two to five spokes in succession (`teodar` five, `otodal` five across the boundary of quadrants); about a third of the spokes falls into a gap (18 to 23 of 68).
- **In the fourth ring 24 spokes of 68 fall on an individual sign and only three times is it the same sign as the row has:** `l` and `r` in the first quadrant, `d` in the third.
- **The same place of the row does not give the same item in two quadrants even once,** in none of the three rings.
- That the rings are not aligned against each other already came out of the measurement ([write-up](remotefox_analyza_kola_pokusy.md#is-f57v-a-sketch-of-a-disc-on-which-a-word-is-read-against-a-mark), I24); here it is sign by sign.

**1st quadrant**

| place | sign of the row | angle | ring 1 | ring 3 | ring 4 |
|---|---|---|---|---|---|
| 1 | `o` | 309° | `v` | `daiin` | · |
| 2 | `l` | 314° | `saly` | `daiin` | `l` |
| 3 | `d` | 319° | `saly` | `otey` | · |
| 4 | `r` | 325° | `soeos` | `otey` | `r` |
| 5 | `v` | 330° | `soeos` | `ofchey` | `m` |
| 6 | `x` | 336° | `vs` | `ofchey` | · |
| 7 | `k` | 341° | `ar` | `ofchey` | `aiin` |
| 8 | `m` | 345° | `okees` | `shes` | `aiin` |
| 9 | `f` | 350° | `okees` | `shes` | · |
| 10 | `169v` | 357° | · | `o` | `d` |
| 11 | `t` | 4° | `soefchees` | `d` | `170` |
| 12 | `s?` | 10° | `l` | `okeeod` | `e` |
| 13 | `170` | 17° | `sos` | `okeeod` | `f` |
| 14 | `171` | 24° | `okey` | `l` | `s` |
| 15 | `y` | 30° | · | · | · |
| 16 | `e` | 35° | · | `lkeeol` | `l` |
| 17 | `172` | 42° | `o` | `lkeeol` | · |

**2nd quadrant**

| place | sign of the row | angle | ring 1 | ring 3 | ring 4 |
|---|---|---|---|---|---|
| 1 | `o` | 47° | `rkedam` | · | `k` |
| 2 | `l` | 52° | `rkedam` | `dkedar` | · |
| 3 | `d` | 57° | `sh` | `dkedar` | `x` |
| 4 | `r` | 61° | · | `dkedar` | `l` |
| 5 | `v` | 65° | `ofol` | · | · |
| 6 | `x` | 71° | `sar` | `yf` | `r` |
| 7 | `k` | 76° | · | · | `171` |
| 8 | `m` | 79° | `ddal` | `aros` | `171` |
| 9 | `f` | 85° | `ddal` | `aros` | `171` |
| 10 | `169v` | 90° | `yty` | · | `ar` |
| 11 | `t` | 95° | · | · | · |
| 12 | `s?` | 100° | · | · | `o` |
| 13 | `170` | 106° | `daiir` | `chedaiin` | `s?` |
| 14 | `171` | 114° | `otey` | `chedaiin` | `y` |
| 15 | `y` | 121° | · | · | `t` |
| 16 | `e` | 126° | `dshdy` | `k` | · |
| 17 | `172` | 131° | · | `chety` | · |

**3rd quadrant**

| place | sign of the row | angle | ring 1 | ring 3 | ring 4 |
|---|---|---|---|---|---|
| 1 | `o` | 136° | `dkals` | `chety` | `s` |
| 2 | `l` | 141° | `dkals` | `chety` | · |
| 3 | `d` | 146° | `oty` | · | `d` |
| 4 | `r` | 151° | `pchchy` | · | · |
| 5 | `v` | 155° | `pchchy` | `deeodal` | · |
| 6 | `x` | 160° | `a` | `deeodal` | · |
| 7 | `k` | 166° | · | `deeodal` | `as` |
| 8 | `m` | 170° | `opaiin` | · | `as` |
| 9 | `p` | 175° | · | `vo` | `teodar` |
| 10 | `169v` | 181° | · | · | `teodar` |
| 11 | `t` | 186° | `karody` | `tchor` | `teodar` |
| 12 | `s?` | 191° | `karody` | `tchor` | `teodar` |
| 13 | `170` | 195° | · | `tchor` | `teodar` |
| 14 | `171` | 201° | · | `sh` | · |
| 15 | `y` | 207° | `okeey` | · | `otodal` |
| 16 | `e` | 211° | · | `tedar` | `otodal` |
| 17 | `172` | 217° | `daram` | `tedar` | `otodal` |

**4th quadrant**

| place | sign of the row | angle | ring 1 | ring 3 | ring 4 |
|---|---|---|---|---|---|
| 1 | `o` | 221° | · | · | `otodal` |
| 2 | `l` | 223° | `qokar` | · | `otodal` |
| 3 | `d` | 227° | `qokar` | `dal` | · |
| 4 | `r` | 231° | `qokar` | · | `sheky` |
| 5 | `v` | 236° | `okal` | `172` | `sheky` |
| 6 | `x` | 239° | · | · | `sheky` |
| 7 | `k` | 244° | `okal` | `daiin` | · |
| 8 | `m` | 248° | `d` | `daiin` | · |
| 9 | `p` | 255° | `l` | · | `oteeody` |
| 10 | `169v` | 261° | `shkeal` | `aiin` | `oteeody` |
| 11 | `t` | 267° | `shkeal` | · | `oteeody` |
| 12 | `s?` | 273° | `dydas` | `otal` | `x` |
| 13 | `170` | 279° | `dydas` | · | · |
| 14 | `171` | 285° | · | `daro` | `l` |
| 15 | `y` | 291° | `sher` | · | · |
| 16 | `e` | 294° | `sher` | `v` | · |
| 17 | `172` | 299° | `saiin` | · | · |

### Lines from the centre to the signs that are only on the wheel

The same as for [`v`](#lines-from-the-centre-to-every-v) for the four signs written by a number. In pink the occurrences in the row of seventeen, in green the occurrence outside the row.

**Sign 171**

![The wheel on f57v with a line from the centre to every sign 171](images/teorie/f57v_kolo_cary_do_171.jpg)

Four times in the row and a fifth time in the fourth ring, where it lies under the sign `m` of the row.

**Sign 169**

![The wheel on f57v with a line from the centre to every sign 169](images/teorie/f57v_kolo_cary_do_169.jpg)

Only in the row, four times, each time tight by `v`.

**Sign 170**

![The wheel on f57v with a line from the centre to every sign 170](images/teorie/f57v_kolo_cary_do_170.jpg)

Four times in the row and a fifth time in the fourth ring at the top, where it lies under the sign `t` of the row, right beside `169v`.

**Sign 172**

![The wheel on f57v with a line from the centre to every sign 172](images/teorie/f57v_kolo_cary_do_172.jpg)

Four times in the row and a fifth time in the third ring, where it lies exactly under the sign `v` of the row: one sign that is only on the wheel, under another.

## Semantic theories

The sections above say where what stands on the wheel. Here are theories about what the signs and words of the wheel mean: two about the sign `v`, one about what the written wheel itself is, and one that the wheel is two wheels. They are hypotheses, pictures and lists for them; for `v` nothing is measured against chance, the third is measured with checks and passed opponents, the fourth stands on a drawing from the folio opposite and on the dimensions of the wheel.

### `v` as an arrow

> ?? **RemoteFox, hypothesis:** `v` is not a letter. It is an arrow: a little roof that points out of the wheel.
>
> **Why:** `v` is used in the whole manuscript only here, on this wheel.

In the ordinary text of the book the only similar place is `vor` on f3r; from a single occurrence it cannot be said whether it is `v` or a different sign not carried through ([write-up](remotefox_analyza_kola_pokusy.md#does-the-sign-v-stand-anywhere-other-than-on-the-wheel)).

Every `v` that stands alone on the wheel is in a little circle. From the centre a line leads through it to the edge and behind its label is an arrow pointing outwards. In green the three `v` that stand as a mark between words, in pink the `v` in the fifth place of the row in every quadrant. In orange with a question mark the three `v` that stand in a pair with a sign (`vs` at the top, `v` before `r` at the bottom, `vo` in the third ring): those are not considered as an arrow and have neither a line nor an arrow.

![The wheel on f57v: every separately standing v in a little circle, from the centre a line leads through it to the edge and behind it is an arrow pointing out of the wheel; the three v in a pair with a sign are in an orange little circle with a question mark](images/teorie/f57v_v_sipky.jpg)

The four times `169v` in the row are not marked: there `v` stands by sign 169 ([all fourteen `v` of the wheel](#lines-from-the-centre-to-every-v)).

- **Of the fourteen, seven `v` are standing alone:** three marks and four places of the row.
- **With its tip outwards points every `v`,** because all rings are written with the heads of the letters from the centre. The direction itself thus does not distinguish one `v` from another; they differ in what lies further on its line.
- **All three marks `v` that stand alone are at the start of the rings, within fifteen degrees of each other,** and their lines go outwards in one bundle:
  - `v` at the start of the first ring stands right under the first sign of the word `dairal`, which is outside the wheel; the arrow in the picture ends in its ink ([box below](#dairal-as-an-insertion)).
  - `v` in the fourth ring (between `o` and `l`) goes across `daiin`, the first word of the third ring, and further through the gap with which the row and the first ring start.
  - `v` at the end of the third ring goes across `e` of the row and the word `sher` of the first ring.
- **The lines from the `v` of the row** go across the words `soeos`, `ofol`, `pchchy` and `okal` of the first ring. I see nothing in common on them.
- **With the `v` of the fourth ring the transcription hesitates:** it writes it `[v:a]`, that is "`v`, maybe `a`". It is the only `v` of the wheel for which the transcription offers another reading. One of the three marks in the bundle at the start of the rings can thus be `a`.

![The start of the fourth ring of f57v with our reading above the signs: o, v, l, r, m, aiin](images/teorie/f57v_v_ctvrty_prstenec.jpg)

In the crop it is the second sign from the left: a little arc open downwards, without a loop, rounder than the little roof under `dairal`. `a` in the word `aiin` on the right has a loop. By eye (my reading) it is thus `v`, not `a`; it is not measured.

Theories that tie to the arrow:

- **A jump between rings** (RemoteFox; [join of rings 1 and 3](#the-join-of-rings-1-and-3)). The third ring ends with `v` and the first starts with it: `v` says that one reads on in another ring.
- **A beak that points to the word above it,** and `v` as a divider of groups of signs of the row (RemoteFox; both boxes are at the [row of seventeen](#second-ring-the-row-of-seventeen)).
- **An index as a pointer** ([working page](remotefox_analyza_spojeni_dokumentu.md#the-wheel-is-a-decryption-aid-how-to-use-it)). With Alberti the index is a sign of one disc that is set under a sign of the other. On the wheel `v` stands at the start of the first and fourth ring and at the end of the third, that is by the drawn start line. Tried partly (experiments 5 and 6 there).

The script `scripts/figures/f57v_v_arrows_figure.py`, the output `data/results/2026-10-09_f57v_v_arrows_figure/f57v_v_arrows_figure_run.txt`.

### `dairal` as an insertion

> ?? **RemoteFox, hypothesis:** `dairal` is an insertion. The word outside the circle is neither a start nor a word "outside": it did not fit the ring for the scribe, he wrote it above the ring and pointed at it with a little roof "^", which we transcribe as `v`. The ring would then be read `saiin`, `dairal`, `saly`.
>
> ![The start of the first ring of f57v: the word dairal outside the wheel in a box, under it a v in a little circle and an arrow from the word to the v](images/teorie/f57v_dairal_vsuvka.jpg)

It fits that `v` stands right under the first sign of `dairal`. Not verified: whether in the ring there really is a place missing.

**What the book says about it** ([experiment 26](remotefox_analyza_spojeni_dokumentu.md#experiment-26-the-seam-rule-as-given-how-the-wheel-says-it-and-what-remains-after-it), 10 Oct 2026). `dairal` stands outside the wheel four times ([above](#where-dairal-stands)); I looked at what it has beside it.

![At the top a crop of the wheel around the start line with the transcription: outside dairal, the first ring ends sher saiin and starts v saly, the third ring ends daro v and starts daiin otey. At the bottom the left part of lines f86v6.36 to 42 from the scan with the numbers of lines 36, 40 and 42 at the margin](images/teorie/sev_kola_na_f86v6.jpg)

- **Before `dairal` stands once `saii`:** the text in the circle f67v1.27 is entirely `okeeodaiin saii dairal`. On the wheel before `dairal` stands `saiin`. That fits the first half of the reading (`saiin`, `dairal`).
- **After `dairal` stands once `daiin`,** the first word of the third ring: line f86v6.36 starts `dairal daiin qokar`. `saly` after it does not stand anywhere in the book; on f66r.68 stands `aly` before it (`dair aly dairal`).
- According to the book the insertion would thus lead rather into the third ring (`saiin`, `dairal`, `daiin`) than back to the start of the first (`saiin`, `dairal`, `saly`). Both joins fit the seam table: after `-n` and after `-l` the text writes before `a` most often `d` (49 and 61 %).
- **On the same page a few lines lower stand two more pieces of the wheel:** line 40 starts `daiin ar qotal` (the third ring ends `daiin aiin otal`) and line 42 has `qokain otal otal` (first ring `qokar okal okal`). The words of the page dealt anew among its lines give the starts of lines 36 and 40 at once in none of 5000 dealings.
- **What against:** there are four occurrences and two of them have different neighbours (f66r.68 `dairal dolarshy`, f115v.39 `dairal chain`). `daiin` is 2.3 % of the words of the book and after one of four `dairal` it comes out by chance in 6 to 8 % of cases. Lines 34 to 44 of the page f86v6 are made of words like `qokain` and `otal`, so the series from line 42 arises there even without the wheel.

**On the start line** ([experiment 27](remotefox_analyza_spojeni_dokumentu.md#experiment-27-seven-regularities-of-the-text-sought-on-the-wheel-and-four-procedures-for-how-to-use-the-aid), hypothesis 1, 11 Oct 2026). All five words that touch the start line (`saiin`, `saly`, `daiin`, `daro` and `dairal`) are `d` or `s` and then `a`. Those are the signs that the book gives to a word in `a` when it starts a line with it: `aiin` never starts a line (0 of 459), `daiin` 157 times of 816 and `saiin` 56 times of 120; `air` never (0 of 64), `dair` 26 times of 93. `dairal` is then `airal` written as the first word of a line, and the words on both sides of the insertion are written the same. Dealt words give such both ends of both rings about once in 740; that I look precisely at the words by the line, however, I chose only after inspection. Recomputation: of nine circular texts of the book that start with a word in `a`, eight have `d` or `s` in front; for the two ends by the line (`saiin`, `daro`) the book has no counterpart.

### `v` as a variable

> ?? **RemoteFox, hypothesis:** `v` is a variable, something like `?` or `*` in a regex. `v` `r` would then mean "anything and then `r`".

Three `v` that stand in a pair with a sign, cut out of the scan with their neighbours, set vertically and at the same scale. Above the crop is the ring, the angle and what stands before the pair, in it and after it.

![Three crops of the scan of f57v: the pairs vs, v r and vo with their neighbours, with our reading above the signs](images/teorie/f57v_v_sousede.jpg)

| where | before | pair | after |
|---|---|---|---|
| first ring | `soeos` | `vs` | `ar`, `okees` |
| first ring, bottom | `karody` | `v` `r` | `okeey` |
| third ring | `deeodal` | `vo` | `tchor` |

- **The sign after `v` is different every time:** `s`, `r` and `o`. Read as a pattern they are three different patterns, not one repeated.
- **As "anything ending with that sign" two of them have on the wheel something to choose from.** Of 55 words of rings 1, 3 and 4, 8 words end in `s` and 10 in `r`; 6 start with `s` and one with `r`.
- **`vo` goes the opposite way:** 2 words end in `o`, 15 start with it. That extra place need not be `v` and `o`: the little roof and a small loop look there like parts of sign 169 in reversed order ([numbered signs](#numbered-signs-on-the-folio-and-on-the-wheel)).
- **Words with that ending have beside them only `vs`:** before it stands `soeos`, two items after it `okees`. With `v` `r` the nearest word in `r` is `qokar`, three items further.

> ?? **RemoteFox, hypothesis:** Or `v` in a pair is somehow a spoiled `a`. With `vs` `ar` rather `as` `ar` would suggest itself.

| pair | read with `a` | in the book the word alone | in the book a word ends | on the wheel as an item |
|---|---|---|---|---|
| `vs` | `as` | 11 times | 65 times | no |
| `v` `r` | `ar` | 403 times | 2,790 times | first and fourth ring |
| `vo` | `ao` | never | once | no |

- **With `v` `r` it gives a common word** that the wheel already has as an item. The first ring would then have `ar` three times: `ar` after `vs`, `a` `r` before `opaiin` and this one before `okeey`.
- **`as` `ar` would be the same ending in two forms side by side.** `s` and `r` are one final stroke, on a little arc and on a little bar ([write-up](remotefox_abeceda.md#the-sign-b-is-probably-n-after-a-run-of-e)), and after `a` almost always stands `r`: `as` is in the book alone 11 times, `ar` 403 times.
- **With `vo` it does not fit:** `ao` the book does not write.
- **The same swap is admitted by the author of the transcription:** `v` of the fourth ring he writes `[v:a]` ([crop above](#v-as-an-arrow)). That `v`, however, does not stand in a pair, it is between `o` and `l`.
- **The shape by eye, from the crop above:** `v` in `vs` is an open little roof with a hook at the left leg, `a` in `ar` right beside it has a closed loop. Not measured, from one crop it cannot be decided.

The counts are only from the wheel and without a comparison with chance; in the whole book many words end in `r` and `s`. `?` and `*` cannot be told apart on the wheel. A pattern needs a text it is run on, and we do not know that: what `vs` and `v` `r` would select on folio f66r has not been tried.

**The wheel itself shows what `v` `r` stands for** ([experiment 26](remotefox_analyza_spojeni_dokumentu.md#experiment-26-the-seam-rule-as-given-how-the-wheel-says-it-and-what-remains-after-it), 10 Oct 2026).

![Four crops of the wheel one under another, one for each copy of the row: the first ring and under it the marks of the row 170 and 171. Above them stand sos and okey, daiir and otey, the marks v r and the word okeey, dydas and the marks o k](images/teorie/f57v_spoj_ctyrikrat.jpg)

The first ring has above the marks 170 and 171 in all four copies of the row the same: something that ends with a hook, and after it `o` with a gallows.

| copy of the row | what ends | what starts |
|---|---|---|
| 1 | `sos` | `okey` |
| 2 | `daiir` | `otey` |
| 3 | `v` `r` | `okeey` |
| 4 | `dydas` | `o` `k` |

- **`v` `r` stands where the other three copies have a word ending in `s` or `r`.** That is the reading "anything and then `r`": copies 1, 2 and 4 give an example, copy 3 the pattern.
- **The whole is one seam rule.** After `-s` and after `-r` the text writes before a gallows most often `o` (51 % of 121 pairs and 58 % of 941). All four joins fit.
- **In the fourth copy the start is written by marks the other way round** (`o` `k`), without `v`.
- **Against chance:** items of the first ring dealt anew among its places give `o` with a gallows at that place in all four copies in 45 dealings of 5000, and right after an item in `s` or `r` in none.
- **What does not fit:** in the third copy `okeey` stands one place further, because `v` `r` takes the place under 170 and under 171. And with `vs` it does not come out either: at its place (above `x` and `k`) the other copies have `sar` and `a` `r`, not a word ending in `s`. `vo` has no such place.

The script `scripts/archive/f57v_join_four_times_figure.py`, the output `data/results/2026-10-10_f57v_join_four_times_figure/f57v_join_four_times_figure_run.txt`.

**What stands after `v` and the other signs with which the book does not write** ([experiment 27](remotefox_analyza_spojeni_dokumentu.md#experiment-27-seven-regularities-of-the-text-sought-on-the-wheel-and-four-procedures-for-how-to-use-the-aid), hypothesis 1, 11 Oct 2026; the picture is at [marks as an example of the rule](#marks-and-a-word-as-an-example-of-the-rule)). The word right after such a sign is each time written as the first word of a line: `v` `saly`, `x` `deeodal`, `vo` `tchor`, 172 `daiin`, and after the start line `daiin` and `dairal`. Six words of six start with `d`, `s` or `t`; of the words right after a mark that the book writes, 4 of 18 start so. Read the same way as groups of marks (a mark says with what ends what already stands), such a sign would say "nothing stands before the word". With "anything" it is not excluded: both say that at that place there is no definite ending. Against: it is six words, and with `v` `r` and `vs` a mark stands after `v` as well, so the reading above holds there. Recomputation: it stands on two choices. `x` the book writes (34 words outside the folio with the wheel), and `ar` of the fourth ring, which stands tight after sign 171, does not start with a sign of a line; with it as a word it is 6 of 7.

### What the written wheel itself is

> ?? **RemoteFox, question:** If the whole text is encrypted, with what is the encryption aid encrypted? Maybe the words on it are not encrypted. Or are they encrypted the same as labels?
>
> **Theory:** The words of the wheel are not written openly and not as the ordinary text of the book either. The words of the three rings are written as the book writes on pages with circles; the inscriptions of the centre as long labels. "The same as labels" thus holds only for the centre.

![The wheel on f57v with words tinted by how many times they stand elsewhere in the book: in blue more than five times, in orange at most five times, in red nowhere](images/teorie/f57v_slova_jinde.jpg)

In blue words that the book writes elsewhere more than five times, in orange at most five times, in red words that stand only on the wheel. Individual signs and marks are without colour. Of the 65 words of the wheel 42 stand elsewhere in the book too, among them the most frequent words of the text (`daiin`, `aiin`, `ar`, `dar`, `dal`; [table](#common-words)); only one starts with `q`, `qokar`. From 2 Nov 2026 `as` stands in place of `dar` of the fourth ring; the total does not change by it (65 words, 31 / 11 / 23), `as` is also blue.

Measured in the night of 10 Oct 2026 by three measurements; each was then recomputed by an opponent with his own code and he tried to knock it down. Below stands the wording that remained after the opponents.

What holds:

- **The wheel is not written openly: its words are built as words of the book.** 41 words of 65 are directly words of the book. The remaining 24, which do not stand elsewhere, are built like the words that the book writes once: sign by sign they are expected equally (3.39 bits per step; equal or higher lie 12 % of equally large draws from paragraphs, 67 % from labels and 32 % from circles).
- **The check sees it.** Words with shuffled signs the test recognizes from a quarter up in 91 to 95 % of cases. Latin written sign by sign with the signs of the manuscript already with two or three words of 24 in 62 to 66 % of cases and with six in 96 to 98 %. Among the 24 words of the wheel it thus does not exclude two to five words without construction, six almost yes.

![Five graphs, the whole wheel and its four parts: pieces of the book as dots, words of foreign languages and words with shuffled signs as crosses, the wheel as a star](images/teorie/f57v_slova_kola_a_neslova.png)

Every dot is a piece of the book with the same number of words as the wheel or its part has; the crosses are words of foreign languages written with the signs of the manuscript and words with shuffled signs; the star is the wheel. Horizontally is how expected a sign is from the one before it, vertically the share of words that stand elsewhere in the book too. The wheel lies among the pieces of the book, far from the crosses.

- **It is not written like the paragraphs of hands 1, 2, 3 and 5.** As far from the paragraphs as the wheel lies no piece of theirs with the same number of words, in none of the five forms of the corpus, not even when pieces with equally rare words are taken. For the three rings without the centre it holds almost the same: so far lies at most one piece in a hundred. Hand 1 is the one to which the transcription ascribes the wheel; hand 5 wrote the rest of the sheet.
- **From the continuous text of pages with circles it cannot be told apart.** That is the paragraphs of hand 4, 544 words on ten pages. The three rings (55 words of 65) are read most often precisely as it.
- **Among a label, a circle, a ray and a paragraph of hand 4 it cannot be decided for the rings.** What texts of hand 4 have in common and what divides them from the other hands, the wheel has. What divides them among themselves is not visible on 55 words. The first ring lies between the paragraphs and rays of hand 4, the third is nearest to its circles, with the fourth (seven words) almost nothing is excluded.
- **The centre comes out as long labels.** Seven words of nine start with `o`, none has a bench, and it differs from paragraphs even with the same rarity of words. A circle and a ray are not excluded for it.
- **The words of the wheel are written in the script of the text.** Of the row of seventeen are 58.9 % of their signs, the same as with circles (57.6 %) and with paragraphs of hand 1 (58.0 %) and less than with labels (66.4 %).

Correction of the first view, which stood here until 10 Oct:

- **I wrote that the wheel as a whole behaves like labels. For the rings it does not hold.** To the side of labels pulls the whole of the nine inscriptions of the centre; the three rings alone fall in the text as it is written on the side of the paragraph.
- **The share of words that stand nowhere else does not decide the rings.** They have 34 % of them: more than paragraphs (median 14.6 %), and among circles of other pages (median 24.0 to 25.5 %) and labels (38.5 %).
- **In the shape of words the rings are the text of circles, not labels.** 27 % of their words start with `o` and a gallows against 44 % with labels, 25 % end in `-y` against 44 %.

What is weak:

- **The words that the book does not have stand on rings 1 and 3 by the groups of marks.** Right before a group of marks stand 12 of 21; the same words dealt anew along the ring give on average 7.35 and twelve or more in 0.5 % of cases, after the correction for sixteen views tried in 3.5 %. Right after a group stand 9 of 21, marks at least on one side have 15 such words of 17 (2.7 %). Whether they stand before the marks or after them, the test does not distinguish.
- **That finding stands on our reading.** When `vs`, `yf` and `vo` are read as words, as the transcription gives them, before the marks are 9 words of 18 and that gives a dealing in 17.4 % of cases.

![The wheel on f57v: words that the book does not have elsewhere in pink, elsewhere at most five times in orange; a black arc by a word that stands right before a group of marks](images/teorie/f57v_vlastni_slova_u_znacek.jpg)

- **Four of the nine inscriptions of the centre can be cut into three or more words that the book also writes separately** (`ot odar am`, `opar air dl y`, `aral ar ar`, `ar kal dy`). Labels of the same length have it commonly (17 to 31 % of the nines), words of paragraphs and circles rarely. That the inscriptions are really composed of short words does not follow from it: just as often can be cut also a word drawn sign by sign.
- **Neighbouring words of rings 1 and 3 are more similar than the same words dealt anew** (2.0 %, after correction for the number of views 4.3 %), whether marks stand between them or not. An equally small share is reached by 4 of 57 circular texts of the book.
- **A sign with which the book does not write stands three times of four between two words with the same start:** `saiin` `v` `saly`, `daro` `v` `daiin` and `dal` 172 `daiin`; not with `x`. Two of those places are the join of the rings across the start line and two lie in one cluster of words in `da-`. It is not a rule.

What failed:

- **Pairs "open form and encrypted form" the wheel does not carry side by side.** Among 31 pairs of words side by side, 21 across marks and 9 one above the other, none has the same order of classes of signs (except `okal` `okal`) nor a steady shift along the row of seventeen, and marks as a swap or a shift do not bring the word before them closer to the word after them. Examples planted into a quarter of the pairs the test would see in 79 to 100 % of cases. Two or three pairs, like `okeeod` and `lkeeol`, it does not see.
- **A section between two groups of marks as a line of the book:** it has no support, it is not refuted.
- **Words of the wheel as words from the edge of a line:** does not hold. The test reads the same way half of the ordinary text of hand 4.
- **The wheel as a collection of starts of lines:** the extra-sign rule works with 4 words of 65, as with words from inside lines. The test cannot exclude it.

What the tests do not see:

- **They see the construction of the word, not its role.** An encrypted message and a stock of what comes out of the aid look the same. Plaintext written by a system that keeps the rules of neighbouring signs of the book they would not tell from encrypted.
- **Hand and kind of text cannot be separated here.** Circles, rays and their labels were written almost only by hand 4. That hand 1 wrote the wheel is from the header of the transcription; the measurement says only that the words of the wheel do not resemble what hand 1 writes elsewhere.
- **The words of the wheel are our reading:** `saly` and `saiin` we read together, `aralarar` instead of an illegible sign, `vs`, `yf` and `vo` as marks. With the division of the transcription the main results hold, the finding about marks does not.
- **It is 65 words,** of which nine in the centre and seven in the fourth ring.

What the surviving aids say to the question (reading of sources, not measurement; read by agents, mostly from reproductions and from OCR of print):

- **The keys of chancelleries of the 14th and 15th century were not encrypted.** The open side (heading, alphabet, syllables, names) is written openly and the key was protected by custody, personal handover and exchange.
- **In books written in one's own cipher it is not so.** Fontana's Munich manuscript (around 1420 to 1430) has the alphabet of its cipher on the first folio as a bare row of 21 signs in order, without a single Latin letter (who wrote it there and when could not be found out). Trithemius's Steganographia (around 1500) has the key table and the examples written in cipher. The open side is given in both only by the order of the alphabet that the reader has in his head.
- **Both sides of the conversion in the same script are attested** (an alphabet written backwards under itself, Mantua 1401) **and ordinary words as the cipher side too** (a Milan key writes instead of Papa "aut" and instead of Imperator "vel"). A word written in the script of the text thus need not be plaintext on an aid.
- **From the fact that on the wheel there is no other script than the script of the text and five signs of the wheel, a single exclusion follows:** a key whose open side is written in a different script.
- **Two attested constructions have more in common with the wheel:** a key of seventeen letters written backwards under each other and a disc with a scale of settings. They are on the working page as [experiment 19](remotefox_analyza_spojeni_dokumentu.md#experiment-19-two-attested-aids-that-do-not-need-a-second-wheel).

A side finding about the corpus: the cautious cut is learned from all loci of the transcription including f57v. The final `d` is its piece only thanks to five places of the wheel (four times `l` `d` in the row of seventeen, once `okal` `d` in the first ring), and because of it 118 lines of the book of 38,540 are otherwise cut ([what to do about it](TODO.md)).

**What experiment 27 added to it** (11 Oct 2026; [working page](remotefox_analyza_spojeni_dokumentu.md#experiment-27-seven-regularities-of-the-text-sought-on-the-wheel-and-four-procedures-for-how-to-use-the-aid), hypotheses 1, 2, 4, 7 and 8):

- **The seam of the wheel is the seam of circles.** Circles and labels of the book do not write `q` in any hand, and the wheel has it once. The same hand writes in a paragraph `qo` and in a circle not (hand 2 after `-y` before a gallows 58 % and 25 %).
- **The rings are written as the first line of a paragraph.** Before a bench they have `p` or `f` in 3 words of 4 and the word that starts with a bench has `sh` in 4 of 5. The book writes so in the first lines of paragraphs (62 % and 51 %) and elsewhere not (10 % and 30 %). One circular text of the book in six is written the same, among them two other circles with four figures (f85r2.1 and f86v4.1).
- **"The wheel as a collection of starts of lines" and "words of the wheel as words from the edge of a line" stand above among what failed. There all the words of the wheel were taken at once; when they are divided, something of both remains.** According to what stands before the word: words without a written mark before them start with a sign of a line 22 times of 37, words right after a mark 4 times of 18. According to the place against the row: four words of the first ring that stand where one copy of the row ends and another starts (`rkedam`, `dkals`, `daram` and `saly` right after the line) are the four words of the ring with the highest share of "last in a line" (73, 36, 71 and 41 %; a word of the book 11.7 %). The strict extra-sign rule (a sign and after it a word that the book knows) works further only with 4 words of 65.
- **The words of rings 1 and 3 are ordered.** After the start line stand words with `e` (10 of 13 in the first quadrant), before it words with `a` (11 of 12 in the last). Ordinary text and other circles of the book do not have such a gradient (none of 53 circular texts of hand 4 and no section of hand 1; recomputation). The start line is drawn where the difference is largest (4 positions of 540).
- **The circles of the book close a word where the circle ends:** the last word of a circle has a form from the end of a line (`-m`, `-g`, `-ly`, `-ry`) in 19 cases of 79, the words before it in 4.6 %. The circle with four figures f85r2 ends with the word `aram`. The wheel has such words four times around, at the boundaries of the copies of the row, and not before the start line.

![The wheel f57v on the scan with the transcription; words with e in blue, words with a in red, words with both in violet. Four rays show the boundaries of the copies of the row](images/teorie/f57v_slova_s_e_a_s_a.jpg)

In detail: [kind of text](remotefox_analyza_kola_pokusy.md#are-the-wheel-words-written-like-paragraphs-like-labels-or-like-the-texts-of-pages-with-circles) (I88) and [construction of words](remotefox_analyza_kola_pokusy.md#what-are-the-words-that-stand-only-on-the-wheel-made-of-and-where-on-the-wheel-do-they-stand) (I89).

**Files:** measurements, notes and opponent reviews of the agents `data/kolo_pomucka_2026-10-09/kolo-cim-je-psane/` (`vysledek.json`, `druh/`, `stavba/`, `historie/`, in each folder `poznamky.txt` and `oponent/`); the first view `scripts/archive/analysis/f57v_words_among_kinds.py`, `data/results/2026-10-09_f57v_words_among_kinds/f57v_words_among_kinds_run.txt`; the first picture `scripts/archive/f57v_words_elsewhere_figure.py`

### The wheel as two wheels of two bands each

> ?? **RemoteFox, hypothesis (10 Oct 2026):** "Those are two wheels. They say that the wheel we are analysing is to be decomposed into two wheels, two bands each. Not into five or four, as I have been doing until now. It also makes sense, the alphabet is there twice: four times in circle 2 and once in circle 4. There is no point in moving anything else. And one of the circles is smaller than the other."

![The wheel f57v divided into two wheels: the outer with the first ring and the row, the inner with the third and fourth ring and the centre; beside it the drawing from folio f66r](images/teorie/f57v_dve_kola.jpg)

The outer wheel (blue) is the first ring and the row of seventeen. The inner wheel (orange) is the third and fourth ring with the centre. The dashed line is the cut between them.

Where the hypothesis comes from: the drawing at the bottom of the folio opposite.

![The lower left corner of folio f66r: a lying figure, to its left a smaller and a larger circle and a cylindrical vessel, above it four words in the script of the book and to the left words in a different script](images/teorie/f66r_kresba_dole.jpg)

- **It is the only drawing on the page that uses signs of the wheel** ([folio f66r](#folio-opposite-the-wheel-f66r)): a lying figure, to its left two circles and under them a cylindrical vessel. The note in the transcription describes it the same way: "two circles and a cylinder".
- **The circles are two and not the same.** The smaller has a thin outline and dots inside, the larger a strong outline and little bars inside. The vessel is as wide as the larger circle.
- **I do not know another interpretation of the drawing at first hand.** The note in the transcription has by the figure "dead?" and gives the words on the left as another hand and another alphabet; the forum reads them as German (`den mus del`), RemoteFox as Old French `u en mue clef` ([chapter](#inscription-in-latin-letters-by-the-drawing-of-two-wheels-on-f66r-u-en-mue-clef)).

What fits on the wheel:

![The wheel f57v with three empty bands tinted yellow; beside it the widths of the seven bands from the edge to the centre](images/teorie/f57v_prazdne_pasy.jpg)

- **The wheel is seven bands and every second one is written.** Between the written ones lie three empty ones, each almost as wide as a band of writing (78 to 97 points of the scan against 86 to 112). In other circles of the book there are no such bands. RemoteFox noticed them: "Why are there gaps between those circles with signs on the wheel?"
- **A cut through the middle empty band fits the drawing in size.** The smaller circle of the drawing has 0.71 of the diameter of the larger; the inner wheel has with that cut 0.66 to 0.74 of the outer. A cut in another band would give 0.51 to 0.57 or 0.82 to 0.90. The drawing is small (the circles measure 51 and 72 points of the scan), so one point makes almost two hundredths.
- **Each wheel has one band of signs and one band of words.** The outer the row of seventeen four times (68 signs) and the first ring (51 items). The inner the fourth ring, where the signs of the row stand once (36 items, until 2 Nov 2026 with `dar` as one item 35; of the 17 places of the row it has a sign for fifteen, 169 and 172 are missing), and the third ring (31 items).
- **Period encryption discs are built the same way:** the large wheel fixed, the small one rotating ([working page](remotefox_analyza_spojeni_dokumentu.md#the-wheel-is-a-decryption-aid-how-to-use-it), [experiment 19](remotefox_analyza_spojeni_dokumentu.md#experiment-19-two-attested-aids-that-do-not-need-a-second-wheel)).

What follows from it:

- **It turns as one piece.** The third and fourth ring hold together. The positions found earlier by turning each ring separately exclude each other for one wheel: the beak of the fourth ring and the beaks of the third want turns that lie at least 34.5° apart.
- **The interface of the wheels is the row and the third ring.** They lie right beside each other across the cut. Turning changes only which word or which pair of marks of the third ring stands under which sign of the row.
- **What stands above what inside one wheel does not change by turning.** The inner wheel is a fixed table: an item of the fourth ring and what the third has above it. It is entirely on the working page at [experiment 20](remotefox_analyza_spojeni_dokumentu.md#experiment-20-two-wheels-of-two-bands-each).

#### It starts from below: the inner wheel is turned, the outer is read, and hence the row is four times

> !! **RemoteFox (11 Oct 2026), how he means it.** That the wheel is two wheels of two bands each, he takes as given. What came to him in addition: **one starts from below.** The inner wheel (rings 3 and 4, joined) is what one turns with and where one starts: it is set, one turns with it, and according to where it arrives one reads on the outer wheel (ring 1 and the row), thus each time in a different quadrant. **The row is on wheel 2 four times so that the row of the inner wheel has something to line up with, wherever one ends.** What differs between the quadrants is the text of the first ring; that is what is read after the turn.
>
> In his words: "The bottom, circle 4, is what rotates and where you start (I don't know whether in encryption or decryption). That's why it's there once and circle 2 is there 4×." "It's a circle, that's why you turn it or play a game with it. Otherwise it would be a table like on the opposite page. They obviously know tables." "Imho the third and fourth rotate." And to my writing it as a hypothesis what rotates: "I wanted to say that it's proven, and that what I realized is that you probably start from the bottom: wheel 3/4 are joined and you turn with them, you start at the bottom and rotate with the lower wheel, that's why you end up in different quadrants of wheel 1/2, and that's why there's an alphabet repeated four times on wheel 2, so that it has something to match on."

What it says about the procedure, step by step, as I understand it:

1. The inner wheel stands in some position (the setting; where it comes from is open: the sign before the line, the last sign of the word, something from the row of the fourth ring).
2. One turns with it by some amount. The fourth ring has the row once, so each of its signs after the turn stands under some copy of the same sign in the row of the outer wheel: that is how one knows where they are.
3. At that place the outer wheel is read: the row there is the same in every quadrant, the first ring is not. The quadrant one has arrived at selects what is read. The four copies of the row are thus not four alphabets, it is one scale all around, so that the inner wheel has something to line up with in every quadrant.

What already stands on the pages about it (none of it is a new measurement):

- **The fourth ring has the signs of the row once, the row is on the wheel four times.** Of the 17 places of the row the fourth ring has a sign for fifteen (169 and 172 are missing); the four copies of the row differ only in the ninth place (`f`, `f`, `p`, `p`). Wherever the fourth ring is turned, it has the whole row above it.
- **None of the four procedures of [experiment 27](remotefox_analyza_spojeni_dokumentu.md#experiment-27-seven-regularities-of-the-text-sought-on-the-wheel-and-four-procedures-for-how-to-use-the-aid) could say why the row is four times.** This reading says it.
- **The start line cannot be drawn through the fourth ring.** It is led through the first ring, the row and the third ring ([Four quadrants and the line at the start](#four-quadrants-and-the-line-at-the-start)). The fourth ring has at that place `o` (before the line) and right after it the beak `v`.
- **The signs of the block on folio f66r perhaps tell the position of the fourth ring against the row.** With a turn by 107.8° the `y` of the fourth ring stands under the `o` of the row and at the same time `o` under `y`; it comes out the same for all six blocks where it can be tried ([experiment 24](remotefox_analyza_spojeni_dokumentu.md#experiment-24-two-lines-of-a-block-as-the-same-text-through-two-settings-of-two-wheels)).
- **The inner wheel as a whole was already turned by experiments 15, 20, 24 and 27,** and the positions that came out of them (64°, 107.8° and 157°) are positions of precisely this pair. New is that one starts at the fourth ring and that the row is four times because of it. Whether the centre turns with them too, the hypothesis does not say.

What is tried:

- **The inner wheel turned as a whole all around,** and at each position the number of items that stand on one ray against the same item of the outer wheel. The drawn position has five of them, the usual three, the best eight. No position stands out.
- **Limits.** It is a view without a planted check and counts only the same against the same; with two alphabets, one of which is shuffled, it need not be the right thing. That the circles in the drawing are wheels of an aid is a reading of the drawing.

**What experiment 27 added to it** (11 Oct 2026; [working page](remotefox_analyza_spojeni_dokumentu.md#experiment-27-seven-regularities-of-the-text-sought-on-the-wheel-and-four-procedures-for-how-to-use-the-aid), hypothesis 12 and procedure 4):

- **Two positions of the inner wheel a quarter of the row apart.** The beak with which the third ring ends, under sign 169 at the top (64°, from [experiment 15](remotefox_analyza_spojeni_dokumentu.md#experiment-15-the-second-position-of-the-third-ring)) and under sign 169 on the right (157°). In the first, on the rays of sign 171 stand one under another words with the opposite gallows (`okey` above `otey`, `otey` above `dkedar`, `okeey` above `chety`), in the second with the same (`otey` above `otey`, `okeey` above `lkeeol`).
- **At 157° the start of the third ring lies under its twin in the first** (`daiin otey` under `daiir otey`) and marks under marks. The start line of the inner wheel then stands by the group `s y` of the first ring (the slanting stroke of the third ring under its `s`, `y` two degrees further), and line f66r.50 has `y` at the margin. Along the rays of that position the line carries in its place three whole words of nine, the first three; the sixth and seventh word (`shddy`, `ypches`) keep to the third place from the line, where above `ofchey` stands `dshdy`.
- **By count no position stands out this time either.** Four agents turned the inner wheel each with its own table (sign of a line, seam, words with `e` above words with `a`, word endings) and the best position was never better than with the wheel with items dealt anew. The proposed positions (drawn, 64°, 107.8° and 157°) exclude each other. Recomputation: with the items of the third ring dealt anew, "the opposite sign and a quarter of the row further the same" comes out at some sign of the row in 31 dealings of 300.
- **A sign at the margin of the folio as a place goes without turning:** at 7 lines of f66r (57, 58, 67, 69, 75, 76, 79) the word of the line stands on the wheel as drawn, under some copy of its sign. The blocks thus do not read the wheel in one setting: `rary` wants the inner wheel at 157°, `dary`, `qotesy` and `ykaly` read it as drawn.

In detail: experiments 18 to 20 on the [working page](remotefox_analyza_spojeni_dokumentu.md#the-wheel-is-a-decryption-aid-how-to-use-it).

**Files:** `scripts/archive/analysis/f57v_two_wheels.py`, `data/results/2026-10-10_f57v_two_wheels/f57v_two_wheels_run.txt`, `scripts/figures/f66r_corner_drawing_figure.py`, `data/results/2026-10-10_f66r_corner_drawing_figure/f66r_corner_drawing_figure_run.txt`, `scripts/archive/analysis/f57v_empty_bands.py`, `data/results/2026-10-10_f57v_empty_bands/f57v_empty_bands_run.txt`, `scripts/archive/f57v_empty_bands_figure.py`

### Substitution rules as an inversion: what was replaced is not in the text

> ?? **RemoteFox (11 Oct 2026):** "We have those substitution rules wrong, that other thread was again looking for a generator. It looked for what is in the text, we are looking for the inversion. What was substituted is therefore no longer in the text. And they are pairs, never one sign."

What follows from it for the reading of the wheel (consequences, not measurements):

- **The reading from the section [Marks and a word as an example of the rule](#marks-and-a-word-as-an-example-of-the-rule) goes in the direction of the generator.** It says which start the text writes after which end, that is what is in the text. Experiments 26 and 27 took it as given. From every group of marks it also takes only the last mark; for the first no role was found in any of the seven readings tried.
- **In the opposite direction the rule has two sides and one of them is not in the text.** What is to be looked for is what stands on the wheel and the book does not write it.
- **What on the wheel is such** (from the sections above): the signs with which the book does not write (`v`, 169, 170, 171, 172); 24 words of the wheel that the book does not have elsewhere, and those stand by groups of marks (right before a group 12 times of 21, right after it 9 times of 21; [What the written wheel itself is](#what-the-written-wheel-itself-is), led there as a weak finding); forms with `d` and `r` before a gallows (`dkals`, `dkedar`, `rkedam`).
- **Groups of marks as we read them:** pairs `o d` (twice), `s y` (twice), `l m`, `f o`, `a r`, `v r`, `o k`, `l o`; double signs written together `vs`, `ar`, `yf`, `vo`; the triple `d o l`; and separately `sh` (twice), `k`, `x`, 172 and `v` by the start line.

#### Where on the wheel stands what the book does not write

[toggle] Explanation of the consequences above (11 Oct 2026): a picture, a list and the difference of both reading directions in one place

![The wheel on f57v: words that the book does not have elsewhere in pink, elsewhere at most five times in orange; a black arc by a word that stands right before a group of marks](images/teorie/f57v_vlastni_slova_u_znacek.jpg)

When encryption replaced one thing by another, the book has only the second; the first is not in it. A rule written on the aid has both sides. The side that was replaced we therefore recognize by its standing on the wheel and not in the book.

- **Rings 1 and 3 have 16 words that the book does not write elsewhere, and 14 of them stand right beside a group of marks.** Between two words stand only `ddal` and `dkals`.
- **Conversely: of 21 groups of marks 15 have such a word right beside them.** Without it are the `v` by the line of the first ring, `s y` of the first ring, `v r`, `k` and `sh` of the third ring and 172.

```
ring 1        okees   o d   soefchees   l m   sos okey   defo   f o   rkedam   sh   ofol
ring 3        shes    o d   okeeod      l o   lkeeol     dkedar   yf   aros   s y   chedaiin   k   chety   x   deeodal   vo   tchor
```

In those two sections the book does not write `soefchees`, `defo`, `rkedam`, `ofol`, `okeeod`, `dkedar`, `aros` or `deeodal`.

The difference between both directions in one place, `f o` `rkedam`. The reading in the direction of the generator takes from the pair only `o`, says "after `-o` before `r` the text writes nothing" and it fits it; `f` it does not use and it does not mind that the book does not write `rkedam`. The reading as an inversion starts precisely with the fact that `rkedam` (and `defo` before marks) is not in the book: it is a candidate for the form before the replacement, the pair `f o` belongs to it entirely, and the question is what the book writes in its place.

What it does not say: which side of the rule is the word and which the marks, nor what each mark does. And the finding itself is weak: words dealt anew along the ring give the same or more in 0.5 % of cases, after correction for sixteen views tried in 3.5 %, and with the division of items according to the transcription in 17.4 % ([What the written wheel itself is](#what-the-written-wheel-itself-is)).

The script `data/results/2026-10-10_kolo_jako_navod/hlavni/words_only_on_the_wheel_at_marks.py`, the output `words_only_on_the_wheel_at_marks_run.txt` in the same place.

How it could be confirmed and what is counted about the sign `x` in the book: [write-up among the experiments](remotefox_analyza_kola_pokusy.md#rules-as-an-inversion-how-to-confirm-it-and-the-sign-x-in-the-book).

## Cipher theory

### Use of `x`

> ?? **RemoteFox, question:** Why is `x` so rare in the ciphertext?
>
> Otherwise: If this is a cipher, what does it tell us about the cipher that `x` is so rare in the text?

## Folio opposite the wheel: f66r

![Folio f66r, the second half of the sheet with the wheel](images/teorie/f66r_sken.jpg)

Far on the left a column of words, beside it a column of individual signs (one before every line), on the right ordinary text.

![Folio f66r with the reading in Latin letters above every word](images/teorie/f66r_sken_s_prepisem.jpg)

The same folio with the reading in Latin letters: words in blue, individual signs in red, signs written by a number in violet, as in the pictures of the wheel. Above a word of the column stands its reading, by a sign of the column to the left of it, in the text above every word. The text is read the way RemoteFox read it himself from the paper ([transcription and how it differs from the ZL transcription](remotefox_f66r_alt_prepis.md)), and in his notation: a bench and a gallows in a bench in round parentheses, an uncertain reading in curly ones, a comma is an uncertain space, `|p|` is a tall letter at the start of a paragraph. The label by the drawing at the bottom is not in his transcription and is from the ZL transcription: `otcheo,daiin chty ykees,chem`. Where each word stands on a line was looked for by a script from the ink and I went through it by eye; part of the lines is faded, so a label can in places stand a bit beside the middle of the word.

**The folio that is from one piece of parchment with the wheel has along its margin a column of individual signs, and that column uses signs from the wheel, including two that are otherwise not in the whole book.**

### Transcription of the folio and what stands on it

[toggle] Details: the transcription of the folio as RemoteFox read it from the paper, and what stands on the folio

The transcription of the folio as RemoteFox read it himself from the paper (11 Oct 2026). A row of the table is a line of the folio: its number, the word of the column of words, the sign of the column of signs and the words of the text, each in its own cell. A row without a number is a sign of the column of signs by which no text stands. The whole transcription with RemoteFox's notes is the document [papir_prepis.txt](papir_prepis.txt); how it is written and how it differs from the ZL transcription is on the page [f66r: transcription from paper](remotefox_f66r_alt_prepis.md). The label by the drawing at the bottom is not in it.

| line | word | sign | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `rary` | `y` | `\|p\|daiin` | `oteedy` | `op(ch)edy` | `(ch)ap` | `(ch)ef(ch)y` | `(sh)ddy` | `yp(ch)es` | `(ch)olp(ch)d` | `okedals` |  |  |
| 2 |  | `o` | `sair` | `(sh)ekey` | `qokeedar` | `okal` | `okedy` | `qokeedy` | `qokal` | `okedy` | `qok(sh)d` |  |  |
| 3 | `sals` | `s` | `yk(sh)edy` | `(ch)ady` | `(cth)dy` | `qokees` | `(ch)eeo` | `ok(ch)ody` | `(ch)ekeey` | `(ch)edy` | `(ch)(ckh)y` |  |  |
| 4 |  | `(sh)` | `(sh)dy` | `qotedy` | `(ch)dy` | `(ch)edy` | `qotedal` | `(ch)(cph)eor` | `ykady` | `dar` | `qotey` | `k{o/a}lar` |  |
| 5 | `qor` | `y` | `qokeeody` | `qokeody` | `qokeody` | `qokar` | `(sh)eky` | `qokeeody` | `okedy` | `kodary` |  |  |  |
| 6 |  | `d` | `ykeeody` | `(ch)oekeey` | `okeody` | `(ch)ekeody` | `qokeey` | `dyky` | `(ch)(cth)o` | `rotaiin` |  |  |  |
| 7 |  | `o` | `d(sh)eol` | `okaiin` | `(sh)eodaiin` |  |  |  |  |  |  |  |  |
| 8 | `dary` | `f` | `to(cph)eey` | `dol` | `k{a/(ch)}ody` | `qokeody` | `qok(sh)y` | `qopaiin` | `dair` | `yko` | `das` | `okyd` |  |
| 9 |  | 169 | `d(sh)oldaii{r/n}` | `dalky` | `(sh)ky` | `qoky` | `(sh)ekair` | `(ch)oty` | `dar` | `ok{ee/(ch)}y` | `(sh)dy` | `ykol` |  |
| 10 | `ykeol` | `x` | `qo(ch)eky` | `(sh)(cth)y` | `dalal` | `(sh)edy` | `(ch)eta{r/s}` | `(sh)eod` | `(sh)okaiir` | `(ch)(ckh)ey` | `dard` |  |  |
| 11 |  | `air` | `(sh)or` | `(sh)eodal` | `(sh)oldy` | `qok(ch)edy` | `qo{p/f}(ch)y` | `qoty` | `(ch)edaiir` | `(ch)ees` | `kardy` |  |  |
| 12 | `saly` | `d` | `qok(ch)ey` | `qokaiir` | `(ch)eky` | `daly` | `daiin` | `dal(sh)edy` | `(ch)edy` | `lkarol` | `okedy` |  |  |
| 13 |  | `(sh)` | `ol` | `(ch)eeky` | `daiir` | `(ch)ky` | `axor` | `akar,(sh),y` | `daiin` |  |  |  |  |
| 14 | `salf` | `y` | `\|p\|(ch)of` | `(sh)olfosdaiin` | `qotar` | `otalor` | `f(ch)edys` | `(ch)edy` | `dar` | `odair` | `ofaram` |  |  |
| 15 |  | `f` | `dal(ch)eeeky` | `(sh)eol` | `dairody` | `(ch)ek(ch)y` | `(sh)ed` | `yke(sh)o` | `l` | `lor` | `(sh)eor` | `(ch)e{a/y}l` |  |
| 16 | `fary` | `f` | `dor(sh)edy` | `okar` | `(sh)edy` | `k(ch)eody` | `(ch)xar` | `daly` | `f(ch)dar` | `(ch)eor,aly` | `ry` |  |  |
| 17 |  | `y` | `(sh)or` | `(sh)(ckh)eody` | `dal,(sh)edy` | `qokor` | `al` | `(sh)es` |  |  |  |  |  |
|  |  | `o` |  |  |  |  |  |  |  |  |  |  |  |
| 18 | `qotesy` | `d` | `\|p\|(sh)eody` | `(cfh)ol` | `(sh)ofol` | `okeody` | `qokaldy` | `ytarody` | `(sh)edy` | `(sh)edy` | `dai{r/s}` |  |  |
| 19 |  | `s` | `sair,ol` | `daiin` | `daiin` | `dal` | `dol` | `(ch)eody` | `dairaly` | `dairal` | `dolar(sh)ydor` |  |  |
| 20 | `ykaly` | `f` | `to(sh)eo` | `qokaldy` | `oky` | `ol` | `k(ch)eeky` | `qoky` | `dary` | `okees` | `oly` |  |  |
| 21 |  | `e` | `todeeey` | `keody` | `(ch)dy` | `keody` | `(sh)edy` | `(sh)ekeefy` | `(ch)dy` | `(sh)eol` | `(sh)ol` | `kedy` | `daly` |
| 22 |  | 172 | `{r/s}aiir` | `(ch)eol` | `kal` | `(sh)eody` | `(ch)(cth)edy` | `dal` | `(sh)ol` | `qokeody` | `(ch)ody` | `ke(ch)ody` |  |
| 23 | `doly` | `x` | `s(sh)edy` | `oteedy` | `ykeeody` | `(sh)eo(cth)y` | `ol,ld` | `l(sh)edy` | `(ch)okeey` | `(ch)ekey` | `(ch)ey` |  |  |
| 24 |  | `t` | `y(sh)eeod` | `qoteeod` | `qotol,qoky` | `(ch)(ckh)edy` | `(sh)ey` | `d(ch)eol` | `(ch)eky` | `(ch)eo` | `dor` |  |  |
|  |  | `o` |  |  |  |  |  |  |  |  |  |  |  |
| 25 | `saiin` | 195 | `ydaiin` | `(sh)edy` | `ot(ch)edy` | `oteo(ch)ey` | `tol(ch)edy` | `l(sh)eody` | `qoky,daiin` | `otam` |  |  |  |
| 26 |  | `l` | `t(ch)eo` | `(sh)eor` | `oteody` | `lp(ch)ees,ol,ar` | `alkey` | `otey` | `lt(sh)oly` | `(sh)e(cth)y` | `rol` |  |  |
| 27 | `qokal` | `r` | `daiin` | `(sh)eol` | `qo(cth)edy` | `qokedy` | `l(ch)ey` | `qokaly` | `(sh)(cth)y` | `qotal` | `ot(ch)dy` |  |  |
| 28 |  | `t` | `qokey` | `ar` | `olkeol` | `qokal` | `(ch)eoky` | `yk(ch)dy` | `(ch)ody` | `(sh)eody` | `qoky` | `ldy` |  |
| 29 | `qolsa` | `o` | `dor` | `aiin` | `(sh)eeol` | `l(sh)edy` | `l(ch)edy` | `(ch)eedy` | `(sh)ekol` | `dalol` | `lodaiin` |  |  |
| 30 |  | `x` | `(sh)eol` | `oteey` | `ldaiin` | `okal(ch)edy` | `p(ch)edy` | `kody` | `qot(ch)edy` | `(cph)edy` |  |  |  |
| 31 | `raral` | `p` | `daiin` | `(sh)ey` | `qoteoly` | `raiin` | `(sh)eedy` | `(sh)(cth)y` | `lkeol` | `qokol` | `dkar` |  |  |
| 32 |  | `d` | `l(ch)ey` | `lkeedy` | `(ch)ety` | `(sh)ekaly` | `(sh)(ckh)ar` |  |  |  |  |  |  |

#### What stands on it

1. The wheel is on folio f57. That folio is one half of a folded sheet. The other half of the same sheet is folio f66.
2. On f66 along the left margin is written a column of 34 separate signs, one under another. No words, only signs: `y o s sh y d o f 169 x air d sh y f f y o d s f e 172 x t o 195 l r t o x p d`. 27 of them are signs of the row of seventeen from the wheel (from 2 Nov 2026 with the provisional `s?` in the twelfth place two more).
3. Two of those signs are the signs 169 and 172, that is two of those four that are otherwise nowhere in the whole manuscript. Outside the wheel they exist only here.
4. And they do not stand there randomly. Above 169 stands `f` and above 172 stands `e`, exactly as in the row on the wheel, where the order is `… f 169 …` (ninth and tenth place) and `… e 172` (sixteenth and seventeenth); the sign by line f66r.70 is read `c` by the transcription, we from 11 Oct 2026 `e`, the same as the sixteenth place of the row ([box](remotefox_abeceda.md#gallows-in-a-bench-as-a-compound)). Whoever wrote that column had the row from the wheel before him or in his head. At both places the authors of the transcription already have a note "compare f57v".
5. Beside the column of signs there is on f66 also a column of fifteen words: `rary`, `sals` (the transcription hesitates between `rals` and `sals`; on the scan we read `sals`), `qor`, `dary`, `ykeol`, `saly`, `salf`, `fary`, `qotesy`, `ykaly`, `doly`, `saiin`, `qokal`, `qolsa`, `raral`. The sixth of them is `saly`. With the same word starts after the mark `v` the outer ring of the wheel; the transcription divides it there with an uncertain space (`sal,y`) and the scribe wrote it spread out ([gaps](#rings-1-and-3-rewrite-rules)). In the whole manuscript `saly` stands five times: on the wheel, here and three times in the text of other folios (f73v.22, f80v.7, f116r.3). `salf` right under it is in the book only here.
6. In the text on f66 also stands `dairal`, that solitary word outside the wheel. In the whole book it is only five times.

Those two folios thus belong together not only by the parchment but also by the content: f66 looks like a place where the signs from the wheel are used.

### Inscription in Latin letters by the drawing of two wheels on f66r: `u en mue clef`

> ?? **RemoteFox, hypothesis (12 Oct 2026):** In the lower left corner of folio f66r lies a figure and beside it is a sketch of two parts of an encryption wheel. Above the sketch stands an inscription in the Voynich script, from it an arrow leads down and under the arrow is an inscription in Latin letters, only it is hard to read. There is nothing about widows there. **Reading: `u en mue clef`,** Old French roughly "where in it the key changes". Certain is `mue clef`, "change the key" or "changes the key"; the first word is open. **What is under the circles need not be a vessel:** it can simply be a stump or a block onto which those two encryption discs are pinned. And it is striking how well the perspective is on it.

![At the top the lower left corner of folio f66r: an inscription in the Voynich script, under its start an arrow down, under it three words in Latin letters, beside two circles, a vessel and a lying figure. At the bottom those three words separately, enlarged six times with raised contrast](images/teorie/f66r_roh_napis.jpg)

What is on the scan:

- **The inscription in the Voynich script** is read by the transcription `otcheo,daiin chty ykees,chem` (the last word it writes `cheg`; `g` is `m`). It has two parts: on the left above the circles `otcheo`, `daiin`, `chty`, on the right above the figure `ykees`, `chem`.
- **Under the start of the left part stands a sign:** a little roof and from its tip a stroke down. RemoteFox reads it as an arrow down, not as a letter. In shape it is the little roof `v` from the wheel, reversed and with a little foot.
- **Under the arrow are three words in Latin letters,** that is as many as the left part of the inscription above them has. Beside them two unequal circles and under them a cylinder ([The wheel as two wheels of two bands each](#the-wheel-as-two-wheels-of-two-bands-each)).
- **The cylinder is as wide as the larger circle** and is the only thing in the corner drawn obliquely: an ellipse at the top, straight sides, a rounded bottom. The circles are drawn frontally and the figure is flat. Read as an exploded sketch they are a small disc, a large disc and a pedestal on which the large one sits exactly. A pin in the middle of the upper surface is not drawn, and an ellipse at the top is also used by the book to draw the vessels in the pharmaceutical section, so the perspective by itself does not decide between a block and a vessel.

The words letter by letter (RemoteFox's reading from the colour print and mine from crops of the scan):

| word | what is visible | readings that were discussed | we take |
|---|---|---|---|
| 1. | a large shape with a belly at the bottom left and a tall stroke, then `a` or `e`, then two strokes (`n`, or `u`) | `jen`, `aen`, `alen`, `uen`, `clen`, `aien`, and the same with `u` at the end; from the crop also `dan` and `len` | open; provisionally `u en` |
| 2. | `m` certain, then probably `u` or `v`, the last sign is a closed shape with a crossbar | `mvo`, `muo`, `mus`, `mua`, `mue` | `mue` |
| 3. | an extended start (a belly and a long slanting stroke), then `e`, then a vertical stroke with a little flag at the top right | `glep`, `glef`, `clef`, `clep`; from the crop also `del` | `clef` |

What those words mean in Old French (from memory, without a dictionary):

- **`clef`** is key.
- **`mue`** is a form of the verb `muer`, to change (from Latin `mutare`): "changes" or "change".
- **`u`** is in Anglo-Norman "where" or "or", **`en`** "in" or "of it". `u en mue clef` would be "where in it the key changes". Grammatically cleaner in place of the first word would be `l'en` ("one changes the key", an older form of `l'on`) or `j'en` ("I change the key of it"); they are not among the readings from the print.

What does not fit:

- **The sentence stands on three disputed letters at once:** the last sign of the second word (`e` against `o` and `s`), the first and last sign of the third (`c` against `g` and `d`, `f` against `p` and `l`). Each we read in at least two ways, and we tuned the readings until a sentence came out that fits the drawing.
- **We do not have the first word.** None of the readings from the print is by itself an Old French word; `u en` are two words and hold only loosely.
- **Elsewhere the inscription is read as German:** on the forum voynich.ninja most often `den mus del` or `y den mus del`, with interpretations from porridge to a widow's portion of provisions ([thread](https://www.voynich.ninja/printthread.php?tid=83)). The second word as `mus` fits the shape equally well as `mue`.
- **The scan is small:** a letter on it has about twenty points.

What would decide:

1. A larger scan of the corner (the Beinecke library has the folio in higher resolution) and on it the first and last sign of each word.
2. A blind reading by somebody who does not know what is supposed to come out.
3. A dictionary of Old French: `muer` with an object without an article, `u` and `en` before the verb.
4. Whether the three words in Latin letters correspond to the three Voynich words above them (`otcheo`, `daiin`, `chty`): it would be the only place in the book where a cipher and its reading stand together.

The picture script `scripts/figures/f66r_corner_words_figure.py`, the output `data/results/2026-10-12_f66r_corner_words_figure/f66r_corner_words_figure_run.txt`.

### Column words turned

[toggle] Picture: fifteen words of the column, each as it stands, mirrored, upside down and upside down mirrored

![Fifteen words of the left column of folio f66r cut out of the scan, each four times: as it stands, mirrored, upside down and upside down mirrored](images/teorie/f66r_slova_otocena.jpg)

Fifteen words of the left column from top to bottom, each cut out of the scan and four times side by side: as it stands, mirrored, upside down and upside down mirrored (that is turned by half a circle). The word turns by itself and stays in its line. In the first lines the start of a sign from the second column is visible on the right edge of the crop.

The script `scripts/figures/f66r_column_words_turned_figure.py`, the output `data/results/2026-10-12_f66r_column_words_turned_figure/f66r_column_words_turned_figure_run.txt`.

### The column of words follows the fourth ring

> ?? **RemoteFox, hypothesis:** On the left is some word, to the right of it two or three variants. Somehow it must match onto the wheel. Maybe it is "set one wheel so that `y` and `o` are lined up on it"; what `rary` is then, I don't know, maybe the alternation of quadrants. Maybe they are parts of those words.

[toggle] Details: the column of words laid on the fourth ring, what fits and what does not

Everything that stands in the row on the wheel I shifted against everything that stands in the row on the folio. This fits best: the fifteen words of the column against the fifteen items of the fourth ring in succession, read counterclockwise.

![The words of the column of f66r cut out of the scan beside the items of the fourth ring of the wheel on which they come out](images/teorie/f66r_slova_proti_prstenci4.jpg)

![The wheel on f57v with the fifteen items of the fourth ring on which the column of words of f66r comes out](images/teorie/f57v_kolo_sloupec_slov.jpg)

- **Eight words of fifteen start or end with the item on which it came out** (green), and `saiin` lies on the only word of that section, `aiin`. `qotesy` has its item `e` inside, which is not counted. Forwards five words fit, as many as chance gives.
- **It is the section right after the start of the fourth ring,** read backwards: the first word of the column lies furthest from the start.
- **After the check it is not a finding.** The same search finds an equally rare agreement on 6 random folios of a hundred (19 of 300). And two of the eight agreements (`rary` on `r`, `salf` on `s`) stand on the same hook being read once `r` and once `s`; on the wheel it is one shape (picture below). Four readers who got the hooks shuffled among other signs and did not know where each came from read them all as one shape ([sheet](images/teorie/f57v_hacky_naslepo.jpg), I79). With one reading, whether `r` or `s`, seven words fit, and that many the search commonly finds on a random folio.
- **Three words look composed like the examples in the third ring** (a sign of the fourth ring in front, the middle, a sign beside the word on the folio at the back), but it is chosen after inspection, by chance it comes out in 4 % and `rary` and `salf` share that disputed hook. It comes out the same whether the signs are assigned to the words by the height on the scan or by [RemoteFox's transcription from the paper](remotefox_f66r_alt_prepis.md) (the two assignments differ for ten words of fifteen).

| word | sign of the 4th ring | middle | sign beside the word |
|---|---|---|---|
| `rary` | `r` | `ar` | `y` |
| `fary` | `f` | `ar` | `y` |
| `salf` | `s` | `al` | `f` |

![Signs of the wheel that the transcription reads r or s: the fourth ring, the row and the marks of rings 1 and 3](images/teorie/f57v_hacky_r_s.jpg)

The five hooks of the fourth ring (323°, 24°, 70°, 137°, 282°) are one shape, whether the transcription reads them `r` or `s`, and the `r` in the row have the same. The row itself, however, has two shapes: a "question mark" in the fourth place and a "two" in the twelfth (E22), and the twelfth RemoteFox does not take for `r` ([Where we read the wheel differently from the transcription](#where-we-read-the-wheel-differently-from-the-transcription)); from 2 Nov 2026 we read it provisionally `s?`.

- **What did not come out:** the signs beside the word are not what stands on the wheel by its item on the same ray (with both assignments of signs to words), the order of signs in the column is not the order of any ring, and the rotation of the row at which the sign would stand above the item is different for every sign.

Recomputed on 12 Oct 2026 with today's reading of the wheel (`e` in the sixteenth place and in the fourth ring, `m` instead of `g`, `y` in the fourth ring). Numbers and limits: [write-up](remotefox_analyza_kola_pokusy.md#do-the-columns-of-folio-f66r-follow-some-ring-of-the-wheel), I70.

### Numbered signs on the folio and on the wheel

![Sign 169 with its v in four quadrants of the row, two tiny signs of the third ring, a sign from the column of f66r and sign 170](images/teorie/f57v_f66r_znak_169.jpg)

- **`169v` are two signs side by side** (RemoteFox). In the row it is each time a little bar with a foot, a loop and on the right a little roof `v`. On the folio 169 stands without `v`, in the third ring both parts stand in reversed order.
- **In the third ring 169 is also present:** the place that the transcription reads `vo` is `v` and the loop from 169, mirrored against the row and directly under its `169v`.
- **The column of signs on the folio has special signs of the wheel:** 169 and 172 stand in the row and outside it only in the third ring and here; `sh` as a standalone sign is on the wheel only in the first and third ring and here it stands twice, by `sals` and `saly`. 170 and 171 are in the fourth ring and are not here. Whether the column takes from the row or from the rings cannot be decided from this.
- **Sign 195 in the column is according to RemoteFox 172** (the same fork, paler). The sign led as 169 has a dot like 170; open.
- **Both numbered signs have in the column `x` after them:** `f 169 x` and `f e 172 x`. The column does not have `v` even once.

In detail: [write-up](remotefox_analyza_kola_pokusy.md#what-stands-in-the-column-of-signs-on-f66r-and-where-on-the-wheel-does-it-come-from), I71.

### Column words linked to the wheel

[toggle] Picture and what is in it: words of the column joined by lines to places of the wheel

![The wheel f57v on the left and folio f66r on the right; each word of the left column of the folio is joined by a line to the place of the wheel that is nearest to it](images/teorie/f66r_slova_cary_na_kolo.jpg)

The wheel on the left, the folio on the right, as the two halves of the sheet lie. From every word of the left column of the folio a line leads to the place of the wheel nearest to it ([theory 22](remotefox_analyza_spojeni_dokumentu.md#theory-22-the-column-words-and-the-wheel)); words with the same place have the same colour. A strong line: the word is on the wheel whole. A thin one: it differs by a letter. A dashed one: fits by two thirds. A dotted one: the place was near only on the reading until 2 Nov 2026. Words underlaid in grey have nothing near on the wheel.

- **Two triples of words a letter apart lead each to one place:** `sals`, `saly` and `salf` to `saly` at the start of the first ring, `rary`, `dary` and `fary` to `y` `dar` in the fourth.
- **Whole on the wheel are three words:** `saly` and `saiin` stand in the first ring right beside each other, on both sides of the start line; `dary` only as two items in the opposite order.
- **`qotesy` has two lines,** because `otey` stands in both the first and third ring.
- **From 2 Nov 2026** `y` `dar` `y` is `d` `as` and `o` `r?` is `o` `s?`. The lines of `rary`, `dary`, `fary` and `qor` thereby lose what they stood on, and the picture draws them dotted; I did not look for another place for them. `dary` is no longer whole on the wheel: exactly stand only `saly` and `saiin`. The points above and [theory 22](remotefox_analyza_spojeni_dokumentu.md#theory-22-the-column-words-and-the-wheel) are from the reading until then.
- **Without a line remained `ykaly`, `qolsa` and `raral`.**
- **The lines are a table in the script, not a measurement.** It can be rewritten by hand (`LINKS` in `scripts/figures/f66r_wheel_lines.py`) and the picture is redrawn. What is nearest to which word and how much it weighs against chance is measured separately ([write-up](remotefox_analyza_kola_pokusy.md#are-the-words-of-the-f66r-column-closer-to-what-is-written-on-the-wheel-than-equally-rare-words-of-the-book), I84): outside those two triples and `saiin` the column is not nearer to the wheel. Recomputed on 12 Oct 2026 with today's reading of the wheel; the lines and the conclusion came out the same.

### Column words in parts

[toggle] Picture and what is in it: parts of words and where they stand on the wheel

![The wheel f57v on the left and folio f66r on the right; words of the left column divided into parts and each part joined by a line to the place of the wheel where it stands](images/teorie/f66r_casti_slov_cary_na_kolo.jpg)

The same without a manual table: a word is divided by the rules of the project and the line leads from a part to the place where that part literally stands on the wheel. First a cut of fused words from the corpus (`rary` = `r` + `ary`, `sals` = `sal` + `s`, `salf` = `sal` + `f`, `qolsa` = `qol` + `sa`, `raral` = `rar` + `al`; the other ten words the corpus does not divide), then every piece into a start, a core and an ending. The parts are written under the word.

- **Whole on the wheel stand two words:** `saly` and `saiin` (in black).
- **Of the parts of two or more signs stand on the wheel by themselves three:** `ar` (from `rary`, `dary` and `raral`) in three places, `ol` (from `ykeol` and `doly`) as `o` `l` in the first ring, `aiin` (from `saiin`) in the third and fourth.
- **`qo` is on the wheel only inside `qokar`,** the only word of the wheel with `q`; all four words in `qo-` lead to it (dashed).
- **`al`, `ke`, `kal`, `far` and `tes` do not stand on the wheel by themselves** (grey). `al` and `ke` are inside fifteen and twelve words of the wheel, `kal` in four, `far` and `tes` nowhere.
- **Individual signs are without lines** (blue): each is on the wheel a mark in one to eight places, there would be 119 lines (until 2 Nov 2026 114: `s` and `d` were added one each and `r` was removed) and they would say nothing.
- **Against the picture above the lines "a letter beside" and `dary` as `y` `dar` disappeared:** here only a word or part that stands literally on the wheel is taken.

The row of seventeen is not counted, it is the alphabet. The boundaries of parts on the folio are an estimate by the number of signs. The script `scripts/figures/f66r_wheel_parts.py`, the places of all parts and individual signs in the output `data/results/2026-10-08_f66r_wheel_parts/f66r_wheel_parts_run.txt`. Recomputed on 12 Oct 2026 with today's reading of the wheel; it came out the same.

### What is not verified

It is a first reading of the transcription, none of it is measured against chance and I did not go through the scan sign by sign. According to the header of the transcription the side with the wheel was written by hand 1 and the whole folio f66 by hand 5; that too is only from the transcription. A detailed analysis is in the plan ([What next](TODO.md), item 11).

## Folio f49v: the column before the lines and the row of five in it

The third place in the book where something like a key stands: [scan f49v](data/scans/f49v.jpg). A folio of the herbal, hand 1, so the same hand that wrote the wheel. Before each of the 26 lines stands on the left margin one sign, and beside five of them pale Arabic numerals 1 to 5.

![Folio f49v](images/teorie/f49v_sken.jpg)

The same folio with the reading in Latin letters: the sign of the column to the left of it in red, signs written by a number in violet, in the text above every word in blue, as in the pictures of the wheel and folio f66r. The numerals 1 to 5 at the margin are not labelled, they are visible beside the second to sixth sign (`o` `r` `y` `e` `140`). Three signs that the transcription writes by a number we read `r` (RemoteFox, 12 Oct 2026): 192 and 164 in the column and 243 in the line `oaiin cheky r cho …`. Where each word stands on a line was looked for by a script from the ink in the same way as on f66r (`scripts/figures/f49v_figure.py`, the output `data/results/2026-10-11_f49v_figure/f49v_figure_run.txt`).

![Folio f49v with the reading in Latin letters at every sign of the column and above every word](images/teorie/f49v_sken_s_prepisem.jpg)

The transcription as plain text, in two columns: the sign of the column, the line of text. The number 140 is a small little arc `ɔ` for which the transcription has no letter. Where the transcription writes 192, 164 and 243, `r` stands: in the column at lines 11, 15 and 18 and as the third word of line 23. A comma is an uncertain space, a space after `dcheol` and similar is a place where the line is interrupted by a drawing.

```
f    kshor shol cphokchol chcfhhy
o    qokchy qokchod sho ckhy
r    chotchy chcthy cthey koddy
y    okeodsho chotshol dam
e    shol shodaiin qotchar
140  qotchy chokchy choky
k    chotchy chodaiin dan
s    qoteees cheo daiin,dol
p    ochor sheeod ksheo,dl
o    q'oksho,daiin shckhy,dar
r    dchol cthol daiin choky
y    ochokeey ckhey daiin dain chokag
e    qokeol,chokeeody otol kcho,s chol daiin
140  fchochor shol tchol opcheodal dchsy chotchy
r    dcho d chol chokchodaiin chokchy tchol okchokol
p    tchotchey chokeeodol rcheey otchodar dcho dchog
o    shocho oaiin sheo choty
r    qotcho cheol chol,s cho,chcthey dcheol chotchody
y    chokeo sho cheor cheokchet chor daiin,dy daiin qokg
e    oaiin chy daiin chol chaiin kshardy chokchy
140  qokeaiin cheo chor choteey kcheol dain cho daisin
d    chokaiin cho dls chariin daiin chain dy chetcho dy
y    oaiin cheky r cho rchseesy kchor sol chctho s
e    qotcheol chey chor chokaly chor,dal chaiin,d
k    chol chor ches chkalchy chokeeoky chokoran
y    ykchokeo r cheey daiin
```

### What stands on it

1. **The only column in the book where a row repeats entire.** The signs go `f o r y e ɔ`, then `k s`, then `p o r y e ɔ`, `r`, `p o r y e ɔ`, `d y e k y`: a sextet three times, the first time with `f`, the second and third with `p`. The transcription writes the `r` of the second and third sextet by the number 192 (shape "2") and the `r` between them by the number 164; RemoteFox reads all three as `r` (12 Oct 2026). Against shuffling p 0.001; the column of f66r and the marks on f76r, f75v and f69r repeat nothing ([setting marks](docs/pozorovani/znacky_nastaveni.md#verdict)).
2. **The numerals 1 to 5** stand by the second to sixth sign of the first sextet (`o r y e ɔ`). Shapes like a foliation (an open four, a five with a little flag), a stroke a quarter thinner than the column; who wrote them and when is undecided ([numerals](docs/pozorovani/cisla.md#2-digits-1-to-5), [crop](docs/pozorovani/rada_znacek.md#f49v-against-the-circle-common-shapes-yes-order-no)).
3. **With the wheel the column shares shapes, not order.** `p`/`f` (9th place of the row), `o` (1st), `r` (4th), the second shape of `r` (12th), `y` (15th), `k` (7th), `d` (3rd). The firmest link: the wheel has in the 4th and 12th place two different shapes of `r` and the column uses both and distinguishes them the same way. The order proves nothing: with what is certain, so good an agreement is given by 46 % of all orders of the sextet.
4. **The `e` of the column is the ordinary `e` of the text,** not the sign of the sixteenth place; the little arc `ɔ` (140) has no counterpart on the wheel, it is not 172 (three occurrences are three different shapes). The earlier "7 of 20,000" held only for identifications that did not survive on the scan ([write-up](docs/pozorovani/rada_znacek.md#f49v-against-the-circle-common-shapes-yes-order-no)).
5. **Not one of the four numbered signs of the wheel is here** (169 to 172); the column has its own little arc 140; 192 and 164, which the transcription leads by a number, we read `r`. On f66r there are 169 and 172. So f49v ties to the wheel only through ordinary letters.
6. **Against the column of f66r** ([table by signs](remotefox_abeceda.md#table)): both columns have `o`, `y`, `d`, `s`, `f`/`p`, `r`, `e`; f49v has in addition `k`, f66r in addition `l`, `t`, `x`, `sh`, `air`. Of the row of seventeen both lack `v`, `m`, 170 and 171.

In detail: [row of marks](docs/pozorovani/rada_znacek.md#three-places), [setting marks](docs/pozorovani/znacky_nastaveni.md), the literature on rows as keys ([f57v in the literature](docs/reserse/f57v_literatura.md)).

## Folio f76r: nine signs beside a long paragraph

The fourth place where individual signs stand before lines: [scan f76r](data/scans/f76r.jpg), the bath section, hand 2, header "text". The first paragraph has 29 lines and at nine of them stands in the left margin one sign: at lines 4, 6, 8, 11, 14, 17, 21, 24 and 29, that is after 2, 2, 3, 3, 3, 4, 3 and 5 lines. They read `s d q s o l k r s`. The lines at which they stand start `qokedy`, `qoaiin`, `qotedshedy`, `chorshedy`, `dcheedy`, `sheedy`, `soin`, `cheo`, `oteey`.

![Folio f76r](images/teorie/f76r_sken.jpg)

The whole folio with the transcription: above every word its reading (notation as with f66r), on the left in red the reading of the signs of the margin:

![Folio f76r with the transcription above every word and with the reading of the nine signs of the margin](images/teorie/f76r_sken_s_prepisem.jpg)

What we know about it: `s` is there three times, so they are not ordinal numbers, and the gaps are irregular. Six of the nine signs are in the row of seventeen on the wheel (`s d o l k r`), `q` is not on the wheel at all. The order `o l k r` does not agree with the row (`o l d r … k`) ([measurement of the columns of individual signs](docs/pozorovani/cisla.md#f76r-f75v-f69r)). Whether they are marks of sections of the paragraph, or settings like the column on f49v, is not measured; against f49v there is a difference in the hand (2 against 1) and in that here the sign is not at every line.

## What the literature says about the wheel and columns

RemoteFox's question (6 Oct 2026): "Didn't anyone notice this? It's suspicious." They noticed it from the beginning, and nobody followed it through. The whole survey with sources is in the [document](docs/reserse/f57v_literatura.md); quotes from the web went through a tool that converts pages to text, so they are not a verified transcription, D'Imperio was read directly.

- **Tiltman (lecture 1967, print 1968)** names f49v, f57v and f66r as one group of pages where signs stand individually and in rows. About f57v: the sequence "must surely have some significance"; one circle has 17 signs four times.
- **D'Imperio (1978)** leads them in the section "Linear Sequences that Look Like Keys" (f1r, f49v, f57v, f66r, f69r, f76r). f57v according to her "has been subjected to much attention by students as a possible key", and at the same time: "No consistent alphabetic or numeric order can be traced from one to the next." The name "rows that look like a key" is thus old and from the beginning without evidence.
- **Brumbaugh (1970s)** is the only one who worked with them systematically as keys (f1r, f17r, f49v, f66r, f76r and the second ring of f57v) and built from them a table of letters to numerals. He did not convince Tiltman and nobody confirmed it. We know it only from D'Imperio.
- **Stolfi (1999), after Mardle:** the differences between the four passes of the row show that `f` and `p`, `j` and `d` and the signs of the sixteenth place are variants of the same. These are the same three places that we read out of the transcription ourselves ([table](#second-ring-the-row-of-seventeen)). With f66r he noticed that **34 = 2 × 17**, and proposed to read the column as 17 pairs; and that f66r is on the same side of the same sheet as f57v (confirmed from the headers of the transcription, section above).
- **After 2000** they are written about neutrally as "key-like sequences" with the addition that nobody has proved a connection with a cipher (Zandbergen). An interpretation of the content of f57v the mainstream does not have: night hours or sundials and cardinal directions (Pelling), counting of days (J. K. Petersen), numerals or a table (Emma May Smith), an encryption disc (only on the forum, without a test).
- **The numerals 1 to 5 on f49v:** according to Reeds (1998) they resemble the hand of a foliation, according to Zandbergen (1999) they have the same ink as the column, according to Pelling (2009) they are from the 16th century. There is no agreement, just as with us from the scan.
- **A test "a row or column is a key or a setting of an aid" the survey found in no peer-reviewed work.** Only informal attempts on the forum without a result. A measurement with a planted check, such as is in this file, nobody published for those folios; and the reading "a mark is a state of the aid, not an alphabet of a key" the survey found with nobody.

Not opened remained Tiltman's original, Brumbaugh's own works and Pelling's book.

## Hypotheses to verify

A list of things that RemoteFox thinks about the wheel and that nobody has yet measured. Each has by it how it could be verified. What is verified disappears from here and is written to the relevant section above.

| no. | hypothesis | how it could be verified | status |
|---|---|---|---|
| 1 | **Rings 1 and 3 are one text and the third is read first, then the first.** It did not fit into the third, so it continues in the outer one. | The seam between the end of the third and the start of the first is a single place, it cannot be decided from it. The content remains: whether the groups of marks in the first ring relate to words of the third and conversely, and whether the pairs that stand in both (`o d`, `s y`) behave in the first as a continuation. | verified: the join holds, order undecided, "it did not fit" does not fit: [join of rings 1 and 3](#the-join-of-rings-1-and-3) |
| 2 | **`dairal` outside the circle means something like "start".** | Where the other four occurrences of the word `dairal` in the manuscript stand: whether at the start of a line, paragraph or page more often than would come out by chance. On f66r it stands in the text, not in the columns. | verified, undecided: [where `dairal` stands](#where-dairal-stands) |
| 3 | **The text of rings 1 and 3 is perhaps read from right to left.** | Divide the words of both rings into start, core and ending once forwards and once backwards and compare how many give a valid form. And the same with the groups of marks: whether backwards they fit the neighbouring words better than forwards. | verified: they are not read from right to left, neither letters nor items: [reading direction](#reading-direction) |
| 4 | **The first quadrant of the third ring is a write-up of a rewrite rule with two examples:** `o d` `okeeod` and `l o` `lkeeol`, that is `o` + `kee` + `od` and `l` + `kee` + `ol`. | Go through all groups of marks in both rings and count how many times the marks fit the edges of the word after them; against that the same marks scattered randomly among the words. Known so far: it fits precisely with these two. Open: `o d` are the last two signs of the word `okeeod` in the order as they stand, whereas `l o` are the last two signs of the word `lkeeol` reversed ([note](#note-on-hypotheses-3-and-4-one-example-fits-forwards-the-other-backwards)). | verified: the two examples are unique on the wheel, twins in the book they have only after merging `k` and `t`, elsewhere on the wheel the rule does not hold: [two examples of the rule](#two-examples-of-the-rule) |
| 5 | **Rings 1 and 3 are instructions how a seam is built,** that is how the last sign of a word determines the start of the next. | Take the pairs of marks as the pair "last sign, first sign" and look into the seam table from the text of the manuscript whether they are pairs that the text has together strikingly often or strikingly rarely. Partly tried by another route ([write-up](remotefox_analyza_kola_pokusy.md#are-the-pairs-of-marks-a-substitution-and-are-they-signs-from-word-beginnings)). | measured 10 Oct: the last mark of the group as an end and the word after it fit the seam table with 12 groups of 14; six pairs are themselves a pair from the seam, three in order and three reversed: [marks and a word as an example of the rule](#marks-and-a-word-as-an-example-of-the-rule), I90 |
| 6 | **The centre says when to use which rule.** It is divided into quadrants like the row, which is four times around. The figures point at each other and say something about the quadrants, something like "when you are here, use this part" or "in the next step this one". Some have two hands, others one. | The position can be measured and roughly fits: four inscriptions written along a ray from the centre lie at 57°, 135°, 224° and 334°, the four repetitions of the row start at 46°, 135°, 220° and 309° (difference 11°, 0°, 4° and 25°). In every sector between the rays there is one figure. The hands are described [at the centre](#hands-of-the-figures-and-the-quadrant-boundaries): the top and bottom figure have two, the left and right one, and all six hands end at the boundaries of the quadrants. What remains: whether the number of hands determines which ring is used (two hands, the second ring?), and to look whether the text of rings 1 and 3 differs from quadrant to quadrant so that it gives four sets of rules. The row itself differs between quadrants only in the ninth place (`f`, `f`, `p`, `p`). | position and hands described; the centre read as a transition graph is [at the centre](#transition-graph-of-the-centre); the rest not |
| 7 | **Transitions in the text of the same scribe can be found on the wheels.** When all starts of words, all roots and all endings are side by side, maybe rewrite rules will be visible in them and which rule moves what where on the wheel. | Run through the output of the same scribe (according to the header of the transcription the wheel was written by hand 1, folio f66r by hand 5) and make statistics of transitions: what follows what, start, root and ending inside a word and the end of a word against the start of the next. Then list all starts, all roots and all endings and lay them beside the rings of the wheel so that they can be looked at. Finally look for which rules would give those transitions and where on the wheel each rule would lead. | the base for looking is done: [transitions beside the wheel](docs/pozorovani/spojeni_prechody.md); the diagonal in the order of the row is not in them, with the fourth ring the test does not see ([write-up](remotefox_analyza_kola_pokusy.md#can-the-transitions-in-the-text-of-the-same-scribe-be-found-on-the-wheel), I74) |
| 8 | **The words of the transition graph of the centre, and ideally whole quadrants of the wheel, can be crushed by statistics.** | Take the eight inscriptions of the centre (transitions of the [graph](#transition-graph-of-the-centre)) and all items of each quadrant and look for what the quadrants and transitions differ in: starts, roots and endings of words, the stock of signs, which marks stand where; against the same items dealt randomly among the quadrants. What is already known: of the words of the centre 7 of 9 stand in the whole book only here ([words of the wheel](#words-that-are-only-here)); the reading "in this quadrant add an ending" as a whole could not be told from chance (62 words into four quadrants, a random dealing gives an equally strong pattern in 22 to 32 % of cases), only the first quadrant stands out with words in `-s` ([write-up](#two-examples-of-the-rule), a quick count without a script). | measured, nothing: the quadrants do not differ more than seven tried features bear, and the inscriptions of the centre do not resemble the words of their quadrants more than foreign ones ([write-up](remotefox_analyza_kola_pokusy.md#do-the-quadrants-of-the-wheel-differ-and-do-the-inscriptions-of-the-centre-go-with-the-quadrants-they-join), I73) |
| 9 | **Something is happening in the text of the same scribe with pairs of letters from possible rewrite rules.** | Take the pairs of marks from rings 1 and 3 (`o d`, `l o`, `s y`, `l m`, `f o`, `a r`, `v r`, `o k`, `l y` and the triple `d o l`; `l m` was in the measurement still read `l g`) and count in the text of the same scribe how they behave: how often both signs stand side by side, at the seam between two words and at the two edges of the same word, whether one alternates with the other in words with the same remainder, and whether it changes along a line or page. Against other pairs of equally frequent signs. What is already known, but only over the whole text, not by scribes: as a swap of one sign at the edge of a word the pairs do not come out ([write-up](remotefox_analyza_kola_pokusy.md#are-the-pairs-of-marks-a-substitution-and-are-they-signs-from-word-beginnings), I37); the last mark and the first sign of the word after it behave like a seam ([write-up](remotefox_analyza_kola_pokusy.md#the-last-mark-and-the-first-sign-of-the-word-after-it-belong-together), I38); the edges `o…od` and `l…ol` carry in the book the same middles ([two examples of the rule](#two-examples-of-the-rule), I68). | **weak:** pairs from the wheel stand in words side by side (`ol`, `ok`, `od`, `ar`) more often than other pairs of similar signs, in both orders; whether more with the scribe of the wheel the test does not distinguish; nothing more. A swap and dressing the test does not see at the wheel, so it says nothing about them. [write-up](remotefox_analyza_kola_pokusy.md#does-anything-happen-in-the-text-of-the-same-scribe-with-the-pairs-of-marks-from-the-wheel), I76 |
| 10 | **The inscription in Latin letters by the drawing of two wheels on f66r reads `u en mue clef`,** Old French "where in it the key changes"; the Voynich inscription above it, an arrow down and under it its reading. | A larger scan of the corner, a blind reading, a dictionary of Old French. | not verified; certain is only `m` and `u` of the second word: [chapter](#inscription-in-latin-letters-by-the-drawing-of-two-wheels-on-f66r-u-en-mue-clef) |

### Labels as the main support

> "Those labels are what convinces me of this. Labels have for the most part extra letters at the start, the same as the letters at the start of a line; my hypothesis is that it's the encryption setting. Labels are the same for different things on the pages: this means that the cipher returns the same results for different words, and conversely, for the same words on different pages the form is different. `otedy` will be once a pipe and another time a woman, but that's because the cipher has a different setting and gives the same output symbol for different things on different pages or parts."

The claim has four parts and the measurements say different things about them.

| what RemoteFox says | what is measured | how it comes out |
|---|---|---|
| labels have a letter at the start | a label with a core in `k` has `ok` in 92 %, `qok` in 2 %, a bare `k` in 6 % (D9); 53 % of zodiac labels start with `ok-` or `ot-` (I3); in the baths a label starts with `o-` in 63 %, a word inside a line in 22 %, and with a bare `ch` or `sh` in 1 % against 21.5 % (P10) | fits: a label almost always has a start |
| it is the same as the letters at the start of a line | common: a word before which nothing stands gets a start and almost does not start with a bare `ch`, `sh` (first word of a line 10 % against 27 % inside, a label in the baths 1 % against 21.5 %; A25, P10). Different: a line gets `y`, `d`, `s`, a label `o`; of the rows of the seam table the nearest to a label is "after `-s`, `-r`, `-n`" and the farthest "start of a line" ([Which place in the text a label resembles](docs/archiv/hypotezy_agenti/mechanismus.md#which-place-in-the-text-does-a-label-resemble-measured)). The corpus rule for the extra sign (a sign after which an ordinary word remains) does not hit labels more often than inside a line: 7.9 % against 7.3 %, the first word of a line 33.1 % ([write-up](../docs/archiv/EXPERIMENTY_do_2026-10-29.md#jsou-popisky-bezna-slova-s-jednim-nebo-dvema-znaky-navic-vpredu), I34) | half. Both starts belong to a word without a predecessor, but the sign is different. The rule I34 sees only the sign before a word that is common in the text, and 47 % of labels do not occur in the text at all (I2): there is nothing for it to find |
| the first sign is the encryption setting | the first letter of a label says nothing about the kind of thing: +0.005 bit, p 0.13 ([Does the first letter of a label set anything?](docs/archiv/hypotezy_agenti/mechanismus.md#does-the-first-letter-of-a-label-set-anything-measured)) | it does not test it: it is a test of frequencies. A setting that changes the meaning of the rest of the word it does not see. Whether the first sign is a key to the rest is not tried (I34). Tried on 7 Oct (I48): the first sign does not determine the end of the word (a planted rule +6.0 deviation, the manuscript +0.1) and the similarity of remainders is the construction of words |
| the same label by different things, because the cipher has different settings on different pages | the same word stands by quite different things with 75 words of 121, with words with three or more occurrences with 39 of 45; `otedy` by a figure in the zodiac, by a figure in the bath and by a pipe with water ([looked at by eye](docs/pozorovani/popisky_opakovane.md), I28). A label repeats mainly inside its page: 35 times against 17.6 with dealing; and it carries the favourite endings of its page (I29). The same plant in the herbal and in the pharmacy (40 pairs): a label does not resemble the words of the other page, rank 0.50 (I29) | fits, and it is the strongest support. It would look the same, however, if a label carried nothing. A conversion rule between pages over the ending, start or gallows was not found; a key over the whole word the test does not see ([write-up](../docs/archiv/EXPERIMENTY_do_2026-10-29.md#jsou-popisky-jmena-veci-zapsana-klicem-podle-stranky), I29) |

One place that the theory must bear: the same word stands also **on one page** by two different things (`oky` by two roots on f99r, `okeody` on f102v1, `daldy` and `dal` by two women on f75v; I28). There the setting of the page is the same. It fits only with what RemoteFox says explicitly, that the cipher returns the same results for different words, thus also with one setting. But then the condition of reading back from the formalization above ("on one setting not one word two different units") does not hold and the reader would need context or a drawing.

All measurements of labels stand on labels as they are written; the cut of fused words does not concern them, because they stand alone.

### Why more wheels do not suffice and what the frequent forms say

A conversation of 6 Oct 2026. RemoteFox asked where the hole in the layman's reasoning is, and then reversed the reasoning. His words:

> "Why wouldn't that machine with different wheels, which generates a different ciphertext for the same cleartext depending on the setting of the sign or the sheet, mix up meanings so that it looks like words next to each other are unrelated? Something with little wheels is terribly practical, you don't have to write anything on paper in between, you just twiddle something with the little wheels and always transcribe a syllable or something like that, read the output off the little wheels, convert it by the rules you have."

> "Don't assume those people knew what they were doing with encryption; nobody at that time knew what they were doing, there was no theory and no mathematics of chance. They simply fucked it up and some things are in there too often, which you typically don't want in a cipher. OK, our advantage, if we are able to derive from it what they fucked up and why. Maybe they didn't use it very cleverly, maybe those wheels were badly set, maybe they reset them everywhere to default and only turned the page wheel by a very small number, like even, odd, by one, by two to the right, instead of an honest rotation by something else."

> "I guarantee you that nobody did any advanced mathematics, nobody did any big table lookups. If there was a table, then a simple transposition in the style 'when I turn the wheel like this and this figure points with its hands here, I write this instead of this, otherwise this'. Five random scribes, different people, different age, education, cognitive abilities, were able to follow maybe five steps somewhere by candles in the damp, while writing at a little table."

#### Where the reasoning holds

A machine with a state hides the order of speech, and it is measured: two discs that turn a bit after every word have word linkage 0.003 (manuscript 0.005; machine M7 B), and a table turned by the last sign of the word pulls the link of neighbouring forms to a third (I36). Three small discs suffice for it even without anything complicated: the last sign of the word (about 5 values) × the sign of the line (about 6) × the sheet (about 50) is 1,500 combinations over 35 thousand words, and no test of order then has enough words in one combination.

#### What no complexity of state hides

How often which form is written. The frequency of a form is an average over all settings; the more thoroughly the discs mix, the flatter it is. Thorough mixing and a few very frequent forms do not go together. The manuscript has a few very frequent forms, so the aid, however many discs it had, actually mixed little. In RemoteFox's reversed reading this is the place where they fucked it up, and thus the place through which one can get in.

#### Observations that belong to it

All were already in the project; new is reading them as traces of how the aid was handled.

| observation | numbers | what it would say about the aid |
|---|---|---|
| about a percent of the settings is used | a word of ten places would have 77,760 to 116,640 settings, in the text there are 935 to 1,317 (A13) | the aid sits almost all the time in a few positions |
| the number of `e` looks like a counter that mostly stands at zero | none 65.8 %, one 22.1 %, two 11.2 %, three 0.9 % (A14) | a default position and small steps from it |
| three cores make almost half of the words | `k` 22.4 %, empty 10.9 %, `ch` 10.7 % (form B; C6) | many inputs fall on the same field |
| the row on the wheel is four times the same | 17 signs × 4 (I7) | a turn by a quarter of the circle changes nothing in that ring |
| under the seventeen marks stand few different things | in the other rings 10 to 13, 7 to 9 and 6 to 11 different things (I32) | more positions give the same output. So far we read it as "the wheel does not have enough room to be a key"; in this reading it is that error from which frequent forms fall out and the same form for different things. **Careful, it does not follow from the picture:** the items in the rings hardly repeat (44 different of 54, 29 of 31), a word is only wider than a mark ([what repeats on the wheel](#rings-2-and-4-signs)) |
| the marks by words are from the start of the row | 75 % of the marks by words are from the row of seventeen and of them 83 % from its first seven places (I31); seven places of seventeen is 41 % | the wheel was turned only a bit from the start. It stands on twenty to thirty items |
| the sheet moves only small things | with the sheet the number of `e` before `y` changes most (9.2 % of own uncertainty), `a` or `o` before `l`/`r` (6.4 %), `q` before `o` (5.1 %); word length 1.3 % (H9). The order of popularity of the rear pieces between sheets holds at 0.68 to 0.75, a rotated disc gives 0.07; words that cluster on sheets have in 91 % the same ending (H4) | the page wheel does not move the core, or it turns so little that a sibling of the same form comes out: "by one, by two to the right" |
| the state has one link and at the end of a line returns to rest | a word two further around zero (F16, F17), across the end of the line nothing (E1) | "reset to default"; five steps by a candle, no state that would drag on |

#### What we compose from it: merging and state

An interpretation, not a measurement. The aid is weak: a short state, few positions, the sheet turns small things. Such a weak machine should, however, let the order of speech through, and the manuscript does not let it through. The simplest starting point is RemoteFox's sentence about labels: the cipher returns the same result for different words. When the aid pours a large part of the inputs into a few fields, one error explains three things: frequent forms, a weak link of neighbours and the same label by different things. The price: such a text cannot be read back unambiguously even by one who has the aid; it is read with context or with a drawing. A reservation from the measurement: merging alone does not hide the order. With abbreviations of headwords, which merge too, there remained in the cores 0.047 bit against at most 0.003 in the manuscript. It would have to be merging and state together. A machine with merging and state could be built; measuring it with statistics of the shape of the text has not been done since 19 Oct 2026.

### The cipher is not inefficient

> "That cipher is not inefficient. It is not that for a cleartext sign it generates a word. Rather for a syllable it generates another syllable, or at most one word. What leads me to it are those labels; they are not very long. For them to still convey something, it must be a cipher that does not add much wrapping. With ordinary sentences it could get lost, because you for example split the output words into several smaller ones and that's OK, but not here. Alternatively the labels could be numbers that are then referred to somewhere inside? Then they could probably still be short; just an idea, low priority." (RemoteFox, 6 Oct 2026)

- **Labels are short:** 87 % of them are one word (I1); a label in the baths has 5.30 signs, a word of the text 4.44 (P10).
- **A written word carries as much as a word of the text:** 8.9 bits, words of languages 8.3 to 11.3 (C1), and the vocabulary of the manuscript as written corresponds word for word to the text, not syllable per word ([write-up](../docs/archiv/EXPERIMENTY_do_2026-10-29.md#jak-by-dva-male-kotouce-daly-slovnik-rukopisu)). The unit "a word or a short group of syllables per written word" fits that.
- **What it removes from the hypothesis:** ciphers where a written word carries one letter (a table letter to word, a verbose cipher of the Naibbe type, a sparse message in filler). A one-word label would carry one letter in them and convey nothing. Those forms are thus outside the wheel theory however they turn out; the cracker of the "letter to word" table (F27) does not decide about it.
- **What it does with merging:** a short label and merging go together. A label then says a class of things, not a thing, and what exactly is shown by the drawing beside it.
- **Labels as numbers referred to inside** (low priority). What there is on it: zodiac labels are not a uniformly written numerical series (I18), neighbouring words do not count (F19), in one ring labels repeat (`okaly` three times on f72r2; I15), and of the words of labels exactly 8 % stand once in the text (I11). A one-to-one reference would expect the last two numbers differently. It is not tried directly.

### What is still open in the hypothesis

A list of holes from the conversation of 6 Oct 2026, from the one that decides most. RemoteFox: "I have a feeling we are close to a good hypothesis, it just needs to be worked out and made concrete."

1. **The unit of input: a syllable, or a word.** The bits fit both according to the form of the text: a written word carries as much as a word of a language, the unit after the last division as much as a syllable ([table](docs/pozorovani/bucket_korpus.md#how-much-one-unit-carries-by-form-of-the-text)). It decides which machine is built; the [bucket corpus](docs/pozorovani/bucket_korpus.md#bucket-corpus-the-assignment-and-what-came-out) will help.
2. **How far into the word the state reaches.** It is visible at the edges: the start goes after the end of the previous word, the ending after the sheet. If the aid mixes meaning, it must reach into the core too. One number says that it reaches weakly: the end of the previous word knows about the core of the next word 0.067 bit in form A and 0.117 in form B, in B the same as about its start (0.116); after the cautious cut 0.138 and 0.154 (D19). The core carries 3.7 to 4.6 bits, so it is a few percent: little was mixed.
3. **Where the merging comes from.** Three candidates that do not exclude each other: the input is trimmed before writing (the start of the word or the first syllable, so different words with the same start come out the same); the wheel has the same under several positions; and positions that are hardly used. An unanswered question to RemoteFox, who wrote secret alphabets by hand: when one abbreviates from the head and quickly, does one take the start of the word, or its skeleton?
4. **Who read it.** With merging the text cannot be read without context. Either it was an aid for one who knew the content, or the reading was replaced by drawings.
5. **What the column `p o r y e ɔ` is:** a schedule of settings by lines, or another notation of what elsewhere is carried by the sign at the first word ([section](#folio-f49v-the-column-before-the-lines-and-the-row-of-five-in-it)).
6. **What does not belong in the hypothesis.** Rearranging words: according to RemoteFox it wants an intermediate step on paper, makes mistakes and is impractical for the whole book ([Execution](../docs/archiv/SIFRA_2026-10-13.md#provedeni)). And ciphers where a written word carries one letter ([The cipher is not inefficient](#the-cipher-is-not-inefficient)).

### Other explanations of the same things

Before a machine with merging and state is built, what else explains the same: a few very frequent forms, no order of neighbouring words and the same label by different things.

| explanation | frequent forms | no order | the same label by different things | what distinguishes it from merging with state | status |
|---|---|---|---|---|---|
| **merging and state** (this section) | inputs fall on a few fields | a short state and merging together | different things fall on the same field | | not measured |
| **a procedure without readable content** | the scribe's favourites | words are drawn | a label is a word in the favour of the page | at a given state (the same sheet, the same sign of line, the same end of the previous word) no order remains; with merging with state there should remain some | describes the text best ([Hypotheses](../docs/archiv/HYPOTHESES_2026-10-29.md#procedure-without-readable-content)) |
| **frequent forms are filler, the message is in a minority of words** | filler is frequent by construction | filler dilutes the order | a label is a word of the message, not filler | labels should be from rare words (they are: 47 % do not occur in the text), but a stream of rare words should have order, and does not (F13). Contradicts "the cipher is not inefficient" | weakened |
| **the message is carried by a small piece of the word, the rest is chosen by the scribe** | the scribe has favourite forms | the carrying piece is small | | a one-word label would carry one letter; with hands 2 and 3 no piece of a word is a carrier (F24) | weakened |
| **a source without order of speech** (a list, headwords) in a shorthand | the shorthand merges | there is no order in the source | a shorthand of two headwords comes out the same | real lists have order (F11); the shorthand writes words that are not in the manuscript | weakly excluded |
| **labels are numbers, the text of an item** | | | a number can repeat | above; not measured directly | low priority |

From a procedure without content merging with state differs in a single measurable thing: **inside one state an order should remain.** That is a test with the state "last sign of the previous word" and with the state "first sign of the line", counted inside a sheet. The second thing that would distinguish them is the construction of the merging: whether the distributions of word starts after different ends of the previous word are **the same distribution turned by a few places** (point 11). Drawing from favourites has no reason for a turn, the wheel does.

### What the wheel theory would explain in the manuscript

| part | what it would leave | what we know |
|---|---|---|
| the inner wheel is set after every word to its last sign | the end of the word controls the start of the next, and only inside a line | the seam: the same word has `qo-` after a word in `-y` in 52 %, otherwise in 17 % (D6); it reaches beyond the first sign (D18); across the end of the line it breaks |
| a sign that the scribe invents at the start of a line | the first sign of a line is chosen, differs from the sign above it, and the word after it is governed by it | the same first sign under each other 267 times instead of the expected 492 (E20); an extra sign before the first word at 24 % of lines (A21); the sign and the start of the word after it are related (A23); the column `p o r y e ɔ` on f49v as that sign written aside (E18, E22) |
| the outer wheel set by pages | the same unit is written differently on another page, the same word means something else there | the popularity of endings and words by sheets (H17); labels where the same word stands by different things (I28). Labels are according to RemoteFox the main reason why he believes that theory (his words and the measurements on them below) |
| the state as a whole | neighbouring words do not follow each other, because the same word means different things according to the state | word linkage 0.005 bit; a planted table with state pulls it to a third (I36) |
| examples on the folio | items "mark, state, word" | a group of marks on f57v ends with the sign of the word before it 7 times of 29 (I31) |

### Sign at the start of a word and doubling

> "At the starts of words there are random signs, sometimes, but when they are not there, it's because they would double the start."

The claim: a sign is everywhere, and where it is missing it would double the start. In this form it is not measured. What there is on it in the project:

- **A line almost always starts with a word that has a start** ([write-up](../docs/archiv/EXPERIMENTY_do_2026-10-29.md#cim-radek-zacina-slovem-se-zacatkem-nebo-holym), A25, layered corpus). The first word of a line has in the place of the start `q`, `o`, `d`, `y` or `s` in 75 % of cases and in a further 9 % starts with a gallows; a word inside a line in 51 and 9 %. With a bare `ch` or `sh` start 10 % of lines against 27 % of words inside. The write-up concluded: "the quarter with an extra sign is only the visible part; at most lines the first word already has a start by itself, the addition is visible only where it would not otherwise have one". The [second review](docs/pozorovani/recenze_2026-10-05_b.md) weakened it: the whole surplus is made by `d`, `y`, `s` (45 % against 12 %), whereas `q` and `o` are at the start of a line less than inside (30 % against 39 %); according to it it is the same quarter of lines as the extra sign (A21), counted differently.
- **The sign stands in place of the start, it is not added before it** ([Why a letter at the start of a line](docs/archiv/hypotezy_agenti/mechanismus.md#why-a-letter-at-the-start-of-the-line-measured)). After a word in `-y` the next word starts with `qok` or `qot`; after `y` at the start of a line directly with `k` or `t`: `ykal` is written, not `yqokal`. Words in `yk-` and `yt-` have in 79 to 87 % a twin in `ok-` and `ot-`.
- **The only direct counting of doubling** is exploratory, from the night to 6 Oct, and did not get into the project (a script outside the repository, without the null that holds the seam and without a planted check). Form B, hands 2 and 3, the text as written, pairs of neighbouring words inside a line: how often the first sign of a word repeats the last sign of the word before it, against the count that independence of end and start would give.

| sign | seen | expected | ratio |
|---|---|---|---|
| `o` | 38 | 105.1 | 0.36 |
| `y` | 169 | 237.1 | 0.71 |
| `d` | 6 | 14.8 | 0.41 |
| `s` | 4 | 6.8 | 0.59 |
| `r` | 14 | 51.9 | 0.27 |
| `l` | 172 | 174.5 | 0.99 |

The direction fits with what RemoteFox says: signs that make a start of a word stand after a word ending in the same sign less often, `l` not. It is not a proof. "Expected" is plain independence, and the seam itself makes `qo-` come after `-y` and something else after `-o`, so part of the ratio is the seam; it is about the boundary of words inside a line, not about the sign at the start of a line; and it is only the text as written. A proper measurement (7 Oct 2026, I47): it holds for `o` and `s`, for `y` only with hand 1, for `d` not stably ([write-up](remotefox_analyza_kola_pokusy.md#is-a-word-start-missing-where-it-would-double-the-sign-before-it)).

### Column `p o r y e ɔ` on f49v: is it a written setting?

RemoteFox's question (6 Oct 2026): "Whether it isn't a reused first sign, a setting of the little wheel or so; whether it tells us anything about this." And an instruction: check it once more. What is on the folio is described by the section [f49v: the column before the lines](#folio-f49v-the-column-before-the-lines-and-the-row-of-five-in-it); here is the check line by line. It is a reading of one page and a quick count over the corpus outside the scripts of the project, not a measurement with a check.

The mark before the line and the first word of the line, by cycles:

| place in the cycle | 1st cycle | 2nd cycle | 3rd cycle |
|---|---|---|---|
| `p` | `kshor` | `ochor` | `tchotchey` |
| `o` | `qokchy` | `qoksho` | `shocho` |
| `r` | `chotchy` | `dchol` | `qotcho` |
| `y` | `okeodsho` | `ochokeey` | `chokeo` |
| `e` | `shol` | `qokeol` | `oaiin` |
| `ɔ` | `qotchy` | `fchochor` | `qokeaiin` |

Outside the cycles: after the first cycle `k` `chotchy` and `s` `qoteees`; after the second `@164` `dcho`; at the end `d` `chokaiin`, `y` `oaiin`, `e` `qotcheol`, `k` `chol`, `y` `ykchokeo`. The first `p` is written as `f`; `qotchy` in the sixth line has an uncertain reading in the transcription.

- **They are signs at the start of lines, not notes at the side.** On the scan ([crop](images/znacky/f49v_sloupec_a_cislice.jpg), the upper half of the column, read by eye) the signs of the column stand tight before the lines, on their baseline, in the same ink and the same size as the text, separated by a gap a bit wider than between words. A note at the side are only the numerals 1 to 5: they stand further left in the margin, are paler and have a thinner stroke (E22). For "column in the margin" the transcription is to blame, which leads the signs as special loci.
- **A mark stands at every line, whatever it starts with.** Eight of 26 lines start with a word in `q` and have a mark. Elsewhere in the manuscript an extra sign before a word in `q` never stands (with hand 1 0 of 205 lines; P21) and is chosen according to the word before which it stands (A23, E14). The column goes by its cycle, even across paragraph boundaries. An ordinary extra sign, only written separately, it thus is not.
- **The lines of f49v start like words inside a line.** Among 66 pages of hand 1 with at least twelve lines: with `y`, `d` or `s` start on f49v 12 % of lines (median of pages 38 %; equally few or fewer have 3 pages), with `q` 31 % (median 12 %; equally or more 4 pages), with a bare `ch` or `sh` 27 % (median 7 %; equally or more 10 pages). These are three views of the same thing, not three findings, and it is 26 lines. It fits the reading "the setting of the line is written here separately before the line, so the first word does not carry it".
- **A mark agrees with the first sign of its line once of 26** (`y` at `ykchokeo`, the last line).
- **The stock of the column is not a stock of extra signs.** An extra sign is usually `y`, `d`, `t`, `s`, `p` (A21). The cycle of the column is `p o r y e ɔ`, and `r`, `e`, `ɔ` never stand as an extra sign; `d`, `s`, `k`, on the contrary, are only in the inserts and in the rest. Four marks of the cycle are places of the row on f57v (`p` ninth, `o` first, `r` fourth or twelfth, `y` fifteenth), `e` and `ɔ` have no place on the wheel (E22).
- **About the content of the line the mark says nothing measurable** (T5, [write-up](remotefox_analyza_kola_pokusy.md#does-the-column-of-signs-on-f49v-say-anything-about-its-lines-t5)). It is a test of frequencies on 26 lines: it would see only an influence on half of the words of a line, and a setting that changes meaning it does not see at all.

What follows for the theory if the column really were a written setting of the line:

1. **The setting is not invented here, it goes by a fixed cycle of six positions, used three times.** That is a "reused" setting, not a "sign you make up". The condition "different from the line above" the cycle fulfils by itself.
2. **It is written in the stock of the wheel, not in the stock of word starts.** The sign at the start of a line elsewhere (`y`, `d`, `s`) and the mark of the column would then be either two notations of the same thing, or two different parts of the state: the column a schedule by lines (the page wheel, or a wheel that turns after every word), the sign at the word the start of the setting of the inner wheel. The numerals 1 to 5 at the second to sixth sign read the column as the initial position and five steps.
3. **Elsewhere that cycle is not written.** `o r y e` does not return vertically even once (E19) and the first signs of lines go by no circle (E21). Either f49v is the only page where the scribe wrote out the schedule, or it is a matter of that page only. It can be decided only by a test that sees meaning (the state "which line from the start of the paragraph, modulo 6"; measured as I51, with hands 2 and 3 there is no cycle), and the scan: whether on f49v one wrote over a drawing line by line.

### Hypotheses from inspecting the scan

> ○ **Hypotheses of the main session (Claude), not measured.** They arose on the evening of 6 Oct 2026 over the scan at full resolution; what is on it is described by the section [What the scan of f57v showed at full resolution](#the-wheel-on-the-scan-and-in-the-transcription). None of it is a result; for each it is written what would verify it.

#### Five hypotheses

The folio read as a description of a principle (an index of seventeen positions, four tables, a zero, boundaries) that is turned.

1. **There are few states:** at most 17 positions × 4 quadrants. A turn by a quarter of the circle does not change the index, it changes only the table. *Verification:* none direct; it is a frame for the other four.
2. **A turn is a shift.** The table for another position is the same row a few places further. The distribution of what follows after different states should then be one distribution shifted around the circle. *Verification:* the seam is a turn of the wheel (measured 6 Oct, I43: a pure shift of one distribution it is not), and the wheel gives for it the order of states `o l d r v x k m p … t r … y e`: instead of looking for an arbitrary circle it is enough to try this one.
3. **A shift scatters frequencies, so the visible state does not turn the core.** After every state a different form would be the most frequent; in the manuscript the cores after every end of a word are almost equally frequent (D19). It can turn only with what makes the start of the word, there the link is. *Verification:* the same number as D19 counted for the start, the core and the ending separately against every candidate for the state (end of the previous word, first sign of the line, sheet).
4. **A quadrant is a candidate for the page wheel.** Four tables, two halves. Pages should then fall into four kinds and inside a kind the order of words should remain. *Verification:* point 1 there, with the concrete number four; and a quick count beforehand of how much the sheet knows about the core of the word.
5. **A field is sometimes a sign, sometimes a word.** In the first ring two or three individual signs and a word alternate. That would be an extra sign before a word. *Verification:* the first test did not decide: the last mark and the first sign of the word after it belong together, but as well as two neighbouring signs of one word ([write-up](remotefox_analyza_kola_pokusy.md#the-last-mark-and-the-first-sign-of-the-word-after-it-belong-together), I38).

#### RemoteFox reads the centre as a transposition

The sentence "the centre says how the wheel is used" is a reading of the main session. RemoteFox (6 Oct 2026): "I don't think that the centre has what says how the wheel is used, I think there is a transposition there. […] a visual saying of the word 'transposition', but maybe I'm wrong and it's just intuition." He compared it to a picture of two figures that point at each other and each has an inscription by it: this refers to that. By transposition he means an edit of a word (step 2 of the theory), not the order of words. The angles above are observations and do not exclude his reading: the eight inscriptions of the centre (four by the figures, four from the rosette) would then be strings that are substituted for each other. Each stands in the manuscript once, so on the folio itself it cannot be measured.

#### Pairs as two separate settings: one sign for each ring of signs

A refinement by RemoteFox (6 Oct 2026): "Those signs literally stand separately there, it's not random. It's not `od`, it's `o d`." The reading of the main session that follows from it: two marks are two settings, and the folio has exactly two rings of signs. The first mark is the position of the inner ring (4th), the second the position of the row of seventeen (2nd).

- **For:** both rings of signs have almost the same stock and differ in a few pieces; `s` and `a` are only in the fourth ring. In pairs `s` and `a` stand only in the first place (`s y` twice, `a r`), never in the second. The second marks are all from the row of seventeen. Both signs on "its" ring has in this reading 10 items of 11, in the reversed one 7 of 11.
- **From 2 Nov 2026** `s` stands provisionally in the row too (twelfth place), so "`s` only in the fourth ring" holds only for the reading until then; it has not been recomputed.
- **Not confirmed:** one common turn of the rings at which the marks of each pair would fall on the ray where the pair stands does not exist. It fits at most with 4 items of 10 and randomly shuffled angles give an equally good result in 16 to 100 % of cases. The test is weak because the signs repeat on the rings (a quick count outside the scripts).
- **It does not explain:** the triple `d o l`.
- **A physical note by RemoteFox (6 Oct 2026):** if they were parchment discs stacked on each other, turning the bottom disc also turns all the discs above it. The largest disc lies at the bottom and only its outer ring is visible; separately only the topmost can be turned. The settings of the aid would then not be four independent numbers, but the turn of each disc against the disc under it.
- **Where to try further:** in the text. The extra sign at the start of a line is `y`, `d`, `s`, `t`, `p`; the ends of words are `y`, `n`, `l`, `r`, `o`, `s`, `d`. Those are two different stocks and both are on the folio; if they are two wheels, each of those two things should control something different in the text.

#### The wheel as an alphabet of settings

A reading by RemoteFox (6 Oct 2026 at night), in his words: "There is only a limited set of signs on the wheel. […] That's a signal like a pig." "Those `o` and other signs are put into labels or something like that. The rest is surely described in that wheel, like do this transposition this way and you get these others." That is: the wheel is a list of signs that serve as settings, each in a different place; the rest of the script is not on the wheel, because it is not set, but produced.

| where it is set | which signs stand there | are they on the wheel? |
|---|---|---|
| before a line | `y`, `d`, `t`, `s`, `p` | all |
| before a paragraph | `p`, `t`, `k`, `f` | all |
| at the start of a label | `o` (63 % of labels in the baths) | yes, it is the first place of the row |
| at the end of a word, from where the next word is governed | `y`, `l`, `r`, `o`, `s`, `d`, `m` | all |
| standing separately in the text | `s`, `y`, `l`, `o`, `r`, `d` | all |

The union of those five sets is `o l d r k m p f t y s`; the common signs on the wheel are `o l d r k m p f t y s a` and `e`. `q`, `ch`, `sh`, `i` and `n` are settings nowhere and do not stand in the rings of signs; `n` the wheel has only inside `aiin`, which stands in the fourth ring among individual signs as one piece.

The numbers in the quote are from today's counts in the file (signs before a line and a paragraph from the column `letter` of the corpus, the stock of the rings from `data/f57v_prstence.tsv`, labels P10, word endings and separately standing signs from the quick counts above). **Measured the same evening by one test with a check** ([write-up](remotefox_analyza_kola_pokusy.md#is-the-set-of-signs-on-the-wheel-the-same-as-the-set-of-signs-that-stand-at-the-margin-in-the-book), I44). What of the quote holds: the set of signs on both rings of signs and the set of signs from the margins agree in 21 kinds of 23 and by chance it cannot be (0.01 %), however the thresholds are set. What needs correcting: the independent supports are two (end of word and start of paragraph), not five; `ch` and `sh` stand on the wheel, separately in the first and third ring, only not in the rings of signs; and the interpretation "setting" the test does not distinguish from the plainer "the wheel lists full letters and the rest are strokes and ligatures". The columns on f49v and f66r have it only at one of two thresholds and do not stand out over other lists (I44, correction after review).

#### Are the signs added before lines signs from the discs?

RemoteFox's question (6 Oct 2026 at night): "What do the first letters that are added before those lines tell us about those wheels? Does it have some correlation with some disc?" A quick count outside the scripts, from the column `letter` of the corpus and from the table of rings.

| sign | before a line | before a paragraph | place in the row of seventeen | in the 4th ring | as a mark in the 1st and 3rd ring |
|---|---|---|---|---|---|
| `y` | 237 | | 15th | 2× | 3× |
| `d` | 214 | | 3rd | 2× | 3× |
| `t` | 157 | 94 | 11th | 1× | |
| `s` | 156 | | is not | 3× | 3× |
| `p` | 37 | 182 | 9th | 1× (as `f`) | 1× (as `f`) |
| `k` | | 34 | 7th | 1× | 2× |
| `f` | | 14 | 9th | 1× | 1× |

From 2 Nov 2026 `s` has in the table provisionally the 12th place of the row and in the 4th ring 4× (with `s?`), `d` in the 4th ring 3× (the `d` from `dar`). The table and the points under it, including the trace "`s` never in the row", are from the reading until then.

An extra sign has 801 lines of 3,390 and 324 paragraphs of 740.

- **All seven signs are on the rings of signs,** six in the row of seventeen, `s` only in the inner ring. Of the signs that are never written before a line (`q`, `ch`, `sh`, `e`, `n`) only `e` stands in the rings of signs.
- **As a finding it is not enough.** The wheel carries almost all simple signs of the script and lacks mainly those that are written in chains; that seven signs fall among thirteen common signs of the wheel comes out by chance roughly once in twenty. Extra signs under each other do not go in the order of the row (A23) and as a state of a table the sign at the start of a line does not behave with hands 2 and 3 (I42).
- **Two traces:** the gallows with which paragraphs start stand in the row every other place (`k` 7th, `p`/`f` 9th, `t` 11th); and `s` stands before a line 156 times, in pairs of marks only in the first place, in the inner ring three times and in the row never. If the wheels are two, `s` belongs to the second.

#### What the alternation of marks and a word means: three readings

RemoteFox's question: "This doesn't let me sleep: what does it mean?" The answer: we certainly do not know. What is visible is in the section [Groups of marks between words](#rings-1-and-3-rewrite-rules): eleven items "a group of marks, then one to six words", the pairs `o d` and `s y` on the same ray in two rings, and words after a group more often in `s`.

- **Three readings.** (a) A headword and words under it: the pair is a heading of a sector and the register is shared between rings. (b) A setting written inside the text: a circle has no start of a line, so what is elsewhere written as a sign before the first word of a line stands here between words, and the two signs are two parts of the state. (c) A sign broken off from the word after it. Reading (c) the items do not support (I31). For (a) speaks the pair on the same ray in two rings; for (b) that the group ends with the same sign as the word before it in 3 of 11 groups of the ring (`defo` `f o`, `yty` `s y`, `okal` `d o l`; with f66r 7 of 29, I31), and words in `s`.
- **What would decide:** on the folio itself it is twenty items and we cannot extract more from them. Reading (b) has a consequence outside the folio: in circular texts of other pages individual signs between words should stand too and the word after them should behave like the first word of a line. The share of individual signs is, however, exceptional on f57v (32 % of pieces against a median of 3 % elsewhere, I24), so there is little material for it.
- **What was added to it by measurement:** the last mark of the group and the first sign of the word after it belong together ([write-up](remotefox_analyza_kola_pokusy.md#the-last-mark-and-the-first-sign-of-the-word-after-it-belong-together), I38). Between reading (b) and (c) it does not decide, however: it comes out as well when the mark is taken as the first sign of the same word ([eighth review](docs/pozorovani/recenze_2026-10-06_e.md)). The first mark of the pair does not play that role and what it does we do not know.

### Open questions about the wheel and columns

1. **Is folio f57v the whole aid, or only its schema?** RemoteFox's conjecture: the wheel is a key, the centre of the folio says "make the wheel and in addition one more permutation", the cross in the middle says what to do when which quadrant comes out, and that is why the figures are in such peculiar poses. An exact copy of the wheel did not come out in the trial run. What remains is the reading where the marks of the row are positions and the content of the rings is an example; the aid would then take the content from elsewhere and f57v would give only the construction (17 positions, 4 quadrants, 2 halves).
2. **What is the column on f49v:** the own row of that page, or a line mark written aside.
3. **Is the column on f49v a schedule by lines?** RemoteFox's question was whether `p o r y e ɔ` cannot be the initial setting of the wheel. The column runs across paragraph boundaries, so it is read rather as a schedule (one setting per line; `p` without a numeral is the initial position, then steps 1 to 5) than as one initial setting. A weak agreement with it: the first cycle has `f` and the first shape of `r`, the second and third `p` and the second shape, and the wheel has the first two quadrants `f` and the second two `p`. They are three cycles, it can be chance. Against: lines under the same sign are not measurably more similar (T5), but a test on 26 lines would see only an influence on half of the words. In the trial run of the wheels the schedule got no support, one trace remained.
4. **What are `e` and the little arc in the column,** when they have no place on the circle. A conjecture: `e` is not a position on the circle, but a setting of the number of `e` in the middle of a word. A trace from the trial run: "`e` and the little arc mean the next quadrant".
5. **Why the column takes from the circle precisely places 1, 4, 9, 12 and 15.**
6. **Where the row on f57v starts** against the four figures and where the halves with `f` and with `p` start against them.
7. **Who wrote the numerals 1 to 5 on f49v and when.**
8. **Are the marks before a word a record of the state after the word before them?** A weak trace from the items (7 of 29), in the trial run not supported.
9. **Is the centre instructions for rearranging words?** RemoteFox's reading from 6 Oct. Fixed routes through 17 positions and 4 quadrants failed (F26); a free shuffle inside a line is open (F25). It would be decided by a reading where the shuffle is controlled by something that is visible on the line (the sign at its start), or an anchor point from outside.
10. **What is the "two" in the twelfth place of the row.** The transcription reads it on the wheel `r`, in the column on f49v it writes it `@192`; RemoteFox does not take it on the scan for `r` or `s` (8 Oct 2026). Perhaps the same sign stands in the fourth ring (104° to 108°). Until 2 Nov 2026 it was read `r` with a question mark; since then we try `s` with a question mark (RemoteFox: "maybe try that r? = s", "we should probably try the simplest explanation first"). `@192` according to him proves nothing, "somebody's hand slipped". The question remains open.
11. **Does the wheel turn, or is it read as it stands?** The row repeated four times speaks against turning; the third ring, however, has against the row two positions in which its marks or words hang under signs with which the book does not write (9 Oct, with an opponent).
12. **Why the signs of both columns meet under `171`** and what is done there.

## What is measured

By topic. For each result stand the check or the limit of the test, the code of the row in `docs/FACTS.md` and a link to the experiment write-up. Almost everything came out "no" or "weak". What has its own section above on this page (the sign `v`, the start line, the join of rings 1 and 3, two examples of the rule, the reading direction, the words of the wheel, the columns of folio f66r) is not in the table.

### Folios, marks and the text beside them

| question | what came out | check and limits | FAKTA | write-up |
|---|---|---|---|---|
| Are the columns of letters on the margins an alphabet? | No. The letters repeat, on f49v periodically. Numbering in a cycle is not excluded. | a listing from the transcription | E17 | [write-up](remotefox_analyza_kola_pokusy.md#columns-of-letters-at-the-page-margins) |
| What is the row on f57v? | Seventeen signs four times in succession, several of them are almost nowhere else. What it means, we do not know. | occurrence of signs in the whole transcription | I7 | [write-up](remotefox_analyza_kola_pokusy.md#the-circle-on-f57v) |
| Are there numerals in the manuscript as special signs? | There are not. Three places are rows of signs (f57v, f49v, f66r), none demonstrably counts. Rows of little bars `i`, `ii`, `iii` are not numbers. | a sextet in the column on f49v three times: with shuffling never of 2,000; numerals written in words the search does not see | E18 | [write-up](remotefox_analyza_kola_pokusy.md#are-there-numerals-in-the-manuscript-as-special-signs) |
| Is the column on f49v the same row as the circle? | Common shapes yes (`p o r y k d` and the "two", two shapes of `r`), order no. | with shapes certain from the scan an equally good agreement is given by 46 % of all orders of the sextet (330 of 720) | E22 | [write-up](remotefox_analyza_kola_pokusy.md#is-the-column-on-f49v-the-same-row-as-the-circle-on-f57v-and-the-column-on-f66r) |
| Does the column on f66r go in the order of the circle? | Inconclusive: 12 steps back against the expected 14.5. | with shuffling equally or better 9 % | E22 | same place |
| What does the scan of f49v at full resolution show? | `e` and the little arc from the column have no counterpart in the circle. The numerals have shapes like a foliation, a paler shade. | a scan of 2935 × 3769 points, a sign 20 to 45 points; the age of the numerals in the literature not verified | E22, E18 | [write-up](remotefox_analyza_kola_pokusy.md#what-does-the-full-resolution-scan-of-f49v-show) |
| Are there other written marks elsewhere? | No. `o r y e` does not return vertically even once, a piece of the row from f57v of four or more signs neither, a header of a page or sheet is not either. | the same search itself finds f49v and f57v (both 0 of 1,000 shufflings) | E19 | [write-up](remotefox_analyza_kola_pokusy.md#are-there-further-written-marks-in-the-transcription-or-at-the-margins-of-the-scans) |
| From which side are the figures in the centre of f57v and who points at whom? | Agreement on three figures (top from behind, left from the front, bottom from behind), the right disputed. The hands do not go around, rather two pairs. | five readers blind, each with a differently turned crop; five runs of the same model | I33 | [write-up](remotefox_analyza_kola_pokusy.md#the-centre-of-f57v-through-the-eyes-of-five-blind-readers-which-figure-is-seen-from-which-side-and-who-points-at-whom) |
| Is the set of signs on the rings of signs of f57v the same as the set of signs from the margins (before a line, paragraph, in a label, at the end of a word)? | Yes: 21 kinds of 23 classified identically, common 11 of 12; `a` and `n` do not agree. The columns on f49v and f66r have it only at one of two thresholds and labels come out similarly; they do not stand out over other lists (correction after review). The interpretation "setting" open. | a random subset 0.0098 %; under 1 % in all 432 combinations of thresholds; only individual signs of the transcription 2.7 %; two sets of four carry it; "full letters against strokes" explains the same | I44 | [write-up](remotefox_analyza_kola_pokusy.md#is-the-set-of-signs-on-the-wheel-the-same-as-the-set-of-signs-that-stand-at-the-margin-in-the-book) |
| Do the quadrants of the wheel differ and do the inscriptions of the centre go with the quadrants that they join? | Not more than the number of features bears: the rarest word ending (3.7 % of seven features; the first quadrant, words in `s`). Inscriptions more similar to their quadrants 3 of 8. | 55 words, 8 inscriptions; without a check | I73 | [write-up](remotefox_analyza_kola_pokusy.md#do-the-quadrants-of-the-wheel-differ-and-do-the-inscriptions-of-the-centre-go-with-the-quadrants-they-join) |
| Does a mark on f49v say something about its line? (T5) | Nothing measurable. A profile of endings under the same sign 0.537 against 0.463 (p 0.07), cores p 0.25, first word p 0.62. | marks shuffled among lines; the test would see with certainty only an influence on half of the words of a line, so **weak**, not excluded | E18 | [write-up](remotefox_analyza_kola_pokusy.md#does-the-column-of-signs-on-f49v-say-anything-about-its-lines-t5) |
| Do lines under the same sign share a group of signs? | No. The best group is `oke` in 4 of 5 lines under `y`. | with shuffled marks an equally strong one comes out in 600 of 5,000 cases | E18 | same place |
| On f57v is a word of the neighbouring ring read against a mark? | No. The rings are not aligned (equally good turns are 43, 57 and 99 %) and the same word against the same mark in two quadrants stands 0 times of 102 pairs. | an arbitrary turn of the ring | I23, I24 | [write-up](remotefox_analyza_kola_pokusy.md#is-f57v-a-sketch-of-a-disc-on-which-a-word-is-read-against-a-mark) |
| Does the word after marks start and end with those marks? | No: with 1 item of 15. | with shuffling equally or more 30 % | I24 | same place |
| Is f66r a dictionary sign ↔ word? | Weak. A word ends with the sign beside it 4 times of 15, with it or the sign under it 5 times, starts with it once. A gloss to the text it is not and a dictionary "one sign = one word" neither. The nearest reading is a table of examples to marks. | the same words dealt anew among their places: 1.66 (equally or more 3.3 %), 2.19 (2.0 %), 1.74; it is eight measures on fifteen words, so 2 to 3 % with one measure is not a finding | I25 | [write-up](remotefox_analyza_kola_pokusy.md#is-f66r-a-dictionary-sign-word) |
| What do the items "marks and word" on f57v say? | A word composed of marks it is not and the marks visibly do not determine it. Two things came out, see under the table. | marks dealt anew among items; words replaced by random ones of the same length; 32 rules, over a hundred comparisons; without review | I31 | [write-up](remotefox_analyza_kola_pokusy.md#what-do-the-items-marks-and-word-on-f57v-say) |
| Are the pairs of marks a swap "write the second sign instead of the first"? | At the edge of a word no. The second sign of a pair is with five of eight a sign of the end of a word (`m`, `y`, `r`, `r`, `l`), the first is more often a sign of the start; `ar` and `ol` are themselves common words. | the share of kinds of words with a twin against all pairs of common signs, five forms of text: at the start at most `l` → `o` (19th to 32nd of 323 to 513), at the end `s` → `y` (8th to 15th of 190 to 324), both a swap for the most common start and end; only the swap of one sign at the edge, without a planted check | I37 | [write-up](remotefox_analyza_kola_pokusy.md#are-the-pairs-of-marks-a-substitution-and-are-they-signs-from-word-beginnings) |
| Does the last mark of a group belong to the first sign of the word after it? | Yes: against the text seam +0.49 to +0.87 bit with 13 items, against the adjacency of signs inside a word +0.41 to +0.84. Whether the mark is the end of the previous word (a setting), or the first sign of the same word written separately, the measure does not distinguish. | shuffling of words among groups under 1 % in both cases; four items carry it (`k chety`, `s aiin`, `f o rkedam`, `l o lkeeol`), without them +0.18 to −0.12 (2.6 to 9 %); the first mark nothing; the eighth review narrowed the interpretation | I38 ⚠ | [write-up](remotefox_analyza_kola_pokusy.md#the-last-mark-and-the-first-sign-of-the-word-after-it-belong-together) |
| Do isolated signs in ordinary text stand separately like the marks on the wheel? | Partly. Two thirds of isolated signs hang on a neighbour by an uncertain space; a third stands between certain spaces 0.34 of the pitch wide (between words 0.41). Only with both spaces certain do 21 % of signs stand separately against 29 % of words: a little tighter than words, about three times further than signs inside a word. The difference of 9 % against 25 % over all is mainly the marking of the transcription; an uncertain space is on the scan as narrow as a space inside a word (0.13 against 0.11 of the pitch, certain 0.41). | uncertain spaces three times narrower than certain (partly given by the construction of the measurement); 68 pages with line outlines, 1,256 lines; after review of 7 Oct | I45 | [write-up](remotefox_analyza_kola_pokusy.md#do-lone-signs-in-ordinary-text-stand-apart-like-the-marks-on-the-wheel) |
| Do the marks on the wheel f57v stand further from neighbours than words on the wheel? | No. The gap mark and word 2.07° against 2.00° between words (ring 1) and 3.37° against 2.83° (ring 3); mark and mark tighter (1.40° and 2.25°). The narrower gap of a mark 0.68 and 0.90 of the middle gap between words, short words 0.70 and 0.88, long 0.95 and 0.88; in the text 0.75 | angles from one measurement of the scan; 21 and 11 marks; in ring 1 marks stand tighter than long words; on the wheel almost all marks stand separately, in the text a third of isolated signs; after review of 7 Oct | I60 | [write-up](remotefox_analyza_kola_pokusy.md#do-the-marks-on-the-wheel-of-f57v-stand-farther-from-their-neighbours-than-the-words-on-the-wheel) |
| What does the sign before a line do with the text of the line (f66r, f49v)? | Nothing legible: of 147 measures under 5 % twelve (by chance about 7.4). Lines of the same sign on f66r less similar than random (50 against 79.4 pairs with the same core). | 32 and 26 lines; a rule with a sign with one line cannot be seen | I72 | [write-up](remotefox_analyza_kola_pokusy.md#what-does-the-sign-before-a-line-do-with-the-text-of-the-line-on-f66r-and-f49v) |

The picture that places the signs of the column beside the same place of the circle is at the write-up [Is the column on f49v the same row as the circle](remotefox_analyza_kola_pokusy.md#is-the-column-on-f49v-the-same-row-as-the-circle-on-f57v-and-the-column-on-f66r).

**What came out about the items "marks and word"** (I31; it excludes only relations visible on signs; the whole list is in the write-up):

- **Marks stand before long words:** 4.85 signs against 3.73 with the other words of the first and third ring (by chance 0.10 %). In ordinary text and in circles of other pages it is the other way round. It is the only number that bears division by the number of rules tried.
- **A group of marks ends with the same sign as the word before it** (`defo [f][o]`, `yty [s][y]`, `okal [d][o][l]`): on f57v 3 of 14, with f66r together 7 of 29 (by chance 0.32 %; with the set according to the scan 7 of 34, 1.8 %). It is **weak**: it stands on seven items and the rule arose only after inspecting the items. It resembles a cipher with self-comparison, where the state for the next word is the last sign of the word just written. The marks would then be a record of the state after the word before them, not coordinates of the word after them. In the trial run of the wheels this reading did not get support (2.02 of 20, checks 0.57 to 2.44).
- **The stock of marks by words:** 75 % is from the row of seventeen and of them 83 % from its first seven places (`o l d r v x k`). Rare signs of the row do not stand by words ever. Ordinary free signs of the manuscript they are not.

What remains of the page f57v: it is exceptional in **what** stands on it (the row four times, a third of pieces individual signs, marks in twos before a word), not in **how** it is laid out. As a list of marks with text it still stands; the measurement does not decide it (I24).

### Machines and wheels

| what was built | what came out | check and limits | FAKTA | write-up |
|---|---|---|---|---|
| Four ciphers over the row of seventeen (M8 to M11): a wheel with four stops, a sliding strip, a wheel with a pointer, a table 17 × 17 with a column of passwords | They fail. All write in the order of speech (word linkage 0.42 to 0.92; manuscript 0.005), a word of two letters gives at most 1,156 different words and the notation comes out at over double the input. Half fits only the strip at the first sign of a line. | measured on the text that the cipher itself writes; details at the machines | no row; `docs/archiv/hypotezy_agenti/mechanismus.md` | [write-up](remotefox_analyza_kola_pokusy.md#ciphers-over-a-row-of-seventeen-marks-m8-to-m11) |
| Three aids literally according to f57v (F1 to F3) | They do not hold as an aid for text: F1 reads only 55 % of signs, F2 is not unambiguous, F3 covers six pairs. As a sketch of a disc the page looks (circles, a row above every figure), as an aid it does not work. | six questions, each with a check; the alphabet of the input is completed, the page does not say it | no row; `docs/archiv/hypotezy_agenti/mechanismus.md` | [write-up](remotefox_analyza_kola_pokusy.md#is-f57v-a-literal-sketch-of-discs-f1-to-f3) |
| An exact copy of the wheel and a family of 66 million interpretations (a trial run on 240 of them) | Almost no interpretation can be read back (median 5 %) and the real wheel does not fare better than the control: distance from language B 2.64, control wheels 2.44 to 4.02. | twelve control wheels with shuffled or replaced content; 240 interpretations tried of 66 million; eleven places in the interpretation of the folio are the reader's estimate; without review | I32 | [write-up](remotefox_analyza_kola_pokusy.md#a-wheel-built-exactly-after-f57v-and-a-family-of-machines-over-it-trial-run) |
| The order of quadrants according to the hands of the figures (1 → 4 → 3 → 2) | Among all 24 orders it comes out at places 1, 13, 22, 5, 23, 12, 7, 6. Chance. | all 24 orders | I32 | same place |
| Items as worked examples of the wheel | Marks as coordinates find at most 3 words of 20. | three control wheels of twelve equally or more; the trial has no planted check | I32 | same place |
| The column from f49v as a schedule by lines | 113 interpretations of 1,970 under five percent, 98.5 would be expected. Not supported. One trace: the reading "`e` and the little arc mean the next quadrant" has twice as many hits as it should (23 and 23 against 10 to 12). | a planted influence on half of the words of a line the test always finds; the interpretations depend on each other, so the trace is a place to look, not a finding | I32 | same place |
| Is a wheel with a period visible in the text? | No period from 2 to 40 crossed the threshold (at most 4.1 at threshold 5). | a wheel stepped by line the test would find only if it controlled every line; with half of the lines it finds it in 0 to 17 % of cases, and it looks only at the first word of a line, which often has an extra sign. A mark that moves only at part of the lines it does not exclude ([third review](docs/pozorovani/recenze_2026-10-06.md), finding 6) | | [write-up in Experiments](../docs/archiv/EXPERIMENTY_do_2026-10-29.md#je-v-textu-videt-kolo-s-periodou) |
| A wheel with a hidden position: the step from the last written letter to the next is recorded, the position on the page is not | Over one feature of a word it is not in the text. The second-order information that such a stream must have (+0.03 to +0.40 bit according to the number of classes) is missing; what is there (+0.003 to +0.052) is given also by lines with words in random order. | a planted wheel: four streams with 12 to 16 classes +0.19 to +0.40 bit (22 to 48 deviations), two streams with 7 and 9 classes +0.03 to +0.09 (8 to 24), and with shuffled lines it is left with at most +0.028; with 30 % of random places 1.7 to 8.7 deviations; it does not see a wheel with more than about half of random places nor a step given by an arbitrary class of whole words; passed the sixth review | F22 | [write-up in Experiments](../docs/archiv/EXPERIMENTY_do_2026-10-29.md#je-trida-slova-krok-na-kole-jehoz-poloha-na-strance-neni) |
| The centre as instructions for rearranging: words written by a route across a grid 4 × 17 or 17 × 4 | It fails. A link along a paragraph has in the manuscript no peak up to distance 24 (at most 16.4 thousandths of a bit); a planted route gives 46 to 73 at distance 4 or 17. | a planted table written by a route, even with 30 % null words (24 to 43); swapping by twos and by fours it sees only weakly; passed the sixth review | F26 | [write-up](remotefox_analyza_kola_pokusy.md#is-the-centre-of-the-wheel-a-guide-to-rearranging-words) |
| The centre as instructions for rearranging: words of a line swapped by twos, by fours or written backwards | It fails for the table "letter to word" up to 45 % null words. After undoing the swap the cracker gains nothing on the manuscript over shuffled text (difference −135 to +60 nats). | a planted table with an undone swap the cracker does not read (1 to 12 % of the key), after undoing it it finds it from 88.7 to 96.4 %; one shuffled version per case, Latin and Italian; without review | F30 | [write-up](../docs/archiv/EXPERIMENTY_do_2026-10-29.md#najde-lamac-v-rukopisu-tabulku-pismeno-na-slovo) |
| The centre as instructions for rearranging: words of a line shuffled without a fixed pattern | Open. With hand 3 the order of the inner words of a line does not differ from a shuffled one more than the test distinguishes (0.9 deviation of fifty shufflings), with hand 2 there is repetition, with hand 1 a weak link only with the neighbour. | Latin word by word 10.9 deviations, a table without nulls 11.7, in lines of hand 3 only 5.1 and with 30 % nulls 2.1; from drawing words without memory it does not distinguish; the strength by hands is small; passed the sixth review | F25 | same place |
| Word skeletons: signs of the row as letters and the rest of the word filler, and the reverse | It fails. A reduction to a skeleton lowers the link to the next word (37 thousandths of a bit with whole words, 24 / 16 / 6 with skeletons from the wheel, 11 / 6 with skeletons from the rest); where the skeleton carries a letter, it raises it to 125 to 168. | a planted cipher for each skeleton, 63 to 199 deviations; it tries only the reading one word = one unit; passed the sixth review | I35 | [write-up](remotefox_analyza_kola_pokusy.md#does-the-wheel-say-which-signs-are-letters-word-skeletons-from-the-signs-of-the-wheel-and-from-the-rest) |
| A table turned by the seam: a word is read by the table determined by the last sign of the word before it | With hands 2 and 3 it is not there. What the end of a word says about word c at a known word b between them is 8.7 thousandths of a bit per triple (1.4 deviations); a table would give 66.1 (10.1), with a quarter nulls 41.8 (7.5). With hand 1 undecided (16.3 against 13.4 to 40.4). | a planted table with state in lines of each hand, even with eight states instead of five; with half nulls it gives only 21.8 (3.5); the cracker over words with state finds only a table without nulls with hands 2 and 3; the state only as a class of the last sign; passed the seventh review | I36 | [write-up](remotefox_analyza_kola_pokusy.md#does-the-last-sign-of-the-previous-word-turn-the-table-state-from-the-seam) |
| An aid by the wheel theory on Latin and Italian (a quick trial): a wheel of words, one wheel set by page and the other by the last sign of the word, seven variants | Turning hides the order of speech (linkage 0.004 to 0.038 against 0.05 to 0.50 with standing wheels; manuscript 0.005) and the text can be read back whole. A seam it does not make (0.00 against 0.24), a link of a word end to the core of the next neither. A wheel of 68 fields is small (68 words, reading back 34 to 59 %). | a check with standing wheels; an equally large piece of the manuscript holds 34 to 35 measures of 36, the aid 10 to 21; one construction of a wheel of many, without review | I39 | [write-up](remotefox_analyza_kola_pokusy.md#an-aid-after-the-wheel-theory-on-a-short-text-quick-experiment) |
| The same aid with step 2: the wheel carries words without a start, the start is filled in according to the end of the previous word (a table copied from form B) | A seam is there (a fixed rule 0.43, free 0.14; manuscript 0.24), the order of speech stays hidden (0.000 to 0.018) and reading back holds (98 to 99 %). A link of a word end to the core of the next does not appear; the vocabulary is too flat (the ten most frequent words 11 to 16 % against 23 %). | the seam is inserted, not a finding; nearest a syllable, wheels few, step 2 free: 16 to 25 measures of 36, a piece of the manuscript 34 to 36; without review | I40 | [write-up](remotefox_analyza_kola_pokusy.md#an-aid-with-step-2-the-start-of-a-word-by-setting) |
| A cracker on its own aid: does it find the wheel from the output alone? | No. The linkage after the cracker is the same as before it (190 against 208, plaintext 1,067) and it reads correctly 2 to 13 %. A false wheel has in its measure a better value than the true one. | shuffled text 2 to 10; a wrong rule of turning comes out the same; frequencies do not determine the wheel, it must be looked for by linkage; without review | I41 | [write-up](remotefox_analyza_kola_pokusy.md#can-the-aid-be-cracked-from-its-own-output-the-first-cracker) |
| The second cracker (a measure from the linkage of neighbouring units, searching on even lines, measuring on odd) | Partly: with a known quarter of the page and 48 thousand words correctly 35 to 90 % of words and linkage 75 to 92 % of plaintext; on 12 thousand 0 to 17 %; without knowing the quarter 0 to 5.5 % | remainders dealt anew: nothing (−11 to +12); the row backwards 2.3 to 3.4 %; fragile (one dealing, parameters chosen with a look at the truth); without review | I54 | [write-up](remotefox_analyza_kola_pokusy.md#the-second-cracker-can-the-aid-be-cracked-from-linkage) |
| The third cracker: the setting of each page as another unknown; a measure weighted by frequency; spread over three divisions of lines | Partly and unreliably: it finds the settings of pages in 4 cases of 12 and then reads as with a known quarter (27 to 80 %); the same case gives with another division of lines 64.8 / 8.1 / 2.4 %. A weighted measure worse | shuffled remainders nothing (−6.5 to +12.1); the spread only over divisions of lines; the cracker knows the rule of the page; not run on the manuscript; without review | I58 | [write-up](remotefox_analyza_kola_pokusy.md#the-third-cracker-the-page-shift-as-another-unknown) |
| The same measure as in I36 for each kind of state of the theory (seam, sign at the start of a line, place in the line, sheet) and inside a sheet | With hands 2 and 3 the individual layers are not there: sign at the start of a line −1.4 to +0.8 deviations (a planted table 7.6 to 9.9), place +1.4 to +4.7 (7.9 to 13.9), sheet +1.3 to +2.1 in the text as written (4.7 to 5.8). Both wheels at once: open. | a table by sheet and seam at once the test over a whole hand does not see (−1.2) and inside a sheet only weakly (+2.2 to +3.7; manuscript +0.1 to +2.1); with the place in the line mixing hands makes only a part (with the hand held fixed +3.4 / +2.9); with hand 1 the test does not decide; after review of 7 Oct | I42 | [write-up](remotefox_analyza_kola_pokusy.md#does-a-state-change-what-follows-a-word-layers-of-the-theory-singly-and-inside-a-sheet) |
| How much text would a test of both wheels at once need: a planted table by sheet and seam in lines of hands 2 and 3 taken 1× to 8× | Every sheet would have to carry twice as many words without null words (+6.7 and +7.1) and four times as many with a quarter nulls (+4.3 and +5.4); in today's length +0.1 to +2.6. More sheets do not help. A wheel of four positions today: +2.8 and +5.1 without nulls | a longer text is the same schedule of lines several times; two dealings; the table changes all words; without review | I53 | [write-up](remotefox_analyza_kola_pokusy.md#how-much-text-would-a-test-of-both-wheels-at-once-need) |
| A page wheel as a simple division of pages into groups (page by twos and by fours, recto and verso, sheet by twos and by fours, quire, kind of page, hand), a seam inside a group | With hands 2 and 3 in the text as written, and in the cleaned one −0.3 to +1.7 deviations; sixteen random divisions of sheets into four −1.6 to +1.9. After cuts the numbers grow for all divisions the same (the level of the cut). With hand 1 the test has no strength | a planted wheel of four positions +2.8 to +8.1 without null words (ten dealings, one under +4) and +1.3 to +5.5 with a quarter (the true division above random ones in 4 dealings of 6); a wheel of 5 and 9 positions without nulls it recognizes, with 2 positions only that some wheel exists, with a quarter nulls only sometimes; against random divisions of pages the manuscript does not stand out either | I50 | [write-up](remotefox_analyza_kola_pokusy.md#is-the-page-wheel-some-simple-division-of-pages) |
| A schedule by lines: the number of a line on the page modulo 2 to 7 as a state | With hands 2 and 3 at most +2.3 deviations, a planted cycle of six +13.4 (with a quarter nulls +4.1). With hand 1 the test has no strength (+1.8 / +2.1) and a cycle of three gives there +2.5 to +3.8 in all forms; a follow-up neither confirmed nor refuted it | a strength check, three dealings against 16 random numberings: the cycle itself +11.3 to +13.4 and +3.0 to +7.7 with a quarter nulls, always above random ones; a cycle with a seam +2.8 to +4.5 without nulls, with a quarter nulls it does not distinguish | I51 | [write-up](remotefox_analyza_kola_pokusy.md#is-there-in-the-text-a-schedule-of-settings-by-lines) |
| A search for a division of sheets into two and four groups that maximizes the seam inside a group; does the found division hold in the half of lines where it was not searched? | Undecided. Manuscript −1.9 to +0.7 deviations (hand 1 −1.2 to +0.7), the same as the control without a wheel and with a wheel | a trial on half of the text does not confirm even the true division of a planted wheel (+1.0 to +1.8); the search finds it at most partly (agreement +0.22) and overfits (41.1 against 33.5); one dealing | I52 | [write-up](remotefox_analyza_kola_pokusy.md#can-the-division-of-sheets-be-found-by-search-without-guessing) |
| Is the seam one distribution of starts shifted around a circle? | No. After different ends of a word the starts are unequal in different ways: 2.21 to 3.19 bits at uncertainty ±0.05 with frequent ends (up to 0.2 with rare ones), in all forms and with all hands. `-y` and `-l` are strikingly close with hands 2 and 3. | a planted shift the test lets through (2.83 to 2.97; none of 21 pairs of ends differs); only a pure shift over all starts; after review of 7 Oct | I43 | [write-up](remotefox_analyza_kola_pokusy.md#is-the-seam-a-turn-of-the-wheel-one-division-of-starts-shifted-along-a-circle) |

**Why an exact copy of the wheel does not come out: on the folio there is little room.** Under the seventeen marks of one quadrant stand in the first ring only 10 to 13 different things, in the third 7 to 9, in the fourth 6 to 11. Seventeen positions thus do not lead to seventeen different results and the reader cannot tell them apart. Of the 240 interpretations only one reads at least 80 % of the input, and that one reads only the row of marks itself.

**What follows for the conjecture that the wheel is a key.** In the form "the rings are read against each other as they are drawn" the folio does not have enough different content for it. What remains is the reading where the folio is not the whole aid, but only its schema or sample. It is the result of a trial run, not a full search. In the family of interpretations there is also the program "swap pairs", which corresponds to what the readers saw in the hands of the figures (two pairs instead of a circle of four).

A sketch of the built wheel (what is at which angle and what turns) is at the [write-up](remotefox_analyza_kola_pokusy.md#a-wheel-built-exactly-after-f57v-and-a-family-of-machines-over-it-trial-run).

### Extra sign at the start of a line and the column on f49v

A sign added as extra before the first word of a line is a topic of its own. It is described in [Properties, section Line and paragraph](PROPERTIES.md#line-and-paragraph), and its experiments are in `EXPERIMENTY.md`. It belongs here because of one conjecture: **the column on f49v is the same sign, only written aside at the margin instead of attached to the first word.** Below is only what concerns that conjecture and the old tests of the row.

| what was measured | what came out and against what | FAKTA | write-up |
|---|---|---|---|
| Can an extra sign be separated from an ordinary start of a word? | Yes, with 24.1 % of first words of a line (801 of 3,319): `y`, `d`, `t`, `s`, `p`, for example `yshey` = `y` + `shey`. The same rule on the second word of a line hits 2.1 %. It is reliable only with `y`, `d`, `s`, not with `t` and `p` ([second review](docs/pozorovani/recenze_2026-10-05_b.md)). | A21 | [normalized corpus](docs/pozorovani/normalizovany_korpus.md) |
| Do starts of lines under each other go around a circle? (T6) | The circle was not confirmed; the same step is given by favourite pairs without a circle. But the test took the first sign of every line, and an extra sign it is only with a quarter of them. So it looked for a row in a stream where three items of four were noise, and its "not confirmed" has little weight. The same holds for T5 and for the search for other rows. | E21 | [write-up](../docs/archiv/EXPERIMENTY_do_2026-10-29.md#jdou-zacatky-radku-pod-sebou-po-kruhu-t6) |
| Do separated extra signs go under each other in a fixed order? | No: −1.8 deviations from shuffled, a planted row the test finds with +11 to +15. The order of the circle from f57v came out as random (second of six, +0.2). They do not avoid the sign one line above (the same under each other 29 %, as much as by chance). Measured on 508 separated signs in 174 paragraphs. | A23 | [write-up](../docs/archiv/EXPERIMENTY_do_2026-10-29.md#jdou-znaky-navic-pred-radky-pod-sebou-v-pevnem-poradi) |
| What governs an extra sign? | Partly the first sign of the word before which it stands: 0.447 bit of 2.16, shuffled 0.039 (before `ch` it is `y` or `d`, before `o` `s`, before `a` `t`). The start of the word and the hand explain about 0.6 bit, the remaining about 1.6 is determined by nothing that we measured. It behaves like a piece of a word, not like a mark of a line. | A23 | same place |
| Is an extra sign "the end of a word that is not there", that is a seam? | No. Inside a line the word before `ch` ends in `y`, `n`, `l` or `r`; `n`, `l`, `r` never stand as an extra sign. After `-y` the next word starts with `q` in 28 %, after an extra sign `y` never. | A23 | same place |
| Are the keys two, the sign of a line and the page? | No. Inside a page lines with the same sign are not more similar (−0.6 to +2.4 deviations); a planted key over a fifth of the words the test sees with +11 to +55. A small signal at the first sign of all lines is made by the first lines of paragraphs. | A24 | [write-up](../docs/archiv/EXPERIMENTY_do_2026-10-29.md#dva-klice-naraz-znamena-znak-radku-neco-uvnitr-sve-stranky) |
| Does the start of a line avoid the line above also on the corpus, and which part of it? | Yes, strongly and with all hands: the same first sign under each other 230 times instead of 434 (−11.4 deviations). It belongs to the first sign of a line as such: lines without an extra sign −10.5, an extra sign alone only −2.1, and whether a line has an extra sign does not alternate. | I46 | [write-up](remotefox_analyza_kola_pokusy.md#does-a-line-start-avoid-the-start-of-the-line-above-it-and-which-part-of-it) |
| Is the start of a word fully given by the end of the previous word and the remainder of the word (step 2 of the theory)? | No. Hands 2 and 3: by the remainder 62.7 %, with the end of the previous word 68.7 % correctly guessed starts (after cuts up to 72.2 %); hand 1: 68.5 → 68.8 %, against text with parts dealt anew +1.5 points (in I57 +2 to +6). Check: a planted rule in all words 94.0 %, in half of the words 72.7 %, starts dealt anew 61.2 %; the most frequent start is guessed; the state only the last sign; without review | I55 | [write-up](remotefox_analyza_kola_pokusy.md#is-the-start-of-a-word-fully-given-by-the-end-of-the-previous-word-and-the-rest-of-the-word) |
| Is an ending given by the word without an ending and the end of the previous word? | No. Hands 2 and 3: by the word without an ending 35.3 % correct, with the end of the previous word 33.7 %; hand 1: 40.3 → 38.3 %. The previous word adds nothing. Check: endings dealt anew 34.9 → 33.5 %; a planted rule 90.4 %, in half of the words 55.5 %; the most frequent ending is guessed; without review | I56 | [write-up](remotefox_analyza_kola_pokusy.md#is-the-word-ending-given-by-the-rest-of-the-word-and-the-state) |
| Which of nine states (from the previous word, from the line, from the page) says something about the start and ending of the same remainder of a word? | The difference against text with parts dealt anew. Start: the last sign of the previous word +7.2 points (with the page held +5.3), the page +3.5 (for the most part a difference of hands, the hand itself +2.2); ending: only the page +3.9. The first sign of a line with hands 2 and 3 −0.3 to +0.6 (with the page held −0.5 to +0.1), with hand 1 at starts +0.5 to +1.1; the place in a line and recto or verso up to +0.8. Check: a planted rule by the sign of the line: in a quarter of the words +2.2 / +4.2, in half +9.1 / +18.7, in a tenth not visible; a state that changes meaning, not form, the measure does not see; without review | I57 | [write-up](remotefox_analyza_kola_pokusy.md#which-state-says-something-about-the-start-and-the-ending-of-a-word) |
| Does the first sign of a line reach across the whole line, or only to the second word? | With hand 1 open: a trace across all words +0.5 to +0.9 points (2.4 to 3.2 deviations, none of 40 dealings so high); with a held seam +0.15 to +0.54 remains; after places with a fair null nothing. With hands 2 and 3 nothing (−0.5 to +0.1). Check: a planted rule of a line in a quarter of the words gives with hand 1 +0.27 and +0.89, with hands 2 and 3 +2.1 and +3.2; the first run had an unfair null, the conclusion "second word" withdrawn; after review of 7 Oct | I59 | [write-up](remotefox_analyza_kola_pokusy.md#does-the-first-sign-of-a-line-reach-across-the-whole-line-or-only-to-the-neighbouring-word) |
| Does the first sign of a line alternate under each other? | Yes, and with a direction: the same sign under each other 267 times instead of the expected 492, `q` above `ch` 37 times and the reverse 12 times, `y` above `d` 58 times and the reverse 33 times; asymmetry 130 against 77 ± 10 (0 of 1,000 shufflings). A fixed cycle it is not. With separated extra signs this alternation is not there, so it belongs to starts of words, not to a mark. | E20 | [write-up](remotefox_analyza_kola_pokusy.md#are-there-further-written-marks-in-the-transcription-or-at-the-margins-of-the-scans) |
| What does a line start with? | The first word of a line has a start or a gallows in 84 % of cases, inside a line in 60 %, with all hands the same. It is not a new phenomenon: the whole surplus is made by `d`, `y`, `s`, that is the same quarter of lines with an extra sign counted differently (`q` and `o` are at the start of a line less than inside). A line almost does not start with a bare `ch`, `sh` or `a`; such words get a sign before them. | A25 | [write-up](../docs/archiv/EXPERIMENTY_do_2026-10-29.md#cim-radek-zacina-slovem-se-zacatkem-nebo-holym) |
| Does one start anew after a drawing as at the start of a line? | Almost. With `d`, `y`, `s` start 47.9 % of first words of a line, 41.7 % of first words after a drawing in the middle of a line (750 words), 15.9 % of words inside the same interrupted lines and 12.1 % of words inside all lines. A drawing interrupts on herbal pages a third of the lines. The numbers by hands are in the write-up. | A35 | [write-up](../docs/archiv/EXPERIMENTY_do_2026-10-29.md#zacina-pisar-za-kresbou-znovu-jako-na-zacatku-radku) |

**What follows for the column on f49v:**

- **The sign at the start of a line is not a matter of the left margin of the page.** Pieces of a line after a drawing, which do not stand at the margin of the page, start similarly. It is only the first word after a drawing; the second is already like a word inside a line.
- **That the sign is not a mark written into a column does not follow from the measurement.** 718 of 751 words after a drawing stand in a line whose neighbour above or below is interrupted too. The text to the right of a drawing thus almost always has its own left margin across several lines. The measurement does not say whether the scribe wrote across the drawing line by line, or first the left column and then the right. If he wrote by columns, the word after a drawing is the first word of a line of the right column and a column of marks along the drawing is not excluded.
- **The conjecture about the column on f49v the measurement after a drawing neither weakens nor strengthens.** A mark of a line would stand at the left margin of the right column just as well.
- **The column is distinguished from extra signs only by the row test** (A23): the column on f49v has a fixed order, extra signs elsewhere do not. That takes from the conjecture.
- **For the conjecture speaks a single observation:** lines on f49v start with `y`, `d`, `s` only in 12 %, as if the mark stood at the margin instead of at the first word. It is counted by signs, so an error with `sh` does not concern it. A stricter measure does not show the difference (46 % against 47 %).

Two readings of the column remain and the measurement did not decide between them. Either it is a matter of that page alone: a row of six marks written out three times under each other, which somebody numbered, without relation to how lines start elsewhere. Or a mark really stands in place of the sign at the start of a line, but only on this page.

## What was not confirmed and what we withdrew

Readings that stood on the pages about the wheel or in other documents and did not hold up. Do not return to them without a new reason.

**About shapes and order**

- **The column on f49v goes in the order of the circle ("7 of 20,000").** From the transcription the order of the circle came out only at 7 of 20,000 shufflings. But it stood on identifications of signs that did not hold up on the scans (the `e` from the column is not the sign of the 16th place of the circle, the little arc has no counterpart in the circle). With certain shapes an equally good agreement is given by 46 % of all orders of the sextet. Withdrawn (E22).
- **The columns on the margins are an alphabet.** They are not, the letters repeat (E17).
- **The numerals 1 to 5 on f49v were written by another hand.** So it stood in the first write-up. The scan at full resolution neither confirmed nor refuted it: the numerals have shapes like a foliation, but are paler than the foliation and have a thinner stroke than the column. Who wrote them is open (E22).
- **"`p` is written as `f` in one quarter of the wheel."** According to the transcription they are two quarters in succession, not one: the first two have `f`, the second two `p`. Not even the corrected reading is verified on the scan yet.

**About the centre of f57v** (both readings of one reader from the afternoon of 5 Oct, one look at one crop, without measurement; withdrawn the same evening after reading by five readers blind, I33)

- **The centre is one figure turned four times by a quarter of the circle** (the top from behind, the left in profile facing right, the right from the front, the bottom in profile facing left). Not confirmed: two figures opposite each other are from behind, four different views it is not. The bottom figure is seen in profile only by the reader with an unturned picture, that is in the same position in which the first reader saw it; the interpretation changes with how the picture is turned.
- **The hands point from figure to figure around, and that is a notation of the order of quadrants** (the top has one hand by the inscription and the other stretched to the ring with marks, the left stretches a hand to the bottom, the bottom raises a hand to the right, the right has a hand towards the centre). Not confirmed: instead of a circle of four two pairs come out (the bottom with the right, the top with the left) and the hands mostly end at the ends of inscriptions. The order of quadrants 1 → 4 → 3 → 2, which the family of wheels got from it as a candidate, has no support, and in the trial run it did not stand out among 24 orders in any way (I32).

**About how the folio is read**

- **Two marks before a word are the coordinates of the word, that is a field of a table 17 × 17.** The same mark in the same place does not give the same edge of a word (0 of 18 pairs, check 2.16), a word composed of marks it is not and together with them it does not give a known word (2 of 20, check 1.55 to 1.83). On an exact copy of the wheel marks as coordinates find at most 3 words of 20, control wheels the same. Not supported (I31, I32). Excluded are only relations visible on signs; a setting that changes a word beyond recognition cannot be recognized from twenty items.
- **f57v is a table read along a ray.** The rings are not aligned against each other and the four quadrants do not carry against the same mark the same words (I24).
- **f57v is a literal sketch of the aid with which the text was written.** Three aids built literally according to the page do not read the text and the items "marks + word" have no rule "input → output" (F1 to F3). Four ciphers over the row of seventeen fail on the order of speech (M8 to M11).
- **The wheel as a key in the form "the rings are read against each other as they are drawn".** In the trial run it did not come out, because under the seventeen marks there are in the other rings only 6 to 13 different things. It is **weak**, not excluded: 240 interpretations of 66 million (I32).

**About the extra sign and the column on f49v**

- **An extra sign is a mark of a line that moves with every line.** The alternation of the first sign under each other looked so. With separated extra signs, however, there is no order nor alternation (A23).
- **The scribe invents a random sign at the start of a line and encrypts onward from it** (RemoteFox's tip). The first half holds: the sign for the most part predicts nothing (of 2.16 bits about 1.6 remain free; the first write-up gave 1.5). The second does not: the word after the sign does not follow it as it would the end of a word.
- **The keys are two, the sign of a line and the page** (RemoteFox's tip). Inside a page lines with the same sign are not more similar (A24).
- **"A line starts with a word with a start" is a new rule for most lines and the extra sign is only its visible part.** The second review showed that it is the same quarter of lines counted differently (A25).
- **After a drawing one starts as often as at the start of a line (47.4 / 50.3 / 26.8 / 22.4 %).** Those numbers were wrong: the script counted words in `sh-` as words in `s`. Correct is 47.9 / 41.7 / 15.9 / 12.1 %; the phenomenon stands, but it is "almost as often" (A35).
- **From the measurement after a drawing it follows that the sign is not a mark written into a column, and the column on f49v thereby loses a general counterpart.** We wrote both on 5 Oct and withdrew after the fourth review. The reason was: a mark of a line would stand once per line, not again after every drawing. It does not hold: if the text to the right of a drawing is its own column of lines, a mark stands at its left margin just as well.
