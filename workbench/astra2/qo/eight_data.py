"""
A compact, source-verifiable panel for the eight-mark test.
"""

import re
from eight import HELD
from eight import trace
from common import folio
from common import write
from inner54 import cuts
from common import output
from inner54 import inner
from common import samples
from eight import tokenise
from zero_free import make
from zero_gaps import menu
from common import capacity
from common import readings
from zero_free import ORDER
from zero_free import solve
from zero_words import MARKS
from inner54 import collision
from zero_free import accepts
from zero_words import bridge
from collections import Counter
from bodies_next import read_tsv
from zero_words import safe_words
from tempfile import TemporaryDirectory

EIGHT = ORDER[:8]
RULE = (1, 8, 7, 13, 0, 4, 14, 3)
EXAMPLES = (
    ("f84v", 13, 6, "qotedy dokedy dol lkeey"),
    ("f114v", 15, 8, "qotody cheol kchedy ldy"),
    ("f66v", 8, 4, "qokol keedy cheky chety kody"),
    ("f102v1", 21, 1, "qoeeody ychey okeody deody okody"),
)
ANCHORED = {
    "okaiin": ("o", "k"),
    "otaiin": ("t",),
    "cheey": ("e", "y"),
    "chdy": ("ch",),
    "dol": ("d",),
    "lchedy": ("l",),
}
FORM = re.compile("(?:ch|[okeydtl])+")
BROAD = re.compile("(?:aiin|ch|sh|[aorlsmkeydt])*")


def verify_grammar(book, folder):
    assert set(sum(ANCHORED.values(), ())) == set(EIGHT)
    rows = []
    for group in capacity.runs(book):
        words = tuple(s["word"] for s in group)
        for i, w in safe_words(words, True):
            if w not in ANCHORED:
                continue
            assert cuts(w) and all(set(ANCHORED[w]) <= set(c) for c in cuts(w))
            r = group[i]
            rows.append(
                {
                    "word": w,
                    "line": r["locus"],
                    "pos": r["position"],
                    "forces": " ".join(ANCHORED[w]),
                    "before": " ".join(words[:i]),
                    "after": " ".join(words[i + 1 :]),
                    "cuts": " ".join("|".join(p) for p in cuts(w)),
                }
            )
    assert {r["word"] for r in rows} == set(ANCHORED)
    write(folder / "eight_anchors.tsv", rows)
    blocked = []
    for w in MARKS:
        if not inner(w) or not FORM.fullmatch(w) or w in EIGHT:
            continue
        path = tuple(v if v != "C" else "ch" for v in w.replace("ch", "C"))
        assert set(path) <= set(EIGHT)
        assert len(path) + 1 <= 8 and collision(frozenset(EIGHT + (w,)))
        blocked.append({"mark": w, "sequence": "|".join(path), "n": len(path)})
    assert not any(w.startswith("h") or w.endswith("c") for w in MARKS)
    assert {w for w in MARKS if "q" in w} == {"q", "qo", "qok", "qokar"}
    write(folder / "eight_long.tsv", blocked)


def panel(book, wide=True):
    """Rebuild the broad panel or stop as soon as the next word requires more than eight marks."""
    for line in capacity.runs(book):
        words = [s["word"] for s in line]
        for i, first in enumerate(words):
            if not first.startswith("qo") or not FORM.fullmatch(first[1:]):
                continue
            keep = 1
            while i + keep < len(words) and (BROAD if wide else FORM).fullmatch(words[i + keep]):
                keep += 1
            while keep:
                phrase = words[i : i + keep]
                ink = "".join(phrase)
                rest = "".join(words[i + keep :])
                if not bridge(ink, rest, True):
                    break
                keep -= 1
            if not keep or not FORM.fullmatch(ink[1:]):
                continue
            s = line[i]
            assert not ink.startswith("qok") or first.startswith("qok")
            yield {
                "line": s["locus"],
                "start": s["position"],
                "words": " ".join(phrase),
                "after": rest[:8],
                "n": len(phrase),
                "page": s["page"],
            }


