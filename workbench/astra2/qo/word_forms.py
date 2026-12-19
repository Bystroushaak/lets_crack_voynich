"""
Test whether four ordinary manuscript words can be four input words under a shared labelling.
"""

import numpy as np
from common import write
from pathlib import Path
from common import output
from common import latin17
from common import sources
from common import capacity
from zero_words import split
from collections import Counter
from bodies_next import read_tsv
from zero_words import consensus
from itertools import combinations
from collections import defaultdict
from pointer_clear import LANGUAGES
from collections.abc import Iterator

SEED = 817533
PAIRS = ("chedy", "cheedy", "shedy", "sheedy")
TARGETS = PAIRS + ("chdy", "shdy", "cheeedy", "sheeedy")
SHAPES = {
    "single": (1,),
    "double": (2,),
    "literal": (1, 2),
    "six": (0, 1, 2),
    "short_end": (1, 2),
    "short_single": (1,),
}
LETTERS = latin17.LETTERS17
Profile = tuple[str, str, str]
Family = tuple[str, str, str, str]


def render(c: str, middle: str, end: str, copies: tuple[int, ...]) -> tuple[str, ...]:
    return tuple(c + middle * n + end for n in copies)


def families(words: Counter[str], shape: str) -> tuple[list[Profile], list[Family]]:
    """Each counted pair of first letters represents both C/S orientations."""
    copies = SHAPES[shape]
    size = 1 if shape.startswith("short") else 2
    length = max(copies) + 1 + size
    groups = defaultdict(list)
    singles = []
    for word in words:
        if len(word) != length:
            continue
        c, e, end = word[0], word[1], word[-size:]
        if len(set(c + e + end)) != size + 2 or word[1:-size] != e * max(copies):
            continue
        if not all(w in words for w in render(c, e, end, copies)):
            continue
        groups[e, end].append(c)
        singles.append((c, e, end))

    pairs = [(a, b, e, end) for (e, end), starts in groups.items() for a, b in combinations(sorted(starts), 2)]
    return sorted(singles), sorted(pairs)


def expand(key: Family, shape: str) -> tuple[str, ...]:
    a, b, e, end = key
    return render(a, e, end, SHAPES[shape]) + render(b, e, end, SHAPES[shape])


