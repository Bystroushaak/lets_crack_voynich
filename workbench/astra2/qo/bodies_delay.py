"""Check the cost of waiting for a word boundary instead of decoding each stroke."""

from kq import A
from common import write
from bodies_next import X
from common import output
from common import latin17
from common import sources
from bodies_next import show
from bodies_next import EXITS
from bodies_next import NAMES
from bodies_next import floors
from bodies_next import ranges
from bodies_next import sample
from itertools import pairwise
from three_bodies import LINES
from bodies_next import arrange
from collections import Counter
from functools import lru_cache
from patterns import references
from anchor_spokes import splits
from bodies_next import read_tsv
from bodies_next import read_sets
from bodies_next import compatible
from bodies_next import plant_next

MODES = ("instant", "stroke", "word")
SELECT = tuple(i for i, word in enumerate(EXITS) if word.startswith("q") and word != X)
PANEL = tuple(tuple(splits(word)) for word in EXITS)


def encode(text):
    return bytes(NAMES.index(c) for c in text)


def permits(x, y, mode):
    if mode == "instant":
        return compatible(x, y)
    a, aa = x
    b, bb = y
    if "".join(aa) == "".join(bb) and a != b:
        return False
    for u, v, s, t in zip(a, b, aa, bb):
        if u != v:
            return mode == "word" or s != t
        if s != t:
            return False
    return True


@lru_cache(maxsize=90000)
def fits(roots, word, mode):
    return all(permits(r, word, mode) for r in roots)


def continue_reading(data, path, rules, group, mode, which=SELECT):
    options = {}
    for i in which:
        p, n, _ = path[i]
        offset = p + n + 1
        limit = path[i + 1][0] - offset - rules[0][i] + 1
        options[i] = tuple(
            (marks[0], (data[offset : offset + len(marks) - 1], marks[1:])) for marks in PANEL[i] if len(marks) <= limit
        )

    def visit(todo, links, prior):
        if not todo:
            return ()
        i, entries = todo[0]
        k = path[i][2]
        for head, current in entries:
            if k in links and head != links[k]:
                continue
            if all(permits(u, current, mode) for u in prior):
                result = visit(todo[1:], {**links, k: head}, prior + (current,))
                if result is not None:
                    return ((i, head, current),) + result
        return None

    blocks = 0
    for setup in arrange(group, rules):
        links = {path[i][2]: setup[path[i + 1][2]][0] for i in range(16) if EXITS[i] == X}
        root = tuple((w, t) for a, w, t in setup)
        places = []
        for i in which:
            k = path[i][2]
            good = [(m, pair) for m, pair in options[i] if (k not in links or m == links[k]) and fits(root, pair, mode)]
            if good:
                blocks |= 1 << i
            places.append((i, good))
        if all(v for i, v in places):
            success = visit(sorted(places, key=lambda z: len(z[1])), links, ())
            if success is not None:
                return success, ()
    return None, tuple(i for i in which if not (blocks >> i) & 1)


def ceiling(reading):
    page = sources.page("f108v", reading=reading)
    seq = [w.written for w in page.words() if 34 <= int(w.locus.split(".")[1]) <= 52]
    hits = [j for j, t in enumerate(seq) if t == X]
    result = []
    for a, b in pairwise(hits):
        words = seq[a + 1 : b]
        total = sum(len(w.replace("ch", "C").replace("sh", "S")) for w in words)
        result.append(total)
    return result


def latin_fragment():
    n = 0
    for line in sources.corpora.words("latin", tokenizer="model", only=A):
        for w in line:
            letters = bytes(latin17.fold(w))
            if 107824 <= n <= 107891:
                yield {"at": n, "word": w, "letters": show(letters)}
            n += len(letters)
            if n > 107891:
                return


def check_kempis(b, path, rules):
    assert [p for p, n, k in path[2:8]] == [107825, 107832, 107839, 107879, 107882, 107889]
    assert show(b[107824:107843]) == "suferomnemgloriamet"
    assert show(b[107878:107893]) == "temsuferomnemsc"
    assert [show(b[p - 1 : p + n]) for p, n, k in path[5:8]] == ["tem", "suferom", "nem"]
    p, n, _k = path[3]
    assert path[4][0] - p - n - 1 == 4 and show(b[p + n : path[4][0] - 1]) == "glor"
    assert EXITS[3] == "chey" and rules[0][3] == 1
    assert {marks for marks in splits("chey")} == {("ch", "e", "y"), ("ch", "ey"), ("che", "y"), ("chey",)}
    assert [m for m in splits(X) if len(m) == 7] == [("q", "o", "k", "e", "e", "d", "y")]
    assert [m for m in splits(X) if len(m) == 3] == [("qo", "kee", "dy")]


