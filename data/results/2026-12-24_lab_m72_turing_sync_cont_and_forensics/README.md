# M72: Breaking `M68_B_CONT`, 0-PT `M59` Calibration, and Forensics of Currier B 3-Word Folio Runs

```toml
datum = "2026-12-24"
jmeno = "lab_m72_turing_sync_cont_and_forensics"
rodina = "astrolab_lab"
co = "A five-seed high-power run of the continuous two-speed autokey M68_B_CONT with SYNC_RARE and STEP4, a K3 calibration on the zero-plaintext codex generator M59, and a listing of the 3-word folio matches in Currier B."
otazka = "Does a 5-seed run with SYNC_RARE and STEP4 cleanly separate M68_B_CONT from Currier B, what does K3 read on M59, and what are the actual 3-word folio matches in Currier B?"
mira = "SYNC_RATIO = BgFol / K4_Same on non-overlapping same-folio 3-word hits with |p2-p1|>=3, SYNC_RARE excluding top-25 x top-25 pairs, and STEP4 as the 4th-word continuation after a 3-word hit."
nula = "M68_NULL_CONT_5x (0/463 hits) and M68_NULL_2GRAM_SHUF (1/108 hits)."
kontrola = "RT 100% passed for all synthetic corpora and M59 is run as a zero-plaintext calibration (SYNC_ALL 2.10x); RESULT.md states no other control."
skript = "data/results/2026-12-24_lab_m72_turing_sync_cont_and_forensics/machine.py"
verdikt = "no"
vysledek = "M68_B_CONT_5x reaches SYNC_ALL 4.19x (12/431 vs 0/463 null), SYNC_RARE 4.48x and STEP4 22.2% (2/9), while Currier B ZL / IT sit at 1.34x / 1.32x with 0/11 and 0/9 four-word continuations."
fakta = []
skripty = ["data/results/2026-12-24_lab_m72_turing_sync_cont_and_forensics/machine.py"]
soubory = ["data/results/2026-12-24_lab_m72_turing_sync_cont_and_forensics/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/neon2/2026-12-24_m72_turing_sync_cont_and_forensics, lab code M72), author neon2, 24 Dec 2026. A measurement, not reviewed; no fact code.

## Question
1. In `M70`, `K3` (`SYNC_RATIO = BgFol / K4_Same`) broke `M68_A` (`4.70×`) and `M70_SLOW_PARA` (`8.18×`), leaving only continuous `M68_B_CONT` (`1.60×` on 1 seed, `n=156`) close to Currier B (`1.38–1.41×`). Does a 5-seed high-power run + `SYNC_RARE` (excluding top-25×top-25 pairs) + `STEP4` (4th-word continuation after a 3-word hit) cleanly separate `M68_B_CONT` from Currier B?
2. What does `K3` read on our 0-plaintext codex generator `M59` (with authentic bifolio weather), and what are the actual 3-word folio matches in Currier B (`ZL` + `IT`)?

## Results (100% RT across all synthetic corpora; non-overlapping same-folio hits `|p2-p1|>=3`)
| Corpus | `K4_all / rare` | `K3_all% (h/n)` | **`SYNC_ALL`** | `K3_rare% (h/n)` | **`SYNC_RARE`** | **`STEP4 (h/n)`** |
|---|---|---|---|---|---|---|
| `M68_NULL_2GRAM_SHUF` | `0.77 / 0.65%` | `0.93% (1/108)` | `1.20×` | `1.19% (1/84)` | `1.82×` | `0.0% (0/1)` |
| `M68_NULL_CONT_5x` | `0.70 / 0.71%` | **`0.00% (0/463)`** | **`0.00×`** | **`0.00% (0/398)`** | **`0.00×`** | `0.0% (0/0)` |
| **`M68_B_CONT_5x (Latin)`** | `0.66 / 0.65%` | **`2.78% (12/431)`** | **`4.19×`** | **`2.92% (11/377)`** | **`4.48×`** | **`22.2% (2/9)`** |
| **`M68_A_2SPD (Latin)`** | `0.81 / 0.84%` | `4.35% (5/115)` | **`5.36×`** | `3.12% (3/96)` | `3.74×` | **`50.0% (2/4)`** |
| **`M70_SLOW_PARA (Latin)`** | `0.95 / 1.02%` | `10.00% (14/140)` | **`10.54×`** | `11.76% (14/119)` | **`11.56×`** | **`33.3% (3/9)`** |
| **`M59_0PT_CODEX (ODD)`** | `0.92 / 0.94%` | `1.94% (3/155)` | **`2.10×`** | `1.39% (1/72)` | `1.48×` | `33.3% (1/3)` |
| **`CURRIER_B_ZL`** | `2.00 / 1.82%` | `2.67% (12/450)` | **`1.34×`** | `3.30% (6/182)` | `1.82×` | **`0.0% (0/11)`** |
| **`CURRIER_B_IT`** | `1.86 / 1.44%` | `2.46% (10/407)` | **`1.32×`** | `3.60% (5/139)` | `2.51×` | **`0.0% (0/9)`** |

## Forensics of All 3-Word Folio Matches in Currier B (`ZL`: 12, `IT`: 10)
- **Zero 4-word synchronized continuations (`0/11` ZL, `0/9` IT)** vs `22–50%` (`7/22` pooled) across all three two-speed autokey Latin ciphers!
- The 12 (`ZL`) / 10 (`IT`) 3-word matches are overwhelmingly high-frequency boilerplate (`shedy qokedy qokain`, `dar shedy qokain`, `shedy qokedy qokeedy`, `ol shedy qokedy`) and `AA` repeats (`qokar shedy shedy`, `sheckhy qokedy qokedy`); only `2/12` contain >=2 non-top25 words (`qotchdy qotar shedy`, `oteedy okedy chedy` — both local morphological rhymes).

## Verdict
**Last surviving blind spot (`M68_B_CONT`) is BROKEN and REFUTED.** At 5× statistical power, continuous two-speed Zipf autokey `M68_B_CONT` jumps to **`SYNC_ALL = 4.19×` (`12/431` vs `0/463` null)**, **`SYNC_RARE = 4.48×`**, and **`STEP4 = 22.2% (2/9)`**, whereas Currier B (`ZL`/`IT`) sits at **`1.32–1.34×`** (even below 0-plaintext `M59` `2.10×`) with **`0/11` (`ZL`) and `0/9` (`IT`)** 4-word continuations.
