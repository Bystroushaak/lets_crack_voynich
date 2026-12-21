# Human-written nonsense texts

This folder contains **38 anonymized transcriptions** from Daniel E. Gaskell and
Claire L. Bowern's [2022 study, *Gibberish after all?*](https://ceur-ws.org/Vol-3313/paper4.pdf).
Participants wrote by hand, inventing text that looked like writing but was
intended to have no meaning. The researchers preserved line breaks when
transcribing the pages. The files are UTF-8 plain text.

[Download all 38 texts](gib.zip) or open any `Gibberish - … .txt` file above.
The ZIP contains the same files, byte for byte. Count each text once.

## Who wrote which file?

For example, `Gibberish - DC_15.txt` has the ID `DC_15`. To look it up in the
[authors' metadata](https://github.com/danielgaskell/voynich/blob/d076a7d081f35098fa405928239595afd2e75927/results/metadata.csv),
match the filename without `.txt` to the `text` column. The `group` column
identifies the source. The `DC` prefix alone does not distinguish students
from researchers.

| Group in metadata | Writers | IDs in this folder (ranges inclusive) | Files |
| --- | --- | --- | ---: |
| `2018 class` | Yale students | `DC_01`, `DC_03`–`DC_06`, `DC_08`–`DC_12`, `DC_16`, `DC_18`, `DC_20` | 13 |
| `2019 class` | Yale students | `DC_22`–`DC_41` | 20 |
| `Agnostic` | Members of the public unaware of the study's connection to the manuscript | `DA_01`, `DA_02` | 2 |
| `Experimenter` | Study authors | `DC_15`, `DC_21`, `DC_42` | 3 |

## Why the counts differ

- **45 records** appear in the authors' metadata for this experiment. Section 2
  of the paper reports 42 volunteers (39 students and 3 members of the public)
  plus 3 samples written by the authors.
- **38 files** appear in the original ZIP. Seven IDs have metadata but no text
  in that archive (`DA_03`, `DC_02`, `DC_07`, `DC_13`, `DC_14`, `DC_17`, `DC_19`).
  The gaps in the numbering come from the source archive.
- **36 files** contain at least 150 whitespace-separated tokens. The shorter
  samples are `DC_23` (120) and `DC_24` (79). This is a count of texts long
  enough for a 150-token window, including the three author samples.

## Source and reuse

`gib.zip` is a renamed, byte-identical copy of
[`data/gibberish_transcriptions.zip`](https://github.com/danielgaskell/voynich/blob/d076a7d081f35098fa405928239595afd2e75927/data/gibberish_transcriptions.zip)
from the authors' repository. Its SHA-256 digest is
`a4bfa58af956603ab6607227ad640e01cb695c7b492c6914488bd30f6d0aebbe`.

The authors' [modified MIT license](https://github.com/danielgaskell/voynich/blob/d076a7d081f35098fa405928239595afd2e75927/README.md)
requires publications using these data to cite the original paper.
The original notice follows.

---

Copyright (c) 2022, Daniel E. Gaskell and Claire L. Bowern.

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software, datasets, and associated documentation files (the "Software
and Datasets"), to deal in the Software and Datasets without restriction,
including without limitation the rights to use, copy, modify, merge, publish,
distribute, sublicense, and/or sell copies of the Software and Datasets, and to
permit persons to whom the Software is furnished to do so, subject to the
following conditions:

- The above copyright notice and this permission notice shall be included
  in all copies or substantial portions of the Software and Datasets.
- Any publications making use of the Software and Datasets, or any substantial
  portions thereof, shall cite the Software and Datasets's original publication:

> Gaskell, Daniel E., Claire L. Bowern, 2022. Gibberish after all? Voynichese
  is statistically similar to human-produced samples of meaningless text. CEUR
  Workshop Proceedings, International Conference on the Voynich Manuscript 2022,
  University of Malta.

THE SOFTWARE AND DATASETS ARE PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF
MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO
EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR
OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING
FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN
THE SOFTWARE AND DATASETS.

## Additional samples (not from the study)

These files are not in `gib.zip` or in the authors' metadata.

| File | Writer | Script | Words |
| --- | --- | --- | ---: |
| `remotefox_01_latin.txt` | RemoteFox, 21 Dec 2026 | Latin letters | 208 |
| `remotefox_02_symbols.txt` | RemoteFox, 21 Dec 2026 | invented symbols | 24 |

Both were written by hand on paper, then
photographed and transcribed with line breaks kept. The writer knows the
Voynich manuscript well, so the samples belong with the study's `Experimenter`
group, not with the naive volunteers. Capital letters appear only after a full
stop. Crossed-out letters are left out.

The symbol sample has no key from the writer. Each invented shape was given
one Latin letter for counting: triangle `D`, upturned T `T`, ampersand-like
loop `G`, circle `O`, plain stroke `I`, dotted stroke `J`, question-mark hook
`Q`, `Z`-shaped hook `Z`, exclamation mark `X`, `E` `E`, `7` `S`, bow-tie box
`B`, right-pointing triangle `P`, right angle `L`. The letters carry no sound
value. Telling `Q` from `Z` and `I` from `J` in the photograph is uncertain.
