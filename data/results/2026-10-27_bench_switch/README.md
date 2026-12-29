# 2026-10-27 bench_switch

```toml
name = "bench_switch"
date = 2026-10-27
datum_zdroj = "git: commit 7a1bf207, which added the oldest file"
family = ""
what = "Bench as a mark of the transition between rings (I241)"
question = "Does the bench mark the place where the scribe switches the ring he copies from?"
measure = "per (reading, rule): the share of benches that stand at a switch. canon: the first unit of a piece that switches lies in the bench's three units; mark: the piece that switches starts at the bench's letter. rule any: any switch; rule 24 (his precise variant): a switch into ring 2 or 4."
null = "(decided, why) the bench labels permuted among the sites of the same page, class, unit before (word start / q / o / e / y / other) and unit after (end / e / a-family, i, n / y / o / other). It keeps the page (the wheel set per page), the bench on a tall sign with what follows it (I215), the prefix that picks the bench (I218: the bench at the word's start in hand 1, the prefix's stroke) and the seam (the units of every word stay; a word-start site stays a word-start site). A site that gets the bench is placed again by the same code (its word with that site as a bench, the previous word's chosen placement kept; the next word is not moved: an approximation). NULL_DRAWS draws; z = (real - null…"
control = "box.control, registered before anything is measured. Plants in the hand's shape (its pages, lines, words per line; Latin letters of geo_readback.PLANT_TEXT, a letter a word) written by wave 2's machine (geo_readback2.Wheel.written: verbose = the ring 4 glyph on the line in front when there is one, then the whole item of the output ring under a thread, geometry T34, the beak one place a word, beak and origin drawn per page), the output alternating 1-3 or 3-1 by the word's order in its line (out alt13 / alt31, drawn per page); 4 % local slips and F 0.1 foreign units (box.control.plant.scribe), after the benches. plant (mark) the first letter of every piece that switches ring (any) / of every…"
script = "scripts/analysis/lavice/bench_switch.py"
scripts = ["scripts/analysis/lavice/bench_switch.py"]
commit = "7a1bf207"
verdict = "no / holds"
result = "no. Exact variant (mark 24) z 0.57 / 1.05 / 0.16, power 1.00 everywhere; general (mark any) z 0.23 / 1.26 / −1.36, power 0.98 / 0.96 / 0.87; checks passed (plant median z 7.5 and 5.2). The raw share of benches at a switch is high (0.65 / 0.56 / 0.56), but the null is the same (0.65 / 0.55 / 0.57): benches stand in places (word start, after a prefix, I218) where the ring changes anyway. Canonical reading: any z 0.66 / 1.07 / −1.64, power 0.44 / 0.78 / 0.19 → weak (before the canon `sh`+`y` undecided); canon 24 check failed (the wave 2 writer does not produce that variant, plant 0 places). For brute force: the bench is not a state anchor (unlike `q`, I235). · I241: Benches do not stand at a ring switch more often than the null (no), not even in RemoteFox's exact variant (first letter from ring 2/4 in a bench). The raw share of benches at a switch is high, but the null is the same: benches stand in places (word start, after a prefix, I218) where the ring changes anyway. Canonical reading `e X e` weak. The bench is not a state anchor (unlike `q`, I235). (mark 24 z 0.57 / 1.05 / 0.16, power 1.00 everywhere; mark any z 0.23 / 1.26 / −1.36, power 0.98 / 0.96 / 0.87; share at a switch 0.65 / 0.56 / 0.56, null 0.65 / 0.55 / 0.57; canon any z 0.66 / 1.07 / −1.64, power 0.44 / 0.78 / 0.19 (weak everywhere); f66r z −0.52 (39 benches, aside))"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Bench as a mark of the transition between rings (I241); docs/fakta/fakta.toml I241"
facts = ["I241"]
files = ["bench_switch_run.txt"]
data_in_git = true
filled = "auto"
```

Bench as a mark of the transition between rings (I241)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [bench_switch_run.txt](bench_switch_run.txt).
