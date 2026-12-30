import json
import logging
import importlib.util
from pathlib import Path

import pytest
from tools.site import cli
from tools.site import directives
from tools.site.directives import todo
from tools.site.directives import obalka
from tools.site.directives import rows

FACTS = """
[[fact]]
code = "A1"
state = "✔"
section = "A"
fact = "Signs have fixed places in the word."
numbers = "`q` first 99,4 %"
check = "`q_marker.py`"
link = "gramatika/KATALOG.md"

[[fact]]
code = "A2"
section = "A"
fact = "A claim with a | bar."
numbers = "1"
check = "x"

[[fact]]
code = "N1"
section = "N"
withdrawn = true
fact = "Withdrawn: words are words."
why = "F1: a word is no word of a language"
"""
CZECH_FACTS = """
[[fakt]]
kod = "A1"
stav = "✔"
sekce = "A"
fakt = "Signs have fixed places in the word."
cisla = "`q` first 99,4 %"
kontrola = "`q_marker.py`"

[[fakt]]
kod = "N1"
sekce = "N"
stazeno = true
fakt = "Withdrawn: words are words."
proc = "F1: a word is no word of a language"
"""
TASKS = """
[[ukol]]
id = "T1"
priorita = "P0"
oddil = "Od RemoteFoxe"
nazev = "Read f66r"
remotefox = true
stav = "nobody works on it"
pohled = "29. 10."
co = "Read the page."
fakta = ["A1"]
"""
THEORIES = """
[[theory]]
id = "wheel"
text = "The wheel ciphers."
who = "both"
state = "running"
verdict = "open"
facts = "A1"
"""
CZECH_THEORIES = """
[[teorie]]
id = "wheel"
text = "The wheel ciphers."
kdo = "oba"
stav = "bezi"
verdikt = "open"
fakta = "A1"
"""


@pytest.fixture
def registers(project: Path) -> Path:
    for path, text in (
        ("docs/fakta/fakta.toml", FACTS),
        ("docs/todo/todo.toml", TASKS),
        ("docs/teorie/teorie.toml", THEORIES),
    ):
        (project / path).parent.mkdir(parents=True, exist_ok=True)
        (project / path).write_text(text, encoding="utf-8")
    (project / "docs" / "gramatika").mkdir()
    (project / "docs" / "gramatika" / "KATALOG.md").write_text("# Catalogue\n", encoding="utf-8")
    return project


def write_page(project: Path, text: str) -> Path:
    page = project / "docs" / "c.md"
    page.write_text(f"# Page C\n\n## Facts\n\n{text}\n", encoding="utf-8")
    return page


def rendered(project: Path) -> str:
    return (project / "site" / "d" / "docs" / "c.html").read_text(encoding="utf-8")


def test_facts_by_code_become_a_table(registers: Path) -> None:
    write_page(registers, '```{fakta}\ncodes = ["A2", "A1"]\n```')

    site = cli.build(jobs=1)

    page = rendered(registers)
    assert site.missing_references == []
    assert page.index("A claim with a | bar.") < page.index("Signs have fixed places")
    assert '<a href="gramatika/KATALOG.html">link</a>' in page


def test_filter_and_view_choose_rows_and_renderer(registers: Path) -> None:
    write_page(registers, '```{fakta}\nwithdrawn = true\nview = "seznam"\n```')

    cli.build(jobs=1)

    page = rendered(registers)
    assert "<li><strong>FAKTA N1</strong> Withdrawn: words are words.</li>" in page
    assert "A1" not in page.split("<h2")[1]


def test_todo_and_theories(registers: Path) -> None:
    write_page(registers, '```{todo}\nremotefox = true\n```\n\n```{teorie}\nstate = "running"\n```')

    cli.build(jobs=1)

    page = rendered(registers)
    assert "<li><strong>P0 · Read f66r</strong> Read the page. · 29. 10.: nobody works on it</li>" in page
    assert "<td><code>wheel</code></td>" in page


def test_theories_as_a_list(registers: Path) -> None:
    write_page(registers, '```{teorie}\nview = "seznam"\nstate = "running"\n```')

    cli.build(jobs=1)

    page = rendered(registers)
    assert "<strong><code>wheel</code></strong> (RemoteFox and the agents) The wheel ciphers." in page
    assert "<em>Verdict:</em> open" in page


