# A bench as a flag for "this gallows is the row sign": not judged by a thread on the drawn wheel

```toml
datum = "2026-12-23"
jmeno = "f66r_76_bench_row"
rodina = "fable_astrolab"
co = "The first of four alternatives RemoteFox listed with maybe on 1 Nov 2026: a gallows taken from the row is written into a bench."
otazka = "Can one thread on the drawn wheel test the rule, and where does the scribe's text have a bench / bare choice at all?"
mira = "Bench words the thread writes; benches against bare gallows by context on f85r1 and f66r."
nula = "none (not judged)."
kontrola = "See the text below; checked by the wheel agent as noted in the facts."
skript = "data/results/2026-12-23_f66r_76_bench_row/bench_row.py"
verdikt = "not judged"
vysledek = "the thread writes 3 of 31 bench words; a bench / bare choice exists only after o, at the word start and after e."
fakta = []
skripty = ["data/results/2026-12-23_f66r_76_bench_row/bench_row.py"]
soubory = []
data_v_gitu = true
vyplneno = "24 Dec 2026"
```


23 Dec 2026, thread `fable_astrolab`. Merged 24 Dec 2026; not judged, so recorded in the machine registry only (`remotefox/astra/machines.toml`, bench_row).

## Anchor

f66r.76 `sheol qocthedy qokedy`: one word with `t` in a bench, the next with a bare `k`. Both pages are read from
the scan by RemoteFox (`remotefox/cteni/`), language B.

## The rule (the first of four alternatives RemoteFox listed with "maybe", 1 Nov 2026)

RemoteFox, 1 Nov 2026 (theory `lavice_priznak`, `docs/teorie/teorie.toml`): "it normally takes from circle 4, and
when it takes from 2, then it puts the sign into a bench". All four gallows that stand in benches (`k`, `t`, `p`,
`f`) are signs of the row.

## Machine (`bench_row.py`)

The wheel is one disc, nothing turned. A word is one to three pieces under one thread (`box.wheel.compose`).
The writer puts a gallows into a bench when the piece it comes from is the row sign (ring 2) and leaves it bare
otherwise; the reader accepts a placement when benched gallows come from the row and bare ones do not, and
`assert write(placement) == word` holds for each. `--open gallows` reads `cth` as `t`, `--open ligature` as
`t` + `ch`.

## Result: not judged

| | words with one gallows | written by a thread | gallows from the row possible |
|---|---|---|---|
| benched, `cth` read as `t` | 31 | 3 (`cthdy`, `shckheody`, `cfhol`) | 1 |
| benched, `cth` read as `t` + `ch` | 31 | 1 (`cthdy`) | 0 |
| bare | 298 | 73 | 19 |

A thread on the drawn wheel does not write the words that have a bench, in either reading of the bench, so the
rule cannot be tested with this machine. The contrast, the dealt wheels and the planted texts in the listings
stand on three words and one word and say nothing; the plant degenerates to four forced benches per text.
In the ligature listing words without `ch` after the gallows were left in the comparison; its contrast is not to
be read.

Nearest earlier work: I333 (a gallows from a bench comes from the row in 0.241 of cases against 0.148 for a bare
one, about three words, weak no, no planted text), I323, I251, I556.

## Where it breaks: where the scribe has a choice at all

First reading of every word of f85r1 and f66r, by what stands right before the gallows:

| before the gallows | gallows + `ch`, bare (`qotchdy`) | benched (`qocthdy`) | bare, no `ch` after |
|---|---|---|---|
| `ch` / `sh` | 0 | 18 | 4 (`chky`, `shky`, `shty`, `shtor`) |
| `o` | 44 | 7 | 132 |
| word start | 20 | 5 | 32 |
| `e` | 6 | 2 | 25 |
| `l`, `y` | 13 | 0 | 31 |

After `ch`/`sh` there is no choice: what would be `ch` + gallows + `ch` is written with a bench on f85r1 and f66r (18 : 0; in the whole book 522 of 568 cXh after ch/sh, 92 %, I576, I645), and the
four bare cases have no `ch` after the gallows. Pairs of one word in both spellings stand on the page:
`qocthdy` (f85r1.2) and `qotchdy` (f85r1.8), `cphedy` (f85r1.17) and `pchedy` (f85r1.7). So a bench reads as the
gallows and the `ch` after it written together (in line with I383 and I385), and a flag can carry anything only
after `o`, at the word start and after `e`: 14 benches against 70 bare spellings on the two pages.

Condition for the next machine of this direction: it has to write the frame `ch` + gallows + `ch` + ending first
(18 of the 32 benched gallows; one word, `chcthchy`, has two gallows and is outside the machine's 31), and the
choice it explains is the 14 against 70, not all benches.

## Limits

- Two pages, 31 benched words. One thread, no turning, at most three pieces; a turned inner disc was not tried.
- The `e` a bench may absorb (I385) is not given back when the bench is opened.
- Counts in the last table take the first reading of a word where the scan allows more.

## Proposed entry for `remotefox/astra/machines.toml`

Bench = the gallows is the row sign under the thread, bare = copied from an item. One disc, one thread, up to
three pieces. Input: none (reader of sources). Carried state: none. Control: flags shuffled within a gallows,
30 dealt wheels, plant by the writer. Result: not judged, the thread writes 3 of 31 benched words.

## Files

`bench_row.py`, `bench_row_run.txt` (`cth` as `t`), `bench_row_ligature_run.txt` (`cth` as `t` + `ch`).
