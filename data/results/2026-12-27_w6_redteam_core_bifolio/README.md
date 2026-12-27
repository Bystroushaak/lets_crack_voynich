# Independent red-team recomputation of I686 (core at stops) and I681 (bifolio/leaf likeness) (W6.REDTEAM.03)

```toml
datum = "2026-12-27"
jmeno = "w6_redteam_core_bifolio"
rodina = ""
co = "Independent clean recomputation over box.sources (REVA, ZL, IT) of fact I686 (core loss at line end, line start, paragraph end, drawings; q loss at paragraph end) and fact I681 (same-bifolio and same-leaf likeness of ten page knobs), each with planted controls and a structure-preserving null, plus a check against the quoted numbers."
otazka = "Do I686 (core = gallows or bench lost at the stops of writing; q lost at paragraph end among cored words) and I681 (pages of one sheet more alike than section and hand explain; leaf sides more alike than facing pages) reproduce independently under planted and shuffled controls?"
mira = "I686: share of words containing a gallows or bench (plain core pattern, as in the fact) at each stop vs same-length words dealt from inside lines (global and same page), 400 draws; conditional q|cored and e|cored shares. I681: cosine similarity of ten z-scored, within-(Section,Hand) residualised page knobs; same-leaf (r-v) minus facing-page (v-r), and same-bifolio minus different-bifolio pairs (same Q/H/I, different leaf, page-index gap >= 2; quires M,T gap >= 6); 1000 label permutations."
nula = "I686: binomial same-length deals from inside lines (global and same page), 400 draws. I681: adjacent-pair shuffle for leaf-vs-facing and leaf-to-bifolio label shuffle inside each quire for the bifolio contrast, 1000 draws."
kontrola = "I686: planted half-core-left-out gives mean z -25.1 (range -28.0..-21.3) and unmodified same-length draw mean z +0.2 (range -1.4..+3.1); gate PASS. I681: bifolio plant d +0.665 (p 0.003), leaf plant leaf gap +0.871 (p 0.003), no-bifolio null d -0.047 [-0.095,+0.024] with p_bif 0.394 - strict pre-registered |d|<0.05 tolerance FAILS on 2 of 3 null reps (d -0.070, -0.095; their permutation p is 0.385 and 0.724), so the I681 gate is FAIL under the written rule."
skript = "data/results/2026-12-27_w6_redteam_core_bifolio/redteam_core_bifolio.py"
verdikt = "partly"
vysledek = "I686 reproduces: ZL B last-in-line 54.3 % vs 66.8 +- 0.8 (z -15.7, fact 54.5/-16.0), first 66.1 % vs 79.2 +- 0.7 (z -19.4), last-in-paragraph 74.9 % vs 84.3 +- 1.5 (z -6.2), A last 54.3 % vs 70.6 (z -16.4), all 8 headline z checks pass and 6 of 8 quoted shares match within 1.0 pp (two IT shares differ by 1.1 and 1.8 pp); I681 d matches the fact (+0.212 ZL B, +0.229 IT B, +0.197 ZL A, +0.196 IT A) and the B leaf-facing gap matches (+0.335 vs +0.128, p 0.026), but the strict I681 control gate failed on the null tolerance and the A leaf gap is not significant (p 0.149)."
fakta = []
skripty = ["data/results/2026-12-27_w6_redteam_core_bifolio/redteam_core_bifolio.py"]
soubory = ["data/results/2026-12-27_w6_redteam_core_bifolio/run.txt"]
data_v_gitu = true
vyplneno = "27 Dec 2026"
```

Brick: `W6.REDTEAM.03` (parent `W6.CONTROL.01`), owner `subagent-w6-rt03`; commit `a90339c6`.
Audited facts: **I686** (state ✔) and **I681** (state ⚠). Fact codes are assigned on the repository side; `fakta` is left empty.

Output `run.txt` sha256 `93fe22d7a3f5cbb205aa4655b260baba151726b25d7d21338a4b24f7baa6a7a8`;
script sha256 `33d513be2e9acc6b84668e3cc1c4dbe906a3a9e8dcf7dbe1fee57fdabb6cdd76`.
The run is deterministic: two executions gave byte-identical output (seed 20261227; ~17 s).

## Command

```
cd data && PYTHONPATH=../scripts ../.venv/bin/python3 results/2026-12-27_w6_redteam_core_bifolio/redteam_core_bifolio.py > results/2026-12-27_w6_redteam_core_bifolio/run.txt
# equivalent from the repository root:
PYTHONPATH=scripts .venv/bin/python3 data/results/2026-12-27_w6_redteam_core_bifolio/redteam_core_bifolio.py
```

## What was done

- All text comes from `box.sources` (`sources.pages(reading=...)`: default REVA, `zl`, `it`; `kind="P"`).
  The codicology tags `$Q` (quire), `$B` (bifolio), `$I` (section), `$H` (hand) are read only from the
  `<$...> <!...>` header lines of `box.sources.paths.ZL`; no transliteration is read from that file.
