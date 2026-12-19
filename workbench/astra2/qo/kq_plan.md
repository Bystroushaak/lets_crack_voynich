# What must the fitted input write after k?

I566 counted one- and two-letter returns to the q residue, pooled across
phases. Here two adjacent residues, 18 and 53 modulo 17, are compulsory
k and q contacts as in the fitted Kempis example. Reduce the shared turn
modulo 17. The k contact ends at residue 1. Adding the displacement of e,
7 minus the home 6, takes it to 2, the q contact. This is equivalent to
saying every arrival at q by e has a preceding k in an uninterrupted
run, except the very first letter. Ordinary corrections and the choice
of copies cannot change these events. The letter e is pinned by the
Latin, while the letter of zero displacement is free.

Check this both with direct VM2 replay and with running sums. Allow
all 720 completions of the eleven pinned displacements and all 17
starting phases on the complete folded Kempis. Compare observed counts
of q immediately preceded by k, ke or ked in each uninterrupted
transcription run, also bounding possible counts with all k extensions
from 18. Do not decide the q length. Credit even apparent occurrences
originating in larger pieces. Count both within runs and with all
ambiguous left margins credited as hits. Inspect complete lines
separately. Also check nearby repeated q when the zero input occurs,
and whether the k to q result is an artefact of the book, the phase
or the letter itself. Compare to shuffling with the same counts, to
all other books with the printed example, and to swapping other
letters into the +1 slot. Include a short synthetic check that recovers
the intended edge count. Report freely changing the start by block
as a sensitivity check, without claiming the unknown plaintext length.

This is a falsification attempt on the candidate as a continuous writer.
A word label, rewrites that remove q, a different Latin source, or
frequent deliberate restarts could change the result. Comparing rates
across selected clean spans of unequal length is descriptive. A pooled
mean alone would give no bound for an individual phase.
