"""
Company of rare words, the dose (lab task 10): how many code words a word may have before the content is lost.

Run `company_of_rare_words` found a count that sees content through a code book and stands at the null for a
mechanism without input, and Currier B at the null for the cores of words. The cores turned out to be a handful of
building classes, not a vocabulary; a vocabulary, if there is one, can only be in whole words. So the count is
taken on whole words here and made into a wall with numbers.

Machine `code book`: every plaintext word has k code words, one taken at random each time; the reader looks the
code word up (`assert` on the whole text). The more code words a word has, the more different words the text has.
A code book cannot have more code words a word than the manuscript has different words for every different word
of a plaintext of its length.

Measure and null: as in `company_of_rare_words` (bodies of paragraphs without the first line; rare whole words in
two paragraphs at least; pairs of rare words that meet again in paragraphs on different bifolios; the graph rewired
inside every page).

Control: Latin and Italian of the period poured into the paragraphs of Currier B, by code books of 1 to 10 code
words a word; three texts written by M66 without input.

Run from the repo root (one core):
OMP_NUM_THREADS=1 timeout -s KILL 90 python3 -B data/results/2026-12-24_lab_company_dose/machine.py
"""

from __future__ import annotations

import sys
import random
import argparse
import importlib.util
from pathlib import Path

LAB_ROOT = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
sys.path.insert(0, str(LAB_ROOT))

DEALS = 50
BOOK_DEALS = 120
COPIES = (1, 2, 3, 5, 10)
SEEDS = (6602, 6603, 6604)
VIEW = "word"
SCOPE = "other bifolio"
LATIN = ("latin_herbarium_egerton747.txt", "latin_trotula.txt", "latin_viterbo_de_balneis.txt")
ITALIAN = (
    "italianmed_crescenzi_libro_sesto_orti_erbe_volgarizzamento.txt",
    "italianmed_bagni_di_pozzuoli_trattato_napoletano_sec15.txt",
)


def main() -> None:
    parser = argparse.ArgumentParser(description="Company of rare words by the number of code words a word.")
    parser.add_argument("--seed", type=int, default=1)
    args = parser.parse_args()

    company = run_beside("2026-12-24_lab_company_of_rare_words")
    m66 = company.machine("2026-12-24_lab_m66_unified_21_closure", "m66")
    m46 = company.machine("2026-12-24_lab_m46_per_para_rekey_f5", "m46")
    m59 = m66.m59_mod
    codex = m59.load_codex_meta()
    place = {folio: ((meta["Q"], meta["B"]), meta["Q"]) for folio, meta in codex.items()}
    meta_zl, _, book_zl = m59.load_b_data("zl", codex)
    zl = company.bodies_of(book_zl)
    it = company.bodies_of(m59.load_b_data("it", codex)[2])

    print("Whole words, pairs of rare words that meet again in paragraphs on different bifolios, rewired inside pages.")
    print(
        "  text                               words    different   rare    meet again   rewired              ratio    z       reach"
    )

    def show(label: str, text: list, deals: int) -> None:
        company.DEALS = deals
        row = company.judge(text, VIEW, place, m59, random.Random(args.seed))[SCOPE]
        tokens = [word for _, words in text for word in words]
        print(
            f"  {label:33s}  {len(tokens):6d}   {len(set(tokens)):6d}      {row.words:5d}   {row.own:8d}     "
            f"{row.mean:9.1f} ± {row.spread:6.1f}   {row.own / row.mean:.3f}   {row.z:+5.1f}   {row.reach:3d}/{row.deals}",
            flush=True,
        )

    for name, files in (("Latin", LATIN), ("Italian", ITALIAN)):
        plain = company.poured(m46.load_alpha_words(list(files), max_words=35000), zl)
        for copies in COPIES if name == "Latin" else COPIES[:3:2]:
            show(
                f"{name}, {copies} code word{'s' if copies > 1 else ''} a word",
                company.code_book(plain, copies, random.Random(args.seed)),
                DEALS,
            )

    closure = m66.M66Unified21CodexWheel(seed=6601)
    closure.fit_odd(meta_zl, book_zl)
    for seed in SEEDS:
        show(
            f"M66 without input, seed {seed}",
            company.bodies_of(closure.generate_codex(meta_zl, book_zl, seed=seed)[1]),
            DEALS,
        )

    show("Currier B, ZL", zl, BOOK_DEALS)
    show("Currier B, IT", it, BOOK_DEALS)


def run_beside(run: str):
    """
    The machine of another run of this agent, loaded from its file.
    """
    spec = importlib.util.spec_from_file_location(
        "company", Path(__file__).resolve().parent.parent / run / "machine.py"
    )
    module = importlib.util.module_from_spec(spec)
    sys.modules["company"] = module
    spec.loader.exec_module(module)

    return module


if __name__ == "__main__":
    main()
