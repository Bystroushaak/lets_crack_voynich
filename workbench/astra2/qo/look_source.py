"""
An independent check of the letter identities forced by the I586 table with visible word breaks.
"""

import numpy as np
from common import write
from pathlib import Path
from common import output
from common import latin17
from common import sources
from look_two import NAMES
from common import capacity
from word_forms import SEED
from itertools import product
from look_check import options
from word_forms import LETTERS
from collections import Counter
from zero_words import consensus
from look_two import next_pointer
from collections import defaultdict
from pointer_clear import LANGUAGES
from collections.abc import Iterator

TARGETS = ("qokain", "qokaiin", "daiin", "aiin", "qoky", "dy", "qokedy", "qokeedy")
PATTERNS = ("ABCD", "AECD", "BECD", "ECD", "AF", "BF", "AFABF", "AGHABF")
SLOTS = (1, 10, 9, 8, 12, 16, 6, 2)
SHAPES = {
    "four": (0, 1, 2, 3),
    "three": (4, 5, 6),
    "seven": tuple(range(7)),
    "eight": tuple(range(8)),
    "bridge": (0, 1, 2, 3, 7),
    "tail": (4, 5, 6, 7),
    "double": (0, 1, 2, 3, 5),
    "six": (0, 1, 2, 3, 4, 5),
}
NUMBERS = dict(zip("ABCDEFGH", SLOTS, strict=True))
Mapping = tuple[str, ...]


def assemble(key: str, kind: str) -> Mapping:
    selected = "ABF" if kind == "three" else "ABFGH" if kind == "tail" else "ABCDEFGH"[: len(key)]
    mapping = dict(zip(selected, key, strict=True))
    return tuple("".join(mapping[x] for x in PATTERNS[i]) for i in SHAPES[kind])


def inventory(words: Counter[str]) -> Iterator[tuple[str, str, Mapping]]:
    """Generate all labellings, without trying assignments to unused slots."""
    starts = defaultdict(set)
    three = defaultdict(set)
    six = defaultdict(set)
    for w in words:
        if len(w) == 4 and len(set(w)) == 4 and w[1:] in words:
            starts[w[1:]].add(w[0])
        if len(w) == 5 and w[0] == w[2] and w[1] == w[4] and len(set(w)) == 3 and w[:2] in words and w[-2:] in words:
            three[w[0] + w[3]].add(w[1])
        if len(w) == 6 and w[0] == w[3] and len(set(w)) == 5:
            six[w[0] + w[4]].add(w[5] + w[1:3])
    for ab, ends in three.items():
        for f in ends:
            tail = assemble(ab + f, "three")
            yield "three", ab + f, tail
            for ext in six[ab]:
                if ext[0] == f:
                    yield "tail", ab + ext, tail + (ab[0] + ext[1:] + ab + f,)
    for end, initials in starts.items():
        e, c, d = end
        for a, b in product(initials, repeat=2):
            if a == b or a + b + c + d not in words:
                continue
            base = a + b + c + d + e
            head = (a + b + c + d, a + end, b + end, end)
            yield "four", base, head
            for f in LETTERS:
                if f in base or b + f not in words:
                    continue
                yield "double", base + f, head + (b + f,)
                if a + f in words:
                    yield "six", base + f, head + (a + f, b + f)
                if f in three[a + b]:
                    yield "seven", base + f, head + (a + f, b + f, a + f + a + b + f)
            for ext in six[a + b]:
                if set(ext) & set(base):
                    continue
                suffix = (a + ext[1:] + a + b + ext[0],)
                yield "bridge", base + ext, head + suffix
                if ext[0] in three[a + b]:
                    f = ext[0]
                    yield "eight", base + ext, head + (a + f, b + f, a + f + a + b + f) + suffix


def solve(words: Counter[str]) -> dict[str, list[str]]:
    found = {k: [] for k in SHAPES}
    for kind, key, forms in inventory(words):
        assert forms == assemble(key, kind)
        found[kind].append(key)
    for kind, keys in found.items():
        keys.sort()
        assert len(set(keys)) == len(keys)
        assert all(len(set(k)) == len(k) and all(t in words for t in assemble(k, kind)) for k in keys)
    return found


