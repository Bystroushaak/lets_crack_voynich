# How to write I585 without a list of pointer changes

[Five Czech sheets](out/ctyri-sipky.pdf) · [Standalone example](word_start.py) · [first contacts](out/start_ends.tsv)
· [complete written line](out/start_trace.tsv) · [test plan](pointer_plan.md)

## Turn to the input first

Use the four pink pointers and the frozen 107.9° table of I585,
snapshot `1fe5f792`, section 11 of `remotefox/astra/working_machines.md`.
Number the pointers clockwise from the upper left. For pointers
1, 2, 3 and 4 aim the input copy in quarters 4, 1, 2 and 3
respectively at the fixed reference mark. Copy the corresponding
piece from the I585 table and proceed to the next pointer in
clockwise order inside the word.

Here is an extra convention for **writing**. Agree on the letter in
each of the seventeen places. Keep the same spaces in source and
output. Read the next input letter before choosing the first pointer.

1. For the first word of the line begin on pointer 4.
2. For every other word begin on 3, except at the two ends of the
   alphabet. At slot 1 use pointer 2. At slot 17 use pointer 4.
3. After the first stroke, continue from the pointer actually used.
   There is no need to remember how the previous word ended.

For a **reader**, use the first row of the following table for
the beginning of a line, and the second for the other word starts.
Each entry directly gives a slot. No start in one row is the beginning
of another entry on that row. The same holds for each of the four
ordinary pointer rows. Once the first mark has been consumed use
the same ordinary sequence as the writer.

| Where | Slots 1 to 17 from left to right |
|---|---|
| First word | `e ok rok v od kar da n pa rop a ch pch ot kal dk sh` |
| Other words | `q da e oke rok y rod kar al i pa rop ar pch ot kal sh` |

For instance daiin starts the line. Slot 7 on pointer 4 writes da,
then 11 on pointer 1 writes iin. At the next space the first slot is
17, so pointer 4 writes sh. Pointers 1 and 2 give ee and al. At
the next space slot 1 takes pointer 2 and writes q. Slots 4, 1 and
8 then give oke, e and dy. The next word can start in exactly the
same way. At otedy, slot 15 uses the ordinary opening pointer 3.

```sh
python3 word_start.py --edges --trace
python3 word_start.py --edges --write "gm udt adah adah adah asas adas adas sah asmm"
python3 word_start.py --each --alphabet tbcadefighlmnrosu --write "tati tati tati toto tato tato"
```

The example labels are arbitrary. With the second alphabet the
middle six words look like Czech. This demonstrates how easily
a choice of four labels can produce a suggestive fragment.

## How specific are the ends of the alphabet?

R2 has o at slot 1 and sign 172 at slot 17 in all four copies.
Those two places look suggestive. The same line also works with
pointer 2 as the normal start after a space, switching only at
15 and 17. Here the first mark of otedy is still ot in both cases.
It is the following pointer that changes. To use one rule even on
the first word, start on 2 and use 4 at 7 and 17, 3 at 10 and 15.
The extra exception at 10 removes a conflict between two ways of
writing da. These three options are `--edges`, the default and
`--each` in the small reader.

[Counting every prefix-free opening table](out/start_cost.tsv)
gives 58,341,350 out of the possible assignments of four pointers
to seventeen slots. For words 2–10 there are 1,703,248 tables.
At least two changes to a constant row are needed. Relative to 2
and to 3 there is exactly one such two-change solution each.
With a common treatment of the first word as well, 140,622
assignments remain and at least four changes are needed.
[The enumeration](start_check.py) removes every slot choice that
would give a prefix collision. A subtree count and the maximum
of the individual contact scores can be computed without visiting
every complete assignment.

## What happens off f108v?

Exclude f57v, f66r and f108v. Use the I571 clean prose sample and
require a confirmed space at each edge inside a line. A complete
line here must meet those requirements at every position. I585
uses a different line filter, permits a piece across spaces and
can switch to a new pointer on evidence from a whole word. Its
denominators are different.

| Rule for noninitial words | Readable occurrences out of 19,205 in agreement |
|---|---:|
| Always 3 | 1,156 |
| Also take q from 2 at slot 1 | 1,933 |
| Also take sh from 4 at slot 17 | 2,082 |
| Always 2 | 2,416 |
| Begin on 2 with 15 and 17 exchanged for 3 and 4 | 2,608 |

Of [195 other two-change tables](out/start_ends_score.tsv) relative
to 3, three tie or improve the count. Keeping the q option leaves
only 17 alternatives. The same three tie or improve. For the
[second base](out/start_scores.tsv) 38 of 256 alternatives do so.
Even choosing the best possible prefix-free opening table on
these very data gives only 3,849 noninitial occurrences. The
rest of the pointer table constrains what can follow the opening.

On [1,120 complete agreement lines](out/start_lines.tsv) neither of
the two minimal instructions reads a single line. The four-change
version reads one one-word line. Neither ZL nor IT separately has
a second complete multiword line under these rules. The longest
readable parts have six words. The [planted checks](start_edges.py)
cover every input and ordered pair at both kinds of word start and
100 strings of 100 random words on each card. There is a large
difference between being able to operate the card and identifying
a historical practice.

## All the paths through the six q words

The I585 search found 1,104 settings surviving a relaxed check with
unlimited pointer changes inside the line. Recompute the [lower
bound](out/pointer_relaxed.tsv) for those settings. Keep the three
with a bound at most three and both that pass the word screen,
four distinct cases. Extract their [available contact lengths](out/pointer_domains.tsv).
Fix each length on the first visit and enumerate all successively
consistent choices. No requirement to complete unseen entries
in a particular way is needed.

[The complete enumeration](out/pointer_counts.tsv) leaves exactly
one path when actual spaces are required for changes, even allowing
up to nine changes. With three changes anywhere between contacts
there are eleven paths, of which six use the published table.
All have the same **24 consecutive contacts** for words 3–8.

| Written | Input slots, on pointers 2, 3, 4 and 1 |
|---|---|
| qokeedy, three times | 1 4 1 8 |
| qotey | 1 15 1 15 |
| qokeey, twice | 1 4 1 15 |

The [eleven paths](out/pointer_paths.tsv) vary in the flanks.
They require the same central contacts even with permission to cross
word spaces. The [book and movement checks](pointer_source.md) thus
apply to all eleven.
