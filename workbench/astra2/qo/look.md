# Two letters ahead of the pen

Use the other Astra's I586 table from `2026-12-17_pointer_cost`,
model `one` at 17.5 degrees. [Czech demonstration](out/dare-dire.pdf).
The names in the examples are invented. The [four-pointer I585
experiment](pointer.md) used different contacts and an opening rule.

## A collision that any one-letter rule inherits

Align the next input slot in the opposite quarter with the reference.
Copy the indicated piece forward. Move to the next pink pointer in
the order 3, 2, 1, 4, 3. Spaces are supplied, preserved and stop
lookahead. They do not advance the pointer. The only adjustable
contact is pointer 3, slot 1. Its choices are q, qo and qok. Keep
the other 67 cells of [the table](look_two.py) fixed.

Even granting free choices at this contact, qokain has just one
path, `1 10 9 8` from pointer 3. It writes `qo · ka · i · n`.
Similarly qokaiin forces `1 12 9 8` and `qok · ai · i · n`.
Thus **any** rule at that contact using just the following slot
and writing both words must take qo before 10 and qok before 12.
It must then produce the following collision.

| Slots from 3 | Pieces | Ink | Next pointer |
|---|---|---|---:|
| 1 10 9 6 3 | qo · ka · i · k · ar | qokaikar | 2 |
| 1 12 16 11 12 | qok · ai · k · a · r | qokaikar | 2 |

Even the number of input letters and the final pointer agree.
This example is constructed. On actual words the I586 one-letter
rule also admits two parses from 3 at qokalar on f58v.23.7 and
qokeear on f112v.27.6. A restricted source vocabulary could forbid
one path. The collision concerns arbitrary input.

## A writer and a reader

[look_two.py](look_two.py) has three exceptions among 307 possible
contexts of zero, one or two following letters.

* At 3.1 normally write q.
* If the next two slots are 10, 9, write qo.
* If they are 12, 9, or the sole remaining slot is 16, write qok.

The reader at 3.1 takes qok for qokaii or qoky ending the word,
then qo for qokai, otherwise q. A putative `qo · ka · i` followed
by another i would require pointer 4 to begin i. It cannot.
Pointer 1 lacks a lone y and pointer 2 lacks a lone k. At the
other contacts each pointer has a prefix-free menu. Re-encoding
checks the entire parsed word.

[look_check.py](look_check.py) compares all 68 cells with I586,
enumerates the 5,220 following contexts through the next three
letters including early word ends and verifies that longer tails
cannot change the decision. It also checks 12,000 planted words,
long runs, an independent path enumeration and the original I586
counts. Choosing the names in the example gives `dare dire` in
both directions with the two q words and returns to pointer 3.

## How much this can buy

The P-line sample omits rows containing ? and f57v, f66r, f108v
and fRos. These individual-word counts allow any starting pointer
per word. [All counts](out/look_counts.tsv).

| ZL even folios, 16,145 words | Admitted | Multiple readings with start unknown | Ambiguous with a given start | Whole multiword lines carrying the pointer |
|---|---:|---:|---:|---:|
| I586 one-letter rule | 8,326 | 1,599 | 185 | 1 of 1,900 |
| Three exceptions | 8,269 | 1,505 | 0 | 1 of 1,900 |
| Free choices | 8,381 | 1,633 | 194 | 1 of 1,900 |

The new reader admits 8,244 of 16,576 IT even-folio words.
qokeear can still begin on 2 or 3. Of 235 ZL even-folio cases where
a word follows qokain or qokaiin on the line, only 30 allow the
pointer to continue through that word.

[look_bound.py](look_bound.py) lets the writer choose any of the three
lengths for each of the 307 contexts. It requires unique reading
for arbitrary input from a known pointer. Each of the
[160 incompatible choices](out/look_conflicts.tsv) has two different
inputs with identical ink, constructed using ordinary contacts after
the two selected letters. A weighted search on ZL odd folios reaches
8,432 of 16,189. A separate [nine-group upper bound](out/look_groups.tsv)
loses 3 + 5 + 39 + 1 + 3 + 1 + 17 + 2 + 13 = 84 tokens from
the free-cut ceiling of 8,516. The groups have at most seven choices
to check together. The same optimum is obtained without requiring
the demonstration words. The optimum resolves three residual prefix
comparisons using the next pointer. Requiring separation by the fourth
stroke gives 8,429. The small hand rule gives 8,417. See
[the tables](out/look_best.tsv) and [coverage](out/look_max.tsv).
Even a perfect choice of exceptions for this family cannot cover
most of the remainder.