def test(rules):
    data, group, path = plant_next(rules)
    for mode in MODES:
        assert continue_reading(data, path, rules, group, mode)[0]
    a = (b"u", ("o",))
    b = (b"c", ("ot",))
    c = (b"cs", ("o", "t"))
    assert [permits(a, b, m) for m in MODES] == [False, True, True]
    assert [permits(a, c, m) for m in MODES] == [False, False, True]
    assert not any(permits(a, (b"c", ("o",)), m) for m in MODES)
    assert not any(permits(a, (b"u", ("ot",)), m) for m in MODES)
    print("All three readers accept the planted case. Delays separated.", flush=True)


def evaluate(name, data, rules, group, low, high):
    totals = Counter()
    examples = []
    for trail in read_sets(data, group, rules, True):
        totals["paths"] += 1
        gaps = tuple(j[0] - p - n - 1 for (p, n, k), j in pairwise(trail))
        totals["chey"] += gaps[3] <= 3
        totals["signs"] += all(a <= b for a, b in zip(gaps, high, strict=True))
        shortages = [max(0, m - g) for g, m in zip(gaps, low)]
        totals["slices"] += not any(shortages)
        totals["floor2"] += all(g >= min(m, 2 * w) for g, m, w in zip(gaps, low, rules[0]))
        if name == A:
            check_kempis(data, trail, rules)
            extra = continue_reading(data, trail, rules, group, "instant", (7,))[0]
            assert extra is None
            delayed = continue_reading(data, trail, rules, group, "stroke", (7,))[0]
            assert delayed and delayed[0][1] == "q" and delayed[0][2][1][0] in ("ot", "ote", "otey")
        for i, (delta, g) in enumerate(zip(shortages, gaps)):
            totals[f"low{i+1}"] += not delta
            totals[f"high{i+1}"] += g <= high[i]
        last = 0
        for mode in MODES:
            success, bad = continue_reading(data, trail, rules, group, mode)
            passed = int(success is not None)
            assert last <= passed
            last = passed
            totals[mode] += passed
            for i in SELECT:
                totals[mode + str(i + 1)] += i not in bad
            if passed and totals[mode] == 1:
                examples.append(
                    {
                        "book": name,
                        "group": " ".join(map(show, group)),
                        "mode": mode,
                        "offsets": " ".join(str(p) for p, n, k in trail),
                        "branches": " ".join(
                            str(i + 1) + "=" + head + "|" + "|".join(z) + "=" + show(y)
                            for i, head, (y, z) in sorted(success)
                        ),
                    }
                )
    return totals, examples


def run(directory):
    rules = ranges([r for name in ("zl", "it") for r in sample(name)])
    test(rules)
    low = floors(rules)["slice"]
    high = list(map(max, zip(ceiling("zl"), ceiling("it"), strict=True)))
    assert high[3] == 3
    keys = [row for row in read_tsv(directory / "bodies_keys.tsv") if int(row["strict_words"])]
    out = []
    examples = []
    for name, data in references():
        for row in keys:
            if row["book"] != name:
                continue
            group = tuple(map(encode, row["group"].split()))
            result, ex = evaluate(name, data, rules, group, low, high)
            assert result["paths"] == int(row["strict_words"])
            assert result["instant"] == int(row["after_words"])
            out.append(dict(book=name, group=row["group"], **result))
            print(name, row["group"], *(result[m] for m in ("paths", "chey", "signs", "slices", *MODES)), flush=True)
            examples.extend(ex)
    assert len(out) == len(keys)
    write(directory / "bodies_delay.tsv", out)
    if examples:
        write(directory / "bodies_delayed.tsv", examples)
    fragment = list(latin_fragment())
    assert fragment[0]["word"] == "super" and fragment[-1]["word"] == "scientiam"
    write(directory / "bodies_kempis.tsv", fragment)
    write(
        directory / "bodies_limits.tsv",
        (
            {"number": i + 1, "line": LINES[i], "word": EXITS[i], "minimum": low[i], "maximum": high[i]}
            for i in range(16)
        ),
    )
    print("total", {k: sum(r[k] for r in out) for k in list(out[0])[2:]})


if __name__ == "__main__":
    run(output(__doc__))
