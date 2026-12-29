# 2026-10-21 solver_kolo_check_frame_tries

```toml
name = "solver_kolo_check_frame_tries"
date = 2026-10-21
datum_zdroj = "mtime of the oldest file (not versioned)"
family = "solver"
what = "A soft constraint solver over the wheel of f57v (RemoteFox, 21 Oct 2026: describe what is in the text as constraints, run it over the wheel and let the setting fall out)."
question = "Is there a position on the wheel under every word of a line, moving k places a word, starting again on every line, such that the frames of the words show what stands on the wheel there? Which k, which start, which turn of the inner wheel?"
measure = "bits per word (all heads); gain = bits of the free model - bits of the model with k. The statistic of a text is the best gain over its family (stage 1: over k; stage 2: over k x r; page turn: over k): the same maximum is taken on every null, so the scan over k x start x turn is paid for as in s3 (a candidate is an outlier against the distribution of its own family)."
null = "the same code on (a) words dealt again inside every piece; (b) holds the seam: words dealt among the places of the page whose word before has the same last unit (or none) and whose own word has the same last unit, so that the sequence of last units and the table last -> next first stay exactly; (c) holds the place in the piece and the page: words dealt among the places of the page with the same place in the piece; (d) the wheel with its items shuffled: the 17 places of the row permuted (one permutation for the four quarters, so the four copies stay copies), the items of rings 1, 3, 4 dealt among their arcs; 19 of them. A finding = the real wheel above all 19 shuffled wheels AND the manuscri…"
control = "the plant in the shape of the manuscript (check): lines of the manuscript (hand, form, words, letters as they are) whose first units (or front and back units: --plant frames) are rewritten by the machine \"position on the wheel + step k a word, start again on every line\" for a share F of the words, with the slips of a scribe (step k - 1 or k + 1, SLIP each; a word left out, OMIT: the next stands two steps on; a wrong unit, COPY). The start: the same position (the line of the start) for START_SHARE of the lines, anywhere else. The planted unit: the sign of the row or the front of the inner ring's item on the ray after the planted turn, whichever the wheel has there, written by a unit the cano…"
script = "scripts/archive/solver_kolo.py"
scripts = ["scripts/archive/solver_kolo.py"]
commit = "not written"
verdict = ""
result = "not written"
zdroj_vysledku = ""
facts = []
files = ["solver_kolo_check_frame_tries.txt"]
data_in_git = true
filled = "auto, výsledek nezapsán"
```

A soft constraint solver over the wheel of f57v (RemoteFox, 21 Oct 2026: describe what is in the text as constraints, run it over the wheel and let the setting fall out).

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git. There is no result in FAKTA or in an experiment record that would name the files.

Files: [solver_kolo_check_frame_tries.txt](solver_kolo_check_frame_tries.txt).
