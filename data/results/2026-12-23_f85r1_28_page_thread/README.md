# A thread laid on the drawn wheel: do neighbouring words come from one row sign?

```toml
datum = "2026-12-23"
jmeno = "f85r1_28_page_thread"
rodina = "fable_astrolab"
co = "A thread that stands on a sign of the row when the text continues, judged on the inscriptions of f57v as the supply."
otazka = "Does the drawn wheel give more standings than dealt wheels?"
mira = "Standings of the thread over pairs of words."
nula = "100 dealt wheels; plants with half the text."
kontrola = "See the text below; checked by the wheel agent as noted in the facts."
skript = "data/results/2026-12-23_f85r1_28_page_thread/page_thread.py"
verdikt = "no"
vysledek = "43 standings of 101 pairs against a dealt mean of 55.21 (99 of 100 reach); plants pass."
fakta = ["I674"]
skripty = ["data/results/2026-12-23_f85r1_28_page_thread/page_thread.py", "data/results/2026-12-23_f85r1_28_page_thread/why_below.py"]
soubory = []
data_v_gitu = true
vyplneno = "24 Dec 2026"
```


23 Dec 2026, thread `fable_astrolab`. Merged 24 Dec 2026, fact I674.

## Anchor

f85r1.28 `kchedar yteol okchdy qekedy ot{o|a}r od{o|a}r {a|o}r chedy otechdy dal,cphedy` and f85r1.29
`oees aiin ol keeody or s cheey qokchdy qotol okar otar otchy okam`, both in RemoteFox's reading from the scan.
Three neighbours on line 28 keep their end and lose their head; line 29 has `okar otar`, the example the theory
`rym_stridani_prstencu` is stated with.

## What the wheel offers

On the wheel as drawn, nothing turned, the ray at 47.9 degrees lies under the `o` that opens the second quarter of
the row (ring 2, 46.25 to 48.10):

| ring | item | before the thread | under it | after it |
|---|---|---|---|---|
| 1 | `rkedam` | `r k e` | `d` | `am` |
| 2 | row | | `o` | |
| 3 | gap between `lkeeol` and `dkedar` | | | |
| 4 | mark | | `k` | |
| centre | `otodaram` | `o` | `t` | `o d ar am` |
| centre | `aralarar` (lies along the ray) | | `ar` | `al ar ar` |

One thread in the sector of that sign writes seven words of the two lines with at most three standard pieces
(`box.wheel.compose`): `otor`/`otar` = `ot` of `otodaram` + `ar` of `aralarar`; `ar`; `or` = `o` of the row + `r` of
`rkedam`; `okar` = `o` of the row + `k` of ring 4 + `ar`; `okam` = `o` + `k` + `am` of `rkedam`; `odor` just beside
(48.95 to 50.04). In `okar otar` the `k` is the single mark of ring 4 at 44 degrees and the `t` comes from the centre
inscription that points at the same place.

The stack at 184 to 188 degrees that the theory names (`karody` / row `t` / `tchor` / `teodar`) writes `odar`, `ar`
and `or` without turning, but not `otor`: that needs the lone sign under the thread out of the middle of `karody`,
which the thread model does not take.

## Machine

`page_thread.py`. The wheel is one disc. The circle is split into 68 sectors, one per row sign, each reaching half
way to the neighbouring signs. A word has a home on every sign whose sector meets the arc of one of its placements.
The reader gives the homes of a word; the writer cuts every piece again through `box.wheel.cut.cross` and the word
must come back. The round trip passed on all 253 written words of f85r1 and f66r.

## Checks

Measure: neighbouring words of a line, both written and not the same word, that share a home ("stay").

| | words written | pairs | stays | rate | stays above shuffled word order |
|---|---|---|---|---|---|
| drawn wheel | 253 of 632 | 101 | 43 | 0.426 | +9.05 (8 of 200 shuffles reach 43) |
| 100 dealt wheels (`matched`), mean | 262.36 | | 55.21 | 0.494 | +11.40 |
| dealt wheels that reach the drawn value | 81 | | 99 | 94 | 76 |

Planted text, written by the same machine (runs of two or three different words of the pages that share a home,
started at 0.3 of the positions), 60 dealt wheels each:

| plant written on | that wheel: stays, rate | other wheels, mean | others that reach it |
|---|---|---|---|
| the drawn wheel | 230, 0.777 | 188.35, 0.690 | 0 of 60, 0 of 60 |
| dealt wheel 7 | 235, 0.802 | 184.78, 0.689 | 0 of 60, 0 of 60 |

With the plant of wheel 7 the drawn wheel is ordinary (174 stays, 50 of 60 reach it).

## Verdict

No. Keeping the thread on one row sign of the drawn wheel while neighbouring words are written is not what the
drawing does: wheels with the same items dealt elsewhere keep it more often, and the excess over shuffled word order
is there on every such wheel, so it comes from neighbours being alike, not from where the items lie. The seven words
under `o` of the second quarter are a description of one place, not a rule.