def controls() -> None:
    rng = np.random.default_rng(SEED + 1)
    for shape in SHAPES:
        for _ in range(25):
            a, b, e, d, y = rng.permutation(list(LETTERS))[:5].tolist()
            a, b = sorted((a, b))
            example = (a, b, e, d if shape.startswith("short") else d + y)
            plant = expand(example, shape)
            assert families(Counter(plant), shape)[1] == [example]
            assert not families(Counter(plant[1:]), shape)[1]
            assert not families(Counter(plant[: len(plant) // 2]), shape)[1]
    assert not families(Counter(("tora", "toora", "sora", "saara")), "literal")[1]
    assert not families(Counter(("torr", "toorr", "sorr", "soorr")), "literal")[1]
    assert families(Counter(("tora", "toora", "sora", "soora")), "literal")[1] == [("s", "t", "o", "ra")]
    target = Counter("".join({"ch": "C", "sh": "S"}.get(u, u) for u in split(w)) for w in TARGETS)
    assert families(target, "six")[1] == [("C", "S", "e", "dy")]
    print("All planted word families recovered. Removed words and incompatible endings rejected.", flush=True)


def corpus(lang: str, name: str, rng: np.random.Generator) -> Iterator[tuple[str, Counter[str], int, int]]:
    """Permute letters across a book, preserving the length of every token."""
    coded = [bytes(latin17.fold(w)) for line in sources.corpora.words(lang, tokenizer="model", only=name) for w in line]
    original = b"".join(coded)
    assert original and max(original) < 17
    permuted = rng.permutation(np.frombuffer(original, dtype=np.uint8)).tobytes()
    assert np.array_equal(
        np.bincount(np.frombuffer(original, dtype=np.uint8)), np.bincount(np.frombuffer(permuted, dtype=np.uint8))
    )
    mapping = bytes.maketrans(bytes(range(17)), LETTERS.encode("ascii"))
    for sample, raw in (("ordered", original), ("shuffled", permuted)):
        string = raw.translate(mapping).decode("ascii")
        start = 0
        words = Counter()
        for w in coded:
            n = len(w)
            if 3 <= n <= 5:
                words[string[start : start + n]] += 1
            start += n
        assert start == len(raw)
        yield sample, words, start, len(coded)


def evaluate(
    name: str, lang: str, group: str, words: Counter[str], letters: int, n: int, matches: list[dict]
) -> Iterator[dict]:
    for shape in SHAPES:
        singles, pairs = families(words, shape)
        peaks = []
        for key in pairs:
            names = expand(key, shape)
            counts = tuple(words[w] for w in names)
            assert all(counts)
            peaks.append((min(counts), sum(counts), names))
            if shape in ("literal", "short_end", "six") and group == "ordered" and name != "pooled":
                matches.append(
                    {
                        "book": name,
                        "language": lang,
                        "sample": group,
                        "shape": shape,
                        "labels": "".join(key),
                        "words": " ".join(names),
                        "n": " ".join(map(str, counts)),
                    }
                )

        minimum, total, top = max(peaks, default=(0, 0, ()))
        yield {
            "book": name,
            "language": lang,
            "sample": group,
            "shape": shape,
            "tokens": n,
            "letters": letters,
            "one_initial": len(singles),
            "two_initials": len(pairs),
            "max_rarest": minimum,
            "joint_at_max": total,
            "example": " ".join(top),
        }


def manuscript(folder: Path) -> None:
    book = consensus()
    sites = []
    interior = []
    all_q = 0
    count = 0
    for run in capacity.runs(book):
        for j, s in enumerate(run):
            w = s["word"]
            count += 1
            all_q += w.count("q")
            inside = 0 < j < len(run) - 1
            if inside:
                assert s["space"] and run[j + 1]["space"]
            if w not in TARGETS and "q" not in w[1:]:
                continue
            item = {
                "page": s["page"],
                "line": s["locus"],
                "word": s["position"],
                "text": w,
                "both": int(inside),
                "left": run[j - 1]["word"] if j else "",
                "right": run[j + 1]["word"] if j + 1 < len(run) else "",
            }
            if "q" in w[1:]:
                interior.append(dict(**item, before=w[: w.rindex("q")]))
            if w in TARGETS:
                sites.append(item)

    assert len(interior) == 15 and sum(w["before"] == "o" for w in interior) == 9
    write(folder / "word_inside.tsv", interior)
    write(folder / "word_sites.tsv", sites)
    print("Agreement", count, "words", all_q, "q signs", len(interior), "non-initial q", flush=True)
    records = []
    for strict in (False, True):
        pages = defaultdict(Counter)
        for t in sites:
            if strict and not t["both"]:
                continue
            for key in ("all", t["page"]):
                pages[key][t["text"]] += 1
        for key, amount in sorted(pages.items()):
            records.append(
                {
                    "group": "interior" if strict else "all",
                    "page": key,
                    "four": min(amount[w] for w in PAIRS),
                    "six": min(amount[w] for w in TARGETS[:6]),
                    **{w: amount[w] for w in TARGETS},
                }
            )
        print(
            "Strict",
            strict,
            "counts",
            pages["all"],
            "pages with 4/6/8",
            [sum(set(TARGETS[:n]) <= set(v) for k, v in pages.items() if k != "all") for n in (4, 6, 8)],
            flush=True,
        )
    write(folder / "word_pages.tsv", records)


def run(folder: Path) -> None:
    controls()
    manuscript(folder)
    rng = np.random.default_rng(SEED)
    lengths = {r["book"]: int(r["letters"]) for r in read_tsv(folder / "pointer_books.tsv") if r["sample"] == "ordered"}
    assert len(lengths) == 61 and sum(lengths.values()) == 9757203
    combined = defaultdict(Counter)
    totals = defaultdict(Counter)
    matches = []
    rows = []
    for lang in LANGUAGES:
        for b in sources.corpora.texts(lang):
            for sample, words, letters, tokens in corpus(lang, b.name, rng):
                assert letters == lengths[b.name]
                rows.extend(evaluate(b.name, lang, sample, words, letters, tokens, matches))
                for label in (lang, "all"):
                    combined[label, sample].update(words)
                    totals[label, sample].update(letters=letters, tokens=tokens)
    assert len(rows) == len(lengths) * 2 * len(SHAPES)
    for tag, words in combined.items():
        lang, sample = tag
        rows.extend(evaluate("pooled", lang, sample, words, totals[tag]["letters"], totals[tag]["tokens"], matches))

    write(folder / "word_books.tsv", rows)
    if matches:
        write(folder / "word_examples.tsv", matches)
    for sample in ("ordered", "shuffled"):
        for shape in SHAPES:
            use = [r for r in rows if r["shape"] == shape and r["sample"] == sample]
            pooled = next(r for r in use if r["book"] == "pooled" and r["language"] == "all")
            selected = [r for r in use if r["book"] != "pooled" and r["two_initials"]]
            print(
                sample,
                shape,
                len(selected),
                sum(t["two_initials"] for t in selected),
                max((t["max_rarest"] for t in selected), default=0),
                "pooled",
                pooled["two_initials"],
                pooled["max_rarest"],
                pooled["example"],
                flush=True,
            )


if __name__ == "__main__":
    run(output(__doc__))