def test_czech_registers_and_arguments_still_render_with_a_warning(
    registers: Path, caplog: pytest.LogCaptureFixture
) -> None:
    (registers / "docs/fakta/fakta.toml").write_text(CZECH_FACTS, encoding="utf-8")
    (registers / "docs/teorie/teorie.toml").write_text(CZECH_THEORIES, encoding="utf-8")
    write_page(
        registers,
        '```{fakta}\nkody = ["A1", "N1"]\n```\n\n```{fakta}\nstazeno = true\nview = "seznam"\n```\n\n'
        '```{teorie}\nview = "seznam"\nstav = "bezi"\nkdo = "oba"\n```',
    )

    with caplog.at_level(logging.WARNING):
        cli.build(jobs=1)

    page = rendered(registers)
    assert "<td>A1 ✔</td>" in page
    assert "<td>F1: a word is no word of a language</td>" in page
    assert "<li><strong>FAKTA N1</strong> Withdrawn: words are words.</li>" in page
    assert "<strong><code>wheel</code></strong> (RemoteFox and the agents) The wheel ciphers." in page
    assert "Czech register key in docs/fakta/fakta.toml" in caplog.text
    assert "Czech register key in docs/teorie/teorie.toml" in caplog.text
    assert "Czech directive argument 'kody'" in caplog.text


def test_an_argument_under_both_names_fails(registers: Path) -> None:
    with pytest.raises(ValueError, match="both 'stav' and 'state'"):
        rows.english_arguments({"stav": "bezi", "state": "running"}, {"stav": "state"})


def test_section_with_other_columns_gets_its_own_table(registers: Path) -> None:
    write_page(registers, '```{fakta}\ncodes = ["A1", "N1"]\n```')

    cli.build(jobs=1)

    page = rendered(registers)
    assert page.count("<table>") == 2
    assert "<th>why it fails</th>" in page
    assert "<td>F1: a word is no word of a language</td>" in page


def test_todo_item_is_written_back_as_it_stood() -> None:
    register = """
[[ukol]]
id = "T1"
oddil = "Older"
nazev = "Bullet"
co = "first."

[[ukol]]
id = "T2"
oddil = "Older"
cislo = 2
nazev = "Numbered:"
uvod = "Then in this order:"
co = ": clinging text"
pohled = "29. 10."
stav = "nobody"
"""

    text = todo.render({"oddil": "Older"}, {rows.TASKS: register})

    assert text == "- **Bullet** first.\n\nThen in this order:\n\n2. **Numbered:**: clinging text · 29. 10.: nobody\n"


def test_codes_lead_to_rows_of_the_register(registers: Path) -> None:
    (registers / "docs" / "FACTS.md").write_text('# Facts\n\n```{fakta}\nsekce = "A"\n```\n', encoding="utf-8")
    write_page(registers, "As FAKTA A2 says.")

    site = cli.build(jobs=1)

    assert site.broken == []
    assert 'href="FACTS.html#A2" title="A claim with a | bar."' in rendered(registers)
    assert '<tr id="A2">' in (registers / "site" / "d" / "docs" / "FACTS.html").read_text(encoding="utf-8")


@pytest.mark.parametrize(
    ("block", "error"),
    [
        ("```{factz}\n```", "unknown directive"),
        ('```{fakta}\nview = "graf"\n```', "has no view 'graf'"),
        ('```{fakta}\ncodes = ["Z9"]\n```', "no code Z9"),
        ('```{fakta}\nsection = "Q"\n```', "chooses no row"),
        ('```{fakta}\nradek = "A1"\n```', "unknown arguments of a directive: radek"),
        ('```{include}\nstranka = "docs/b.md"\nkotva = "nowhere"\n```', "has no heading with the anchor 'nowhere'"),
        ('- item\n\n  ```{fakta}\n  codes = ["A1"]\n  ```', "top level"),
    ],
)
def test_wrong_directive_fails_the_build(registers: Path, block: str, error: str) -> None:
    write_page(registers, block)

    with pytest.raises(ValueError, match=error):
        cli.build(jobs=1)


