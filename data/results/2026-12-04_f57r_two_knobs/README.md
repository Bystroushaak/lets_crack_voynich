# 2026-12-04 f57r_two_knobs

```toml
name = "f57r_two_knobs"
date = 2026-12-04
what = "The first paragraph of f57r has the pattern (run of `e` + (`o`) + `d`) in 15 words of 41 and all 15 with `o`. Two readings: the paragraph is written as language A, or it is B in which one of two knobs moved (density of the pattern; `o` in the pattern). A view without a verdict: the words of both paragraphs of f57r next to the counts in A and in B, and both shares side by side by quires, hands, pages and paragraphs."
question = "Are the words of the first paragraph of f57r ordinary words of A, or are they almost absent from A and their twins without `o` ordinary words of B? And is the combination of density above 0.25 and `o` above 0.6 the only one in the book?"
measure = "The pattern from `paragraph_common.sign_of` (2026-12-04_odstavec_o). Density = words with the pattern / words. Share of `o` = words with the pattern and with `o` / words with the pattern. Count of a word in A and in B: the whole word (units of the first reading), without f57r. Twin: a word from which the `o` of the last place of the pattern is taken out, or into which it is inserted."
null = "None."
control = "None: nothing is registered and no number becomes a conclusion."
script = "workbench/b0/2026-12-04_knofliky/two_knobs.py (parts show and table); pattern and paragraphs from workbench/b0/2026-12-04_odstavec_o/paragraph_common.py"
commit = "see git log"
verdict = "Without a verdict (view). The sample supports both readings at once and so does not tell them apart: the words of the first paragraph are in A (28 of 41 are more frequent per thousand words in A than in B) and their twins without `o` are common words of B (12 of 15). The combination is not unique: the same is had by the paragraph f88v.15 to .20 in language A (hand 1) and more narrowly f105r.14 to .16 in B (hand 3)."
result = "A 11,321 words, B without f57r 23,092. First paragraph: 41 words, more frequent in A 28, in B 6, nowhere 7; of the 15 words with the pattern more frequent in A 11, in B 1, nowhere 3; twins without `o`: in B 12, nowhere 3, in A none. Second paragraph: 46 words, in A 12, in B 23, nowhere 11. Both shares up (density above 0.25 and `o` above 0.6) out of 40 quires, 107 pages and 242 paragraphs: f57r.1 to .5 (0.37 and 1.00), f88v.15 to .20 (0.30 and 0.93; A), f105r.14 to .16 (0.29 and 0.67). Close under: page f88v (0.19 and 0.88), f102v1.19 to .24 (0.24 and 1.00; A), f87r.1 to .10 (0.18 and 0.92; A), f85r1.11 to .16 (0.16 and 0.60)."
facts = ["I418"]
files = ["show_run.txt", "table_run.txt"]
data_in_git = true
filled = "builder (worktree knofliky_1204), 4 Dec 2026"
```

> !! A view without a verdict. Nothing here is registered, no null, no p. f57r is a page chosen by what it showed.

**Where this comes from.** [`2026-12-04_e_o_d_by_paragraph`](../2026-12-04_e_o_d_by_paragraph/README.md): the first paragraph of f57r (lines 1 to 5) has the pattern in 15 words of 41 and all 15 with `o`, the second (lines 6 to 11) 2 of 17. In B the pattern is in 22.7 % of words and `o` in it 9 %; in A the pattern in 2.8 % of words and `o` in it 89 %. f57r is from ZL.

**Two readings.**

- "Text A": the first paragraph is written as language A, its words are ordinary words of A.
- "B with one knob": two knobs go apart (density of `d` after `e`; `o` after `e`) and on f57r only one moved between the paragraphs. The words of the first paragraph are almost absent from A and their twins without `o` are ordinary words of B.

## (a) Example (`show_run.txt`)

Counts of whole words outside f57r: **A 11,321 words, B 23,092 words**. One occurrence is 0.088 per thousand in A, 0.043 per thousand in B; the same count in both therefore means twice as frequent in A. `[o]` = pattern with `o`, `[-]` = pattern without `o`; the twin is a word with `o` taken out (first paragraph) or inserted (second). Last column: where the word is more frequent per thousand words (twin in brackets).

