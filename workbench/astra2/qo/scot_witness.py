"""
Verify the left-edge failures directly and recover complete paths in the spliced controls.
"""

from scot_line import Q
from common import steps
from common import write
from common import output
from scot_line import HOME
from scot_line import SPAN
from grid_audit import grid
from scot_free import search
from scot_line import TARGET
from scot_free import extract
from bodies_next import read_tsv


def positions(values):
    return " ".join(map(str, sorted(set(values))))


def missing(folder):
    cells = grid()
    paths = read_tsv(folder / "scot_paths.tsv")
    records = []
    for row in paths:
        if row["fixed"] == "0" and row["level"] == "0":
            continue
        if row["level"] == "1":
            c = "a"
            word = "daiin"
        else:
            assert row["level"] == "0"
            c = "u"
            word = "sheeal"
        last = tuple(sorted(w for w in cells if word.endswith(w)))
        assert last == (("al", "l") if c == "u" else ("aiin", "daiin"))
        h = int(row["home"])
        end = int(row["first"])
        key = {v[0]: int(v[1:]) for v in row["key"].split()}
        inner = range((h + key[c] - 1) % 17 + 1, 69, 17)
        outer = range(end or 17, 69, 17)
        actual = {z for w in last for z in cells[w]}
        inside = {i + 1 for r, i in actual if r != 1}
        outside = {i + 1 for r, i in actual if r == 1}
        assert not inside.intersection(inner) and not outside.intersection(outer)
        for home in range(h, 69, 17):
            board = steps(home - 1, 0)[0]
            for j in outer:
                for p in inner:
                    prev = (j - p + home - 1) % 68
                    assert board[prev][p - 1] + 1 == j
                    assert not actual.intersection({(1, j - 1), (3, p - 1), (4, p - 1)})
        records.append(
            {
                "case": row["case"],
                "word": word,
                "letter": c,
                "home": h,
                "inner": positions(inner),
                "outer": positions(outer),
                "needed_inner": positions(inside),
                "needed_outer": positions(outside),
            }
        )
    assert len(records) == 4
    write(folder / "scot_missing.tsv", records)
    trails = read_tsv(folder / "scot_trails.tsv")
    for a in records:
        if a["letter"] != "u":
            continue
        assert int(a["home"]) == 1
        rows = [r for r in trails if r["case"] == a["case"]]
        for j in (2, 9):
            stroke = rows[j]
            assert stroke["mark"] == "dy" and int(stroke["after"]) == 46
            assert not any(r != 1 and (k + 1 - int(stroke["p"])) % 17 == 0 for r, k in cells["dy"])
        assert [(rows[j]["p"], rows[j]["mark"]) for j in (3, 10)] == [("8", "qo"), ("8", "q")]
    for field in ("eight", "nine", "ten"):
        level = ("eight", "nine", "ten").index(field)
        expected = sum(int(x["q_" + field]) for x in read_tsv(folder / "scot_free.tsv"))
        hits = [r for r in paths if int(r["level"]) == level]
        assert expected == sum(
            all((int(t["after"]) % 17 == Q) == t["mark"].startswith("q") for t in trails if t["case"] == r["case"])
            for r in hits
        )
    print("Every possible contact for the missing letters and both repeated e strokes verified.", flush=True)


def controls(folder):
    records = []
    for row in read_tsv(folder / "scot_controls.tsv"):
        if not int(row["ten"]):
            continue
        total = 0
        text = row["before"].rjust(SPAN, "a") + TARGET + row["after"]
        for h in HOME:
            _, proof = search(h, text, locked=True, capacity=10000)
            for hit in proof:
                record, trail = extract(h, text, hit)
                assert record["fixed"]
                use = all((t["after"] % 17 == Q) == t["mark"].startswith("q") for t in trail)
                records.append(
                    dict(word=row["mode"] + row["trial"], anchor=row["where"], compulsory=int(use), **record)
                )
                total += 1
        assert total == int(row["ten"])
    write(folder / "scot_spliced.tsv", records)
    print(len(records), "full paths in", len({r["word"] for r in records}), "deliberately spliced contexts.")


def run(folder):
    missing(folder)
    controls(folder)


if __name__ == "__main__":
    run(output(__doc__))
