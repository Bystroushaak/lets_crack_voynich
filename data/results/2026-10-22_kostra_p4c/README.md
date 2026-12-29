# 2026-10-22 kostra_p4c

```toml
[family]
id = "kostra_p4c"
date = 2026-10-22
title = "kostra p4c · Rosetta f66r in the canon"
description = "the inscription of f66r (otcheodaiin | chty | ykeeschem / ykeischem) from the dictated Latin readings through every configuration of the skeleton, in the units of the canon, with the substitution table of rings 1 and 3 and at most 1 error of the scribe (wrong piece, left-out piece, slipped turn) (scripts/archive/kostra_inscription_subst.py)"
zdroj = "docs/distributed/rodiny/rodiny.toml"
listy = ["2026-10-22_kostra_p4c_candidates", "2026-10-22_kostra_p4c_candidates_nulls", "2026-10-22_kostra_p4c_candidates_shape", "2026-10-23_kostra_p4c_readback", "2026-10-23_kostra_p4c_readback_remotefox", "2026-10-23_kostra_p4c_readback_seeded", "2026-10-23_kostra_p4c_readback_seeded_remotefox", "2026-10-23_kostra_p4c_skip_readback", "2026-10-23_kostra_p4c_skip_readback_control", "2026-10-23_kostra_p4c_skip_readback_control_seeded", "2026-10-23_kostra_p4c_skip_readback_control_seeded_remotefox"]
files = ["kostra_p4c_jobs.txt"]
verdict = "weak"
result = "for the device `copy4proj_above` on cut 34 no, the whole is running. Done 2,082 of 4,005 parts (782 merged), 3,774,773 configurations. The inscription is composed by 2,778, all on `k2c34copy4proj_above*` (176 + 484 + 484) and `k4c34copy4proj_above*` (718 + 718 + 198); with zero errors of the scribe none and with one local error (a wrong or left-out piece) none either. Every hit therefore needs a slipped turn, a thrown-off state that the scribe must not make (errors only local). The device is a sliding window over ring 3: 317 to 340 different pieces against ~10 for the others; 30 fresh null tables compose the same or more with p 0.26 to 0.58 per combination, sum p 0.77. · weak, no / blind. Done 4,005 of 4,005 parts, 5,900,544 configurations. The inscription is composed by 9,252, all on the device `copy4proj_above` on cut 34 (`k2c34` 878 + 2,174 + 2,252, `k4c34` 3 × 1,316; 7,410 merged, 1,738 by words); with a local error of the scribe none, every hit needs a slipped turn that the scribe must not make. Not even the 104 hits without empty items (8 configurations × 13 variants of the seam) have a key with zero errors. Decrypting five pages with the keys of those eight configurations gives mush: read 0.646 against null tables 0.606 and random keys 0.609; the language model from +6.9 against nulls +3.1 is the trace of a fitted key. The readback check failed: planted Latin enciphered by the first configuration is not read with the key from the inscription (from −1.33) and not even the full key reads it better than a random one (from +0.61), so the family `copy4proj_above` c34 is blind for readback in principle."
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Rosetta f66r in the canon with one error of the scribe, in progress (I155); docs/archiv/EXPERIMENTY_do_2026-10-29.md: Rosetta f66r in the canon with one error of the scribe, complete (I164)"
facts = []
filled = "auto"
```

Family wrapper: runs of one family of tasks or a series of the same script, each in its own folder.

| date | run | verdict | FAKTA |
|---|---|---|---|
| 2026-10-22 | [kostra_p4c_candidates](2026-10-22_kostra_p4c_candidates/README.md) | no | I155 |
| 2026-10-22 | [kostra_p4c_candidates_nulls](2026-10-22_kostra_p4c_candidates_nulls/README.md) | — | — |
| 2026-10-22 | [kostra_p4c_candidates_shape](2026-10-22_kostra_p4c_candidates_shape/README.md) | — | — |
| 2026-10-23 | [kostra_p4c_readback](2026-10-23_kostra_p4c_readback/README.md) | weak | — |
| 2026-10-23 | [kostra_p4c_readback_remotefox](2026-10-23_kostra_p4c_readback_remotefox/README.md) | — | — |
| 2026-10-23 | [kostra_p4c_readback_seeded](2026-10-23_kostra_p4c_readback_seeded/README.md) | no | I164 |
| 2026-10-23 | [kostra_p4c_readback_seeded_remotefox](2026-10-23_kostra_p4c_readback_seeded_remotefox/README.md) | no | I164 |
| 2026-10-23 | [kostra_p4c_skip_readback](2026-10-23_kostra_p4c_skip_readback/README.md) | undecided / with a caveat | I172 |
| 2026-10-23 | [kostra_p4c_skip_readback_control](2026-10-23_kostra_p4c_skip_readback_control/README.md) | undecided | — |
| 2026-10-23 | [kostra_p4c_skip_readback_control_seeded](2026-10-23_kostra_p4c_skip_readback_control_seeded/README.md) | undecided | — |
| 2026-10-23 | [kostra_p4c_skip_readback_control_seeded_remotefox](2026-10-23_kostra_p4c_skip_readback_control_seeded_remotefox/README.md) | undecided | — |

Files: [kostra_p4c_jobs.txt](kostra_p4c_jobs.txt).
