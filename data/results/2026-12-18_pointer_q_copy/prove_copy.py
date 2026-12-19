"""
Check the q copy by raw splitting, local cases and planted input.

Lengths and final settings are supplied only in the impossibility
example. The positive controls give the reader only its starting arm.
Compare natural Latin words with shuffled letters of matching length.

Run from data/ with PYTHONPATH=../scripts
python results/2026-12-18_pointer_q_copy/prove_copy.py
"""

from __future__ import annotations

import argparse

from q_copy import ALL
from q_copy import arm
from q_copy import cut
from box import sources
from q_copy import HERE
from q_copy import emit
from q_copy import read
from pathlib import Path
from q_copy import Slots
from q_copy import TABLE
from q_copy import reach
from q_copy import DELAYS
from q_copy import pieces
from q_copy import options
from itertools import product
from collections import Counter
from q_copy import unrestricted
from box.plaintext import latin17
from box.control.streams import rng
from collections.abc import Iterator


def forced() -> list[str]:
    """The two common targets force two P3 choices for any one-contact lookahead."""
    log = []
    for word, target in (("qokain", (1, 10, 9, 8)), ("qokaiin", (1, 12, 9, 8))):
        raw = [(p, xs) for p in range(1, 5) for xs in unrestricted(word, p)]
        assert raw == [(3, target)]
        log.append(f"Only unrestricted split of {word} from any arm, P3 {' '.join(pieces(3,target))}.")

    left = (1, 10, 9, 14, 3)
    right = (1, 12, 7, 11, 12)
    for x in range(1, 18):
        a, b = left + (x,), right + (x,)
        assert emit(3, a, "I586") == emit(3, b, "I586")
        assert emit(3, a) != emit(3, b)
        assert len(a) == len(b) and a[0] == b[0] and a[-1] == b[-1]
        assert arm(3, len(a) - 1) == 2

    for xs in (left + (11,), right + (11,)):
        log.append(f"Inputs {xs}. I586 {' '.join(pieces(3,xs,'I586'))}. New {' '.join(pieces(3,xs))}.")
    log.append("The same final setting holds for all 17 sixth inputs and every initial follower position.")
    for word, target in (("qokeol", (1, 5, 10, 14)), ("qokeedy", (1, 6, 2, 1, 10, 16))):
        raw = [(p, xs) for p in range(1, 5) for xs in unrestricted(word, p)]
        assert raw == [(3, target)]
        assert read(3, word, "three") == target
        log.append(f"Only unrestricted split of {word} from any arm, P3 {' '.join(pieces(3,target,'I586'))}.")

    for x in range(1, 18):
        a, b = (1, 5, 10, 6, 4, 4, x), (1, 6, 2, 2, 10, 14, x)
        assert emit(3, a, "I586") == emit(3, b, "I586")
        assert emit(3, a, "three") != emit(3, b, "three")
        assert len(a) == len(b) and a[0] == b[0] and a[-1] == b[-1]

    for xs in ((1, 5, 10, 6, 4, 4, 7), (1, 6, 2, 2, 10, 14, 7)):
        log.append(f"Inputs {xs}. I586 {' '.join(pieces(3,xs,'I586'))}. Three {' '.join(pieces(3,xs,'three'))}.")
    log.append("The same final setting holds for all 17 seventh inputs and every initial follower position.")
    return log


def local() -> list[str]:
    """
    Check every suffix of up to four contacts, including a return to P3.
    Longer strings are accounted for by the prefix argument in the notes.
    """
    assert all(not a.startswith(b) for row in TABLE for i, a in enumerate(row) for j, b in enumerate(row) if i != j)
    assert not any(t.startswith("i") for t in TABLE[3])
    assert "y" not in TABLE[0]
    assert [t for t in TABLE[1] if t.startswith(("k", "d", "t"))] == ["dar", "ka", "dal"]
    assert {t for t in TABLE[1] if t.startswith("o")} == {"ok", "od", "ot"}
    assert [t for t in TABLE[0] if t.startswith("a")] == ["a"]
    counts = Counter()
    for n in range(5):
        for suffix in product(range(1, 18), repeat=n):
            xs = (1,) + suffix
            w = emit(3, xs)
            assert cut(w) == pieces(3, xs)[0]
            assert read(3, w) == xs
            for method in DELAYS:
                assert read(3, emit(3, xs, method), method) == xs
            counts[n] += 1

    for p in range(1, 5):
        for v in range(1, 18):
            tail = (1, 12, 9, v, 1, 6, 11, v, 1, 9, 11, v, 1, 16)
            xs = (v,) * ((p - 3) % 4) + tail
            for method in ("shared", *DELAYS):
                assert read(p, emit(p, xs, method), method) == xs

    log = [
        f"P3/1 with {n} further contacts, {count} correct under shared and all delay rules."
        for n, count in counts.items()
    ]
    log.append(f"Conservative EVA character limits at q, {[(m,reach(m)) for m in DELAYS]}.")
    return log


def latin_words() -> Iterator[Slots]:
    for row in sources.corpora.words("latin", tokenizer="model", only=latin17.PLANT_TEXT):
        for word in row:
            xs = tuple(k + 1 for k in latin17.fold(word))
            if xs:
                yield xs


def controls() -> list[str]:
    data = latin_words()
    tally = Counter()
    for trial in range(5000):
        xs = next(data)
        draw = rng(600, "check", trial)
        p = draw.randint(1, 4)
        permuted = list(xs)
        draw.shuffle(permuted)
        for label, seq in (("Latin", xs), ("shuffled", tuple(permuted))):
            for method in ALL:
                w = emit(p, seq, method)
                candidates = [slots for a, slots in options(w, method) if a == p]
                assert seq in candidates
                if method == "shared" or method in DELAYS:
                    assert read(p, w, method) == seq and candidates == [seq]

                tally[label, method] += len(candidates) == 1

    log = [f"Unique of 5000 words with the correct arm, {latin17.PLANT_TEXT} and its matched shuffle."]
    log.extend(f"{label} {method} {n}" for (label, method), n in tally.items())
    return log


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=HERE)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    lines = forced() + local() + controls()
    print(*lines, sep="\n")
    (args.out / "proof.txt").write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
