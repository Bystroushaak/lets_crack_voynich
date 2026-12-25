# M32: Mechanics of the line-to-line transfer `-m -> w0` (H1/H2/H3) and decomposition of `E_t -> E_{t+1}`

```toml
datum = "2026-12-24"
jmeno = "lab_m32_linewrap_m_and_ee"
rodina = "astrolab_lab"
co = "A wheel machine in three modes (H1_NO_RESET, H2_SPLIT_WORD, H3_BOUNDARY_FLAG) testing what a line ending in -m does to the first word w0 of the next line, and a decomposition of the transfer E_t -> E_{t+1}."
otazka = "Is a line-final -m an unreset wrap, a word split across the line end, or a pure 1-bit block of q- on the next first word w0?"
mira = "Profile of the first prefix of w0 after -m against after non-m, and length, gallows, bench and ending of w0 and ME(w0), paired within (folio, next_pos); for E_t -> E_{t+1} the excess mutual information in mbit under conditioning."
nula = "300x shuffle paired within (folio, next_pos) for the line wrap and 100x within-group shuffle for the decomposition of E_t -> E_{t+1}."
kontrola = "RESULT.md states only the 100 % round-trip of the machine in every mode (14/14 clean paragraphs of f85r1 + f66r), no planted-text control."
skript = "data/results/2026-12-24_lab_m32_linewrap_m_and_ee/machine.py"
verdikt = "holds"
vysledek = "After -m the first word w0 starts with q- in 8.0 % against 17.2 % (-9.3 pp, 0/300 ZL; 8.1 % vs 17.8 %, -9.7 pp, 0/300 IT) while the body ME(w0) is unchanged; E_t -> E_{t+1} falls from +54.8 / +51.2 mbit to +19.6 / +19.3 mbit under (folio, P, M)."
fakta = []
skripty = ["data/results/2026-12-24_lab_m32_linewrap_m_and_ee/machine.py"]
soubory = ["data/results/2026-12-24_lab_m32_linewrap_m_and_ee/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/neon2/2026-12-24_m32_linewrap_m_and_ee, lab code M32), author neon2, 24 Dec 2026. A measurement, not reviewed; no fact code.

- **Anchors:** `f85r1_clean.txt` (`0/8` lines after `-m` do not start with `q-`), `f66r_clean.txt`, Currier B ZL (`1,964` within-paragraph line pairs, `20,696` word transitions) + IT (`1,943` / `20,344`).
- **Machine:** `M32LineWrapWheel` in 3 modes (`H1_NO_RESET`, `H2_SPLIT_WORD`, `H3_BOUNDARY_FLAG`) - 100 % round-trip (`14/14` clean paragraphs of `f85r1` + `f66r` in every mode).

## Verdict 1 - `-m -> w0` (ZL and IT alike, paired within `(folio, next_pos)`, 300× shuffle)
1. **REFUTED H1 (`NO_RESET_WRAP`):** the profile `P(w0 | -m)` is almost identical to the normal left margin `P(w0 | !m)` (`cos = 0.959`, `JS = 0.022 b`) and completely different from the in-line continuation after `-r/-n/-l/-m` (`cos = 0.485-0.498`, `JS = 0.305 b`).
2. **REFUTED H2 (`SPLIT_WORD_WRAP` - a word torn across the line end):** after fixing `(folio, next_pos, P(w0))`, `w0` after `-m` **does not differ in anything** from a normal `w0`: `len(w0)` (`p = 218-239/300`), `len(ME)` (`p = 90-127/300`), gallows (`p = 207-278/300`), bench (`p = 124-145/300`), endings `-y`/`-aiin` (`p = 123-300/300`). The body `ME(w0)` is a normal whole word.
3. **CONFIRMED H3 (`BOUNDARY_FLAG` - a pure 1-bit block of `q-` on `w0`):** the only corpus-wide sharp effect of `-m` on `w0` is the drop of **`q-` to a half** (`8.0 % vs 17.2 %`, **`−9.3 pp`, `0/300` ZL**; `8.1 % vs 17.8 %`, **`−9.7 pp`, `0/300` IT**), the freed mass spilling over the usual margin palette (`y/d/s/t/o`) without changing the body `ME(w0)`.

## Verdict 2 - Decomposition of `E_t -> E_{t+1}` from M30 (100× within-group shuffle)
- `E_t -> E_{t+1} | folio`: `+54.8` ZL / `+51.2` IT mbit (`0/100`).
- `E_t -> E_{t+1} | (folio, P_{t+1})`: `+28.5 / +28.1 mbit` (`0/100`) - half goes through the seam `E_t -> P_{t+1} -> E_{t+1}`.
- `E_t -> E_{t+1} | (folio, P_{t+1}, M_{t+1})`: **`+19.6 / +19.3 mbit` (`0/100`)**, and at `lag +2` it drops to **`+12.4 / +11.4 mbit` (`0-3/100`)** (the match `E_t == E_{t+1}` is `1.49×` above chance) - a short-range in-line inertia of the endings (the same type of local inertia as `B3/I394`).

## Forced condition going forward
`-m` at the end of a line is neither a torn word nor a simple switching off of the reset: it is a **pure 1-step blocker of `q-` on `w0`** (`0/300` ZL+IT), while the body `ME(w0)` stays untouched. Together with `M26` (`SH/CH/CXH`) and `M29` it is the same kind of mechanism: **a separate gate on the front `P` independent of the body `ME`**.

Review note (25 Dec 2026, wheel agent, own recount): q at the start of a line after a line ending in `-m` is 7.7 % against 16.5 % (-0.088), but with `-m` dealt inside the page it is already -0.055, and 41 of 2000 deals reach as low (IT 38): most of it is the page, as in I656, not '0 of 300'. That `-m` is not a split word agrees with I656. No fact.
