# 2026-12-16 space_above

```toml
name = "space_above"
date = 2026-12-16
what = "Does the room left by the line above explain the p / f of a paragraph's first line (I395, I396)? A check prompted by alxbouchard/voynich-research, study 146 (quire 20, hand 3, in pixels: single-stem gallows 30.9 % past the end of the previous paragraph's last line against 13.7 % under its text)"
question = "Is the p / f share of the gallows of a first line higher where the line above has already ended, and does the surplus of p / f and the foreign content of the first line (I396) survive under the text of the line above alone?"
measure = "ZL prose, width in EVA characters (a word = sum of its units' lengths, a space = 1); every gallows unit (k t p f and benches) outside the line's first word, its centre x against the length L of the line above on the same page; under x <= L - 3, free x >= L + 3; share of p / f among gallows, free minus under; for I396 the share of the first line's words with p / f that are words of the ordinary lines of their page after p>k f>t, by zone"
null = "the lengths L of the lines above dealt among the first lines of the same page, x of every gallows kept (2000 draws); it carries the dependence of p / f on the position in the line"
control = "on the manuscript's first lines and positions, p / f redrawn: plant with 2.25 times the under share in the free zone z >= 3 in 20 of 20 (median z +7.4); the same share in both zones z >= 3 in 0 of 20 (median z -0.5)"
script = "workbench/b0/2026-12-16_misto/misto_space_above.py"
commit = "see git log"
verdict = "holds in B and hand 3, no in A and hand 1, weak in hand 2: the room above raises p / f in the first line; I396 stands: under the text alone the first line still writes p / f 5 to 13 times more than the ordinary lines and its mapped words stay foreign to the page"
result = "first lines with a paragraph above (527 with a gallows): p / f free 0.378 (1054 gallows), under 0.187 (1467), +0.190 against the null +0.111 ± 0.012, z +6.3; B +0.220 (z +6.5), A +0.009 (z -0.2), hand 1 -0.008 (z -0.8), hand 2 +0.173 (z +1.1), hand 3 +0.246 (z +6.5), quire 20 hand 3 +0.244 (z +6.3); ordinary lines p / f 0.026; page first lines 0.443; under the text the first line p / f 0.187 (A 0.333, B 0.164, hand 3 0.124); mapped words of the page under 0.120, free 0.141 (I396: 0.10)"
facts = ["I534"]
files = ["space_above_run.txt"]
data_in_git = true
filled = "agent, 16 Dec 2026"
```

**Question.** [alxbouchard/voynich-research, study 146](https://github.com/alxbouchard/voynich-research/blob/main/research/2026-12-15-blanc-au-dessus/RAPPORT.md) measured in pixels on 21 pages of quire 20 (hand 3) that the single-stem gallows of a paragraph's first line stand more often where the previous paragraph has already ended. If this holds generally, part of I396 ("the first line writes p / f where the rest writes k / t") and of I395 (the paragraph border of the gallows lies in the first line) would be the scribe's use of space, not content.

**Registration.** The rule, the checks and the prediction were registered by `box.control` before the measurement (header of `space_above_run.txt`, rule sha256 `5362e123…`).

**Command** (from `data/`):

```
PYTHONPATH=../scripts:../workbench/b0/2026-11-24_meze uv run --project .. python ../workbench/b0/2026-12-16_misto/misto_space_above.py > results/2026-12-16_space_above/space_above_run.txt
```

**Controls.** Plant with room effect: 20 of 20 at z >= 3. Plant without room effect: 0 of 20. The measure sees the effect and does not invent it.

**(1, 2) The room above, first lines with a paragraph above on the same page.**

| text | lines with a gallows | p / f free | p / f under | free − under | null | z |
|---|---|---|---|---|---|---|
| ZL all | 527 | 0.378 (1054) | 0.187 (1467) | +0.190 | +0.111 ± 0.012 | +6.3 |
| ZL A | 114 | 0.343 (143) | 0.333 (213) | +0.009 | +0.014 ± 0.021 | −0.2 |
| ZL B | 402 | 0.384 (901) | 0.164 (1246) | +0.220 | +0.127 ± 0.014 | +6.5 |
| hand 1 | 109 | 0.328 | 0.337 | −0.008 | +0.006 | −0.8 |
| hand 2 | 120 | 0.415 | 0.242 | +0.173 | +0.147 | +1.1 |
| hand 3 | 263 | 0.370 | 0.124 | +0.246 | +0.129 | +6.5 |
| quire 20, hand 3 | 250 | 0.367 | 0.123 | +0.244 | +0.128 | +6.3 |

- The null is itself far above zero: p / f depend on the position in the line, the room comes on top of it.
- Study 146 replicates in ZL as a character proxy for hand 3, and the effect is the whole of language B. In language A (hand 1) the room does nothing.

**(3) Beside.** Ordinary lines p / f 0.026 (12 022 gallows). A page's first lines (no line above) 0.443. Ordinary lines under a short line: 46 free gallows only, z +1.7.

**(4) I396 by the zone.**

| text | p / f under the text | p / f free | mapped words of the page, under | free |
|---|---|---|---|---|
| ZL all | 0.187 | 0.378 | 0.120 | 0.141 |
| A | 0.333 | 0.343 | 0.086 | 0.143 |
| B | 0.164 | 0.384 | 0.132 | 0.139 |
| hand 3 | 0.124 | 0.370 | 0.162 | 0.139 |

- Under the text of the line above, where there is no room, the first line still writes p / f 0.187 against 0.026 of the ordinary lines (7 times; hand 3 5 times, A 13 times).
- Its words with p / f, mapped p>k f>t, are words of their page in 0.12 to 0.16 in both zones, like I396's 0.10. The foreign content does not depend on the room.

**Verdict.** The room above is a real modulating effect in B (hand 3 above all), not in A. It does not explain I396: the surplus of p / f and the foreign content of the first line hold under the text alone. I396 stands; it gains a known modulation in B.

**Limits.** Width in EVA characters, not pixels; a gallows whose word straddles the end of the line above is counted by its centre; the first word of the line is out (as in study 146). I395 (the border of the gallows) was not recomputed by zone; since the p / f surplus stays under the text, the border is not expected to vanish, but this is not measured.
