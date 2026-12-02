"""MkDocs build hooks for the scalar-physics site."""

from __future__ import annotations

import logging
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from math_text import process_search_index  # noqa: E402

log = logging.getLogger("mkdocs")


def on_post_build(config, **kwargs) -> None:
    """Replace raw TeX in the search index with readable plain text."""
    site_dir = Path(config["site_dir"])
    path = site_dir / "search" / "search_index.json"
    if not path.is_file():
        log.warning("math search hook: %s not found", path)
        return
    changed, replacements = process_search_index(path)
    log.info(
        "math search hook: %d documents changed, %d math delimiters converted",
        changed,
        replacements,
    )
