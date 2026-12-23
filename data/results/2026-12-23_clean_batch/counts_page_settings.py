"""
Does one setting decide a whole word, with the rings set anew for a page or a paragraph? Language B.

A word with a tall sign is cut behind it into head and tail. If one setting gave both, a head would call for its tail
inside a page, and for another one on another page. Pairs of words are counted: how many times more often than by
chance two words that agree in the head agree in the tail too. Pairs need no correction for the size of a page.

Run with the scripts of the larger project on the path:
PYTHONPATH=<project>/scripts python3 counts_page_settings.py
"""

import re
import random
from box import sources
from collections import Counter

WORD = re.compile(r"((?:qo|[oldry]|ch|sh|)[ktpf])(e*(?!h).+)")
SETTINGS = 68
DRAWS = 300

Word = tuple[str, str]
Tally = tuple[int, int, int, int]


def main() -> None:
    for reading in ("remotefox", "it"):
        pages, paragraphs = {}, []
        for page in sources.pages(reading, language="B"):
            found = [[m.groups() for line in p for w in line if (m := WORD.fullmatch(w.written))] for p in page.paragraphs]
            paragraphs.append([words for words in found if len(words) > 1])
            pages[page.name] = [word for words in found for word in words]
        print(f"\nreading {reading}: {sum(map(len, pages.values()))} words with a tall sign on {len(pages)} pages")
        rng = random.Random(1)
        show("inside a page", [[words] for words in pages.values()], pages, rng)
        show("inside a paragraph", paragraphs, pages, rng)
        for share in (1.0, 0.25):
            planted = {name: plant(words, list(pages.values()), share, rng) for name, words in pages.items()}
            show(f"planted {share:.0%}, page", [[words] for words in planted.values()], planted, rng)
    print_words(pages)


def show(name: str, groups: list[list[list[Word]]], pages: dict[str, list[Word]], rng: random.Random) -> None:
    """Print the binding of head and tail inside the units and between pages, with the spread over drawn pages."""
    inside = [add([tally(words) for words in units]) for units in groups]
    alone = [tally(words) for words in pages.values()]
    whole = tally([word for words in pages.values() for word in words])
    between = tuple(a - b for a, b in zip(whole, add(alone), strict=True))
    drawn = sorted(bind(add(rng.choices(inside, k=len(inside)))) for _ in range(DRAWS))
    low, high = drawn[DRAWS // 40], drawn[-DRAWS // 40]
    print(f"  {name:20} {bind(add(inside)):5.2f} times chance ({low:.2f} to {high:.2f}); between pages {bind(between):.2f}")


def tally(words: list[Word]) -> Tally:
    """Count pairs of words: all, with the same head, with the same tail, with both."""
    kinds = ([len(words)], Counter(h for h, _ in words).values(), Counter(t for _, t in words).values(), Counter(words).values())

    return tuple(sum(n * (n - 1) // 2 for n in counts) for counts in kinds)


def add(tallies: list[Tally]) -> Tally:
    return tuple(map(sum, zip(*tallies, strict=True))) if tallies else (0, 0, 0, 0)


def bind(counts: Tally) -> float:
    every, head, tail, both = counts

    return both * every / (head * tail)


def plant(words: list[Word], pages: list[list[Word]], share: float, rng: random.Random) -> list[Word]:
    """Write a share of the words of a page from a list of settings of this page alone."""
    heads, tails = zip(*rng.choices([word for page in pages for word in page], k=SETTINGS), strict=True)
    settings = list(zip(heads, rng.sample(tails, len(tails)), strict=True))

    return [rng.choice(settings) if rng.random() < share else word for word in words]


def print_words(pages: dict[str, list[Word]]) -> None:
    for name in ("f85r1", "f66r"):
        words = pages[name]
        print(f"  {name}: {len(words)} words with a tall sign, {len(set(words))} different")
        tails = {}
        for head, tail in words:
            tails.setdefault(head, Counter())[tail] += 1
        for head in ("qok", "ok", "ot"):
            print(f"    {head} + " + " ".join(f"{tail}{n if n > 1 else ''}" for tail, n in tails[head].most_common(12)))


if __name__ == "__main__":
    main()
