# Line openings: an added sign, a selected word, or both (replication)

```toml
datum = 2026-12-18
jmeno = "line_openings_replication"
rodina = "astra"
co = "Independent replication of two external line-opening studies, with the add/select mixture share estimated."
otazka = "Is the first word of a line an ordinary word with a sign added, an ordinary word selected because it already starts with that sign, or a mixture, and in what share?"
mira = "EM-fitted share pi of 'add' in P(w) = pi q_add(c) P(rest) + (1 - pi) q_select(c) P(w | c), vocabulary from the other half of the pages; held-out bits per opening; lobsterflo's line-above ratio R."
nula = "The same code on the second word of the line and on a random interior word of the line."
kontrola = "Openings replaced by planted ones at add shares 0, 0.25, 0.5, 0.75, 1 and by ordinary words; calibrated share within 0.15 in all four strata."
skript = "scripts/analysis/slovo/line_openings.py"
verdikt = "holds"
vysledek = "Both at once. Ordinary line openings: about one third added (A 0.34, B 0.29), the rest selected. Paragraph openings: about two thirds added (A 0.70, B 0.66). The line-above deficit replicates (A 0.40, B 0.64) and is no weaker for selected openings."
fakta = ["I589"]
skripty = ["scripts/analysis/slovo/line_openings.py"]
commit = "65180e68"
soubory = ["line_openings_run.txt"]
data_v_gitu = true
vyplneno = "18 Dec 2026"
```

## Sources and what was replicated

This is an **independent replication from the written method**. The method
was taken from the authors' reports and code, which were read for definitions
only. Nothing of their code was run, imported or copied; the implementation is
ours, on `box.sources` and `box.control`.

