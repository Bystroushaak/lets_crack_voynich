"""
Reuse the column test, omitting the example of f66r.54 and its full margin block.
"""

from line66 import data
from read54 import slot
from common import write
from line66 import MODES
from read54 import CARDS
from common import output
from line66 import analyze
from line66 import shuffled
from line66 import generated


class Reader:
    def __init__(self, n, card):
        self.home = card.home
        self.homes = tuple(range(slot(card.home), 69, 17))
        self.name = str(n)
        self.encode = card.encode
        self.decode = card.decode


def run(folder):
    rows = []
    controls = []
    subsets = []
    for n, card in CARDS.items():
        key = Reader(n, card)
        for marker in ("arrow", "q"):
            fake = list(generated(key, marker))
            v = shuffled(key, fake, "plant", (marker, 0, 0))
            assert v["actual"] == 272 and v["at_least"] == 0
            controls.append(v)
        panel = list(data("remotefox"))
        for label, skip in (("without54", {54}), ("without_qor", {54, 55, 56})):
            blocks = [t for t in panel if int(t[0].split(".")[1]) not in skip]
            answers = list(analyze(key, label, blocks))
            rows.extend(answers)
            assert len(answers) == len(blocks) * 10
            for mode in (("free", 0, 0), ("free", 1, 0), *MODES):
                keep = [r for r in answers if (r["indicator"], r["quarters"], r["use_word"]) == mode and r["eligible"]]
                if mode[0] != "free":
                    deal = shuffled(key, blocks, label, mode)
                    assert deal["actual"] == sum(v["n"] for v in keep)
                    controls.append(deal)
                summary = {
                    "reader": n,
                    "panel": label,
                    "indicator": mode[0],
                    "quarters": mode[1],
                    "label": mode[2],
                    "eligible": len(keep),
                    "words": sum(v["n"] for v in keep),
                    "full": sum(v["n"] == v["words"] for v in keep),
                    "longest": max(t["n"] for t in keep),
                }
                subsets.append(summary)
                if label == "without_qor" and not mode[1] and not mode[2]:
                    print(summary, flush=True)
    write(folder / "transfer54_deals.tsv", controls)
    write(folder / "transfer54_rows.tsv", rows)
    write(folder / "transfer54_summary.tsv", subsets)


if __name__ == "__main__":
    run(output(__doc__))
