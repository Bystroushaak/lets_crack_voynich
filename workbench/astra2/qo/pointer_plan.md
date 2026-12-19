# Can an input letter select the first pointer?

I585, snapshot 1fe5f792, demonstrates ten words using three
externally selected pointer changes. It also shows how to read
the first pointer of each of these words by checking the whole word.
No writing rule selecting those changes is supplied. I584 checks a
triple of four inputs in the latin and italianmed collections. I339
uses differences between letters two places apart. I566–I569 concern
a different return mechanism. No q priority is assumed here.

## A human start rule

Inspection of the complete I585 witness showed four different
initial slots. They have no conflicting required pointer. Try a
fixed initial pointer 4 at each new line. For every other word use
pointer 2 except at slot 15 use pointer 3, at 17 use pointer 4.
The first switch produces ot at both pointers and changes how to
continue. The other changes dk to sh. Give the normal table no
edits. Demand a prefix-free first stroke for all seventeen letters.
After this first stroke advance from the pointer actually used.
The reader needs the word spaces. The goal is to remove hidden
instructions when writing an agreed input with visible spaces.

Also seek a single first-contact table to use on *every* word,
including isolated labels and the beginning of a line. Try fewest
changed slots relative to each constant pointer. Check all possible
slot assignments in the frozen table by backtracking on prefix
collisions. No optimisation on manuscript words outside f108v.40.
Verify the line in both transcriptions, encode and read back,
plus every letter, pair and long random text with spaces. Verify
rejection of a bad prefix with a planted ambiguous assignment.

Compare the fitted rule, the constant pointer and all other
prefix-free tables with exactly two departures from the same
base on other clean lines. Mark any exclusion, the line start and
all other positions separately. Use the same input alphabet for
every word. The alternate assignments need not reproduce the
original line. Condition a second comparison on the required
first slots for the training words. Include both counts and
unweighted word types, because qokeedy is common.

## Does a book supply the required slots?

The two sets of 43 books have different Italian members. A pilot
using the I563 reference set found seven occurrences of a four-letter
block repeated three times. None has the ABAC pattern of I585.
Use all the latin, italian and italianmed texts through one
tokenizer. Verify the seven against original words and a second
scanner. Check the triple, the six q words and the whole line with
a common letter assignment and with independent alphabets on the
four pointers. Even in the latter case the first input after the
triple must repeat the first letter. Try all complete paths with
three changes and the actual spaces or arbitrary changes of
pointer at three sign boundaries. At the same geometry freely
complete any contact length consistent throughout a path. Keep
any distinction between this fixed geometry and other settings.

Check a simple alternative in which the current source letter is
read by displacement from the previous source letter, or from the
letter two places earlier, modulo 17. A repeated displacement
sequence with period four implies that corresponding source
letters four apart have a constant difference for each residue
class of the lag. Since 17 is prime, repetitions put a strong
constraint on possible relabellings. Test the necessary condition
even with a free permutation of input letter names. Compare a
constructed positive of each type, direct arithmetic on planted
runs and a letter shuffle per book. The books and chosen line
are examples. A failure only concerns the specified source and
the specified movement. No probability of the hypothesis follows.
