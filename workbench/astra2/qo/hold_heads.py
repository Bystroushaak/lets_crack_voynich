"""
Inspect every raw occurrence behind the eight-form candidates in the two individual books.
Also test the five consecutive forms without requiring any of the other words.
"""

from hold import decode
from common import write
from hold import convert
from pathlib import Path
from common import output
from common import sources
from bodies_next import read_tsv
from hold_source import neighbours
from aqua_source import reduce_word
from collections import defaultdict
from pointer_clear import LANGUAGES


def audit(folder: Path):
    needed = defaultdict(set)
    specials = []
    for r in read_tsv(folder / "hold_eight.tsv"):
        needed[r["book"]].update(r["forms"].split()[:6])
        assert r["aiin"] == "0"
    assert len(needed) == 2
    checks = []
    for lang in LANGUAGES:
        for b in sources.corpora.texts(lang):
            raw = [w for row in sources.corpora.words(lang, tokenizer="model", only=b.name) for w in row]
            _, five = neighbours(raw)
            checks.append(
                {
                    "book": b.name,
                    "marker": sum(n for (w, _), n in five.items() if len(w) == 3 and len(set(w)) == 3),
                    "letter": sum(n for (w, _), n in five.items() if len(w) == 4 and len(set(w)) == 4),
                    "even_any": sum(five.values()),
                }
            )
            if b.name not in needed:
                continue
            mapping = {w: reduce_word(w) for w in set(raw)}
            for i, w in enumerate(raw):
                if mapping[w] not in needed[b.name]:
                    continue
                specials.append(
                    {
                        "book": b.name,
                        "offset0": i,
                        "folded": mapping[w],
                        "word": w,
                        "before": " ".join(raw[max(0, i - 5) : i]),
                        "after": " ".join(raw[i + 1 : i + 7]),
                    }
                )
                if b.name == "italian_libro_di_sidrach":
                    assert raw[i - 1] == "cap" and raw[i + 1 : i + 4] == ["lo", "re", "domanda"]
                else:
                    assert raw[i - 1] in ("al", "gap") or raw[i + 1] == "al"
    write(folder / "hold_headings.tsv", specials)
    write(folder / "hold_five.tsv", checks)
    print(
        "Occurrences",
        len(specials),
        "keys",
        len(needed),
        "books",
        len(checks),
        "five",
        sum(r["even_any"] for r in checks),
    )
    for mode in ("letter", "marker"):
        phrase = "qokeedy qokeedy qokedy qokedy qokeedy"
        print(convert(phrase, True, mode == "marker"))
        assert decode("ldy", mode == "marker") is None


if __name__ == "__main__":
    audit(output(__doc__))
