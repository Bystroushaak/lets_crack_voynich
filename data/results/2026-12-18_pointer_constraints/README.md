# Which pointer choices can the words force? (I595)

```toml
datum = "2026-12-18"
jmeno = "pointer_constraints"
rodina = "astra"
co = "Recover forced initial contacts from adjacent words before applying a rule at the gap."
otazka = "Can identical histories require different choices for input 10? Can other words recover the two I594 triggers?"
mira = "Forced paths, conflicting histories, minimum misses and distinct supporting word types."
nula = "Best possible assignment per left trace, with optional continuous motion and increasing access to future inputs."
kontrola = "Second transcription, first gaps, independent reader, third-word context and removal of target families."
skript = "data/results/2026-12-18_pointer_constraints/constraints.py"
verdikt = "open"
vysledek = "Five agreed first-gap conflicts disappear with five continuous moves. After removing both target families, 13 ZL words across five types require P3 for 10 12 9. None forces the dy decision."
fakta = ["I595"]
commit = "43eb2fd2"
skripty = ["data/results/2026-12-18_pointer_constraints/constraints.py", "data/results/2026-12-18_pointer_constraints/contact_gaps.py", "data/results/2026-12-18_pointer_constraints/families.py", "data/results/2026-12-18_pointer_constraints/verify_contacts.py"]
soubory = ["chdy.tsv", "conflicts.tsv", "counts.tsv", "families.tsv", "first.tsv", "gaps.tsv", "gaps_plan.md", "plan.md", "predict.tsv", "reproduce.sh", "sites.tsv", "skips.tsv", "witnesses.tsv"]
data_v_gitu = true
vyplneno = "18 Dec 2026"
```

[Previous machine](../2026-12-18_pointer_bench_entry/README.md) ·
[Initial plan](plan.md) · [Gap follow-up](gaps_plan.md)

## Two lines that start the same way

| Line | First word | First pointer and inputs | Next word | Required pointer and inputs |
|---|---|---|---|---|
| [f81v.5](https://voynich.rfox.eu/site/g/i/data/scans/f81v.jpg.html#f81v.5.1) | okaiin | P3, 5 12 9 8 | daiin | P3, 10 12 9 8 |
| [f106r.28](https://voynich.rfox.eu/site/g/i/data/scans/f106r.jpg.html#f106r.28.1) | okaiin | P3, 5 12 9 8 | ol | P1, 10 14 |

I see a gap after `okaiin` in both scans. Both transcriptions agree.
Each word has one path even with all four initial pointers available.
The first word ends on P4 with the second disc advanced by three.
Suppose both lines start with the same auxiliary state and both gaps
invoke the same deterministic rule. Even the entire first path plus
the incoming 10 cannot determine which pointer to use. The next
input distinguishes these examples. An alternative is to keep
stepping across the first gap on f81v.5. The ordinary step from
P4 reaches P3. A visible space need not interrupt the mechanism.

## Recovering a rule from other words

Remove adjacent pairs containing `daiin` or `dy`. Among pairs with
a unique path per word, six occurrences in each source start the
second word with inputs 10 12 9. Four are `daiir` and two are
`daiindy`. All require P3. Odd and even folios each retain evidence.
See [prefix counts](predict.tsv), where 0 marks an observed end.

A stricter exclusion removes pairs where either word **begins**
with `daiin` or `dy`. To inspect the contact itself, now allow
any preceding word, including one the table cannot write, and
enumerate every path for the second word with its right context.
[All matches](families.tsv) give these results.

* For 10 12 9, all 13 ZL and 12 IT occurrences have just one path,
  on P3. The five forms are `daiil`, `daiildy`, `daiiody`, `daiir`
  and `daiiral`. They share the same visible beginning. Removing
  that entire beginning would also remove the support.
* For exactly 10 16, the only surviving match is `ral` on P4,
  11 times in each source. It also has P2 with inputs 3 7. No
  surviving word forces the decision for `dy`.

These are constraints on a rule **if** it uses the specified input
prefix alone. The table and the prefix were already selected with
knowledge of the targets. No plaintext or historical use follows.

## How many conflicts remain?

Use the outside I592 sample, excluding folios 40, 58, 80 and 108.
Keep adjacent pairs whose words each admit paths and whose second
word has some path starting with 10. [All sites](sites.tsv) use
one-based positions for the left word. A trace gives first pointer
and inputs separated by a slash. A vertical bar separates alternatives.
`free` gives the required pointer if all paths start with the same
contact on 10. Zero means no such requirement. `conditional` first
applies the I592 rules for other slots and allows P1 or P3 for 10.
Zero there also covers impossible pairs. [Counts](counts.tsv)
include 1,478 candidate ZL pairs, of which 1,125 force a contact.
Of these, 33 require P2 and six require P4. Restricting to P1 and P3
already rules those out.

[Conflicts](conflicts.tsv) use the stricter subset with one path per
word. Group by the entire left trace and the first input of the right
word. Choose the most frequent required pointer in each group.
This gives the smallest possible number of misses for any deterministic
lookup on those keys. Allowing one more input includes a stop if
the word ends. A width of 99 includes the whole word and stop.

| ZL subset | Pairs | Misses on 10 | With one more input | On 10 with optional continuation | Continuations needed |
|---|---:|---:|---:|---:|---:|
| Unique paths | 904 | 233 | 13 | 37 | 273 |
| Same location and words in IT | 619 | 156 | 5 | 23 | 170 |
| First gap and agreed | 58 | 5 | 0 | 0 | 5 |

[Gap test](gaps.tsv) permits a continuous reading only with the
same initial pointer and concatenated inputs. The joined and changed
columns also record joined readings that could change the inputs.
Minimize misses first and continuations second. The writer is given
the choice of gaps for free. These are fitted lower bounds. The
first-gap subset has only 42 distinct left traces. On internal
pairs, earlier history could distinguish identical local traces.
ZL and IT describe the same book.

[Five first-gap conflicts](witnesses.tsv) involve `ykeey`, `otchol`,
`daiin`, `qokedy` and `okaiin`. [Five possible continuations](skips.tsv)
remove all five. With both optional continuation and a second input
only one miss remains among the 619 agreed pairs. After `chdy`,
10 16 begins `dy` and `dytchdy` on P3 but `raly` on P4.
[The four sites](chdy.tsv) include f103v.46. Omitting that one
`raly` removes the conflict. Both sources read `raly`. The table
cannot write `saly`, which does not resolve a possible r/s ambiguity.

## Reproduce

With the project environment active, run from the repository root.

```sh
export PYTHONPATH="$PWD/scripts" && cd data/results/2026-12-18_pointer_constraints && sh reproduce.sh "$(mktemp -d)"
```

The independent sign reader checks all 2,893 candidate pairs against
the word-level reader. Supplying the next word's initial changes no
right-hand path set on these pairs. The follow-up family exclusion
uses the actual next initial throughout.