First paragraph, f57r.1 to .5 (41 words, 15 with the pattern, all 15 with `o`):

```
řádek     slovo             A     B  dvojče            A     B  častější v
f57r.1    poeeockhey        0     0                             nikde
f57r.1    odain             3    12                             B
f57r.1    cheop             0     1                             B
f57r.1    sheody[o]        14    26  shedy             2   420  A (dvojče: B)
f57r.1    shocfhey          0     0                             nikde
f57r.1    dy              123   110                             A
f57r.1    sheep             0     0                             nikde
f57r.1    sheody[o]        14    26  shedy             2   420  A (dvojče: B)
f57r.1    eodam[o]          0     0  edam              0     0  nikde (dvojče: nikde)

f57r.2    daiir             9     5                             A
f57r.2    air               8    49                             B
f57r.2    chety             7    13                             A
f57r.2    cheo             26    41                             A
f57r.2    ckhy             27     6                             A
f57r.2    chockhy          12     6                             A
f57r.2    cheotey           1     0                             A
f57r.2    sh               10     7                             A
f57r.2    kchey            12     8                             A
f57r.2    s               197    99                             A
f57r.2    odaiin           29    28                             A
f57r.2    shey             59   200                             B

f57r.3    qokeeody[o]       3    11  qokeedy           0   306  B (dvojče: B)
f57r.3    cheooky           0     0                             nikde
f57r.3    qokeody[o]       17    13  qokedy            1   275  A (dvojče: B)
f57r.3    sheey            42    97                             B
f57r.3    okeody[o]         7    14  okedy             0   109  A (dvojče: B)
f57r.3    cheody[o]        27    50  chedy             1   490  A (dvojče: B)
f57r.3    cheeody[o]        4     8  cheedy            3    54  A (dvojče: B)
f57r.3    cheekeody[o]      0     0  cheekedy          0     0  nikde (dvojče: nikde)

f57r.4    dchos             1     1                             A
f57r.4    cheocthy          1     2                             A
f57r.4    cheody[o]        27    50  chedy             1   490  A (dvojče: B)
f57r.4    qoteeody[o]       1     2  qoteedy           0    76  A (dvojče: B)
f57r.4    octhody           2     0                             A
f57r.4    okeeody[o]        3     6  okeedy            2   103  A (dvojče: B)
f57r.4    chteody[o]        0     0  chtedy            0     2  nikde (dvojče: B)
f57r.4    cheody[o]        27    50  chedy             1   490  A (dvojče: B)
f57r.4    s               197    99                             A

f57r.5    qokcho            6     4                             A
f57r.5    daiin           498   305                             A
f57r.5    cheeodam[o]       1     0  cheedam           0     0  A (dvojče: nikde)

slova podle toho, kde jsou častější na tisíc: A 28, B 6, nikde 7
slova se znakem: A 11, B 1, nikde 3
jejich dvojčata: A 0, B 12, nikde 3
```

Second paragraph, f57r.6 to .11 (46 words, 17 with the pattern, 2 with `o`):

