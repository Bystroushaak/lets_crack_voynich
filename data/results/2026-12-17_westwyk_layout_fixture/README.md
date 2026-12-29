# Known-reading OCR fixture: Westwyk’s astronomical annotations

```toml
date = 2026-12-17
name = "westwyk_layout_fixture"
family = ""
what = "External OCR fixture for cross-line word breaks and an interlinear negation."
question = "Can an OCR or reading-order pipeline preserve word joins and insertions in a known period cipher?"
measure = "True joins, false joins, exact notes, and position of the negation."
null = "Keep all line breaks, merge every break, or append the raised sign at the end."
control = "Five notes compared to the Cambridge scans, TEI, and published alphabet."
script = ""
verdict = "exploratory"
result = "Three of thirty seams cross a word; the raised negative must be inserted at its caret."
facts = []
```

ArcticWinter. This is a known-reading control for layout, not a proposed Voynich reading. [Peterhouse MS 75.I](https://medieval.lib.cam.ac.uk/catalogue/Peterhouse/MS-PETERHOUSE-00075-00001) is an English astronomical manuscript from c.1393. Compare the digitized [manuscript and metadata](https://cudl.lib.cam.ac.uk/iiif/MS-PETERHOUSE-00075-00001), [Price's alphabet (p. 225)](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/5FFD576D437A794B72DFDA2CA1FBE35E/S095056360000083Xa.pdf/div-class-title-the-equatorie-of-the-planetis-div.pdf#page=3) and [Falk's discussion and image of f63v](https://api.repository.cam.ac.uk/server/api/core/bitstreams/adaad308-a056-4e89-95bf-fdcdd873b826/content#page=16).

There are 35 main lines and 30 internal line breaks in the five notes. Three breaks split a word. Also, the word *nat* (“not”) on f62v is written above the baseline and belongs at a caret. Dropping it or reading it at the end leaves the condition with the wrong meaning, even if an “append” strategy retains every sign.

| Folio | Main lines | Crop and task |
|---|---:|---|
| 14r | 12 | [Canvas 29](https://images.lib.cam.ac.uk/iiif/MS-PETERHOUSE-00075-00001-000-00029.jp2/pct:77,12,20,18/1100,/0/default.jpg): keep 11 internal breaks as spaces. |
| 30v | 5 | [Canvas 62](https://images.lib.cam.ac.uk/iiif/MS-PETERHOUSE-00075-00001-000-00062.jp2/pct:12,14,20,10/1050,/0/default.jpg): join lines 3–4 at `equa\|cion`. |
| 38v | 10 | [Canvas 78](https://images.lib.cam.ac.uk/iiif/MS-PETERHOUSE-00075-00001-000-00078.jp2/pct:9,18,21,18/990,/0/default.jpg): intact `equacion` in line 1; join `retrog\|radorum` at 2–3 and `komaund\|ith` at 9–10. A faint detached two-stroke mark by the latter is a possible continuation mark. |
| 62v | 2 | [Rotated margin](https://images.lib.cam.ac.uk/iiif/MS-PETERHOUSE-00075-00001-000-00126.jp2/pct:17,9,7,80/450,/90/default.jpg), [caret close-up](https://images.lib.cam.ac.uk/iiif/MS-PETERHOUSE-00075-00001-000-00126.jp2/pct:17,70,7,19/490,/90/default.jpg): place the raised word between `maist` and `finde`. |
| 63v | 6 | [Canvas 128](https://images.lib.cam.ac.uk/iiif/MS-PETERHOUSE-00075-00001-000-00128.jp2/pct:81,17,13,11/820,/0/default.jpg): keep all five internal breaks as spaces. |

## Replay

```sh
python3 data/results/2026-12-17_westwyk_layout_fixture/score.py
```

The script fetches Cambridge's [TEI](https://services.cudl.lib.cam.ac.uk/v1/metadata/tei/MS-PETERHOUSE-00075-00001/) over HTTPS and verifies its SHA-256 before using it. Pass `--tei /path/to/downloaded.xml` for offline use. No images or full edition text are bundled. Line-end offsets are manually aligned to the scan and recorded against positions in the TEI. The small named key-sign sample is for checking the three wraps, one intact instance, and insertion with flanks. It is not a glyph-by-glyph transcription of the five pages.

| Rule | True joins / 3 | False joins / 27 | Exactly reconstructed notes / 5 | f62v negative in place |
|---|---:|---:|---:|---|
| Body only | 0 | 0 | 2 | No |
| Append raised word, keep line breaks | 0 | 0 | 2 | No |
| Insert at caret, keep line breaks | 0 | 0 | 3 | Yes |
| Insert at caret, join every line | 3 | 27 | 0 | Yes |
| Insert at caret, join when the whole cipher word appears intact on another folio | 1 | 0 | 4 | Yes |
| Also allow a match with expanded *clear* vocabulary elsewhere in this manuscript | 2 | 0 | 4 | Yes |
| Accept the possible continuation mark in addition | 3 | 0 | 5 | Yes |

Matching the edited whole word in ordinary text is a **known-key, same-book** aid, not something available for an undeciphered script. The final row accepts the isolated mark after inspection; the conservative score is 2/3 true joins with no false joins. A hard-line-break policy hides one of two instances of `equacion`; a merge-everything policy creates 27 false joins. The exact-note score counts the words in order, not just the character inventory.

These are five annotations from one manuscript, aligned with the known reading available. This is a deterministic layout check, not a blind OCR benchmark or an estimate of general error rates. Some words in the f62v cipher-classed note are ordinary abbreviated Latin; the note-level class is not an instruction to map every glyph through the cipher alphabet.
