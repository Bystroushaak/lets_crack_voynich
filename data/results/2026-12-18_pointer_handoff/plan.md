# Can the next input select a pointer without a reset instruction?

Freeze the I586 lookahead writer and PR #16's word-aligned, continuous
q rule. No outside signs. At a space, either keep the next pointer or
move it a fixed number of positions clockwise. Let zero, one or two
specific first input slots instead set an absolute pointer at that space.
A writer can use these rules without knowing the future output.
First word starts anywhere. Require complete pieces at all spaces.

Enumerate every rule. Choose on odd ZL by number of three-word windows
with exactly one full path including the initial pointer. Prefer fewer
overrides then smaller clockwise steps then lexicographic slot and arm.
Use the same line sample as I586. Freeze the choice on even ZL and IT.
Compare to the best no-override rule and straight carry. Reproduce
PR #16 triple counts for straight carry. Use its exact neighbour
control keeping the first word and sampling labelled positions in
the same line without replacement matched for initial sign and
isolated readability. Compare observed counts, expected counts and
their difference. Report sites where the control can actually vary.

Also measure ambiguity when changes are simply hidden, including
the result of minimizing changes after observing all three words.
Report whole multiword lines and longest spans. Verify paths against
the writer. The test concerns this operation and this fitted table.
It does not assume a language or recover the original input letters.
