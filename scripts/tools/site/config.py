"""
What the site is made of: where it is written, the folders of the menu and which documents lead it and the home page,
which documents carry the codes of the project, who writes which pictures and which pages are generated. Tests change `ROOT`, `IMAGE_ORIGINS`, `GENERATED_PAGES`,
`FOLDER_TITLES`, `MENU_ROOTS` and the order of the menu, so the rest of the package reads them through `config`.
"""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]


SITE_DIR = "site"
SITE_NAME = "Voynich"
HOME_SOURCE = "INTRO.md"


CACHE_FILE = f"{SITE_DIR}/.cache/site.pickle"
DEFAULT_JOBS = 2


SKIPPED_DIRS = {
    ".claude",
    ".venv",
    ".pytest_cache",
    ".ruff_cache",
    "__pycache__",
    ".git",
}
SKIPPED_FILES = {"index.html", "uv.lock", ".gitignore", "RELACE.md", "README.md"}
IMAGE_SUFFIXES = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg"}
TEXT_SUFFIXES = {".py", ".txt", ".tsv", ".csv", ".log", ".xml", ".toml", ".json"}
TABLE_SUFFIXES = {".tsv": "\t", ".csv": ","}
MAX_VIEWABLE_BYTES = 200_000
THUMBNAIL_SIZE = (360, 360)
ARTICLE_IMAGE_SIZE = (1600, 2400)
ARTICLE_IMAGE_BYTES = 500_000
TOC_MAX_LEVEL = 3


# Data are not on the site: a link to a file or folder under DATA_DIR leads to it on GitHub, and only to what git
# would show there (tracked, or new and not ignored). Pictures under DATA_DIR stay in the gallery.
DATA_DIR = "data"
GITHUB_FILE = "https://github.com/Bystroushaak/lets_crack_voynich/blob/main/"
GITHUB_FOLDER = "https://github.com/Bystroushaak/lets_crack_voynich/tree/main/"
# Files in git but not on the site: no page, and a link to one leads to GitHub the way a link to data does.
# The old names of REDIRECTS stay in git as a one-line note, so links to them on GitHub keep working.
GIT_ONLY_FILES = {
    "docs/teorie/README.md",
    "DIVNE.md",
    "RUKOPIS.md",
    "VLASTNOSTI.md",
    "PISARI.md",
    "UVOD.md",
    "ZMENY.md",
    "docs/HYPOTEZY.md",
    "docs/FAKTA.md",
    "docs/POKUSY.md",
    "TODO.md",
    "docs/smer.md",
}
# Workspaces of the people and agents: in git yes, on the website no, pictures included; links lead to GitHub.
GIT_ONLY_DIRS = ("workbench",)
# Pages written from registers before every build: page -> the module whose generate(root) writes it and its pictures
# (scripts/tools/loupani_obalky.py: remotefox/loupani_obalky.md and images/loupani/ from its two toml registers).
GENERATED_PAGES = {"remotefox/loupani_obalky.md": "tools.loupani_obalky"}
# Files written from the registries before every build by the module's generate(root): the map for AI agents
# (llms.txt in the root and the digests in docs/ai/).
GENERATED_FILES = ("tools.ai_digest",)


