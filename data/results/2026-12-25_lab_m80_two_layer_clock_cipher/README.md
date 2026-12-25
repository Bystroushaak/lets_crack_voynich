# M80 (Wave 3 — Family G2): Information audit of the clocks `k/t + e/ee`, a 100% RT two-layer `<->` machine and cross-line transfer of `k/t`

```toml
datum = "2026-12-25"
jmeno = "lab_m80_two_layer_clock_cipher"
rodina = "astrolab_lab"
co = "An information audit of the `k/t` and `e/ee` clock channels (plants PLANT_CLOCK_100 / DRIFT / KTEE, 10,874-16,074 bits -> 2,609-3,851 Latin characters, 100% RT) together with a 100% RT two-layer machine M80TwoLayerBreakCipher (23,085 decoded digrams of medieval Latin in 100% real B words) and a test of cross-line transfer of `k/t` (`last_gal(r) -> first_gal(r+1)`) in Currier B and A."
otazka = "Does a direct Latin stream sit in the `k/t` or `e/ee` bits, does a two-layer break-reset machine reproduce M64 and M65 and escape K3/STEP4 together with the local walls of Currier B, and does `k/t` carry over the end of a line?"
mira = "Part 1: LZMA_gn, CMI2, H4_gain, R8 and XL_MI against a 40x per-folio pos-Markov null; Part 2: int_gal4, the `<->` split (`q-`, `t`), K3/STEP4, K4_S/D, SH->q, Hapax and TTR1k; Part 3: XL_MI and same_kt against a 100x within-paragraph shuffle of line order."
nula = "The 40x per-folio pos-conditioned 1-step Markov null (Part 1), the 100x within-paragraph line-order shuffle (Part 3) and the live 0-PT baseline M66_0PT_CODEX."
kontrola = "Passed as the author writes it: PLANT_KT_LAT_100 gives LZMA_gn = +239.3 mbit (0/40) and PLANT_KTEE_LAT +221.0 mbit (0/40), and M66 falls to zero in the Part 3 line shuffle (ex = -1.82 mbit, p = 65/100)."
skript = "data/results/2026-12-25_lab_m80_two_layer_clock_cipher/machine.py"
verdikt = "partly"
vysledek = "Direct Latin in the `k/t` bits fails (Currier B LZMA_gn = +6.6 / +8.2, 5-10/40) while cross-line `k/t` transfer survives in B (XL_MI ex = +10.15 / +8.22 mbit, 0/100); the two-layer machine matches M64 and M65 and escapes K3/STEP4 (0.61x, 0/1) but breaks 4 local walls (K4_S/D = 1.02x vs B 1.78-1.79x, SH->q = +8.0 pp vs +16.1-16.5, Hapax = 12.6% vs 67%, TTR1k = 0.310 vs 0.50)."
fakta = []
skripty = ["data/results/2026-12-25_lab_m80_two_layer_clock_cipher/machine.py"]
soubory = ["data/results/2026-12-25_lab_m80_two_layer_clock_cipher/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-25_m80_two_layer_clock_cipher, lab code M80), author neon_astrolab, 25 Dec 2026. A measurement, not reviewed; no fact code.

- **Anchor:** all 83 folios of Currier B (incl. the `214/213` `<->` breaks from IVTFF) and 114 folios of Currier A (`ZL` + `IT`), following `M64`, `M65` and `M66`.
- **Machines (all 100% RT):**
  1. `PLANT_CLOCK_100 / DRIFT / KTEE` (`10,874–16,074` bits -> `2,609–3,851` Latin characters, a 100% RT prefix code in `k↔t` and `e↔ee` over `M66`).
  2. `M80TwoLayerBreakCipher` (`23,085` decoded digrams of medieval Latin in 100% real words of B): layer 1 (seam/pause) resets at `<->` and at the end of a line, layer 2 (gallows clock `k→t`) advances only on gallows and continues across `<->`.
- **Result Part 1 — Audit of the `k/t` and `e/ee` channels (against the `40×` per-folio `pos-Markov` null):**
  - **Direct Latin in the `k/t` or `k/t+e/ee` bits FAILED:** `PLANT_KT_LAT_100` has `LZMA_gn = +239.3 mbit (0/40)`, `PLANT_KTEE_LAT = +221.0 mbit (0/40)`, while Currier B has `LZMA_gn = +6.6 / +8.2 (5–10/40)` and in `COMB_KTEE` `-1.7 / +2.2 (15–28/40)` = null. In Currier A the whole `k/t` channel is a clean null after the per-folio control (`LZMA +3.2/-13.4`, `R8 -0.016/-0.057`, `XL_MI +0.60/+0.32`).
  - **NEW LIVE FINDING IN CURRIER B — CROSS-LINE TRANSFER OF `k/t` (`last_gal(r) → first_gal(r+1)`):** above the per-folio `pos-Markov` null, B keeps `CMI2 = +3.04/+2.53 mbit (0/40)`, `R8 = +0.173/+0.213 % (0/40)` and **`XL_MI = +8.20/+6.91 mbit (0/40)`**. In the strict test **against a `100×` within-paragraph shuffle of line order** (Part 3), `M66` falls to zero (`ex = -1.82 mbit, p=65/100`), while Currier B jumps to **`ex = +10.15 / +8.22 mbit (0/100 ZL+IT)`**, **`same_kt = 60.23 % vs 56.92 % (+3.31 pp)` ZL / `59.98 % vs 57.38 % (+2.60 pp)` IT**! *(To be split in M81: pure `BODY→BODY` transfer across the end of a line vs `FIRST_LINE` / paragraph slope!)*
- **Result Part 2 — Two-layer cipher machine `M80TwoLayerBreakCipher`:**
  - **It hit `M64` (`int_gal4 = +20.3 pp` vs B `+16.5/+15.9`) and `M65` (`<->` `q-`: `17.9→8.9 %` vs B `18.8→7.5 %`, `t`: `34.8→44.9 %` vs B `26.5→31.4 %`) at the same time and escaped `K3/STEP4` (`0.61×, 0/1`)**, BUT **it broke on 4 local walls of B**: `K4_S/D = 1.02×` (B `1.78–1.79×`), `SH→q = +8.0 pp` (B `+16.1–16.5`), `Hapax = 12.6 %` (B `67 %`), `TTR1k = 0.310` (B `0.50`).
- **Forced condition going on:** (1) The `k/t` and `e/ee` bits do not carry a direct linguistic stream, but in Currier B they have a strong cross-line memory `last_gal(r) → first_gal(r+1)` (`+10.15 / +8.22 mbit, 0/100`) that `M66` does not have — to be checked immediately in `M81` (pure `BODY→BODY` + control of the paragraph slope). (2) Every two-layer cipher must, besides `M64/M65/K3`, also satisfy the 4 local walls (`K4_S/D ~ 1.8×`, `SH→q +16 pp`, `Hapax 67 %`, `TTR1k 0.50`).
