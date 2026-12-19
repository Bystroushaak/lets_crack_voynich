"""
Check the f66r.54 instruments, the ordinary alphabet, the margins and the first missing word.
"""

import random
import string
from fixed54 import Y
from read54 import ABC
from read54 import ROW
from read54 import fold
from read54 import slot
from common import WHEEL
from common import folio
from common import steps
from common import write
from inner54 import cuts
from read54 import CARDS
from read54 import cycle
from short54 import LINE
from common import output
from common import latin17
from fixed54 import options
from bodies_next import show
from short54 import validate
from inner54 import collision
from inner54 import footprint
from itertools import product
from inner54 import restricted
from collections import Counter
from inner54 import prefix_free

SEED = 660055
CHOSEN = "bcfsehulodigmnrat"
TARGET = "egni ad uno ad uno s"
STROKES = ["ke", "o", "d", "y", "qo", "ke", "o", "d", "y", "qokar"]


def starts(card):
    return tuple(product(range(1, 69), range(slot(card.home), 69, 17)))


def stage(card, words, state):
    for i, word in enumerate(words):
        answer = card.decode(word, state)
        if answer is None:
            return i
        state = answer[1]
    return len(words)


def details(n, card):
    marks = {w for p, r, w in card.marks}
    assert len(marks) == 17 and not collision(frozenset(marks))
    assert prefix_free(marks) == (n == 28)
    assert options()[n][0] <= marks
    for i, (p, r, w) in enumerate(card.marks, 1):
        assert slot(p) == i
        cell = WHEEL.on_spoke(p - 1)[r]
        assert any(w == "".join(cell.signs[cell.under : k]) for k in range(cell.under + 1, len(cell.signs) + 1))
        item = "".join(cell.signs)
        yield {
            "n": n,
            "slot": i,
            "letter": ABC[i - 1],
            "chosen": CHOSEN[i - 1] if n == 26 else "",
            "place": p,
            "glyph": WHEEL.row[p - 1],
            "ring": r,
            "mark": w,
            "item": item,
        }
    # A shorter mark can never be followed by the missing suffix of
    # a longer one. Here it suffices to inspect the first subsequent mark.
    for a, b in product(marks, repeat=2):
        if a == b or not b.startswith(a):
            continue
        extra = b[len(a) :]
        assert not any(extra.startswith(u) or u.startswith(extra) for u in marks | {card.short, "qokar"})


def trial(n, card):
    rng = random.Random(SEED + n)
    assert fold(string.ascii_lowercase) == show(bytes(latin17.fold(string.ascii_lowercase)))
    moves = []
    for s, h in starts(card):
        state = s, h
        for c in ABC:
            p, r, u, stop = card.turn(state, c, ABC)
            assert ABC[(p - 1) % 17] == c
            assert stop[0] == 1 + steps(h - 1, 0)[0][s - 1][p - 1]
            assert ((stop[0] - 53) % 17 == 0) == (r == 1)
            placed = stop[0] if r == 1 else p
            mark = WHEEL.on_spoke(placed - 1)[r]
            assert any(u == "".join(mark.signs[mark.under : k]) for k in range(mark.under + 1, len(mark.signs) + 1))
            if r == 1:
                assert stop[0] == 53 and (stop[1] - 1) // 17 == (p - 1) // 17
                assert (u == "qokar") == (WHEEL.row[p - 1] == "p")
                assert u == "qokar" or u == card.short
            else:
                assert stop[1] == card.home
            assert card.decode(u, state) == (c, stop)
            for x in ABC:
                msg = c + x
                text, end = card.encode(msg, state)
                assert card.decode(text, state) == (msg, end)
            moves.append(
                {
                    "n": n,
                    "s": s,
                    "h": h,
                    "letter": c,
                    "pos": p,
                    "ring": r,
                    "word": u,
                    "outer": stop[0],
                    "inner": stop[1],
                }
            )
        msg = "".join(rng.choices(ABC, k=1200))
        encoded, finish = card.encode(msg, state)
        assert card.decode(encoded, state) == (msg, finish)
    return moves