# The menu is a tree of the folders that hold documents, each folder inside the nearest folder above it that is in
# the menu. MENU_ROOTS lead the menu in this order and never sit inside another folder ("." holds the documents of the
# project root). Siblings follow the order of FOLDER_TITLES, folders without a title (shown by their path) after them,
# LAST_FOLDERS last. The README.md of a folder is its page: the title of the folder links it.
FOLDER_PAGE = "README.md"
MENU_ROOTS = (".", "remotefox", "docs/distributed")
FOLDER_TITLES = {
    ".": "Reading",
    "docs/distributed": "Distributed analysis",
    "docs/distributed/rodiny": "Families",
    "docs/distributed/korpusy": "Corpora and measures",
    "docs/distributed/vm": "VM",
    "docs/distributed/refaktor": "Refactoring",
    "remotefox": "RemoteFox analysis",
    "docs": "Background",
    "docs/pozorovani": "Observations",
    "docs/gramatika": "Grammar",
    "docs/archiv/hypotezy_agenti": "Hypotheses of the agents",
    "docs/reserse": "Research notes",
    "docs/popisky": "Labels",
    "docs/clanky": "Article ideas",
    "tools": "Tools",
    "scripts": "Scripts",
}
LAST_FOLDERS = ("docs/clanky",)
# The README.md of these folders is also the first item of their menu, labelled OVERVIEW_LABEL.
OVERVIEW_FOLDERS = {"docs/distributed/rodiny"}
OVERVIEW_LABEL = "overview"
# The documents of these folders go from the newest to the oldest: by the day git first saw the file, across moves
# (a file not committed yet is new now).
NEWEST_FIRST_FOLDERS = {"docs/distributed/rodiny", "remotefox"}
# These documents lead their folder of NEWEST_FIRST_FOLDERS whatever their age.
FOLDER_LEADS = {"remotefox/INDEX.md"}
# A document shown in the menu of another folder, right after a document there, and no longer in its own. The file
# stays where it is (relative links lead from there).
MENU_PLACEMENTS = {
    "docs/FACTS.md": (".", "PROPERTIES.md"),
    "docs/STATUS.md": (".", "CHANGELOG.md"),
    "remotefox/remotefox_eva_errors.md": (".", "voynich_skill_external.md"),
    "docs/HYPOTHESES.md": (".", "remotefox/remotefox_eva_errors.md"),
    "docs/EXPERIMENTS.md": (".", "docs/HYPOTHESES.md"),
}
# Documents renamed (to English, 28 Dec 2026): old source -> new source. The build writes a page at the old address
# that sends the reader to the new one, so outside links keep working.
REDIRECTS = {
    "DIVNE.md": "STRANGE.md",
    "RUKOPIS.md": "MANUSCRIPT.md",
    "VLASTNOSTI.md": "PROPERTIES.md",
    "PISARI.md": "SCRIBES.md",
    "UVOD.md": "INTRO.md",
    "ZMENY.md": "CHANGELOG.md",
    "docs/HYPOTEZY.md": "docs/HYPOTHESES.md",
    "docs/FAKTA.md": "docs/FACTS.md",
    "docs/POKUSY.md": "docs/EXPERIMENTS.md",
    "TODO.md": "docs/STATUS.md",
    "docs/smer.md": "docs/STATUS.md",
    "docs/hypotezy_agenti/historik.md": "docs/archiv/hypotezy_agenti/historik.md",
    "docs/hypotezy_agenti/koder.md": "docs/archiv/hypotezy_agenti/koder.md",
    "docs/hypotezy_agenti/kralyk.md": "docs/archiv/hypotezy_agenti/kralyk.md",
    "docs/hypotezy_agenti/kralyk_naibbe_c.md": "docs/archiv/hypotezy_agenti/kralyk_naibbe_c.md",
    "docs/hypotezy_agenti/kralyk_pevny_odstup.md": "docs/archiv/hypotezy_agenti/kralyk_pevny_odstup.md",
    "docs/hypotezy_agenti/mechanismus.md": "docs/archiv/hypotezy_agenti/mechanismus.md",
    "docs/hypotezy_agenti/typolog.md": "docs/archiv/hypotezy_agenti/typolog.md",
}
PINNED_DOCUMENTS = [
    "INTRO.md",
    "MANUSCRIPT.md",
    "NOT_A_HOAX.md",
    "STRANGE.md",
    "CHANGELOG.md",
    "remotefox/INDEX.md",
    "remotefox/remotefox_f57v_cipher_machine.md",
    "remotefox/remotefox_teorie.md",
    "remotefox/remotefox_analyza_kola.md",
    "remotefox/remotefox_analyza_kola_pokusy.md",
    "remotefox/remotefox_analyza_spojeni_dokumentu.md",
    "remotefox/remotefox_abeceda.md",
    "remotefox/remotefox_f66r_alt_prepis.md",
    "docs/distributed/system.md",
    "PROPERTIES.md",
    "docs/HYPOTHESES.md",
    "SCRIBES.md",
    "docs/STATUS.md",
    "docs/EXPERIMENTS.md",
    "docs/FACTS.md",
    "docs/pozorovani/SOUHRN.md",
    "docs/pozorovani/poradi_slov.md",
    "docs/pozorovani/hranice_slov.md",
    "docs/reserse/LITERATURA.md",
    "docs/popisky/PREHLED.md",
    "docs/popisky/SLOVA.md",
    "docs/gramatika/SYNTEZA.md",
    "docs/gramatika/KATALOG.md",
    "docs/gramatika/PARALELY.md",
    "docs/gramatika/navod_pisare.md",
    "scripts/INDEX.md",
]
HOME_CARDS = [
    ("MANUSCRIPT.md", "The Manuscript", "what it is, where it came from, the script and the transcription"),
    ("NOT_A_HOAX.md", "Why it is not a random hoax", "why nobody mashed a medieval keyboard, in plain numbers"),
    (
        "STRANGE.md",
        "What is odd about the manuscript",
        "it looks like a language, a cipher and nonsense, and it is none of them",
    ),
    ("PROPERTIES.md", "Properties", "what the text does and does not do, in human terms on one page"),
    ("docs/FACTS.md", "Facts", "measured results with numbers and checks"),
    ("docs/HYPOTHESES.md", "Theories", "every theory with its state, verdict and facts"),
    ("remotefox/remotefox_teorie.md", "RemoteFox's theory", "what he thinks, what supports it and what does not"),
    ("remotefox/remotefox_analyza_kola.md", "Analysis of the wheel", "the wheel on f57v sign by sign"),
    ("docs/STATUS.md", "Where we are", "what we do now, what the text forces and what is open"),
    ("CHANGELOG.md", "What's new", "results by date, the newest on top"),
]


