# Test all 17 initial inputs without giving frequent words extra votes

Keep the I595 sample outside the four fitting folios. Consider noninitial
words with one path from a free starting pointer in the actual right
context. A spelling gets one vote. Exclude spellings with inconsistent
readings across eligible contexts. Verify paths with the independent
I595 reader. Report which inputs occur and where competing pointers
are required. The left neighbour need not be readable.

Train on odd ZL types. For each even ZL type, remove that spelling
from training before predicting its required pointer from its inferred
input sequence. Repeat with IT as a separate transcription. Compare
plurality on the first input with the first two or three, including
an explicit stop when inspected. Back off to the shorter prefix if
unseen. A tie gets expected credit for uniform choice among leaders.
Give per-input scores, predictions from at least two unanimous
training types and a second pass excluding training words with the
same first two visible signs as the test word.

Test the shared slot numbers with 999 independent circular shifts of
the four pointer rows, anchoring the first. Keep each word, path,
pointer sequence, gaps and all within-row distances. Remap inputs at
each step and retrain. Evaluate both absolute accuracy and the gain
over using only the first input. A common shift of all rows must leave
scores unchanged. This control preserves readability by construction.
It tests the alignment conditional on the fitted table.

The input sequences are inferred with knowledge of the written words.
The exercise tests consistency among different spellings. It cannot
establish an encryption process, a gap detector or a plaintext.
