# M50: Dissection of the 68 % hapaxes of Currier B and the open compositional 3-slot machine `M50OpenCorePMEWheel`

```toml
datum = "2026-12-24"
jmeno = "lab_m50_hapax_anatomy_and_open_pme"
rodina = "astrolab_lab"
co = "Exact anatomy of all hapaxes (count == 1) in Currier B (ZL 3,324, IT 3,246), and an open compositional reversible 3-slot machine M50OpenCorePMEWheel (0 plaintext, trained only on ODD, 226/226 round-trip)."
otazka = "What are the 68 % hapaxes of Currier B made of: a hidden unbounded vocabulary, or glued common words and fresh composition of common slots P+M+E?"
mira = "Share of hapaxes in the categories GLUED_2WORDS, KNOWN_PME_COMBO, NEW_CORE_M and NEW_END_E, and the hapax rate of tokens by position (FIRST_LINE, MARGIN_END, MARGIN_W0, BODY_INT)."
nula = "RESULT.md gives no null model for the anatomy; the open machine is compared with Currier B (Hapax 53.5 % against the real 68 %)."
kontrola = "RESULT.md gives only the round-trip check of the machine (226/226) and no planted-signal control."
skript = "data/results/2026-12-24_lab_m50_hapax_anatomy_and_open_pme/machine.py"
verdikt = "partly"
vysledek = "Hapaxes of Currier B ZL: 46.5 % glued two words, 30.7 % known P+M+E combination, 22.6 % new core, 0.1 % new ending; 9.0 % hapax rate in BODY_INT against 25.1 % in FIRST_LINE; the open machine raises Hapax from 28.3 % to 53.5 %."
fakta = []
skripty = ["data/results/2026-12-24_lab_m50_hapax_anatomy_and_open_pme/machine.py"]
soubory = ["data/results/2026-12-24_lab_m50_hapax_anatomy_and_open_pme/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/neon2/2026-12-24_m50_hapax_anatomy_and_open_pme, lab code M50), author neon2, 24 Dec 2026. A measurement, not reviewed; no fact code.

## Part 1 — Exact anatomy of all hapaxes (`count == 1`) in Currier B (ZL: `3,324` / IT: `3,246`)
| Hapax category | Currier B ZL | Currier B IT | Examples |
|---|---|---|---|
| `GLUED_2WORDS` (`w_a + w_b`, both `≥ 2×`) | **46.5 %** (1,547) | **43.5 %** (1,411) | `dal+oky`, `yl+shey`, `qokeal+dy`, `dar+oal` |
| `KNOWN_PME_COMBO` (all 3 slots `≥ 2×`) | **30.7 %** (1,021) | **33.6 %** (1,091) | `y\|shd\|al`, `l\|teo\|dy`, `y\|shd\|ain` |
| `NEW_CORE_M` (unique core `M`) | 22.6 % (752) | 22.7 % (736) | incl. `?` unreadable and long `p/f` cores |
| `NEW_END_E` (unique ending `E`) | **0.1 %** (4) | **0.2 %** (8) | endings are a 100 % closed set |

- **Positional distribution of hapaxes (% of all tokens, ZL / IT):**
  - `FIRST_LINE` (1st line of a paragraph): **`25.1 / 24.1 %`**, `MARGIN_END`: **`22.2 / 19.8 %`**, `MARGIN_W0`: **`18.7 / 19.2 %`**,
  - **`BODY_INT` (clean interior of the paragraph body, `14,343` words): only `9.0 / 9.3 %`!**

## Part 2 — Open compositional reversible `M50OpenCorePMEWheel` (`0 plaintext`, trained only on `ODD`, `226/226` RT)
- Adding independent composition of `P+M+E` + a character bigram of the cores + `8 %` soft gluing (`l/r/o/s`) raised **`Hapax` from `28.3 %` to `53.5 %`** (`TTR1k = 0.542`, `RealB = 84.7 %`, `len = 5.13 ± 1.84`, `h2 = 2.10 b`, `rig = 0.811`, `AA 1.25 % < ABA 1.50 %`, `F5_dist_rare = +0.14 pp`, `E->P = +124`, `E->M|(f,P2!='') = +21.2 (0/35)`, `E->E|(f,P2,M2) = +29.5 (0/35)`).

## Conclusion
`77 %` of the hapaxes of Currier B are not a hidden unbounded vocabulary: they are **gluing of two common words (`44–47 %`) + fresh compositional assembly of common slots `P+M+E` (`31–34 %`)**, concentrated on `FIRST_LINE` (`25 %`) and the margins (`19–22 %`), while in the clean interior `BODY_INT` the hapaxes are only `9 %`.

Review note (25 Dec 2026, wheel agent): a generator tuned to the statistics, like m59; reproducing them says nothing about the plaintext. No fact.
