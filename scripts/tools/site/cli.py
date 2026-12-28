"""
Build the static, offline HTML presentation of the project.

Writes `index.html` into the project root and everything else into `site/`.
Run from the project root: `python3 scripts/build_site.py [--jobs N] [--full]`.

A build is incremental; see the README of this package for what the cache keeps and under which keys.
`--full` ignores the cache.
"""

from __future__ import annotations

import logging
import argparse
import importlib

from PIL import Image

from tools.site import config
from tools.site.site import Site
from tools.site.cache import BuildCache
from tools.site.config import CACHE_FILE
from tools.site.config import DEFAULT_JOBS
from tools.site.link_check import find_broken_references

log = logging.getLogger("build_site")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--jobs",
        type=int,
        default=DEFAULT_JOBS,
        help=f"worker processes for previews, markdown and the check of links (default {DEFAULT_JOBS})",
    )
    parser.add_argument("--full", action="store_true", help="ignore the cache and render everything again")
    arguments = parser.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    logging.getLogger("sh").setLevel(logging.WARNING)
    Image.MAX_IMAGE_PIXELS = None

    site = build(jobs=arguments.jobs, full=arguments.full)

    log.info("documents (md): %d, rendered again: %d", len(site.documents), site.documents_rendered)
    log.info("file pages: %d", len(site.viewable_files))
    log.info("files only listed: %d", len(site.listed_files) - len(site.viewable_files))
    log.info("pictures in the gallery: %d in %d folders", len(site.images), len(site.image_dirs()))
    log.info("previews created: %d", site.thumbnails_created)
    log.info(
        "pictures assigned to a scan: %d, with a page in the name but unassigned: %d",
        len(site.scans_behind),
        len(site.unassigned_images),
    )
    for source, reference in site.missing_references:
        log.info("link to a missing target: %s -> %s", source, reference)
    log.info("links in md to a missing target: %d", len(site.missing_references))
    log.info("stale files removed from site/: %d", site.removed)
    log.info(
        "HTML pages: %d, files rewritten: %d, pages parsed again for the check of links: %d",
        sum(1 for out in site.written if out.endswith(".html")),
        site.rewritten,
        site.pages_parsed,
    )
    log.info("broken links and pictures: %d", len(site.broken))

    if site.broken or site.missing_references:
        raise ValueError(
            f"{len(site.broken)} broken references in generated HTML, "
            f"{len(site.missing_references)} links in md to a missing target"
        )


def generate_pages() -> None:
    """Write the pages of config.GENERATED_PAGES (and their pictures) and config.GENERATED_FILES before the build reads them."""
    for page, module in config.GENERATED_PAGES.items():
        done = importlib.import_module(module).generate(config.ROOT)
        log.info(
            "%s: %s, pictures %d (drawn now %d, stale deleted %d)",
            page,
            "written" if done.written else "unchanged",
            len(done.pictures),
            done.drawn,
            len(done.removed),
        )
    for module in config.GENERATED_FILES:
        written = importlib.import_module(module).generate(config.ROOT)
        log.info("%s: %d files written", module, len(written))


def build(jobs: int = DEFAULT_JOBS, full: bool = False) -> Site:
    """
    Build the whole site and check its links.

    Args:
        jobs: Worker processes; 1 runs everything in this process.
        full: Ignore the cache of the previous build.

    Returns:
        The site with its counters and the list of broken references in `broken`.
    """
    generate_pages()
    cache = BuildCache() if full else BuildCache.load(config.ROOT / CACHE_FILE)
    site = Site(cache=cache, jobs=jobs)
    site.discover_sources()
    site.make_thumbnails()
    site.render_documents()
    site.write_document_pages()
    site.write_file_pages()
    site.write_files_overview()
    site.write_gallery()
    site.write_search_index()
    site.write_assets()
    site.write_redirects()
    site.removed = site.remove_stale_outputs()

    site.broken = find_broken_references(site.collect_references())
    for page, reference in site.broken:
        log.info("broken link: %s -> %s", page, reference)

    site.save_cache()
    return site