def controls() -> None:
    rng = np.random.default_rng(SEED + 6)
    selected = "".join(NAMES[s - 1] for s in SLOTS)
    assert assemble(selected, "eight") == ("dare", "dire", "aire", "ire", "dt", "at", "dtdat", "dhbdat")
    for w, pat in zip(TARGETS, PATTERNS, strict=True):
        assert len(options(w, "free")) == 1
        assert options(w, "free")[0][1] == tuple(NUMBERS[c] for c in pat)
    for _ in range(70):
        key = "".join(rng.permutation(list(LETTERS))[:8].tolist())
        plant = assemble(key, "eight")
        good = solve(Counter(plant))
        assert good["eight"] == [key] and key[:5] in good["four"] and key[:6] in good["seven"]
        for j in range(len(plant)):
            assert not solve(Counter(plant[:j] + plant[j + 1 :]))["eight"]
        assert not solve(Counter((*plant[:7], plant[7][1:] + plant[7][0])))["eight"]
    print("All 8 assignments forced, planted and damaged controls passed.", flush=True)


def corpus(
    lang: str, book: str, rng: np.random.Generator
) -> Iterator[tuple[str, Counter[str], dict[str, Counter[str]], int, int]]:
    raw = [w for row in sources.corpora.words(lang, tokenizer="model", only=book) for w in row]
    coded = {w: bytes(latin17.fold(w)) for w in set(raw)}
    full = b"".join(coded[w] for w in raw)
    shuffled = rng.permutation(np.frombuffer(full, dtype=np.uint8)).tobytes()
    assert np.array_equal(
        np.bincount(np.frombuffer(full, dtype=np.uint8)), np.bincount(np.frombuffer(shuffled, dtype=np.uint8))
    )
    table = bytes.maketrans(bytes(range(17)), LETTERS.encode("ascii"))
    for name, s in (("ordered", full), ("shuffled", shuffled)):
        string = s.translate(table).decode("ascii")
        words = Counter()
        origins = defaultdict(Counter)
        i = 0
        for w in raw:
            length = len(coded[w])
            if 2 <= length <= 6:
                t = string[i : i + length]
                words[t] += 1
                if name == "ordered":
                    origins[t][w] += 1
            i += length
        assert i == len(full)
        yield name, words, origins, i, len(raw)


def measure(
    tag: str,
    lang: str,
    group: str,
    words: Counter[str],
    origins: dict[str, Counter[str]],
    letters: int,
    tokens: int,
    examples: list[dict],
) -> Iterator[dict]:
    peaks = {k: (0, 0, "") for k in SHAPES}
    numbers = Counter()
    for kind, key, forms in inventory(words):
        counts = tuple(map(words.__getitem__, forms))
        score = (min(counts), sum(counts), key)
        numbers[kind] += 1
        if score > peaks[kind]:
            assert score[0] > 0 and len(set(key)) == len(key) and forms == assemble(key, kind)
            peaks[kind] = score
        if group == "ordered":
            assert score[0] > 0 and len(set(key)) == len(key) and forms == assemble(key, kind)
            examples.append(
                {
                    "book": tag,
                    "language": lang,
                    "kind": kind,
                    "key": key,
                    "forms": " ".join(forms),
                    "raw": " ".join(origins[w].most_common(1)[0][0] for w in forms) if origins else "-",
                    "counts": " ".join(map(str, counts)),
                    "rarest": score[0],
                }
            )
    for kind, (rare, n, best) in peaks.items():
        yield {
            "book": tag,
            "language": lang,
            "sample": group,
            "kind": kind,
            "letters": letters,
            "tokens": tokens,
            "keys": numbers[kind],
            "max_rarest": rare,
            "total_here": n,
            "example": " ".join(assemble(best, kind)) if best else "",
        }


