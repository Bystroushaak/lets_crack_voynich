import os
from pathlib import Path

import sh
import pytest
from tools.site import cli
from tools.site import site
from tools.site import config

CONFIGURED_PLACEMENTS = dict(config.MENU_PLACEMENTS)


@pytest.fixture
def folders(project: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """
    The project of the fixture `project` with a tree of folders: a root of the menu with a subfolder that has a
    README, and an ordinary folder after it.
    """
    monkeypatch.setattr(
        config,
        "FOLDER_TITLES",
        {".": "Top", "docs/distributed": "Distributed", "docs/distributed/families": "Families", "docs": "Docs"},
    )
    monkeypatch.setattr(config, "MENU_ROOTS", (".", "docs/distributed"))
    families = project / "docs" / "distributed" / "families"
    families.mkdir(parents=True)
    (project / "docs" / "distributed" / "system.md").write_text("# System\n", encoding="utf-8")
    (families / "README.md").write_text("# All families\n", encoding="utf-8")
    (families / "sieve.md").write_text("# Sieve\n", encoding="utf-8")
    return project


def navigation_of(project: Path, page: str) -> str:
    text = (project / page).read_text(encoding="utf-8")
    return text[text.index("<nav>") : text.index("</nav>")]


def test_menu_nests_folders_and_puts_roots_first(folders: Path) -> None:
    cli.build(jobs=1)

    navigation = navigation_of(folders, "site/d/docs/distributed/families/sieve.html")
    top, distributed, docs = (navigation.index(f"<summary>{title}") for title in ("Top", "Distributed", "Docs"))
    assert top < distributed < docs
    families = navigation.index('<summary><a href="README.html">Families</a></summary>')
    assert distributed < families < docs
    assert navigation.index("Families") < navigation.index(">sieve<") < docs


def test_folder_readme_is_the_folder_page_not_an_item(folders: Path) -> None:
    cli.build(jobs=1)

    navigation = navigation_of(folders, "site/d/docs/distributed/families/README.html")
    assert '<summary><a class=current href="README.html">Families</a></summary>' in navigation
    assert ">README<" not in navigation
    assert (folders / "site/d/docs/distributed/families/README.html").exists()


def test_folder_of_the_current_page_is_open_others_closed(folders: Path) -> None:
    cli.build(jobs=1)

    navigation = navigation_of(folders, "index.html")
    assert '<details><summary><a href="site/d/docs/distributed/families/README.html">Families</a>' in navigation
    navigation = navigation_of(folders, "site/d/docs/distributed/families/sieve.html")
    assert '<details open><summary><a href="README.html">Families</a>' in navigation


@pytest.fixture
def dated_families(folders: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """
    The project of the fixture `folders` whose families come from git in this order: sieve, then wheel (moved later
    under another name, rack), then gear; dial is not committed. By name they would go dial, gear, rack, sieve.
    """
    monkeypatch.setattr(config, "OVERVIEW_FOLDERS", {"docs/distributed/families"})
    monkeypatch.setattr(config, "NEWEST_FIRST_FOLDERS", {"docs/distributed/families"})
    families = folders / "docs" / "distributed" / "families"
    commit(folders, "2026-10-01T10:00:00+02:00", "docs/distributed/families")
    (families / "wheel.md").write_text("# Wheel\n\nA wheel with sixteen positions.\n", encoding="utf-8")
    commit(folders, "2026-10-05T10:00:00+02:00", "docs/distributed/families/wheel.md")
    (families / "gear.md").write_text("# Gear\n", encoding="utf-8")
    commit(folders, "2026-10-10T10:00:00+02:00", "docs/distributed/families/gear.md")
    sh.git("-C", str(folders), "mv", "docs/distributed/families/wheel.md", "docs/distributed/families/rack.md")
    commit(folders, "2026-10-29T10:00:00+01:00")
    (families / "dial.md").write_text("# Dial\n", encoding="utf-8")
    return folders


def commit(project: Path, date: str, *paths: str) -> None:
    git = sh.git.bake("-C", str(project), "-c", "user.name=Test", "-c", "user.email=test@example.org", _tty_out=False)
    if paths:
        git("add", "--", *paths)
    git("commit", "-q", "-m", f"at {date}", _env={**os.environ, "GIT_AUTHOR_DATE": date, "GIT_COMMITTER_DATE": date})


def test_newest_first_folder_goes_by_creation_in_git_with_overview_first(dated_families: Path) -> None:
    cli.build(jobs=1)

    navigation = navigation_of(dated_families, "site/d/docs/distributed/families/sieve.html")
    families = navigation[navigation.index('<summary><a href="README.html">Families</a></summary>') :]
    labels = (">overview<small>All families<", ">dial<", ">gear<", ">rack<", ">sieve<")
    order = [families.index(label) for label in labels]
    assert order == sorted(order)
    assert navigation.count(">overview<") == 1


def test_folder_lead_goes_first_in_a_newest_first_folder(dated_families: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(config, "FOLDER_LEADS", {"docs/distributed/families/sieve.md"})
    cli.build(jobs=1)

    navigation = navigation_of(dated_families, "site/d/docs/distributed/families/gear.html")
    families = navigation[navigation.index('<summary><a href="README.html">Families</a></summary>') :]
    labels = (">overview<small>All families<", ">sieve<", ">dial<", ">gear<", ">rack<")
    order = [families.index(label) for label in labels]
    assert order == sorted(order)


def test_creation_times_are_kept_in_the_cache(dated_families: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    built = cli.build(jobs=1)
    assert sorted(built.next_cache.created) == [
        "docs/distributed/families/README.md",
        "docs/distributed/families/gear.md",
        "docs/distributed/families/rack.md",
        "docs/distributed/families/sieve.md",
    ]

    def ask_git_again(path: str) -> None:
        raise AssertionError(f"git asked again for {path}")

    monkeypatch.setattr(site, "find_creation_time", ask_git_again)
    cli.build(jobs=1)


def test_other_folders_keep_their_order_and_readme_only_on_the_title(dated_families: Path) -> None:
    (dated_families / "docs" / "c.md").write_text("# Page C\n", encoding="utf-8")
    commit(dated_families, "2026-10-28T10:00:00+01:00", "docs/c.md")
    (dated_families / "docs" / "README.md").write_text("# Docs\n", encoding="utf-8")
    cli.build(jobs=1)

    navigation = navigation_of(dated_families, "site/d/docs/a.html")
    docs = navigation[navigation.index('<summary><a href="README.html">Docs') :]
    assert docs.index(">a<") < docs.index(">b<") < docs.index(">c<")
    assert ">README<" not in navigation


def test_placed_document_shows_in_another_folder_after_its_neighbour(
    project: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(config, "MENU_PLACEMENTS", CONFIGURED_PLACEMENTS)
    for name in ("PROPERTIES.md", "SCRIBES.md", "CHANGELOG.md", "docs/FACTS.md", "docs/STATUS.md"):
        (project / name).write_text(f"# {name}\n", encoding="utf-8")
    (project / "docs" / "fakta").mkdir()
    (project / "docs" / "fakta" / "fakta.toml").write_text("fakt = []\n", encoding="utf-8")
    cli.build(jobs=1)

    navigation = navigation_of(project, "index.html")
    labels = (
        ">INTRO<",
        ">CHANGELOG<",
        ">STATUS<",
        ">PROPERTIES<",
        ">FACTS<",
        ">SCRIBES<",
        f"<summary>{config.FOLDER_TITLES['docs']}",
    )
    order = [navigation.index(label) for label in labels]
    assert order == sorted(order)
    assert navigation.count(">FACTS<") == 1
    assert navigation.count(">STATUS<") == 1
    assert 'href="site/d/docs/FACTS.html"' in navigation


def test_document_placed_after_a_placed_document(project: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(config, "MENU_PLACEMENTS", {"docs/z.md": (".", "docs/y.md"), "docs/y.md": (".", "INTRO.md")})
    for name in ("docs/y.md", "docs/z.md"):
        (project / name).write_text(f"# {name}\n", encoding="utf-8")
    cli.build(jobs=1)

    navigation = navigation_of(project, "index.html")
    assert navigation.index(">INTRO<") < navigation.index(">y<") < navigation.index(">z<")
