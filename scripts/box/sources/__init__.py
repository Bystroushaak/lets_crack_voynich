"""
Box 1: the one door to the data (README.md beside this file: where every piece of data is taken from).

    from box import sources
    text = sources.pages()                    # the manuscript, his reading where he has read a page, ZL elsewhere
    print(sources.banner(text))               # the first line of every printout: sources with their sha256
    for word in text.words(): word.readings() # every reading of a word in the letters of the wheel, all his {a|b}
    sources.page("f66r", reading="zl")        # ZL only when asked for by name
    sources.wheel.rings()                     # the wheel of f57v as he reads it
    sources.f66r.blocks()                     # the leaf f66r: a word of the column with its signs and lines
    word.before                               # the separator in front of a word: | edge, space, , uncertain, / drawing
    sources.divisions(line)                   # a line in every division at its uncertain spaces, as written first
    sources.corpora.words("latin")            # the period corpora

A facade over corpus, page_readings, canon_alphabet, f57v_reading, metrics and language_model (step 3 of the
design); nothing in them changes, and their defaults stay what they are for the scripts that use them.
"""

from box.sources import f66r
from box.sources import wheel
from box.sources import corpora
from box.sources import alphabet
from box.sources.alphabet import CANON
from box.sources.manuscript import Page
from box.sources.manuscript import Text
from box.sources.manuscript import Word
from box.sources.manuscript import diff
from box.sources.manuscript import page
from box.sources.alphabet import RS_HOOK
from box.sources.manuscript import lines
from box.sources.manuscript import pages
from box.sources.manuscript import words
from box.sources.alphabet import Alphabet
from box.sources.manuscript import joined
from box.sources.provenance import Source
from box.sources.provenance import banner
from box.sources.provenance import fingerprint
from box.sources.manuscript import Reading
from box.sources.manuscript import divisions
from box.sources.manuscript import SEPARATORS
from box.sources.manuscript import read_pages
from box.sources.setting import using
from box.sources.setting import Sources
from box.sources.setting import TRANSCRIPTIONS
from box.sources.manuscript import locus_notes
from box.sources.manuscript import word_readings
from box.sources.alphabet import BENCH_BEFORE_7NOV
from box.sources.alphabet import BENCH_BEFORE_9NOV

__all__ = ["BENCH_BEFORE_7NOV", "BENCH_BEFORE_9NOV", "CANON", "RS_HOOK", "SEPARATORS", "Alphabet", "Page", "Reading", "Source", "Sources", "TRANSCRIPTIONS", "Text", "Word", "alphabet", "banner", "corpora", "diff", "divisions", "f66r", "fingerprint", "joined", "lines", "locus_notes", "page", "pages", "read_pages", "using", "wheel", "word_readings", "words"]