def cap(rows, n):
    texts = {"".join(r["words"].split()[:n]) for r in rows}
    assert any(v.startswith("qoo") for v in texts)
    return {v: menu(v) for v in sorted(texts)}


def counts(f, rows, tag, n):
    data = cap(rows, n)
    values, example, _ = solve(f, data, EIGHT)
    first = " ".join(map(str, example[-1, :8])) if values[-1] else ""
    if values[-1]:
        assert all(accepts(v, dict(zip(EIGHT, example[-1, :8], strict=True))) for v in data.values())
    record = {
        "group": tag,
        "words": n,
        "sites": len(rows),
        "forms": len(data),
        "levels": " ".join(map(str, values)),
        "passes": values[-1],
        "first": first,
    }
    print(record, flush=True)
    return record


def audit(rows, folder):
    earlier = [
        (r["line"], int(r["start"]), r["words"])
        for r in read_tsv(folder / "zero_extended.tsv")
        if r["sample"] == "agreement"
        and r["words"].startswith("qo")
        and FORM.fullmatch(r["words"].replace(" ", "")[1:])
    ]
    assert earlier == [(r["line"], r["start"], r["words"]) for r in rows]
    assert len(rows) == 1585 and len({r["page"] for r in rows}) == 174
    assert Counter(r["n"] for r in rows) == {1: 1200, 2: 294, 3: 66, 4: 17, 5: 8}
    for page, i, pos, words in EXAMPLES:
        for reading in readings(page):
            words_here = folio(page, reading)[f"{page}.{i}"][pos - 1 : pos - 1 + len(words.split())]
            assert all(not w.uncertain and len(w.variants) == 1 for w in words_here)
            assert [w.written for w in words_here] == words.split()
    bad = []
    for r in rows:
        phrase = r["words"]
        assert tokenise(phrase).replace("C", "ch") == phrase.replace(" ", "")
        assert accepts(menu("".join(phrase.split()[:3])), dict(zip(EIGHT, RULE, strict=True)))
        if not accepts(menu(phrase.replace(" ", "")), dict(zip(EIGHT, RULE, strict=True))):
            for cut, path, total in trace(phrase, RULE):
                assert total % 17 == 0
                bad.append(
                    {
                        "line": r["line"],
                        "start": r["start"],
                        "words": phrase,
                        "cut": cut,
                        "path": " ".join(path),
                        "stop": total,
                    }
                )
    assert {r["words"] for r in bad} == {words for _, _, _, words in EXAMPLES}
    write(folder / "eight_last.tsv", bad)


def run(folder):
    book = next(b for name, b in samples() if name == "agreement")
    verify_grammar(book, folder)
    rows = list(panel(book))
    audit(rows, folder)
    write(folder / "eight_sites.tsv", rows)
    small = list(panel(book, False))
    write(folder / "eight_front.tsv", small)
    with TemporaryDirectory() as temp:
        f = make(temp)
        result = [counts(f, rows, "selected", n) for n in (5, 4, 3, 2, 1)]
        assert [x["passes"] for x in result] == [0, 0, 1, 800, 5346742]
        result.append(counts(f, [r for r in rows if r["line"] not in HELD], "drop_two", 3))
        result.extend(counts(f, small, "front", n) for n in (5, 3, 2, 1))
        totals = solve(f, cap(rows, 5), EIGHT, False)[0]
        assert list(map(int, result[0]["levels"].split())) == [v // 16 for v in totals] and all(
            v % 16 == 0 for v in totals
        )
        print("Without normalization", totals, flush=True)
        for key in ("zl", "it"):
            other = next(b for name, b in samples() if name == key)
            alternate = list(panel(other))
            result.append(counts(f, alternate, key, 5))
        write(folder / "eight_counts.tsv", result)


if __name__ == "__main__":
    run(output(__doc__))
