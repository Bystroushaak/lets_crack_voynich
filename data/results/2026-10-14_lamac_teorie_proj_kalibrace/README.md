# 2026-10-14 lamac_teorie_proj_kalibrace

```toml
name = "lamac_teorie_proj_kalibrace"
date = 2026-10-14
datum_zdroj = "git: commit 4105fc65, which added the oldest file"
family = ""
what = "The breaker for RemoteFox's theory as written on remotefox/remotefox_teorie.md, \"Latin alphabet on the row\" (13 Oct 2026), with its open questions as variants:"
question = "The breaker for RemoteFox's theory as written on remotefox/remotefox_teorie.md, \"Latin alphabet on the row\" (13 Oct 2026), with its open questions as variants:"
measure = "not written"
null = "not written"
control = "a held-out text enciphered forwards, one control line per manuscript line with the same state: letter -> place number (random bijection of the commonest letters) -> the place of the quarter being walked (--walk) -> the slot below at the planted turn -> the ring-3 item above it (the whole item or a half). A letter the wheel cannot place (nothing above its place at this turn, or a letter beyond the commonest seventeen) is written with a STEADY glyph of its own: a piece that stands over a gap of ring 4, or a glyph of the book that is no piece (q, ch, n, i ...). That is what the breaker assumes of the manuscript, where 55 % of the pieces are read by the steady key (27 % no piece, 28 % over a ga…"
script = "scripts/archive/lamac_teorie.py"
scripts = ["scripts/archive/lamac_teorie.py"]
commit = "4105fc65"
verdict = "with reservations"
result = "I120: Withdrawn 15 Oct 14:20 pending recomputation: the check of the breaker (a planted cipher) does not return the key: the quota for discarding signs was computed from all items of the key (fixed, commit 71548582) and the annealing does not find the planted key (3.13 bits) even after the fix, it ends at 3.7 to 4.3 bits at every price of discarding and with 300,000 moves; the numbers below say nothing until the check passes. Brute force over procedures on the wheel (a letter on ring 1/2/3/4, up to two moves below/above/opposite/by a quarter/mirrored/beside/twin, a copy of the whole item/half/sign/projection, also two paths merged) and the machine by the page of the theory do not read: in no reading does the wheel read better than no wheel (111,859 different tables (384,564 programs), annealed 3,909 (all 1,031 simple paths and pairs with a coverage of ≥ 40 % of the text; 114,873 pairs cover less), 6 pages, 20,000 moves, null = the program on the wheel with the text of the items shuffled: above the null median −0.02, highest +1.07; above the reading without a wheel 0 of 3,909 positive (the best −0.44). The machine of the theory on 6 pages: the check passed in only 2 of 9 variants (ring 3, turn per page latin 4 of 6; page + line ofr 248 of 248), there the manuscript with the wheel 4.69 and 4.14 against 3.33 and 3.27 without the wheel. Row → row with the page + line (checks 484 to 520 of 520): 4.23 to 4.35 against 3.04 to 3.21 without the wheel)"
zdroj_vysledku = "docs/fakta/fakta.toml I120"
facts = ["I120"]
files = ["lamac_teorie_proj_kalibrace_run.txt"]
data_in_git = true
filled = "auto"
```

The breaker for RemoteFox's theory as written on remotefox/remotefox_teorie.md, "Latin alphabet on the row" (13 Oct 2026), with its open questions as variants:

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [lamac_teorie_proj_kalibrace_run.txt](lamac_teorie_proj_kalibrace_run.txt).