- I686 population is the one written in the fact: lines of >= 4 words not cut at drawings; last-in-line =
  last word of a line that is not the last line of its paragraph; last-in-paragraph = last word of the last
  line; first-in-line = first word of a line that is not the first line of its paragraph; before/after a
  drawing = words on each side of a drawing inside a line; last-but-one = penultimate word of a line.
  Core = plain EVA pattern `(?:c[ktpf]h|[cs]h|[ktpf])+` (gallows or bench), the definition of the fact;
  W7.SOURCES.01 separately reports the wheel-alphabet unit variant gives identical numbers.
- I681 uses ten page knobs (ee, q-start, aiin/ain-end, edy-end, k/(k+t), o-start, sh/(sh+ch), mean length,
  y-end, ol), residualised within (I, H), z-scored per corpus, cosine similarity between pages; only pages
  with >= 30 tokens (B) or >= 20 (A) enter. Permutations: adjacent-pair shuffle for leaf vs facing;
  leaf-to-bifolio assignment shuffle inside each quire for the bifolio contrast. Results are printed with
  two seeds (20261227+3 and 20261227+99).

## Results

### I686 (controls: PASS)

Control (ZL B, 20 plants x 400 draws): half-core-left-out plant mean z **-25.1** (range -28.0..-21.3), mean
changed share 0.33; unmodified same-length deal mean z **+0.2** (range -1.4..+3.1).

Headline checks (the 8 pre-registered for the verdict; fact values in parentheses):

| reading, language, place | n | observed % | same-length % +- sd | z | fact share / z | delta |
|---|---:|---:|---:|---:|---:|---:|
| ZL B last in line | 1966 | 54.32 | 66.8 +- 0.8 | -15.7 | 54.5 / -16.0 | -0.18 pp |
| ZL B first in line | 1933 | 66.06 | 79.2 +- 0.7 | -19.4 | 66.2 / -18.3 | -0.14 pp |
| ZL B last in paragraph | 447 | 74.94 | 84.3 +- 1.5 | -6.2 | 74.9 / -6.3 | +0.04 pp |
| ZL A last in line | 1270 | 54.33 | 70.6 +- 1.0 | -16.4 | 54.5 / -17.2 | -0.17 pp |
| IT B last in line | 1948 | 53.39 | 65.4 +- 0.8 | -15.0 | 54.5 / -16.0 | -1.11 pp |
| IT B first in line | 1914 | 67.97 | 80.9 +- 0.7 | -18.5 | 66.2 / -18.3 | +1.77 pp |
| IT B last in paragraph | 457 | 74.18 | 83.1 +- 1.5 | -6.0 | 74.9 / -6.3 | -0.72 pp |
| IT A last in line | 1248 | 53.53 | 69.7 +- 1.0 | -15.9 | 54.5 / -17.2 | -0.97 pp |

Other places (REVA/remotefox and ZL agree to 0.2 pp; `reach` is out of 400 draws):
- ZL A first in line 72.14 vs 77.2 +- 1.1, z -4.7 (fact 71.9 / -5.8); ZL A last in paragraph 56.96 vs
  78.0 +- 3.0, z -6.9 (fact 57.0 / -7.9).
- ZL B before a drawing 56.36 vs 61.3 +- 2.2, z -2.2 (fact 56.4 / -2.0); after a drawing 76.36 vs
  76.4 +- 2.1, z 0.0 (fact 76.4); last-but-one 75.03 vs 76.8 +- 0.7, z -2.5 (fact 75.0 / -2.6).
- ZL A before a drawing 58.24 vs 65.2 +- 1.7, z -4.2 (fact 58.5 / -4.5); after a drawing 68.20 vs
  75.0 +- 1.6, z -4.4 (fact 68.1 / -4.9); last-but-one 70.31 vs 74.1 +- 1.0, z -3.8.
- All stop shares sit at reach 400/400 (394/400 for ZL B before a drawing, 197/400 for B after a drawing).
- Conditional q among cored words: ZL B paragraph end 7.2 % vs 23.1 +- 2.1, z -7.5 (n=335; fact 6.7 vs
  22.0, -7.6); ZL A paragraph end 5.6 vs 13.1 +- 3.3, z -2.3 (n=90; fact 5.7 vs 14.5, -3.1); ZL B last
  in line 20.0 vs 21.7 +- 1.2, z -1.5 (no effect, as the fact says); ZL B after a drawing 9.5 vs
  21.5 +- 2.9, z -4.1; ZL B first in line 19.3 vs 26.4, z -6.0.
