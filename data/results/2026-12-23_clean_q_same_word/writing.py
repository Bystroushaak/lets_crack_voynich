"""Cut the written words of a page into the signs of the wheel and hide the tall sign."""

import re

SIGN = re.compile(r"c[ktpf]h|ch|sh|ai*[nrlm]|a|@\d+;|.")
ALTERNATIVES = re.compile(r"\{([^|}]*)\|[^}]*\}")
TALL = re.compile(r"[kt]")
HIDDEN = "H"


def split_words(line: str) -> list[str]:
    """
    Split a line into words.

    An uncertain space (`,`) counts as a space and of two alternative readings `{a|b}` the first is taken.
    """
    return ALTERNATIVES.sub(r"\1", line).replace(",", " ").split()


def split_signs(word: str) -> list[str]:
    return SIGN.findall(word)


def hide_tall(word: str) -> str:
    """Replace every `k` and `t`, also inside a bench, by `H`."""
    return TALL.sub(HIDDEN, word)


def show_tall(stem: str, sign: str) -> str:
    return stem.replace(HIDDEN, sign)


def tall_signs(word: str) -> list[str]:
    return TALL.findall(word)
