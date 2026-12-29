# Explorer word links are not native label text

```toml
date = 2026-12-16
name = "explorer_projection"
family = ""
what = "External report: label, circular and radial tokens dropped by the SSR Explorer v1.3.1 word projection."
question = "Can words linked to the ZL3b spine in SSR Explorer stand in for the native IVTFF text?"
measure = "Native parsed L/C/R tokens vs. linked words per edition, at keys shared with the ZL spine; label-minus-prose q-initial frequency on 36 IT page sides."
null = ""
control = "Ordered-subsequence check of retained words; pinned SHA-256 of ZL3b-n, IT2a-n and RF1b-er."
script = ""
verdict = "exploratory"
result = "IT2a loses 91 of 1,045 label, 239 of 2,029 circular and 27 of 353 radial tokens in the projection; use native IVTFF text for text statistics."
facts = []
```

SSR Explorer v1.3.1 links words from other editions to a ZL3b word spine. A blank link can mean that the word boundaries did not align, even when the other edition contains a reading. Use the native IVTFF line for text statistics and the linked word fields for geometry. Do not treat an unlinked reading as missing text or missing ink.

## Reproduction: f100v.5

- ZL3b: `soleesos`; Takahashi (IT2a): `sol.eesos`. Removing the separator gives the same sign string.
- The Explorer IT projection is blank at this label. The [Yale crop](https://collections.library.yale.edu/iiif/2/1006249/880,1265,305,150/full/0/default.jpg) shows writing at the locus. The crop does not establish which boundary is correct.

## Audit counts

Join the raw sources to the Explorer ZL spine on exact (folio/panel ID, locus number, IVTFF locator). For each native line of class L (labels), C (circular) or R (radial), count native parsed word tokens and compare with the linked words in native order. Counts below include parsed uncertain tokens and include only keys present in both the raw edition and ZL spine. They exclude 159 ZL-spine loci with no native Takahashi record (149 on the Rosettes panel). This is a token count, not a claim about the number of missing labels or independent witnesses.

| Edition | Label words L | Circular C | Radial R |
| --- | ---: | ---: | ---: |
| ZL3b | 1,199 → 1,199 | 2,398 → 2,398 | 354 → 354 |
| Takahashi IT2a | 1,045 → 954 (−91) | 2,029 → 1,790 (−239) | 353 → 326 (−27) |
| Reference RF1b | 1,179 → 1,130 (−49) | 2,343 → 2,158 (−185) | 344 → 329 (−15) |

Across L/C/R, 45 native-present IT loci were entirely unlinked (43 labels, one circular and one radial), and another 82 were partly linked. All retained words were an ordered subsequence of the native tokens. RF is a composite reference, not an independent third reading.

This matters for corpus statistics: on the 36 IT page sides with both label and prose controls, using lowercase words only, the label-minus-prose q-initial frequency changed from −19.084 to −19.849 percentage points when using projected data instead of the native text. This is a descriptive paired-panel check, not a claim that the projection changes the sign of the contrast.

Use native words for text-only analyses. If a statistic needs geometry, report the linkable subset and its coverage separately. This note changes neither the viewer projection nor any transcription or box.

Sources: [IVTFF transcriptions](https://www.voynich.nu/transcr.html), [IVTFF format](https://www.voynich.nu/software/ivtt/IVTFF_format.pdf), and SSR Explorer v1.3.1. Pinned native SHA-256: ZL3b-n bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc; IT2a-n 7f27a8b0feed8f6de0a99900df6bf912dd1d295c38e5f830bac8b41c3f536fb5; RF1b-er eb857a1f353b18983fbc25b954e1bbce227a26d99cefabfda9206ff9b57644d2.