## What must enter the wheel?

[look_source.py](look_source.py) uses one common injective naming of
input slots. The eight patterns forced by the table are as follows.

| Ink | qokain | qokaiin | daiin | aiin | qoky | dy | qokedy | qokeedy |
|---|---|---|---|---|---|---|---|---|
| Input | ABCD | AECD | BECD | ECD | AF | BF | AFABF | AGHABF |

There are 75 choices in 23 of the 61 [folded books](out/look_books.tsv)
for the first four, including dare, dire, aire and ire in the Acerba.
Seventeen books admit the first six. None admits all of the first
seven or eight. Pooling 2,030,167 tokens and 9,757,203 letters across
all books admits 17 keys for the eight. [Adding raiin](out/look_extensions.tsv)
requires EECD and kills all 17. On f82r a [smaller subset](out/look_min.tsv)
already suffices. These are vocabulary checks with no required order.

On f75v.14 and .46 the pair is qokedy qokedy. On .60 it is qokedy
qoky. The left word forces a move from pointer 2 to 1. Both next
inputs begin with slots 1 and 16 but need different starting pointers.
Even given the entire preceding word, two slots ahead at the space
cannot choose correctly. Among [117 adjacent pairs](out/look_pairs.tsv)
of the eight forms, a choice indexed by the previous word and zero,
one, two or three next slots fits at most 91, 95, 111 or 117.
[The last result](out/look_gaps.tsv) permits a fitted table and
word ends. It does not supply a starting rule for new words.

## The pair on f39v.4

[look_pair.py](look_pair.py) checks ykedy qokedy. Even allowing all
68 lengths to vary at this geometry, the only paths both start on
2 and read `16 16 1 10 16` and `1 16 1 10 16`. The shapes FFABF
and AFABF must share the last four letters. There are [seven folded
forms](out/look_y_need.tsv) for the first, none with its required
partner. For example uultu would require lultu. Even giving each
pointer its own alphabet yields no adjacent whole words in the books.
Removing the boundaries gives [103 windows](out/look_stream.tsv)
with separate pointer alphabets and zero with a common one.

With the original lengths at the other contacts, a continuous yq
requires the ending ody before q. [2,429 of 2,618 agreement
boundaries](out/look_yq.tsv) already fail the local test. Allowing
all lengths at this geometry still prevents edyq, present at 1,159
such boundaries. [The larger angle search](look_angles.py) changes
the result. Among 434 possible geometries with the pair, a common
alphabet admits adjacent source words in 377 versus 376 with shuffled
letters. On the tighter nine settings in the joined-e test the counts
are seven versus seven. [Full comparison](out/look_angle_totals.tsv).

## A different convention for a doubled letter

[aqua.py](aqua.py) starts each word on pointer 1. Before initial k
or t use a silent sign from pointer 2, qo after y or at the start,
y otherwise. It consumes no source letter. At 4.1 copy e for c and
ee for cc, advancing the pointer just once. Before slot 4 write
eey for the single c so the reader can recognize eeye. There is
no ye piece at the next pointer. These are extra conventions.

After the l of chodal the chosen names turn `acua acua accua`
into `ykedy qokedy qokeedy`. Of [three occurrences](out/aqua_cases.tsv)
of the required source repetition, two are aqua aqua and one iaci
iaci. Their neighbours fail. The next word dal would need one
letter. The books have et, est and en. The prefix rule gives
[2,416 of 4,148](out/aqua_heads.tsv) visible eligible starts against
2,823 for always qo. The variant covers 3,031 ZL even-folio words
and zero complete multiword lines.

Seventeen books permit both k lengths, none the two t lengths as
well. Pooling all books still does not give [all six k, t and ch
forms](out/aqua_books.tsv). Six sides supply all six under the
stricter occurrence check. Expanding to 52 settings with a shared
e contact, the common naming test for the six forms gives
[8 books against 23 shuffled, or 15 against 48 with a marker](out/aqua_angles.tsv).
See the [physical hold](hold.md) and [geometric limit](reach.md).
