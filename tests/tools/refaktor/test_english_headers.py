import logging

import pytest
from tools.refaktor import header_keys
from tools.refaktor import english_headers

README = """# 2026-12-28 x

```toml
datum = 2026-12-28
jmeno = "x"
co = "What, with `verdikt = ne` inside."
verdikt = "ne"
fakta = ["I1"]
commit = "abc"
vyplneno = "auto"
```

verdikt = "ne" stays in the prose.
"""

FAMILY = """# fam

```toml
[rodina]
id = "fam"
datum = 2026-10-27
verdikt = "slabé / s výhradami"
vyplneno = "auto"
```
"""


def test_only_the_header_block_changes_and_parses_back() -> None:
    tally = english_headers.Tally()

    text = english_headers.rewrite_readme(README, "x/README.md", tally)

    assert text.split("```toml\n")[0] == README.split("```toml\n")[0]
    assert text.endswith('```\n\nverdikt = "ne" stays in the prose.\n')
    assert 'date = 2026-12-28\nname = "x"\nwhat = "What, with `verdikt = ne` inside."\nverdict = "no"\n' in text
    assert 'facts = ["I1"]\ncommit = "abc"\nfilled = "auto"\n' in text
    assert (tally.rewritten, tally.translated, dict(tally.unknown_keys)) == (1, 1, {"commit": 1})


def test_family_table_is_renamed_and_a_compound_verdict_outside_the_map_left() -> None:
    tally = english_headers.Tally()

    text = english_headers.rewrite_readme(FAMILY, "fam/README.md", tally)

    assert '[family]\nid = "fam"\ndate = 2026-10-27\nverdict = "slabé / s výhradami"\nfilled = "auto"\n' in text
    assert dict(tally.left) == {"slabé / s výhradami": 1}


def test_an_english_header_is_left_as_it_is() -> None:
    tally = english_headers.Tally()
    once = english_headers.rewrite_readme(README, "x/README.md", tally)

    assert english_headers.rewrite_readme(once, "x/README.md", tally) == once
    assert tally.rewritten == 1


def test_a_block_that_would_not_parse_back_is_refused() -> None:
    broken = "```toml\nco = '''\nverdikt = 1\n'''\n```\n"

    with pytest.raises(ValueError, match="does not parse back"):
        english_headers.rewrite_readme(broken, "b/README.md", english_headers.Tally())


def test_czech_keys_are_read_as_english_with_a_warning(caplog: pytest.LogCaptureFixture) -> None:
    header = {"datum": "2026-12-28", "verdikt": "platí / ne", "rodina": {"vyplneno": "auto", "id": "f"}}

    with caplog.at_level(logging.WARNING, logger="header_keys"):
        english = header_keys.english_header(header, "data/results/x/README.md")

    assert english == {"date": "2026-12-28", "verdict": "holds / no", "family": {"filled": "auto", "id": "f"}}
    assert caplog.messages == ["Czech header key in data/results/x/README.md"]


def test_an_english_header_reads_without_a_warning(caplog: pytest.LogCaptureFixture) -> None:
    with caplog.at_level(logging.WARNING, logger="header_keys"):
        assert header_keys.english_header({"date": 1, "verdict": "no"}, "x") == {"date": 1, "verdict": "no"}

    assert caplog.messages == []


def test_a_czech_key_next_to_its_english_one_fails() -> None:
    with pytest.raises(ValueError, match="both 'verdikt' and 'verdict'"):
        header_keys.english_header({"verdict": "no", "verdikt": "ne"}, "x")


@pytest.mark.parametrize(
    ("verdict", "english"),
    [("zčásti", "partly"), ("ne / holds", "no / holds"), ("staženo", "withdrawn"), ("holds", None), ("popis", None)],
)
def test_verdict_words(verdict: str, english: str | None) -> None:
    assert header_keys.english_verdict(verdict) == english


def test_side_keys_of_a_header_and_of_a_family_envelope_are_renamed() -> None:
    envelope = (
        '# fam\n\n```toml\n[family]\nid = "fam"\nzdroj = "series"\nlisty = ["a", "b"]\nzdroj_vysledku = ""\n```\n'
    )
    tally = english_headers.Tally()

    text = english_headers.rewrite_readme(envelope, "fam/README.md", tally)

    assert '[family]\nid = "fam"\nsource = "series"\nruns = ["a", "b"]\nresult_source = ""\n' in text
    assert header_keys.english_header({"datum_zdroj": "git", "kod": "x.py", "nuly": "3"}, "x") == {
        "date_source": "git",
        "code": "x.py",
        "nulls": "3",
    }
