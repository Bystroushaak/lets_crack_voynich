"""
Check the fingertip model against the original writer, including every legal starting state.
"""

import finger
import random
import read54
import readqor
import readwolf
from common import write
from common import output
from itertools import product
from itertools import combinations

SEED = 173568
PAIRS = (
    (finger.WOLF, None, readwolf.NAMES),
    (finger.AD, read54.SHORT, finger.AD_NAMES),
    (finger.DIRECT, read54.DIRECT, read54.ABC),
    (finger.QOR, readqor.Block(), read54.ABC),
    (finger.ALT, readqor.Block("cht"), read54.ABC),
)


def reference(card, names):
    if card is None:
        return (list(range(1, 69)), lambda s: 1 + (53 - s) % 17, readwolf.encode, readwolf.decode)
    homes = range(read54.slot(card.home), 69, 17)
    states = list(product(range(1, 69), homes))
    return (
        states,
        lambda state: read54.cycle(53 + state[1] - state[0]),
        lambda text, state: card.encode(text, state, names),
        lambda text, state: card.decode(text, state, names),
    )


def lower_bound(wheel, states, encode, observe):
    """Refine the partition and give a distinguishing continuation for every distinct pair."""
    letters = read54.ABC
    moves = {s: {c: encode(c, s) for c in letters} for s in states}
    reached = {states[0]}
    while True:
        after = reached | {j for s in reached for _, j in moves[s].values()}
        if reached == after:
            break
        reached = after
    classes = {s: 0 for s in states}
    sizes = [1]
    while True:
        ids = {}
        new = {}
        for s in states:
            key = tuple((w, classes[j]) for w, j in moves[s].values())
            new[s] = ids.setdefault(key, len(ids))
        if new == classes:
            break
        classes = new
        sizes.append(len(ids))
    for a, b in combinations(states, 2):
        assert (observe(a) == observe(b)) == (classes[a] == classes[b])
    assert len({observe(a) for a in reached}) == len(wheel.sectors)
    assert sizes[-1] == len(wheel.sectors)
    representatives = {observe(s): s for s in states}
    inputs = []
    for p, q in combinations(sorted(representatives), 2):
        a, b = representatives[p], representatives[q]
        for n in range(1, len(sizes)):
            for candidate in product(letters, repeat=n):
                w = "".join(candidate)
                left = encode(w, a)[0]
                right = encode(w, b)[0]
                if left != right:
                    assert wheel.use(w, p)[0] == left
                    assert wheel.use(w, q)[0] == right
                    inputs.append({"key": wheel.name, "first": p, "second": q, "word": w, "left": left, "right": right})
                    break
            else:
                continue
            break
        else:
            raise AssertionError((p, q))
    return sizes, inputs


def altered(wheel):
    results = []
    for control in ("one", "mirror"):
        wrong = 0
        first = 0
        second = 0
        for top in wheel.sectors:
            rim = wheel.put(top.number)
            for letter in read54.ABC:
                _, _, a, right = wheel.move(rim, letter)
                _, _, b, bad = wheel.move(rim, letter, control)
                wrong += right != bad
                first += a != b
                if right != bad:
                    second += sum(wheel.move(right, c)[2] != wheel.move(bad, c, control)[2] for c in read54.ABC)
        results.append(
            {
                "key": wheel.name,
                "control": control,
                "actions": len(wheel.sectors) * 17,
                "different_end": wrong,
                "different_first": first,
                "different_second": second,
            }
        )
        assert not first
        if control == "mirror":
            assert wrong and second
        else:
            assert wrong == (0 if wheel is finger.WOLF else 51)
    return results


def long_check(wheel, card, names):
    states, observe, encode, decode = reference(card, names)
    rng = random.Random(SEED)

    def compare(msg, s, top):
        ink, end = encode(msg, s)
        assert decode(ink, s) == (msg, end)
        assert wheel.use(msg, top) == (ink, observe(end))
        assert wheel.use(ink, top, True) == (msg, observe(end))

    for s in states:
        top = observe(s)
        for letter in names:
            compare(letter, s, top)
            for follower in names:
                compare(letter + follower, s, top)
        compare("".join(rng.choices(names, k=1200)), s, top)
    sizes, examples = lower_bound(wheel, states, encode, observe)
    summary = {
        "key": wheel.name,
        "starts": len(states),
        "single": 17 * len(states),
        "double": 289 * len(states),
        "long": len(states),
        "size": 1200,
        "levels": " ".join(map(str, sizes)),
        "witnesses": len(examples),
    }
    print(summary, flush=True)
    return summary, examples


def trial(name, wheel, top, text, read=False, expected=None):
    value, end = wheel.use(text, top, read)
    wanted = "".join(text.split()) if read else read54.fold(text)
    assert wheel.use(value, top, not read) == (wanted, end)
    if expected is not None:
        assert (value, end) == expected
    moves = list(wheel.events(text, top, read))
    assert moves == list(wheel.events(value, top, not read))
    for i, (before, letter, nail, mark, target, after) in enumerate(moves, 1):
        yield {
            "key": wheel.name,
            "test": name,
            "step": i,
            "line": before.number,
            "shows": before.letter,
            "letter": letter,
            "finger": nail,
            "mark": mark,
            "bring": target,
            "finish": after.number,
            "next": after.letter,
        }


def run(folder):
    examples = []
    tests = []
    controls = []
    traces = []
    for wheel, card, names in PAIRS:
        record, certificates = long_check(wheel, card, names)
        tests.append(record)
        examples.extend(certificates)
        controls.extend(altered(wheel))
        if card is None:
            traces.extend(trial("call", wheel, 1, "al lupo", False, ("keedyqo", 1)))
            traces.extend(
                trial("cry", wheel, 4, "re al lupo al lupo al lupo e", False, ("al" + "qokeedy" * 3 + "qot", 4))
            )
            traces.extend(trial("line", wheel, 2, readwolf.LINE, True, (readwolf.decode(readwolf.LINE)[0], 4)))
        else:
            manuscript = read54.ROW if not wheel.bench else "".join(readqor.LINES)
            msg, stop = card.decode(manuscript, names=names)
            _, observe, _, _ = reference(card, names)
            traces.extend(
                trial("line", wheel, observe((card.start, card.home)), manuscript, True, (msg, observe(stop)))
            )
            if wheel is finger.AD:
                traces.extend(trial("twice", wheel, 35, "ad uno ad uno", False, ("keodyqokeodyqokar", 35)))
    write(folder / "finger_trace.tsv", traces)
    write(folder / "finger_checks.tsv", tests)
    write(folder / "finger_witnesses.tsv", examples)
    write(folder / "finger_controls.tsv", controls)
    print(controls, flush=True)


if __name__ == "__main__":
    run(output(__doc__))