def test_include_shows_a_section_of_another_page(registers: Path) -> None:
    (registers / "docs" / "b.md").write_text(
        "# Page B\n\n## Section\n\nSee [the catalogue](gramatika/KATALOG.md) and [above](#page-b).\n\n"
        "### Detail\n\nMore.\n\n## Next\n\nNot included.\n",
        encoding="utf-8",
    )
    write_page(registers, '```{include}\nstranka = "docs/b.md"\nkotva = "section"\n```')

    site = cli.build(jobs=1)

    page = rendered(registers)
    assert site.broken == []
    assert '<h3 id="section">Section' in page
    assert '<h4 id="detail">Detail' in page
    assert '<a href="b.html#section">b.md → Section</a>' in page
    assert '<a href="gramatika/KATALOG.html">the catalogue</a>' in page
    assert '<a href="b.html#page-b">above</a>' in page
    assert "Not included." not in page


def test_changed_register_renders_again_only_pages_that_use_it(registers: Path) -> None:
    write_page(registers, '```{fakta}\ncodes = ["A1"]\n```')
    cli.build(jobs=1)
    assert cli.build(jobs=1).documents_rendered == 0

    facts = registers / "docs" / "fakta" / "fakta.toml"
    facts.write_text(FACTS.replace("99,4 %", "99,5 %"), encoding="utf-8")
    site = cli.build(jobs=1)

    assert site.documents_rendered == 1
    assert "99,5 %" in rendered(registers)


