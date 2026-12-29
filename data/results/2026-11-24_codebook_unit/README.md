# 2026-11-24 codebook_unit

```toml
name = "codebook_unit"
date = 2026-11-24
what = "Unit (wall P3): a text where a manuscript word is a codebook item without a state for a word or syllable of the plaintext (codebook frame × core × ending from the distribution of words of his four pages), measured by the same measures as the manuscript"
question = "Does \"word = codebook item without a state\" produce a seam of the strength of the book and at the same time its other features (bits per word, word linkage, recovery of spaces)? remotefox/remotefox_teorie.md (What fits the data) says that the seam is carried even by a unit of a syllable or a code without a state"
measure = "seam word_order.seam_bits (I145), margin link_bound on lines without the edge words (I208, seam_without_state), word linkage (MI of neighbouring types without the edge words minus the null), H of type stream_bits (I119, I204), length, number of types, spaces found again (P(space | unit before, after) on alternating blocks of 10 lines: F1 and the share of words found whole)"
null = "words of a line shuffled within the line (seam_bits 20 draws, link_bound 20 draws), the same code for all texts"
control = "hand 2 with words shuffled within the line (seam −0.004, margin −0.004, linkage −0.007); Latin by letters (each substitution of 17 letters without a state)"
script = "workbench/b0/2026-11-24_meze/meze_codebook_unit.py"
commit = "see git log"
verdict = "no: no stateless encipherer gives the seam and the other features of the book at once; a seam of the strength of hands 2 and 3 is given only by a syllabic encipherer whose frame and ending carry the marginal letters of the syllable, and that one has word linkage 7× to 20× higher and 2 bits less per word"
result = "seam hands 0.143 / 0.262 / 0.254; word codebook 0.015 to 0.051, syllable 0.045, syllable with edges 0.316; linkage hands 0.044 / 0.125 / 0.074, word codebooks 0.137 to 0.144, syllable 0.962 and 0.965; H of type hands 9.81 / 9.22 / 10.14, word codebooks 9.97 to 9.98, syllable 7.48; words found from spaces hands 0.655 / 0.678 / 0.690, word codebooks 0.567 to 0.759, Latin by letters 0.235"
facts = ["I387"]
files = ["codebook_unit_run.txt"]
data_in_git = true
filled = "subagent of the wheel agent (worktree meze_1124), 24 Nov 2026"
```

**Question.** I204: a manuscript word carries 9 to 10 bits as a type, almost like a Latin word. `seam_without_state` showed that the seam of hands 2 and 3 is not produced by any cipher without a state by letters; the row "unit of 3 letters without a state 0.23" (`latin ends 3`) stands behind the sentence from his theory page that the seam is carried even by a unit of a syllable or a code without a state. Here it is a codebook, not `latin ends 3`.

**Codebooks** (a type of the plaintext has everywhere the same codeword, the codewords differ). The parts are from the words of his four pages (1,137 words): frame = first unit (23 kinds: `o` 229, `ch` 207, `d` 142, `sh` 128, `q` 127), core = units between (358 kinds), ending = last unit (21 kinds: `y` 459, `ar` 105, `l` 101, `aiin` 90).

- `word grammar`: Latin word → frame + core + ending drawn by shares, the most frequent words the most probable codes (Zipf). Sample: `mathematica dicitur doctrinalis uel` → `tchey ry foky oar`.
- `word grammar rnd`: the same codewords dealt at random.
- `word types`: Latin type of rank r → manuscript type of rank r (hands 1 to 3), beyond their number the grammar.
- `stem + ending`: stem → frame + core, Latin ending (`-ibus`, `-orum`, … `-m`) → manuscript ending by frequency rank.
- `syllable`: Latin syllable → codeword of the grammar; a manuscript word is a syllable.
- `word edges`, `syllable edges`: the frame is a function of the first letter of the word or syllable, the ending a function of the last (by the order of shares), the core drawn.

**Result** (10,000 words per text, lines of hand 2):

| text | seam | margin | linkage | H of type | length | types | spaces F1 | whole words |
|---|---|---|---|---|---|---|---|---|
| hand 1 | 0.143 | 0.135 | 0.044 | 9.81 | 3.53 | 2,742 | 0.848 | 0.655 |
| hand 2 | 0.262 | 0.248 | 0.125 | 9.22 | 3.88 | 2,191 | 0.870 | 0.678 |
| hand 3 | 0.254 | 0.255 | 0.074 | 10.14 | 3.94 | 2,893 | 0.869 | 0.690 |
| hand 2, words shuffled within the line | −0.004 | −0.004 | −0.007 | 9.19 | 3.88 | 2,191 | 0.894 | 0.751 |
| Latin by letters | 0.051 | 0.048 | 0.139 | 9.98 | 5.68 | 3,211 | 0.565 | 0.235 |
| code: word grammar | 0.015 | 0.017 | 0.139 | 9.98 | 3.26 | 3,211 | 0.892 | 0.759 |
| code: word grammar rnd | 0.028 | 0.024 | 0.143 | 9.98 | 4.66 | 3,211 | 0.826 | 0.616 |
| code: word types | 0.017 | 0.013 | 0.142 | 9.98 | 3.82 | 3,211 | 0.858 | 0.684 |
| code: stem + ending | 0.033 | 0.032 | 0.137 | 9.97 | 3.78 | 3,203 | 0.860 | 0.693 |
| code: syllable | 0.045 | 0.042 | 0.962 | 7.48 | 2.91 | 510 | 0.932 | 0.846 |
| code: word edges | 0.051 | 0.047 | 0.144 | 9.98 | 4.36 | 3,211 | 0.800 | 0.567 |
| code: syllable edges | 0.316 | 0.307 | 0.965 | 7.48 | 4.29 | 510 | 0.836 | 0.596 |

- A word codebook (any of the five) gives the bits per word (9.97 to 9.98 against 9.22 to 10.14), the length and the recovery of spaces like the hands. Latin by letters does not give the recovery of spaces (0.235 against 0.66 to 0.69). The seam, however, it gives only 0.015 to 0.051, a tenth to a third of hand 1 and a fifth of hands 2 and 3.
- The seam of the book is given only by `syllable edges` (0.316). At a price that the manuscript does not have: word linkage 0.965 (hands 0.04 to 0.13), 7.48 bits per word and 510 types (hands 2,191 to 2,893).
- So the sentence from his theory page holds only for the seam itself. For the seam together with the other features it does not hold.

**Limits.** One Latin text (the held-out text of the battery), one grammar (frame = first unit, ending = last, parts independent); the syllable codebook without syllables of longer words; the space measure is a simple model of neighbouring units, not `found_spaces` (archive); linkage on lines without the edge words (rule I208).

**New hypothesis from the anomaly.** The manuscript has a strong seam (0.25) and weak linkage of whole words (0.04 to 0.13). So the information across the space sits only in the edge units, not in which word stands next to which. Without a state it does not work: syllables with edges carry the seam, but they drag the word along as well. Hypothesis: the end of a word sets a state from which the beginning of the next one is written (his axiom of the seam), and the content of the word is independent of it. It will be decided by a word codebook whose frame is chosen according to the ending of the previous codeword (a state of one unit). That should give a seam ~0.25 at linkage ~0.1 and 10 bits per word.

**Files.** `codebook_unit_run.txt`.
