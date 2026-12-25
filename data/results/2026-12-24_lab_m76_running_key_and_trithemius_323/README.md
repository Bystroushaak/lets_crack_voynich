# M76: Non-Autokey 15th-Century Polyalphabetic Stress-Test (Running-Key, Trithemius `P=323`, Line-17 vs OTP Ceiling)

```toml
datum = "2026-12-24"
jmeno = "lab_m76_running_key_and_trithemius_323"
rodina = "astrolab_lab"
co = "Four non-autokey polyalphabetic models in Currier B vocabulary (running-key Latin, progressive Trithemius P=323, line-reset Trithemius, random-key OTP null) compared with Currier B on K3 and local structure."
otazka = "What happens to running-key and Trithemius P=323 / Line-17 ciphers, with no autokey feedback, under K3 and the local structural statistics of Currier B?"
mira = "K3 SYNC and STEP4, K4 Same/Diff ratio, TTR1k and Hapax%, F5 (0->1 / 3->4), SH/CH->q- and L2 rare (>10)."
nula = "M76_OTP_NULL, a true random key per word, as the information-theoretic ceiling."
kontrola = "RT 100% passed on all four wheels (23,084 decoded words each) and the OTP null serves as the ceiling; RESULT.md states no further control."
skript = "data/results/2026-12-24_lab_m76_running_key_and_trithemius_323/machine.py"
verdikt = "no"
vysledek = "Trithemius P=323 and Line-17 give K3 SYNC 23.84x and 13.21x against Currier B 1.34x / 1.32x, and running-key and OTP evade K3 (0.00x) only with K4 Same/Diff 0.80 to 0.93x vs 1.64 to 2.02x, F5(3->4) 1.5 to 1.7% vs 9.3 to 9.4% and Hapax 0.6% vs about 68%."
fakta = []
skripty = ["data/results/2026-12-24_lab_m76_running_key_and_trithemius_323/machine.py"]
soubory = ["data/results/2026-12-24_lab_m76_running_key_and_trithemius_323/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/neon2/2026-12-24_m76_running_key_and_trithemius_323, lab code M76), author neon2, 24 Dec 2026. A measurement, not reviewed; no fact code.

## Question
Having broken all two-speed **autokey** ciphers (`M70/M72/M73`), cross-space/differential ciphers (`M71`), and whole-word codebooks (`task-10`), what happens to the last two theoretically surviving non-autokey 15th-century polyalphabetic families implemented in 100% real Currier B vocabulary (100% RT, Zipf-ranked seam tables):
- **`M76_A_RUNKEY_LATIN`:** Running-key (medieval Latin plaintext + independent medieval Latin key stream)
- **`M76_B_TRITH_323`:** Progressive 2-disk Trithemius/Alberti (`s_fast = t mod 17`, `s_slow = (t // 17) mod 19`, period `P = 323 > folio length`)
- **`M76_C_TRITH_LINE17`:** Line-reset Trithemius (`s_fast = wi mod 17`, `s_slow = line_idx mod 17`)
- **`M76_OTP_NULL`:** True random key per word (information-theoretic ceiling)

## Results (`100.00%` RT on 23,084 decoded words per model)
| Corpus | `TTR1k / Hapax%` | `K4 Same/Diff (ratio)` | **`K3 SYNC` / `STEP4`** | `F5(0->1 / 3->4)` | `SH/CH->q-` | `L2` rare (`>10`) |
|---|---|---|---|---|---|---|
| `M76_OTP_NULL` (ceiling) | `0.51 / 0.6%` | `0.28 / 0.30% (0.93×)` | `0.00× / 0/0` | `3.5 / 1.7%` | `+4.1 pp` | `0.67%` |
| **`M76_A_RUNKEY_LATIN`** | `0.50 / 0.6%` | `0.37 / 0.46% (0.80×)` | `0.00× / 0/0` | `2.7 / 1.5%` | `+4.7 pp` | `0.45%` |
| **`M76_B_TRITH_323`** | `0.50 / 0.5%` | `0.28 / 0.41% (0.69×)` | **`23.84× / 0/1`** | `4.1 / 1.5%` | `+4.4 pp` | `0.55%` |
| **`M76_C_TRITH_LINE17`** | `0.50 / 1.7%` | `0.40 / 0.42% (0.95×)` | **`13.21× / 0/0`** | **`7.9 / 3.1%`** | `+4.7 pp` | `0.48%` |
| **`CURRIER_B_ZL`** | **`0.49 / 67.9%`** | **`2.00 / 1.22% (1.64×)`** | **`1.34× / 0/11`** | **`9.7 / 9.3%`** | **`+16.5 pp`** | **`1.91%`** |
| **`CURRIER_B_IT`** | **`0.50 / 67.1%`** | **`1.86 / 0.93% (2.02×)`** | **`1.32× / 0/9`** | **`8.5 / 9.4%`** | **`+16.1 pp`** | **`1.82%`** |

## Verdict
1. **Progressive Trithemius `P=323` (`M76_B`) and Line-17 (`M76_C`) are BROKEN by `K3` (`23.84×` and `13.21×`)** despite having no autokey feedback and a period longer than a folio (plus `M76_C` leaves a 2.5× line-start lock `7.9 vs 3.1%`, whereas Currier B is flat `9.7/9.3` & `8.5/9.4`).
2. **Running-Key (`M76_A`) and even the theoretical OTP ceiling (`M76_OTP_NULL`)** evade `K3` (`0.00×`) only by flattening all 5 local structural walls of Currier B (`K4 Same/Diff = 0.80–0.93×` vs B `1.64–2.02×`, `F5(3->4) = 1.5–1.7%` vs B `9.3–9.4%`, `SH->q = +4 pp` vs B `+16 pp`, `L2 = 0.45–0.67%` vs B `1.82–1.91%`, `Hapax = 0.6%` vs B `68%`).
