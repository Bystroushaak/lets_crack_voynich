# Signs that are not there: where the transcription and the scan disagree

Almost all computational work on the Voynich manuscript starts from a transcription, not from the scans. The usual alphabet is **EVA** (European Voynich Alphabet), a set of Latin letters for the glyphs, and the usual full transcription in it is **ZL** (Zandbergen–Landini), a careful, line-by-line reading of the whole book. This page argues that a handful of the rare "letters" of EVA, as ZL uses them, are not letters of the script at all. They are places where the transcriber met an odd or sloppy stroke and wrote it down as a separate sign, out of caution or by mistake. On the scan they are ordinary, common glyphs.

Everything below can be checked by eye. Every claim comes with cut-outs from the scans, and every cut-out has its folio and line, so you can open the page and look for yourself.

Why it matters: if you count letters, build word lists or run statistics over ZL as it is, every one of these signs becomes a rare letter with a statistical life of its own. A word written `cheodam` in one place and `cheojam` in another counts as two different words. That is noise in the transcription, not structure in the text.

Whose reading this is: the alphabet below is RemoteFox's reading of the scans, worked out from October 2026 on. Where he is sure, it says so; where he hesitates, it says that too. ZL itself is not sloppy: it marks many of these places as uncertain with alternatives like `[d:j]`, and the table at the end counts how often it does.

## Why the wheel on f57v is a good test

Folio f57v has a wheel of four rings of signs. The second ring is a row of seventeen signs written **four times around**. Apart from place 9, where `f` gradually turns into `p`, the four copies are the same, so wherever the transcription reads one copy differently from the other three, the difference is in the reading, not in the parchment.

ZL reads the first copy of the row like this (its dots shown as spaces):

```
o l [d:j] r v x k m f @169;v t r @170; @171; y I @172;
```

and the other three copies with `d` at place 3 and `c` at place 16. So in a single row that repeats four times, ZL hesitates between `d` and `j` once, and once writes `I`, a sign that stands nowhere else in the whole transcription. Here is place 16 in all four copies, each turned upright:

![Place 16 of the row of seventeen on f57v in the four copies, left to right: ZL reads I, c, c, c](images/teorie/f57v_sestnacty_znak.jpg)

The skeleton is the same in all four: a stroke to the right at the top and from its left end a stroke down. The first copy is just not finished at the bottom. **It is one sign written four times, and the hand slipped on the first one.** RemoteFox reads it `e` in all four (the reason is the section on a bare `c` below).

