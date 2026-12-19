# Can an ordinary fixed inner code write the eight words?

I567 uses one inner contact per letter, with compulsory qo at 53
or its opposite. I568 makes that command optional by letter. Here
retain a fixed inner contact for each letter, using any quadrant
and any nonempty forward slice under the pointer. The sole outer
exception is a q command at 53. It may suppress an ordinary move
only when the input could turn the outer to 53. Let that command
copy q, qo, qok or qokar and leave any of the four homes. Every
ordinary stroke returns to the fixed home. No branching on word
number or external signs after the start. Ask for unique inversion
of the stream, including when spaces are hidden. Also check the
effect of retaining spaces for the short counterexamples.

The table of minimum cuts in short54 is known. At the 21 stroke
minimum A=qokeeody forces some inner mark starting kee. E=okedy
forces o, ke and dy. The two positions for ke and the longer mark
must be the two residues 12 and 16. The only possible dy is at 11.
This takes both possible residues of dar, so F=kodary must use
k, od, ar, y. The marks o, dy, od, y admit a collision even if
the reader is willing to wait. Interchange the two writings of
ody. Both orders take four moves, put the same word or pair of
words on paper, and finish in the same position. Even the strongest
possible q intervention leaves at least nine starting residues.
The same reasoning applies to a pair of different parses of one
text whose combined length is small.

Enumerate the cheapest inner-only vocabularies compatible with
the word forms, removing collisions with explicit short certificates.
If a vocabulary admits different parses of the same text of total
length at most 8, swap them. No more than 16 initial residues can
be forbidden by q. Starting after any arbitrary prior stroke needs
a tighter bound of at most 15 forbidden residues, since one prior
input could have been overridden. Verify actual shortest lengths
and maximum forbidden counts. One sign may be read as part of a
bench when testing strings, but the collision itself must be literal.
Retain longer unresolved collisions as unknowns. Separately test
prefix-free choices. Complete any promising lower-bound word set
to a whole inner alphabet. Check by VM2, replay all starts, and
verify the q arrival rule. Try the y sign as in short54. Any
actual Latin or Italian example needs a full folded source and
checked inverse, with matched controls and a transfer test.