FACTS_SOURCE = "docs/FACTS.md"
FACTS_REGISTER = "docs/fakta/fakta.toml"
MACHINES_SOURCE = "docs/archiv/hypotezy_agenti/mechanismus.md"
UNLINKED_SOURCES = (
    "docs/archiv/hypotezy_agenti/kralyk_naibbe_c.md",
    "docs/archiv/hypotezy_agenti/kralyk_pevny_odstup.md",
)
# Documents where A1, M11 or T5 are the codes of the project. Elsewhere (surveys, grammars by hand, proposals
# of the agents, manifests) the same shapes are numbers of their own and only "FAKTA D1" is linked.
CODED_SOURCES = (
    "NOT_A_HOAX.md",
    "STRANGE.md",
    "remotefox/remotefox_f57v_cipher_machine.md",
    "remotefox/remotefox_teorie.md",
    "remotefox/remotefox_analyza_kola.md",
    "remotefox/remotefox_analyza_kola_pokusy.md",
    "remotefox/remotefox_analyza_spojeni_dokumentu.md",
    "remotefox/remotefox_abeceda.md",
    "remotefox/remotefox_f66r_alt_prepis.md",
    "CHANGELOG.md",
    "PROPERTIES.md",
    "docs/HYPOTHESES.md",
    "docs/archiv/HYPOTHESES_2026-10-29.md",
    "remotefox/remotefox_sifra_zjisteni.md",
    "SCRIBES.md",
    "docs/STATUS.md",
    "docs/archiv/TODO_2026-11-06.md",
    "docs/EXPERIMENTS.md",
    "docs/archiv/EXPERIMENTY_do_2026-10-29.md",
    "MANUSCRIPT.md",
    "docs/FACTS.md",
    "docs/archiv/hypotezy_agenti/mechanismus.md",
    "docs/archiv/hypotezy_agenti/kralyk.md",
    "docs/gramatika/SYNTEZA.md",
    "docs/clanky/NAMETY.md",
    "docs/pozorovani/dluzne_testy.md",
    "docs/pozorovani/periody_kol.md",
    "docs/pozorovani/f57v_nakres_kotoucu.md",
    "docs/pozorovani/f57v_kotouc.md",
    "docs/pozorovani/krouzky.md",
    "docs/pozorovani/znacky_nastaveni.md",
    "docs/pozorovani/cisla.md",
    "docs/pozorovani/rada_znacek.md",
    "docs/pozorovani/popisky_zodiak_astro.md",
    "docs/pozorovani/hranice_slov.md",
    "docs/pozorovani/poradi_slov.md",
    "docs/pozorovani/strom_slovnik.md",
    "docs/pozorovani/opravy.md",
    "docs/pozorovani/okraje_skenu.md",
)
EXPERIMENTS_SOURCE = "docs/archiv/EXPERIMENTY_do_2026-10-29.md"


