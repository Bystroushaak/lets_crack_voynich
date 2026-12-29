# Synthesis: can a grammar be derived from this?

An answer to RemoteFox's question of 2 Oct 2026: can a grammar be derived from what we know, and what could mark nouns and what verbs. Sources: [three attempts at a grammar](../archiv/EXPERIMENTY_do_2026-10-29.md#tri-lingviste-pokus-o-gramatiku) (`docs/gramatika/herbar_ruka1.md`, `docs/gramatika/lazne_ruka2.md`, `docs/gramatika/recepty_ruka3.md`), the catalogue of word parts (`docs/gramatika/KATALOG.md`), parallel places (`docs/gramatika/PARALELY.md`), [seven readers](../archiv/EXPERIMENTY_do_2026-10-29.md#sedm-ctenaru-cteni-ocima) (`docs/pozorovani/SOUHRN.md`, `docs/pozorovani/cast_1.md` to `cast_7.md`), the measurement tables (`docs/FACTS.md`), the labels (`docs/popisky/PREHLED.md`) and the text itself (`data/cteni/`). Nothing here was counted by machine; where I give a count, it is a plain lookup of the word in the reading files, and I say so.

## Summary

1. A grammar of the language cannot be derived from this. A grammar of the writing can: how a word, a line and a paragraph are built.
2. When everything governed by place is subtracted from a word (start of line, end of line, first line of a paragraph, neighbouring sign, a word standing alone), two places remain: the core and the ending family. That is the whole "morphology".
3. Words fall into five classes by behaviour. They are divided by the first sign of the core and by place in the line, not by relation to other words. No class has endings of its own, so there is nothing to tell a verb from a noun by.
4. Labels do not give a "form of a noun". They give the form of a word with nothing after it; the last word of a line has the same form. The only trace of a part of speech: words in `ch-`/`sh-` and the word `daiin` are rare among labels, words with a gallows and words of the type `dar`, `dal` are common.
5. Almost everything the three attempts called syntax (`qokain` + `chedy`, `ol` + `chedy`, a word in `-s` + `aiin`) is a seam between words or a differently placed gap.
6. The only candidate for a real word order is [in the herbal of hand 1](../../SCRIBES.md): `chol daiin` (twenty times) against `daiin chol` (three times).
7. Verdict: morphology without syntax, and most of that morphology is the orthography of position.

## How to read certainty

Each claim carries one of four marks:

- **I see:** checked on lines in `data/cteni/`, addresses given with it;
- **attempt:** one of the attempts at a grammar or a reader claims it, I did not check it myself;
- **measured:** it is in `docs/FACTS.md`, row in brackets;
- **conjecture:** my interpretation, with no support in a measurement.

Words are in EVA transcription. The word `qokeedy` is not a pronunciation, it is a name for a shape (`MANUSCRIPT.md`).

## 1. What the parts of a word do

A word has three compartments: beginning, core, ending (measured: A4, G11). Here each part is taken separately: what governs it and what is left of it.

### 1.1 Beginning