```
řádek     slovo             A     B  dvojče            A     B  častější v
f57r.6    tcheodal[o]       1     0  tchedal           0     1  A (dvojče: B)
f57r.6    okam              5    23                             B
f57r.6    chckhey           5    31                             B
f57r.6    okchdy            0    16                             B
f57r.6    doctho            0     0                             nikde
f57r.6    opchey            5    21                             B
f57r.6    dy              123   110                             A
f57r.6    kedaiin[-]        0     0  keodaiin          1     2  nikde (dvojče: A)
f57r.6    oforam            0     0                             nikde

f57r.7    daiis             1     1                             A
f57r.7    sheedy[-]         1    79  sheeody           2     1  B (dvojče: A)
f57r.7    qokeedy[-]        0   306  qokeeody          3    11  B (dvojče: B)
f57r.7    chetey            0     3                             B
f57r.7    oteeod[o]         1     0  oteed             0     6  A (dvojče: B)
f57r.7    shekey            1     2                             A
f57r.7    tedy[-]           0    39  teody             3     5  B (dvojče: A)
f57r.7    okaldg            0     0                             nikde

f57r.8    tair              1    10                             B
f57r.8    sheedy[-]         1    79  sheeody           2     1  B (dvojče: A)
f57r.8    ochedy[-]         0     8  ocheody           0     0  B (dvojče: nikde)
f57r.8    ckhhhdy[-]        0     0  ckheeody          1     0  nikde (dvojče: A)
f57r.8    okchy            13    10                             A
f57r.8    chedy[-]          1   490  cheody           27    50  B (dvojče: A)
f57r.8    dal              79   126                             A
f57r.8    qokedam[-]        0     1  qokeodam          0     0  B (dvojče: nikde)

f57r.9    adair             0     0                             nikde
f57r.9    sheeo             1     8                             B
f57r.9    ckhy             27     6                             A
f57r.9    sar              16    50                             B
f57r.9    al               27   184                             B
f57r.9    daiidy            4     3                             A
f57r.9    dcheckhey         0     0                             nikde
f57r.9    daiin           498   305                             A
f57r.9    chedy[-]          1   490  cheody           27    50  B (dvojče: A)
f57r.9    cthedy[-]         1    11  ctheody           6     0  B (dvojče: A)

f57r.10   qoetchey          0     0                             nikde
f57r.10   kedy[-]           0    46  keody             4    14  B (dvojče: B)
f57r.10   shedaiin[-]       1     8  sheodaiin         1     3  B (dvojče: B)
f57r.10   s               197    99                             A
f57r.10   cheos            14    19                             A
f57r.10   ykeos             0     1                             B
f57r.10   qcthhy            0     3                             B
f57r.10   tcfhy             0     0                             nikde

f57r.11   dshedy[-]         0    31  dsheody           1     1  B (dvojče: A)
f57r.11   ctechy            0     0                             nikde
f57r.11   cphedam[-]        0     0  cpheodam          0     0  nikde (dvojče: nikde)

slova podle toho, kde jsou častější na tisíc: A 12, B 23, nikde 11
slova se znakem: A 2, B 12, nikde 3
jejich dvojčata: A 9, B 5, nikde 3
```

**The sentence in words.** The example does not decide: the words of the first paragraph are words that language A has (**28 of 41 are more frequent in A per thousand words than in B**, 6 in B, 7 are nowhere; of the words with the pattern 11 of 15), so the prediction "almost absent from A" does not hold, and at the same time their twins without `o` are the most ordinary words of B (`chedy` 490, `shedy` 420, `qokeedy` 306, `qokedy` 275; 12 of 15), so the second half of the reading "B with one knob" holds. Both readings say the same here in different words.

- Words with the pattern are more frequent in A only narrowly: `cheody` 27 in A is 2.4 per thousand against 50 in B = 2.2 per thousand, `sheody` 1.2 against 1.1; clearly only `qokeody` (1.5 against 0.6). In absolute counts there are more of all those words in B.
- The side of A is held mainly by words WITHOUT the pattern on lines 2 and 4: `ckhy` 27 : 6, `chockhy` 12 : 6, `kchey` 12 : 8, `s` 197 : 99, `daiin` 498 : 305, `octhody` 2 : 0. The second paragraph has them the other way round (`okchdy` 0 : 16, `chckhey` 5 : 31, `al` 27 : 184, `sar` 16 : 50).
- The second paragraph is a mirror: 23 words of 46 more frequent in B, and the twins of its words (with an inserted `o`) are more frequent in A in nine cases.

## (b) Two shares side by side (`table_run.txt`)

Columns: words, with the pattern, density (pattern / words), with `o`, share of `o` (with `o` / pattern).

| language | words | pattern | density | with `o` | share of `o` |
|---|---|---|---|---|---|
| A | 11,321 | 318 | 0.028 | 284 | 0.893 |
| B | 23,179 | 5,264 | 0.227 | 473 | 0.090 |
| no language | 550 | 37 | 0.067 | 25 | 0.676 |

| hand, language | words | pattern | density | with `o` | share of `o` |
|---|---|---|---|---|---|
| 1 A | 10,573 | 302 | 0.029 | 275 | 0.911 |
| 2 B | 10,843 | 2,572 | 0.237 | 100 | 0.039 |
| 3 A | 748 | 16 | 0.021 | 9 | 0.562 |
| 3 B | 10,967 | 2,324 | 0.212 | 280 | 0.120 |
| 3 no language | 45 | 9 | 0.200 | 4 | 0.444 |
| 4 B | 39 | 5 | 0.128 | 0 | 0.000 |
| 4 no language | 505 | 28 | 0.055 | 21 | 0.750 |
| 5 B | 869 | 252 | 0.290 | 76 | 0.302 |
| no hand, B | 461 | 111 | 0.241 | 17 | 0.153 |