def test_key_carries_the_code_of_the_renderer(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    file = tmp_path / "probe.py"
    file.write_text("def depends(args):\n    return []\n\n\ndef render(args, data):\n    return 'one'\n")
    spec = importlib.util.spec_from_file_location("probe", file)
    probe = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(probe)
    monkeypatch.setitem(directives.RENDERERS, ("fakta", "tabulka"), probe)
    text = "```{fakta}\n```\n"

    before = directives.key_of("a.md", text)
    file.write_text(file.read_text().replace("'one'", "'two'"))

    assert directives.key_of("a.md", text) != before


GITHUB_RESULTS = "https://github.com/Bystroushaak/lets_crack_voynich/blob/main/data/results"


def write_result(project: Path, folder: str, header: str) -> None:
    readme = project / "data" / "results" / folder / "README.md"
    readme.parent.mkdir(parents=True, exist_ok=True)
    readme.write_text(f"# {folder}\n\n```toml\n{header}```\n\nProse.\n", encoding="utf-8")


def run_header(
    day: str, what: str, verdict: str = "", facts: str = "", result: str = "1 of 2", family: str = ""
) -> str:
    return (
        f'name = "{what.lower()}"\ndate = {day}\nfamily = "{family}"\nwhat = "{what}"\nverdict = "{verdict}"\n'
        f'result = "{result}"\nfacts = [{facts}]\n'
    )


@pytest.fixture
def results(registers: Path) -> Path:
    write_result(registers, "2026-10-28_alpha", run_header("2026-10-28", "Alpha", "no", '"A1"'))
    write_result(registers, "2026-10-29_beta", run_header("2026-10-29", "Beta", "holds"))
    write_result(registers, "2026-10-29_beta_controls", run_header("2026-10-29", "Beta", "holds"))
    write_result(registers, "2026-10-29_gamma", run_header("2026-10-29", "Gamma", result="nezapsáno"))
    write_result(registers, "2026-10-27_fam", '[family]\nid = "fam"\nfilled = "auto"\n')
    for name in ("a", "b"):
        header = run_header("2026-10-27", f"Fam {name}", result="nezapsáno", family="fam")
        write_result(registers, f"2026-10-27_fam/2026-10-27_fam_{name}", header)
    return registers


def test_results_are_sentences_by_day_newest_first(results: Path) -> None:
    write_page(results, "```{results}\n```")

    site = cli.build(jobs=1)

    page = rendered(results)
    assert site.missing_references == []
    assert page.index('<h3 id="29-oct">') < page.index('<h3 id="28-oct">') < page.index("Without a written result")
    assert (
        f'<li>Alpha — <strong>no</strong>; FAKTA A1 · <a href="{GITHUB_RESULTS}/2026-10-28_alpha/README.md">'
        "README</a></li>" in page
    )
    assert (
        f'<li>Beta — <strong>holds</strong> · README <a href="{GITHUB_RESULTS}/2026-10-29_beta/README.md">beta</a>, '
        f'<a href="{GITHUB_RESULTS}/2026-10-29_beta_controls/README.md">beta</a></li>' in page
    )
    folded = page.split(
        '<details class="fold"><summary>3 runs whose README has neither a result nor a verdict</summary>'
    )[1]
    assert folded.index("Gamma") < folded.index("family <code>fam</code>: 2 runs")
    assert f'<a href="{GITHUB_RESULTS}/2026-10-27_fam/README.md">README</a>' in folded


def test_results_filters(results: Path) -> None:
    write_page(results, '```{results}\nod = "2026-10-29"\n```\n\n```{results}\nrodina = "fam"\n```')

    cli.build(jobs=1)

    page = rendered(results)
    assert "Alpha" not in page
    assert page.count("Beta") == 1
    assert "1 run whose" in page and "2 runs" in page


def test_a_result_with_czech_header_keys_renders_and_warns(results: Path, caplog: pytest.LogCaptureFixture) -> None:
    czech = 'jmeno = "delta"\ndatum = 2026-10-30\nco = "Delta"\nverdikt = "slabé"\nvysledek = "x"\nfakta = ["A1"]\n'
    write_result(results, "2026-10-30_delta", czech)
    write_page(results, "```{results}\n```")

    with caplog.at_level(logging.WARNING, logger="header_keys"):
        cli.build(jobs=1)

    assert "<li>Delta — <strong>weak</strong>; FAKTA A1 ·" in rendered(results)
    assert "Czech header key in data/results/2026-10-30_delta/README.md" in caplog.messages


def test_results_filter_choosing_nothing_fails_the_build(results: Path) -> None:
    write_page(results, '```{results}\nrodina = "nobody"\n```')

    with pytest.raises(ValueError, match="chooses no run"):
        cli.build(jobs=1)


def test_changed_result_renders_again_only_the_page_that_uses_it(results: Path) -> None:
    write_page(results, "```{results}\n```")
    cli.build(jobs=1)
    assert cli.build(jobs=1).documents_rendered == 0

    write_result(results, "2026-10-28_alpha", run_header("2026-10-28", "Alpha", "weak", '"A1"'))
    site = cli.build(jobs=1)

    assert site.documents_rendered == 1
    assert "Alpha — <strong>weak</strong>" in rendered(results)


def test_new_result_shows_on_the_page(results: Path) -> None:
    write_page(results, "```{results}\n```")
    cli.build(jobs=1)

    write_result(results, "2026-10-30_delta", run_header("2026-10-30", "Delta", "weak"))
    cli.build(jobs=1)

    assert '<h3 id="30-oct">' in rendered(results)


def test_brief_cuts_at_a_word_and_never_inside_code() -> None:
    assert directives.results.brief("short `code`") == "short `code`"
    assert directives.results.brief("one two three four", 9) == "one two …"
    assert directives.results.brief("one `two three` four", 12) == "one …"


ENVELOPE = {
    "wheel": {
        "rings": [1, 2, 3, 4],
        "pieces": 598,
        "places": 1482,
        "q": ["r1:39 [q]okar@222"],
        "a_family_signs": [{"sign": "aiin", "items": ["r3:27 aiin", "r4:5 aiin"]}],
    },
    "pages": [
        {
            "page": "f58r",
            "source": "remotefox/cteni/f58r.txt",
            "sha256": "0" * 64,
            "reading": "remotefox",
            "lines": 41,
            "words": 373,
            "variants": 1169,
            "decompositions": 67778,
            "decomposable": 372,
            "fewest_pieces": {"1": 94, "2": 278, "None": 1},
            "q_words": {"words": 29, "fewest_pieces": {"2": 29}},
            "undecomposable": [
                {"locus": "f58r.4", "word": 8, "written": "shola?m", "q": False, "why": "letters not on the wheel: ?"}
            ],
            "variants_without": [
                {
                    "locus": "f58r.24",
                    "word": 0,
                    "written": "ta?ain",
                    "variants": 1,
                    "of": 4,
                    "why": "letters not on the wheel: ?",
                }
            ],
            "largest": [
                {"locus": "f58r.17", "word": 1, "written": "sholshy", "variants": 144, "decompositions": 11018}
            ],
        }
    ],
    "total": {
        "lines": 41,
        "words": 373,
        "variants": 1169,
        "decompositions": 67778,
        "decomposable": 372,
        "fewest_pieces": {"1": 94, "2": 278, "None": 1},
        "undecomposable": 1,
    },
    "a_family": [
        {
            "form": "ain",
            "zl_paragraphs": 108,
            "zl_every_locus": 113,
            "catalog_pages": 1,
            "whole_items": [],
            "decompositions": 3,
            "fewest_pieces": 2,
            "cheapest": "a+in",
            "cheapest_kinds": "w+a",
            "cheapest_a_cuts": 2,
            "fewest_pieces_without_a_cut": None,
        },
        {
            "form": "aiin",
            "zl_paragraphs": 459,
            "zl_every_locus": 504,
            "catalog_pages": 14,
            "whole_items": ["r3:27 [aiin]@256"],
            "decompositions": 9,
            "fewest_pieces": 1,
            "cheapest": "aiin",
            "cheapest_kinds": "w",
            "cheapest_a_cuts": 0,
            "fewest_pieces_without_a_cut": 1,
        },
    ],
}


def write_envelope(project: Path) -> None:
    folder = project / "data" / "results" / "2026-11-01_envelope_catalog"
    folder.mkdir(parents=True)
    (folder / "envelope_summary.json").write_text(json.dumps(ENVELOPE), encoding="utf-8")


def test_envelope_summary_becomes_tables(registers: Path) -> None:
    write_envelope(registers)
    write_page(registers, '```{obalka}\ntabulka = ["stranky", "kusy", "nerozlozena", "rodina_a", "q"]\n```')

    cli.build(jobs=1)

    page = rendered(registers)
    assert ">67,778</td>" in page
    assert ">impossible</td>" in page
    assert "<code>shola?m</code>" in page
    assert ">1 of 4</td>" in page
    assert "<code>a+in</code> (w+a)" in page
    assert "<code>r1:39 [q]okar@222</code>" in page
    assert page.index("67,778") < page.index("shola?m") < page.index("a+in")


def test_envelope_with_an_unknown_table_fails_the_build(registers: Path) -> None:
    write_envelope(registers)
    write_page(registers, '```{obalka}\ntabulka = "grafy"\n```')

    with pytest.raises(ValueError, match="has no table 'grafy'"):
        cli.build(jobs=1)


def test_envelope_renders_the_summary_of_the_generator() -> None:
    summary = Path(__file__).resolve().parents[3] / obalka.SUMMARY
    if not summary.is_file():
        pytest.skip("the catalogue has not been generated here")

    text = obalka.render({}, {obalka.SUMMARY: summary.read_text(encoding="utf-8")})

    assert "| **total** |" in text
    assert "`daiin`" in text


WHEEL_MODE = {
    "modes": [
        {
            "mode": "wheel",
            "default": True,
            "words": 1135,
            "variants": 1579,
            "decompositions": 17469,
            "decomposable": 1135,
            "fewest_pieces": {"1": 230, "2": 905},
        },
        {
            "mode": "bench",
            "default": False,
            "words": 1135,
            "variants": 4300,
            "decompositions": 408258,
            "decomposable": 1135,
            "fewest_pieces": {"1": 270, "2": 865},
        },
    ],
    "ring2_excluded": {
        "rings": [1, 3, 4],
        "pages": [
            {
                "page": "f58r",
                "words": 373,
                "decomposable": {"with": 373, "without": 373},
                "decompositions": {"with": 4736, "without": 4736},
                "mean_fewest": {"with": 2.236, "without": 2.236},
                "mean_cuts": {"with": 1.239, "without": 1.257},
                "mean_wholes": {"with": 0.997, "without": 0.979},
                "dearer": 7,
            }
        ],
    },
    "benches": {
        "with ring 2": {
            "rings": [1, 2, 3, 4],
            "words": 53,
            "readings": [
                {"reading": "opener", "decomposable": 53, "cheapest": 7, "mean_fewest": 3.528, "mean_cuts": 1.698},
                {
                    "reading": "ligature X-last",
                    "decomposable": 0,
                    "cheapest": 0,
                    "mean_fewest": None,
                    "mean_cuts": None,
                },
            ],
        },
        "ring 2 input only": {
            "rings": [1, 3, 4],
            "words": 53,
            "readings": [
                {"reading": "opener", "decomposable": 53, "cheapest": 7, "mean_fewest": 3.528, "mean_cuts": 1.925},
                {
                    "reading": "ligature X-last",
                    "decomposable": 0,
                    "cheapest": 0,
                    "mean_fewest": None,
                    "mean_cuts": None,
                },
            ],
        },
    },
}
LINE_TEXT = """# Envelope catalogue f66r: every word decomposed into pieces of rings 1-4 of f57v

Legend: every place of every single letter (whole item = rN:P@angle, else the item with the letter in brackets)
  d: r1:7@354  r3:5@1
  e: r2:15@34  r4:8@8
  sh: r1:17@55  r3:22@199

f66r.55
  okaiin  1 variant, 1 decomposition, fewest 1 pieces (by pieces 1:1)
    1p 0c 0a 1w  okaiin(r1:1 [okaiin]@1)

f66r.56
  dsheol  1 variant, 10 decompositions, fewest 2 pieces (by pieces 2:1 3:4 4:4 5:1)
    2p 2c 0a 0w  dsh(r1:26 [dsh]dy@123) + eol(r3:9 lke[eol]@39)
    3p 1c 0a 2w  d + sh + eol(r3:9 lke[eol]@39)
    3p 2c 0a 1w  dsh(r1:26 [dsh]dy@123) + e + ol(r1:18 of[ol]@64)   x2 readings   {canon tee | ligature X-first}
    ... 7 more decompositions in 7 more lines: f66r_envelope.tsv
"""


def line_render(shown: int | None = None) -> str:
    args = {"tabulka": "radek", "lokus": "f66r.56"} | ({} if shown is None else {"rozkladu": shown})
    paths = obalka.depends(args)
    return obalka.render(args, {paths[0]: json.dumps(ENVELOPE | WHEEL_MODE), paths[1]: LINE_TEXT})


def test_envelope_compares_the_modes_ring_2_and_the_readings_of_benches(registers: Path) -> None:
    write_envelope(registers)
    summary = registers / "data" / "results" / "2026-11-01_envelope_catalog" / "envelope_summary.json"
    summary.write_text(json.dumps(ENVELOPE | WHEEL_MODE), encoding="utf-8")
    write_page(registers, '```{obalka}\ntabulka = ["mody", "prstenec2", "lavice"]\n```')

    cli.build(jobs=1)

    page = rendered(registers)
    assert ">wheel (default)</td>" in page
    assert ">408,258</td>" in page
    assert ">1.24 / 1.26</td>" in page
    assert ">7 of 373</td>" in page
    assert ">1.70 / 1.93</td>" in page
    assert ">impossible / impossible</td>" in page
    assert page.index("wheel (default)") < page.index("7 of 373") < page.index("1.70 / 1.93")


def test_envelope_line_shows_its_words_capped_with_the_rest_counted() -> None:
    text = line_render(2)

    assert "```text\nf66r.56\n  dsheol" in text
    assert "d + sh + eol" in text
    assert "dsh(r1:26 [dsh]dy@123) + e + ol" not in text
    assert "    … 8 more decompositions: f66r_envelope.tsv" in text
    assert "okaiin" not in text
    assert "  d: r1:7@354  r3:5@1\n  sh: r1:17@55  r3:22@199\n```" in text


def test_envelope_line_counts_collapsed_readings_and_adds_their_letters_to_the_legend() -> None:
    text = line_render()

    assert "x2 readings   {canon tee | ligature X-first}" in text
    assert "    … 6 more decompositions: f66r_envelope.tsv" in text
    assert "  e: r2:15@34  r4:8@8" in text
    assert "at most 6 decompositions per word" in text


def test_envelope_line_needs_a_locus_the_catalogue_has() -> None:
    with pytest.raises(ValueError, match="needs the argument lokus"):
        obalka.depends({"tabulka": "radek"})
    args = {"tabulka": "radek", "lokus": "f66r.99"}
    paths = obalka.depends(args)
    with pytest.raises(ValueError, match="no line 'f66r.99'"):
        obalka.render(args, {paths[0]: json.dumps(ENVELOPE), paths[1]: LINE_TEXT})
