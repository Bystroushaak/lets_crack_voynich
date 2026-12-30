import logging
import tomllib

import pytest
from tools.refaktor import register_keys
from tools.refaktor import english_registers

FACTS = """# fakta.toml: kod = "X" in a comment stays.

[[fakt]]
kod = "A1"
stav = "✔"
sekce = "A"
fakt = "A claim with kod = \\"A2\\" and stav = inside."
cisla = "1"
kontrola = "`a.py`"

[[fakt]]
kod = "N1"
sekce = "N"
stazeno = true
fakt = "Withdrawn."
proc = "Why."
"""
THEORIES = """# head

[[teorie]]
id = "wheel"
text = "The wheel."
kdo = "oba"
stav = "bezi"
verdikt = "zkouseno says nothing here"
fakta = "A1"
osa = "A, B"
remotefox = "26 Oct"
poznamka = "`nezkouseno` in a note stays."

[[teorie]]
id = "seam"
text = "The seam."
kdo = "remotefox"
stav = "zkouseno_blbe"
verdikt = ""
fakta = ""
osa = "C"
"""


def rewrite(text: str, register: english_registers.Register) -> tuple[str, english_registers.Tally]:
    tally = english_registers.Tally()
    return english_registers.rewrite_register(text, register, tally), tally


def test_facts_change_only_table_and_key_names() -> None:
    text, tally = rewrite(FACTS, english_registers.REGISTERS[0])

    assert text.startswith('# fakta.toml: kod = "X" in a comment stays.\n\n[[fact]]\ncode = "A1"\nstate = "✔"\n')
    assert 'fact = "A claim with kod = \\"A2\\" and stav = inside."\nnumbers = "1"\ncheck = "`a.py`"\n' in text
    assert 'withdrawn = true\nfact = "Withdrawn."\nwhy = "Why."\n' in text
    assert tally.tables == 2 and tally.keys["kod -> code"] == 2
    assert len(text.splitlines()) == len(FACTS.splitlines())


def test_theories_rename_keys_and_the_listed_values_only() -> None:
    text, tally = rewrite(THEORIES, english_registers.REGISTERS[1])
    rows = tomllib.loads(text)["theory"]

    assert [(row["who"], row["state"]) for row in rows] == [("both", "running"), ("RemoteFox", "tested_badly")]
    assert rows[0]["verdict"] == "zkouseno says nothing here"
    assert rows[0]["note"] == "`nezkouseno` in a note stays."
    assert list(rows[0]) == ["id", "text", "who", "state", "verdict", "facts", "axis", "remotefox", "note"]
    assert dict(tally.values) == {
        "oba -> both": 1,
        "bezi -> running": 1,
        "remotefox -> RemoteFox": 1,
        "zkouseno_blbe -> tested_badly": 1,
    }


def test_an_english_register_is_left_as_it_is() -> None:
    once, _ = rewrite(THEORIES, english_registers.REGISTERS[1])
    twice, tally = rewrite(once, english_registers.REGISTERS[1])

    assert twice == once
    assert (tally.tables, sum(tally.keys.values()), sum(tally.values.values())) == (0, 0, 0)


def test_a_rewrite_that_does_not_parse_back_fails(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(english_registers, "rewrite_value", lambda value, names, tally: '"changed"')

    with pytest.raises(ValueError, match="does not parse back"):
        rewrite(FACTS, english_registers.REGISTERS[0])


def test_czech_rows_are_renamed_on_load_with_a_warning(caplog: pytest.LogCaptureFixture) -> None:
    with caplog.at_level(logging.WARNING):
        facts = register_keys.english_facts(tomllib.loads(FACTS), "fakta.toml")
        theories = register_keys.english_theories(tomllib.loads(THEORIES), "teorie.toml")

    assert facts[1] == {"code": "N1", "section": "N", "withdrawn": True, "fact": "Withdrawn.", "why": "Why."}
    assert theories[1]["who"] == "RemoteFox" and theories[1]["state"] == "tested_badly"
    assert "Czech register key in fakta.toml" in caplog.text
    assert "Czech register key in teorie.toml" in caplog.text


def test_english_rows_load_without_a_warning(caplog: pytest.LogCaptureFixture) -> None:
    with caplog.at_level(logging.WARNING):
        rows = register_keys.english_theories({"theory": [{"id": "x", "who": "agent", "state": "tested"}]}, "t")

    assert rows == [{"id": "x", "who": "agent", "state": "tested"}]
    assert caplog.text == ""


@pytest.mark.parametrize(
    ("register", "error"),
    [
        ({"fakt": [], "fact": []}, r"both \[\[fakt\]\] and \[\[fact\]\]"),
        ({"fact": [{"kod": "A1", "code": "A1"}]}, "both 'kod' and 'code'"),
    ],
)
def test_czech_and_english_names_together_fail(register: dict, error: str) -> None:
    with pytest.raises(ValueError, match=error):
        register_keys.english_facts(register, "fakta.toml")


def test_old_theory_values_of_a_filter_are_translated() -> None:
    assert register_keys.english_theory_value("state", "bezi") == "running"
    assert register_keys.english_theory_value("who", ["oba", "agent"]) == ["both", "agent"]
    assert register_keys.english_theory_value("id", "bezi") == "bezi"
