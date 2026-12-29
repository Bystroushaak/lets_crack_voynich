from pathlib import Path

import pytest

from tools.site import cli
from tools.site import config


def test_old_address_sends_to_new_page(project: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(config, "REDIRECTS", {"docs/old.md": "docs/b.md"})
    site = cli.build(jobs=1)

    page = (project / "site" / "d" / "docs" / "old.html").read_text(encoding="utf-8")
    assert 'url=b.html"' in page
    assert 'location.replace("b.html" + location.hash)' in page
    assert ">Page B</a>" in page
    assert site.broken == []


def test_redirect_from_existing_document_fails(project: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(config, "REDIRECTS", {"docs/a.md": "docs/b.md"})
    with pytest.raises(ValueError, match="still exists on the site"):
        cli.build(jobs=1)


def test_redirect_to_missing_document_fails(project: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(config, "REDIRECTS", {"docs/old.md": "docs/missing.md"})
    with pytest.raises(ValueError, match="not a document"):
        cli.build(jobs=1)


def test_old_file_kept_for_github_is_allowed(project: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    (project / "docs" / "old.md").write_text("# Moved\n\nThis page has moved to [b.md](b.md).\n", encoding="utf-8")
    monkeypatch.setattr(config, "REDIRECTS", {"docs/old.md": "docs/b.md"})
    monkeypatch.setattr(config, "GIT_ONLY_FILES", {"docs/old.md"})
    site = cli.build(jobs=1)

    assert 'url=b.html"' in (project / "site" / "d" / "docs" / "old.html").read_text(encoding="utf-8")
    assert site.broken == []
