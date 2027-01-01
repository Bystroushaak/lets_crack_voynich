# Down the body of a paragraph: endings in a run of e grow in A, words with e thin out in B

```toml
date = "2027-01-01"
name = "e_down_the_paragraph"
family = ""
what = "The share of endings in a run of e, of words with e and with ee, and of qo among words starting o or qo, by the depth of the line in the body of a paragraph, against the lines of the body shuffled inside the paragraph; and the same word with and without the piece, which of the two stands higher."
question = "Does anything change from the upper lines of a paragraph to the lower ones, apart from the first line and the first sign of a line? A lab run (2027-01-01_lab_canon_sh_and_zipf_stream) claims two directions down a paragraph of B on selected cores: o to qo, and ey / edy to y."
measure = "Slope of the share in points per line down, the mean of every paragraph taken off. Body = lines of a paragraph without the first; lines of three or more words of plain letters; bodies of four or more lines. Pairs: a word and its other form (without the run of e before y; with q in front) in one body three or more lines apart."
null = "The lines of a body shuffled inside their paragraph, 300 times; it keeps what every paragraph holds and loses the order of its lines. Seed 20270101."
control = "On the real bodies the outcome is drawn again with a planted slope: none gives a hit in 2 to 3 of 100 texts, a slope of the size found in 96 to 98 of 100, half of it in 43 to 49."
script = "data/results/2027-01-01_e_down_the_paragraph/e_down_the_paragraph.py"
verdict = "partly"
result = "In language A the share of endings e..y and e..dy among words ending in y grows down the body by +1.34 points a line (z +4.1, 0 of 300; IT +1.25, z +3.9); in B words with e thin out by -0.43 points a line (z -3.3, 0 of 300; IT -0.40, z -2.9). The two directions are opposite and small. The direction o to qo claimed by the lab run does not hold on all words (530 against 561, z -0.5); ey / edy to y in B is weak (355 against 248, z +1.7)."
facts = ["I697", "I682", "I685", "I388", "I219", "I382"]
scripts = ["data/results/2027-01-01_e_down_the_paragraph/e_down_the_paragraph.py"]
files = ["data/results/2027-01-01_e_down_the_paragraph/e_down_the_paragraph_run.txt"]
data_in_git = true
filled = "1 Jan 2027"
```

Written by the wheel agent while reviewing the lab run `2027-01-01_lab_canon_sh_and_zipf_stream`. That run counts,
on a selected set of rare cores, pairs of words with the same core three or more lines apart in a paragraph and
reports `o` above and `qo` below 20 to 3, and `ey` / `edy` above and `y` below 24 to 7. The registry so far
measures the depth of a line in a paragraph only for the first sign of the line (I682, E13, E20). Here the same
question is put to all words.

## How to run

From `data/`, about two minutes:

```
PYTHONPATH=../scripts python3 results/2027-01-01_e_down_the_paragraph/e_down_the_paragraph.py all
```

Subcommands: `profile`, `slopes`, `pairs`, `plants`. The recorded output is `e_down_the_paragraph_run.txt`.

## What comes out

RemoteFox's reading first, IT in brackets. Points of share per line down; z against the shuffled lines.

| | A | B |
| --- | --- | --- |
| bodies of four or more lines | 152 (IT 150) | 194 (194) |
| endings `e..y` / `e..dy` among words ending in `y` | 27.5 % of 2,269; **+1.34, z +4.1, 0 of 300** (IT +1.25, z +3.9) | 65.7 % of 6,009; -0.32, z -2.2, 7 of 300 (IT -0.24, z -1.6) |
| the same, last line of the paragraph and edge words of lines left out | +1.76, z +3.6, 0 of 300 (IT +1.62, z +3.2) | -0.27, z -1.6 (IT -0.18, z -1.1) |
| words with `e` among all words | 22.9 % of 7,330; +0.37, z +2.0 (IT +0.25, z +1.3) | 43.9 % of 12,848; **-0.43, z -3.3, 0 of 300** (IT -0.40, z -2.9) |
| the same, last line and edge words left out | +0.52, z +1.9 (IT +0.46, z +1.8) | -0.51, z -3.1, 1 of 300 (IT -0.47, z -2.8) |
| words with `ee` | +0.13, z +1.2 (IT +0.12, z +1.2) | -0.27, z -3.1, 3 of 300 (IT -0.30, z -3.1); edges left out -0.21, z -1.7 (IT z -2.1) |
| `qo` among words starting `o` or `qo` | -0.87, z -2.5 (IT -0.73, z -1.8); edges left out -0.18, z -0.3 | -0.09, z -0.4 (IT +0.06, z +0.4) |
| same word, `stem + e..(d)y` above and `stem + y` below, 3 or more lines apart | 11 against 37, z -3.1, 0 of 300 (IT 12 against 36, z -2.7) | 355 against 248, z +1.7, 25 of 300 (IT 336 against 253, z +1.1) |
| same word, `oX` above and `qoX` below | 44 against 40, z +0.3 (IT 43 against 44) | 530 against 561, z -0.5 (IT 560 against 498, z +0.7) |

By hand, whole body: hand 1 (A) endings +1.20, z +3.2 (IT +1.19, z +3.1); hand 2 (B) words with `e` -0.27,
z -1.7, with `ee` -0.35, z -3.3 (IT -0.42, z -3.8); hand 3 (B) words with `e` -0.72, z -3.1 (IT -0.67, z -2.5),
endings -0.53, z -2.4.

**Control.** The words and their lines stay, the outcome is drawn again from the share of the paragraph plus a
planted slope. A, endings: no slope is reported in 3 of 100 texts, +0.67 a line in 49, +1.34 in 98. B, words with
`e`: none 2 of 100, -0.21 in 43, -0.43 in 96.

## Reading

- In A the endings in a run of `e` get more frequent line by line down the body; the same word is found
  with the run of `e` lower and without it higher three times as often as the other way. It holds with the last
  line of the paragraph and the edge words of lines left out, so it is not the loss of these endings where the
  writing stops (I685), which would work the other way.
- In B the words with `e` get rarer down the body, by about four points over ten lines. The endings alone follow
  weakly in the same direction.
- The plain shares by line in B rise at the sixth line and beyond (`profile`): the bodies that reach that far
  hold more `e` as a whole. The page is the likely reason (I219); that was not checked. The slope inside a
  paragraph has the other sign, and the two should not be read together.
- `o` to `qo` down a paragraph, as the lab run reports it for its selected cores, is not a direction of the text.

## Limits

- The slopes are small in size: about one point of share a line in A and under half a point in B. Half of
  such a slope would be found only in every second text.
- Depth counts lines that hold three or more words of plain letters; paragraphs as the transliteration marks them.
- A straight line in the depth; nothing is said about where in the body the change sits.
- Not split by section; A is almost all hand 1.
- Four outcomes, two languages and two populations were looked at; the two findings named are the ones at z 2.9
  or beyond in both readings.
