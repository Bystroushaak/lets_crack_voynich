# f66r.50: do the words follow the order of the items on ring 3?

22 December 2026. No. This was a test of a pattern, not a model: no writer and reader were built, because the pattern did not hold.

## Anchor

The line, read from the scan, starts like the beginning of ring 3:

| f66r.50 | ring 3, items 0 to 2 |
|---|---|
| `pdaiin` | `daiin` |
| `oteedy` | `otey` |
| `opchedy` | `ofchey` |

If the hand went from item to item, the ending `-edy`, which no ring has, would be an item in `-ey` with `d` written before the `y`.
f85r1.3 has the same two words side by side: `otedy opcheey`.

## Test

`counts_item_order.py` aligns the words of a line with the items of the ring in their order; the start and skipped items are free.

- On f66r.50, 8 of 2000 dealt rings and 27 of 2000 orders of the words do as well. The line was picked from 67, so this alone is no evidence.
- Prediction for the pages of language B not looked at before: a word like `otey` stands before one like `ofchey` more often than after it. Found: 1 before, 4 after; 2.0 and 1.9 expected with the words shuffled.
- Over 2347 lines of those pages the alignment is 0.350 on ring 3, 0.349 on dealt rings and 0.350 with the words shuffled.

Continuous pieces of the rings are no longer in the text of f85r1 and f66r than on dealt rings either (quick count, not kept as a script: 55 pieces of four signs against 52.0, 12 of five against 11.3).

**Condition:** the hand does not go from item to item along ring 3, one word per item. The next word has to be chosen in another way.

## Left over

Where the `d` of `-edy` comes from is still open. This test says only that the order of the items does not give it.
