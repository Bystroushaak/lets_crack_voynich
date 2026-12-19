"""
Replay the selected 88-move key and the two failed Jacopone alignments.
"""

from line66 import data
from read54 import slot
from common import WHEEL
from common import folio
from common import steps
from common import write
from line66 import MODES
from read54 import cycle
from check54 import trial
from common import output
from qor_chain import MIN
from qor_chain import cut
from readqor import Block
from readqor import LINES
from check54 import starts
from line66 import analyze
from qor_chain import safe
from line66 import shuffled
from qor_words import panel
from line66 import generated
from local54 import spelling
from itertools import product
from qor_source import sequence
from anchor_spokes import PIECES
from bodies_next import read_tsv


def jacopone(folder):
    samples = read_tsv(folder / "qor_samples.tsv")
    assert len(samples) == 2 and {r["start"] for r in samples} == {"192966", "192967"}
    book = "italian_jacopone_da_todi_laude_1490"
    words = list(spelling(book, 192967))
    assert [r["word"] for r in words[2:7]] == ["grida", "amore", "amore", "amore", "tanto"]
    data = {w["at"] + i: c for w in words for i, c in enumerate(w["letters"])}
    counts = []
    for r in samples:
        assert r["book"] == book and r["sample"] == "ordered"
        pat = sequence(r["a"], r["b"], r["c"])
        text = r["letters"]
        assert "".join(data[i + int(r["start"])] for i in range(len(text))) == text
        ia, ib = len(pat[0]), len(pat[1])
        a, b = text[1 : ia + 1], text[ia + 1 : ia + ib + 1]
        assert a in ("daamore", "aamore") and b == "amore"
        extra = a[: -len(b)]
        assert pat[0][len(extra)] == "e"
        # Let any five shifts sum to zero. Then the preceding prefix also sums
        # to zero. The turn on its last letter must therefore be the q override.
        tested = 0
        for home in range(1, 69):
            for h in range(slot(home), 69, 17):
                for values in product(range(17), repeat=len(extra) - 1):
                    changes = values + ((-sum(values)) % 17,)
                    for copies in product(range(4), repeat=len(extra)):
                        s = 53
                        inner = h
                        for change, k in zip(changes, copies, strict=True):
                            p = slot(home + change) + 17 * k
                            prohibited = (p - (53 + inner - s)) % 17 == 0
                            s = 1 + steps(inner - 1, 0)[0][s - 1][p - 1]
                            inner = home
                        assert prohibited and (s - 53) % 17 == 0
                        tested += 1
        counts.append(
            {
                "start": r["start"],
                "reading": r["letters"],
                "first": a,
                "second": b,
                "early": extra,
                "last": pat[0][len(extra)],
                "tested": tested,
                "escape": 0,
            }
        )
    write(folder / "qor_jacopone.tsv", counts)
    write(folder / "qor_jacopone_words.tsv", words)
    print("Premature q", counts, flush=True)


def play(key, it):
    words = panel(key.bench, it, False)
    pieces = cut(MIN, "qok", key.bench, it)
    state = key.start, key.home
    history = []
    source = []
    rows = []
    for i, group in enumerate(words):
        entry = state
        readings = []
        for j, w in enumerate(group):
            answer = key.decode(w, state)
            assert answer
            letters, end = answer
            assert key.encode(letters, state) == (w, end)
            values = list(key.walk(letters, False, state))
            assert values == list(key.walk(key.undo(w), True, state))
            assert tuple(v[4] for v in values) == pieces[i][j]
            for (s, h), c, p, r, u, state in values:
                assert state[0] == steps(h - 1, 0)[0][s - 1][p - 1] + 1
                history.append(
                    {
                        "bench": key.bench,
                        "it": int(it),
                        "line": 54 + i,
                        "word": j + 1,
                        "turn": len(history) + 1,
                        "outer": s,
                        "inner": h,
                        "focus": cycle(53 + h - s),
                        "letter": c,
                        "copy": p,
                        "ring": r,
                        "mark": u,
                        "stop": state[0],
                        "reset": state[1],
                    }
                )
                source.append(c)
            assert state == end
            readings.append(letters)
        under = cycle(53 + entry[1] - entry[0])
        last = cycle(53 + state[1] - state[0])
        rows.append(
            {
                "bench": key.bench,
                "it": int(it),
                "line": 54 + i,
                "start": entry[0],
                "home": entry[1],
                "initial": under,
                "sign": WHEEL.row[under - 1],
                "raw": " ".join(group),
                "letters": " ".join(readings),
                "end": state[0],
                "final": last,
                "shown": WHEEL.row[last - 1],
            }
        )
    joined = "".join(sum(words, ()))
    assert len(source) == 88 - int(it)
    assert key.encode("".join(source)) == (joined, state)
    assert key.decode(joined) == ("".join(source), state)
    assert [r["sign"] for r in rows] == ["y", "d", "o"] and rows[-1]["shown"] == "m"
    print(key.bench, it, [(r["initial"], r["final"]) for r in rows], flush=True)
    return rows, history


def outside(folder, key):
    rest = [s for s in data("remotefox") if s[0] not in ("f66r.54", "f66r.55", "f66r.56")]
    checks = []
    for marker in ("arrow", "q"):
        scores = shuffled(key, list(generated(key, marker)), "plant", (marker, 0, 0))
        assert scores["actual"] == 272 and not scores["at_least"]
        checks.append(scores)
    got = list(analyze(key, "held", rest))
    for mode in MODES:
        scores = shuffled(key, rest, "held", mode)
        assert scores["actual"] == sum(
            x["n"] for x in got if x["eligible"] and (x["indicator"], x["quarters"], x["use_word"]) == mode
        )
        checks.append(scores)
    write(folder / "qor_outside.tsv", got)
    write(folder / "qor_deals.tsv", checks)
    print("Other rows", checks[2], checks[6], flush=True)


def run(folder):
    jacopone(folder)
    key = Block()
    assert tuple(tuple(row.split()) for row in LINES) == panel("tch", False, False)
    names = frozenset(v for _, _, v in key.marks)
    assert len(names) == 17 and safe(names, False)
    assert all(not u.replace("ch", "").count("c") for u in names)
    assert all(slot(p) == i and (r, p - 1) in PIECES[w] for i, (p, r, w) in enumerate(key.marks, 1))
    rowlist = []
    moves = []
    for bench in ("tch", "cht"):
        for it in (False, True):
            rows, trace = play(Block(bench), it)
            rowlist.extend(rows)
            moves.extend(trace)
        tested = trial(88, Block(bench))
        assert len(tested) == 4624
        print(bench, "passed VM2, ordered pairs and long random checks", flush=True)
    write(folder / "qor_history.tsv", moves)
    write(folder / "qor_rows.tsv", rowlist)
    for state in starts(key):
        for word in ("qor", "shdy", "tocpheey", "qotedy"):
            assert key.decode(word, state) is None
    assert key.decode("dary", (66, 38))[1] == (39, 38)
    assert folio("f66r", "remotefox")["f66r.57"][0].written == "tocpheey"
    outside(folder, key)


if __name__ == "__main__":
    run(output(__doc__))
