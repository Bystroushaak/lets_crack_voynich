"""Check a short q next to 170 against all single addresses and adjacent quarters."""

import itertools
from common import WHEEL
from common import folio
from common import write
from common import output
from audit78 import replay
from common import samples
from third_cut import MORE
from audit_card import Card
from audit_card import HOME
from common import capacity
from third_cut import FACES
from third_cut import trace
from third_cut import verify
from audit78 import positives
from audit_card import circle
from third_cut import REPEATED
from audit_card import validate
from functools import lru_cache
from third_cut import Extension
from third_cut import neighbours
from third_cut import verify_words

CUTS = (1, 2, 3, 1)
INK = (14, 31)
FIVE = "sheol " + REPEATED + " dy"
TESTS = (
    ("short", 18, 2, "qokchey qekchdy"),
    ("long", 38, 3, "qokchey qokaiin"),
    ("prev", 38, 2, "okchey qokchey qokaiin"),
    ("check", 27, 3, "okchey qokshy"),
)
EXCLUDED = {r[0] for r in MORE} | {"f57v", "f83r", "f85r1", "f75r", "f77r", "f108v", "f114r", "f115r", "f78v"}
WORDS = {"okchey", "qokchey"}
TARGETS = {"qekchdy", "qokaiin"}


def address(s):
    return circle(53 + HOME - s)


def cuts(card):
    values = {}
    for s in range(1, 69):
        c, w, end = card.inverse[s, "q"]
        p, j, _, v = card.move(s, c)
        assert j == end == 53 and p == address(s) and w == v == FACES[len(w)]
        values[p] = len(w)
    return values


def changes(old):
    yield "same", (), None
    for p in range(1, 69):
        for v in FACES:
            if old[p] != v:
                yield "one", (p,), v
        yield "half", (p, circle(p + 17)), 1


def keep(card, moves):
    return all(card.move(m["before"], m["letter"]) == (m["spoke"], m["after"], m["ring"], m["mark"]) for m in moves)


def accept(card, text):
    return [h for h in neighbours(card, text.split()) if h["whole"]]


def cases(main, reference, locks):
    old = cuts(main)
    for mode, pair, v in changes(old):
        change = dict.fromkeys(pair, v)
        actual = {p for p in pair if old[p] != v}
        vcard = Extension(main, CUTS, change)
        live = not bool(locks & actual)
        assert live == keep(vcard, reference)
        record = {
            "mode": mode,
            "addresses": " ".join(map(str, pair)),
            "length": v or "",
            "actual": len(actual),
            "keep": int(live),
            "full": int(live and len(actual) == len(pair)),
        }
        for key, _, _, text in TESTS:
            record[key] = len(accept(vcard, text))
        record["two"] = int(record["short"] and bool(record["long"]))
        record["three"] = int(record["short"] and bool(record["prev"]))
        record["am"] = len(accept(vcard, "qokam"))
        yield vcard, record


def trial(card):
    for reading in ("zl", "it", "remotefox"):
        data = folio("f107v", reading)
        for tag, n, i, text in TESTS:
            line = data[f"f107v.{n}"]
            got = " ".join(w.written for w in line[i - 1 : i - 1 + len(text.split())])
            assert got == text, (reading, tag, got)
    for tag, n, i, text in TESTS:
        line = folio("f107v", "zl")[f"f107v.{n}"]
        j = i - 1 + len(text.split())
        for which, phrase in (
            ("chosen", text),
            ("left", line[i - 2].written + " " + text),
            ("right", text + " " + line[j].written),
        ):
            hits = accept(card, phrase)
            yield {
                "tag": tag,
                "locus": f"f107v.{n}",
                "span": which,
                "phrase": phrase,
                "starts": len(hits),
                "example": hits[0]["decoded"] if hits else "",
                "s": hits[0]["start"] if hits else "",
            }


def panel(main):
    """The first word has an unrestricted start, even when it begins with q.

    A leading q always goes to 53. If all three lengths remain in use,
    the set of possible end states of the first word is unchanged.
    Words with a further q are deliberately left out.
    """

    @lru_cache(None)
    def ends(word):
        return sorted({address(hit[1]) for s in range(1, 69) if (hit := main.decode(s, word))})

    @lru_cache(None)
    def choices(word):
        return [v for v, w in FACES.items() if word.startswith(w) and main.decode(53, word[len(w) :])]

    book = next(b for n, b in samples() if n == "agreement")
    for group in capacity.runs(book):
        for a, b in itertools.pairwise(group):
            left, right = a["word"], b["word"]
            if not right.startswith("q") or "q" in left[1:] or "q" in right[1:]:
                continue
            other = b["page"] not in EXCLUDED and left not in WORDS and right not in TARGETS
            yield {
                "locus": b["locus"],
                "pos": b["position"],
                "left": left,
                "right": right,
                "other": int(other),
                "qq": int(left.startswith("q")),
                "rare": int(not right.startswith("qo")),
                "addr": tuple(ends(left)),
                "allowed": tuple(choices(right)),
            }


