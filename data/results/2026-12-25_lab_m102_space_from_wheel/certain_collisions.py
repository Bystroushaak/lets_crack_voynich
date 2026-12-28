"""
Line starts with the same signs and other spaces, only where every space is certain in ZL
and IT cuts the same place the same way.
"""

from __future__ import annotations

import re
from collections import defaultdict

from checks import spell
from checks import lines_by_folio
from harness_path import LAB  # noqa: F401
import harness

RAW = harness.VOYNICH_ROOT / "data/ZL3b-n_normalized.txt"


def main() -> None:
    doubted = loci_with_doubted_spaces()
    italian = {locus: words for lines in lines_by_folio("it").values() for locus, words in lines}
    starts = defaultdict(lambda: defaultdict(list))
    for lines in lines_by_folio("zl").values():
        for locus, words in lines:
            for size in range(4, 25):
                cut = cut_start(words, size)
                if cut is None or cut != cut_start(italian.get(locus, []), size):
                    continue
                if len(cut[1]) >= doubted.get(locus, 99):
                    continue
                starts[cut[0]][cut[1]].append(locus)

    clashes = {s: v for s, v in starts.items() if len(v) > 1}
    longest = [s for s in clashes if not any(o != s and o[: len(s)] == s for o in clashes)]
    print(f"line starts written both ways with certain spaces: {len(longest)}")
    for signs in sorted(longest, key=len, reverse=True)[:16]:
        print("  " + "  |  ".join(f"{spell(signs, cuts)}  ({', '.join(loci[:4])})" for cuts, loci in clashes[signs].items()))


def loci_with_doubted_spaces() -> dict[str, int]:
    """Number of the first doubted space in each line that has one, counted from 1."""
    found = {}
    for line in RAW.read_text(encoding="utf-8").splitlines():
        match = re.match(r"<(f[^,>]+),[^>]*>\s+(.*)", line)
        if match and "," in match[2]:
            found[match[1]] = 1 + len(re.findall(r"[.]", match[2].split(",")[0]))
    return found


def cut_start(words: list[tuple[str, ...]], size: int) -> tuple[tuple[str, ...], tuple[int, ...]] | None:
    signs, cuts = [], []
    for word in words:
        signs += word
        cuts.append(len(signs))
    if len(signs) <= size:
        return None
    return tuple(signs[:size]), tuple(c for c in cuts if c < size)


if __name__ == "__main__":
    main()