| part | what governs it | source | is it grammar? |
|---|---|---|---|
| `qo-` versus `o-` versus nothing before `k`/`t` | the last sign of the word before it: after `-y` most often `qok…`, after `-n` and `-r` `ok…`, after `-o` bare `k…` | measured: D2, D5, D6 | no, [seam between words](../../PROPERTIES.md#seam-between-words) |
| `o-` on a word standing alone | default form; labels with a core in `k` have `ok-` in 92% | measured: D9 | no, a form without a neighbour |
| `y-`, `d-`, `s-` before `ch`/`sh`, `o-` before `l` | first word of a line; which letter, that is decided by the sign it sticks to | measured: E3, E14 | no, a line mark |
| `p`, `f` instead of `t`, `k` (before `ch`) | first line of a paragraph, across the whole line | measured: E5, A12 | no, decoration of the line |
| `k` versus `t`, `ch` versus `sh` | nothing; the hand has inertia | measured: B1–B3 | no, two forms of one sign |
| `l-`, `r-` before a core (`lchedy`, `rshedy`) | partly a detached ending `-ol` of the previous word, partly unclear; dense only on some pages | attempt: baths 1.7, recipes; readers 6 and 7 | undecided |

What follows: `qokedy`, `okedy` and `kedy` is one word in three forms depending on the neighbour. The line f84v.8 `qokedy okedy qokeedy okeedy shedy qoky` is not an enumeration "X, with X", it is the same thing four times (I see). The same for f81v.11 `yshey qokeey okeey oky ykeey qoky oky lky olchy ky dsholyd`: one `k…y` with five beginnings.

Three attempts read `qo-` as a preposition, conjunction or article (herbal, class B; baths 1.1; recipes, class Q). Against this stands the measurement: the last sign of the previous word decides, not which word it is, and this holds even for words that occur once in the manuscript (D5, D7). A letter does not trigger a preposition. The rules that did not break for the readers ("a line mark never stands before `q`", "`qo` is not last in a line") fit this: both marks fight over the same place at the start of a word.

### 1.2 Ending

| part | what governs it | source | is it grammar? |
|---|---|---|---|
| `-m` (`-am`, `-om`), `-g` | end of line; replaces `-l`/`-r` or is added to them (`otal` → `otam`, `otar` → `otaram`) | measured: E4, D16 | no, a form before a pause |
| added `-y` after `-al`, `-ar`, `-ol`, `-or`, `-ain` (`okal` → `okaly`, `okaldy`) | more frequent where nothing follows the word | measured: D16; I see below | no, a form before a pause |
| `-ey`, `-eey` | only when something follows; at the end of a line and in a label almost never | measured: D16, D17 | no, a form in the middle |
| `-ain` versus `-aiin` | hand and section of the page | measured: B4 | no, habit |
| number of `e` (`-ey`/`-eey`, `-edy`/`-eedy`) | partly core, partly page | measured: B5, H9 | see 1.3 |
| `-al` / `-ar` / `-ol` / `-or` | partly core, partly page; the neighbouring word not | measured: B5, G2 | see 1.3 |
| `-dy`, `-dar`, `-dal`, `-dain` after `e` or `o` | `d` + a common ending; the same also stands separately as `dy`, `dar`, `dal`, `daiin` | attempt: all three; reader 4 | see 1.3 |

I looked up the added `-y` on the pages of the baths and recipes (f75r–f84v, f106r–f113v). There are 33 shapes `okaly`, `otaly`, `qokaly`, `okary`, `otary`, `okaldy`, `okoldy` and similar, and 11 of them stand last in a line: `qokaly` (f77r.26), `qotary` (f77r.31), `okaly` (f84v.2), `okaly` (f106r.33), `qokaldy` (f107v.6). Shapes without `-y` (`okal`, `otar`, `qokal`…) number 432, with 35 last in a line. So the shape with `-y` stands at the end roughly four times more often, but two thirds of its occurrences are in the middle of a line (f80r.31 `okalol okaly qokeedy oly`). It is a tendency, not a law; the exact numbers for the whole text are in D16.

The ending `-m` is the only one whose role all three attempts and all seven readers see. It is seen nicely on three lines one under another, f112r.6–8: they end `oteeyoram`, `oteedyram`, `dairam` (I see). And on f106v.4: `chdal chdam charam`, three degrees of the same at the end of a line.

### 1.3 What is left

After subtraction what is left is:

```
CORE  +  [e / ee / o / eo]  +  [d]  +  END from {y, ain, al, ar, ol, or, nothing}
```

- **The core** carries most of the information of a word (5.3 bits out of 8.9; measured: A11). But there are few cores: `k`, empty, `ch` and `kch` make up half of all words (measured: G11).
- **The ending** carries a quarter (2.2 bits; G3). Every common core takes almost all of them (for `k` 74 of 112 cells are filled; `KATALOG.md`).
- **What governs the choice of ending:** [page and sheet](../../PROPERTIES.md#page-sheet-forms-a-and-b) (measured: H4, H5, G12), somewhat the core (B5, G10), not the neighbouring word (G1, G2). The line f80r.13 `tchedy qotair cheol qokal qokal cheety qokaiin qokar qokain chedy qokam` has six different endings on one core (I see).

The inserted `d` is the most interesting remainder. Three attempts and reader 4 independently arrived at the point that `chedy` is `che` + `d` + `y` and that any ending can follow `d`: `chedy`, `chedar`, `chedal`, `chedain`, `chedol`, `ched` (f114v.2 `dshedal qoteody choddy otol chedal otain chedol chedain shedy`; I see). In the herbal of hand 1 it is the same with `o`: `chody`, `chodaiin`, `chodar`, and written separately `cho daiin`, `sho dy` (attempt: herbal 2.4). The words `daiin`, `dar`, `dal`, `dy` are thus the same thing with an empty core. In a language such a thing would be called a clitic (a short word that sticks behind the previous one). What it means I do not know, and the surroundings will not say: `shedal qokar shedal` (f83v.11) stands against `shedy qokar shedy` (f76r.29).

**Can some part be read as case, number, tense, article?** No. Case and agreement would be betrayed by a surrounding that forces the form. All three attempts looked for such a surrounding and found only place in the line. Number or quantity would be betrayed by a series that grows; it does not grow (measured: F19; attempt: recipes 2.6, `qokeedy qokeedy qokeedy qotey qokeey qokeey otedy` on f108v.40). An article or preposition would be betrayed by a fixed place before a noun; `qo-` and `o-` are governed by the sign before them.

## 2. Parts of speech

A part of speech is a group of words that behave the same: they stand in the same places and take the same forms. By behaviour the text can be divided into five classes. The marks are mine; in brackets, how the three attempts name the class.

| class | shape | examples | what sets it apart |
|---|---|---|---|
| **K** (herbal B; baths Q, O; recipes Q, O, K) | gallows `k`/`t` + ending, possibly `kch`/`tch` | `okain`, `qokeedy`, `otal`, `kedy`, `qotchy`, `okchdy` | takes `qo-`/`o-`; repeats in a row; is the most frequent label |
| **C** (herbal A; baths C; recipes C) | `ch`/`sh` + ending | `chedy`, `shey`, `chol`, `cheor`, `shedal` | does not take `qo-`/`o-`; takes a line mark (`dshedy`, `ychol`); itself almost never starts a line; is rarely a label |
| **X** (herbal C; baths C-l; recipes X) | `ch`/`sh` + `ckh`/`cth`, or bare `cth`/`ckh` | `chckhy`, `shecthy`, `cthy`, `cthol` | almost only the ending `-y`/`-ey`; does not start a line; in the herbal often last in a line |
| **D** (herbal D; baths D; recipes D) | `d`/`s` + ending, without a core | `daiin`, `dain`, `dar`, `dal`, `dy`, `saiin`, `sar`, `sol` | edges of a line; the same thing stands stuck behind another word |
| **P** (herbal K; baths p; recipes A, M) | bare ending or a single letter | `ol`, `or`, `ar`, `al`, `aiin`, `am`, `s`, `y`, `l`, `r` | bits of words written separately |

### K: a candidate for a name

**How to recognize it.** After detaching `qo-`/`o-`/`y-`, it starts with `k` or `t`.
**Why a name.** [Labels at drawings](../popisky/PREHLED.md) are in great majority this class in the form `ok-`/`ot-`: f80r `okaly`, `okary`, `okar`, `okan`; f82v `otedy`, `okain`, `okol`, `okoldy`, `oteedy`; f84r `okedy`, `otedy`, `otoly`, `otaly` (I see). The same word stands in the text of the same page: `okaly` in the label f80r.3 and in line f80r.31; `okedy` in the label f84r.4 and five times in the text of f84r (`docs/popisky/f84r.md`).

![label okaly at a drawing, f80r.3](../../images/popisky/f80r_3.jpg)

![label okedy at a drawing, f84r.4](../../images/popisky/f84r_4.jpg)
**Counterexamples.** (a) The same words stand at different things; in the baths at figures and at pipes (measured: I12). (b) Labels differ by one ending: twelve figures on f82r have `okor`, `okal`, `okaldy`, `darol`, `darary` (attempt: baths 5.5). (c) Class K repeats four to five times in a row: `qokedy qokedy qokedy qokedy` (f75r.13), five times `okaiin` on f113v.22. The name of a thing is not chained like this in a description.
**Certainty.** That K is one class with four forms of the beginning: high. That it is a name: low to medium, see section 3.

### C: a candidate for "the other one"

**How to recognize it.** It starts with `ch` or `sh`.
**How it differs from K.** It never gets `qo-`/`o-` (99–100% bare; measured: D3). At the start of a line it gets `y-`, `d-`, `s-`, `t-`, `p-`: `dshedy` (f75r.16), `ycheor` (f3r.2), `ycheol` (f106r.33). Bare `ch-` almost never opens a line (3–5% of line starts against 18% inside; measured: E13).
**Why "a verb or an attribute".** In the baths and recipes C alternates with K: f111v.39 `dsheey qokal chedy chcthy qokain chedy lkeey shey qokain chedy lchdy`, three times `K chedy` (I see). And C is rarer among labels than in the text.
**Counterexamples.** (a) The alternation is a seam: a word in `-n` has `ch-` behind it 1.6× more often and a word in `-y` has `qo-` behind it 1.7× more often (measured: D15). The series `qokain chedy qokain chedy` thus holds itself up, without any relation between the words. (b) The order K C and C K is equally frequent: `shey qokey shey qokain` (f116r.40; attempt: recipes). (c) C takes the same endings as K (`chedy`/`okedy`, `chedar`/`okedar`, `chol`/`okol`). (d) The difference "takes `o-`, does not take `o-`" follows the first sign of the core, not the class of the word: `o-` is taken by cores starting with `k`, `l`, `r`, `p`, `e`, not taken by cores in `ch`, `d`, `s`, `a`, `y` (measured: D3, `docs/pozorovani/hranice_slov.md`). (e) In the pharmacy section and with hand 4 C is a label: `chor` (f102v2.4), `cheor` (f102v2.11), `sheol` (f89v2.5).

![label chor, f102v2.4](../../images/popisky/f102v2_4.jpg)

![label sheol, f89v2.5](../../images/popisky/f89v2_5.jpg)
**Certainty.** That C and K are two classes by shape: high. That it is a different part of speech from K: low.

### X: a candidate for an uninflected word

**How to recognize it.** A gallows grown into `ch` (`ckh`, `cth`).
**How it differs.** It almost does not inflect: the core `chckh` has 445 occurrences, of which 311 end in `-y` and 437 are without a prefix; the equally frequent core `pch` has 51 cells filled, `chckh` 16 (`KATALOG.md`). In the herbal it closes a line and stands after `daiin`: `chol daiin cthy` (f3r.3, f15v.11; I see). In the baths it stands after a word in `-ain`: `qokain chckhy` (attempt: baths M10), which is again a seam after `-n`.
**What it would be.** An adverb, an attribute behind a noun, or a particle. The attempt at the herbal proposed a verb at the end of a sentence and itself rejected it, because X has the same endings as C.
**Certainty.** That it is a class with poorer morphology and its own place: medium. What it is: none.

### D: a candidate for a grammatical word

**How to recognize it.** `d` or `s` and right after it an ending.
**How it differs.** The most frequent word of the text (`daiin`) is from here. It stands at the edges of a line: in the first part (f1r–f38r) `daiin` is last in a line 72 times and first 30 times (looked up). In the recipes `daiin`/`saiin`/`sain` opens a line and C stands after it: `daiin sheor qoteey daiin okchedy sheos aiin` (f113r.38). A series in `s-` is the line mark `s` + the same as a series in `d-` (attempt: baths 1.5).
**What it would be.** A clitic, a demonstrative, the conjunction "and then". For: a small closed set, a free and a stuck form (`sho daiin` / `shodaiin`). Against: it stands two to three times in a row (`daiin daiin` f5v.3, `dy dy dy` f14v.6), before anything and after anything, and its density jumps across pages (`daiin` floods f81v.3–9, `dol` f84v.12–18, `dar` f84r; attempt: baths 7). A preposition or conjunction does not increase tenfold on one page.
**Certainty.** That D is a closed class with the behaviour of function words: medium. That they are function words: low.

### P: bits

All three attempts arrived at the same thing: `ar`, `al`, `or`, `aiin`, `am`, `s`, `l`, `r` are endings and beginnings written separately. `otar am` (f112r.5) is `otaram` (f107r.11); `ches aiin` (f113r.6) is `chosaiin` (f106v.31); `tcheol kain` (f107r.9) is `cheo lkain` (f115v.27) is `sheo l kain` (f106r.30). The gap can be guessed from the surrounding signs at 94–96% (measured: E11) and half of the binding between neighbours is made precisely by these optional gaps (D10).

"A word in `-s` has `aiin` behind it" (attempt: recipes, rule 10) is the firmest connection in the recipes. It is a seam (after `-s` comes `a-` six times more often; D15) and at the same time a split `saiin`. It is not syntax.

### What is missing among the classes

- **Verb.** No class has endings that another lacks. None stands in a fixed place relative to K.
- **Numeral.** No small closed class before K. The number of `e` and the number of `i` do not count: they stand beside each other in any order (`dain daiin` and `daiin dain`; measured: F19).
- **Conjunction.** The best candidate was `s` in the herbal (`chol s cheol` f3r.16). In the baths a standalone `s` stands only before a vowel (`s aiin`, `s ar`), so it is a detached beginning. In the herbal `s` stands at the end of a line, where it has nothing to join, and the next line starts with anything: after f15v.5 `…cthy s` comes `qotchey`, after f24r.18 `…chol s` comes `yol`, after f6v.6 `…chocthhy s` comes `ychos` (I see). It does not hold as a conjunction.

## 3. Labels as a key

The question was: the words at drawings are almost certainly designations of things; what shape do they have and can that shape be looked for in the text?

**What shape they have** (I see; I went through all the labels in `data/cteni/`):

- The beginning almost always `o-` + gallows (`ok-`, `ot-`, `op-`, `of-`), less `y-`, `d-`, `s-`. On `qo-` only a handful: `qokal` (f75v, f66r, fRos), `qotedy`, `qoted` (f75v).
- Inside a lot of `al`, `ar`, `ol`, `or` and their chains: `otalar`, `otaldar`, `okaram`, `otaraldy`, `darary`, `sororl`, `ololary`.
- At the end `-y`, `-dy`, `-am` or nothing: `okaly`, `okaldy`, `okalam`, `okal`. Almost never `-ey`/`-eey`.
- A multi-word label is a word and behind it a bit of class P: `otar am`, `otar al` (f70v2.22–23) beside `otalar`, `otalam` (f70v2.24–25); `okeey ary` (f72r1.16, f72r2.12). The first word of a multi-word label has `-eey`, that is the form "something follows".

**What of this is the form of a name and what the form of a word standing alone.** Almost all of it is the latter:

| feature of the label | the same feature elsewhere | source |
|---|---|---|
| `o-`, not `qo-` | default form of a core in `k` when nothing is before it | measured: D9 |
| extra `-y`, no `-ey`/`-eey`, often without an ending | last word of a line | measured: D16, D17 |
| `-am` | last word of a line | measured: E4 |
| `p`/`f` anywhere | first line of a paragraph | reader 4 |

The labels of the baths `ydy`, `loly`, `oty`, `ory`, `olky`, `dary` are directly words with which lines end: `loly` ends f75v.5, f77r.9, f79r.2, f81r.12 (`docs/popisky/f84r.md`). The label `dshedy` (f84r.12) is a word that otherwise opens lines (f75r.16, .31, .42).

![label loly at a drawing, f84r.5](../../images/popisky/f84r_5.jpg)

![label dshedy at a drawing, f84r.12](../../images/popisky/f84r_12.jpg)

**Can the "form of a name" thus be looked for in the text?** Not in the sense the question was meant. When I look in the text for the form of a label, I find ends of lines, not names.

**What is left after subtracting position.** One thing. Among one-word labels I did not find a single bare `daiin`, `dain`, `aiin`, `ol`, `chedy`, `shedy`, `chey`, `shey`, `chol`, that is the most frequent words of the text. Words in `ch-`/`sh-` are few among labels and some of them have a letter in front (`dchol`, `dchdy`, `ochey`, `dshedy`). On the other hand words of class K and the words `dar`, `dal`, `dary`, `daldy`, `darol`, `sary`, `saral` are common labels. The project measured the same from another side: only 13% of labels are among the hundred most frequent words (I2).

That is the only difference between classes that is explained neither by the seam nor by the line: **K and part of D "can stand at a thing", C and `daiin` almost cannot.** It is the best answer I have to "what can be a name". Two caveats: bare `ch-` avoids the start of a line too, so again it may only be position ("a word at the start of a section does not begin in `ch`"); and in the baths a word from a label is only a quarter more frequent on its own page than elsewhere on the sheet (measured: I10, I13).

**Do the label words have a stable neighbour in the text?** I looked, because a name should have an attribute or a verb beside it. They do not. `okedy` on f84r: after `shedy` (.18), after `ol` (.25), after `ykar` (.36), after `shekedy` (.45), after `oror` (.46). `olkeedy` on f82v: after `qokal` (.18), after `otain` (.23), after `qokaiin` (.29).

## 4. Structure of the line and the paragraph

**Is there something like a sentence here?** No. The unit is a line of writing, and that breaks according to the width of the space beside the drawing (measured: E1, E2). Sections that return in the manuscript nevertheless continue across the line break, and the word after the break gets a mark: in the middle of a line `doiin chor chor` (f35v.21), across a break `doiin chor ytoy` / `dchor` (f4r.1–2) (I see). The line is a unit of writing, not of speech.

**The template on which the three attempts agree:**

```
PARAGRAPH = first line (first word with p/t/k/f in front, p/f also in further words)
            + further lines
            + last line shorter

LINE      = [word with the mark y-/d-/s-  or  daiin/saiin/sar/sol]
            + middle: K and C in no fixed order, occasionally X
            + [word in -m  or  short word in -y  or  dy/dar/dal/daiin]
```

An example where it fits entirely: f80r.43 `sor sheckhy qokar checkhy okain sheckhy qokeey ly`. An example where nothing fits: f75r.38 `qokeedy qokeedy qokedy qokedy qokeedy ldy`.

According to the attempt at the baths, about a third of the lines satisfy the whole template, the rest two parts out of three. The middle of the line has no order in any of the attempts. What we know of the place in the line by measurement: place says little about a word (6–20 thousandths of a bit; F15) and everything the neighbours know about each other leads from the end of a word to the start of the very next one (F17).

**Formula.** A series of four identical words is not found twice in the manuscript (`PARALELY.md`). The nearest things to a formula: `qokal otal otam` at the end of f106v.12 and f107r.41; `y cheeo l` + a word in `k` as the start of the last line of an entry (f106r.26 `ycheeo lkeey`; attempt: recipes 5.2); `daiin` + a word in `sh-`/`ch-` as the start of a line. All of these are starts or ends of lines, that is again position.

**[Parallel places](PARALELY.md): what changes and what holds.** When a section returns, the cores and their order hold. What changes:

| what changed | example | what it is |
|---|---|---|
| line mark | `schedy qolchedy qokaiin chcthy` (f80v.3, start of line) ↔ `shedy qolchedy qokain chckhy` (f81v.17, inside a line) | position |
| sticking | `koldy` / `dar shedy qokain shedy` (f75r.39–40) ↔ `koldy` / `tshedy qokain shedy` (f80v.13–14) | gap |
| `t` → `p` | `qotchody` / `otain sheody chan` (f5r.3–4) ↔ `qopcheody otaiin chan` (f21r.1, first line) | first line of a paragraph |
| `cth` ↔ `ckh`, `-ain` ↔ `-aiin`, `k` ↔ `t` | the same pairs as above | free forms |
| `-eey` ↔ `-edy`, `-ol` ↔ `-or` | `qolchey qokeey qokeey chedy` (f76r.19) ↔ `qolchey qokeey qokedy chedy` (f83r.25); `chor cthy` / `ycheor` (f3r.19–20) ↔ `chol cthy` / `ycheor` (f10r.5–6) | ending family |

Grammatically, "the ending changes, the stem holds" would mean the same sentence in another case or number. Here, though, exactly those parts change that change even without any phrase around them, and the first four rows of the table are pure position and orthography. The last row remains, and it says only what section 1.3 does: the ending is chosen by the place in the book. So the parallels confirm the decomposition of a word into parts and say nothing about syntax.

## 5. Where the attempts agree, where they differ and what survives

**All three agree (and the seven readers with them):**

1. A word is compartments filled independently; the tables are almost full; no irregular word.
2. `qo-` is a detachable beginning, not a part of the word.
3. `p`/`f` belongs to the first line of a paragraph, an extra letter to the first word of a line, `-m` to the last.
4. Particles are endings written separately; the gap is unstable.
5. The ending is not governed by the neighbouring word, it is governed by the page.
6. The rules that did not break are all about position.
7. Morphology yes, syntax no.

**They differ:**

| question | herbal (hand 1) | baths (hand 2) | recipes (hand 3) | what survives |
|---|---|---|---|---|
| what is the root | `ch`/`sh`, the rest derived by adding in front | either `k`/`t`/`ch`/`sh`, or an ending (`ar`, `ol`…) and prefixes before it | `k`/`t` and `ch`/`sh` as two stems | the difference follows [language A and B](../../MANUSCRIPT.md#two-forms-of-the-text-a-and-b): in A the C-words are the majority, in B the K-words. It is not a dispute about grammar |
| what is `qo-` | a preposition or conjunction sucked onto a word | a "textual" form against the "naming" `o-` | a conjunction, a verb, or a measure | seam (D2). The reading of the baths is the nearest: `o-` is a form without a neighbour |
| what is C | a name (carries the most endings) | a predicate, an attribute, or a copula | a second stem, a name or a verb | nothing; each decided according to what prevails in his part |
| what is X | a closer of a group and of a line, possibly a verb at the end | a kind of C, stands after `qokain` | an uninflected attribute behind a name | a class with poor forms; the place after `-ain` is a seam |
| `-ol` versus `-or` | gender or case, agreement of neighbours | no difference | no difference | colour of the page (f15v all `-or`, f1v all `-ol`) |
| e-forms versus a-forms | — | e-forms chain, a-forms combine with C | — | seam: `-y` → `qo-`, `-n` → `ch-` |
| `s` | the conjunction "and" | a detached line mark | a line mark | a mark; see section 2 |
| number of `e`, number of `i` | degree or counter | a degree without meaning | quantity (doses), not proven | does not count (F19); `-ain`/`-aiin` is a habit of the hand |

Two phenomena that the attempt at the baths marked as the only real syntax ("C are not labels" and "a-forms combine with C, e-forms chain") came out differently. The second is a seam. The first survived, in the weaker form of section 3.

**What I additionally looked for and what came out.** I went after what they could have overlooked, because each read one part.

- *Word order that is not made by the seam.* Hand 1 has an almost zero seam (measured: H11), so the seam does not explain the order for it. In the first part (f1r–f38r) `chol daiin` stands twenty times and `daiin chol` three times (f15r.3, f16v.8, f24r.18); in parts 2 and 5 (the other herbal and the pharmacy) twelve times against four (looked up). It is not only the end of a line: `otol chol daiin chkaiin shoiin` (f28v.5), `qotor chol daiin otaiin qotor` (f36v.2), `otchy chol daiin qotol ytol` (f19v.3). For `chor` it does not hold (`chor daiin` seven times, `daiin chor` five times) and for other words in `-ol` the tendency is weaker, about three to two. The project has the same as a number: `chol dain` 49/13 (F14). It is the only place where I see two words that want to stand in a given order and the seam does not explain it. A caveat: `chol` almost never ends a line (once out of 126 lines where it stands) and `daiin` ends it often, so part of the tendency is made by position.
- *The shape of a label is the shape of the end of a line.* See section 3. This is in none of the attempts, although it is measured (D16).
- *`d` as a common layer of both A and B.* In A free `daiin` and `-odaiin`, `-ody`; in B almost obligatory `-edy`. It fits with `chol` in A corresponding to `chedy` in B (measured: H1). Conjecture: the transition A→B is to a large extent that `d` moved from a separate word into the ending.

## 6. Verdict

**(b) with a big piece of (c): there is morphology without syntax here, and most of that morphology is the orthography of position.**

Reasons:

1. **Syntax is missing.** Three attempts independently, seven readers and the measurements (F1, F16, G1, G2) say the same: no rule of the type "after word X, word Y has form Z". I looked for what they overlooked; I found one order of two words for one hand (`chol daiin`) and one difference between classes in labels. That is not enough for a grammar.
2. **Two places remain of the morphology.** The beginning of a word is entirely seam and line mark. Of the ending, `-m`, the added `-y`, `-ey`/`-eey` and `-ain`/`-aiin` are a matter of place and hand. What remains is the core and the ending family with an optional `d`.
3. **What remains does not behave like inflection.** The ending is chosen by the page and the sheet, not by the sentence. The tables are full, without holes and without irregular forms for the most frequent words, which real morphology does not have. A word does not carry its ending to another sheet (G12).
4. **Parts of speech are classes of shape.** They are divided by the first sign of the core. A noun cannot be told from a verb, because all classes take the same endings and stand in any order.

**The best description that can be given** (grammar of the writing):

- word = `[place mark]` + `[qo/o by the neighbour]` + core + `[e/o]` + `[d]` + end + `[form before a pause]`;
- five classes K, C, X, D, P; K and D can stand at a drawing, C and `daiin` almost cannot;
- line = marked start + middle without order + marked end; paragraph = decorated first line + lines + short run-out;
- the popularity of endings and cores is determined by the sheet.

**What this says about what the text is.** This description fits both options that the project left in play (`HYPOTHESES.md`): [a procedure without readable content](../archiv/HYPOTHESES_2026-10-29.md#procedure-without-readable-content) and [entries without speech order](docs/archiv/HYPOTEZY_2026-10-13.md#hesla-ve-zkratce). Entries would explain why K and D stand at drawings and why syntax is missing. Against them speaks that for real names there are too few cores and they differ by one ending. From the grammar alone it is not possible to decide between them.

**What I looked for and did not find:**

1. A surrounding that forces an ending (case, agreement). The agreement `otchol chol` / `otchor chor` from the herbal spreads to the whole line and page.
2. A verb: a class with endings of its own or with a fixed place relative to the label words, and a stable neighbour of a label word in the text.
3. A conjunction and a numeral: `s` as "and" does not hold, the number of `e`/`i` does not count.

## 7. What to try next

Six tests, each can be counted. By the rules of the project each first on a text where we know the answer, and on a shuffled one.

**T1. Is the shape of a label just the shape of the end of a line?**
What: describe every word by features of shape (beginning, first sign of the core, ending family, added `-y`, `-m`). Train to tell "last word of a line" from "word in the middle" and run it on one-word labels, by sections and hands. Then compare the composition of cores in labels and in the last words of lines of the same sheet.
Result: if labels come out as ends of lines and the composition of cores does not differ, labels are not a special kind of word and the "name" fails completely. If labels have more cores in a gallows and fewer in `ch` than ends of lines, there exists a class "can stand at a thing" independent of position.
Check: a period herbal or a list with headings of items; there the headings must come out as a different class from ends of lines.

**T2. `chol daiin` for hand 1: a word, a sign, or position?**
What: for hand 1 count the pairs `X daiin` and `daiin X` separately by the last sign of X (`-l`, `-r`, `-y`, `-n`) and separately for individual frequent X (`chol`, `shol`, `cthol`, `chor`). Only inner positions of the line (not the first two and last two words). Compare with a shuffle of words within the line.
Result: an asymmetry only for `chol` means a binding of two specific words, the first of its kind. An asymmetry for all words in `-l` means a seam for hand 1 too. If it disappears in the inner positions, it was position in the line.

**T3. Does any linkage remain after subtracting orthography?**
What: convert every word to a base form: cut `qo-`/`o-` for cores in a gallows, cut the extra letter of the first word of a line, merge `k`/`t`, `ch`/`sh`, `p`/`f` with `k`, `-ain`/`-aiin`, return `-m` to `-l`/`-r`, merge `-y`/`-ey`/`-eey`, align gaps for bits of class P. On this stream measure again the [word gain](../archiv/EXPERIMENTY_do_2026-10-29.md#pomaha-predchozi-slovo-hadat-dalsi-zisk-slova) (F1), the agreement of endings (G1) and repeated series (F18), by hand.
Result: if the word gain stays at zero, orthography hid no syntax and the verdict holds. If it jumps above 0.02 (the lowest real text), it did hide it. I expect the first result: on the cores alone the gain is 0.001 (F2) and hand 2 after merging has repeated series only from the six most frequent words.
Check: a real text on which a seam, line marks and free forms are artificially imposed; the conversion must return the original gain.

**T4. Does the ending say anything about the part of speech, or is it a seam?**
What: split fact G3 ("words with the same ending have a similar surrounding, 1.29×") into the surrounding on the left and the surrounding on the right, within a page.
Result: if the similarity is only on the right, it is a seam (the ending determines the beginning of the next word) and the ending says nothing about the kind of word. If it is on the left too, the ending carries something about where the word belongs, and it is worth looking further.
Check: Italian, where the ending predicts the surrounding from both sides.

**T5. Is `d` one layer in both A and B?**
What: by pages count the share of the free `d`-word after a word (`X daiin`, `X dy`, `X dar`) and the share of the stuck one (`X-odaiin`, `X-ody`, `X-edy`, `X-edar`). Order the pages by the `cho`/`che` switch (FAKTA, section O).
Result: if the sum of both holds and only flows from free to stuck, `d` is one thing and the transition A→B is a change in the orthography of the gap. If the sum in B grows markedly, `-edy` is a new ending and has nothing to do with `daiin`.

**T6. Does some base word hold within one entry?** (small hope)
What: in the recipes find for each paragraph a base form (from T3) that returns in it and is missing in the two neighbouring paragraphs, like `chedar` on f115r.4–7 (attempt: recipes). Compare with a shuffle of paragraphs within a page.
Result: more such words than in a shuffled text would be the first trace of content bound to an entry. The project already measured the [vocabulary jump at the paragraph boundary](../archiv/EXPERIMENTY_do_2026-10-29.md#skace-slovnik-na-hranici-odstavce) and the method did not discriminate (`EXPERIMENTY.md`); with base forms instead of raw words it may have more power, but I do not expect it.

## Appendix: what came out when the tests were counted

Three of the proposed tests are counted (`scripts/archive/analysis/grammar_tests.py`; numbers in `docs/FACTS.md`, rows P9–P11).

- **T2, `chol daiin`.** It is not word order. A word in `-l` stands before a word in `d-` more often than after it (165 against 91) and position in the line explains this only partly. It is a seam of the signs `-l` → `d-`, which hand 1 also has; `chol` does not differ demonstrably from other words in `-l`.
- **T1, label and end of line.** The ending of a label is the ending of a word with nothing after it; the beginning is the beginning of a word with nothing before it (like the first word of a line). The difference in cores that came out the first time disappears when words of the same length are compared: labels are simply longer. So the sentence "labels do not give a form of a name" from the summary holds entirely.
- **T3** was already in the project: the word linkage on cores without beginnings and endings is 0.001 (row F2).
- **A new test:** if words with a gallows were names, they should stick to pages like content words. In the median all classes are spread equally (0.93, 0.90, 0.93). But the test would notice only if at least a third of the words of a class stuck to a page.

- **T4, ending and kind of word** (`scripts/archive/analysis/grammar_tests2.py`, row P12). Words with the same ending have a similar surrounding mainly on the right, which is a seam; real languages have it the other way round. In form B a small signal remains on the left and it is an echo of the same ending at the neighbours (`-edy` after `-edy`). The ending does not sort a word into a class.
- **T5, `d` as one layer** (row P13). In the strong form it failed. The sum of free `d` and stuck `-od…`/`-ed…` on a page grows from pure A to pure B almost twofold, so `-edy` in B is not the stuck `daiin` of A, but largely a new ending. Within A the free `d` after `-od…` changes at the same sum; there the conjecture holds.
- **T6, a word of one entry in the recipes** (row P14). Not confirmed: there are as many words bound to a paragraph as in a shuffled text. A Latin herbal and a medical treatise have them markedly. The test would have seen it if a quarter of the paragraphs or more had a word of their own.

The verdict does not change. The trace of a part of speech in the cores of labels dissolved after checking for word length; the ending does not sort a word into a class; a paragraph of the recipes does not behave like an entry about one thing.

### After splitting merged words (5 Oct 2026)

Everything above counts with words as they are written. On the carefully and loosely split text ([after the cut](po_rezu.md); FAKTA P44 to P49) the verdict does not change: morphology yes, syntax no.

- Tests P9 to P14 hold after the cut too, some a little more weakly.
- The row of section 1.1 "`l-`, `r-` … undecided" is decided: it is a cut-off piece. Words outside the five classes are 5% after the cut instead of 18%.
- Class P (bits) is a quarter of the words after the cut (26.5% instead of 11.4%) and forms classes of its own by surrounding. They are not auxiliary words of a language: they say half as much about the next word as the short words of the weakest language, and they chain.
- The beginning of a word does not sort a word into a class, just like the ending.
- The order of classes rises only inside written words (piece → rest); between written words it stays as it was.
- The [fifth review](../pozorovani/recenze_2026-10-05_e.md) weakened two things of that document. The order of classes above the seam is weaker after the cut than in six languages out of eight, not "a quarter of the weakest": over all words the manuscript has 75 thousandths of a bit and the languages after the same damage 93 to 333 (P46). And the coin test does not demonstrate that merged words are two words without a gap: the manuscript with shuffled words and a preserved seam comes out almost the same (P48). The verdict does not change because of this.
