"""
Shared layout for the f57v and f9v trials.
"""

from paper import INK
from paper import GRAY
from paper import SERIF
from paper import Sheet
from audit_paper import TEAL
from bodies_next import read_tsv


def heading(label, n, size, section, title):
    p = Sheet()
    p.text(14, 11, label, 8, TEAL, bold=True)
    p.text(196, 11, f"{section}     /     {n} Z {size}", 8, GRAY, bold=True, align="right")
    p.bar(14, 16, 196, 16)
    p.text(14, 29, title, 21.5, INK, SERIF, True)
    return p


def rows(folder, name):
    return list(read_tsv(folder / (name + ".tsv")))
