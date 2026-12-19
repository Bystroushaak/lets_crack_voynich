# Does the hook on sh record an exceptional entry? (I604)

```toml
datum = "2026-12-19"
jmeno = "pointer_marked"
rodina = "astra"
co = "Test a reversible choice of initial ch or sh on the I601 hand."
otazka = "Does the departure from the ordinary row predict which bench is marked?"
mira = "Masked prediction, exact matched permutations and common paths."
nula = "Always ch, reverse assignment and shuffled marks within page side and word remainder."
kontrola = "Both transcriptions, firm spaces, free phase, known inputs and all incoming hands for the f76v pairs."
skript = "data/results/2026-12-19_pointer_marked/marked.py"
verdikt = "negative"
vysledek = "Move predicts 632 of 1382 ZL sites against 891 always ch. Optional marking adds 1622 excerpts. The two spellings on adjacent lines of f76v share the last eleven hand settings."
fakta = ["I604"]
commit = "2af35708"
skripty = ["data/results/2026-12-19_pointer_marked/coverage_marks.py", "data/results/2026-12-19_pointer_marked/folio.py", "data/results/2026-12-19_pointer_marked/guide.py", "data/results/2026-12-19_pointer_marked/marked.py", "data/results/2026-12-19_pointer_marked/mask.py", "data/results/2026-12-19_pointer_marked/meeting.py", "data/results/2026-12-19_pointer_marked/repeat.py", "data/results/2026-12-19_pointer_marked/verify_marks.py"]
soubory = ["checks.txt", "conflicts.tsv", "contexts.tsv", "examples.tsv", "f76r.tsv", "f76r_inputs.tsv", "forced.tsv", "guide.template", "lines.tsv", "masked.tsv", "meeting.html", "meeting.tsv", "plan.md", "plant.tsv", "prefixes.tsv", "repeat.tsv", "repeat_checks.txt", "repeat_controls.tsv", "repeat_laws.tsv", "repeat_plan.md", "repeat_sites.tsv", "selection.tsv", "sites.tsv", "spans.tsv"]
data_v_gitu = true
vyplneno = "19 Dec 2026"
```

[Compare the eleven steps on the scan](meeting.html) · [Earlier rule](../2026-12-18_pointer_first_read/README.md) · [Plan](plan.md)

## Two adjacent lines on f76v

