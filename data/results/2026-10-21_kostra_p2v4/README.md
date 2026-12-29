# 2026-10-21 kostra_p2v4

```toml
name = "kostra_p2v4"
date = 2026-10-21
datum_zdroj = "git: commit 642696ed, which added the oldest file"
family = ""
what = "Floor 2 of the skeleton as a sieve, measure v4 (RemoteFox 21 Oct 2026: floor 2 only picks the configurations floor 3 reads)."
question = "Floor 2 of the skeleton as a sieve, measure v4 (RemoteFox 21 Oct 2026: floor 2 only picks the configurations floor 3 reads). Under which configurations (device x step x seam, turn vword, group 2-4, form B or A) does the manuscript unwind into fewer bits on the true wheel of f57v than on every shuffled wheel?"
measure = "bits per word of the text unwound by kostra.Unwinder (every word split into the pieces the device writes at the setting its place in the line gives it, the seam undone), the pages at the settings align_pages chooses: the description of the text in bits over its words. A cut letter costs -log2 of its candidate items under the item distribution of the text (kostra.item_em), an uncut word the group's mean letters at log2(items) each, a page with a setting of its own log2(settings). Every wheel reads the same words, so what the text itself carries (the seam, the pages, the make of the words) is the same on the true and on the null wheels; nothing is shuffled. Printed besides: coverage, pages on…"
null = "NULLS shuffled wheels (kostra.shuffled_device, seeds 1..NULLS): every ring's texts shuffled among its arcs, the same text and procedure."
control = "per seam of the job: a plain text (kostra.plain_language) through the true device into the shape of the first CONTROL_PAGES pages of the form, at a random step k0 > 0 of the grid (the k0 of v3's control) and random page settings, with nulls after a piece at share PLANT_NULLS (kostra_unwind.NullChunks: chunks of manuscript words the device cannot cut) and the scribe's errors at PLANT_ERRORS each: a wrong piece (another item's) for a letter, a word left out (written, the wheel turned, then dropped), a slipped turn (one place more or less). Measured on every wheel at every step of the grid as the manuscript is: passed = the true wheel at k0 stands out (below every null wheel and the best step)…"
script = "scripts/archive/kostra_sieve.py"
scripts = ["scripts/archive/kostra_sieve.py"]
commit = "642696ed"
verdict = ""
result = "not written"
zdroj_vysledku = ""
facts = []
files = ["kostra_p2v4_jobs.txt"]
data_in_git = true
filled = "auto, výsledek nezapsán"
```

Floor 2 of the skeleton as a sieve, measure v4 (RemoteFox 21 Oct 2026: floor 2 only picks the configurations floor 3 reads).

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git. There is no result in FAKTA or in an experiment record that would name the files.

Files: [kostra_p2v4_jobs.txt](kostra_p2v4_jobs.txt).
