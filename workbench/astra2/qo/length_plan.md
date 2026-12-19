# Test the residue that brought q under the pointer

This is a follow-up to the fixed-piece counterexample and I567. It
keeps the I567 six codes with individual e and 17 odd homes. No change
to inner contacts or the override. If a normal shared turn reaches
outer 53, or reaches 19 and completes the half turn to 53, choose a
prefix of qokar instead of the ordinary unit. Bring the inner disc
back to home. Compare:

* Always qo.
* qok on a direct arrival, qo on the half turn, and the reverse.
* qok only for the letter normally writing k.
* A fixed subset of the 17 input positions writes qok. The rest
  write qo. No dependence on unseen input or the following gap.

At q the current position forces one residue. Compute the copy
length before interpreting any k. Each ordinary segment before the
next q must itself have a unique reading in the given I567 code.
Verify the round trip, VM2 motion and recovery of planted short
and long arrivals. Check a literal reader against the fast score.
Use f66r.54 and f108v.40 as illustrations only. Optional extensions
such as also copying t are separate.

## A central decision with context

Use the original clean, joined I567 runs. Keep three consecutive
qo including overlapping triples. Score from the first qo through
the first two signs of the third. The first arrow has unknown
incoming position. If the rule ever emits qok and k follows, the
first k can already have been written. The middle arrow must take
the prescribed length. The third qo closes this test before its
possible k. This makes 713 training and 187 held triples in ZL.
A held folio has number divisible by five. No resetting between
the two intervals. Evaluate longer chains without restarting, and
triples whose first qo is necessarily short because no k follows.
Report matched slots from I571 and IT separately. Agreement is a
robustness check on dependent text. The folio split is reused and
the corpus has been examined before.

Compare the true short-only score with a deliberately generous
control allowing either opening but always short internally.
Likewise give a ceiling with both cuts free at each decision.
For an actual mixed rule the two opening lengths each occur for
at least one arbitrary incoming position. Constant masks are also
evaluated with their proper opening. Do not select by agreement
or held performance.

## Selection and controls

For each family choose by most training triples. Prefer the
lexicographically earliest unit vector, then increasing home.
Within an arbitrary mask tied at one setting, prefer fewer long
letters, then the smaller integer mask on the 17 positions.
Reselect on 999 permuted decks generated with the I567 seed (567),
each reassigning the 17 ordinary outputs to the 17 primary spokes
by the same permutation across candidate keys. This breaks the
association with physical text, leaving one primary per residue,
the half-turn test and the same choice of settings. No claim
that the reassigned outputs are actually printed there. Report
paired gains over the two short controls. Probe additional
mechanisms only as exploratory diagnostics.

For one fixed home and code a valid first interval determines
the letter arriving at its closing q. If the opening k can be
handled either way, the two letters differ by the displacement
of k modulo 17. If exactly one second body works, require at
least one candidate arrival with that chosen length. The
resulting unary and adjacent-pair rewards lie on one cycle of
length 17 or on single vertices. Optimize by binary dynamic
programming. Check against exhaustive masks on representative
cases and on planted data. Portable single-process local checks.
These are acceptance counts for a known family, no recovery of
a historical key or reading of the text.