def manuscript(folder: Path) -> None:
    stats = []
    pairs = []
    for run in capacity.runs(consensus()):
        for i, s in enumerate(run):
            w = s["word"]
            if w not in TARGETS:
                continue
            ((p, u),) = options(w, "free")
            after = next_pointer(p, len(u))
            info = {
                "page": s["page"],
                "line": s["locus"],
                "pos": s["position"],
                "word": w,
                "start": p,
                "end": after,
                "inside": int(0 < i < len(run) - 1),
            }
            stats.append(info)
            if i + 1 == len(run) or run[i + 1]["word"] not in TARGETS:
                continue
            assert run[i + 1]["space"]
            right = run[i + 1]["word"]
            ((q, _),) = options(right, "free")
            pairs.append(
                {**info, "right": right, "next": q, "turn": (q - after) % 4, "strict": int(0 < i < len(run) - 2)}
            )
    write(folder / "look_sites.tsv", stats)
    write(folder / "look_pairs.tsv", pairs)
    pages = []
    for strict in (0, 1):
        book = defaultdict(Counter)
        for t in stats:
            if t["inside"] >= strict:
                book[t["page"]][t["word"]] += 1
                book["all"][t["word"]] += 1
        for page, counts in sorted(book.items()):
            pages.append(
                {
                    "strict": strict,
                    "page": page,
                    **{w: counts[w] for w in TARGETS},
                    **{k: min(counts[TARGETS[i]] for i in ix) for k, ix in SHAPES.items()},
                }
            )
        print(
            "Strict",
            strict,
            "counts",
            book["all"],
            "pages",
            [
                (k, sum(all(c[TARGETS[i]] for i in ix) for p, c in book.items() if p != "all"))
                for k, ix in SHAPES.items()
            ],
        )
        chosen = [t for t in pairs if t["strict"] >= strict]
        print(
            "pairs",
            len(chosen),
            "turn",
            Counter(t["turn"] for t in chosen),
            "word",
            Counter((t["word"], t["next"]) for t in chosen),
        )
    write(folder / "look_pages.tsv", pages)


def run(folder: Path) -> None:
    controls()
    manuscript(folder)
    rng = np.random.default_rng(SEED)
    combined = defaultdict(Counter)
    totals = defaultdict(Counter)
    records = []
    examples = []
    for lang in LANGUAGES:
        for b in sources.corpora.texts(lang):
            for name, words, origins, letters, tokens in corpus(lang, b.name, rng):
                words = Counter(
                    {
                        w: n
                        for w, n in words.items()
                        if len(w) <= 4
                        or (len(w) == 5 and w[0] == w[2] and w[1] == w[4])
                        or (len(w) == 6 and w[0] == w[3])
                    }
                )
                records.extend(measure(b.name, lang, name, words, origins, letters, tokens, examples))
                for label in (lang, "all"):
                    combined[label, name].update(words)
                    totals[label, name].update(books=1, letters=letters, tokens=tokens)
            if totals["all", "ordered"]["books"] % 10 == 0:
                print("individual books", totals["all", "ordered"]["books"], flush=True)
                write(folder / "look_books.tsv", records)
        write(folder / "look_books.tsv", records)
        if examples:
            write(folder / "look_origins.tsv", sorted(examples, key=lambda r: tuple(r.values())))
    assert totals["all", "ordered"]["letters"] == 9757203
    assert totals["all", "ordered"]["books"] == 61
    for (lang, group), words in combined.items():
        print("pool", lang, group, len(words), flush=True)
        info = totals[lang, group]
        records.extend(measure("pooled", lang, group, words, {}, info["letters"], info["tokens"], examples))
    write(folder / "look_books.tsv", records)
    write(folder / "look_origins.tsv", sorted(examples, key=lambda r: tuple(r.values())))
    for group in ("ordered", "shuffled"):
        for kind in SHAPES:
            kept = [t for t in records if t["sample"] == group and t["kind"] == kind]
            books = [t for t in kept if t["book"] != "pooled" and t["keys"]]
            pooled = next(t for t in kept if t["book"] == "pooled" and t["language"] == "all")
            print(
                group,
                kind,
                "books",
                len(books),
                "keys",
                sum(t["keys"] for t in books),
                "rarest",
                max((t["max_rarest"] for t in books), default=0),
                "pool",
                pooled["keys"],
                pooled["example"],
                flush=True,
            )


if __name__ == "__main__":
    run(output(__doc__))
