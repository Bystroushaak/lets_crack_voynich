"""
Verify two forced readings and a gap in f39v.4 with independent word and sign tests.
"""

import numpy as np
from common import folio
from common import write
from pathlib import Path
from common import output
from common import sources
from look_two import TABLE
from common import capacity
from common import readings
from look_two import pieces
from word_forms import SEED
from itertools import product
from look_check import sample
from itertools import pairwise
from look_check import options
from look_source import corpus
from collections import Counter
from look_pool import book_data
from look_check import POSITIONS
from zero_words import consensus
from look_source import LANGUAGES

PAIR = ("ykedy", "qokedy")


def inspect() -> None:
    for src in readings("f39v"):
        cut = folio("f39v", src)["f39v.4"][6:10]
        assert all(not t.uncertain and len(t.variants) == 1 for t in cut)
        assert tuple(w.written for w in cut) == ("chodal", *PAIR, "dal")
    for w, x in zip(PAIR, ((16, 16, 1, 10, 16), (1, 16, 1, 10, 16)), strict=True):
        assert options(w, "free") == ((2, x),)
        assert "".join(pieces(x, 2)) == w
    assert not options("ykedyqokedy", "free")
    assert all("q" not in t[1:] for marks in TABLE for t in marks)
    assert not any("yq" in t for marks in TABLE for t in marks)
    assert [(p, t) for p, row in enumerate(TABLE, 1) for t in row if t.endswith("y")] == [(2, "y"), (4, "ody")]
    allowed = set()
    for arm, a, b in product(range(4), POSITIONS, POSITIONS):
        left = TABLE[arm][a - 1]
        q = (arm - 1) % 4
        for right in (("q", "qo", "qok") if q == 2 and b == 1 else (TABLE[q][b - 1],)):
            if (left + right).find("yq") >= 0:
                allowed.add((arm + 1, left, q + 1, right))
    assert allowed == {(4, "ody", 3, b) for b in ("q", "qo", "qok")}
    print("All yq crossings", sorted(allowed), flush=True)


def letter_examples(words: Counter[str]) -> dict[str, str]:
    return {w: w[2] + w[1:] for w in words if len(w) == 5 and w[0] == w[1] == w[4] and len(set(w)) == 3}


def reversed_examples(words: Counter[str]) -> set[tuple[str, str]]:
    return {
        (w[1] + w[1:], w)
        for w in words
        if len(w) == 5 and w[0] == w[2] and w[1] == w[4] and len(set(w)) == 3 and w[1] + w[1:] in words
    }


def matches(words: Counter[str]) -> set[tuple[str, str]]:
    pairs = {(w, v) for w, v in letter_examples(words).items() if v in words}
    assert pairs == reversed_examples(words)
    return pairs


def check_books(folder: Path) -> None:
    assert matches(Counter(("oocto", "cocto"))) == {("oocto", "cocto")}
    assert not matches(Counter(("oocto", "cocta", "cocoo")))
    assert matches(Counter(("uultu", "lultu", "iiqci", "qiqci"))) == {("uultu", "lultu"), ("iiqci", "qiqci")}
    rng = np.random.default_rng(SEED)
    group = {k: Counter() for k in ("ordered", "shuffled", "literal")}
    examples = []
    stats = []
    for lang in LANGUAGES:
        for b in (book.name for book in sources.corpora.texts(lang)):
            for name, words, origins, _, _ in corpus(lang, b, rng):
                five = Counter({w: n for w, n in words.items() if len(w) == 5})
                group[name].update(five)
                stats.append(
                    {
                        "group": name,
                        "book": b,
                        "five": sum(five.values()),
                        "first": len(letter_examples(five)),
                        "pairs": len(matches(five)),
                    }
                )
                if name == "ordered":
                    for w, v in letter_examples(five).items():
                        for raw, n in origins[w].items():
                            examples.append({"first": w, "needed": v, "book": b, "raw": raw, "n": n})
    # A literal pool before any filtering by folded length.
    pool, raw_data = book_data()
    complete = Counter()
    for books in raw_data.values():
        for counter in books.values():
            complete.update(counter)
    group["literal"] = Counter({w: n for w, n in complete.items() if len(w) == 5})
    assert group["ordered"] == Counter({w: n for w, n in pool.items() if len(w) == 5})
    summaries = []
    for name, words in group.items():
        found = matches(words)
        if name != "shuffled":
            assert not found
            for w, v in sorted(letter_examples(words).items(), key=lambda z: (-words[z[0]], z[0])):
                summaries.append({"group": name, "first": w, "n": words[w], "needed": v, "n_required": words[v]})
        assert bool(found) == (name == "shuffled")
        print(
            name,
            len(words),
            "types",
            len(letter_examples(words)),
            "y candidates",
            len(found),
            "pairs, books",
            sum(t["group"] == name and t["pairs"] > 0 for t in stats),
        )
    assert len(letter_examples(group["ordered"])) == 7
    assert len(letter_examples(group["literal"])) == 4
    assert sum(t["n"] for t in examples) == sum(t["n"] for t in summaries if t["group"] == "ordered")
    write(folder / "look_y_raw.tsv", sorted(examples, key=lambda r: tuple(r.values())))
    write(folder / "look_y_need.tsv", summaries)
    write(folder / "look_y_books.tsv", stats)


def joins(folder: Path) -> None:
    stats = []
    records = []
    for src in ("zl", "it", "pair", "strict"):
        if src in ("zl", "it"):
            lines = ((loc, t) for loc, _, t in sample(src))
        else:
            lines = ((g[0]["locus"], tuple(s["word"] for s in g)) for g in capacity.runs(consensus()))
        counts = Counter()
        for loc, words in lines:
            for j, (left, right) in enumerate(pairwise(words)):
                if src == "strict" and not 0 < j < len(words) - 2:
                    continue
                counts["pairs"] += 1
                counts["q"] += right.startswith("q")
                counts["y"] += left.endswith("y")
                if left.endswith("y") and right.startswith("q"):
                    counts["yq"] += 1
                    counts["odyq"] += left.endswith("ody")
                    counts["edyq"] += left.endswith("edy")
                    counts["short"] += len(left) < 3
                    counts["blocked"] += not (left.endswith("ody") or "ody".endswith(left))
                    if (left, right) == PAIR:
                        counts["exact"] += 1
                    if src == "pair":
                        records.append(
                            {
                                "line": loc,
                                "left": left,
                                "right": right,
                                "known_both": int(0 < j < len(words) - 2),
                                "blocked": int(not (left.endswith("ody") or "ody".endswith(left))),
                            }
                        )
        stats.append(
            {
                "sample": src,
                **{k: counts[k] for k in ("pairs", "q", "y", "yq", "odyq", "edyq", "short", "blocked", "exact")},
            }
        )
        print(src, counts, flush=True)
    write(folder / "look_yq.tsv", stats)
    write(folder / "look_yq_sites.tsv", records)


def run(folder: Path) -> None:
    inspect()
    joins(folder)
    check_books(folder)


if __name__ == "__main__":
    run(output(__doc__))
