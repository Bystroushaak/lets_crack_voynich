# The Manuscript, the Script and the Transcription

For readers who do not know the Voynich manuscript: what it is, where it came from, what its script looks like and how one makes from it a text that can be computed with. The historical data in this chapter are from the literature, we have not verified them in the project; our own measurements begin only in `PROPERTIES.md`.

## What it is

A book written in an unknown script that nobody has read. It lies in the library of rare books and manuscripts of Yale University (Beinecke Library) under the shelfmark MS 408 and is entirely scanned and freely viewable. We have the scans here too, with the transcription of the folio under the picture: [how to view the manuscript](#how-to-view-the-manuscript).

- **Material:** parchment, about 23 × 16 cm, roughly 240 pages. Part of the folios is missing (the numbering goes up to 116, the preserved folios are around a hundred) and several folios are foldouts. Missing are the numbers f12, f59 to f64, f74, f91, f92, f97, f98, f109, f110 (ZL transcription, page headers). Of quire H (f57 to f66) only the outer double leaf f57/f66 (the wheel and f66r) and f58/f65 remain; three inner double leaves f59 to f64, twelve pages between the wheel and f66r, are missing. The foliator still numbered them, they were lost only after him (assumption: he did not skip numbers).
- **Age:** radiocarbon dating of the parchment (2009) gave the years 1404–1438. The script and the numbering of the quires correspond to the 15th century.
- **Where it was made:** unknown. The drawings (walls with swallowtail battlements, clothing) point to northern Italy or its surroundings.
- **Who wrote it:** five scribes; in detail in `SCRIBES.md`.
- **Extent of the text:** about 35 thousand words. The script is fluent and [almost without corrections](docs/pozorovani/opravy.md).

## What is in it

By the drawings the book divides into sections. The names are working ones; what is really in the sections, nobody knows.

**Herbal.** On every page one plant and text around it. The plants mostly cannot be identified; among the few recognized is the violet on f9v.

![f9v, herbal](data/scans/f9v.jpg)

**Baths.** Naked figures in tubs and pools connected by pipes, with [labels at the figures](PROPERTIES.md#labels-and-pictures).

![f78r, baths](data/scans/f78r.jpg)

**Circles: astronomy, zodiac, cosmology.** Circular diagrams with text along the perimeter; for the zodiac a sign in the middle and figures with labels around.

![f67r, circular diagram](data/scans/f67r.jpg)

**Pharmacy.** Vessels and next to them roots and leaves, [a word at every piece](docs/popisky/f88r.md).

![f88r, pharmacy](data/scans/f88r.jpg)

**Recipes.** The end of the book: pages with text only in short paragraphs, stars at the margin.

![f103r, recipes](data/scans/f103r.jpg)

## Where it came from

What happened to the book in the first two hundred years is not known. The first certain trace leads to Prague.

- **Around 1600, Prague.** On the first page, under ultraviolet light, the name of Jakub Hořčický of Tepenec is visible, a pharmacist and chemist of Emperor Rudolf II. According to a later letter, Rudolf himself bought the book for 600 ducats; that is a second-hand statement.
- **1639.** The Prague alchemist Jiří Bareš writes to the scholar Athanasius Kircher in Rome that he has a book in an unknown script and asks for help with deciphering it. It is the first preserved mention of the manuscript.
- **1665.** Jan Marek Marci, a physician and rector of the Prague university, who inherited the book from Bareš, sends it to Kircher. The cover letter contains the story about Rudolf and a conjecture that the author is Roger Bacon.
- **Until 1912** it lies with the Jesuits in Italy.
- **1912.** It is bought by the antiquarian Wilfrid Voynich; hence the name. After him it was held by his wife Ethel, then other owners, and in 1969 the antiquarian H. P. Kraus donated it to Yale University.

Rudolf II thus at most bought the manuscript. It was made 150 years earlier, so a forgery produced for the emperor it cannot be.

## Who tried to read it

Almost everybody who was interested in ciphers. The philologist William Newbold announced in 1921 a decipherment via microscopic strokes in the letters; it turned out that he read cracks in the ink. The manuscript was dealt with by the leading military cryptologists of the 20th century (William Friedman, John Tiltman) and they did not break it. Prescott Currier noticed in the 1970s that the text has two forms, which are still called "language" A and B. Lisa Fagin Davis in 2020 distinguished by the shape of the script [five scribes](SCRIBES.md). Every few years somebody announces a decipherment; none has passed the check of others.

This project tries to read it: it takes the wheel on f57v as an enciphering aid and looks for how it is used to encipher; the measurement of the text serves as a narrowing of the search. What it cannot be is in `HYPOTHESES.md`, how we measure and crack in `docs/distributed/system.md`.

## The script

The signs that commonly repeat number about twenty to twenty-five. They resemble no known alphabet, although individual shapes recall Latin abbreviations and numerals of the time. It is written left to right, in lines, with words separated by a space. The space is not equally firm everywhere, though: short pieces such as `l`, `ol`, `r` or `ar` are written once separately and another time together with the next word (see [transcription](#transcription)).

An overview of the signs and of the letters by which the transcription writes them, for printing on one A4 page: [table of the script as a PDF](images/pismo/abeceda_k_tisku.pdf). For every sign stands its letter, a black drawing (the first sample traced, so that the table can be printed in black and white), two to three samples from the scans and how many times the sign occurs in the whole transcription. The scale is one throughout the table, so one can see how tall the signs are against each other. The drawings of pale rare signs (`cfh`, `b`, `u`, `z`) are rough; for them the sample next to it holds.

![table of the script for printing](images/pismo/abeceda_k_tisku.png)

### Where the transcription gets its signs

The alphabet of the transcription (EVA) and its extension by numbered signs is described by René Zandbergen's website: [explanation of the transcriptions](https://www.voynich.nu/transcr.html), [table of basic signs](https://www.voynich.nu/img/extra/eva01.gif), [table of numbered signs](https://www.voynich.nu/img/extra/eva01x_RZ.gif) and [description of the file format](https://www.voynich.nu/software/ivtt/IVTFF_format.pdf). The tables there are drawn in a script made after the manuscript; the crops here are directly from the scans.

Several things that are visible in the script at first glance:

- **Tall signs with loops** (they are called gallows): four shapes that protrude above the line. In a word there is at most one.
- **Signs with a fixed place:** [the shape similar to a four stands only at the start of a word](docs/archiv/EXPERIMENTY_do_2026-10-29.md#maji-znaky-pevne-misto-ve-slove), the shape similar to a nine mainly at the end.
- **Rows of short strokes** ended by a little arc, at the end of words.
- **Ornamented first lines of paragraphs** with elongated gallows.

One line of the manuscript with the letters of the transcription under every sign:

![f82r.6, signs with transcription](images/paralely/f82r.6_popis.png)

## Transcription

For the text to be computed with, the picture must be converted into letters. It is done by hand: a person looks at the page and writes down every sign with an agreed Latin letter.

**EVA.** The most widespread agreement is called EVA and was proposed in the late 1990s by René Zandbergen and Gabriel Landini. The letters are chosen to resemble the sign a little and so that the words can be pronounced. Nothing more: `qokeedy` is not a pronunciation, it is a name for a shape. When in this project it says that a word "ends in `-y`", it means "ends in a sign similar to a nine".

**One letter is not always one sign.** EVA writes individual strokes, so some signs of the manuscript have two or three letters in the transcription: `ch` and `sh` are one shape, `ckh` and `cth` are a gallows grown into `ch`, a row of strokes is `i`, `ii` or `iii`. The older measurements of the shape of the text therefore read `ch`, `sh`, `ckh`, `cth`, `cph`, `cfh` and runs of `i` as one sign. The crackers and the sieve read the manuscript in the wheel alphabet ([Alphabet](remotefox/remotefox_abeceda.md)): `ch` are two `e`, a sign written into a bench is `e` + sign + `e`, `sh` is a bench with `s`, `r` or `d`, family `a` (`aiin`, `ain`, `ar`, `al` …) is one sign, `k` and `t` two letters; all readings of a word are alternatives.

**The file we measure from.** The transcription of Zandbergen and Landini, version 3b of 13 May 2025: `data/ZL3b-n.txt`, 227 pages. A line of the manuscript in it looks like this:

```
<f82r.6,+P0>      sar.shedy.qol.shedaiin.sheckhy.okal.sheky.qotaiin.chedol
```

- `f82r` is the page: folio 82, front side (`r` recto, `v` verso). `.6` is the sixth line on the page.
- `P` means a line of a paragraph; labels at pictures have `L`, texts in circles `C`.
- A full stop is a space that the transcriber considers certain, a comma an uncertain space. We take both as a word boundary and for the main results we check that they hold even with certain spaces only.
- For every page the header gives the section, the form of the text (A or B), the scribe, the quire and the parchment sheet.
- How the lines of the transcription fit the script can be seen on the scan page in the gallery: the transcription of the folio is under the picture and on 194 folios it appears on hovering the mouse over a line ([how to view the manuscript](#how-to-view-the-manuscript)).

**What the transcription cannot do.** The decision what is one sign and where there is a space was made by a person, and everything else stands on it. That is why we verified a part of the things directly on the scans: that `k` and `t` are different signs by shape, that the strokes in `aiin` are real strokes, that [spaces can be largely guessed from the surrounding signs](docs/archiv/EXPERIMENTY_do_2026-10-29.md#je-mezera-dana-okolnimi-znaky) (`docs/FACTS.md`, rows B6 and E11; `docs/reserse/glyph_results.md`).

**The space and glued words.** [A short piece is written together with the next word depending on which it is](docs/archiv/EXPERIMENTY_do_2026-10-29.md#jsou-slita-slova-chyba-pisare-nebo-zpusob-psani-mezer): `l` in 90 % of cases, `ol` in 71 %, `ar` in 31 %. Where such a piece stands separately, transcribers have an uncertain space in 36 to 62 % of places; in the whole text in 8 %. It is thus a habit in the writing of spaces, not an error of the transcription or of the scribe, and a "word" of the transcription is quite often two words without a space. The vocabulary of the manuscript is thereby about twice as large as what comes out after splitting (`docs/FACTS.md`, rows A17 to A19 and A22).

**Four forms of the same text.** The transcription is never rewritten. Every word is in one table (`data/corpus/tokens.tsv`, 39,026 words) with its position and with what each edit makes of it, and measurement is done on four basic forms: as written, cleaned, carefully split and freely split (two more, into separate words and the bucket corpus, are in `docs/distributed/korpusy/korpusy.md`). Line f50r.4 of hand 2:

| form | text | what changed |
|---|---|---|
| as written | `tchdy qokas chedy qokchdy qokaiin or ar alol keodaiin ols` | nothing |
| cleaned | `chdy qokas chedy qokchdy qokaiin or ar alol keodaiin ols` | gone are the extra sign before the first word of a line or paragraph and the words with a rare sign (2.3 % of words) |
| carefully split | `chdy qokas chedy qokchdy qokaiin or ar al ol keodaiin ol s` | glued words split where the manuscript itself writes the piece also separately (17.9 % of words) |
| freely split | `chdy qokas chedy qokchdy qokaiin or ar al ol keo daiin ol s` | every word that can be composed of two words of ordinary structure is split (24 % of words); an upper bound, it cuts wrongly too |

The extra sign is real: the rule that takes it off only when an ordinary word remains after it affects 24.1 % of the first words of a line (`y`, `d`, `t`, `s`, `p`) and 45.5 % of the first words of a paragraph (`p`, `t`, `k`, `f`); of the second words of a line, where it should not be, 2.1 %. The rule is reliable for `y`, `d` and `s`; for `t` and `p` it hardly tells the start of a line from the inside (`docs/FACTS.md`, row A21). And it does not belong only to the left margin of the page: [the first word after a drawing that interrupts a line](docs/archiv/EXPERIMENTY_do_2026-10-29.md#zacina-pisar-za-kresbou-znovu-jako-na-zacatku-radku) starts on `d`, `y`, `s` almost as often as the first word of a line (42 % and 48 %; a word inside the same lines 16 %; row A35). The rule of the extra sign affects 10.4 % of words after a drawing; in the same count it affects 18.4 % of the first words of lines that do not start a paragraph and 1.0 % of the second words of a line ([fourth review](docs/pozorovani/recenze_2026-10-06_b.md)). In detail in `docs/distributed/korpusy/korpusy.md` and `docs/pozorovani/normalizovany_korpus.md`; what the splitting does to the properties of the text is in `PROPERTIES.md`.

## Two forms of the text: A and B

Whoever puts a page from the herbal beside a page from the baths sees the same script but different words. In the 1970s Prescott Currier noticed it and called it "language A" and "language B". The word language is misleading and stayed only from habit; it is better to say two forms of the same text. The transcription states for every page which form it belongs to.

**What it looks like.** Two lines of form A (herbal, f3r) and two lines of form B (baths, f78r):

```
A:  ycheor chor dam qotcham cham
    ochor qocheor chol daiin cthy

B:  qokeedy qokedy shedy tchedy otar olkedy dam
    qckhedy cheky dol chedy qokedy qokain olkedy
```

In A `chol`, `chor`, `daiin` keep returning. In B `chedy`, `shedy`, `qokeedy`, `qokedy`. A few lines are enough and one can tell by sight.

**How much of what.** Form A has 114 pages and about 11 thousand words of ordinary text, form B 83 pages and 23 thousand words. Thirty pages (mainly circles and labels) are not assigned.

| | A | B |
|---|---|---|
| most frequent words | `daiin` 4.4 %, `chol` 2.4 %, `chor` 1.6 % | `chedy` 2.1 %, `ol` 1.8 %, `shedy` 1.8 %, `qokeedy` 1.3 % |
| words containing `ed` | 0.3 % | 20.7 % |
| words ending in `-dy` | 6.6 % | 23.8 % |
| words ending in `-ol`, `-or` | 24.3 % | 10.9 % |
| words starting with `qo-` | 9.7 % | 17.6 % |
| `ch`/`sh` followed by `o` (`cho-`, `sho-`) | 14.1 % | 2.9 % |
| `ch`/`sh` followed by `e` (`che-`, `she-`) | 7.9 % | 14.9 % |
| words containing `lk` | 0.3 % | 4.2 % |

The simplest identifying mark is the group `ed`: in A it is almost absent, in B every fifth word has it.

**Where which is.**

- **A:** most of the herbal and the whole pharmacy. Written by hand 1.
- **B:** baths, the recipes at the end of the book, a smaller part of the herbal. Written by hands 2, 3 and 5.
- In the herbal pages A and B are mixed, but not at random: [a whole parchment sheet is always one form and one hand](docs/archiv/EXPERIMENTY_do_2026-10-29.md#je-jednotkou-arch-pergamenu). When the sheets were assembled into the book, pages A and B ended up next to each other.
- Hand 3 wrote mainly B, but also 750 words of A.

**What it is not.** [Neither two different languages nor two different ciphers.](docs/archiv/EXPERIMENTY_do_2026-10-29.md#jsou-a-a-b-dva-jazyky)

- The vocabulary is to a large extent shared. The words that occur in both forms cover three quarters of the text of A and two thirds of the text of B.
- The cores of words are the same and have the same favourite endings. The difference is in which ending is currently in fashion: part of the endings with `o` in A corresponds to endings with `e` in B (`chol` ↔ `chedy`).
- All the rules described in `PROPERTIES.md` hold in both forms: the fixed places of signs, the word structure, the marks of lines, no word connection. They differ in [the strength of the seam between words](PROPERTIES.md#seam-between-words) (strong in B, weak in A) and a few rows in the table "after which ending which start comes". After splitting glued words the word connection differs too: in A it remains almost zero (0.007 bit), in B it rises to 0.033. It is made by the cut-off short pieces, of which there are more in B (the careful cut splits 13.0 % of words for hand 1, 17.8 and 21.1 % for hands 2 and 3); between whole words 0.006 bit remains in B (`docs/FACTS.md`, row A19). How much of that rise is manufactured by the cut itself cannot be separated: a text in which the signs of every word are shuffled has 0.022 to 0.027 bit after the careful cut (row C13, [fifth review](docs/pozorovani/recenze_2026-10-05_e.md)).
- The distance between A and B is smaller than the fluctuation inside A alone, and much smaller than between two related languages.
- Since 5 Oct it is measured in a second way too, by one set of 36 measures: form A has 24 measures in the range of form B and B 25 in the range of A. Twelve pairs of works in the same real language have 14 to 31, related languages 13 to 25, distant and unrelated 8 to 20 ([ruler](docs/distributed/korpusy/srovnani.md#a-ruler-between-languages); `docs/FACTS.md`, row C15). A and B are thus at least as close as an ordinary pair of works in one language. More does not follow from it: the bands overlap and just like A against B comes out Hebrew against Arabic (23 and 25), two related, similarly written languages. The ruler does not tell one language from two ([fifth review](docs/pozorovani/recenze_2026-10-05_e.md)); part of the measures is moreover tailored to the signs of the manuscript and one procedure written by two people would give the same on two things.

**What it is then.** It is not known for certain. The numbers say this:

- **[The transition is smooth, with two humps.](docs/archiv/EXPERIMENTY_do_2026-10-29.md#je-prechod-a-b-plynuly-nebo-skokovy-prepinac-cho-che)** When for every page the share of `che-` against `cho-` is computed, most pages lie near one of the ends, but a quarter between them (late herbal A, pharmacy, herbal B). Between "pure A" and "pure B" there are intermediate stages.
- **[It goes with the sheet and the hand, not with the picture.](docs/archiv/EXPERIMENTY_do_2026-10-29.md#jde-text-za-obrazkem-nebo-za-vyrobni-davkou)** Pages of the same sheet have the same form, even though they are far from each other in the book.
- **The style of a hand is stronger than the form.** Hand 3 has its seam and its habits at the end of a line in both A and B.
- **The seam and the word length are not made by the page layout.** After every drawing that interrupts a line it starts anew as at the start of a line (row A35 in `docs/FACTS.md`), and form A is mainly on herbal pages, where a drawing interrupts a third of the lines (recipes none). We therefore wrote on 5 Oct that part of the difference between A and B may be just this. An honest test is to take both forms from pages with the same layout, that is from the herbal (3,406 words each): seam 0.147 against 0.217 bit and word length 3.76 against 4.21 signs differ even there. Two other measures that we gave as a difference of A against B are, however, a difference of sections: `qok` after `-y` is 29 % in herbal A and 35 % in herbal B, seventy percent only in the baths and recipes ([extreme corpora](docs/pozorovani/krajni_korpusy.md#do-a-and-b-make-a-difference-of-page-layout); row A48 after the [fifth review](docs/pozorovani/recenze_2026-10-05_e.md)). Herbal B is a small sample and the part of a line on one side of a drawing was not measured as a separate line.

It fits a habit that changed: either in time (one workshop that wrote first in its own way and then differently), or between people (each scribe had his preference). For two contents (another topic = other words) it fits worse, because the same topic according to the drawings, the herbal, exists in both forms. In detail in `SCRIBES.md` and in `docs/FACTS.md`, rows H1, H2 and H7; in the literature René Zandbergen has followed it since 1998.

## How to view the manuscript

All the scans that are in the project are in the [gallery of scans](data/scans/). Every scan has a page of its own; a link to a scan from anywhere in these documents leads to it, not to the image file. Example: [f76r](data/scans/f76r.jpg), [f79r](data/scans/f79r.jpg).

- **Transcription under the picture.** Under the scan there is the section "Transcription": the lines of the script as the ZL3b transcription has them, with the line label. 202 scans of 215 have text; the rest are covers and pages without text. For foldouts several folios in a row are under one scan.
- **Transcription right over the script.** On 194 folios (3,761 of 4,130 lines of paragraph text) hovering the mouse over or tapping a line of the script shows its transcription and the same line is highlighted in the section "Transcription"; it works the other way round too. On 41 folios the lines are as the finder found them, on 153 a hand corrected something afterwards (a line that is not there, a line that is missing, or a word that the box missed); the page says so for them. On foldouts each page has its lines on a common image. Labels at drawings have it on 48 folios (878 labels).
- **A link to a line and to a word.** The address of the scan page with a line anchor (for example `…/f4v.jpg.html#f4v.8`) highlights the line in the picture and in the section "Transcription" and scrolls to it in the picture. Tapping a line or a word in the transcription puts its link into the browser's address bar, and likewise tapping a word in the bubble over a pinned line in the picture; a word has the address of the line and its order in it (`#f4v.8.1` is the first word), a word being what stands between full stops and commas. For a word the whole line of it is highlighted in the picture and the word itself only in the bubble with the transcription: where on the scan the word stands, the layer does not know.
- **Scan size.** The scan is shown up to 130 % of the window height (formerly 88 %) and the toggle "real size of the scan" above it shows it point for point, from the original file; the layer of lines fits in both sizes. It shrinks back with the same toggle or with the button "shrink the scan", which stays in the upper right corner of the window in the enlarged state.
- **Where it does not work.** On 32 folios the lines were not searched for: 20 have no paragraph text, 6 have text in columns, 4 have text rotated or written into the sectors of a circle (f67r2, f67v2, f85r2, f86v3) and 2 in a circle. One folio did not pass (f75r, two columns around a drawing). The page says so for them and the transcription is only under the picture.
- **What to watch out for.** The box shows a line as a whole, not the words; its ends are approximate and it may reach into a drawing. That the box holds the whole line passed three tests on 8 Oct: lines interrupted by a drawing (299 lines, 15 added), line ends and spaces inside a line according to ink that does not lie in any box (441 lines, 137 added), and ten lines I added myself during the check. What those tests do not see, and what may therefore still be missing somewhere: a faded word (f58r.9 had two), a word with a tall conjoined sign or a word joined to a star in the margin, the very first sign of a line and a word that lies in the box of the neighbouring line. The test of the ends catches 94 % of artificially shortened boxes. The words were added by subagents from crops; afterwards I saw a sample, about ten lines and four whole folios, not everything. The pairing of lines with the transcription is guarded by checks of counts, lengths and spacings; a planted error (lines paired one apart) it catches in 91 %.
- **Where a picture is from.** The page of every picture says at the top what it is and how it was made, and below that in which documents it is used and mentioned. A crop links to its scan and a scan has a list of the pictures made from it.

## What to read next

- **The website voynich.nu** (René Zandbergen): the most complete overview of the history of the manuscript, its description, transcriptions and analyses.
- **Images of the whole manuscript** in the digital library of Yale University (Beinecke MS 408).
- **The bibliography:** `docs/reserse/LITERATURA.md`, two hundred items by topic (overviews, the manuscript as an object, transcriptions, statistics of the text, ciphers and generators, pictures, announced decipherments), with links and with a note on how each item is documented. It is not complete: missing are mainly older prints, works outside English and most blogs and forums.
