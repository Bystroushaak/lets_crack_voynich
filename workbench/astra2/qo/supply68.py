"""Check the required repeated plaintext in the four-home card against every reference."""

import numpy as np
from common import write
from four_homes import X
from four_homes import Y
from common import output
from common import latin17
from common import sources
from bodies_next import show
from four_homes import PAPER
from collections import Counter
from patterns import references
from four_homes import admissible


def hits(text, pattern):
    data = np.frombuffer(text, dtype=np.uint8)
    n = len(text) - len(pattern) + 1
    ok = np.ones(n, dtype=bool)
    first = {}
    for i, c in enumerate(pattern):
        if c in first:
            j = first[c]
            ok &= data[i : i + n] == data[j : j + n]
        else:
            first[c] = i
    loc = np.flatnonzero(ok)
    idx = np.array(list(first.values()))
    raw = data[loc[:, None] + idx[None, :]]
    good = np.all(np.diff(np.sort(raw, axis=1), axis=1) > 0, axis=1)
    return [(int(i), show(text[i : i + len(pattern)])) for i in loc[good]]


SEQ = {
    "YY": Y * 2,
    "YYY": Y * 3,
    "YXY": Y + X + Y,
    "YYX": Y + Y + X,
    "XXYYX": X * 2 + Y * 2 + X,
    "line": X * 2 + Y * 2 + X + "ldy",
}
JAC = "italian_jacopone_da_todi_laude_1490"
SAC = "italian_sacchetti_trecentonovelle"
RAW = {JAC: (112147, 152168), SAC: (123724, 252563)}
SEED = 1087568


def canon(w):
    names = {}
    return tuple(names.setdefault(c, len(names)) for c in w)


def check():
    rng = np.random.default_rng(SEED)
    text = rng.integers(0, 8, size=300, dtype=np.uint8).tobytes()
    for pattern in ("demrdem", "demrdemrdem", "demramrdem", "demrdemram", "adca", "ooo", "cu", "xyxyxy", "abcde"):
        seq = bytes("abcdefghilmnorstu".index(c) for c in pattern.replace("x", "a").replace("y", "b"))
        data = text[:30] + seq + text[30:230] + seq + text[230:]
        expected = [
            (i, show(data[i : i + len(pattern)]))
            for i in range(len(data) - len(pattern) + 1)
            if canon(data[i : i + len(pattern)]) == canon(pattern)
        ]
        assert hits(data, pattern) == expected
        assert (30, show(seq)) in expected
        assert hits(bytes([4]) * 30, "demrdem") == []


def words():
    for book, positions in RAW.items():
        n = 0
        for line in sources.corpora.words("italian", tokenizer="model", only=book):
            for word in line:
                data = show(bytes(latin17.fold(word)))
                if min(abs(n - s - 5) for s in positions) < 18:
                    yield {"book": book, "at": n, "word": word, "letters": data}
                n += len(data)
            if n > max(positions) + 30:
                break


def patterns():
    for name, w in SEQ.items():
        versions = Counter(m[1:] for s, (m, last) in admissible(w, PAPER))
        assert sum(versions.values()) == 66
        if name in ("YY", "YYY", "YXY"):
            assert len(versions) == 1
        for pattern, count in versions.items():
            yield {"test": name, "pattern": pattern, "starts": count}


def analyze(text, book, trials, control, rows, examples):
    group = {}
    for info in trials:
        pattern = info["pattern"]
        label = info["test"]
        found = hits(text, pattern)
        freq = Counter(word for i, word in found)
        top = max(freq.values(), default=0)
        rows.append(
            {
                "book": book,
                "control": control,
                "test": label,
                "pattern": pattern,
                "hits": len(found),
                "literal": freq[pattern],
                "maximum": top,
            }
        )
        if not control and label in ("YYY", "YXY"):
            for i, word in found:
                examples.append({"book": book, "test": label, "at": i, "word": word, "first_four": word[:4]})
        if label in ("YYY", "YXY", "YY"):
            group[label] = freq
    same = {w[:4] for w in group["YYY"]} & {w[:4] for w in group["YXY"]}
    return {
        "control": control,
        "book": book,
        "first": len(group["YYY"]),
        "second": len(group["YXY"]),
        "common": len(same),
        "common_names": " ".join(sorted(same)),
        "pairs": max((group["YY"][w[:7]] for w in group["YYY"]), default=0),
    }


def run(directory):
    check()
    trials = list(patterns())
    write(directory / "supply_patterns.tsv", trials)
    rng = np.random.default_rng(SEED)
    rows = []
    examples = []
    overlap = []
    for book, text in references():
        overlap.append(analyze(text, book, trials, 0, rows, examples))
        shuffle = rng.permutation(np.frombuffer(text, dtype=np.uint8)).tobytes()
        overlap.append(analyze(shuffle, book, trials, 1, rows, examples))
    assert len(overlap) == 86
    assert {v["book"] for v in examples if v["test"] == "YYY"} == set(RAW)
    assert not any(v["common"] for v in overlap if not v["control"])
    raw = list(words())
    by_position = {(r["book"], r["at"] + i): c for r in raw for i, c in enumerate(r["letters"])}
    for row in examples:
        if row["test"] == "YYY":
            assert "".join(by_position[row["book"], row["at"] + i] for i in range(11)) == row["word"]
    assert {r["at"] for r in raw if r["word"] == "vale"} == {p + d for p in RAW[JAC] for d in (0, 4, 8)}
    write(directory / "supply68.tsv", rows)
    write(directory / "supply_hits.tsv", examples)
    write(directory / "supply_joint.tsv", overlap)
    write(directory / "supply_words.tsv", raw)
    for name in SEQ:
        for i in (0, 1):
            section = [r for r in rows if r["control"] == i and r["test"] == name]
            print(
                name,
                i,
                sum(v["hits"] for v in section),
                sum(v["literal"] for v in section),
                len({v["book"] for v in section if v["hits"]}),
                max(v["maximum"] for v in section),
            )
    print("Largest count of pairs with any triple", max(v["pairs"] for v in overlap if not v["control"]))


if __name__ == "__main__":
    run(output(__doc__))
