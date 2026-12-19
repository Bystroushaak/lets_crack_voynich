"""
Find input families for the one-contact hold, and original neighbours of the f39v.4 match.
"""

import numpy as np
from aqua import read
from aqua import NAMES
from aqua import convert
from common import write
from pathlib import Path
from common import output
from common import latin17
from common import sources
from common import capacity
from word_forms import SEED
from aqua_check import FORMS
from word_forms import LETTERS
from collections import Counter
from bodies_next import read_tsv
from zero_words import consensus
from collections import defaultdict
from pointer_clear import LANGUAGES


def forms(f: str, a: str, b: str, other: str = "") -> tuple[str, ...]:
    return tuple(x + a * n + b + f for x in f + other for n in (1, 2))


def families(words: Counter[str]):
    result = defaultdict(set)
    for t in words:
        if len(t) != 5:
            continue
        x, a, c, b, f = t
        if a != c or len({a, b, f}) != 3 or x in (a, b) or x + a + b + f not in words:
            continue
        result[f + a + b].add(x)
    return {key: sorted(xs) for key, xs in sorted(result.items()) if key[0] in xs}


def reduce_word(t: str) -> str:
    return "".join(LETTERS[x] for x in latin17.fold(t))


def tests() -> None:
    assert reduce_word("aqua") == "acua" and reduce_word("acqua") == "accua"
    assert families(Counter(("acua", "accua"))) == {"acu": ["a"]}
    assert families(Counter(("acua", "acuua"))) == {}
    rng = np.random.default_rng(SEED + 12)
    for _ in range(50):
        key = "".join(rng.permutation(list(LETTERS)))
        f, a, b, x, y = [key[i - 1] for i in (16, 1, 10, 14, 13)]
        six = forms(f, a, b, x + y)
        assert tuple(convert(w, True, "y", key) for w in FORMS) == six
        assert tuple(convert(w, False, "y", key) for w in six) == FORMS
        assert families(Counter(six)) == {f + a + b: sorted(f + x + y)}
        for w in six[:2]:
            assert not families(Counter(t for t in six if t != w))
    assert tuple(convert(w, True, "y", NAMES) for w in FORMS) == forms("a", "c", "u", "to")
    print("Physical labelling, 50 plants, substitutions and damaged inputs passed.", flush=True)


def profile(book: str, sample: str, words: Counter[str], matches: list[dict]) -> dict:
    groups = families(words)
    for key, heads in groups.items():
        others = "".join(x for x in heads if x != key[0])
        family = forms(*key, others)
        numbers = tuple(words[w] for w in family)
        if sample == "ordered":
            matches.append(
                {
                    "book": book,
                    "assignment": key,
                    "other": others,
                    "forms": " ".join(family),
                    "counts": " ".join(map(str, numbers)),
                    "least": min(numbers),
                }
            )
    return {
        "book": book,
        "sample": sample,
        "short": sum(len(w) == 4 and w[0] == w[-1] and len(set(w)) == 3 for w in words),
        "long": sum(len(w) == 5 and w[0] == w[-1] and w[1] == w[2] and len(set(w)) == 3 for w in words),
        "both": len(groups),
        "four": sum(len(x) - 1 for x in groups.values()),
        "six": sum((len(x) - 1) * (len(x) - 2) for x in groups.values()),
        "acua": words["acua"],
        "accua": words["accua"],
        "iaci": words["iaci"],
        "iaaci": words["iaaci"],
    }


def support(folder: Path) -> None:
    pages = defaultdict(Counter)
    scenes = []
    for group in capacity.runs(consensus()):
        for i, s in enumerate(group):
            w = s["word"]
            if w not in FORMS:
                continue
            for strict in range(1 + int(0 < i < len(group) - 1)):
                for name in (s["page"], "all"):
                    pages[strict, name][w] += 1
            if i and group[i - 1]["word"] in FORMS:
                prev = group[i - 1]["word"]
                scenes.append({"line": s["locus"], "first": prev, "second": w, "test": int(1 < i < len(group) - 1)})
    rows = []
    for (strict, page), c in sorted(pages.items()):
        rows.append(
            {
                "strict": strict,
                "page": page,
                "both": min(c[t] for t in FORMS[:2]),
                "any_four": max(min(c[t] for t in FORMS[:2] + FORMS[j : j + 2]) for j in (2, 4)),
                "all_six": min(c[t] for t in FORMS),
                **{w: c[w] for w in FORMS},
            }
        )
    for strict in (0, 1):
        chosen = [r for r in rows if r["strict"] == strict and r["page"] != "all"]
        print(
            "sides",
            strict,
            pages[strict, "all"],
            [(k, sum(bool(r[k]) for r in chosen)) for k in ("both", "any_four", "all_six")],
        )
    write(folder / "aqua_pages.tsv", rows)
    write(folder / "aqua_neighbours.tsv", scenes)


