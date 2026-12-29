# f115r.8: a crop-to-word alignment regression fixture

```toml
date = 2026-12-17
name = "f115r_crop_word_alignment"
family = ""
what = "Compared Ryan Allen’s f115r word masks with the SSR Explorer 1.3.1 ZL3b overlay."
question = "Does a same-ordinal join attach the intended ink crop on f115r.8?"
measure = "Matching EVA strings and native ink rectangles for the 13 Allen words and 14 Explorer display words."
null = "Join by numeric word position within one locus."
control = "Two other f115r lines preserve ordinal agreement; a documented certain-word grouping recovers the split on line 8."
script = ""
verdict = "no"
result = "The ordinal join gives 3 correct and 10 false matches; grouping by certain_word and checking the ink rectangle restores 13 of 13."
facts = []
```

This is a crosswalk fixture for consumers of the two exports, not a new reading or a claim that either project currently joins them by ordinal. It does not change the transcription, glyph ownership, or project code.

## Inputs and check

- [Ryan Allen f115r export, 22 November snapshot](https://ryanallen.com/voynich/glyph-map/pages/f115r.zip). ZIP SHA-256: `25d5bd2cc862c8404f2e37ec1d27c88e72bb71ae54c268dc386d6c028e0c4576`.
- [SSR Explorer 1.3.1 f115r JSON](https://simoneresearch.com/research/voynich/explorer/data/v1/folio/f115r.json). SHA-256: `c0bc224426a3ee394d5291da84a838333a0b23255d7fe1b11f95747dded670a1`. Use the ZL3b reading and the underlying Yale pixel coordinates.

Compare the Allen `ink_*` rectangle (not the fitted `box_*` rectangle) to the Explorer word rectangle. For the grouped check, concatenate the display readings within the same Explorer `certain_word` group in file order and take the bounding union of their boxes. Require both the EVA string and all four rectangle coordinates to match. Do not infer a new grouping from rectangle proximity alone.

| Allen word | Explorer display word | EVA | x0 y0 x1 y1 |
|---:|:---|:---|:---|
| 1 | 1 | kcheor | 257 621 407 691 |
| 2 | 2 | cheol | 442 665 560 713 |
| 3 | 3 | orair | 594 649 720 699 |
| 4 | 4 + 5 | otchedar | 743 645 949 705 |
| 5 | 6 | lor | 981 663 1088 708 |
| 6 | 7 | aiin | 1089 662 1178 702 |
| 7 | 8 | qokain | 1220 652 1389 747 |
| 8 | 9 | qoteeol | 1417 653 1609 746 |
| 9 | 10 | dar | 1653 687 1732 738 |
| 10 | 11 | ar | 1761 692 1818 743 |
| 11 | 12 | al | 1828 719 1897 760 |
| 12 | 13 | opchedy | 1908 693 2088 793 |
| 13 | 14 | darom | 2108 727 2264 803 |

Explorer display words 4 (`ot`, 743 645 804 702) and 5 (`chedar`, 796 664 949 705) form one certain-word group. The strict singleton join recovers 12 matches and leaves these pieces unmatched; the grouped join recovers all 13. A same-ordinal join leaves Explorer word 14 orphaned and attaches the wrong reading and rectangle at Allen positions 4–13. For example, Allen word 7 `qokain` maps to Explorer word 8, not 7.

Control lines .5 and .36 have identical text at all 19 ordinal positions (11 + 8). Only 17/19 controls have identical word rectangles, so ordinal agreement does not itself guarantee a rectangle match. Word-rectangle agreement also does not establish the correctness of individual glyph boxes. Both exports share underlying optical annotations; the agreement is not independent validation against the scan.
