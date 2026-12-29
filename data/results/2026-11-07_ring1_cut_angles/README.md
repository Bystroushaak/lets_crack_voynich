# 2026-11-07 ring1_cut_angles

```toml
name = "ring1_cut_angles"
date = 2026-11-07
what = "Step 1 of peeling the last step (a plan of six steps of the thread of the wheel; RemoteFox 7 Nov: \"we match the ciphertext to the places of the wheel and look for a pattern in it, the last step of the algorithm\"). Ring 1 stands against the row, so every piece of ring 1 in the envelope of a word says without a setting at which drawn angle the item was cut. Measured by Fable outside the repo (`cut_angles.py`), here converted to `box.sources.wheel` and `box.wheel.envelope` and a check without text added, which Fable ran separately. RemoteFox 7 Nov on the result (via Fable): \"honestly write that down too, that it stepped by signs. it makes more sense to me.\""
question = "Do the cuts of ring 1 that the text uses lie at the centers of the signs of the row, at their edges, on a grid of degrees, or nowhere? And is it a property of the text, or of the drawing?"
measure = "Cut boundary = the left edge of a piece that does not start an item and the right edge of a piece that does not end it; over all decompositions of all variants of a word (the envelope of f66r and f58r, wheel mode), the weight of a word 1 divided evenly among the decompositions and within a decomposition among all places of the piece (all rings); separately only the pieces with one place on the wheel. The share of mass within 0.5° and 1° of the center and of the edge of a row sign, the mean distance from the center, the deviation from the center in eighths of a click, the angle modulo 1° and modulo clicks from the zero of the row."
null = "the row turned against ring 1 by a random angle, 200 draws (seed 7), the same boundaries, the same code; the number of draws ≥ the actual value."
control = "the same measure without text, weight 1: all 113 boundaries between neighbouring glyphs of ring 1 (`box.sources.wheel.glyphs`) and all 106 different angles at which the envelope can cut ring 1 at all (`box.wheel.envelope.index`). The text says something only above that. Test: the 106 angles of the cuts of the envelope are a subset of the 113 glyph boundaries."
script = "scripts/analysis/kolo/ring1_cut_angles.py"
commit = "e122d4f4"
verdict = "holds"
result = "The cuts of ring 1 that the text uses lie within 0.5° of the edge of a row sign (f66r / f58r 0.516 / 0.488 against the turned row 0.361 / 0.362, 1 draw of 200), at the centers nothing, no grid of degrees. But the drawing without text gives the same: the glyph boundaries of ring 1 0.469 (3 of 200), the angles of the cuts of the envelope 0.481 (0 of 200). Rings 1 and 2 are drawn in register, the glyph boundaries of ring 1 lie at the edges of the row signs; it stepped by the signs of the row and their boundaries, not by degrees."
facts = ["I293"]
files = ["ring1_cut_angles_run.txt"]
data_in_git = true
```

**Result.** It is a property of the drawing, not of the text. Rings 1 and 2 are drawn in register: the glyph boundaries of ring 1 lie at the edges of the row signs. The cuts that the text uses are the same boundaries, and they add nothing above the drawing. Hence it stepped by the signs of the row and their boundaries, not by degrees (RemoteFox 7 Nov: "honestly write that down too, that it stepped by signs. it makes more sense to me."):
- there is no scale or divisions on the drawing;
- the quadrants are not equal: they start at 308.55°, 46.25°, 135.2° and 219.85°, so they have 97.7°, 88.95°, 84.65° and 88.7°;
- there is no grid of degrees in the angles of the cuts;
- the cuts of ring 1 lie on the boundaries of the row signs, the same as the glyph boundaries.

The rules of the outer layer are therefore searched in steps by signs.

**The drawing without text** (weight 1 per boundary; the actual value, mean of the null ± sd, draws ≥ the actual value):