- Bouchard, *Comment sont faits les mots de début de ligne ?*,
  [RAPPORT.md](https://github.com/alxbouchard/voynich-research/blob/a18002fd887ae332b266a5dc8e403cbece338a19/research/2026-12-26-debuts-de-ligne/RAPPORT.md)
  and [PROTOCOLE.md](https://github.com/alxbouchard/voynich-research/blob/a18002fd887ae332b266a5dc8e403cbece338a19/research/2026-12-26-debuts-de-ligne/PROTOCOLE.md)
  at revision `a18002fd887ae332b266a5dc8e403cbece338a19`.
  Claim: a fixed 50:50 mixture of "add a sign" and "select a word that already
  starts with it" predicts ordinary line openings better than either alone; the
  share was not estimated.
- lobsterflo, *Lines avoid opening with the glyph above*,
  [REPORT.md](https://github.com/lobsterflo/voynich-manuscript/blob/7c9ebe36a393999dad393b4de4a347682a0f3aea/research/line_openings/REPORT.md)
  and [PROTOCOL.md](https://github.com/lobsterflo/voynich-manuscript/blob/7c9ebe36a393999dad393b4de4a347682a0f3aea/research/line_openings/PROTOCOL.md)
  at revision `7c9ebe36a393999dad393b4de4a347682a0f3aea`.
  Claim: a continuation line opens with the glyph above less often than chance
  (R 0.45 in A, 0.61 in B), and the opening glyph reads as an addition in A but
  not in B.

What we already had: the extra sign itself (A21, E14 and the
[opening index](../2026-12-16_attached/README.md)) and the avoidance of the
glyph above (I46, E12). I46 already showed that the avoidance belongs to the
first sign as such, not to an added sign. The add-or-select share was not
measured before.

## Method

Text from `box.sources`: RemoteFox's reading where he read the page (f49v,
f58r, f66r, f85r1), ZL elsewhere; ZL alone as a second row. Canonical units
(`ch`, `sh`, benches and the `a` family are one unit each; `r` and `s` apart).
Currier A and B separately. The first line of a `box.sources` paragraph is a
paragraph opening, every other line an ordinary line opening. Only lines with at
least two words count, as in Bouchard.

Pages alternate between two halves within a language. Each opening is scored
against interior words (not first, not last in the line) of the other half:

- **add:** `q_add(c) * P(rest)`, the sign `c` in front of an ordinary word;
- **select:** `q_select(c) * P(w | first unit c)`, an ordinary word chosen for
  its first sign;
- a fixed 1 % unit-trigram backoff for unknown forms, as in Bouchard.

The share `pi` and both sign distributions are fitted by EM. The calibrated
share maps `pi` linearly between an all-select plant (0) and an all-add plant
(1) of the same stratum.

**Control** (in the run before the manuscript): each opening of the
manuscript's own lines is replaced by a planted one. Add plants put a sign from
the opening excess before an interior token. Select plants take an interior
token starting with a sign from the opening distribution. The plants cover add
shares of 0.25, 0.5 and 0.75, and ordinary interior tokens serve as the
negative. All calibrated shares return within 0.07 of the plant, and the
negative stays at or below 0. On paragraph openings the raw `pi` of a
pure-select plant is 0.18 to 0.25. Rare `p`/`t`/`k` words absent from the other
half are explained as sign plus a common rest. Hence the calibration, which was
recorded in the registration before the manuscript was measured.

## Result

| Stratum | Openings | pi [95 % page bootstrap] | Null: 2nd word / random interior | Calibrated add share | Verdict |
|---|---:|---|---|---|---|
| A line | 1,308 | 0.375 [0.340, 0.408] | 0.103 / 0.115 | 0.34 [0.31, 0.38] | mixture |
| B line | 1,967 | 0.329 [0.299, 0.360] | 0.055 / 0.068 | 0.29 [0.26, 0.32] | mixture |
| A paragraph | 218 | 0.772 [0.670, 0.854] | 0.158 / 0.205 | 0.70 [0.57, 0.81] | undecided (mostly add) |
| B paragraph | 477 | 0.722 [0.655, 0.787] | 0.159 / 0.140 | 0.66 [0.58, 0.74] | mixture |

ZL alone gives the same within 0.01. By sign, using the mean posterior of add
on ordinary lines:

- `y` 0.70 (A) and 0.49 (B);
- `t` 0.55 and 0.61;
- `s` 0.49 and 0.34;
- `d` 0.33 and 0.41;
- `o` 0.34 and 0.21;
- `q` 0.18 and 0.03, which is selected.

On paragraph lines `p`, `t` and `k` are 0.67 to 0.87. A third to a half of
paragraph openings (`p` 36 of 75 in A, 97 of 256 in B) are explained by neither
model. Neither the word nor its rest occurs inside lines.

**What this means for the scribe's step:** an ordinary line opening is mostly a
whole word the procedure wrote. About one in three has a sign in front of an
ordinary word (`y`, `t`, `s`, `d`), and `q`-openings are never this. At
paragraph starts it is the reverse. Two in three are a gallows sign before an
ordinary word, and many of the rest are words that occur nowhere else.

### On real lines

| Locus | Opening | Sign + rest | Rest inside lines (other half) | Whole word inside lines | Posterior add |
|---|---|---|---:|---:|---:|
| [f66r.74](https://voynich.rfox.eu/site/g/i/data/scans/f66r.jpg.html#f66r.74.1) | `ydaiin` | `y` + `daiin` | 105 | 0 | 1.00 |
| [f66r.73](https://voynich.rfox.eu/site/g/i/data/scans/f66r.jpg.html#f66r.73.1) | `ysheeod` | `y` + `sheeod` | 1 | 0 | 1.00 |
| [f66r.72](https://voynich.rfox.eu/site/g/i/data/scans/f66r.jpg.html#f66r.72.1) | `sshedy` | `s` + `shedy` | 177 | 1 | 0.57 |
| [f66r.50](https://voynich.rfox.eu/site/g/i/data/scans/f66r.jpg.html#f66r.50.1) | `pdaiin` (paragraph) | `p` + `daiin` | 105 | 1 | 0.68 |
| [f66r.67](https://voynich.rfox.eu/site/g/i/data/scans/f66r.jpg.html#f66r.67.1) | `psheody` (paragraph) | `p` + `sheody` | 15 | 0 | 1.00 |
| [f66r.76](https://voynich.rfox.eu/site/g/i/data/scans/f66r.jpg.html#f66r.76.1) | `daiin` | `d` + `aiin` | 171 | 105 | 0.06 |
| [f66r.77](https://voynich.rfox.eu/site/g/i/data/scans/f66r.jpg.html#f66r.77.1) | `qokey` | `q` + `okey` | 16 | 39 | 0.00 |
| [f66r.52](https://voynich.rfox.eu/site/g/i/data/scans/f66r.jpg.html#f66r.52.1) | `ykshedy` | `y` + `kshedy` | 0 | 0 | neither |
| [f80v.24](https://voynich.rfox.eu/site/g/i/data/scans/f80v.jpg.html#f80v.24.1) | `yshedy` | `y` + `shedy` | 216 | 0 | 1.00 |
| [f84v.33](https://voynich.rfox.eu/site/g/i/data/scans/f84v.jpg.html#f84v.33.1) | `shedy` | `sh` + `edy` | 0 | 216 | 0.00 |

The full lists, including all f66r openings, are at the end of the
[run output](line_openings_run.txt).

### The glyph above

The opening is compared with the continuation line above in paragraphs with
`n >= 3` openings. The expectation is exact under permutation within the
paragraph.

| Language | All | Lower opening reads as add | Lower opening reads as select |
|---|---|---|---|
| A | 58 / 145.9 = **0.40** | 21 / 44.1 = 0.48 | 24 / 75.5 = 0.32 |
| B | 134 / 210.7 = **0.64** | 38 / 56.3 = 0.67 | 78 / 130.5 = 0.60 |

Selected openings avoid the glyph above at least as strongly as added ones.
The avoidance applies to the visible first sign whichever way the word arose,
as I46 found with the A21 marks.

## Comparison with their figures

| Quantity | Theirs | Ours |
|---|---|---|
| Bouchard, existence of whole form / without first sign, B line | 69 % / 80 % (1,966) | 69 % / 80 % (1,967) |
| same, A line | 59 % / 78 % (1,298) | 59 % / 78 % (1,308) |
| same, B / A paragraph | 25 % / 62 % (468); 24 % / 54 % (217) | 26 % / 62 % (477); 23 % / 54 % (218) |
| Bouchard bits, B line: ordinary / select / add / 50:50 | 13.7 / 13.1 / 14.8 / 12.2 | 13.73 / 13.12 / 14.80 / 12.19 |
| same, A line | 14.7 / 14.5 / 14.9 / 13.1 | 14.64 / 14.45 / 14.83 / 13.07 |
| same, B paragraph | 21.7 / 21.0 / 18.2 / 17.9 | 21.80 / 21.10 / 18.47 / 18.05 |
| same, A paragraph | 22.9 / 22.3 / 20.0 / 19.8 | 23.11 / 22.52 / 20.15 / 19.95 |
| Fitted mixture, bits (new) | not estimated | B line 11.92, A line 12.90, B para 17.94, A para 20.04 |
| lobsterflo R, A / B | 0.45 (51 / 113.4) / 0.61 (100 / 164.1) | 0.40 (58 / 145.9) / 0.64 (134 / 210.7) |
| lobsterflo: addition shown | A yes, B no | add share A 0.34, B 0.29 |

Bouchard's numbers replicate to a tenth of a bit. The small differences come
from three sources. Paragraphs come from `box.sources`, not the raw `<%>`
marks. Four pages use RemoteFox's reading. Units are canonical, so the `a`
family is one unit where he cut `ii`/`iii`. The fitted mixture beats his fixed
50:50 by 0.17 (A) and 0.27 (B) bits on ordinary lines and by 0.11 on B paragraphs. On A
paragraphs it is 0.09 worse (218 openings).

lobsterflo used the H transcription on the four fifths of the folios that were
not sealed. We use every folio with RemoteFox's reading or ZL, and
`box.sources` paragraphs. Hence more pairs and a slightly lower R in A. Their
"addition not shown in B" rests on a binary contrast: whether the word without
its first glyph is known, against interior words matched on first glyph and
length. B fails because its interior words also often lose a glyph and stay
known (77 % against 76 %). The likelihood fit weighs frequency, so `y` +
`shedy` (216) beats `yshedy` (0) even where both forms exist somewhere. It finds
an added sign in B too, only less often than in A.

## Limits

- The mixture has two pure components. A third kind of opening is visible in
  the "neither" rows: words whose form and rest are both absent inside lines,
  frequent on paragraphs. It is not modelled.
- Only the first unit is tested as the added sign. Two-unit additions and a
  replaced first sign are not separated from select.
- "Ordinary word" means a word seen inside lines of the other half. A rare word
  selected at a line start is therefore pushed toward "add". The calibration
  removes the average of this bias, not its variation between signs.
- Lines and paragraph boundaries are the transcription's. The line above was
  not checked on the scan.

## Reproduce

```bash
cd data
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/line_openings.py > results/2026-12-18_line_openings_replication/line_openings_run.txt
```

The run takes about 40 seconds on one x86 core. `--control-only` runs only the
planted openings.