All the places where we read the wheel differently from ZL, fourteen of them, are cut out of the scan with their neighbours in one picture on the [wheel analysis page](remotefox_analyza_kola.md#where-we-read-the-wheel-differently-from-the-transcription):

![Every place where we read the wheel on f57v differently from the transcription, cut out of the scan with its neighbours](images/teorie/f57v_cteni_jinak.jpg)

The wheel is the clearest case because it repeats itself. The rest of this page goes to the main text of the book, where the same signs turn up.

## The alphabet in short

The signs of the script, as RemoteFox reads them, are the common EVA glyphs: `o` `e` `y` `a` `d` `l` `k` `t` `r` `s` `n` `q` `i` `p` `f` `m` `x` `v`, the benches `ch` and `sh`, the gallows in a bench `cth` `ckh` `cph` `cfh`, and on the wheel four signs that ZL writes only as numbers (169 to 172). The full table, sign by sign, is on the [alphabet page](remotefox_abeceda.md).

These rare EVA signs, as ZL uses them, are not signs of the script:

| ZL writes | on the scan it is | how sure |
|---|---|---|
| `j` | `d` (most places), a few times `l` | RemoteFox, 12 Oct 2026: "`j` is in all cases either `d` (the majority) or `l`" |
| `I` | `e`, a slipped stroke of the same sign | the four copies of the row on the wheel, above |
| a bare `c` before a gallows (`cty`, `qocky`) | `e` written from below and joined to the gallows | his reading of ten random places: six `e`, two a spoiled `ch`/`ckh`, one `a`, one `d` or `e` |
| a lone `h` after a bench or a gallows (`cthhy`, `chckhhy`) | `e` | RemoteFox, 12 Oct 2026: "the lone `h` of the transcription is `e` every time" |
| `g` at the end of a word | `m`, slightly distorted | RemoteFox, 12 Oct 2026: "`g` is a slightly distorted `m`. Anyone who really looks sees it." |
| `b` | the ending `-in` (`n` after a run of `e`) | RemoteFox, 12 Oct 2026 |
| `u` | the ending `-an` | RemoteFox, 12 Oct 2026 |

And one pair that is real but often confused:

| ZL writes | on the scan it is | how sure |
|---|---|---|
| `r` and `s` | two different letters, but ZL often swaps them or cannot decide | RemoteFox, 21 Oct 2026: "in many places it is clearly visible that there is a difference"; on folio f66r 9 of the 14 words where his reading differs from ZL differ in exactly this |

`z` (nine times in ZL) is left open: two places he does not know, one is `m`.

## How the cut-outs were made

Each line of the main text has a box on the scan. The line is straightened, its words are found as runs of ink and matched to the words of ZL in order, and the word is cut out with a little of its neighbours. A red line under the cut means the word was found this way. A cut without the red line is placed by the order of the letters along the line; it is wider, and it was kept only where the word is plainly there. Every cut was looked at, and cuts that showed the wrong word or a word cut in half were thrown out, so some panels have fewer than ten pairs. The script is `scripts/figures/eva_errors_figure.py`, its output with the list of all places is `data/results/2026-12-17_eva_errors_figure/eva_errors_figure_run.txt`.

In the pair panels below, the **left** cut of each pair is a word where ZL writes the rare sign and the **right** cut is the same word somewhere where ZL writes the common sign (a "twin"). Where the book has no twin, the right cut is a word from the same page with the common sign in the same position. Compare the two strokes, not the labels.

## `j` is `d`

ZL writes `j` in nine words of the paragraph text, and hesitates between `j` and `d` eight more times (`[d:j]`, `[j:d]`), one of them on the wheel row above.

![Words where ZL writes j, each next to a word where ZL writes d: olchaj and skaiiodar (f6r), jajy and dady, cthoj and qod (f24r), ajam and dair from the same line f105r.32, arojy and arody](images/teorie/eva_errors_j.jpg)

`jajy` on f6v.4 is written exactly like `dady` on f21r.6, and `arojy` on f106r.4 like `arody` on f105r.1. In `olchaj`, `cthoj` and `ajam` the "`j`" is the same loop with a tail as the `d` of the word next to it.

Five pairs, not ten: the book has only nine such words. Of the other four, three have a line box that ends before the word (`osoj` f96v.1, `aiijy` f105r.31) or cuts it in half (`cheojam` f88r.10), and one stands on a line without a box. The eight lines with every `j` marked in place are on the [alphabet page](remotefox_abeceda.md#b-j-u-z).

## A bare `c` is `e` before a gallows

In EVA `c` is normally the left half of a bench (`ch`, `cth` …). ZL nevertheless writes a bare `c` right before a gallows in 79 words of the paragraph text (`cty`, `cto`, `qocky`). The same book writes `ety`, `eky`, `qoeky`. On the scan they are the same thing: a small arc written from below, its stroke running on into the gallows.

![Words where ZL writes a bare c before a gallows, each next to its twin with e: cty and ety twice, qocky and qoeky (neighbouring lines of f104v), ckey and ekey, chcty and chety, chctchy and chetchy, shckeey and shekeey (neighbouring lines of f68v2), sheckeey and sheekeey](images/teorie/eva_errors_c.jpg)

The pair `qocky` (f104v.7) and `qoeky` (f104v.8) stand on neighbouring lines of the same page; so do `shckeey` and `shekeey` on f68v2. The same scribe wrote the same word twice, and the transcription spelled it two ways.

Not every bare `c` is this. Of ten random ones RemoteFox read six as `e` before a gallows, two as a spoiled `ch` or `ckh`, one as `a` and one as `d` or `e` ([the ten places](remotefox_abeceda.md#gallows-in-a-bench-as-a-compound)). What none of them is, is a separate letter `c`.

## A lone `h` is `e`

In EVA `h` is normally the right half of a bench or of a gallows in a bench. ZL writes an extra lone `h` right after one in 87 words of the paragraph text: `cthhy`, `chckhhy`, `qockhhy`. The same words with `e` in that place are common (`cthey` alone stands 49 times).

![Words where ZL writes a lone h after a bench or a gallows, each next to its twin with e: cthhy and cthey (twice), cthhody and ctheody, qockhhy and qockhey, chckhhy and chckhey (twice), shockhhy and shockhey, shocthhy and shocthey, qocthhy and qocthey, chcphhy and chcphey, shcthhy and shcthey](images/teorie/eva_errors_h.jpg)

Five of the eleven pairs stand on the same page (`f87v.10` and `f87v.6`, `f90v1.4` and `f90v1.5`, `f87r.3` and `f87r.10`, `f99v.10` and `f99v.34`, `f113r.2` and `f113r.19`). The sign after the gallows is the same small arc `e` in both cuts. Ten more random places, each in its line, are on the [alphabet page](remotefox_abeceda.md#h).

## `g` is `m`

ZL writes `g` at the end of 115 words of the paragraph text, and hesitates between `g` and `m` 21 more times. Both are the same final stroke, once standing on a straight stroke (`m`) and once on a small arc (`g`) ([write-up](remotefox_abeceda.md#the-sign-b-is-probably-n-after-a-run-of-e)).

![Words where ZL writes a final g, each next to its twin with m: chag and cham (f3r), arag and aram, chokag and chokam, daig and daim, oteog and oteom, rag and ram, cheog and cheom, dchog and dchom, cthog and cthom, qokeog and qokeom](images/teorie/eva_errors_g.jpg)

`chag` and `cham` stand two lines apart on f3r. In the other pairs it is the same word on another page; the final stroke is the same shape.

On the wheel ZL reads a mark `g` in the outer ring; RemoteFox reads it `m` (9 Oct 2026: "there is no `g` there, there is `m` instead"), and `m` is the eighth sign of the row.

## `b` is `-in`, `u` is `-an`

ZL writes `b` fifteen times, every time at the end of a word right after two or three `e` (`oleeeb`, `cheeb`, `qokeeeb`). On folio f4v the `b` of line 8 is the same upstroke with which `otaiin` and `shtaiin` end two and three lines lower, that is `n`; only the strokes before it differ (`e` instead of `i`):

![The first word of line f4v.8, which ZL reads oleeeb, and below it otaiin and shtaiin from the same folio](images/pismo/znak_b_f4v.png)

ZL writes `u` nine times, almost always as the last sign of a line (`tu`, `du`, `dareu`, `teedu`); RemoteFox reads it as `-an`. Both are shown line by line on the [alphabet page](remotefox_abeceda.md#b-j-u-z).

## `r` and `s`: two letters that ZL confuses

Here the claim is the opposite one: `r` and `s` are both real letters, and RemoteFox keeps them apart. But they share the same hook at the top and differ only in the stroke below it, and ZL often cannot tell them apart or picks the wrong one. ZL itself marks the choice as uncertain 118 times (`[r:s]` 42 times, `[s:r]` 76 times).

On folio f66r, which RemoteFox transcribed himself from a printed copy, 9 of the 14 differences in letters between his reading and ZL are in this hook (the list includes two words of the column beside the text and one `r` against `n`):

![Places of folio f66r where the readings differ in the hook: r against s, and r against n; ZL in blue, RemoteFox in red](images/teorie/f66r_papir_hacek.jpg)

Most of them are not plain errors of ZL: at four places ZL itself hesitates and he decided (`sals`, `f(ch)edys`, `dard`, `ry`), at three ZL is sure and he hesitates (`(ch)eta{r/s}`, `dai{r/s}`, `{r/s}aiir`), and at one he reads `s` where ZL reads `r` (`sholfosdaiin`). The point is not that ZL got them wrong, but that an analysis that rests on the difference between `r` and `s` stands on one of the least certain readings of the transcription. The full comparison is on the [f66r transcription page](remotefox_f66r_alt_prepis.md#how-it-differs-from-the-zl-transcription).

## Words RemoteFox reads differently

Besides f66r, he has read three more pages himself (f49v, f58r, f85r1). Where his letters differ from ZL and the word could be cut cleanly:

![Words where RemoteFox's reading differs from ZL in its letters: qoctaiin as qoetaiin (f58r), kchody, sholfordaiin, saiir and chckhhy on f66r, and daror, qokeeodaiin, daiir and aiin on f85r1; ZL in blue, RemoteFox in red](images/teorie/eva_errors_his.jpg)

Some of these are the signs above (`qoctaiin` → `qoetaiin` is a bare `c`, `chckhhy` → `chckhey` a lone `h`, `sholfordaiin` → `sholfosdaiin` the hook). Others are the number of strokes in the `a` family (`daiir` → `daiin`, `aiin` → `ain`) or a vowel (`daror` → `darar`). They are his reading, not a correction everyone has to accept, and `{a|b}` means that he hesitates himself.

## How often it happens

Counts over ZL: words of the paragraph text that hold the sign (labels and ring texts left out), and the places anywhere in the transcription where ZL itself writes an alternative between the two signs. Counting occurrences, nothing more.

| ZL sign | words in paragraph text | ZL marks the choice as uncertain | on the scan |
|---|---|---|---|
| `j` | 9 | 8 (`j` / `d`) | `d`, a few times `l` |
| `I` | 0 (1 on the wheel) | – | `e` |
| bare `c` before a gallows | 79 | 0 | mostly `e` |
| lone `h` after a bench or a gallows | 87 | 0 | `e` |
| final `g` | 115 | 21 (`g` / `m`) | `m` |
| `b` | 15 | – | `-in` |
| `u` | 7 | – | `-an` |
| `r` / `s` | – | 118 | two letters, often swapped |
| `ch` / `ee` | – | 28 | (ZL hesitates between a bench and two `e`) |

The counts on the [alphabet page](remotefox_abeceda.md) are somewhat higher (for example 231 lone `h`, 150 `g`, 13 `j`), because they include labels, circles and rosettes and every position of the sign, not only the ones counted here.

What follows for anyone working from ZL: read `j` as `d`, a bare `c` before a gallows and a lone `h` after one as `e`, final `g` as `m`, `b` as `in` and `u` as `an`, and treat `r` against `s` as uncertain. The project's own reading layer does this; a normalized copy of the transcription with these substitutions is `data/ZL3b-n_normalized.txt` ([alphabet page](remotefox_abeceda.md), "The transcription without those signs").

## Where to read more

- [Alphabet: what we know about each sign](remotefox_abeceda.md): the canon, sign by sign, with the line-by-line pictures for `j`, `h`, `b`, `u`, `z` and the bare `c`.
- [Analysis of the wheel on f57v](remotefox_analyza_kola.md#where-we-read-the-wheel-differently-from-the-transcription): the fourteen places where we read the wheel differently from ZL, with the picture of all of them.
- [Folio f66r: RemoteFox's transcription from paper](remotefox_f66r_alt_prepis.md): a second, independent reading of a whole page and how it differs from ZL.
