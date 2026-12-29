# Where a possible extra sign precedes a familiar word (A21 and E14)

```toml
date = 2026-12-16
name = "attached"
family = "astra"
what = "Occurrence index for the existing A21 and E14 line-opening rules in ZL3b-n."
question = "Which first words admit a split, and where does the remaining word occur independently?"
measure = "One record per original first word, with separate records when E14 skips an unreadable opening."
null = "Data export only. See the original A21 and E14 controls."
control = "Exact A21 identities, independent E14 decisions, raw transcription and rendered gallery word anchors."
script = "data/results/2026-12-16_attached/export.py"
verdict = "holds"
result = "The index reproduces the 324 paragraph and 801 other line candidates of A21. E14 is recorded separately."
facts = ["A21", "E14"]
scripts = ["data/results/2026-12-16_attached/export.py", "data/results/2026-12-16_attached/check.py"]
commit = "f6b2681f"
files = ["paragraphs.csv", "attached.csv", "starts.tsv", "run.txt", "check.txt"]
data_in_git = true
filled = "16 Dec 2026"
```

| File | Contents |
|---|---|
| [paragraphs.csv](paragraphs.csv) | 324 A21 candidates at paragraph starts. Start here for initial gallows. |
| [attached.csv](attached.csv) | All 1,125 A21 candidates, including the 324 above. |
| [starts.tsv](starts.tsv) | All 4,130 original paragraph-text line openings, including non-matches, plus 44 later words selected for evaluation by E14. |

The assignment is a **candidate split**, not an assertion that the scribe added
a letter or set a wheel. This index reproduces two existing rules using ZL3b-n.
The filters differ, so the two totals should never be added together. The
CSV files are comma-delimited UTF-8 with a header. The TSV uses tabs.
Use a CSV reader because commas can also occur in the transcriptions.

## Try it on f66r

Filter `base` to `daiin` and `page` to `f66r` in the full A21 CSV.

| Location | Original | Candidate letter | Base | Example outside the first position |
|---|---|---|---|---|
| [f66r.50.1](https://voynich.rfox.eu/site/g/i/data/scans/f66r.jpg.html#f66r.50.1) | pdaiin | p | daiin | [f66r.61.5](https://voynich.rfox.eu/site/g/i/data/scans/f66r.jpg.html#f66r.61.5) |
| [f66r.74.1](https://voynich.rfox.eu/site/g/i/data/scans/f66r.jpg.html#f66r.74.1) | ydaiin | y | daiin | [f66r.61.5](https://voynich.rfox.eu/site/g/i/data/scans/f66r.jpg.html#f66r.61.5) |

The two splits are one sign deep. For example, `pydaiin` gives `p` and
`ydaiin`. No second pass removes the `y`. Filter `letter` to `p` to inspect
other bases. In the TSV filter `e14 = 1` for the wider rule, or use
`place = 1` for exactly one record per source line.

## Which rule selected the sign?

**A21.** The [token table](../../corpus/tokens.tsv) stores the decision in
`letter` and `stem`. The [corpus builder](../../../scripts/corpus.py)
considers clean first words on lines with at least two words. It learns
overrepresented starting signs separately for paragraph starts and other
line starts. Each must occur at least 20 times and be at least 1.5 times
as frequent proportionally as in later positions. Outside the first
position the remainder must occur at least five times and at least ten
times as often as the whole word. The count includes line ends.

| A21 position | Eligible | Candidates | Breakdown |
|---|---:|---:|---|
| Paragraph | 712 | 324 | p 182, t 94, k 34, f 14 |
| Other line | 3,319 | 801 | y 237, d 214, t 157, s 156, p 37 |

**E14.** The [original analysis](../../../scripts/archive/analysis/extra_letter.py)
skips words containing `?` before choosing the first remaining word.
It requires more than two glyphs in the whole word and at least three
later-position occurrences of the base, strictly more than the whole.
A run of i's counts as one glyph here. Its own position counts explain
why, for example, `daiin` has 657 interior occurrences under E14 and
659 under A21. The pooled reference counts use the whole input, as in
the original scripts.

| E14 language | Paragraph first line | Second line | Later lines |
|---|---:|---:|---:|
| A | 129 / 234 | 133 / 234 | 585 / 1,089 |
| B | 270 / 479 | 257 / 479 | 821 / 1,520 |
| Unclassified | 11 / 27 | 16 / 27 | 21 / 41 |

The unclassified group is supplied for completeness. The original A/B
comparison excludes it. E14 evaluates a shifted word on 44 lines, of
which 14 pass. There are 2,243 E14 matches including those rows and all
languages. Of the A21 matches, 1,120 also pass E14. The other five
(`to`, `yt`, `ko`, `py`, `so`) are too short for E14.

## Field guide

| Columns | Meaning |
|---|---|
| `location`, `page`, `locus`, `locus_no`, `place` | ZL page, source locus and one-based word position. Join the token table on page, locus_no and place. Locus numbers include non-text entries. |
| `scope` | `paragraph` for a literal first word with the ZL opening marker, `line` for another first word, `shifted` for a later E14 evaluation. |
| `word`, `letter`, `base`, `rule` | Normalised token, proposed first glyph, remainder and supporting rule(s). The last three are empty when neither selected the word. |
| `gallery`, `base_example`, `base_gallery`, `base_example_pool` | Word link, location and link of one separate occurrence of the base, and the pool used. Prefer the same page, then hand and language, then file order. Prefer A21 for shared candidates. A gallery word anchor can exist even where the scan has no overlay. |
| `reading`, `hand`, `language`, `line_words` | The measured source is always ZL3b-n. Hand, Currier language and line length come from the corpus. |
| `before`, `after`, `uncertain_after`, `noise` | Original corpus separators. A comma is an uncertain space, a dot a space, a slash a drawing break and a vertical bar a line edge. The flag is 1 for a following comma. Noise is the corpus classification. |
| `a21_eligible`, `a21`, `a21_tag`, `a21_stem` | Eligibility, decision and original corpus fields, including unchanged stems. |
| `e14_eligible`, `e14`, `e14_language`, `e14_para_line` | Whether E14 evaluated this word, the decision, language and one-based line within its own paragraph grouping. |
| `first_glyph`, `rest` | Mechanical cut, also shown for negatives so a different criterion can be tested. |
| `a21_word_inside`, `a21_rest_inside`, `e14_word_inside`, `e14_rest_inside` | Counts outside first position in each rule's own pool. |
| `raw_word`, `zl_line` | Gallery spelling and the source text after the locus header, retaining punctuation, alternatives, tags and uncertainties. |
| `remotefox_status`, `remotefox_line` | Independent line from [the reading files](../../../remotefox/cteni/), excluding comments. `registered` means the project loader uses that page, `file_only` means a file exists, blank means no matching line. No automatic word alignment or replacement of ZL. |

## Reproduce

Run from the root with the project environment. The [exporter](export.py)
checks the archived A21 identities and E14 grouping. The [audit](check.py)
reads the stored files independently, compares both decisions and checks
the gallery generator's actual word anchors for the targets and examples.
The gallery site need not be online to run the audit.

```bash
cd data
export PYTHONPATH=../scripts:../scripts/archive/analysis
d=results/2026-12-16_attached
out=$(mktemp -d)
python3 "$d/export.py" "$out"
python3 "$d/check.py" "$out"
for file in attached.csv paragraphs.csv starts.tsv; do cmp "$d/$file" "$out/$file"; done
```
