# Signs that are not there: where the transcription and the scan disagree

Almost all computational work on the Voynich manuscript starts from a transcription, not from the scans. The usual alphabet is **EVA** (European Voynich Alphabet), a set of Latin letters for the glyphs, and the usual full transcription in it is **ZL** (Zandbergen–Landini), a careful, line-by-line reading of the whole book. This page argues that a handful of the rare "letters" of EVA, as ZL uses them, are not letters of the script at all. They are places where the transcriber met an odd or sloppy stroke and wrote it down as a separate sign, out of caution or by mistake. On the scan they are ordinary, common glyphs.

> !! This means that anyone who uses raw EVA blindly can have a hard time decoding anything, since they are working with its mistakes.

Everything below can be checked by eye. Every claim comes with cut-outs from the scans, and every cut-out has its folio and line, so you can open the page and look for yourself.

Why it matters: if you count letters, build word lists or run statistics over ZL as it is, every one of these signs becomes a rare letter with a statistical life of its own. A word written `cheodam` in one place and `cheojam` in another counts as two different words. That is noise in the transcription, not structure in the text. It matters most at the ends of words: `an`, `ain`, `aiin` are one of the most common building units of the text, and `n` follows very specific rules of its own in the statistics. Several of the rare signs below are exactly such endings, misread.

Whose reading this is: the alphabet below is our reading of the scans, worked out from October 2026 on. Where we are sure, it says so; where we hesitate, it says that too. ZL itself is not sloppy: it marks many of these places as uncertain with alternatives like `[d:j]`, and the table at the end counts how often it does.

Our readings do not all have to be right either. That is why everything here is a repeatable script: our readings of single words live in a data file ([`data/remotefox_word_readings.tsv`](../data/remotefox_word_readings.tsv)), every figure and count on this page is drawn from it and from ZL, and when a reading is corrected, all of it can be recomputed automatically.

We have not checked every page by hand, only the specific places that are separated and distinct enough, so outside them EVA, and REVA with it, can still hold many errors. Our own work rests mainly on the pages we have transcribed and checked: today [f49v](cteni/f49v.txt), [f58r](cteni/f58r.txt), [f66r](cteni/f66r.txt) and [f85r1](cteni/f85r1.txt). Each is a plain text file with one line of the page per row, `{a|b}` where we read either and `?` after an uncertain word. To load them, with ZL everywhere else and our single words from the file above, use the `box.sources` package of the repository (run from `data/` with `PYTHONPATH=../scripts`; its [README](../scripts/box/sources/README.md) lists the rest):

```python
from box import sources

page = sources.page("f66r")                # REVA: our reading of f66r
text = sources.pages()                     # REVA for the whole manuscript
zl = sources.page("f66r", reading="zl")    # ZL only, as it is
```

## The alphabet in short

