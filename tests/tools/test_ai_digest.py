from pathlib import Path

from tools import ai_digest

ROOT = Path(__file__).resolve().parents[2]


def test_fact_sentence_prefers_sentence_then_linked_title_then_claim():
    claim = "[Title of the row](../data/results/2026-01-01_x/README.md): long explanation"
    assert ai_digest.fact_sentence({"fact": claim, "sentence": "One `sentence`."}) == "One `sentence`."
    assert ai_digest.fact_sentence({"fact": claim}) == "Title of the row"
    assert ai_digest.fact_sentence({"fact": "Plain [claim](x.md) here"}) == "Plain claim here"


def test_result_folder_is_found_in_any_cell():
    fact = {"fact": "no link", "numbers": "", "check": "`data/results/2026-12-17_unwritten/plan.md`"}
    assert ai_digest.result_folder(fact) == "2026-12-17_unwritten"
    assert ai_digest.result_folder({"fact": "nothing"}) == ""


def test_first_sentence_cuts_at_the_first_full_stop_or_the_limit():
    assert ai_digest.first_sentence("One. Two.") == "One."
    assert ai_digest.first_sentence("No stop here") == "No stop here"
    cut = ai_digest.first_sentence("word " * 100)
    assert cut.endswith(" …") and len(cut) <= ai_digest.SENTENCE_LIMIT + 2


def test_every_fact_has_a_short_sentence():
    for line in (ROOT / ai_digest.DIGESTS / "facts.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        code, _, _, sentence, _ = line.split("\t")
        assert sentence, code
        assert len(sentence) <= 800, code


def test_digests_read_czech_registers_too(tmp_path):
    (tmp_path / "docs/fakta").mkdir(parents=True)
    (tmp_path / "docs/teorie").mkdir(parents=True)
    (tmp_path / ai_digest.FACTS).write_text(
        '[[fakt]]\nkod = "A1"\nstav = "✔"\nsekce = "A"\nfakt = "Claim."\nkontrola = "`data/results/2026-01-01_x/`"\n',
        encoding="utf-8",
    )
    (tmp_path / ai_digest.THEORIES).write_text(
        '[[teorie]]\nid = "wheel"\ntext = "The wheel. More."\nkdo = "oba"\nstav = "bezi"\nverdikt = ""\nfakta = "A1"\n',
        encoding="utf-8",
    )

    assert ai_digest.facts_digest(tmp_path).splitlines()[1] == "A1\t✔\tA\tClaim.\t2026-01-01_x"
    assert ai_digest.theories_digest(tmp_path).splitlines()[1] == "wheel\trunning\tThe wheel.\tA1"
