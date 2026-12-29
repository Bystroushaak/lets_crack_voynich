# 2026-10-23 line_start_state_remotefox

```toml
name = "line_start_state_remotefox"
date = 2026-10-23
datum_zdroj = "git: commit a686b759, which added the oldest file"
family = "line_start_state"
what = "The setting of a line from its start: can a reader who opens the book anywhere learn the wheel's setting at the start of a line from the text?"
question = "does the first unit of a line (or the extra glyph in front of its first word, I99, the letters layer of corpus.py) carry information about the REST of the line beyond what the seam and the place in the line give? A line written from one setting fixed by its start ties its first unit to the pieces of all its words."
measure = "mutual information I(X; rest symbol) in bits over the pooled pairs of a hand, minus the mean of the same over NULL_DRAWS nulls (excess), and z against the nulls' spread."
null = "both permute X among lines, keeping every rest word at its place in its line (the place in the line held by construction): seam = within (first line of a paragraph or not, the last coarse symbol of the line's first word): holds the seam from word 1 to word 2 and the paragraph's opening line; page = within the page: holds what a page shares (topic, a page's setting, the hand's habits on that page); both = within (page, class of the last symbol of word 1: y, ...n, l, r, s, other): holds the two at once (added after the first run: each single null holds one path only, and a page-set plant passes the seam null at z 11). The condition asks for excess over all three: a line's own setting is neith…"
control = "a planted text from sieve_grammar (shape of hand 2's even pages): the machine in2sign twin out4spoke with the indicator rule (a row sign glued in front of the line sets the turn, every word written from it), nulls F 0.3 inside words, the generator's scribe errors (4 % of letters), then transcription errors on the coarse symbols: 3 % replaced by a random symbol, r <-> s swapped at 25 %, i n <-> n at 25 %. It must be found (excess over both nulls, z > 3, hooks off and on); the same text with X shuffled across all lines must not; a machine with no setting at all (driver none) must not; a machine set by the page (driver page) must not pass the page null. What RemoteFox said vs what the agent ad…"
script = "scripts/archive/analysis/line_start_state.py"
scripts = ["scripts/archive/analysis/line_start_state.py"]
commit = "a686b759"
verdict = ""
result = "not written"
zdroj_vysledku = ""
facts = []
files = ["line_start_state_remotefox_run.txt"]
data_in_git = true
filled = "auto, výsledek nezapsán"
```

The setting of a line from its start: can a reader who opens the book anywhere learn the wheel's setting at the start of a line from the text?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git. There is no result in FAKTA or in an experiment record that would name the files.

Files: [line_start_state_remotefox_run.txt](line_start_state_remotefox_run.txt).
