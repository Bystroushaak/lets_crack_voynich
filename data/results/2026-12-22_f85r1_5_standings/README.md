# f85r1.5: both `k`/`t` pairs written with the wheel standing still

```toml
datum = "2026-12-22"
jmeno = "f85r1_5_standings"
rodina = "fable_astrolab"
co = "The end of f85r1.5 okchy kedy tedy tdam as standings of two discs 12|34, one thread, at most three pieces."
otazka = "Does the real word order need fewer moves than a shuffled one, and does the exchanged sign come from the other ring of the same disc?"
mira = "Moves needed per line; exchanged sign from the same disc's other ring."
nula = "Word order shuffled in the line (100); dealt wheels."
kontrola = "See the text below; checked by the wheel agent as noted in the facts."
skript = "data/results/2026-12-22_f85r1_5_standings/pairs.py"
verdikt = "no"
vysledek = "184 against 181.49 on 35 lines of f85r1 (75 of 100); 5 against 6.68 on dealt wheels."
fakta = ["I673"]
skripty = ["data/results/2026-12-22_f85r1_5_standings/pairs.py", "data/results/2026-12-22_f85r1_5_standings/standings.py"]
soubory = []
data_v_gitu = true
vyplneno = "24 Dec 2026"
```


State on 2026-12-22, thread `fable_astrolab`. Merged 24 Dec 2026, fact I673.

## Anchor

f85r1.5 in RemoteFox's reading of the scan:
`tchedy kchedy qodaiin olkeedy oraiin olshedy okchy kedy tedy tdam`.
Two pairs of neighbours differ only in the tall sign.

## What the wheel offers (box.wheel.compose, discs 12|34, one thread, at most 3 pieces)

- `kedy tedy`: thread on the row sign `e` of quarter 2 (125.1 to 127.7 deg), discs as drawn.
  Read from the centre outwards: `k` of ring 3 (or `t` of ring 4 just below it) + `e` of the row + `dy` of `dshdy`.
  `kedy` has only two placements in the whole space of two discs; this is one of them.
  Width of that place (added 23 Dec): the mark `k` of ring 3 spans 124.2 to 128.4, the mark `t` of ring 4 117.65 to
  125.65. They share 1.45 deg, and 0.55 deg with the row `e`. In row places `k` sits under `e` and `t` under `y`:
  neighbours one place apart on two rings, not a stack. A copy of the wheel off by half a place loses the window.
- `tchedy kchedy`: thread at 184 to 187 deg, where `k` of `karody` (ring 1) stands above `t` of the row.
  The inner disc is turned so that the cut `ched|aiin` of ring 3 over `y` of ring 4 lies under the thread.
- `qodaiin` takes `aiin` from the same cut `ched|aiin`: the inner disc stands, the outer place moves to `qo|kar` + `d` of the row.
- `okar otar` (f85r1.29) sits on the same outer place as `tchedy kchedy`.
- On the drawn wheel with no disc turned (`--discs 1234`) one thread writes `tchedy` (117.65 to 119.9), `tedy` (125.1 to 125.65), `kedy` (125.1 to 127.7) and `chedy`; `kchedy` has no placement there.

## Machine

`standings.py`: reader (the chain of placements with the fewest disc moves along a line, arcs carried and narrowed) and writer
(every piece cut again through `box.wheel.cut.cross`, without `compose`); every word a thread writes came back on lines 1, 2 and 5.

## Controls

1. Word order (`standings.py --shuffles`): the same words of the line in another order, the same code.

| line | moves, real order | shuffled mean | shuffles needing at most the real |
|---|---|---|---|
| f85r1.5 | 8 | 9.87 | 14 of 200 |
| f85r1.1 | 5 | 3.30 | 100 of 100 |
| f85r1.2 | 7 | 6.40 | 97 of 100 |
| all 35 lines of f85r1 | 184 | 181.49 | 75 of 100 |

Of the 343 words of the page no thread of three pieces writes 102; all 241 others came back through the writer.
The real order needs fewer moves than the shuffled mean on 13 lines and more on 19 (`standings_f85r1_run.txt`).

2. Dealt wheels (`pairs.py --dealt 100`, items of rings 1, 3, 4 dealt among places of as many signs, the row as drawn):
neighbours of f85r1 and f66r with as many units that differ in exactly one, 13 pairs.

| measure | drawn | dealt mean | dealt wheels reaching the drawn |
|---|---|---|---|
| one standing, same pieces but one, the changed piece on the other ring of the same disc | 5 | 6.68 | 85 of 100 |
| one standing, same pieces but one, any piece | 11 | 9.18 | 1 of 100 |

## Verdict

- No: "the wheel stands still across neighbouring words" as a rule of the page. A free thread on two discs does not tell the real word order from a shuffled one (the wall of I296 and I304 again).
- No: "the exchanged sign comes from the other ring of the same disc" as something the drawn wheel does more than a dealt one. Single-sign coincidences across rings are cheap (I632 says the same for its own measure).
- Open, weak: the looser count (11 of 13 against 9.18, 1 of 100) was not planned, is one of two measures on 13 pairs and sits at the ceiling of what dealt wheels reach. It is not a finding.

## Limits

One clean page and a half; `olshedy` is written by no thread of three pieces; the middle of the line (`olkeedy`, `oraiin`) needs both discs moved and pieces of the centre inscriptions.
No planted text: the controls only ask whether the drawn wheel or the real order stand out.

## Nearest earlier work

I290, I296, I297, I304, I349, I377, I403, I608, I632, I633, I639, I641; `scripts/analysis/kolo/line_ways.py` (the same question on discs 12|3|4 with marks as knives).
