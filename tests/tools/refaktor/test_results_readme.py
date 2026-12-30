from pathlib import Path

import pytest
from tools.refaktor import results_readme

DOCSTRING = '''"""
Is `a` one sign? (RemoteFox, 9 Oct.)

Counted   For every `a`, what stands after it.
Letters   The share of runs of `i`.
Null:     shuffled words.

Run from data/: python3 ../scripts/x.py > x_run.txt
"""
'''


def test_docstring_labels_in_columns_split_into_fields(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(results_readme, "ROOT", tmp_path)
    (tmp_path / "x.py").write_text(DOCSTRING)

    found = results_readme.read_docstring("x.py")

    assert found["what"] == "Is `a` one sign?"
    assert found["question"] == "Is `a` one sign? (RemoteFox, 9 Oct.)"
    assert found["measure"] == "For every `a`, what stands after it."
    assert found["null"] == "shuffled words."
    assert "control" not in found


def test_verdict_is_the_written_word_never_a_guess() -> None:
    assert (
        results_readme.writeup_verdict("**slabé, stránka nepřečtena; jen 11 z 252 tříd a mnohem víc textu.** x")
        == "weak"
    )
    assert results_readme.writeup_verdict("**platí** (není).") == "holds"
    assert results_readme.writeup_verdict("Bez tučného verdiktu.") == ""


def test_nothing_found_is_written_as_not_written() -> None:
    assert results_readme.describe_result([], {}, []) == ("not written", "", "")

    fact = {"code": "I1", "state": "✖", "fact": "**Ne**", "numbers": "z 0,1"}
    result, verdict, source = results_readme.describe_result(["I1"], {"I1": fact}, [])
    assert (result, verdict, source) == ("I1: Ne (z 0,1)", "no", "docs/fakta/fakta.toml I1")


@pytest.mark.parametrize("label", ["**Výsledek:**", "**Result:**"])
def test_writeup_sections_are_read_under_either_label(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, label: str) -> None:
    monkeypatch.setattr(results_readme, "ROOT", tmp_path)
    (tmp_path / "w.md").write_text(f"## Section\n\n{label} **weak**, a note.\n\n**Soubory:** `data/x.tsv`\n")
    monkeypatch.setattr(results_readme, "WRITEUPS", ("w.md",))

    (section,) = results_readme.load_writeups()

    assert section.heading == "Section"
    assert results_readme.writeup_verdict(section.result) == "weak"
    assert section.files == {"data/x.tsv"}


def test_both_not_written_forms_are_known() -> None:
    assert {"nezapsáno", "not written"} <= results_readme.NOT_WRITTEN_FORMS
