# M41: 1-step visibly keyed wheel (`w_t = Enc(p_t, s_{t-1})`, Alberti / first-order autokey)

```toml
datum = "2026-12-24"
jmeno = "lab_m41_visible_1step_autokey"
rodina = "astrolab_lab"
co = "Three reversible machines with a 1-step visibly keyed wheel w_t = Enc(p_t, s_{t-1}) over medieval Latin (AK1_CHAR2_8K, AK2_SYL_6K, AK3_WORD_6K), tested against Currier B ZL and IT."
otazka = "Does the previous word w_{t-1} (its E, last character, P or bench) switch the translation table or the wheel rotation for w_t in Currier B?"
mira = "3-gram decryption synergy SYN_M = I(s_{t-1}; M_{t+1} | f, M_t, E_t), SYN_E, SYN_ME and the enrichment of pairs with the same key SameKeyPair, strictly within folio."
nula = "Within-folio shuffle of s_{t-1}, 40 times (null SHUF_AK2 / SHUF_B_ZL)."
kontrola = "All 3 plants beat the null at 0/40 on SYN_M, SYN_ME and SameKeyPair (SYN_E of AK2_SYL_6K 1/40), the shuffled nulls stay near zero; control passed."
skript = "data/results/2026-12-24_lab_m41_visible_1step_autokey/machine.py"
verdikt = "no"
vysledek = "Plants SYN_ME +22 to +47 mbit and SameKeyPair +14.3 to +47.8 pp (0/40); Currier B ZL / IT SYN_ME between -6.1 and +2.9 mbit for the 5 key candidates (p = 7-40/40), the 1-step visibly keyed wheel failed."
fakta = []
skripty = ["data/results/2026-12-24_lab_m41_visible_1step_autokey/machine.py"]
soubory = ["data/results/2026-12-24_lab_m41_visible_1step_autokey/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-24_m41_visible_1step_autokey, lab code M41), author neon_astrolab, 24 Dec 2026. A measurement, not reviewed; no fact code.

- **Motivation from M38 + M40:** Stateless/homophonic encoders of natural language fell at all granularities (`M30/M31/M33/M38`), while `M40` showed a sharply forward 1-step pull `E_t → M_{t+1}` through the prefix. The only 1-step route (with zero cumulative state beyond `lag 1`) to hide the `F5` of a language without losing reversibility is a visibly keyed wheel `w_t = Enc(p_t, s_{t-1})`.
- **3 reversible machines (`assert read(write(line)) == line`, 100 % PASS on 2 555–2 666 lines of medieval Latin):**
  - `AK1_CHAR2_8K` (2 `folded17` characters per word, 8-key Alberti `mod 17` driven by `E_{t-1}`),
  - `AK2_SYL_6K` (Latin syllables, 6-key permutation of `M` and `E`),
  - `AK3_WORD_6K` (whole Latin words `stem|ending`, 6-key permutation).
- **Detector (strictly within-folio, 40x shuffle):** 3-gram decryption synergy `SYN_M = I(s_{t-1}; M_{t+1} | f, M_t, E_t)`, `SYN_E`, `SYN_ME` and the enrichment of pairs with the same key `SameKeyPair` (within-folio shuffle of `s_{t-1}`).

## Calibration and verdict (ZL and IT alike — the 1-step visibly keyed wheel FELL)
| Dataset | Key `s_{t-1}` | `SYN_M` (mbit) | `SYN_E` | `SYN_ME` | `SameKeyPair` |
|---|---|---|---|---|---|
| `AK1_CHAR2_8K` (PLANT) | `E` | **+51.5** (`0/40`) | **+21.8** (`0/40`) | **+47.3** (`0/40`) | **+32.25 pp** (`0/40`) |
| `AK2_SYL_6K` (PLANT) | `E` | **+20.4** (`0/40`) | **+5.6** (`1/40`) | **+22.0** (`0/40`) | **+14.33 pp** (`0/40`) |
| `AK3_WORD_6K` (PLANT) | `E` | **+11.5** (`0/40`) | **+20.5** (`0/40`) | **+28.2** (`0/40`) | **+47.82 pp** (`0/40`) |
| `SHUF_AK2` / `SHUF_B_ZL` (NULL) | `E` | `-5.3 / +4.1` | `-1.1 / -0.2` | `-5.8 / +1.2` | `-1.66 / +0.93 pp` |
| **Currier B ZL / IT** | `E` | `+1.0 / -0.5` (`15–22/40`) | `+2.9 / +0.6` (`10–18/40`) | `+0.8 / +0.5` (`16–20/40`) | `+2.29 / +2.69 pp` |
| **Currier B ZL / IT** | `LAST` | `+3.5 / -0.7` (`7–23/40`) | `-1.2 / -1.7` (`24–30/40`) | `-1.5 / -3.6` (`25–35/40`) | `+3.49 / +3.83 pp` |
| **Currier B ZL / IT** | `BENCH` | `-2.0 / -4.1` (`27–34/40`) | `+4.4 / -3.3` (`5–33/40`) | `+0.2 / -3.1` (`20–35/40`) | `+2.32 / +2.80 pp` |
| **Currier B ZL / IT** | `P` | `+0.1 / -7.9` (`20–40/40`) | `+0.9 / -1.4` (`17–26/40`) | `-2.6 / -6.1` (`31–40/40`) | `+0.72 / +0.71 pp` |
| **Currier B ZL / IT** | `E+BENCH` | `-4.7 / -5.2` (`36–37/40`) | `+4.6 / -2.5` (`4–28/40`) | `+2.9 / -1.3` (`7–27/40`) | `+1.67 / +2.03 pp` |
| **Currier B ZL / IT** | `M` | `+7.9 / +5.5` (`0–2/40`, `ABA` effect) | `-1.5 / +5.0` | `-0.6 / +5.6` | `-0.16 / -0.28 pp` |

1. **All 3 plants crush the null (`0/40`)** on `SYN_M`, `SYN_ME` (`+22..+47 mbit`) and `SameKeyPair` (`+14.3..+47.8 pp`), and yet even 1-step switching of 6–8 keys does not bring the Latin `dF5_typ` down to zero (`+3.3..+11.3 pp` vs `+0.76..0.98` in B).
2. **In Currier B the 3-gram decryption synergy is a clean zero** for all 5 key candidates (`E`, `LAST`, `BENCH`, `P`, `E+BENCH`: `SYN_ME = -6.1 to +2.9 mbit`, `p = 7–40/40`; the small `SameKeyPair +2.3..3.8 pp` comes only from the seam `w_{t-1} → w_t`, because `SYN_M/E/ME = 0`). The only weak `+5.5..+7.9 mbit` on `M` corresponds to `ABA` (`lag +2` match of the same `M` within a paragraph from `M36/M37`).

## Forced condition going forward
The previous word `w_{t-1}` (its `E`, last character, `P` or bench) **does not switch** the translation table or the wheel rotation for `w_t`. If Currier B encodes natural language, only **two** radically different classes remain: **(1) a hidden 2D/column/transposition reading route** (the neighbours of the cleartext do not stand next to each other in the line), or **(2) a non-sentence/lexical/constructed code** (e.g. a word list, enumerations, table combinations, or a cipher with a key tied to the *page/paragraph itself* — not to `w_{t-1}` or `col` — but a per-page key preserves `dF5_typ` inside the page!).
