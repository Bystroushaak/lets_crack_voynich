# How much of the f40r.5 reading depends on spaces?

Freeze the I588 table, its q lookahead and its two handoff exceptions.
Keep all signs including the first sign. Use the complete IT / canonical
REVA reading and the shared ten-word prefix of ZL and IT. Treat ch and
sh as single signs. No outside signs or changes inside a piece.

1. Count all paths, different sets of spaces and different strings
   of input slots when word breaks are hidden. Give the reader the
   true word count and initial pointer separately and together. Try
   the number of input slots as further information.
2. Keep the written spaces but allow an unknown extra one, remove
   any one, or move one by a sign. Find forced positions and test
   the effect of knowing only selected spaces. Verify the small
   cases with the standalone writer and reader.
3. Repeat on the held triples with one path given the true spaces.
   Count how often the writing determines its two breaks. Account
   for the dependence of overlapping windows and the selection
   of the long example. Do not equate possible paths with equally
   probable plaintext.