We call the result **REVA** (RemoteFox's EVA, or revised EVA if you like): both the alphabet below and the text written in it, the dataset every tool of this repository reads. Where we have transcribed a page ourselves (today f49v, f58r, f66r and f85r1) REVA is that reading; everywhere else it is ZL, read with the substitutions this page argues for, except single words we have read from the scan where the rule would get them wrong (`data/remotefox_word_readings.tsv`; today `olchaj` on f6r.11, which is `olcham`, every word of the paragraph text where ZL writes `b` or `u`, and a few more).

The signs of the script in REVA are the common EVA glyphs: `o` `e` `y` `a` `d` `l` `k` `t` `r` `s` `n` `q` `i` `p` `f` `m` `x` `v`, the benches `ch` and `sh`, the gallows in a bench `cth` `ckh` `cph` `cfh`, and on the wheel four signs that ZL writes only as numbers (169 to 172). The full table, sign by sign, is on the [alphabet page](remotefox_abeceda.md).

![The signs of EVA as the ZL transcription writes them, with samples cut from the scans; in red the letters that are not signs of the script on the scan and what they are in REVA: c, h and I as e, j as d, g as m, b as n, u as an or in, z undecided.](images/teorie/eva_errors_alphabet_raw.png)

![The signs of REVA, each with a traced drawing, samples cut from the scans, how often ZL writes it, and in red the rare letters of ZL that are the same sign on the scan: c, h and I for e, j for d, g for m, b for n.](images/teorie/eva_errors_alphabet.png)

Both tables are ordered by how often ZL writes each sign. We made the same point in October, replying to a [chart of where the EVA letters stand in words](https://www.reddit.com/r/voynich/comments/1xg4qvq/) by u/xkortex on r/voynich: "This becomes very clear if you sort your diagram by number of usages" ([our comment](https://www.reddit.com/r/voynich/comments/1xg4qvq/comment/19ru4nux489nn/)). The letters in red are written from 1 to 278 times in the whole book; the signs they stand for, more than a thousand times each.

Two cases are not in red: `r` and `s` are both real letters, only often confused by ZL ([below](#r-and-s-two-letters-that-zl-confuses)), and `z` (nine times in ZL) is left open: two places we cannot read, one is `m`.

## How the cut-outs were made

Each line of the main text has a box on the scan. The line is straightened, its words are found as runs of ink and matched to the words of ZL in order, and the word is cut out with a little of its neighbours. A red line under the cut means the word was found this way. A cut without the red line is placed by the order of the letters along the line; it is wider, and it was kept only where the word is plainly there. Every cut was looked at, and cuts that showed the wrong word or a word cut in half were thrown out, so some panels have fewer than ten pairs. Where a word mattered and its line has no usable box, it was cut by hand from a box read by eye; those cuts have no red line either. The script is `scripts/figures/eva_errors_figure.py`, its output with the list of all places is `data/results/2026-12-17_eva_errors_figure/eva_errors_figure_run.txt`.

In the pair panels below, the **left** cut of each pair is a word where ZL writes the rare sign and the **right** cut is the same word somewhere where ZL writes the common sign (a "twin"). Where the book has no twin, the right cut is a word from the same page with the common sign in the same position. Compare the two strokes, not the labels. The panels for `b` and `u` show every word with the sign on its own, without a twin. Under each cut ZL's reading is in blue and ours (RF) in red where it differs, a bench in parentheses: `(ch)`, `(cth)`.

## `j` is `d` or `m`

ZL writes `j` in nine words of the paragraph text, and hesitates between `j` and `d` eight more times (`[d:j]`, `[j:d]`), one of them on the row of the wheel on f57v.

![Every word of the paragraph text where ZL writes j, each next to a word where ZL writes d where there is one: olchaj, which we read olcham, and olcham (f6r, f106v), jajy and dady, cthoj and qod (f24r), ajam and dair from the same line f105r.32, arojy and arody, aiijy and aiidy, cheojam and cheodam, osoj and odar from the same line f96v.1, and dar,ajy on f75r.](images/teorie/eva_errors_j.jpg)

These are all nine words. `jajy` on f6v.4 is written exactly like `dady` on f21r.6, `arojy` on f106r.4 like `arody` on f105r.1, and `aiijy` on f105r.31 like `aiidy` on f105v.31. In `cthoj`, `ajam` and `osoj` the "`j`" is the same loop with a tail as the `d` of the word next to it, and on f75r.26 `ajy` stands right after `dar` with the same `d`. ZL itself hesitates at two of them, `aii[j:d]y` and `cheo[j:m]am`; we read the second one, on f88r.10, as `cheodam`. `olchaj` on f6r.11 shows that the sign is not one letter at all: it looks a bit like `d`, but it is `m`, so it stands next to `olcham` from f106v.31. Four of the words (`aiijy`, `cheojam`, `osoj`, `ajy`) are cut by hand, because their line has no box or a box that misses the word. The eight lines with every `j` marked in place are on the [alphabet page](remotefox_abeceda.md#b-j-u-z).

## A bare `c` is `e` before a gallows

In EVA `c` is normally the left half of a bench (`ch`, `cth` …). ZL nevertheless writes a bare `c` right before a gallows in 79 words of the paragraph text (`cty`, `cto`, `qocky`). The same book writes `ety`, `eky`, `qoeky`. On the scan they are the same thing: a small arc written from below, its stroke running on into the gallows.

![Words where ZL writes a bare c before a gallows, each next to its twin with e: cty and ety, qocky and qoeky (neighbouring lines of f104v), ckey and ekey, chcty and chety, shckeey and shekeey (neighbouring lines of f68v2), sheckeey and sheekeey.](images/teorie/eva_errors_c.jpg)

The pair `qocky` (f104v.7) and `qoeky` (f104v.8) stand on neighbouring lines of the same page; so do `shckeey` and `shekeey` on f68v2. The same scribe wrote the same word twice, and the transcription spelled it two ways.

Not every bare `c` is this. Of ten random ones we read six as `e` before a gallows, two as a spoiled `ch` or `ckh`, one as `a` and one as `d` or `e` ([the ten places](remotefox_abeceda.md#gallows-in-a-bench-as-a-compound)). Two of the cuts first chosen for the panel are such benches, and in both ZL itself writes the signs as one ligature: `chctchy` on f111r.4 (`ch{ct}chy`) is `(ch)(cth)ey`, and `cty` on f93v.4 (`{cty}`) is `cthy`, the bench run together so that its bar goes on over the `y`. What none of them is, is a separate letter `c`.

## A lone `h` is `e`

In EVA `h` is normally the right half of a bench or of a gallows in a bench. ZL writes an extra lone `h` right after one in 87 words of the paragraph text: `cthhy`, `chckhhy`, `qockhhy`. The same words with `e` in that place are common (`cthey` alone stands 49 times).

![Words where ZL writes a lone h after a bench or a gallows, each next to its twin with e: cthhy and cthey (twice), cthhody and ctheody, qockhhy and qockhey, chckhhy and chckhey (twice), shockhhy and shockhey, shocthhy and shocthey, qocthhy and qocthey, chcphhy and chcphey, shcthhy and shcthey.](images/teorie/eva_errors_h.jpg)

Five of the eleven pairs stand on the same page (`f87v.10` and `f87v.6`, `f90v1.4` and `f90v1.5`, `f87r.3` and `f87r.10`, `f99v.10` and `f99v.34`, `f113r.2` and `f113r.19`). The sign after the gallows is the same small arc `e` in both cuts. Ten more random places, each in its line, are on the [alphabet page](remotefox_abeceda.md#h).

## `g` is `m`

ZL writes `g` at the end of 115 words of the paragraph text, and hesitates between `g` and `m` 21 more times. Both are the same final stroke, once standing on a straight stroke (`m`) and once on a small arc (`g`) ([write-up](remotefox_abeceda.md#the-sign-b-is-probably-n-after-a-run-of-e)).

![Words where ZL writes a final g, each next to its twin with m: chag and cham (f3r), arag and aram, chokag and chokam, daig and daim, chotag and chotam, rag and ram, cheog and cheom, dchog and dchom, cthog and cthom, qokeog and qokeom.](images/teorie/eva_errors_g.jpg)

`chag` and `cham` stand two lines apart on f3r. In the other pairs it is the same word on another page; the final stroke is the same shape. On f52r.7 ZL itself hesitates three ways, `dai[g:m:d]`; we read `dai{m/d}`.

On the wheel ZL reads a mark `g` in the outer ring; there is no `g` there but `m`, and `m` is the eighth sign of the row.

## `b` is `n`

ZL writes `b` fifteen times, every time at the end of a word right after two or three `e` (`oleeeb`, `cheeb`, `qokeeeb`). On folio f4v the `b` of line 8 is the same upstroke with which `otaiin` and `shtaiin` end two and three lines lower, that is `n`. We read the whole word as `olain`, though not sure of every stroke, so what ZL reads as a run of `e` before it is `a` and `i`:

![The first word of line f4v.8, which ZL reads oleeeb, and below it otaiin and shtaiin from the same folio.](images/pismo/znak_b_f4v.png)

All fifteen words where ZL writes `b`, each with our reading from the scan in red:

![Every word of the paragraph text where ZL writes b, fifteen of them, each with our reading under it.](images/teorie/eva_errors_b.jpg)

The last stroke is `n` in every one of them. The run before it is not a run of `e`: it is `a`, `i` or one `e` followed by `i`. We read `-ain` four times (`olain`, `otain`, `okshodain`, `qokain`), `-iin` or `-iiin` four times (`chiin`, `cthiin`, `soiin`, `oiiin`), `-eiin` twice (`choteiin`, `cheiin`) and `-an` once (`ykan`, f29v.9). Three times the first stroke after the bench could be `e` or `i`: `(ch){e/i}in` on f83r.10 and f88r.11, `(sh){e/i}iin` on f86v6.6. On f42v.10 we read `t(ch){a/ei}n`, either `-an` or `-ein`, as one word with the `d` after it. On f22r.6 and f30r.11 ZL itself hesitates between `eeb` and `een`.

## `u` is `-an`, `-in`

ZL writes `u` nine times, almost always as the last sign of a line (`tu`, `du`, `dareu`, `teedu`); where we have not read the word, REVA reads it as `-an`. Both are shown line by line on the [alphabet page](remotefox_abeceda.md#b-j-u-z).

We have read all seven in the paragraph text from the scan, and what stands there is mostly a run of `i` (or `e`) ending in `n`, not `-an`: `dareu` on f100r.15 is `dariin`, `teedu` on f108v.16 `teed{i/e}n`, `du` on f89v1.9 `d{e/i}n`, `chkcheeu` on f35v.6 `(ch)k(ch){i/e}iin`. Three we leave open: `tu` on f11v.4 is `t` and then `en`, `in` or `a`, `du` on f100v.19 is `d` and then `in`, `an` or `n`, and `chckhodu` on f105v.11 ends in `a` or `ai`, each perhaps something else. Why ZL sees a sign of its own there: the scribe often writes `iin` so that it flows together into one glyph that looks like something between `a` and `n`. The text is full of `ain`, `aiin`, `daiin`, `iin` and the like, so it is very likely that this sign is one of them, only run together in the writing, rather than a new sign. This becomes quite apparent once you learn to read the script and simply spend a while reading the text as a person would.

![Every word of the paragraph text where ZL writes u, seven of them, each with our reading under it.](images/teorie/eva_errors_u.jpg)

Why a separate letter for it makes no sense: it is written only nine times, and the family it would belong to already ends in the same sign. After a run of `i` the next sign is `n` in 84 % of cases; the counts over ZL, from [our comment on r/voynich](https://www.reddit.com/r/voynich/comments/1xg4qvq/comment/19ru4nux489nn/):

| after the run of `i` | `i` | `ii` | `iii` | share |
|---|---|---|---|---|
| `n` | 1,723 | 4,140 | 166 | 84.0 % |
| `r` | 608 | 163 | 3 | 10.8 % |
| every other sign together | 272 | 85 | 14 | 5.2 % |

`an`, `ain`, `aiin`, `aiiin` behave as one unit, pretty much as one character. A sign at the end of a line that looks like the end of that unit is the end of that unit, not a new letter.

## `r` and `s`: two letters that ZL confuses

Here the claim is the opposite one: `r` and `s` are both real letters, and we keep them apart. But they share the same hook at the top and differ only in the stroke below it, and ZL often cannot tell them apart or picks the wrong one. ZL itself marks the choice as uncertain 118 times (`[r:s]` 42 times, `[s:r]` 76 times).

On folio f66r, which we transcribed ourselves from a printed copy, 9 of the 14 differences in letters between our reading and ZL are in this hook (the list includes two words of the column beside the text and one `r` against `n`):

![Places of folio f66r where the readings differ in the hook: r against s, and r against n; ZL in blue, ours in red.](images/teorie/f66r_papir_hacek.jpg)

Most of them are not plain errors of ZL: at four places ZL itself hesitates and we decided (`sals`, `f(ch)edys`, `dard`, `ry`), at three ZL is sure and we hesitate (`(ch)eta{r/s}`, `dai{r/s}`, `{r/s}aiir`), and at one we read `s` where ZL reads `r` (`sholfosdaiin`). The point is not that ZL got them wrong, but that an analysis that rests on the difference between `r` and `s` stands on one of the least certain readings of the transcription. As we put it in [the same comment](https://www.reddit.com/r/voynich/comments/1xg4qvq/comment/19ru4nux489nn/): "If you are trying to break the cipher, compute with both hypothesis for each of them." The full comparison is on the [f66r transcription page](remotefox_f66r_alt_prepis.md#how-it-differs-from-the-zl-transcription).

## Words we read differently

Besides f66r, we have read three more pages ourselves (f49v, f58r, f85r1). Where our letters differ from ZL and the word could be cut cleanly:

![Words where our reading differs from ZL in its letters: qoctaiin as qoetaiin (f58r), kchody, sholfordaiin, saiir and chckhhy on f66r, and daror, qokeeodaiin, daiir and aiin on f85r1; ZL in blue, ours in red.](images/teorie/eva_errors_his.jpg)

Some of these are the signs above (`qoctaiin` → `qoetaiin` is a bare `c`, `chckhhy` → `chckhey` a lone `h`, `sholfordaiin` → `sholfosdaiin` the hook). Others are the number of strokes in the `a` family (`daiir` → `daiin`, `aiin` → `ain`) or a vowel (`daror` → `darar`). They are our reading, not a correction everyone has to accept, and `{a|b}` means that we hesitate ourselves.

## How often it happens

Counts over ZL: words of the paragraph text that hold the sign (labels and ring texts left out), and the places anywhere in the transcription where ZL itself writes an alternative between the two signs. Counting occurrences, nothing more.

| ZL sign | words in paragraph text | ZL marks the choice as uncertain | on the scan |
|---|---|---|---|
| `j` | 9 | 8 (`j` / `d`) | `d`, a few times `l`, once `m` |
| `I` | 0 (1 on the wheel) | – | `e` |
| bare `c` before a gallows | 79 | 0 | mostly `e` |
| lone `h` after a bench or a gallows | 87 | 0 | `e` |
| final `g` | 115 | 21 (`g` / `m`) | `m` |
| `b` | 15 | – | `n` |
| `u` | 7 | – | `-an` or `-in`: a run of `i` and `n` run together |
| `r` / `s` | – | 118 | two letters, often swapped |
| `ch` / `ee` | – | 28 | (ZL hesitates between a bench and two `e`) |

The counts on the [alphabet page](remotefox_abeceda.md) are somewhat higher (for example 231 lone `h`, 150 `g`, 13 `j`), because they include labels, circles and rosettes and every position of the sign, not only the ones counted here.

What follows for anyone working from ZL: read `j` as `d`, a bare `c` before a gallows and a lone `h` after one as `e`, final `g` as `m`, `b` as `n` (and the run of `e` before it as `a` or `i`) and `u` as `an` or `in`, and treat `r` against `s` as uncertain. REVA, the reading layer of this repository, does this, together with our readings of single words; how to load it is at the top of this page.

## If you find a mistake

Our readings can be wrong too, and every cut-out above has its folio and line so that you can check it. If a word reads differently on the scan, add it as one row to [`data/remotefox_word_readings.tsv`](../data/remotefox_word_readings.tsv), tab-separated:

```
locus	zl	remotefox	certainty	note
f6r.11	olchaj	olcham	certain	"to f6r.11 je olcham" (18 Dec 2026)
```

`locus` is folio and line as in ZL, `zl` the word exactly as ZL writes it, the third column the reading from the scan in EVA letters (`{a|b}` where it can be either, `?` after the word when unsure), `certainty` one of certain, nearly certain or uncertain, and `note` who read it and when. REVA takes the row over at once; the cut-outs of this page are redrawn with it by

```
cd data && PYTHONPATH=../scripts uv run --project .. --with quickjs --with potracer --with cairosvg python ../scripts/figures/eva_errors_figure.py
```

Send it as a pull request, or open an issue with the folio, the line and what you see, on [GitHub](https://github.com/Bystroushaak/lets_crack_voynich).

## Where to read more

- [Alphabet: what we know about each sign](remotefox_abeceda.md): the canon, sign by sign, with the line-by-line pictures for `j`, `h`, `b`, `u`, `z` and the bare `c`.
- [Analysis of the wheel on f57v](remotefox_analyza_kola.md#where-we-read-the-wheel-differently-from-the-transcription): the fourteen places where we read the wheel differently from ZL, with the picture of all of them.
- [Folio f66r: a transcription from paper](remotefox_f66r_alt_prepis.md): a second, independent reading of a whole page and how it differs from ZL.
