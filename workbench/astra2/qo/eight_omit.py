"""
Delete each folio side in turn. Re-fit all eight shifts under the selected rule.
"""

from common import write
from common import output
from eight_data import cap
from zero_free import make
from zero_free import solve
from eight_data import EIGHT
from collections import Counter
from bodies_next import read_tsv
from tempfile import TemporaryDirectory


def run(folder):
    results = []
    with TemporaryDirectory() as temp:
        f = make(temp)
        for tag in ("sites", "front"):
            rows = list(read_tsv(folder / f"eight_{tag}.tsv"))
            for page in sorted({r["page"] for r in rows}):
                keep = [r for r in rows if r["page"] != page]
                selected = cap(keep, 50)
                levels, one, _ = solve(f, selected, EIGHT)
                results.append(
                    {
                        "sample": tag,
                        "drop": page,
                        "omitted": len(rows) - len(keep),
                        "forms": len(selected),
                        "left": levels[-1],
                        "steps": " ".join(map(str, levels)),
                        "example": " ".join(map(str, one[-1, :8])) if levels[-1] else "",
                    }
                )
            print(tag, Counter(r["left"] for r in results if r["sample"] == tag), flush=True)
    write(folder / "eight_omit.tsv", results)


if __name__ == "__main__":
    run(output(__doc__))
