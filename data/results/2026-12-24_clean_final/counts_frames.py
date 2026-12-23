"""
Do the front and the back of a word go together, as the frames around `k e` on rings 1 and 3 do?

A word is cut into a front, a core (a tall sign and the run of `e` after it) and a back. The wheel has `o kee od`,
`l kee ol`, `d ke dar` and `r ke dam` (RemoteFox's frames). The information shared by two parts is compared with the
second part dealt again among the words of the page, which leaves only what the page itself makes.

Run with the scripts of the larger project on the path:
PYTHONPATH=<project>/scripts python3 counts_frames.py
"""

import re
import math
import random
import argparse
from box import sources
from collections import Counter

WORD = re.compile(r"(qo|[oldry]|ch|sh|)([ktpf])(e*)((?!h).+)")
WHEEL_FRAMES = {"o": "od", "l": "ol", "d": "ar", "r": "am"}
PAIRS = (("front", "back"), ("front", "tall"), ("front", "run"), ("tall", "back"), ("run", "back"), ("tall", "run"))

Parts = dict[str, str]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rounds", type=int, default=200)
    args = parser.parse_args()

    for reading in ("remotefox", "it"):
        pages = {page.name: find_words(page) for page in sources.pages(reading, language="B")}
        words = [word for page in pages.values() for word in page]
        print(f"\nreading {reading}: {len(words)} words")
        print_frames(words)
        for left, right in PAIRS:
            print_shared(pages, left, right, random.Random(1), args.rounds)


def find_words(page: sources.Page) -> list[Parts]:
    found = [WORD.fullmatch(word.written) for word in page.words()]

    return [{"front": m[1], "tall": m[2], "run": m[3], "back": m[4]} for m in found if m]


def print_frames(words: list[Parts]) -> None:
    table = Counter()
    for word in words:
        front = "o" if word["front"] == "qo" else word["front"]
        ending = next((end for end in WHEEL_FRAMES.values() if word["back"] in (end, f"d{end}")), None)
        if front in WHEEL_FRAMES and ending:
            table[front, ending] += 1
    for front in WHEEL_FRAMES:
        print(f"  front {front}: " + ", ".join(f"{end} {table[front, end]}" for end in WHEEL_FRAMES.values()))


def print_shared(pages: dict[str, list[Parts]], left: str, right: str, rng: random.Random, rounds: int) -> None:
    real = find_shared([(word[left], word[right]) for words in pages.values() for word in words])
    dealt = []
    for _ in range(rounds):
        pairs = []
        for words in pages.values():
            rights = [word[right] for word in words]
            rng.shuffle(rights)
            pairs.extend(zip((word[left] for word in words), rights, strict=True))
        dealt.append(find_shared(pairs))
    size = min(find_entropy([w[part] for words in pages.values() for w in words]) for part in (left, right))
    mean = sum(dealt) / rounds
    print(
        f"  {left:5} with {right:5} {real:.3f} bits, dealt inside the page {mean:.3f} (largest {max(dealt):.3f});"
        f" above it {real - mean:.3f} of at most {size:.2f}"
    )


def find_shared(pairs: list[tuple[str, str]]) -> float:
    lefts, rights = zip(*pairs, strict=True)

    return find_entropy(lefts) + find_entropy(rights) - find_entropy(pairs)


def find_entropy(values: list) -> float:
    total = len(values)

    return -sum(n / total * math.log2(n / total) for n in Counter(values).values())


if __name__ == "__main__":
    main()
