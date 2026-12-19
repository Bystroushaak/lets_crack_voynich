# What changes when the next q is missing?

This is the earlier study behind the [eight-mark example](eight.md).
Both use the same fixed ordinary output per input and the same return
modulo 17. A choice of the length of q is free at each visit. A prefix
of ordinary movements totalling zero would force q too early.
The later study includes additional clean beginnings and uses fewer
distinct marks for the contradiction.

## Restrict both ends

[The extraction](zero_words.py) takes the joined words of each clean
run from q up to, but excluding, the next q. The two q signs protect
the ends because q can only start a stroke. Omit an interval with no
complete interpretation in the proposed ordinary alphabet. A q cut
can cross a word boundary. The first screen uses the fourteen units
`a aiin ch d e k l m o r s sh t y`. There are
[frequent witnesses](out/zero_common.tsv) to each separate unit.
The [smaller certificates](out/zero_certificate.tsv) also illustrate
how the answer depends on allowing unknown material outside the line.
Seven words suffice within f108v.35–53 with closed line boundaries.
With open ends this local argument gives thirteen units.

[Every placement on f57v](out/zero_summary.tsv) tests 35,717 assignments
and all seventeen ordinary homes. Repeated passages count once toward
the number of different forms. The miss count includes repeated sites.

| Sample | Sites | Forms | Settings passing | Minimum misses |
|---|---:|---:|---:|---:|
| Late paragraph on f108v | 24 | 12 | 308,085 | 0 |
| f108v | 40 | 20 | 80,480 | 0 |
| Folios 103–116 | 497 | 292 | 0 | 4 |
| Agreement, fourteen units | 1,259 | 663 | 0 | 21 |

The same table includes the restricted qo rule, shuffled
inscriptions and a separate sixteen-unit test. None of these counts
excludes a key that changes between page sides.

## Remove the physical constraints

Allow the fourteen shifts to take any distinct values modulo 17.
Set o to one as in the later test. Only use the known beginning
of a path when a mark has yet to be assigned a value. Even with
that advantage, [all possibilities](out/zero_free.tsv) for the first
nine units `o k e y d t ch l sh` collapse to `1 14 7 0 4 12 10 13 6`.
The next unit, a, has no possible shift.

An [independent addition check](out/zero_nine.tsv) still gets the
same nine on 635 joined forms after removing f108v, f79r, f58v and
f51r. Three of these sides alone can finish the argument. Each
[trace](out/zero_last.tsv) includes both q choices.

| Beginning | Excluded values of a |
|---|---|
| f108v.16 `qotal sholkeedy chedy` | 2, 3, 5, 8 |
| f79r.16 `qoly kshedy otal sheey` | 2, 9, 11, 15 |
| f58v.27 `qoekaly odaiin` | 16 |

Together they cover all eight unused values. The remaining 635 forms
already rule out a by themselves. This choice of three particularly
clear examples was made after exploring the data.

## How much work do the word forms do?

[Shuffling individual units](out/zero_deals.tsv) while keeping the
initial q menu gave no nine-unit solution in 199 draws. That operation
also destroys the characteristic word shapes. On 1,250 intervals
with both q signs aligned to words and unambiguous spaces, there
are [more informative controls](out/zero_order.tsv).

* Move the entire continuation to another first word of the same
  interval length in words. In 183/199 draws some nine-unit key
  survives. The selected key fails at least once in all 199.
* Permute only whole words after the first within each passage.
  In 69/199 draws some nine-unit key survives. The selected key
  fails at least once in 198.

The nine shifts were chosen on the original text. Freezing them
after selection favours that text. Survival of *some* key is common
under a control which preserves intact continuations.

## Include clean line endings

There is no physical reason to wait for a second q before checking a
premature return. [The larger panel](out/zero_extended.tsv) keeps
3,494 agreement beginnings, including forms other than qo. It has
37 failures for the previously unique nine. This is what led to
the [eight-mark test](eight.md), which has frequent witnesses, two
especially short contradictions, and no need for the rarer q starts.
