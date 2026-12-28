# line-end-close-to-m: `-am` belongs to the family `a`, `-om` sticks to `-l/-r`, but the rewrite is not 1:1

```toml
datum = "2026-12-28"
jmeno = "lab_line_end_close_to_m"
rodina = "astrolab_lab"
co = "Cells line-end-deterministic-m-rewrite (added and excluded) and line-end-a-family-to-am (added as open): the closing -m at the end of a line, with reversible cards line-end-{ar,aiin,y}-to-am in wheel_vm.py."
otazka = "Is the word-final -m at the end of a line a deterministic 1:1 rewrite of one fixed ending, and which family of endings does the stem Xam belong to?"
mira = "Survival of the source endings at the end of a body line as a multiple of their inner frequency; cosine of the stems Xam to the families of endings on blind even leaves; share of stems before -om ending in -l/-r; paired check of the e fall (-edy/-ey -> -dy/-y)."
nula = "Inner frequencies of the same endings inside lines; p out of 1000 for the stem before -om; ZL and IT in agreement."
kontrola = "Reversible cards line-end-{ar,aiin,y}-to-am (RT 100/100 inside and at the edge); the calibrated plant (70 % rewrite of one ending to -am) reliably identifies the true source (-ar 0.843, -aiin 0.936, -y 0.903 against 0.300 for the second place)."
skript = "data/results/2026-12-28_lab_line_end_close_to_m/machine.py"
verdikt = "partly"
vysledek = "All 16 of 16 words ending in -m at the end of a line lie on the clean pages (f66r 2x, f85r1 14x, 0 inside); no 1:1 rewrite holds (all source endings survive at 41-69 % of their inner frequency, -m falls to a half at the end of a paragraph, 6.9-9.5 % against 19.1-22.4 %); the stems Xam belong to the family a (cosine 0.840 ZL / 0.820 IT against 0.227 / 0.208 for -y), and -om sticks to whole words ending in -l/-r (20/26 = 76.9 % in ZL, 25/37 = 67.6 % in IT, p=0/1000, against 28.7 % inside lines); the trigger that chooses -am is left open."
fakta = []
skripty = ["data/results/2026-12-28_lab_line_end_close_to_m/machine.py"]
soubory = ["data/results/2026-12-28_lab_line_end_close_to_m/run.txt"]
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-28_line_end_close_to_m), author neon_astrolab, 28 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `wheel_vm.py` of `data/results/2026-12-24_astrolab_lab/`. It loads code of `2026-12-28_lab_line_end_close_to_m`.

**Cell:** `line-end-deterministic-m-rewrite` - added and excluded (`f85r1.3`, `f85r1.5`, `f85r1.30`); `line-end-a-family-to-am` - added as open (`f85r1.3`, `f85r1.30`)

**Place.** On the clean pages `f66r` (2x) and `f85r1` (14x) lie all **16 of 16** words ending in `-m` at the end of a line (`0` inside): `otam` (2x), `okam`, `olkam`, `dam` (2x), `oram`, `ofaram`, `otedam`, `tdam`, `opakam`, `shetam`, `aiinsham`, `otalom`, `aim`, `odeeem`.

**Machine (`wheel_vm.py`).** Reversible cards `line-end-{ar,aiin,y}-to-am` (RT `100/100` inside and at the edge). A calibrated plant (`70 %` rewrite of one ending to `-am`) reliably identifies the true source (`-ar` `0.843`, `-aiin` `0.936`, `-y` `0.903` against `0.300` for the second place).

**Test on the blind even leaves of B (`ZL` and `IT` in agreement):**
1. **No 1:1 rewrite holds (`excluded`).** At the end of a body line all source endings survive at `41-69 %` of their inner frequency (`-aiin` `0.41-0.53x`, `-ar` `0.49-0.52x`, `-ain` `0.61-0.69x`, `-al` even `1.03-1.05x`, bare `-dy/-y` `2.2-2.5x`), and at the end of a paragraph `-m` falls to a half (`6.9-9.5 %` against `19.1-22.4 %` on body lines). The reader therefore cannot convert `-am` at the end of a line by a single rule into one fixed ending.
2. **The stems of `-am` belong to the family `a`, not to `-y` (`open`).** Although `f85r1.3` (`otedy->otedam`) gives the impression of `-y -> -am`, on the blind even leaves the stems `Xam` sit on the family `a` (`-aiin/-ain/-ar/-al`: **cosine `0.840` ZL / `0.820` IT**), whereas on `-y` only **`0.227` / `0.208`** (and on `-dy` `0.087 / 0.063`). Exactly `-aiin` (`-5.6 pb`), `-ar` (`-4.0 pb`) and `-ain` (`-2.3 pb`) decrease at the end of a line, while `-al` does not decrease at all (`+0.2 pb`).
3. **`-om` sticks specifically to whole words ending in `-l/-r`.** `otalom` (`f85r1.30`), `qokalom`, `orom`, `alom`, `olom`: in the whole of B the stem before `-om` ends in `-l/-r` in **`20/26` (`76.9 %`, `p=0/1000`) in ZL** and **`25/37` (`67.6 %`, `p=0/1000`) in IT** (against `28.7 %` inside lines; for `-am` only `23.3 % / 22.5 %`).
4. **Paired check of the `e` fall (`-edy/-ey -> -dy/-y`).** Bare `-dy` and `-y` at the end of a line have a higher cosine to the inner bare `-dy`/`-y` (`0.660 / 0.452`) than to `-edy`/`-ey` (`0.481 / 0.253`) - it is not a plain deletion of `e` from the same stems (in line with `I685`/`I686`).

**What remains open.** Why `-am` replaces roughly a half of the occurrences of `-aiin/-ar/-ain` at the body edge (and only a quarter at the end of a paragraph), and not all, is not known yet - the trigger of the choice remains `open`.
