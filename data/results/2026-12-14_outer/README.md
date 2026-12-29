# I507. Can an added reading of one outer item explain ir? (exploratory, post hoc after I506)

```toml
name = "outer"
date = 2026-12-14
family = "astra"
what = "Allow the tail or the full outer item daiir and move that option around the wheel"
question = "Does the recorded position predict the ir cases better than other positions?"
measure = "Dictionary ceiling and connected coverage on 161 stretches, ranks of the recorded position, results on the remaining panel."
null = "Place just the additional reading at each of 68 positions and repeat on the paired group shuffles."
control = "Recheck the drawn position with the earlier Python path solver across all 2,460 original stretches."
script = "data/results/2026-12-14_outer/read_tail.py"
scripts = ["data/results/2026-12-14_outer/read_tail.py", "data/results/2026-12-14_outer/verify_outer.py"]
commit = "b54ff600"
verdict = "no"
result = "At the drawn position the literal tail restores 21 stretches at either offset pair and ranks 50th and 56th. Variable i restores 137 and 146 but the shuffled counts are 139 and 148."
facts = ["I507"]
files = ["examples.tsv", "outer_run.txt", "positions.tsv", "verify_outer_run.txt"]
data_in_git = true
filled = "14 Dec 2026"
```

**The recorded position has no advantage in this test.** On the [annotated f57v image](../../f57v_ruler.png), look along the lower right outer arc between `y` and `otey`. The [project glyph table](../../../scripts/box/sources/data/f57v_glyph_angles.tsv#L82-L86) records ring 1 item 24 as `daiir`. The project UNIT cut gives `d | aiir` at spoke 29, counting from zero. The [I506 reader](../2026-12-14_intersection/README.md) takes the head `d`. I left that reading available throughout. The added option is a hypothesis about use of the item. The transcription stays unchanged.

The [criteria](criteria.md) were committed at `f8144ac7`. Keep the 161 stretches whose only minimal blocker type is `ir`. Try either the tail `aiir` or the whole item `daiir` as an extra outer head. A move still reads the appropriate inner piece and updates both pointers as before. In a separate variant let just the extra head have one, two or three i characters. Move this option alone to each of the 68 spokes. Test the same stretches with groups shuffled as in I505. Selection on the original makes this comparison descriptive.

| Extra head | Offsets | Original | Rank | Shuffled | Rank | Rank of difference |
|---|---|---:|---:|---:|---:|---:|
| `aiir` | (13,32) | 21 | 50 | 22 | 47 | 36 |
| `aiir` | (15,52) | 21 | 56 | 25 | 57 | 61 |
| `daiir` | (13,32) | 5 | 45 | 7 | 1 | 45 |
| `daiir` | (15,52) | 5 | 55 | 7 | 1 | 55 |
| Variable tail | (13,32) | 137 | 51 | 139 | 51 | 45 |
| Variable tail | (15,52) | 146 | 59 | 148 | 62 | 39 |
| Variable whole | (13,32) | 32 | 55 | 41 | 52 | 52 |
| Variable whole | (15,52) | 35 | 56 | 40 | 61 | 4 |

Rank is one plus the number of placements strictly better. See [all placements](positions.tsv) and [ties and verification](verify_outer_run.txt). The two shuffled first ranks for the literal whole item involve 67 and 68 ties. The requirement for unique wins with the literal tail fails.

Without pointer continuity and with free offsets the placement is irrelevant. Moving the extra head through all positions at one fixed pair enumerates every possible state and advance. All 68 positions tie under that relaxation. The [dictionary ceilings](outer_run.txt) for original and shuffled are 26 and 26 with the literal tail, 161 and 161 with variable length, 7 and 7 with the whole literal item, and 40 and 46 with the variable whole item.

## Where the gain comes from

The following breakdown and full-panel check were added after seeing the counts. The 26 stretches with only `aiir` include f18v.5.1. Of these, 21 pass at each offset pair under the literal tail and the same counts pass under variable length. The 122 with only `air` include f7v.6.1. Literal coverage there is zero, rising to 106 and 115. The remaining 13 contain both, as on f34v.5.1, and rise from zero to ten at either pair. See [per-stretch decisions](examples.tsv). No occurrence ends in `iiir` here. This test cannot determine how a writer would choose a length.

At the recorded spoke none of the four rules restores any of the other 1,553 failures. All 721 earlier successes at (13,32) and 746 at (15,52) remain possible. This echoes [I224](../../../docs/archiv/EXPERIMENTY_do_2026-10-29.md#ktere-pouziti-kola-vyrobi-strankovy-pocet-e-a-i-i224), which found a related length constraint before n. The numerical gain comes from allowing a common spelling. The location of this particular item fails to predict its use.

## Reproduction

From the repository root in the project environment.

```bash
cd data
D="$PWD/results/2026-12-14_outer"
Z="$PWD/results/2026-12-13_astra"
export PYTHONPATH="$PWD/results/2026-12-14_intersection:$PWD/results/2026-12-14_forcing:$PWD/results/2026-12-14_anchors:$PWD/results/2026-12-14_double:$PWD/results/2026-12-14_outgoing:$PWD/results/2026-12-14_length:$PWD/results/2026-12-14_cutstep:$PWD/results/2026-12-14_estep:$PWD/results/2026-12-14_clear:$PWD/results/2026-12-14_classes:$PWD/results/2026-12-14_qoty:$PWD/results/2026-12-14_join:$PWD/results/2026-12-14_echo:$PWD/results/2026-12-14_epicycle:$Z/2026-12-13_delta:$Z/2026-12-13_phase:$Z/2026-12-13_motion:$PWD/../scripts"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
W=$(mktemp -d)
echo "Output directory $W"
python3 "$D/read_tail.py" "$W" > "$W/outer_run.txt"
python3 "$D/verify_outer.py" "$W" > "$W/verify_outer_run.txt"
for path in "$D"/*_run.txt "$D"/*.tsv; do cmp "$path" "$W/${path##*/}"; done
```
