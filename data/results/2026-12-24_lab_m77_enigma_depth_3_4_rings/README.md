# M77 (Family F6): Enigma 'in depth' test of 3–4 rotating rings with reset per line / paragraph

```toml
datum = "2026-12-24"
jmeno = "lab_m77_enigma_depth_3_4_rings"
rodina = "astrolab_lab"
co = "A 100%-RT machine (M77MultiRingDepthWheel) of 3-4 non-commuting rotating rings (17^3 = 4,913 to 17^4 = 83,521 states) over medieval Latin, with reset at the paragraph start or per folio (A1..A3), partial line reset with a slow 4th ring (B1..B3) or continuous without reset (C), tested with Turing sync K3 / STEP4 and Enigma 'in depth' probes on Currier B (ZL + IT)."
otazka = "Can 3-4 rotating rings with a fixed paragraph reset or a partial line reset be the cipher of Currier B, as seen by Turing sync (K3 / STEP4) and by Enigma depth (paragraph depth, within-paragraph and adjacent-line depth)?"
mira = "K3 sync ratio and STEP4 count, paragraph depth ParaW_ex / ParaBG_ex / StBG_ex / FolBG_ex / ParaCOL, first-line interior FL_int(1..5), within-paragraph depth IntW_ex / IntBG_ex / IntCOL and DiD_01BG on BODY r>=1, with 40x within-folio permutation p-values."
nula = "Two paired 0-PT nulls (NULL_B1_PROG, NULL_C_CONT) and the live 0-PT baseline M66_0PT_CODEX."
kontrola = "Positive control passed: C_4R_FULL_CONT (4 rings without reset) really dilutes Turing sync (K3 = 0.75x, STEP4 = 0/1, matching the null 0.88x) at the price of total avalanche error over the whole folio, while every reset variant (A1..B3) revives K3 (2.61x to 6.53x) and STEP4 (14/36 = 39%) and lights the dedicated Enigma depth probes."
skript = "data/results/2026-12-24_lab_m77_enigma_depth_3_4_rings/machine.py"
verdikt = "no"
vysledek = "Currier B K3 / STEP4 = 1.38x / 1.41x and STEP4 0/15 (ZL) / 0/13 (IT) against 14/36 = 39% for the reset 3-4 rings; paragraph, within-paragraph and adjacent-line depth null on B; the only nonzero vertical excess sits on dr = 1 (W = +0.240 / +0.236 pp), the known 1-line vertical contact E12."
fakta = []
skripty = ["data/results/2026-12-24_lab_m77_enigma_depth_3_4_rings/machine.py"]
soubory = ["data/results/2026-12-24_lab_m77_enigma_depth_3_4_rings/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-24_m77_enigma_depth_3_4_rings, lab code M77), author neon_astrolab, 24 Dec 2026. A measurement, not reviewed; no fact code.

- **Anchor:** `f66r` + all 83 folios / 488 paragraphs of Currier B (`ZL` + `IT`), written down in `tasks/11_enigma_depth_3_4_rings.md` and `BRIEF.md` (F6).
- **Machine (`M77MultiRingDepthWheel`, 100% RT over 23,084 decoded digrams in 100% real B words):** 3–4 non-commuting rotating rings (`17³ = 4,913` to `17⁴ = 83,521` states) over medieval Latin (*Circa Instans*, *Trotula*, *De Balneis*): `A1/A2/A3` (3 rings, reset at paragraph start / per folio), `B1/B2/B3` (4 rings, 3 fast ones reset on the line, the 4th slow one carried across the paragraph / every 3 lines), `C` (4 rings continuously without reset), against 2 paired 0-PT nulls (`NULL_B1_PROG`, `NULL_C_CONT`) and the live 0-PT baseline `M66_0PT_CODEX`.
- **Positive control & the key reset paradox:**
  - `C_4R_FULL_CONT` (4 rings *without* reset) really dilutes Turing synchronization (`K3 = 0.75×`, `STEP4 = 0/1`, in line with the null `0.88×`), but at the price of a total avalanche error across the whole folio.
  - **As soon as any reset at the paragraph or a partial reset on the line is added (`A1..B3`), the reset itself creates state collisions on the page and IMMEDIATELY revives `K3` (`2.61×–6.53×`) and `STEP4` (`14/36 = 39%` across `A1..B3`)**, and at the same time lights up the dedicated Enigma 'in depth' probes (`A1`: `ParaBG +0.0052 0/40`, `StBG +0.012 0/40`, `FL_int(1..5) +0.055 pp`; `A3`: `FolBG +0.011 2/40`; `B1/B2`: `IntBG +0.0490/+0.0298 0/40`, `DiD_01BG +0.033 3/40`; `B3`: `AdjW +0.239 1/40`, `AdjBG +0.0542 1/40`).
- **Result on Currier B (`ZL` / `IT`) vs `M66_0PT_CODEX`:**
  - **Turing sync `K3 / STEP4`:** `B = 1.38× / 1.41×` (below 0-PT `M66 = 1.54×`) and **`STEP4 = 0/15` (ZL) / `0/13` (IT)** (zero against `14/36 = 39%` for the reset 3–4 rings).
  - **Paragraph depth:** the apparent `ParaW_ex +0.040/+0.043` on `[1:16]` is an artifact of the `FIRST_LINE -> SECOND_LINE` boundary; on the clean interior of the first line `FL_int(1..5)` (without the transition) B is **zero** (`-0.004 / +0.007 pp` vs `M66 +0.004` and `A1 +0.055`), likewise `StBG_ex = -0.002 / +0.000 (13–38/40)`.
  - **Within-paragraph depth of lines (`BODY r>=1`, `col=1..4` & `DiD 0->1 vs 3->4`):** `IntW_ex = -0.036/-0.107 (26–34/40)`, `IntCOL = -0.029/-0.186`, `IntBG_ex = +0.0177/-0.0001 (9–23/40)`, `DiD_01BG = -0.057/-0.001 (26–40/40)` = **zero**. The only nonzero vertical excess sits exclusively on `dr = 1` (`W = +0.240/+0.236 pp`, on `dr = 2` and `dr >= 3` negative `-0.073` / `-0.18..-0.19`) — the known 1-line vertical contact `E12`, not Enigma depth.
- **Forced condition going on:** 3–4 rotating rings with a fixed paragraph reset or partial line reset are refuted on Currier B (ZL+IT) at once through `K3/STEP4` and through Enigma depth. The only remaining 3–4 ring slot would require **a randomly independent key of all rings for every line/paragraph** (without a shared reset) — and that either prevents decoding without an additional key, or would have to carry the key in the text (which already fell on `M39/M41/M53`), or without reset would be subject to avalanche error across the whole folio.
