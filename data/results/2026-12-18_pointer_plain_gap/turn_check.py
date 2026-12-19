"""
Check the proposed pen lifts and replay I595 and I592 examples.

Prove the short rule with disjoint prefixes of the table, then take
each permitted lift on natural and shuffled Latin input. The reader
gets the initial settings. A route is recovered if it occurs among
the results. Unique recovery additionally requires one input string.

Run from data/ with PYTHONPATH=../scripts
python results/2026-12-18_pointer_plain_gap/turn_check.py
"""

from __future__ import annotations

import argparse

from motion import HERE
from motion import Slots
from motion import Words
from motion import Groups
from motion import Reading

from box import sources
from survey import save
from narrow import CASES
from pathlib import Path
from opposite import TABLE
from clockwise import short
from clockwise import active
from clockwise import allowed
from survey import paragraphs
from clockwise import POLICIES
from turn_survey import replay
from clockwise import read_turn
from collections import Counter
from clockwise import write_turn
from turn_survey import examples
from box.plaintext import latin17
from box.control.streams import rng
from collections import defaultdict
from collections.abc import Iterator


def disjoint() -> list[str]:
    """The first two contacts suffice for the active alternatives starting o or d."""
    output = []
    for p, first, other in ((2, "o", 4), (4, "d", 2)):
        begin = set()
        for v in range(17):
            for x in range(1, 18):
                a = active(p, v, x)
                t = TABLE[a - 1][x - 1]
                if not t.startswith(first):
                    continue

                assert len(t) >= 2
                for piece in TABLE[(a - 2) % 4]:
                    begin.add(t + piece)

        assert short(p, (10,))
        excluded = []
        for x, t in enumerate(TABLE[other - 1], 1):
            if not short(p, (10, x)):
                excluded.append(x)
                continue

            text = first + t
            prefix = text[:3] if text.startswith("da") else text[:2]
            assert not any(w.startswith(prefix) for w in begin)

        output.append(
            f"After P{p}, before {first}, excluded second inputs {excluded}. All allowed beginnings disjoint."
        )
    return output


def latin() -> Iterator[Slots]:
    for row in sources.corpora.words("latin", tokenizer="model", only=latin17.PLANT_TEXT):
        for w in row:
            xs = tuple(v + 1 for v in latin17.fold(w))
            if xs:
                yield xs


def plant(start: int, words: Groups, phase: int, policy: str) -> tuple[Words, Reading]:
    """First mark possible lifts, then omit the ones rejected by this policy."""
    reverse = policy == "reverse"
    recorded, state = write_turn(start, words, "A" * (len(words) - 1), phase, reverse)
    pieces = []
    actions = []
    prior = []
    arm, v = start, phase
    for i, word in enumerate(words):
        if i:
            arm = active(arm, v, word[0], reverse)
            actions.append("A")
            prior.append(0)

        cut = 0
        for j in range(1, len(word)):
            if not arm % 2 and word[j] == 10:
                pieces.append(word[cut:j])
                actions.append("C")
                prior.append(arm)
                cut = j

            arm = (arm - 2) % 4 + 1

        pieces.append(word[cut:])
        v = (v + word[-1] - word[0]) % 17

    text, end = write_turn(start, tuple(pieces), "".join(actions), phase, reverse)
    visible = list(text)
    assert end == state and "".join(recorded) == "".join(visible)
    for i in reversed(range(len(actions))):
        if actions[i] == "A":
            continue

        following = visible[i + 2][0] if i + 2 < len(visible) else ""
        if allowed(policy, prior[i], pieces[i + 1], visible[i + 1], following):
            continue

        pieces[i] += pieces.pop(i + 1)
        visible[i] += visible.pop(i + 1)
        actions.pop(i)

    reading = Reading(start, tuple(pieces), "".join(actions), state)
    replay(tuple(visible), reading, policy, phase)
    return tuple(visible), reading


def controls() -> list[dict]:
    counts = defaultdict(Counter)
    data = latin()
    for trial in range(500):
        words = tuple(next(data) for _ in range(5))
        random = rng(597, "turn-plant", trial)
        arm = random.randint(1, 4)
        phase = random.randrange(17)
        for label in ("Latin", "shuffled"):
            if label == "shuffled":
                symbols = list(sum(words, ()))
                random.shuffle(symbols)
                seq = iter(symbols)
                words = tuple(tuple(next(seq) for _ in w) for w in words)

            for policy in POLICIES:
                visible, known = plant(arm, words, phase, policy)
                results = list(read_turn(visible, policy, phase, arm))
                assert known in results
                for r in results:
                    replay(visible, r, policy, phase)

                counts[label, policy].update(
                    recovered=1,
                    lifts=known.gaps.count("C"),
                    unique_route=int(len(results) == 1),
                    unique_input=int(len({r.letters for r in results}) == 1),
                    unique_actions=int(len({r.gaps for r in results}) == 1),
                    given_actions=int(len({r.letters for r in results if r.gaps == known.gaps}) == 1),
                )

    return [dict(text=label, policy=policy, **stats) for (label, policy), stats in counts.items()]


def trials() -> list[dict]:
    records = []
    zl = paragraphs("zl")
    it = paragraphs("it")
    for ex in examples():
        loc = ex["loc"]
        words = (ex["first"], ex["second"])
        assert zl[loc].words[:2] == it[loc].words[:2] == words
        assert zl[loc].breaks[1] == it[loc].breaks[1] == " "
        for policy in POLICIES:
            counts = Counter()
            for v in range(17):
                rs = list(read_turn(words, policy, v))
                for r in rs:
                    replay(words, r, policy, v)
                    counts[r.gaps] += 1

            records.append({"loc": loc, "words": " ".join(words), "policy": policy, "A": counts["A"], "C": counts["C"]})

    for name, n in (("free", 15), ("short", 14), ("whole", 15)):
        assert sum(r["A"] + r["C"] for r in records if r["policy"] == name) == 17 * n
    return records


def old_pairs() -> list[dict]:
    checks = []
    for loc, good, bad in CASES:
        for policy in POLICIES:
            readings = []
            for text in (good, bad):
                words = tuple(text.split())
                rs = list(read_turn(words, policy))
                for r in rs:
                    replay(words, r, policy)
                readings.append(len(rs))
            checks.append({"loc": loc, "policy": policy, "prior": readings[0], "moved": readings[1]})
    return checks


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=HERE)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    notes = disjoint()
    notes.append(f"500 groups of 5 words from {latin17.PLANT_TEXT}, alphabet {latin17.LETTERS17}.")
    save(args.out / "turn_plant.tsv", controls())
    save(args.out / "turn_examples.tsv", trials())
    save(args.out / "turn_pairs.tsv", old_pairs())
    (args.out / "turn_proof.txt").write_text("\n".join(notes) + "\n")
    print(*notes, sep="\n")


if __name__ == "__main__":
    main()
