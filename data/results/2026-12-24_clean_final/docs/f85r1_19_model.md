# f85r1.19: does the state behind `q` go on over the end of a line?

23 December 2026. No. Two hypotheses failed: a word broken by the line end, and a state behind `q` that passes to the next line.

## Anchor

The last line of a paragraph, set to the right (note of RemoteFox: "wtf is this shit"), under a line that ends in `dam` too:

`olkeey otchey qokedy qodaiin chcthchy checphey otshey qokshey schdy dam`
`okchy okchdy otchedy dam,lam`

On f85r1 `-am` stands almost only at line ends, and seven of the eight lines that begin with `t` or `r` stand under a line in `m`:
`tdam`/`roraiin`, `oram`/`tsheed`, `opakam`/`tdain`, `aim`/`rsheodar`, `shetam`/`tedair`, `olkam`/`raraiiin`, `otam`/`tarar`.

## A word broken by the line end

If `m` marked a word cut off by the margin, the rest would stand at the start of the next line. `counts_after_m.py`, pairs of lines inside paragraphs, language B without f85r1:

| first sign of the line | under `m` minus otherwise | starts dealt inside the page |
|---|---|---|
| `t` or `r` | -0.002 (IT +0.013) | +0.003; all 5000 are as far from zero (IT 1875) |
| `q` | -0.087 (IT -0.090) | -0.054; 136 of 5000 (IT -0.056; 103) |

The pattern of f85r1 does not return anywhere else. The row for `q` was picked after looking at a table of twelve signs, and most of the difference is made by the pages, so it is no evidence. It gave the idea for the model.

## Model 9: the paragraph as one stream

`models/f85r1_19_over_the_line.py`. The rule of the fifth model (`q` after `y`, none after another ending) with its breaks written into the message as exceptions, so every text can be written and read back. Mode `carried`: the last word of a line decides about the first word of the next. Mode `reset`: every line starts at `q`.

On f85r1.17 to .19 `carried` needs 5 exceptions and `reset` 6; the difference is `dam` / `okchy`. On language B (`counts_over_the_line.py`), at the starts of lines inside paragraphs:

| | ZL and RemoteFox's pages | IT |
|---|---|---|
| exceptions, `carried` | 159 | 160 |
| exceptions, `reset` | 97 | 90 |
| `q` when the line above ends in `y` | 107 of 136 | 108 of 138 |
| `q` when it ends otherwise | 130 of 198 | 130 of 190 |
| difference | +0.130 | +0.098 |
| `q` dealt inside the page | +0.082, 574 of 5000 reach it | +0.045, 389 of 5000 reach it |

Inside a line the ending of the word before makes a difference of +0.40 ([f66r_54_model.md](f66r_54_model.md)). Over the line end about +0.05 is left above the page, within what dealing gives.

**Condition:** the ending of a line may not decide about the `q` that begins the next line; what does so inside a line does not reach over the line end.

Corrected on 23 December 2026: this said that the end of a line wipes the state and that every line starts from the same one. That does not follow. By RemoteFox the lines do not start from the same place and the setting changes; the first sign of a line avoids the first sign of the line above (I46), which lines started alike would not do. The test says nothing about where a line starts.

Limits: 334 line starts; only `q` before `o` and a tall sign; no planted text; a small carry-over of a few points is not excluded.

## Left over

The line itself is not explained. `okchy okchdy otchedy` grows by one sign before the `y` at each word, and `dam lam` puts two words in `-am` side by side, where a line has one.