| quire, hand, language | words | pattern | density | with `o` | share of `o` |
|---|---|---|---|---|---|
| A, 1 A | 1,533 | 18 | 0.012 | 17 | 0.944 |
| B, 1 A | 1,051 | 5 | 0.005 | 5 | 1.000 |
| C, 1 A | 1,447 | 9 | 0.006 | 9 | 1.000 |
| D, 1 A | 884 | 12 | 0.014 | 9 | 0.750 |
| D, 2 B | 396 | 118 | 0.298 | 15 | 0.127 |
| E, 1 A | 603 | 1 | 0.002 | 1 | 1.000 |
| E, 2 B | 965 | 119 | 0.123 | 5 | 0.042 |
| F, 1 A | 766 | 1 | 0.001 | 1 | 1.000 |
| F, 2 B | 578 | 137 | 0.237 | 17 | 0.124 |
| F, 5 B | 379 | 122 | 0.322 | 23 | 0.189 |
| G, 1 A | 1,095 | 38 | 0.035 | 35 | 0.921 |
| G, 2 B | 422 | 48 | 0.114 | 9 | 0.188 |
| H, 3 A | 748 | 16 | 0.021 | 9 | 0.562 |
| H, 3 no language | 45 | 9 | 0.200 | 4 | 0.444 |
| H, 5 B | 490 | 130 | 0.265 | 53 | 0.408 |
| I, 4 no language | 368 | 28 | 0.076 | 21 | 0.750 |
| J, 4 no language | 137 | 0 | 0.000 | 0 | 0.000 |
| M, 2 B | 6,821 | 1,907 | 0.280 | 1 | 0.001 |
| O, 1 A | 1,387 | 106 | 0.076 | 91 | 0.858 |
| Q, 1 A | 381 | 31 | 0.081 | 31 | 1.000 |
| Q, 3 B | 535 | 73 | 0.136 | 6 | 0.082 |
| S, 1 A | 1,426 | 81 | 0.057 | 76 | 0.938 |
| T, 3 B | 10,432 | 2,251 | 0.216 | 274 | 0.122 |
| T, no hand, B | 461 | 111 | 0.241 | 17 | 0.153 |
| without binding (fold-out folios), 2 B | 1,661 | 243 | 0.146 | 53 | 0.218 |
| without binding, 4 B | 39 | 5 | 0.128 | 0 | 0.000 |

Pages of hand 5:

| page | words | pattern | density | with `o` | share of `o` |
|---|---|---|---|---|---|
| f41r | 97 | 46 | 0.474 | 4 | 0.087 |
| f41v | 65 | 17 | 0.262 | 8 | 0.471 |
| f48r | 89 | 21 | 0.236 | 7 | 0.333 |
| f48v | 128 | 38 | 0.297 | 4 | 0.105 |
| f57r | 87 | 32 | 0.368 | 17 | 0.531 |
| f66r | 289 | 74 | 0.256 | 26 | 0.351 |
| f66v | 114 | 24 | 0.211 | 10 | 0.417 |

Paragraphs of six pages:

| paragraph | words | pattern | density | with `o` | share of `o` |
|---|---|---|---|---|---|
| f41r.1 to .5 | 47 | 16 | 0.340 | 0 | 0.000 |
| f41r.6 to .11 | 50 | 30 | 0.600 | 4 | 0.133 |
| f41v.2 to .8 | 65 | 17 | 0.262 | 8 | 0.471 |
| f48r.1 to .9 | 89 | 21 | 0.236 | 7 | 0.333 |
| f48v.1 to .6 | 73 | 20 | 0.274 | 2 | 0.100 |
| f48v.7 to .11 | 55 | 18 | 0.327 | 2 | 0.111 |
| **f57r.1 to .5** | 41 | 15 | 0.366 | 15 | 1.000 |
| f57r.6 to .11 | 46 | 17 | 0.370 | 2 | 0.118 |
| f66r.50 to .56 | 56 | 21 | 0.375 | 8 | 0.381 |
| f66r.57 to .62 | 56 | 9 | 0.161 | 3 | 0.333 |
| f66r.63 to .66 | 36 | 8 | 0.222 | 2 | 0.250 |
| f66r.67 to .69 | 30 | 5 | 0.167 | 3 | 0.600 |
| f66r.70 to .81 | 111 | 31 | 0.279 | 10 | 0.323 |

