"""
Find the nearest occurrences to the short f66r.54 demonstration after renaming every input.
"""

import numpy as np
from read54 import ABC
from read54 import ROW
from common import write
from read54 import SHORT
from short54 import LINE
from short54 import SEED
from common import output
from supply68 import hits
from check54 import CHOSEN
from check54 import TARGET
from common import latin17
from common import sources
from bodies_next import show
from patterns import references

ITALIAN = "italian_anonimo_romano_cronica"


def spelling(book, location):
    position = 0
    lang = book.split("_")[0]
    for line in sources.corpora.words(lang, tokenizer="model", only=book):
        for word in line:
            letters = show(bytes(latin17.fold(word)))
            if location - 18 <= position <= location + 34:
                yield {"book": book, "origin": location, "at": position, "word": word, "letters": letters}
            position += len(letters)
        if position > location + 34:
            break


def alignment(label, text):
    names = {}
    for i, (a, b) in enumerate(zip(label, text, strict=True)):
        if a in names and names[a] != b or a not in names and b in names.values():
            break
        names[a] = b
    else:
        i = len(label)
    extras = iter(sorted(set(ABC) - set(names.values())))
    selected = "".join(names[c] if c in names else next(extras) for c in ABC)
    return i, selected


def run(folder):
    label = SHORT.decode(ROW)[0]
    assert label[4:14] == "tlgritlgr i".replace(" ", "")
    tests = {"twice": (4, 14), "free": (1, 14), "four": (0, 14), "five": (0, 15), "six": (0, 18), "whole": (0, 26)}
    rows = []
    samples = []
    words = []
    rng = np.random.default_rng(SEED + 1)
    for book, data in references():
        mixed = rng.permutation(np.frombuffer(data, dtype=np.uint8)).tobytes()
        for source, b in (("ordered", data), ("shuffled", mixed)):
            points = {k: hits(b, label[a:g]) for k, (a, g) in tests.items()}
            rows.append(dict(book=book, sample=source, n=len(data), **{k: len(v) for k, v in points.items()}))
            for start, s in points["four"]:
                sample = show(b[start : start + 26])
                assert len(sample) == 26 and sample.startswith(s)
                n, key = alignment(label, sample)
                assert n >= 14
                out = SHORT.decode(ROW, names=key)[0]
                assert out[:n] == sample[:n] and (n == 26 or out[n] != sample[n])
                typed = SHORT.encode(sample[:n], names=key)
                assert "".join(LINE).startswith(typed[0])
                assert SHORT.decode(typed[0], names=key) == (sample[:n], typed[1])
                samples.append(
                    {
                        "book": book,
                        "sample": source,
                        "at": start,
                        "length": n,
                        "key": key,
                        "reference": sample,
                        "reading": out,
                        "ink": typed[0],
                        "next_ink": SHORT.encode(sample[n : n + 1], typed[1], key)[0],
                    }
                )
                if source == "ordered":
                    nearby = list(spelling(book, start))
                    words.extend(nearby)
                    raw = {r["at"] + i: c for r in nearby for i, c in enumerate(r["letters"])}
                    assert "".join(raw[z] for z in range(start, start + 26)) == sample
                    if book == ITALIAN:
                        assert (
                            start == 110257
                            and n == 15
                            and key == CHOSEN
                            and sample.startswith(TARGET.replace(" ", "") + "e")
                        )
                        assert [r["word"] for r in nearby if 110256 <= r["at"] <= 110273] == [
                            "legni",
                            "ad",
                            "uno",
                            "ad",
                            "uno",
                            "se",
                            "legavano",
                        ]
    write(folder / "local54_books.tsv", rows)
    write(folder / "local54_matches.tsv", samples)
    write(folder / "local54_words.tsv", words)
    for name in ("ordered", "shuffled"):
        print(name, {k: sum(r[k] for r in rows if r["sample"] == name) for k in tests}, flush=True)
    for row in samples:
        if row["sample"] == "ordered":
            print(row, flush=True)


if __name__ == "__main__":
    run(output(__doc__))
