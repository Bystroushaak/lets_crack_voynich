# M85: Finite-state machines (FSM / flip-flop wheels) driven by the unwritten characters of `f57v` (`TOGGLE`, `RING_SWAP`, `SET`, `VOCAB_SWAP`)

```toml
datum = "2026-12-25"
jmeno = "lab_m85_unwritten_fsm_wheel"
rodina = "astrolab_lab"
co = "Five 100% RT finite-state machines (M85UnwrittenFSMWheel: FSM_A_DIR_TOGGLE, FSM_B_RING_SWAP, FSM_C_SELF_SET, FSM_D_3RING_SWAP, FSM_E_VOCAB_SWAP; 23,084 decoded Latin digrams in 100% real B words) in which unwritten characters switch the direction of turning, swap the roles of rings, set flags or switch the vocabulary ring, tested against K3 + STEP4, regime-switch autocorrelation and the 5 local walls of Currier B."
otazka = "Can primitive state machines on 2-3 rings (direction toggle +-1, ring swap, SET flags, vocabulary swap) escape K3 + STEP4 without a 4th ring, and what do they cost in avalanche fragility and in the local walls of Currier B?"
mira = "K3 and STEP4, regime autocorrelation RegL2 and Reg46 (30x), K4_SD, SH->q, Hapax, TTR1k, AA/ABA and the share of the rest of a folio spoiled by one missed unwritten character (1-flag-miss avalanche)."
nula = "FSM_NULL_0PT and the live 0-PT baseline M66_0PT_CODEX, with Currier B ZL + IT as the reference."
kontrola = "No planted-signal detection check is reported in this run (only the null machines FSM_NULL_0PT and M66_0PT_CODEX and the 100% RT round-trip), so the verdict is left open."
skript = "data/results/2026-12-25_lab_m85_unwritten_fsm_wheel/machine.py"
verdikt = "open"
vysledek = "FSM_B_RING_SWAP drops K3 from 4.7-8.2x to 0.00x (STEP4 = 0/0) and FSM_C/D/E also escape K3 + STEP4 (0.00-1.53x), but a single missed unwritten character spoils 83.2-98.7% of the rest of a folio and all 5 automata break the local walls (K4_SD 0.96-1.08x vs B 1.78-1.79x, SH->q +5.2..+9.6 vs +16.1..+16.5 pp, Hapax 14.9-19.2% vs 67-68%, TTR1k 0.306-0.326 vs 0.494-0.502, AA > ABA), and FSM_E_VOCAB_SWAP gives Reg46 = +0.62 (p = 2/30) against B -0.29 / -0.21 (23-26/30)."
fakta = []
skripty = ["data/results/2026-12-25_lab_m85_unwritten_fsm_wheel/machine.py"]
soubory = ["data/results/2026-12-25_lab_m85_unwritten_fsm_wheel/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-25_m85_unwritten_fsm_wheel, lab code M85), author neon_astrolab, 25 Dec 2026. A measurement, not reviewed; no fact code.

- **Anchor:** all 83 folios of Currier B (`23,084` decoded Latin digrams, `ZL` + `IT`), following the query of RemoteFox (25 Dec 2026) about primitive human switching of the direction `right ↔ left` and swapping of rings by unwritten characters of the wheel.
- **Machines (`M85UnwrittenFSMWheel`, all 100.0% RT in 100% real words of B):**
  - `FSM_A_DIR_TOGGLE`: 2 discs + unwritten characters switch the direction of turning `+1 ↔ -1` (`578` states).
  - `FSM_B_RING_SWAP`: 2 discs + a direction switch + unwritten characters swap the roles of rings `R2 ↔ R4` (`1,156` states).
  - `FSM_C_SELF_SET`: 2 discs + 3 self-correcting `SET` flags (`dir`, `swap`, `step=1/2`, `2,312` states).
  - `FSM_D_3RING_SWAP`: 3 discs + direction + ring swap (`19,652` states).
  - `FSM_E_VOCAB_SWAP`: 2 discs + unwritten characters switch copying between two vocabulary-distinct rings of B (`qo/edy` vs `bench/aiin`).
- **Key findings (vs `FSM_NULL_0PT`, `M66_0PT_CODEX` and Currier B `ZL` + `IT`):**
  1. **RemoteFox's intuition about `K3 + STEP4` was 100% confirmed:** merely 2 discs + a direction switch + swapping the roles of rings (`FSM_B_RING_SWAP`) knocks `K3` from `4.7–8.2×` down to exactly **`0.00×` (`STEP4 = 0/0`)**! Likewise `FSM_C/D/E` (`0.00–1.53×`) escape `K3 + STEP4` completely.
  2. **Wall 1 — Regime switching of two distinct rings (`FSM_E_VOCAB_SWAP`):** produces a strong multi-word autocorrelation of regimes (**`RegL2 = +3.02, Reg46 = +0.62, p=2/30`**), while Currier B (`ZL`/`IT`) has **`Reg46 = -0.29 / -0.21 (23–26/30)` = a clean null** (`M66 = -0.03`). In B there is no switching between vocabulary-distinct rings in blocks of 4–10 words.
  3. **Wall 2 — All 5 local walls of Currier B:** all 5 FSM automata destroy `K4_SD` (`0.96–1.08×` vs B **`1.78–1.79×`**), `SH→q` (`+5.2..+9.6` vs B **`+16.1..+16.5 pp`**), `Hapax` (`14.9–19.2 %` vs B **`67–68 %`**), `TTR1k` (`0.306–0.326` vs B **`0.494–0.502`**) and flip `AA < ABA` into **`AA > ABA` (`0.54–0.67 > 0.37–0.53`)**.
  4. **Wall 3 — Candlelight avalanche error (even for `SET`!):** a single overlooked unwritten character in the middle of a folio (word 50) spoils **`83.2–98.7 %`** of the rest of the page — including `FSM_C_SELF_SET` (`86.5 %`), because the misplaced flag meanwhile turns the discs themselves elsewhere.
- **Forced condition going on:** Primitive state machines on 2–3 rings (direction switching `±1`, ring swapping) can indeed destroy `K3 + STEP4` even without a 4th ring — but at the price of total avalanche fragility (`83–99 %`) and the breaking of all 5 local fingerprints of B (and, with two distinct rings, a blow-up on `Reg46`).

Note at import (25 Dec 2026): what this run says about RemoteFox (his query, remark or intuition) is the lab author's paraphrase, not his words; his own wording is not quoted here.