MAX_ANALYSES = 3
OPEN_GROUP_SIZE = 24
# Pictures put together from several scans whose file name does not say so; the pages come from the captions
# of the pictures in docs/pozorovani/cisla.md.
DERIVED_FROM = {
    "images/cisla/sloupec_kruh_srovnani.jpg": ["f49v", "f57v"],
    "images/cisla/sloupec_kruh_e_obloucek.jpg": ["f49v", "f57v", "f66r"],
}
# Who writes which pictures: the pattern of the path (`*` runs across folders too, the first pattern that fits
# counts), what the picture is when no script of ours drew it, and the scripts. Only patterns whose writing
# code was found in the script are here; a picture that fits none has no origin written down in the project.
IMAGE_ORIGINS = [
    ("data/scans/hires/*", "scan downloaded in a higher resolution", ["scripts/plants/hires.py"]),
    (
        "data/scans/gothic/*",
        "downloaded scan of another manuscript (Leipzig, UB, Ms 758)",
        ["scripts/glyphs/gothic.py"],
    ),
    (
        "data/scans/*",
        "downloaded scan of the manuscript",
        [
            "scripts/glyphs/fetch_all.py",
            "scripts/glyphs/fetch_scans.py",
            "scripts/glyphs/fetch_more.py",
            "scripts/plants/fetch.py",
        ],
    ),
    ("data/plants/herbal/*", "", ["scripts/plants/crops.py"]),
    ("data/plants/pharma/*", "", ["scripts/plants/crops.py"]),
    ("data/plants/overlay_*", "", ["scripts/plants/crops.py"]),
    ("data/plants/montage_*", "", ["scripts/plants/report.py"]),
    ("data/plants/rating/sheet_*", "", ["scripts/plants/rating_sheets.py"]),
    ("docs/distributed/korpusy/system.svg", "", ["scripts/figures/system_diagram.py"]),
    ("images/clanky/*", "", ["scripts/figures/article_figures.py"]),
    ("images/lamac/*", "", ["scripts/figures/lamac_system_figures.py"]),
    ("images/teorie/not_a_hoax_*", "", ["scripts/figures/not_a_hoax_figures.py"]),
    ("images/teorie/f57v_guide_*", "", ["scripts/figures/f57v_cipher_machine_figures.py"]),
    ("images/loupani/*", "", ["scripts/tools/loupani_obalky.py", "scripts/figures/thread_word_figure.py"]),
    ("images/popisky/*", "", ["scripts/figures/label_images.py"]),
    ("images/popisky_opakovane/*", "", ["scripts/figures/label_crops.py"]),
    ("images/cisla/f57v_pasy.jpg", "", ["scripts/figures/ring_strips.py"]),
    ("images/cisla/f57v_prepis.svg", "", ["scripts/f57v_drawing.py"]),
    ("images/mechanismus/m7b_hranol.svg", "", ["scripts/archive/machine_prism.py"]),
    ("images/mechanismus/m[1-7]_*", "", ["scripts/archive/mechanism_figures.py"]),
    ("images/mechanismus/m[89]_*", "", ["scripts/archive/mark_figures.py"]),
    ("images/mechanismus/m1[01]_*", "", ["scripts/archive/mark_figures.py"]),
    ("images/stroje/astra_two_discs_anim.svg", "", ["scripts/figures/astra_two_discs_anim.py"]),
    ("images/stroje/dily_ukazka.svg", "", ["scripts/figure_parts.py"]),
    ("images/stroje/f57v_0*", "", ["scripts/archive/analysis/f57v_device.py"]),
    ("images/stroje/mrizka_*", "", ["scripts/archive/grille_figures.py"]),
    ("images/stroje/okraje_*", "", ["scripts/archive/machines_edges.py"]),
    ("images/stroje/periody_*", "", ["scripts/archive/analysis/wheel_periods.py"]),
    ("images/stroje/popisky_*", "", ["scripts/archive/machines_labels.py"]),
    ("images/stroje/slova_*", "", ["scripts/archive/machines_words.py"]),
    ("images/stroje/synteza_*", "", ["scripts/archive/synthesis_figures.py"]),
    ("images/glyphs/audit_clean_s*", "", ["scripts/glyphs/audit.py"]),
    ("images/glyphs/audit_strict_s*", "", ["scripts/glyphs/audit.py"]),
    ("images/glyphs/audit_loose_s*", "", ["scripts/glyphs/audit.py"]),
    ("images/glyphs/cluster_k*", "", ["scripts/glyphs/analysis.py"]),
    ("images/glyphs/eva_*", "", ["scripts/glyphs/montage.py"]),
    ("images/glyphs/hands_*", "", ["scripts/glyphs/hand.py"]),
    ("images/glyphs/probe_*", "", ["scripts/glyphs/hidden_probe.py"]),
    ("images/glyphs/split_*", "", ["scripts/glyphs/hidden_run.py"]),
    ("images/glyphs/segview_m1.png", "", ["scripts/glyphs/segview.py"]),
]