def run(folder: Path) -> None:
    tests()
    support(folder)
    rng = np.random.default_rng(SEED)
    by = defaultdict(Counter)
    matches = []
    nearby = []
    repeat = []
    books = []
    inventory = list(read_tsv(folder / "look_stream_sites.tsv"))
    referenced = {
        (r["book"], int(r["index"]))
        for r in inventory
        if r["sample"] == "ordered"
        and r["trace"] == "YS"
        and r["mode"] == "drop_first"
        and r["policy"] == "shared_words"
    }
    tally = Counter()
    for lang in LANGUAGES:
        for b in sources.corpora.texts(lang):
            raw = [w for row in sources.corpora.words(lang, tokenizer="model", only=b.name) for w in row]
            mapping = {w: reduce_word(w) for w in set(raw)}
            tokens = [mapping[w] for w in raw]
            plaintext = "".join(tokens)
            data = rng.permutation(np.frombuffer(plaintext.encode("ascii"), dtype=np.uint8)).tobytes().decode("ascii")
            assert Counter(plaintext) == Counter(data)
            tally.update(w for w in raw if mapping[w] in ("acua", "accua", "iaci", "iaaci"))
            for mode, body in (("ordered", plaintext), ("shuffled", data)):
                pos = 0
                words = Counter()
                prior = ""
                targets = Counter()
                for j, t in enumerate(tokens):
                    u = body[pos : pos + len(t)]
                    words[u] += 1
                    if len(u) == 4 and u[0] == u[-1] and len(set(u)) == 3 and prior == u:
                        targets["short_short"] += 1
                        if mode == "ordered":
                            nearby.append(
                                {
                                    "book": b.name,
                                    "offset": pos - 4,
                                    "index": j - 1,
                                    "input": u,
                                    "previous": raw[j - 2] if j > 1 else "",
                                    "left": raw[j - 1],
                                    "right": raw[j],
                                    "next": raw[j + 1] if j + 1 < len(raw) else "",
                                    "before": " ".join(raw[max(0, j - 5) : j - 1]),
                                    "after": " ".join(raw[j + 1 : j + 5]),
                                }
                            )
                    if len(u) == 5 and u[0] == u[-1] and u[1] == u[2] and len(set(u)) == 3:
                        small = u[:1] + u[2:]
                        targets["long_long"] += int(prior == u)
                        targets["short_long"] += int(prior == small)
                        if (
                            j >= 4
                            and body[pos - 18 : pos] == u * 2 + small * 2
                            and list(map(len, tokens[j - 4 : j])) == [5, 5, 4, 4]
                        ):
                            targets["whole"] += 1
                    if len(u) == 4 and u[0] == u[-1] and len(set(u)) == 3:
                        targets["long_short"] += int(prior == u[:1] + u[1] + u[1:])
                    prior = u
                    pos += len(t)
                assert pos == len(body)
                by[mode].update(words)
                books.append(profile(b.name, mode, words, matches))
                repeat.append(
                    {
                        "book": b.name,
                        "sample": mode,
                        **{k: targets[k] for k in ("short_short", "short_long", "long_short", "long_long", "whole")},
                    }
                )
    assert referenced == {(r["book"], r["offset"]) for r in nearby}
    assert len(nearby) == 3 and all(len(reduce_word(r["next"])) != 1 for r in nearby)
    assert read("chodal", "y") is None and all(len(read("dal", p)) == 1 for p in ("l", "y"))
    for mode, c in by.items():
        assert sum(len(t) * n for t, n in c.items()) == 9757203
        here = profile("pooled", mode, c, matches)
        for k in ("both", "four", "six"):
            use = [r[k] for r in books if r["sample"] == mode]
            print(mode, k, "books", sum(x > 0 for x in use), "cases", sum(use), "pooled", here[k])
        print(here)
        print(
            "neighbours",
            Counter(
                {
                    k: sum(r[k] for r in repeat if r["sample"] == mode)
                    for k in ("short_short", "short_long", "long_short", "long_long", "whole")
                }
            ),
        )
        books.append(here)
    alpha = []
    for order in (LETTERS, LETTERS[::-1]):
        for n in range(17):
            key = order[n:] + order[:n]
            w = convert("ykedy", True, "l", key)
            alpha.append(
                {
                    "names": key,
                    "short": w,
                    "long": convert("qokeedy", True, "y", key),
                    "short_count": by["ordered"][w],
                    "pair": int(w in {r["input"] for r in nearby}),
                }
            )
    print("Literal originals", tally, "alphabetic rotations", sum(r["pair"] for r in alpha))
    print("Other matches", nearby)
    write(folder / "aqua_books.tsv", books)
    write(folder / "aqua_assignments.tsv", matches)
    write(folder / "aqua_cases.tsv", nearby)
    write(folder / "aqua_repeats.tsv", repeat)
    write(folder / "aqua_order.tsv", alpha)


if __name__ == "__main__":
    run(output(__doc__))