On f57r the density is the same in both paragraphs (0.366 and 0.370) and the share of `o` jumps from 1.00 to 0.12: between the paragraphs only one share moved. That both go apart elsewhere too is seen in the quires: quire M (hand 2) has density 0.28 and `o` 0.001; in A `o` holds at 0.86 to 1.00 and the density goes from 0.001 (quire F) to 0.08 (quires O, Q).

**Answer: it is not the only one.** Looked at: 40 quires (by hand and language and whole), 107 pages with at least 100 words and 242 paragraphs with at least 8 patterns.

Both shares up (density above 0.25 and `o` above 0.6):

| place | hand, language, quire | words | pattern | density | with `o` | share of `o` |
|---|---|---|---|---|---|---|
| paragraph f57r.1 to .5 | 5 B, H | 41 | 15 | 0.366 | 15 | 1.000 |
| paragraph f88v.15 to .20 | 1 A, O | 46 | 14 | 0.304 | 13 | 0.929 |
| paragraph f105r.14 to .16 | 3 B, T | 31 | 9 | 0.290 | 6 | 0.667 |

Close under (density above 0.15 and `o` above 0.5):

| place | hand, language, quire | words | pattern | density | with `o` | share of `o` |
|---|---|---|---|---|---|---|
| page f88v | 1 A, O | 131 | 25 | 0.191 | 22 | 0.880 |
| paragraph f102v1.19 to .24 | 1 A, S | 45 | 11 | 0.244 | 11 | 1.000 |
| paragraph f87r.1 to .10 | 1 A, O | 67 | 12 | 0.179 | 11 | 0.917 |
| paragraph f85r1.11 to .16 | 2 B, fold-out folio | 64 | 10 | 0.156 | 6 | 0.600 |

No quire passes even narrowly; of the pages only f88v narrowly. In language B the first paragraph of f57r is the only clean one (15 of 15); f105r.14 to .16 is a mixed paragraph on the edge of both thresholds (6 of 9). The same combination as on f57r lies in language A, in quires O and S (hand 1):

```
f88v.15 až .20, ruka 1, A
    f88v.15    kosholdy qotody opykey oldaiin qoteody[o] yfolaiin oraiin
    f88v.16    ysheod[o] sheo sheody[o] qokeody[o] qoky chees cheody[o] qokeody[o] dal
    f88v.17    qokeey qokeody[o] chor oteody[o] qockhol okol cheedy[-] qokody
    f88v.18    ykeeor chockhy otol cheeol cheody[o] qotody soteol chotam
    f88v.19    odaiin sheo ol qokeey olaiin cheody[o] chocthey oteody[o] dy
    f88v.20    sqokeodaiin[o] cheody[o] oteol cheockhy chody
f102v1.19 až .24, ruka 1, A
    f102v1.19  foidaiin dair or sheol okeeol qoteol oroikhey olkey
    f102v1.20  soiin shey qokeey qoeeol qokeody[o] sheody[o] qoeteey okeey dam
    f102v1.21  qoeeody[o] ychey okeody[o] deody[o] okody cheodaiin[o] cheody[o] ram
    f102v1.22  ykeeody[o] chodaiin qokeos cheol qool chsey oteody[o] okchy
    f102v1.23  ksheody[o] sho qokey sheody[o] qockhey olcheor odain okchody
    f102v1.24  ysaiin ckhey qoor cheol
f105r.14 až .16, ruka 3, B
    f105r.14   kesoar qoeeedy[-] keeody[o] dlls air shckhy oekeody[o] cheody[o] oeey qokeeody[o] sheo lkeey
    f105r.15   lksheey ol r aiin okeedy[-] olkeeody[o] lkaiin okeeol oteeol shod daiin aral
    f105r.16   yteody[o] oteeeos aiin odal oiir okeedy[-] oral
```

