"""
Resolve all dictionary readings of the f88r.27 nine-word line. Inspect actual neighbours and a fitted key.
"""

from common import write
from pathlib import Path
from common import output
from gate_four import TOP
from gate_four import use
from common import sources
from gate_four import NAMES
from gate_four import FITTED
from gate_letters import OPEN
from gate_four import SELECTED
from gate_letters import SITES
from itertools import pairwise
from collections import Counter
from gate_four import BOCCACCIO
from gate_letters import cipher
from bodies_next import read_tsv
from gate_letters import indices
from gate_letters import process
from aqua_source import reduce_word
from collections import defaultdict

BOOK = "italian_boccaccio_comento_inferno"


def fill(known, x, start):
    abc = [""] * 17
    for i, c in zip(SITES, known, strict=True):
        abc[i - 1] = c
    if abc[start - 1] and abc[start - 1] != x:
        return None
    abc[start - 1] = x
    if len(set(abc) - {""}) != sum(bool(c) for c in abc):
        return None
    spare = iter(sorted(set(NAMES) - set(abc)))
    result = "".join(c or next(spare) for c in abc)
    assert sorted(result) == list(NAMES)
    return result


def nine(vocab):
    _, _, _, six, seven, nine = indices(vocab)
    for forms, _u, _v, _w, all9 in process(vocab):
        if not all9:
            continue
        mnd, long, *heads = forms
        a, n, t, _, d = long
        m = mnd[0]
        for lb in sorted(six[m]):
            for o in sorted(seven[n]):
                for ug in sorted(nine[n + d]):
                    stem = t + n + d + m + a + lb + o + ug
                    if len(set(stem)) != len(stem):
                        continue
                    for head in heads:
                        for start in OPEN:
                            key = fill(stem, head[0], start)
                            if key is None:
                                continue
                            reading = cipher(key, start)
                            assert all(s in vocab for s in reading)
                            top = next(j for j in range(start, 69, 17) if TOP[j - 1] == "qo")
                            assert use(" ".join(reading), top, names=key) == (SELECTED, 18)
                            yield reading, key, top
                            break


def run(folder: Path):
    assert use(FITTED, 11, names=BOCCACCIO) == (SELECTED, 18)
    assert use(SELECTED, 11, True, BOCCACCIO) == (FITTED, 18)
    assert use("muoue due uolte", 18, names=BOCCACCIO) == ("qokol qokol oktal", 18)
    books = [
        r
        for r in read_tsv(folder / "gate_letters.tsv")
        if r["sample"] == "ordered" and r["book"] != "pooled" and int(r["nine"])
    ]
    assert len(books) == 9
    readings = []
    proofs = []
    sites = []
    for b in books:
        name = b["book"]
        raw = [w for row in sources.corpora.words(name.split("_")[0], tokenizer="model", only=name) for w in row]
        forms = {w: reduce_word(w) for w in set(raw)}
        words = [forms[w] for w in raw]
        counts = Counter(words)
        original = defaultdict(Counter)
        pairs = Counter(pairwise(words))
        for w, c in zip(raw, words, strict=True):
            original[c][w] += 1
        found = set()
        prefixes = set()
        for row, key, start in nine(counts):
            if row in found:
                continue
            prefixes.add(row[1:3])
            found.add(row)
            adjacent = [pairs[a, b] for a, b in pairwise(row)]
            readings.append(
                {
                    "book": name,
                    "start": start,
                    "key": key,
                    "line": " ".join(row),
                    "original": " ".join(original[w].most_common(1)[0][0] for w in row),
                    "counts": " ".join(str(counts[w]) for w in row),
                    "near": " ".join(map(str, adjacent)),
                    "neighbours": sum(x > 0 for x in adjacent),
                }
            )
        assert len(prefixes) == int(b["nine"])
        if name != BOOK:
            continue
        assert tuple(FITTED.split()) in found
        for w in dict.fromkeys(FITTED.split()):
            proofs.append(
                {
                    "slot_word": w,
                    "total": counts[w],
                    "origins": " ".join(f"{r}={v}" for r, v in original[w].most_common()),
                }
            )
        for i in range(len(words) - 2):
            if words[i : i + 2] == ["muoue", "due"]:
                sites.append(
                    {
                        "book": name,
                        "offset0": i,
                        "near": " ".join(raw[i - 3 : i + 8]),
                        "actual": " ".join(words[i : i + 3]),
                    }
                )
        assert pairs["doue", "due"] == pairs["due", "muoue"] == pairs["due", "due"] == 0 and pairs["muoue", "due"] == 1
    assert len(sites) == 1 and sites[0]["actual"] == "muoue due uolte"
    print("Nine words", len(readings), "best adjacent", max(t["neighbours"] for t in readings))
    print("Examples", sites)
    write(folder / "gate_nine.tsv", readings)
    write(folder / "gate_boccaccio.tsv", proofs)
    write(folder / "gate_volte.tsv", sites)


if __name__ == "__main__":
    run(output(__doc__))
