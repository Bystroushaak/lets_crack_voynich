# M149: Attack on the last surviving stateful / 2-tap codecs (`R17_2TAP_SEED`, `ZIPF_HUFF_STATE`, `TWOTAP_1L`) on Currier B (`ZL` + `IT`)

```toml
datum = "2026-12-27"
jmeno = "lab_m149_twotap_3gram_sa_breaker"
rodina = "astrolab_lab"
co = "An attack on the last surviving stateful / 2-tap codecs (R17_2TAP_SEED, ZIPF_HUFF_STATE, TWOTAP_1L): a parameter-free pair test over the 9-state seam and inside a folio (Attack 1B), a 3-point slice spectrum u-fixed (Attack 2) and a 3-gram SA breaker ODD -> EVEN (Attack 3)."
otazka = "Do the surviving 9-state codecs (R17_2TAP_SEED, ZIPF_HUFF_STATE) and the 1-letter TWOTAP_1L leave a pair or triple trace in Currier B inside a folio after subtracting the 9-state seam + bench?"
mira = "Pair matrix of the top-200 words inside a folio after subtracting the 9-state seam + bench: OffDiag χ² against the null (z, p/60), TopSing s_max (z) and MaxImag; for Attack 2 and 3 z of the triples."
nula = "60x null; ~900 triples for Attack 2 and ~800 triples for the top-80 words for Attack 3."
kontrola = "100 % RT plants R17_2TAP_SEED (LAT/ITA/GER), ZIPF_HUFF_STATE (LAT) and TWOTAP_1L (LAT/ITA/GER); the pair test sees R17_2TAP_SEED at +4.83 / +5.15 / +5.85σ (0/60 three times) and ZIPF_HUFF_STATE at z = -0.98 (52/60)."
skript = "data/results/2026-12-27_lab_m149_twotap_3gram_sa_breaker/machine.py"
verdikt = "partly"
vysledek = "R17_2TAP_SEED leaves a measurable diffuse pair leak (+4.8..+5.9σ, 0/60 in all 3 languages, no dominant axis s_max ~ 10.8), and neither it nor ZIPF_HUFF_STATE produces the top axis TopSing s_max that real B has even inside the same folio (18.9 ZL +27.5σ / 14.7 IT +9.8σ, 0/60, vs 10.4-11.4); after removing the top-3 singular axes a similar diffuse residue remains in real B (ZL +3.5σ, IT +2.8σ), so the final separation of the fine seam from a 2-tap is left to M150; TWOTAP_1L stays below the power threshold (Attack 2 z = -1.3..+0.1, Attack 3 z = -0.50)."
fakta = []
skripty = ["data/results/2026-12-27_lab_m149_twotap_3gram_sa_breaker/machine.py"]
soubory = ["data/results/2026-12-27_lab_m149_twotap_3gram_sa_breaker/run.txt"]
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-27_m149_twotap_3gram_sa_breaker), author neon_astrolab, 27 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `probes.py` of `data/results/2026-12-24_astrolab_lab/`. It loads code of `2026-12-26_lab_m134_t47_stateful_codec`, `2026-12-27_lab_m136_t49_medieval_3ring_zipf_codec`, `2026-12-27_lab_m139_autokey_and_2tap_whole_word_breaker`.

**Machine:** [machine.py](machine.py) · **Full run:** [run.txt](run.txt) (`exit 0`, 35 s, 100 % RT plants `R17_2TAP_SEED` (`LAT/ITA/GER`), `ZIPF_HUFF_STATE` (`LAT`) and `TWOTAP_1L` (`LAT/ITA/GER`), a parameter-free pair test over the 9-state seam and inside a folio, a 3-point slice spectrum `u`-fixed and a 3-gram SA breaker `ODD -> EVEN`)

## 1. Result of `Attack 1B` (pair matrix of the top-200 words inside a folio after subtracting the 9-state seam + `bench`, `60x` null)

| Corpus | `OffDiag χ²` vs null (`z`, `p/60`) | `TopSing s_max` (`z`, `p/60`) | `MaxImag \|im\|` (`z`) |
|---|---|---|---|
| **`PLANT R17_2TAP_SEED (LAT/ITA/GER)`** | **`+4.83 / +5.15 / +5.85σ` (`0/60` 3x!)** | `10.7 / 11.4 / 10.4` (`0.0..+2.9σ`) | `+1.0..+2.1σ` |
| **`PLANT ZIPF_HUFF_STATE (LAT)`** | `4291 vs 4337` (`z = -0.98`, `52/60`) | `11.3 vs 10.8` (`+1.63σ`) | `+0.37σ` |
| **`REAL CURRIER B (ZL)`** | **`4784 vs 4218` (`z = +10.78`, `0/60`)** | **`18.9 vs 10.8` (`+27.49σ`, `0/60`)** | `+1.45σ` |
| **`REAL CURRIER B (IT)`** | **`4410 vs 4088` (`z = +5.88`, `0/60`)** | **`14.7 vs 10.7` (`+9.80σ`, `0/60`)** | `-1.86σ` |

## 2. What exactly came out (three clean findings)
1. **A pair leak of `R17_2TAP_SEED` (`M136`) exposed:** because a typical word carries `~2.1` base-17 digits, one word `w_{t-1}` carries both 2-tap registers for `w_t` - so `R17_2TAP_SEED` leaves a purely diffuse pair excess **`+4.8..+5.9σ` (`0/60` in all 3 languages)** and also a 3-point excess (`+2.70σ`, `0/60`), without forming a dominant singular axis (`s_max ~ 10.8`).
2. **A new wall for both 9-state codecs (`R17_2TAP_SEED` and `ZIPF_HUFF_STATE`):** real Currier B has even **inside the same folio** after subtracting the 9-state seam + `bench` a huge low-rank structure **`TopSing s_max = 18.9 (ZL, +27.5σ) / 14.7 (IT, +9.8σ)`** (pulled by the chopped soft gaps **`or/r/ar/sar -> aiin/ain/aiiin`** `+5.7..+7.5σ` against **`l/ol -> chedy/keedy/kaiin`** `+4.0..+4.1σ`), whereas `ZIPF_HUFF_STATE` (`11.3`) and `R17_2TAP_SEED` (`10.4-11.4`) do not produce it at all.
3. **`TWOTAP_1L` (`M139`) stays below the power threshold** of both the 3-point slice spectrum (`Attack 2`: `~900` triples, `z = -1.3..+0.1`) and the 3-gram SA breaker (`Attack 3`: `~800` triples for the top-80 words, `z = -0.50`).

## Verdict
`R17_2TAP_SEED` leaves a measurable diffuse pair leak (`0/60` in all 3 languages, without a dominant axis `s_max`) and together with `ZIPF_HUFF_STATE` does not produce the top axis `TopSing s_max` (`18.9 / 14.7` in B vs `10.4-11.4`, chopped `-r + aiin` vs `-l + keedy/chedy`). After subtracting the top-3 singular axes, however, a similar diffuse residue remains even in real B (`ZL +3.5σ`, `IT +2.8σ`), so the final separation of the fine seam and a 2-tap is settled by `M150`. The 1-letter `TWOTAP_1L` stays below the power threshold.
