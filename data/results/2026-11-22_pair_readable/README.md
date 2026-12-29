# 2026-11-22 pair_readable

```toml
name = "pair_readable"
date = 2026-11-22
what = "All members of the `pair` and `pairgap` bases (aiming at the plaintext letter) on the drawn wheel and on the dealt wheels: how many of them return Latin; item sign widths on each wheel; the new null `matched` (an item only to a place of an item with the same number of signs) and the `pair` and `pairgap` envelope against it"
question = "Does the drawn wheel return Latin for more `pair` members than a dealt one, when all members of the same bases are counted on each wheel (before, only those chosen by the drawn wheel)? And does the `pair` envelope keep its margin over the dealt wheel when the null does not stretch the signs?"
measure = "(A) Share of members with `back` ≥ 0.95 (code round_trip_prefix), median and top decile of `back`, how many letters a member loses, share of collisions in the book (two letters the same piece at the same T). Item sign width in row signs (sign arc / mean sign arc of ring 2). Envelope as `envelope_turns rank`."
null = "Wheel dealt freely (`dealt`, 10 draws), rings 3 and 4 together (`pooled`, 3), and `matched` (`box.wheel.dealt_items`, `matched`: an item only to a place of an item with the same number of signs, the signs keep their drawn width; 6 draws for `pair`, 5 for `pairgap`, 10 for the envelope)."
control = "`back` is the code round_trip_prefix (its tests); the same path on all wheels. There is no new planted text here (checks of `pair` and `pairgap` in `2026-11-21_round_trip_prefix_two/` and `2026-11-22_round_trip_prefix_short/`)."
script = "scripts/analysis/kolo/pair_readable.py"
commit = "see git log"
verdict = "the null `dealt` stretched the signs and made half of it an artefact; against `matched` uniqueness no (Latin is returned by 0.111 of members on the drawn wheel, 0.076 to 0.126 on `matched`, the drawn one under 4 draws of 6), the envelope `pair` only half (above all draws at 50 of 96 bases, +0.042; against `dealt` it was 92, +0.079), `pairgap` fails (5 of 96, +0.002)"
result = "pair (40 bases, 4,260 members): returns Latin on the drawn wheel for 473 (0.111), on dealt 0 to 0.012 (10 of 10 below), on pooled at most 0.002, on matched 0.076 to 0.126 (mean 0.096; below the drawn wheel in 4 draws of 6). pairgap (5 bases, 1,050 members): drawn 0.166, matched 0.133 to 0.177 (below the drawn wheel in 2 draws of 5). Widths: dealt puts the one-sign `l`, `s`, `y` of ring 4 over 6 to 7 row signs; matched keeps the drawn ones (ring 4 median 1.18 against 1.16)."
facts = ["I364"]
files = ["pair_run.txt", "pairgap_run.txt", "widths_run.txt", "rank_matched_run.txt", "rank_pairgap_matched_run.txt"]
data_in_git = true
filled = "by hand (write-up, 23 Nov 2026)"
```

**Question.** Two anomalies from `2026-11-22_envelope_turns_dealt/`, assigned by the wheel agent on 22 Nov 2026 07:25: on the drawn wheel ~11 % of members return Latin, on a dealt one ~2 % of draws, but measured only on members chosen by the drawn wheel; and what the dealt wheel does to the signs.

**Verdict: the `dealt` null was faulty; against the fair null `matched` unambiguity fails and the `pair` envelope holds only by half.**

- **The null's trap** (`widths_run.txt`): `dealt_items` without `matched` puts an item on the arc of a foreign place and stretches its signs. Sign width of ring 4 in row signs: drawn median 1.16 (wide above 1.5 in 0.217 of signs, narrow below 0.67 in 0.083), `dealt` 0.96 (p90 2.69; narrow 0.428), `matched` 1.18 (wide 0.208, narrow 0.092). On `dealt.22110` the one-sign `l` of ring 4 takes 7.0 row signs, `s` 6.7, `y` 6.3; neighbouring letters then get the same piece and the reader cannot tell them apart.
- **(A) Unambiguity, `pair`** (`pair_run.txt`, 40 bases: `pair` 38, `next` 2; 4,260 members, the same on every wheel):

| wheel | returns Latin | share | median `back` | letters below 0.9 `back` per member |
|---|---|---|---|---|
| drawn | 473 | 0.111 | 0.889 | 6.78 |
| `dealt`, 10 draws | 0 to 50 | 0 to 0.012 | 0.792 | 12.07 |
| `pooled`, 3 draws | 0 to 8 | at most 0.002 | 0.815 | 11.06 |
| `matched`, 6 draws | 323 to 537 | 0.076 to 0.126 (mean 0.096) | 0.875 | 7.47 |

  Against `matched`, 4 draws of 6 lie below the drawn wheel, two above it, ratio 1.16: the drawn wheel does not read more unambiguously than a wheel with equally long items elsewhere.
- **`pairgap`** (`pairgap_run.txt`, 5 bases, 1,050 members): drawn 0.166, `dealt` mean 0.017, `matched` 0.133 to 0.177 (mean 0.159; below the drawn wheel in 2 draws of 5).
- **Envelope against `matched`** (`rank_matched_run.txt`, `rank_pairgap_matched_run.txt`, 10 draws): `pair` above all draws for 50 of 96 bases, mean margin +0.042 (against `dealt` 92 of 96, +0.079); `next` 0 of 10; `pairgap` 5 of 96, +0.002. The earlier "92 of 96" and the `pair` margin 0.541 against 0.468 (`2026-11-21_envelope_turns/`) are half an artefact of the null.
- **Methodological rule:** every comparison with a dealt wheel is made against `matched`, not against a free deal.

**Limits.**
- `matched` keeps only the number of signs of an item at a place; it does not test a wheel with items of different lengths.
- There are 5 to 10 `matched` draws; "below in 4 of 6" is coarse.
- The share of words resolved by members against `matched` was not computed (only against `dealt` in `2026-11-22_envelope_turns_dealt/`).
- Aiming only at the plaintext letter (`aim:plain.*`).

**Commands** (from `data/`):

```
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/pair_readable.py trips --source results/2026-11-22_envelope_turns_dealt/path --store results/2026-11-22_pair_readable/pair --minutes 28 > results/2026-11-22_pair_readable/pair_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/pair_readable.py widths --store results/2026-11-22_pair_readable/widths > results/2026-11-22_pair_readable/widths_run.txt
```