Left open by this: the drawn wheel sits at the low end of the dealt ones (stays 99 of 100, rate 94 of 100). The same
kind of result is recorded for other one-place procedures (I613, I620, I622, I655, I657). One reading to test: the
drawing keeps the pieces of like words apart, so that a rhyme of neighbours needs a move of the hand, not a stay.

## Limits

- Scope of the "no": the comparison with dealt wheels judges the inscriptions of f57v as the stock of pieces, not
  the procedure. If f57v draws another configuration than the one the text was written with (a thought of
  RemoteFox from 23 Dec 2026, here in paraphrase), "a thread kept on one row sign" is not judged by this at all.
- The plant is strong (about half of the text); a weaker one was not tried, so a small effect is not excluded.
- Short words have homes almost everywhere (`ar` on 32 of 68 signs); the measure does not weight them down.
- Two pages, 101 pairs. Sectors reach half way to the neighbouring signs; the strict arcs of the signs were not tried.
- Lone signs under the thread are not pieces here (see the 184 degree stack above).
- ruff I001 is left: imports are one per line, shortest first, as the owner writes them.

## Where the machine breaks, taken apart (`why_below.py`)

Same reader, the drawn wheel against 30 dealt ones. It adds no verdict about the manuscript.

| | drawn | dealt mean | dealt at or below drawn |
|---|---|---|---|
| row signs a written word can come from | 7.53 | 7.81 | 5 of 30 |
| neighbour pairs both written | 101 | 111.5 | 3 of 30 |
| pairs sharing a sign | 43 | 54.7 | 0 of 30 |
| effective number of signs holding the homes | 52.8 | 51.0 | 24 of 30 |
| pieces per home | 1.63 | 1.63 | 17 of 30 |

A word does not have clearly fewer homes on the drawn wheel, and the rings give the same shares of pieces. So the
deficit is not "the drawn wheel writes less from each sign"; its cause is still open.

The column `expected` and `lift` in the listing must not be read as a level: they treat the homes of a word as
random signs, but homes are runs of neighbouring signs, which meet far less often. Only the comparison between
wheels is the same code.

## Next anchor seen on the way: f85r1.5 and f85r1.19

```
f85r1.5   ... okchy  kedy    tedy     tdam
f85r1.19      okchy  okchdy  otchedy  dam,lam
```

Four words in a row: `okchy`, a word with `k`, a word with `t`, a word on `-dam`. Line 19 is short, set to the
right, and carries the reader's note in `remotefox/cteni/f85r1.txt`. Picked by eye, not counted against a null;
`k` before `t` along a line and `-m` at the line end are known tendencies (I388).

With the two-disc standings of `2026-12-22_f85r1_5_standings` the tail of line 5 keeps the inner disc at rest for
all four words, on the place where ring 3 has the mark `k` above the mark `t` of ring 4 (124..126 degrees), and
only the outer disc moves along ring 1: `pchchy` (150..155), `dshdy` (125..128), `dshdy`, `rkedam` (47..49).
Line 19 is not written that way: no thread writes `okchdy`.

How wide that place is: `k` of ring 3 spans 124.2 to 128.4, `t` of ring 4 117.65 to 125.65; they share 1.45 deg.
In row places `k` sits under `e` and `t` under `y`, one place apart on two rings. So "the inner disc at rest" holds
only inside a window narrower than half a row place, which a redrawn wheel would not keep; in the unit of the hand
`kedy tedy` is a step of one place with a change of ring. For `dam lam` there is no stack either: the `d` of
`daiin` (ring 3) starts at 306, the mark `l` of ring 4 lies at 314 to 317; the row itself has `l` and `d` as
neighbours (313 to 315, 318 to 320). Ring 4 around 120 is a run of single signs `y t l`, so `otar olar` (f85r1.33)
is a step of one place along ring 4.

## Nearest earlier work

I632 (neighbours differing in one unit from stacked items at the drawn position, whole book in ZL and IT: no),
I294 (thread walking 68 row places with step 0, inner disc turned, f66r and f58r: no), I639 and I641 (the drawn
position is special for strings on `k` only with three to five pieces), `2026-12-22_f85r1_5_standings` (free
standings of two discs on the same pages).

## Proposed entry for `remotefox/astra/machines.toml`

Thread on the drawn wheel, position = row sign, word = up to three pieces of one ray, neighbours stay on the sign.
Input: none (reader of positions). Carried state: the row sign. Control: 100 dealt wheels, word order shuffled,
plant on the drawn and on a dealt wheel. Result: no; drawn 43 stays against 55.21.

## Files

`page_thread.py`, `page_thread_run.txt` (pages, 100 dealt wheels), `plant_drawn_run.txt`, `plant_dealt7_run.txt`,
`why_below.py`, `why_below_run.txt` (the break taken apart, 30 dealt wheels).
