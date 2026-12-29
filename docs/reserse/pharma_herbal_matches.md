# Pharma ↔ herbal: the same plant drawn twice

Survey 2026-09-30. Pharma = f88r–f89v2 (Q15) and f99r–f102v2 (Q19). Note: f87, f90, f93–f96 are **[herbal B](../../MANUSCRIPT.md#two-forms-of-the-text-a-and-b)** pages, even though they lie in the pharma quires (f90v1, f95r2 and f96v are thus "herbal").

## Main sources

1. **ZL3b-n.txt, comments `# Same plant as …`** (we have it locally in `data/ZL3b-n.txt`). 14 entries on herbal pages. The authors are abbreviations: Petersen, Stolfi, FSG, GL. `?` = doubtful.
2. **voynich.ninja thread 4067 "Matching Plant Images Internally"** (Mark Knowles, from 09/2023, 21 pages) – https://www.voynich.ninja/thread-4067.html
   - Mark Knowles: ~108 pairs of images. These were rated by 4–6 people (Koen G, merrimacga, ReneZ, bi3mw, …) on a scale of 0–3 in a shared Google Sheet ("Plant Match Ratings", on Koen's Drive). Neither the sheet nor the images are available to guests (the links are hidden), so **I do not have Mark's list 1–108 with loci**.
   - ReneZ (5 Oct 2023) added 31 pairs from Th. Petersen (code ThP) and his own 30 pairs.
   - Jorge Stolfi (18 Nov 2025) published a **strict list** "the same drawing, not just the same plant" (the same pose and perspective, the pharma drawing is a subset of the herbal drawing). Kind 1 = a good match, 3 = "proposed but unconvincing".
   - Bernd (14 Nov 2025): 8 "almost unambiguous" matches (score > 2.5) all lie on f102 or f89v2. In the top 32 matches (score ≥ 2) 75 % are [Hand 1](../../SCRIBES.md).
3. **voynich.nu, descriptions of quires Q15/Q17/Q19** (Zandbergen) – https://www.voynich.nu/q19/index.html , https://www.voynich.nu/q15/index.html . The fragments have **Petersen's numbers** (1–241) with a row/position grid. Rene distinguishes "appears to be the same plant" (a consensus from the forum) from "shows some similarity". Petersen's numbers are in ZL as `<!NN>` tags, so a fragment can be paired with a label locus by them.
   - Note, voynich.nu returns 406 (mod_security) when it has no browser User-Agent.
4. Stolfi's old notes (~1999–2002): https://www.ic.unicamp.br/~stolfi/voynich/Notes/040/data/f102r1 (and other pages). "Fair copies": f102r1[3,1]=f37v, [3,2]=f1v.

## Coordinate conventions (a source of errors)

- **voynich.nu (Petersen #)**: rows by plants, position from the left. I take this as the primary key.
- **ZL `[r,c]`**: for f99r these are rows of *label blocks*, not of plants. ZL f99r[4,1] = Petersen #94 = voynich.nu row 5.
- **Stolfi 2025 `(row,plant)`**: f89v2 he calls "f89v3". For f89v2 the upper row gives (1,5), whereas ZL (1,4). For f102v1 he writes (2,3), although in words "bottom middle" = #240 = (2,2).
- nablator (thread 4067 p. 5) found 3 locus errors in the ZL comments (see the notes in the table).

## A. Strong matches (consensus: ≥ 2 independent proposers and at the same time Stolfi kind 1 and Rene "same plant")

| # | Pharma (Petersen #, voynich.nu r/pos) | Pharma label (ZL locus) | Herbal | Proposed by | Note | URL |
|---|---|---|---|---|---|---|
| 1 | f102r1 #203 (3,1) | — (no label; `f102r1.12 ddardsh` = container 203a) | f37v | ZL (Stolfi ?), Stolfi 1999+2025 k1, Rene | root+leaves, no flower | [4067 p.21](https://www.voynich.ninja/archive/index.php/thread-4067-21.html) |
| 2 | f102r1 #204 (3,2) | — | f1v | ZL (Petersen, Stolfi), Stolfi k1, Rene, JKP (as "Petersen") | the best-discussed match (Stolfi pp.17–18) | [4067 p.17](https://www.voynich.ninja/archive/index.php/thread-4067-17.html) |
| 3 | f102r2 #205 (1,1) | — | f47v | ZL (Petersen), Stolfi k1, Rene | | voynich.nu Q19 |
| 4 | f102r2 #206 (1,2) | — | f32v | ZL (FSG, Stolfi ?), Stolfi k1, Rene | the only pair with a flower too | voynich.nu Q19 |
| 5 | f102r2 #212 (3,1) | **koldarod** `f102r2.21` | f18v | ZL (FSG, Stolfi ?), Stolfi k1, Rene | root only | voynich.nu Q19 |
| 6 | f102r2 #213 (3,2) | **odalydary** `f102r2.22` | f23r | ZL (FSG, GL), Stolfi k1, Rene | ZL wrongly writes [3,1] (nablator). Rene: #212/#213 stand next to each other and f18v/f23r are on the same side of the bifolio in Q3 | [4067 p.10](https://www.voynich.ninja/archive/index.php/thread-4067-10.html) |
| 7 | f102v1 #240 (2,2) | **loralody** `f102v1.17` | f19r | ZL (Stolfi ?), Stolfi k1, Rene | Stolfi writes (2,3), but it is "bottom middle" = (2,2) | [4067 p.19](https://www.voynich.ninja/archive/index.php/thread-4067-19.html) |
| 8 | f89v2 #54 (1,5) | chokam `f89v2.6` *(derived from the order, unverified)* | f48v | ZL (Stolfi ?), Stolfi k1 (from 17 Nov 2025, "f89v3 (1,5)"), Rene; Mark #9 | ZL writes "f89v[1,4]" (an error). According to Rene/Bernd f48 is the only pair outside Herbal-A / Hand 1 (probably Hand 5, **unverified**) | [4067 p.20](https://www.voynich.ninja/archive/index.php/thread-4067-20.html) |
| 9 | f89v2 #61 (3,4) | **daseky** `f89v2.28` | f48r | ZL (Stolfi ?), Stolfi k1, Rene | | voynich.nu Q15 |

Observation: 7 of 9 pairs lie on the foldout **f102** (bifolio f99+f102). According to Stolfi "all the real Herbal-Pharma matches" are on f102, with the exception of f89v2.

## B. Weaker matches (one proposer, or marked "?" or "some similarity")

| # | Pharma (Petersen #, r/pos) | Pharma label (ZL) | Herbal | Proposed by | Confidence |
|---|---|---|---|---|---|
| 10 | f99r #94 (5,1) = ZL f99r[4,1] | tolsasy `f99r.46` | f96v | ZL (GL ?), Rene "similarity" | moderate |
| 11 | f100r #116 (1,2) | sochorcfhy `f100r.2` | f96v | Rene "similarity" | weak (a second candidate for f96v) |
| 12 | f100v #136 (2,2) | ykchochdy `f100v.6` | f90v2 | ZL (Stolfi ?; ZL wrongly "f100r[1,3]"), Rene "similarity" (for both pages) | moderate |
| 13 | f100r #117 (1,3) | otear `f100r.3` | f90v1 | ZL (Stolfi ?) | weak |
| 14 | f99v #110 (3,2) | otal `f99v.27` / chor.olekor `f99v.28` | f90v1 | Stolfi 2025 kind 3 ("unconvincing") | weak |
| 15 | f99v #110 (3,2) | ibid. | f34v | Rene "similarity" | weak, conflicts with #14 |
| 16 | f99r #80 (3,1) | oaro `f99r.20` (80b) | f51r | Stolfi 2025 kind 3, Rene "similarity" | weak |
| 17 | f100v #131 (1,1) | tolchd `f100v.1` | f3v | ZL "Same **root** as" (Petersen) | weak, root only |
| 18 | f88r #11 (3,2) | ? (the row counts of ZL and voynich.nu do not match) | f90r2 | Rene "similarity" | weak |
| 19 | f88r #8 (2,3) | ? | f15v | Petersen (via Rene) | weak |
| 20 | f88v #22 (3,3) | dararda `f88v.30` *(derived)* | f94v | Rene "similarity" | weak |
| 21 | f89r1 #25 (1,3) | otoldy `f89r1.4` *(derived)* | f57r | Rene | weak |
| 22 | f89r1 #26 (1,4) | ararchodaiin `f89r1.5` *(derived)* | f43v | Petersen ("To Be Checked") | weak |
| 23 | f89r1 #28 (2,2) | otorain `f89r1.13` *(derived)* | f30r | Rene | weak |
| 24 | f89r1 #31 (3,2) | [s:r]ydarary `f89r1.26` *(derived)* | f33r | Rene + Petersen | weak–moderate |
| 25 | f89r2 #35 (1,3) | saloiinsheol `f89r2.4` *(derived)* | f35v | Rene | weak |
| 26 | f89r2 #40 (3,1) | ? | f87v | Petersen | weak |
| 27 | f89v2 #50 (1,1) | okam `f89v2.2` *(derived)* | f10v | Rene | weak |
| 28 | f89v2 #52 (1,3) | darcheor `f89v2.3` *(derived)* | f40v | Petersen | weak |
| 29 | f89v2 #56 (2,2) | dykaran `f89v2.13` *(derived)* | f24r | Rene | weak |
| 30 | f89v1 #64 (1,3) | darshody `f89v1.4` *(derived)* | f90v1 | nablator, only the feature "clawed roots", not the whole plant | very weak |
| 31 | f99v #95 (1,1) | otoldy `f99v.2` (95b) | f44r | Rene | weak |
| 32 | f100v #133 (1,3) | **opchor** `f100v.3` | f13v | Rene | weak (see label C2) |
| 33 | f101r #150 (2,2) | — (f101r has no labels) | f30v | Rene | weak |
| 34 | f101r #155 (3,2) | — | f49r | Rene | weak |
| 35 | f101r #168 (3,5) | — | f4v | Rene | weak |
| 36 | f101v #188 (1,7) | ? (the 18 labels of f101v cannot be mapped to 28 fragments) | f37r | Rene | weak |
| 37 | f102r2 #209 (2,3) | — | f53r | Rene | weak |
| 38 | f102v2 #225 (2,5) | sarol `f102v2.14` | f36r | Rene | weak |

"*(derived)*" means that I assigned the label by the order of the `@Lf` lines in ZL. Where ZL has no Petersen tag, I assume the order from left to right. The counts of labels and fragments in a row match, but the order is not verified on the scan.

Not included, because an explicit folio is missing: Mark's ~108 pairs (sheet), Petersen's 31 and Rene's 30 pairs in the sheet (on voynich.nu there is only a selection of them), nablator's pair "faces in roots – f89r1[3,2]" (a herbal page hidden behind a link), Bernd's mention of a "decent match for f94r" (Hand 3) and the announced "callbacks" of Lisa Fagin Davis to Herbal-B (thread 4081, 04/2024; I did not find the publication). Herbal-herbal pairs (f39r–f95r2, f3v–f90r1, f17v–?, f87r–?) and pharma-pharma pairs (Mark's list of 2 Oct 2023) I leave out.

## C. Claims of a match label ↔ text of the herbal page

| # | Label (ZL) | Herbal page | Claim | Who | My check against ZL |
|---|---|---|---|---|---|
| C1 | [koldarod](../popisky/f102r2.md) `f102r2.21` (pair #5 → f18v) | f18v | The elements of the label are conspicuously concentrated on f18v: "told" (f18v.1), "qokol dardy", the last word "ykol.dom" (Ruby reads m ≈ r…) | justaqueerdragon ([thread 4223](https://www.voynich.ninja/thread-4223.html), 3/2024), Hermes777 (ibid.: "demonstrable prefiguring"), Ruby Novacna ([4067 p.10](https://www.voynich.ninja/archive/index.php/thread-4067-10.html)) | An exact match **no**. f18v.7 = `qokol.daiin.qokol.dar.dy`, f18v.10 ends in `ykol.dom`. "koldarod" is a hapax in ZL. It is a match by pieces over very frequent elements (qokol/dar/ol), so I rate it as weak. |
| C2 | opchor `f100v.3` (#133) | f13r | A rare label occurs in the text of f13r, but the similarity of the plants is "rather vague". The word is also on 2 other herbal pages. | Oocephalus ([thread 196](https://www.voynich.ninja/thread-196.html), 2/2016) | Yes, `f13r.1` contains `opchor`. In ZL there are 5 separate tokens. Interesting: Rene independently pairs the **image** #133 with **f13v**, that is, the other side of the same folio. |
| C3 | opaldaiin `f89v1.24` (Stolfi reads "opoldaiin") | f1r | It resembles the title `f1r.21 otol.daiiin`. No image match. | Stolfi, notes Notes/040 | Only a similarity, not a match. |
| — | otory `f102v2.8` ↔ `f89v2.11` | (pharma-pharma) | The same rare label, similar leaves | Oocephalus | `f89v2.11` is `@Lc` in ZL = a **container**, so the claim is disputed |
| — | f89v1 [1,1] ↔ f102v2 [3,4] | (pharma-pharma) | "same" label, a similar root | Stolfi Notes/040 | unverified |

**[My own quick test](../archiv/EXPERIMENTY_do_2026-10-29.md#taz-rostlina-dvakrat-podoba-se-popisek-slovu-na-herbarove-strance):** for all pairs with a label (5, 6, 7, 9, 10–17, 20–25, 27–29, 31, 32, 38) I looked for the label as a whole word in the text of the paired herbal page (ZL). **0 hits.** The only exact hit (opchor on f13r) belongs to an image that Rene pairs with f13v. So the data do not support a match label = plant name in the herbal text. Bernd (p.19) and Koen came to the same conclusion: "no convincing parallels".

## Best sources

1. `data/ZL3b-n.txt` (the comments "Same plant as") together with nablator's corrections: https://www.voynich.ninja/archive/index.php/thread-4067-5.html
2. Stolfi, the final list with crop coordinates of the BL 2014 scans: https://www.voynich.ninja/archive/index.php/thread-4067-21.html
3. voynich.nu Q15/Q19 (Petersen's numbers and grids, "same plant" vs "similarity"): https://www.voynich.nu/q19/index.html

## Verification of labels on the scans (1 Oct 2026 at night)

Scans of the pharmaceutical folios at a size of up to 15 Mpx (`data/scans/hires/`, downloaded by `scripts/plants/hires.py`; crops `scripts/plants/view.py`). For each pair with a "derived" label I found the fragment by its position in the grid and read the label that stands by it.

![f89v2, labels numbered on the scan](../../images/popisky/f89v2.jpg)

| pair | page | result |
|---|---|---|
| 8 | f89v2 #54 (1,5) | **confirmed**: the upper row has 5 plants and 5 labels from the left `okam`, `darcheor`, `chokaro`, `sheol`, `chokam`; the fifth plant = `chokam` |
| 27 | f89v2 #50 (1,1) | confirmed: `okam` |
| 28 | f89v2 #52 (1,3) | **corrected**: the third plant (red rootlets) has `chokaro`, not `darcheor` (that is the second) |
| 29 | f89v2 #56 (2,2) | confirmed: `dykaran` at a pink root |
| 21, 22 | f89r1 #25, #26 | confirmed: the row `qkol`, `oldam`, `otoldy`, `ararchodaiin` at four plants |
| 23 | f89r1 #28 (2,2) | confirmed: `otorain` |
| 24 | f89r1 #31 (3,2) | confirmed: `[s:r]ydarary` at a root with faces |
| 25 | f89r2 #35 (1,3) | confirmed: `saloiinsheol` at a large tuber |
| 26 | f89r2 #40 (3,1) | **added**: the third row has the labels `sodar`, `cheys`, `cheody`, `oporain`, `okshdchos` at five plants; the first = `sodar` |
| 20 | f88v #22 (3,3) | confirmed: `dararda` |
| 18 | f88r #11 (3,2) | **added**: the third row has two plants, `otor am` and `ofaldo`; the second = `ofaldo` |
| 19 | f88r #8 (2,3) | **added with a caveat**: the second row has 5 labels and 4 plants; the third plant has `sorory` on the right and `okol` above it |
| 30 | f89v1 #64 (1,3) | confirmed: `darshody` |
| 36 | f101v #188 | undetermined (the labels cannot be assigned unambiguously) |
| 1–4 | f102r1 #203, #204; f102r2 #205, #206 | confirmed that these plants have no label |

Image candidates from `plant_matches.md` (26): I went through the montages; apart from the known pair f102r1 → f37v no match that I would consider certain. I am not adding new pairs from images.

[Test with verified labels](../archiv/EXPERIMENTY_do_2026-10-29.md#taz-rostlina-dvakrat-podoba-se-popisek-slovu-na-herbarove-strance): `scripts/plants/label_test.py`, results in `docs/FACTS.md` (I4) and in `docs/archiv/log_08.md`.
