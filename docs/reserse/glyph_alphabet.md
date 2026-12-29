# The Voynich alphabet from images (Bherzet's idea, 29 Sep 2026)

## The idea

1. Scanned manuscripts with a known script and language as calibration.
2. A "human hand" model: one letter in the head, one scribe → a slightly different shape each time; measure how they differ.
3. Divide all Voynich signs into groups so that one group = shapes that can be produced from one idea in the head by the same hand model.

Why it is worth it: everything we measured stands on the EVA transcription (ZL3b). The division into signs (`ch` one sign or two, `i/ii/iii` [a count or a habit](../archiv/EXPERIMENTY_do_2026-10-29.md#je-pocet-carek-i-ain-aiin-zvyk-pisare), `a` vs. `o`, spaces `.` vs. `,`) was decided by the transcriber by eye. The comparison corpora, on the other hand, are clean text with a known alphabet → an asymmetry that we did not control.

![Crops of the sign ch by scribes 3 and 1: one sign, or two?](../../images/glyphs/split_ch.png)

## What already exists (survey of 29 Sep 2026)

| work | what they did | alphabet from shapes? |
|---|---|---|
| Davis 2020, *How Many Glyphs and How Many Scribes?*, Manuscript Studies 5/1 | manual paleography in the Archetype tool (VoynichPal); [five scribes](../../SCRIBES.md) by the shape of the gallows `h` (loop, crossbar, legs, 1–2 strokes) and the final stroke of `m`/`n`; assignment of scribes to quires | no, he leaves the number of letters open (~30 common + 15–20 rare), EVA vs. v101 only discussed |
| Painter & Bowern 2022, *Examining the history of Voynich glyphs using phylogenetic methods*, CEUR Vol-3313 | manually coded shape features, 52 Latin manuscripts 700–1500 from Yale + 5 Voynich hands, phylogenetic clustering | no, the conclusion: Voynich falls into no scribal tradition (the agreement with uncial is an artifact of the method) |
| Rozanova & Temerev 2026, *A Glyph Is Not a Letter, a Token Is Not a Word, a Space Is Not a Space*, arXiv 2608.17096 | transcription + measurements from images (coordinates of spaces); uncertain spaces are physically narrower (AUC 0.905), behave like internal joins; glyphs form multi-sign units; a token predicts the next one by < 1 % of entropy, but the coupling of glyphs across a space is 0.2 bit (fits our bnd_mi 0.24) | no, explicitly "units must be earned, not assumed" |
| Luo et al. 2026, HieroSA, arXiv 2601.05508, code github.com/THUNLP-MT/HieroSA | without a teacher converts an image of a sign into line segments (strokes) without knowing the language; not applied to Voynich | a tool that could be used for the "strokes" step |
| neural HTR for Voynich (Viridis Green blog) | learned with a teacher on EVA labels | no, it takes over the EVA alphabet, which is exactly what we want to get around |
| D'Imperio 1978 | clustering of scribes/languages from transcription statistics | no, without images |

**Conclusion of the survey:** automatic derivation of an alphabet from shapes (hand model + clustering), combined with context statistics, I did not find. Caveat: the web and arXiv were searched, not in detail the voynich.ninja forum, where amateur attempts may exist.

## Plan (when its turn comes)

1. **Data:** Yale IIIF (manifest 2002046) in full resolution; ZL3b has a locus for every line → link image ↔ transcription for checking. Known scribe assignment of pages from Davis 2020 (table 1).
2. **Calibration (point 1):** a manuscript with a known script that we "cannot read" (Armenian, Georgian, Ethiopic, Syriac, Glagolitic): cluster the signs blindly; the method must return the known alphabet. A second calibration: a [Gothic Latin manuscript](glyph_results.md#5-calibration-on-a-real-manuscript-gothic-py-gothic-run-py) because of the strokes `i/n/m/u` (the same problem as `i/ii/iii`).
3. **Segmentation:** signs, or directly strokes (HieroSA / skeletonization); with strokes the data must also reveal which strokes form one letter (ligatures `ch`, `cth`, gallows).
4. **[Hand model](glyph_results.md#3-hand-model-by-scribe-hand-py-images-images-glyphs-hands-tier-letter-png) (point 2):** separately for each of the five scribes: variance of shape within a class vs. between classes.
5. **Clustering (point 3) + context:** similar in shape **and** the same surroundings = a variant; similar in shape, different surroundings = two letters (Gothic strokes are the same in shape, and yet different letters). The context part we already have (`glyph_pairs.py`, `posforms.py`).
6. **Output:** our own transcription with the derived alphabet → repeat the key tests ([information per sign](../archiv/EXPERIMENTY_do_2026-10-29.md#kolik-informace-nese-jeden-znak), [fixed positions](../archiv/EXPERIMENTY_do_2026-10-29.md#maji-znaky-pevne-misto-ve-slove), [agreement of endings](../archiv/EXPERIMENTY_do_2026-10-29.md#shoduji-se-koncovky-sousednich-slov), lines) and compare with EVA. What changes was an artifact of the transcription.

Scope: a few evenings; segmentation is the most expensive.

## Sources

- https://repository.upenn.edu/mss_sims/vol5/iss1/6
- https://ceur-ws.org/Vol-3313/paper11.pdf
- https://arxiv.org/abs/2608.17096
- https://arxiv.org/abs/2601.05508
- https://medium.com/viridisgreen/neural-network-handwritten-text-recognition-for-the-voynich-manuscript-29412af46d9c
- https://stephenbax.net/?p=256 (strokes/minims in Voynich)
