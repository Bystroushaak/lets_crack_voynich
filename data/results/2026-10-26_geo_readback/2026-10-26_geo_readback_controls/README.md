# 2026-10-26 geo_readback_controls

```toml
name = "geo_readback_controls"
date = 2026-10-26
datum_zdroj = "git: commit 39979678, which added the oldest file"
family = "geo_readback"
what = "Geometric search with reading back, wave 1 on f66r (I223)"
question = "Geometric search with reading back, wave 1 on f66r (RemoteFox's theory, remotefox/remotefox_teorie.md, \"How to try it out\", 26 Oct 2026; where the controller's or Fable's messages differ, the page holds): does a machine of the wheel f57v, worked by hand, read f66r back into Latin, its key read off the signs his reading of f66r writes before its lines?"
measure = "log2 P(page | machine) / P(page | book units): the forward algorithm over (beak, class before) under a bigram model of Latin over the 17 classes of the row (box.sources.corpora, the plants' text held out). 10368 machines (unit 2 x shape 3 x piece 4 x step 9 x setting 2 x rule 3 x lone o 2 x discs 2 x direction 2), each one setting: the page's. read = share of words its pieces explain better than a slip. Languages beside, not the verdict (RemoteFox: \"langdetect and look\"; a general langdetect does not work on classes): the LANG_TOP machines with the best Latin score of every search, again under every period language of box.sources.corpora with Latin letters (75; same fold into the 17 classes…"
null = "NULL_PLAN, each draw the whole search (maximum over machines): signs = the signs dealt among blocks of the same size; wheel = the items of rings 1, 3, 4 dealt among the slots of their ring (geometry, row and beaks stay); lines = the lines dealt among the line slots. f66r: all three x 20; the plants and Timm: the wheel x 10 (Fable). Per family the excess of every machine over the mean of its draws (bits; not z, see statistic()), G = max excess, the null G of every draw against the others (leave one out, needs 3 draws); a plant passes when the best machine has its key (true rank beside: a twin with a freer unit may stand before it). The page holds when G is above the largest null G in all thr…"
control = "box.control, rule and prediction registered first. Plants in the manuscript's shape (Fable; voynich-dev, the control): Latin held out of the model runs across the words, every cipher word is cut where it reaches the length in units of f66r's word in its place; f66r's lines under the plant's own column of signs (drawn from f66r's); 4 % local slips (box.control.scribe). plant = letter unit, half after, no step, rule place, F 0.1 (his main reading); plantF5 = the same at F 0.5 (where resolution ends, no check); plant2 = verbose, half after, autokey, rule ring4, 1|2|34 ccw, F 0.1. Negative: Timm's self-citation (self_citation.py) on f66r's lines."
script = "scripts/bruteforcers/geo_readback/geo_readback.py"
scripts = ["scripts/bruteforcers/geo_readback/geo_readback.py"]
commit = "39979678"
verdict = "weak"
result = "weak, page not read. Wave 1 (`geo_readback`, 10,368 machines: unit letter / letter → word, thread / ruler / no line, piece whole / half before / half after (piece sign dropped from the verdict: unreadable), step 9 values, setting per line / block, rule sign → setting 3, discs 12|34 and 1|2|34, direction 2) on f66r in his reading with the key from the column: the true wheel does not read the page better than shuffled wheels (G 830 against the nulls' maximum 925), shuffled signs (170 / 215) or shuffled lines (138 / 201); excess −94, below Timm's floor (−147). Plant of the same shape +1,855 and +1,395, true machine first, reads back 0.43 / 0.36; Timm +2.9. Power not declared, hence \"weak\", not \"no\". His bet (12|34, input row, whole item or half, step by a place) was inside the space and did not read the page."
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Geometric search with reading back, wave 1 on f66r (I223)"
facts = []
files = ["geo_readback_controls_run.txt"]
data_in_git = true
filled = "auto"
```

Geometric search with reading back, wave 1 on f66r (I223)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [geo_readback_controls_run.txt](geo_readback_controls_run.txt).
