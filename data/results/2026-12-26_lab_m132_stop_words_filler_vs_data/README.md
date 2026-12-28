# M132 (Task 44) — Three ends of writing (`END`, `<->`, `PARA_END`): physical width of glyphs vs. filler (A + B, `H1–H5`, `ZL` + `IT`)

```toml
datum = "2026-12-26"
jmeno = "lab_m132_stop_words_filler_vs_data"
rodina = "astrolab_lab"
co = "Whether the plain physical width of glyphs on the parchment explains the drop of cores and of the `e` run before the right margin, a drawing and the end of a paragraph, and whether coreless words at obstacles are alignment filler inserted into the cipher stream."
otazka = "(1) Does the plain physical width of glyphs on the parchment explain the drop of cores (gallows `k/t/p/f` + benches `ch/sh`) and of the `e` run before the right margin (`END`), a drawing (`<->`) and the end of a paragraph (`PARA_END`)? (2) Are coreless words at obstacles alignment filler inserted into the cipher stream?"
mira = "Drop of cores, `has_e%` and `q-` at `END`, `<->`, `PARA_END` against `MID`, stratified by `raw`, `eva_len`, physical width `STD_WIDTH` and the extreme model `WIDE_CORE` (`ch/sh=3.2`, gallows `2.4`); `Gap_M_MI`, `Brk_EP_MI`, `Seq_M_MI` and `K3/STEP4` for the filler test."
nula = "`MID` stratified by width; within-folio permutation of the cross-border `Gap_M_MI`, `Brk_EP_MI`, `Seq_M_MI`."
kontrola = "100 % RT `PLANT_FILLER_35` (Latin + 35 % coreless filler at `END`/`<->`, `assert dec == encoded_pt`): at `DROP_CORELESS_STOP` it bridges the gaps (`Gap_M_MI +441.9 mbit, z=+59.3, 0/100`, `STEP4 16/118`)."
skript = "data/results/2026-12-26_lab_m132_stop_words_filler_vs_data/machine.py"
verdikt = "partly"
vysledek = "Physical glyph width explains the drop of cores before a drawing `<->` (`raw -7.5/-8.1` → `wide_core -0.2/-0.5` in B) but not at the right margin `END` (`B 54.2% z=-17.0/-16.4` even under `wide_core`) nor at the paragraph end `PARA_END`, and it explains the `e` drop nowhere; dropping coreless or all words at `END`/`<->` unmasks nothing in B or A."
fakta = []
skripty = ["data/results/2026-12-26_lab_m132_stop_words_filler_vs_data/machine.py"]
soubory = []
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/neon2/2026-12-26_m132_stop_words_filler_vs_data), author neon2, 26 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `probes.py` of `data/results/2026-12-24_astrolab_lab/`. It loads code of `2026-12-25_lab_m80_two_layer_clock_cipher`.

**Question:** (1) Does the plain physical width of glyphs on the parchment explain the drop of cores (gallows `k/t/p/f` + benches `ch/sh`) and of the `e` run before the right margin (`END`), a drawing (`<->`) and the end of a paragraph (`PARA_END`)? (2) Are coreless words at obstacles alignment filler inserted into the cipher stream?

**Method:** Clean prose `P*` (A + B, `H1–H5`, `f66r/f85r1`, `ZL` + `IT`), stratification against `MID` by `raw`, `eva_len`, physical width `STD_WIDTH` and the extreme model `WIDE_CORE` (`ch/sh=3.2`, gallows `2.4`). For the filler test a 100 % RT `PLANT_FILLER_35` (Latin + 35 % coreless filler at `END`/`<->`, `assert dec == encoded_pt`) and a within-folio permutation of the cross-border `Gap_M_MI`, `Brk_EP_MI`, `Seq_M_MI` and `K3/STEP4`.

**Result (ZL / IT):**
1. **Sharp dissociation of `<->` vs. `END` / `PARA_END` under physical width:**
   - **Before a drawing `<->`:** the drop of cores in B is **explained by physical width/shortness of the word** (`raw -7.5/-8.1` → `std_w -1.3/-1.4` → `wide_core -0.2/-0.5`; in A `wide_core -1.2/-1.0`), `q-` does not fall (`+0.0/-0.5`). On the contrary, **the `e` run before `<->` survives** even under `wide_core` (`B -4.9/-4.6`, `A -5.5/-3.7`).
   - **Right margin `END`:** physical width explains **NOTHING** — even under `wide_core` the cores fall massively (`B 54.2% z=-17.0/-16.4`, `A 54.0% z=-14.6/-14.1`), as do `has_e%` (`B -16.8/-16.6`, `A -11.8/-11.5`) and `q-` (`B -3.4`, `A -5.3/-4.9`). On `f66r/f85r1`: `has_e -2.3`, `q- -2.7`.
   - **Paragraph end `PARA_END`:** the words are long (`5.20–5.66`), yet against a width-matched `MID` the cores are missing (`B -7.5/-7.3`, `A -8.2/-8.9`), as are the `e` run (`B -5.9/-5.8`, `A -3.5/-3.7`) and `q-` (`6.5%` vs `21.1%`, `z=-8.5/-9.1`).
2. **Hands `H1–H5` (`STD_WIDTH`):** all measurable hands (`H1, H2, H3, H5`) hold the same signature: `END` a strong deficit of cores and `e` (`H1 -17.0/-13.2`, `H2 -14.9/-14.2`, `H3 -12.2/-17.3`, `H5 -3.0/-3.3`), `BRK` cores in B within the norm (`H2 -1.3`, `H3 -0.3`, `H5 -0.7`), but `e` down (`-3.0..-6.6`).
3. **100 % RT test of unmasking filler (`within-folio` permutation):** `PLANT_FILLER_35` at `DROP_CORELESS_STOP` bridges the gaps (`Gap_M_MI +441.9 mbit, z=+59.3, 0/100`, `STEP4 16/118`). On B and A dropping the coreless/all words at `END`/`<->` **unmasks nothing**: `B_IT Gap_M_MI -9.5 (p=63)`, `Brk_EP p=10–17`, `Seq_M_MI` stands/falls (`180→178`, `193→194`, `A 101→96`), `STEP4 = 0/16, 0/14, 0/0`.

**Verdict:** Physical width of glyphs explains the drop of cores before a drawing `<->`, **but not** at the right margin `END` nor at the paragraph end `PARA_END` (and it explains the `e` drop nowhere). Coreless words at obstacles are not plain droppable filler in the middle of a running cipher stream.

**Code:** [machine.py](machine.py)