| boundaries | count | within 0.5° of the edge | within 1° of the edge | within 0.5° of the center | within 1° of the center |
|---|---|---|---|---|---|
| glyphs of ring 1 | 113 | 0.469; 0.363 ± 0.042; 3 | 0.735; 0.678; 21 | 0.195; 0.19; 97 | 0.407; 0.376; 36 |
| cuts of the envelope on ring 1 | 106 | 0.481; 0.364 ± 0.043; 0 | 0.736; 0.678; 21 | 0.179; 0.191; 138 | 0.368; 0.377; 137 |

**Text** (envelope, wheel mode):

| page, pieces | mass of the cuts | within 0.5° of the edge | within 1° of the edge | within 0.5° of the center | within 1° of the center | distance from the center |
|---|---|---|---|---|---|---|
| f66r, all decompositions | 612.3 | 0.516; 0.361 ± 0.058; 1 | 0.759; 0.677; 13 | 0.204; 0.191; 74 | 0.428; 0.376; 26 | 1.279°; 1.398; 173 |
| f66r, pieces with one place | 79.2 | 0.734; 0.337 ± 0.206; 7 | 0.885; 0.65; 18 | 0.135; 0.2; 89 | 0.475; 0.383; 75 | 1.283°; 1.397; 108 |
| f58r, all decompositions | 787.9 | 0.488; 0.362 ± 0.052; 1 | 0.729; 0.677; 31 | 0.198; 0.191; 84 | 0.423; 0.375; 17 | 1.288°; 1.399; 181 |
| f58r, pieces with one place | 91.9 | 0.681; 0.347 ± 0.149; 7 | 0.803; 0.66; 38 | 0.139; 0.192; 122 | 0.375; 0.37; 92 | 1.378°; 1.415; 99 |

The text is at the edge higher by 0.02 to 0.05 than the glyph boundaries (0.516 / 0.488 against 0.469), but it sits on the same set of angles: the cuts of the envelope are a subset of the glyph boundaries and alone give 0.481. At the centers nothing: neither in the text nor in the drawing does the null get beaten. The angle modulo 1° has in the text the shape of the drawing: f66r 0.14 / 0.155 in the tenths 0.0–0.2, the glyph boundaries 0.142 / 0.115, otherwise 0.06–0.12. The pieces with one place have few angles, so they are lumpy (f66r 0.416 in 0.1–0.2). A grid of degrees above the drawing is not there.

**Against the printout of Fable.** Without text the numbers fit exactly. With text they differ in the third decimal place: f66r 0.516 against 0.517, f58r 0.488 against 0.489, mass 612.3 against 610.4 and 787.9 against 784.3. The null and the number of draws come out the same. The decompositions are the same, on f66r today not a single word comes out differently. The difference is made by the weights. Fable took the places of the pieces from `envelope_locations.tsv` of 1 Nov, since then the reading of ring 4 has changed: `dar` is `d` + `as` (2 Nov) and `171'` is its own sign (5 Nov). The pieces `a`, `dar`, `e`, `dy` and 59 others thus have a different number of places, and so a different weight. The angles of the cuts on ring 1 did not change. T139 (`ch`, `sh` signs of the wheel since 7 Nov) makes no difference, because the wheel mode of the envelope has read them as signs since 1 Nov.

**Limits:**
- The null turns only the row. Ring 1 and the text stay as they are.
- A grid of degrees is read from a histogram without a null. It is compared only with the drawing.
- The point of the thread in a sign (start, middle, end) cannot be read from the cuts. On this drawing "at the edge of a row sign" is the same as "at the boundary of a glyph of ring 1".
- That there is no scale or divisions on the drawing is an observation from the scan, not a measurement.
- Only ring 1 (it stands against the row). Rings 3 and 4 cannot be measured without a setting.
- The wheel mode of the envelope, his reading of f58r, f66r the text lines from the paper.

**Files:**
- `ring1_cut_angles_run.txt`: the prediction, the drawing without text (glyph boundaries, cuts of the envelope), f66r and f58r (all decompositions, pieces with one place), histograms of the deviation from the center, of the angle modulo 1° and modulo clicks.