def main_trace(n, card):
    names = CHOSEN if n == 26 else ABC
    result = card.decode(ROW, names=names)
    message, end = result
    assert len(message) == n and card.encode(message, names=names) == ("".join(LINE), end)
    assert list(card.walk(message, False, names=names)) == list(card.walk("".join(LINE), True, names=names))
    state = card.start, card.home
    history = []
    cells = []
    turn = 0
    at = 0
    for i, w in enumerate(LINE, 1):
        initial = state
        actions = []
        letters = []
        events = card.walk(w, True, state, names)
        for (s, h), c, p, r, u, state in events:
            turn += 1
            q = cycle(53 + h - s)
            history.append(
                {
                    "n": n,
                    "word": i,
                    "turn": turn,
                    "outer": s,
                    "inner": h,
                    "under53": q,
                    "letter": c,
                    "pos": p,
                    "ring": r,
                    "mark": u,
                    "stop": state[0],
                    "reset": state[1],
                    "glyph": WHEEL.row[p - 1],
                    "offset": at,
                }
            )
            at += len(u)
            actions.append(u)
            letters.append(c)
        assert tuple(actions) == options()[n][1][w] and "".join(actions) == w
        cells.append(
            {
                "n": n,
                "word": i,
                "written": w,
                "plain": "".join(letters),
                "cuts": "|".join(actions),
                "s": initial[0],
                "h": initial[1],
                "stop": state[0],
                "reset": state[1],
            }
        )
    assert state == end and turn == n and at == len("".join(LINE))
    if n == 26:
        assert message.startswith(fold(TARGET))
        assert "".join(t["letter"] for t in history[4:14]) == "adunoaduno"
        assert [t["mark"] for t in history[4:14]] == STROKES
        assert [t["pos"] for t in history if t["ring"] == 1] == [22, 45, 9, 43, 49]
        assert {k: history[k - 1]["glyph"] for k in (9, 14)} == {9: "f", 14: "p"}
        assert card.encode(TARGET, names=names) == ("".join(LINE[:5]), (5, 1))
        assert card.encode("e", (5, 1), names) == ("m", (9, 1))
    return cells, history


def margins(n, card):
    first = folio("f66r", "remotefox")
    target = tuple(t.written for t in first["f66r.55"])
    assert target[:6] == ("ykeeody", "choekeey", "okeody", "chekeody", "qokeey", "dyky")
    for y in range(1, 69):
        initial = y, card.home
        for line in (53, 54, 55, 56):
            words = tuple(t.written for t in first[f"f66r.{line}"])
            for left in ((), ("qor",)) if line in (54, 55, 56) else ((),):
                seq = left + words
                j = stage(card, seq, initial)
                answer = card.decode(" ".join(seq[:j]), initial)
                assert answer and card.encode(answer[0], initial) == ("".join(seq[:j]), answer[1])
                yield {
                    "n": n,
                    "outer": y,
                    "sign": WHEEL.row[y - 1],
                    "line": line,
                    "left": "".join(left),
                    "complete": int(j == len(seq)),
                    "passed": j - len(left),
                    "next": seq[j] if j < len(seq) else "",
                    "letters": answer[0],
                    "end": answer[1][0],
                }


def blocked():
    terms, _ = options()[26]
    for word in ("qokeey", "qokeedy", "choekeey"):
        for t in cuts(word):
            required = terms | footprint(t)
            assert "e" in required or "kee" in required
            cause = "extra e" if "e" in required else "third ke"
            if cause == "extra e":
                assert collision(required) and {"k", "ke", "e"} <= required
            else:
                assert restricted(required)
            yield {"word": word, "cuts": "|".join(t), "cause": cause}


def run(folder):
    validate()
    marks = []
    contacts = []
    words = []
    trace = []
    local = []
    for n, card in CARDS.items():
        marks.extend(details(n, card))
        contacts.extend(trial(n, card))
        cells, history = main_trace(n, card)
        words.extend(cells)
        trace.extend(history)
        scores = list(margins(n, card))
        local.extend(scores)
        for tag in ("", "qor"):
            sample = [w for w in scores if w["left"] == tag and w["line"] == 54 and w["complete"]]
            print(
                n,
                tag or "plain",
                len(sample),
                "starts",
                Counter(w["sign"] for w in sample),
                "on y",
                [(w["outer"], w["letters"]) for w in sample if w["outer"] in Y],
                flush=True,
            )
    assert len(contacts) == 9248
    for label, rows in (
        ("marks", marks),
        ("contacts", contacts),
        ("words", words),
        ("trace", trace),
        ("starts", local),
        ("blocked", list(blocked())),
    ):
        write(folder / ("card54_" + label + ".tsv"), rows)
    print("Both complete readers checked against the wheel, 157216 double moves and 544 long messages", flush=True)


if __name__ == "__main__":
    run(output(__doc__))