def permits(record, setting):
    return any(setting[p] in record["allowed"] for p in record["addr"])


def measure(rows, old, new, name):
    for field in ("all", "other", "qq", "rare", "qqrare"):
        selected = []
        for m in rows:
            if field != "all" and not m["other"]:
                continue
            if field in ("qq", "qqrare") and not m["qq"]:
                continue
            if field in ("rare", "qqrare") and not m["rare"]:
                continue
            selected.append(m)
        sites = [(m["left"], m["right"], permits(m, old), permits(m, new)) for m in selected]
        for kind, values in (("sites", sites), ("types", set(sites))):
            a = sum(x for _, _, x, _ in values)
            b = sum(y for _, _, _, y in values)
            lost = sum(x and not y for _, _, x, y in values)
            gain = sum(y and not x for _, _, x, y in values)
            assert b - a == gain - lost
            yield {
                "name": name,
                "scope": field,
                "count": kind,
                "n": len(values),
                "base": a,
                "now": b,
                "gain": gain,
                "lost": lost,
                "net": b - a,
            }


def inspect_panel(rows, card, name):
    state = cuts(card)
    visited = {}
    for m in rows:
        possible = permits(m, state)
        key = m["left"], m["right"]
        if key not in visited:
            visited[key] = bool(accept(card, " ".join(key)))
        assert possible == visited[key], (name, m)


def run(directory):
    verify_words()
    base = Card.load(directory)
    main = Extension(base, CUTS)
    figure = Extension(base, CUTS, dict.fromkeys(INK, 1))
    old = cuts(main)
    record = positives(directory)[1]
    moves = list(replay(record))
    hand = list(trace(main, 14, FIVE))
    ref = moves + hand
    locks = {m["spoke"] for m in ref if m["after"] == 53}
    assert sorted(locks) == [1, 3, 10, 30, 47, 48, 64, 65]
    assert len(ref) == 59 and len(hand) == 19
    print("locked", sorted(locks), "moves", len(ref), flush=True)
    for card in main, figure:
        verify(card, ref)
        validate(card, record, moves)
        assert len(list(card.expand())) == 1156
    write(directory / "ink171_card.tsv", figure.expand())
    write(directory / "ink171_trace.tsv", hand)
    write(directory / "ink171_f107.tsv", trial(figure))
    write(directory / "ink171_short.tsv", trace(figure, 12, TESTS[0][-1]))
    write(directory / "ink171_prev.tsv", trace(figure, 1, TESTS[2][-1]))
    records = []
    settings = {"31": {**old, 31: 1}, "14": {**old, 14: 1}}
    for card, rec in cases(main, ref, locks):
        records.append(rec)
        if rec["full"] and rec["mode"] == "half":
            state = cuts(card)
            assert set(state.values()) == {1, 2, 3}
            settings[rec["addresses"]] = state
    write(directory / "ink171_scan.tsv", records)
    for mode in ("one", "half"):
        entries = [r for r in records if r["mode"] == mode]
        ok = [r for r in entries if r["full"]]
        print(
            mode,
            len(entries),
            len(ok),
            [(r["addresses"], r["length"], r["two"], r["three"]) for r in ok if r["two"]],
            flush=True,
        )
        assert not any(r["am"] for r in ok)
    rows = list(panel(main))
    print("panel", len(rows), flush=True)
    new = cuts(figure)
    assert settings["14 31"] == new
    for p in INK:
        assert WHEEL.row[p - 1] == "@171;"
    for card, name in ((main, "main"), (figure, "14 31"), (Extension(base, CUTS, {31: 1}), "31")):
        inspect_panel(rows, card, name)
    gains = []
    for name, state in settings.items():
        gains.extend(measure(rows, old, state, name))
    write(directory / "ink171_transfer.tsv", gains)
    marked = []
    for m in rows:
        marked.append(
            dict(
                **m,
                main=int(permits(m, old)),
                p14=int(permits(m, settings["14"])),
                p31=int(permits(m, settings["31"])),
                both=int(permits(m, new)),
            )
        )
    write(directory / "ink171_pairs.tsv", marked)
    for r in gains:
        if r["scope"] == "other" and r["count"] == "sites" and r["name"] in ("14", "31", "14 31"):
            print(r, flush=True)


if __name__ == "__main__":
    run(output(__doc__))
