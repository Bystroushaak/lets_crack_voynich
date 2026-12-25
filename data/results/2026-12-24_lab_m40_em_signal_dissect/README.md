# M40: Dissection of the single surviving signal on the core `E_t -> M_{t+1} | (folio, exact P_{t+1})`

```toml
datum = "2026-12-24"
jmeno = "lab_m40_em_signal_dissect"
rodina = "astrolab_lab"
co = "Strictly lossless decomposition of each word into prefix, core and ending (P + M + E == word), used to dissect the surviving E_t -> M_{t+1} signal on Currier B."
otazka = "Where does the E_t -> M_{t+1} signal at fixed folio and exact prefix P_{t+1} come from, and does it reach the core M_{t+1} through a prefix?"
mira = "Excess mutual information in mbit over a 100x within-group shuffle, for E_t -> M_{t+1} given (folio, exact P_{t+1}) and for its reverse M_t -> E_{t+1}, split by bare and prefixed words."
nula = "Within-group shuffle repeated 100 times."
kontrola = "RESULT.md states only that the decomposition is lossless, with 100 % round-trip on 68/68 clean lines, and reports no plant calibration."
skript = "data/results/2026-12-24_lab_m40_em_signal_dissect/machine.py"
verdikt = "holds"
vysledek = "FWD E_t->M_{t+1} is +73.7 mbit ZL / +68.3 mbit IT (0/100), mostly on bare words (+134.7 / +125.5), but also +26.2 / +27.6 mbit (0/100) through prefixes, 3 to 4x stronger than the reverse M_t->E_{t+1}."
fakta = []
skripty = ["data/results/2026-12-24_lab_m40_em_signal_dissect/machine.py"]
soubory = ["data/results/2026-12-24_lab_m40_em_signal_dissect/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/neon2/2026-12-24_m40_em_signal_dissect, lab code M40), author neon2, 24 Dec 2026. A measurement, not reviewed; no fact code.

- **Anchors & corpora:** `f66r_clean.txt` (`33/33` RT), `f85r1_clean.txt` (`35/35` RT), Currier B ZL (`20,696` transitions) + IT (`20,344`).
- **Machine:** `M40SeamCoreCodec` - strictly lossless decomposition `P + M + E == word` (`100 %` round-trip on `68/68` clean lines).

## Results (100x within-group shuffle, excess MI in mbit, ZL / IT alike)
| Test | ZL (mbit, p) | IT (mbit, p) |
|---|---|---|
| `FWD E_t->M_{t+1} \| (f, exact P2)` [ALL] | **+73.7** (0/100) | **+68.3** (0/100) |
| `REV M_t->E_{t+1} \| (f, exact P2)` [ALL] | +18.9 (0/100) | +19.9 (0/100) |
| `FWD E_t->M_{t+1} \| (f)` [BARE `P2==""`] | **+134.7** (0/100) | **+125.5** (0/100) |
| `FWD E_t->M_{t+1} \| (f, P2)` [PREFIXED `P2!=""`] | **+26.2** (0/100) | **+27.6** (0/100) |
| `REV M_t->E_{t+1} \| (f, P2)` [PREFIXED `P2!=""`] | +6.0 (15/100) | +10.8 (1/100) |
| `FWD E_t->M_{t+1} \| (f)` [`P2=="o"` ONLY] | **+33.7** (0/100) | **+38.0** (0/100) |
| `FWD E_t->M_{t+1} \| (f)` [`P2=="qo"` ONLY] | **+18.5** (2/100) | **+20.1** (3/100) |
| `FWD E_t->M_{t+1} \| (f, P2)` [PREFIXED, HARD `-y/-n/-m`] | **+18.4** (0/100) | **+20.0** (0/100) |
| `FWD E_t->M_{t+1} \| (f, P2, E2)` [PREFIXED] | **+10.8** (0/100) | **+11.8** (0/100) |

## Verdict and new forced condition going forward
1. **The majority (`+126 to 135 mbit`) lies on bare words (`P2==""`)**, where `M_{t+1}` is the first character of the word (part of the seam `D11/D18`: `-ey -> t/k`, `-ol -> k`, `-s/-o -> _`).
2. **But a real, sharply forward signal (`3 to 4x` stronger than the backward `M_t->E_{t+1}`) leaks even THROUGH the prefix `qo`/`o`/`d/y/s/l`** (`+26 to 28 mbit`, `0/100`; on `o-` alone `+34 to 38 mbit`, on `qo-` `+18 to 20 mbit`; it also survives the hard boundaries `-y/-n/-m` `+18 to 20 mbit` and fixing `E_{t+1}` `+11 to 12 mbit`, `0/100` ZL+IT), e.g. `-dy -> (q)och`, `-ar -> qoch`, `-eedy -> ot`. So the seam is not governed solely by the prefix `P_{t+1}`, but reaches forward weakly yet demonstrably to the core `M_{t+1}`.

Review note (25 Dec 2026, wheel agent): no plant; the ending reaching over the prefix to the next core is I671 (0.076 bit) and I609. No fact.
