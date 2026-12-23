"""
Thirteenth model: the geometry of f57v, but the inscriptions are found from the text.

RemoteFox's reading of 23 December 2026: f57v shows another configuration of the same procedure, not the one the text was
written with. A word is one piece from every ring, taken in the order of the rings; a piece may be empty. Every ring
has a limited number of places, no two alike, and is turned by itself. The pieces are found by likelihood: from all
cuts of all words, with the least needed pieces taken off the rings until the places suffice.
"""

import math
import random
import numpy as np
from itertools import combinations_with_replacement
from collections import Counter
from dataclasses import dataclass

Signs = tuple[str, ...]
Pieces = tuple[Signs, ...]
Rings = tuple[dict[Signs, float], ...]
LONGEST_PIECE = 6
SETTLING = 60
UNWRITTEN = 2.0**-30


@dataclass(frozen=True)
class Cuts:
    """All cuts of all words: the word of every cut and, for every ring, the number of its piece."""

    words: list[Signs]
    counts: np.ndarray
    owner: np.ndarray
    numbers: np.ndarray
    names: list[list[Signs]]


def write(pieces: Pieces) -> Signs:
    return tuple(sign for piece in pieces for sign in piece)


def read(word: Signs, rings: Rings) -> Pieces:
    """
    Return the most usual way in which the rings write the word.

    Raises:
        ValueError: When they cannot write it.
    """
    ways = find_ways(word, rings)
    if not ways:
        raise ValueError(f"no way to write {''.join(word)}")

    return max(ways, key=lambda way: (weigh(way, rings), way))


def is_clear(pieces: Pieces, rings: Rings) -> bool:
    """Tell whether the reader gets back the pieces the writer took."""
    return read(write(pieces), rings) == pieces


def find_ways(word: Signs, rings: Rings) -> list[Pieces]:
    return [way for way in cut(word, len(rings)) if all(piece in ring for piece, ring in zip(way, rings, strict=True))]


def weigh(pieces: Pieces, rings: Rings) -> float:
    return math.prod(ring[piece] for piece, ring in zip(pieces, rings, strict=True))


def cut(word: Signs, count: int) -> list[Pieces]:
    cuts = []
    for places in combinations_with_replacement(range(len(word) + 1), count - 1):
        edges = (0, *places, len(word))
        pieces = tuple(word[a:b] for a, b in zip(edges, edges[1:], strict=False))
        if count == 1 or max(map(len, pieces)) <= LONGEST_PIECE:
            cuts.append(pieces)

    return cuts


def find_cuts(words: Counter[Signs], count: int) -> Cuts:
    index = [{} for _ in range(count)]
    owner, numbers = [], []
    for number, word in enumerate(words):
        for pieces in cut(word, count):
            owner.append(number)
            numbers.append([found.setdefault(piece, len(found)) for piece, found in zip(pieces, index, strict=True)])

    return Cuts(
        list(words), np.array(list(words.values()), float), np.array(owner), np.array(numbers), [list(i) for i in index]
    )


def learn(cuts: Cuts, places: int, seed: int) -> tuple[Rings, float]:
    """
    Find rings with at most `places` pieces each; return them and the log2 likelihood of the text.

    A piece is taken off a ring when the text can do without it at the lowest price, a few at a time.
    """
    rng = np.random.default_rng(seed)
    count = cuts.numbers.shape[1]
    shares = [rng.uniform(0.5, 1.5, len(names)) for names in cuts.names]
    shares = [share / share.sum() for share in shares]
    limits = [len(names) for names in cuts.names]
    pairs = [np.unique(cuts.owner * len(n) + cuts.numbers[:, r], return_inverse=True) for r, n in enumerate(cuts.names)]
    left = SETTLING
    while left:
        weights, sums = weigh_cuts(cuts, shares)
        used = weights * np.divide(cuts.counts, sums, out=np.zeros_like(sums), where=sums > 0)[cuts.owner]
        shares = [np.bincount(cuts.numbers[:, ring], used, len(share)) for ring, share in enumerate(shares)]
        shares = [share / share.sum() for share in shares]
        if left > SETTLING - 15 or max(limits) <= places:
            left -= 1
            continue
        for ring in range(count):
            if limits[ring] > places:
                weights, sums = weigh_cuts(cuts, shares)
                keep = 0.85 if limits[ring] > 4 * places else 0.96
                limits[ring] = max(places, min(limits[ring] - 1, int(limits[ring] * keep)))
                prices = price_pieces(cuts, pairs[ring], weights, sums, len(shares[ring]))
                shares[ring][np.argsort(-prices)[limits[ring] :]] = 0
                shares[ring] /= shares[ring].sum()
    _, sums = weigh_cuts(cuts, shares)
    rings = tuple(
        {names[i]: float(share[i]) for i in np.argsort(-share) if share[i] > 0}
        for names, share in zip(cuts.names, shares, strict=True)
    )

    return rings, float((cuts.counts * np.log2(np.maximum(sums, UNWRITTEN))).sum())


def weigh_cuts(cuts: Cuts, shares: list[np.ndarray]) -> tuple[np.ndarray, np.ndarray]:
    weights = np.prod([share[cuts.numbers[:, ring]] for ring, share in enumerate(shares)], axis=0)

    return weights, np.bincount(cuts.owner, weights, len(cuts.words))


def price_pieces(
    cuts: Cuts, pairs: tuple[np.ndarray, np.ndarray], weights: np.ndarray, sums: np.ndarray, size: int
) -> np.ndarray:
    """Return the bits the text would cost more without each piece."""
    keys, inverse = pairs
    owner, piece = keys // size, keys % size
    with_piece = np.bincount(inverse, weights, len(keys))
    whole = np.maximum(sums[owner], UNWRITTEN)
    rest = np.maximum(sums[owner] - with_piece, UNWRITTEN)
    rest = np.where(sums[owner] - with_piece < 1e-9 * whole, UNWRITTEN, rest)
    prices = np.bincount(piece, cuts.counts[owner] * np.maximum(np.log2(whole / rest), 0), size)

    return prices + 1e-9 * np.bincount(piece, with_piece * cuts.counts[owner], size)


def plant(rings: Rings, count: int, seed: int) -> list[Signs]:
    """Write words with rings that turn each by itself."""
    rng = random.Random(seed)
    words = []
    while len(words) < count:
        word = write(tuple(rng.choices(list(ring), list(ring.values()))[0] for ring in rings))
        if word:
            words.append(word)

    return words