Look at the beginning of the word after qol on
[f76v.13–14](https://voynich.rfox.eu/site/g/i/data/scans/f76v.jpg.html#f76v.13.4).
The upper bench has a small hook. The lower bench is bare.
ZL and IT give the following three words at each location.

| Location | First word | Middle word | Next word | Following word |
|---|---|---|---|---|
| f76v.13.2–4 | sheedy | qol | **sh**eedy | okeeedy |
| f76v.14.1–3 | qokeedy | qol | **ch**eedy | otedy |

The two excerpts start differently. Under the optional rule below,
each three-word excerpt works from **one** of the 68 starting settings.
The upper one starts on P2 at phase 5. The lower one starts on P3 at
phase 8. The two paths meet at the first e of the first word.

| First word through the first e | End of first word | After qol | After the last word |
|---|---|---|---|
| sh · e → P1 / 2 / 9 | P2 / 16 / 6 | P1 / 7 / 12 | P2 / 16 / 13 |
| q · ok · e → P1 / 2 / 9 | P2 / 16 / 6 | P1 / 7 / 12 | P2 / 16 / 13 |

A setting lists pointer, last slot and follower position. Compare
the last eleven contacts, starting with that first e.

| Line | End of word one | Word two | Word three |
|---|---|---|---|
| Upper | e · e · d · y | qo · l | **sh** · e · e · d · y |
| Lower | e · e · d · y | qo · l | **ch** · e · e · d · y |
| Slots in both | 2 1 10 16 | 1 7 | 15 2 1 10 16 |

At the seventh contact the ordinary row is P2. Both paths use
that row and slot 15. The preceding six contacts, their word
boundaries, the hand settings after them and the entire input
of the next word are identical. A rule using only this information
must make the same choice at both benches. It cannot cover both
recorded spellings with these paths. The two first words still
differ before the common part. A writer could remember more.

The comparison survives starting in mid-line. Try all 4 × 17 × 17
possible hands before the space leading into qol. Exactly the same
18 admit each two-word excerpt. All reach P1 / 7 / 12 after qol.
Neither three-word excerpt survives the following word on its line.
See the [traces](meeting.tsv) and [context checks](contexts.tsv).

## When is there room for a hook?

Use [I601](../2026-12-18_pointer_first_read/README.md) with all
visible spaces active. At the start of a word call the ordinary
row B and the row actually chosen A. At the beginning of the
excerpt A and B are the supplied starting row. Leave every
literal sh alone.

* If B differs from P4, there is no literal initial sh. The
  table has sh only at P4/16. Slot 16 has no exceptional entry.
* If B is P4, both ch at slot 12 and sh at slot 16 have exactly
  the same possible continuations inside the word. The next row
  is the same. Neither slot has a proposal to leave P4 here.
  The two starts can give different follower positions.
* If B is P4 and I601 chose another row for initial ch, the whole
  word starting with ch must have failed on P4. Its sh counterpart
  fails there too. Otherwise the ordinary reading would take priority.

A writer can therefore mark an initial ch unless **A = B = P4**.
The writer makes the choice after selecting the row. The original
contacts and movements stay in place. A reader keeps any literal sh
and otherwise tries ch and checks the marking condition. Even where
the mark is optional, both spellings return the same inputs and hand
from a given start.

The planned **move** rule marks every eligible ch if and only if
A differs from B. **Stay** reverses this decision on eligible ch.
**Local** allows either spelling when B differs from P4.
**Optional** allows either at all eligible sites. **Plain** is I601.

## Can we predict the hook before seeing it?

Mask the initial bench of the right word in each adjacent pair
outside folios 40, 58, 80 and 108. Omit pairs interrupted by an
illustration. Supply the left word literally to I601 and test
every initial row with phase zero. Retain a site if ch followed
by the known remainder works, every viable path agrees on whether
the entry is exceptional and a literal P4 bench is impossible.
The selection function receives only the left word, the remainder
of the right word and the phase policy.

| Source | Candidates | Selected | Moves | sh on moves | Expected | Upper tail | Move correct | Always ch correct |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| ZL | 7097 | 1382 | 983 | 362 | 357.14 | 0.150 | 632 | 891 |
| IT | 7237 | 1354 | 962 | 358 | 353.62 | 0.183 | 612 | 858 |

Permute the marks within each page side and exact remainder of
the right word. Hold the number of marks per group fixed. Convolve
the exact hypergeometric counts of marks on moves. In ZL only 55
of 788 groups, covering 432 sites, can change the total. The range
is 310–397. The two transcriptions share the same manuscript.

Allowing all 17 initial phases and requiring both transcriptions
to agree on the words, position and firm space leaves 350 sites in
each. Of 120 moves 36 are marked, against 35.32 expected. Only 24
sites can vary under this control. The upper tail is 0.451.
These tails describe the stated permutations. Adjacent pairs can
overlap. See [selection](selection.tsv), [sites](sites.tsv) and
[all controls](masked.tsv).

## How often does the same path yield both spellings?

A separate search requires two firm pairs with the same preceding
word and following remainder, one ch and one sh. Omit preceding
words beginning ch or sh. Each spelling must have exactly one path
over all 68 starts under the optional rule, with identical settings
and inputs for both. [Five types](forced.tsv) pass. Two occur with
both spellings on the same page side. The other example is
[qokar shor and qokar chor on f86v5](https://voynich.rfox.eu/site/g/i/data/scans/c_86v_part_part_of_85_86_foldout.jpg.html#f86v5.2.6).
The f76v comparison was selected after this search.

On [f77r.35 and .37](https://voynich.rfox.eu/site/g/i/data/scans/f77r.jpg.html#f77r.35.5)
the fourth and fifth words are qokain sheedy and qokain cheedy.
Each pair admits 17 starts. Every path uses an exceptional entry.
Adding the previous word leaves one start on each line. Both reach
P4 / 8 / 2 before the bench and enter P2. The two spellings thus
also occur with the same exceptional entry. See [contexts](contexts.tsv).

## Can the reader use the preceding visible words alone?

The following comparison requires no machine. Look at
[f21r.11](https://voynich.rfox.eu/site/g/i/data/scans/f21r.jpg.html#f21r.11.3)
and [f42r.21](https://voynich.rfox.eu/site/g/i/data/scans/f42r.jpg.html#f42r.21.3).
Both are interior paragraph lines assigned to hand 1 and Currier A
in the catalogue. Both start with **shol chol**. The first three
words in ZL and IT are as follows.

| Line start | First word | Second word | Third word |
|---|---|---|---|
| f21r.11 | shol | chol | **sh**ol |
| f42r.21 | shol | chol | **ch**ol |

A faint arch is visible above the third bench on f21r. The two
prior words, the position from line start and the remainder ol
are identical. They cannot by themselves determine the third
bench in both examples. This was an observation after counting.
Only two such contexts with two full preceding words recur in
the [agreed line beginnings](prefixes.tsv). The other, daiin cthor
followed by a bench plus ol, has chol both times. These two examples
give no reliable estimate of a frequency.

The upper excerpt on f76v prompted a separate [question](repeat_plan.md).
Does a mark usually repeat when the rest of the word repeats with
one intervening word? F6 and F8 count whole-word repeats. I429
compares anchors. I545 and I546 require a gallows. This test keeps
every initial bench in place, holds the exact remainder fixed and
permutes only the marks within each page side and remainder.
Omit the I604 examples on f76v, f77r, f86v5, f9r, f46r, f76r
and f54v in addition to the four fitting folios. The two line
beginnings above were found in the remaining data.

Require identical words at the same positions and firm spaces
throughout each compared run in ZL and IT. The 5519 agreed
initial benches are the pool for placing marks. At a fixed distance
the pairs within a group form disjoint paths. Count assignments by
the number of marks and agreements along each path. Combine paths
and allow the remaining marks to occupy any unused positions in
that group. This retains overlaps. [Exact laws](repeat_laws.tsv) ·
[Enumeration checks](repeat_checks.txt)

| Distance in words | Same remainder | Same mark | Expected | Exact upper tail |
|---|---:|---:|---:|---:|
| 1 | 74 | 51 | 41.48 | 0.0057 |
| **2** | **78** | **49** | **44.73** | **0.161** |
| 3 | 42 | 27 | 23.61 | 0.164 |
| 4 | 33 | 20 | 18.95 | 0.414 |

Distance two was the primary question. The 29 mismatches rule out
obligatory copying. Restricting permutations to the same line gives
51.20 expected with only 14 pairs in groups whose totals can vary.
ZL alone has 64/100 vs 59.36 by page. IT has 72/125 vs 71.49.
[All counts](repeat.tsv) · [Pairs at distance two](repeat_sites.tsv)

The neighbouring-word result was a descriptive control. After
seeing it we also preserved the previous written final character or
type of break, following I330 and I384. The expected count rises to
46.39 with an upper tail of 0.082 in 4999 draws. Keeping the same
line and remainder gives 51.27 expected with only 12 pairs in
variable groups.

For different remainders at distance two the agreed sample has
561 matches among 914 pairs against 525.62 expected by page.
Holding the previous final character or break fixed gives 551.21
expected, simulated upper tail 0.111. ZL and IT separately still
show some excess in this latter comparison, with tails 0.0478
and 0.003. These comparisons depend on the conditioning and
transcription. They give no deterministic choice. See the
[controls](repeat_controls.tsv) for exact means and simulated tails.

## More coverage with an optional spelling

Keep the initial phase at zero. Try all four first rows on each
outside I601 excerpt of at least two words. A unique excerpt has
a single reading across starts. Excerpts overlap and include pairs.

| Rule | ZL of 127390 | Unique ZL | Complete ZL of 3587 | IT of 127311 | Unique IT | Complete IT of 3694 |
|---|---:|---:|---:|---:|---:|---:|
| Plain | 6300 | 5459 | 13 | 6003 | 5248 | 15 |
| Move | 5868 | 5162 | 12 | 5578 | 4921 | 14 |
| Stay | 5753 | 5069 | 12 | 5503 | 4878 | 14 |
| Local | 7519 | 6522 | 16 | 7227 | 6301 | 18 |
| Optional | 7922 | 6847 | 16 | 7617 | 6618 | 18 |

Optional gains 1622 ZL excerpts with zero losses. It adds 1441
unique readings and costs 53 earlier ones their uniqueness. Move
gains 755 and loses 1187. No two inputs collide from the same
start in the recorded sample. [Spans and controls](spans.tsv) ·
[Whole lines](lines.tsv) · [Earlier examples](examples.tsv)

The six words of [f76r.56](../2026-12-18_pointer_join/README.md)
can now be written with visible spaces and an initial mark on chedy.
The optional rule works from 13 of 68 settings, none at phase zero.
Of 720 orders 358 allow some setting. Of eight that preserve
the initials, six do. [Orders](f76r.tsv) · [Inputs](f76r_inputs.tsv)

**Result.** The move prediction fails. Optional marking preserves
recovery at a known start but leaves the hook unexplained. The
adjacent lines on f76v give a specific test for any proposed choice.

**Limits.** The visible benches and their contexts are manuscript
evidence. The settings depend on a particular trial table and word
division. The signs have no established input values. This exploratory
test selects readable excerpts and cannot establish historical use.
The header commit identifies the starting checkout.

**Files.** [Writing rule](marked.py), [verification](checks.txt),
[known inputs](plant.tsv), [matched examples](conflicts.tsv).
The checks include 11560 occupancy tests, 92100 short round trips,
494 comparisons to enumerated permutation tails and groups of five
words from Latin, shuffled and deliberately marked trials. The three scans
in [the comparison](meeting.html) use the repository JPEGs with
approximate guides added in the browser. Run from `data/`.

```sh
PYTHONPATH=../scripts python results/2026-12-19_pointer_marked/marked.py "sheedy qol sheedy" --rule optional --start 2 --phase 5
PYTHONPATH=../scripts python results/2026-12-19_pointer_marked/marked.py "qokeedy qol cheedy" --rule optional --start 3 --phase 8
PYTHONPATH=../scripts python results/2026-12-19_pointer_marked/verify_marks.py
PYTHONPATH=../scripts python results/2026-12-19_pointer_marked/mask.py
PYTHONPATH=../scripts python results/2026-12-19_pointer_marked/coverage_marks.py
PYTHONPATH=../scripts python results/2026-12-19_pointer_marked/meeting.py
PYTHONPATH=../scripts python results/2026-12-19_pointer_marked/folio.py
PYTHONPATH=../scripts python results/2026-12-19_pointer_marked/repeat.py
PYTHONPATH=../scripts python results/2026-12-19_pointer_marked/guide.py
```
