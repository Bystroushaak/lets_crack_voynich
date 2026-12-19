"""
Inspect the input tokens for complete doubled-letter families and test the same pattern independently.
"""

import re
from common import write
from pathlib import Path
from common import output
from common import latin17
from common import sources
from word_forms import PAIRS
from word_forms import LETTERS
from word_forms import TARGETS
from collections import Counter
from bodies_next import read_tsv
from collections import defaultdict
from pointer_clear import LANGUAGES

NUMBER = re.compile("[cdgl]xx?(?:iv|vi)")


def scan(tokens: list[str]) -> set[tuple[str, ...]]:
    """Construct the single-e words by deleting the middle letter from each doubled form."""
    words = set(tokens)
    doubles = sorted(w for w in words if len(w) == 5 and w[1] == w[2] and len(set(w)) == 4)
    stems = defaultdict(list)
    for w in doubles:
        short = w[:1] + w[2:]
        if short in words:
            stems[w[1:]].append((short, w))
    return {(*x, *y) for pairs in stems.values() for x in pairs for y in pairs if x < y}


def before_fold(w: str) -> str:
    return "".join(LETTERS[i] for i in latin17.fold(w))


def run(folder: Path) -> None:
    assert scan(["tora", "toora", "sora", "soora"]) == {("sora", "soora", "tora", "toora")}
    assert not scan(["tooa", "toooa", "sooa", "soooa"])
    expected = defaultdict(set)
    for item in read_tsv(folder / "word_examples.tsv"):
        if item["book"] != "pooled" and item["shape"] == "literal" and item["sample"] == "ordered":
            expected[item["book"]].add(tuple(item["words"].split()))

    families = []
    places = []
    for lang in LANGUAGES:
        for book in sources.corpora.texts(lang):
            raw = [w for row in sources.corpora.words(lang, tokenizer="model", only=book.name) for w in row]
            spelling = {w: before_fold(w) for w in set(raw)}
            tokens = [spelling[w] for w in raw]
            candidates = scan(tokens)
            assert candidates == expected[book.name]
            if not candidates:
                continue
            need = {w for k in candidates for w in k}
            origins = defaultdict(Counter)
            for i, w in enumerate(tokens):
                if w not in need:
                    continue
                assert NUMBER.fullmatch(raw[i]) and raw[i].endswith(("iv", "vi"))
                places.append(
                    {
                        "book": book.name,
                        "index": i,
                        "written": raw[i],
                        "folded": w,
                        "before": " ".join(raw[max(0, i - 3) : i]),
                        "after": " ".join(raw[i + 1 : i + 5]),
                    }
                )
                origins[w][raw[i]] += 1
            for key in sorted(candidates):
                assert all(len(origins[w]) == 1 for w in key)
                words = [next(iter(origins[w])) for w in key]
                counts = [sum(origins[w].values()) for w in key]
                assert words[0][1] == "x" and words[1][1:3] == "xx"
                families.append(
                    {
                        "book": book.name,
                        "forms": " ".join(words),
                        "folded": " ".join(key),
                        "numbers": " ".join(map(str, counts)),
                        "rarest": min(counts),
                    }
                )
    assert len(families) == 10 and max(r["rarest"] for r in families) == 2
    write(folder / "word_numerals.tsv", families)
    write(folder / "word_context.tsv", places)
    print("All pairs reproduced", len(families), "tokens", len(places), "books", len({r["book"] for r in places}))
    for p in ("f76v", "f106r"):
        rows = [r for r in read_tsv(folder / "word_sites.tsv") if r["page"] == p and r["both"] == "1"]
        counts = Counter(r["text"] for r in rows)
        print(p, *(counts[w] for w in TARGETS))
        assert set(PAIRS) <= set(counts)


if __name__ == "__main__":
    run(output(__doc__))