- Conditional e among cored words: ZL B last in line 36.2 vs 56.8 +- 1.3, z -16.2 (fact 35.8 vs 54.4,
  -14.7); ZL A 19.9 vs 36.2 +- 1.7, z -9.7; ZL B before a drawing 32.3 vs 52.8 +- 4.0, z -5.1; ZL B
  last-but-one 52.8 vs 58.3 +- 1.3, z -4.4; ZL B first in line 67.8 vs 61.6 +- 1.5, z +4.6 (fact 67.6
  vs 60.5, +6.2).

Strict pre-registered rule: gate PASS, z <= -4 on **8/8** checks, quoted share within 1.0 pp on **6/8**
(two IT shares miss, by 1.11 and 1.77 pp). The hypothesis direction and strength reproduce in all three
readings; the quoted IT shares are slightly off (the fact's IT z for first-in-line is -17.5/-20.0 against
our -18.5/-18.9).

### I681 (controls: strict gate FAIL, see below)

Control gate (synthetic page vectors on the real B codicology, 3 reps x 300 perms):
- no-bifolio null (section+leaf+noise): d **-0.047** [-0.095,+0.024], p_bif 0.394; per rep d -0.070
  (p 0.385), -0.095 (p 0.724), +0.024 (p 0.073); leaf gap +0.373 (p_leaf 0.006). Two reps exceed the
  pre-registered |d| < 0.05 tolerance, so **the strict gate is FAIL**; the permutation p of the null is not
  small (all > 0.05).
- bifolio plant: d **+0.665** [+0.629,+0.700], p_bif 0.003 (passes).
- leaf plant: leaf gap **+0.871**, p_leaf 0.003; d -0.113, p_bif 0.493 (passes).

Manuscript (1000 permutations; first seed / fresh seed for p):

| corpus | pages | leaf cos | facing cos | leaf gap | p_leaf | d_bif | p_bif | pairs same/diff | d_MT (|i-j|>=6) | p_MT |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ZL B | 83 | +0.335 | +0.128 | +0.207 | 0.026 / 0.037 | +0.212 | 0.016 / 0.018 | 68/343 | +0.254 | 0.051 |
| ZL A | 114 | +0.212 | +0.127 | +0.085 | 0.149 / 0.142 | +0.197 | 0.001 / 0.001 | 105/372 | n/a (no pairs) | n/a |
| IT B | 82 | +0.317 | +0.103 | +0.214 | 0.014 / 0.035 | +0.229 | 0.008 / 0.006 | 67/343 | +0.254 | 0.039 |
| IT A | 114 | +0.200 | +0.113 | +0.087 | 0.139 / 0.135 | +0.196 | 0.001 / 0.001 | 105/372 | n/a (no pairs) | n/a |

- Bifolio likeness d matches the quoted fact (+0.21 / +0.23 in B, +0.20 in A) in ZL and IT, p <= 0.016.
- Leaf vs facing: B matches the quoted +0.335 vs +0.128 with a positive gap in ZL and IT (p 0.014-0.037);
  in A the gap is +0.085 and not significant (p 0.14-0.15) in both readings. The M,T distance-matched
  contrast is defined only in B (+0.254, p 0.051, borderline); in A there are no same-(I,H) M/T pairs at
  page-index distance >= 6, so the printed `nan` is correct (earlier `0.001` was a sentinel bug, fixed).

## Verdict: partly

- **I686: reproduced.** All 8 headline z checks pass (z -6.0 to -19.4), ZL/REVA shares match the fact
  within 0.3 pp, IT shares within 1.8 pp; controls pass. This independently confirms I686 under
  `box.sources` in REVA, ZL and IT.
- **I681: descriptive numbers match, but strict control gate failed.** The fact's d (+0.21/+0.23/+0.20) and
  B leaf-facing gap (+0.335 vs +0.128) reproduce; the A leaf gap does not reach significance; and the
  pre-registered null tolerance |d| < 0.05 failed on 2 of 3 synthetic null reps (although the permutation
  p of those reps is 0.39 and 0.72, and the mean d is -0.047). Under the rule "a result whose control failed
  is void", I681 remains a lab measurement with a weak state (⚠), not an independently confirmed finding.

## What would show this was done wrong

- A different population definition (e.g. lines >= 3 words as in I685, or splitting at drawings, or
  counting `part` differently) would change the counts by a few words; the fact itself says I685 and I686
  use two different line populations (1976 vs 1966 B words).
- The I681 null shuffles leaves to bifolia inside a quire and cannot remove a course symmetric about the
  middle of the quire (the same reservation as I408-I410 and the lab README); the physical "written by
  unfolded bifolio" claim is not tested, only page likeness.
- I681 tags are read from header lines of ZL only; if an IT-specific codicology differs, IT results inherit
  ZL tags. The script checks fresh-seed p-values; two seeds agree.
- A bug in the first draft (Python `random.Random` passed to a numpy binomial; sentinel p_MT when no pairs)
  was found and fixed before the recorded run; the recorded output hash is stable across two runs.
