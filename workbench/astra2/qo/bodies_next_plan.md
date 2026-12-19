# What must the next contact say?

In the deliberately permissive test in three_bodies_plan.md, 13 of
43 books gave at least one full placement. All first hits used a
two-letter body but two books also permit lengths of at least three.
Two different bodies were insufficient. The first Kempis hit has
ten, at and one in one placement. These are exploratory checks.

Keep the broad bounds of that test and add the following restrictions
separately, without retaining displacements from f78r.

1. With k at 18, kee is unavailable. Try just the length restriction on
   the two k routes. Also report the minimum of three letters and repeat
   that check allowing just one letter for an entire positive gap.
2. With no fixed k, require the input after each body to determine
   whether the next word begins with q. A non-q after a body cannot
   use the same letter as an observed q after it. Distinct beginnings
   ch and o following the same body cannot use the same letter. If
   the same ordinary first word follows, it needs the same first input.
   The 17th body ends before chedy on row 52, include the next letter.
3. At each body which is followed by q, its one q action decides its
   successor cut (q, qo or qok). If the next whole word is qokeedy,
   that cut must correspond to the next body. When it starts with qot,
   the cut cannot be qok. For each assignment of up to three literal
   readings, require a consistent immediate inverse from the common
   state for the next word too. Only inspect the words immediately
   following an X. Let the input to all remaining positions be free.
   A strict prefix-free ordinary inverse may choose different cuts
   which differ in the middle, such as kee and ked. Need not give
   any one fixed reading to the first character k except on X itself.

Separately, compute a conservative lower length for the intervening
words. Try every combination of grid slices allowing any unmatched
single character as a separate move. Try one per word for words
having no complete grid reading. Also try raw length divided by
the longest grid slice, rounded up per word. Keep the original raw
upper limits. Give the writer the entire larger interval at each gap
across the two transcriptions. Evaluate relaxed placements in all books,
and repeat the initial test on independently shuffled books. Inspect
positive cases and test new filters on small planted examples. The
model does not require the writer to keep phase between rows.

If any paths remain, another possible check is the actual modular
displacement law on X and its following q alone, with any of 17!
unknown displacements and arbitrary starts between words. Do not
require that law where an impossibility already holds without it.