## Where it breaks and a new hypothesis

- The reading "B with one knob" breaks on the prediction "the words of the first paragraph are almost absent from A": 11 of 15 words with the pattern are in A more often per thousand words than in B. The reading "text A" breaks on density: A as a whole has the pattern in 2.8 % of words, the first paragraph of f57r in 37 %.
- Both disappear at f88v.15 to .20: a paragraph of language A with density 0.30 and `o` 0.93, and its words with the pattern are the words of the first paragraph of f57r: `qokeody` (3×), `cheody` (4×), `sheody`, `oteody` (2×), `qoteody` against `qokeody`, `cheody` (3×), `sheody` (2×), `okeody`, `qoteeody` on f57r. Seven of the fifteen words with the pattern of the first paragraph of f57r (`sheody` 2×, `qokeody`, `okeody`, `cheody` 3×) stand literally in f88v.15 to .20 or in f102v1.19 to .24.

> ?? Builder's hypothesis (from f88v.15 to .20, only a look): "language" is not one switch, there are (at least) two knobs, and the first paragraph of f57r stands in the same setting as the paragraphs of the end of A in quires O and S (f88v.15 to .20, f102v1.19 to .24, f87r.1 to .10): `o` after a run of `e` switched on as in A, the density of `d` after `e` up as in B. Hand 1 got there from the other side (from A it raised the density: quires O, Q, S have 0.06 to 0.08 against 0.001 to 0.014 in quires A to F), hand 5 on f57r switched `o` on from B. The second paragraph of f57r is then the same text with `o` switched off, not another language.
>
> Test, unchanged by a paragraph further: (1) the surroundings of the words. If f57r.1 to .5 is the same setting as f88v.15 to .20, the words without the pattern should agree too: f88v has around it `chor`, `qockhol`, `okol`, `oteol`, `cheeol`, `chody`, `qotody` (endings `-ol`, `-or`, `-ody` without `e`), f57r.1 to .5 has `ckhy`, `chockhy`, `octhody`, `cheo`, but no `-ol` or `-or`. That is the first place where the hypothesis can break: a third knob (`-ol` / `-or`) that f88v has and f57r does not. (2) The neighbouring paragraphs of f88v (.1 to .14) and f102v1 (.1 to .18): if they have the density of the rest of A and the same `o`, then only the density moved there between paragraphs, that is the second knob alone, mirrored to f57r. (3) Twins: the words of f88v.15 to .20 with `o` taken out (`qokedy`, `chedy`, `shedy`, `otedy`) should be ordinary words of B just as with f57r; `cheedy[-]` on f88v.17 is the only word of the paragraph that does not have `o`.

## Limits

- A view without a verdict; f57r and the thresholds (0.25 and 0.6; 0.15 and 0.5; 100 words; 8 patterns) are from the brief and from what f57r showed.
- Word counts are whole words in the first (canonical) reading; all pages except those with his reading are ZL. "More frequent per thousand" for words with counts 1 : 0 or 1 : 2 weighs nothing (`cheotey`, `dchos`, `cheocthy`, `qoteeody`, `cheeodam`); words with at least 5 occurrences in one of the languages are 27 of 41 in the first paragraph, of them more frequent in A 22.
- The quire is from the ZL page variables; fold-out folios have no binding and are in the row "without binding".
- The paragraphs are those from `box.sources`; a short stretch with `o` inside a long paragraph is lost.

## How to run it

From `data/`, one process, each part a few seconds:

```
cd data
export PYTHONPATH=../scripts:../workbench/b0/2026-12-04_odstavec_o
R=results/2026-12-04_f57r_two_knobs
W=../workbench/b0/2026-12-04_knofliky
~/voynich_venv/bin/python3 $W/two_knobs.py show > $R/show_run.txt
~/voynich_venv/bin/python3 $W/two_knobs.py table > $R/table_run.txt
```

**Files:** `show_run.txt` (both paragraphs of f57r by lines, the word and the twin with counts in A and in B, summary by side), `table_run.txt` (both shares by language, hand, quire, pages of hand 5 and paragraphs of six pages; places where both shares are up or close under, and their lines).
