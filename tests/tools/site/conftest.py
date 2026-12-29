from pathlib import Path

import sh
import pytest
from PIL import Image
from tools.site import config

TRANSLITERATION = """<f1r>      <! $Q=A $P=A $F=a $B=1 $I=T $L=A $H=1 $C=1 $X=V>
<f1r.1,@P0>       <%>fachys.ykal.ar.ataiin.shol.shory
"""


@pytest.fixture
def project(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """
    A project of three documents and one picture: the home page links page B, page A links a section of B and shows
    the picture. It is a git checkout with nothing committed, so every file not ignored would be on GitHub.
    """
    sh.git("init", "-q", str(tmp_path))
    monkeypatch.setattr(config, "ROOT", tmp_path)
    monkeypatch.setattr(config, "IMAGE_ORIGINS", [])
    monkeypatch.setattr(config, "GENERATED_PAGES", {})
    monkeypatch.setattr(config, "GENERATED_FILES", ())
    monkeypatch.setattr(config, "MENU_PLACEMENTS", {})
    monkeypatch.setattr(config, "REDIRECTS", {})
    monkeypatch.setattr(config, "GIT_ONLY_FILES", set())
    monkeypatch.setattr(config, "GIT_ONLY_DIRS", ())
    (tmp_path / "data").mkdir()
    (tmp_path / "data" / "ZL3b-n.txt").write_text(TRANSLITERATION, encoding="latin-1")
    (tmp_path / "images").mkdir()
    Image.new("RGB", (40, 30), "white").save(tmp_path / "images" / "picture.png")
    (tmp_path / "INTRO.md").write_text("# Home\n\nSee [the other page](docs/b.md).\n", encoding="utf-8")
    (tmp_path / "docs").mkdir()
    (tmp_path / "docs" / "a.md").write_text(
        "# Page A\n\nLink to [a section](b.md#section).\n\n![a picture](../images/picture.png)\n",
        encoding="utf-8",
    )
    (tmp_path / "docs" / "b.md").write_text("# Page B\n\n## Section\n\nFirst text.\n", encoding="utf-8")
    return tmp_path
