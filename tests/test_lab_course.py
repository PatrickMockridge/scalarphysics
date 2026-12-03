"""Structural checks for the guided lab course.

The lab is a course, not a directory: numbered pages, a fixed pedagogical
shell, a check with a collapsible answer, a claim or record line, and
previous/next links that follow the nav order. These checks keep that contract
from drifting. They do not assert prose, numbers, or claim statuses.
"""

from __future__ import annotations

import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
LAB_DIR = ROOT / "docs" / "lab"
CONFIG = yaml.safe_load((ROOT / "mkdocs.yml").read_text(encoding="utf-8"))

REQUIRED_H2 = [
    "## The question",
    "## Predict",
    "## The model",
    "## What you are seeing",
    "## Check",
    "## What this establishes",
    "## What it does not show",
]


def _nav_paths(value: object) -> list[str]:
    paths: list[str] = []
    if isinstance(value, dict):
        for item in value.values():
            paths.extend(_nav_paths(item))
    elif isinstance(value, list):
        for item in value:
            paths.extend(_nav_paths(item))
    elif isinstance(value, str) and value.endswith(".md"):
        paths.append(value)
    return paths


def _lab_nav() -> list[str]:
    paths = [p for p in _nav_paths(CONFIG.get("nav", [])) if p.startswith("lab/")]
    assert paths and paths[0] == "lab/index.md", "lab/index.md must lead the lab nav"
    return paths


def _lab_pages() -> list[str]:
    return [p for p in _lab_nav() if p != "lab/index.md"]


def test_course_has_seventeen_numbered_labs() -> None:
    pages = _lab_pages()
    assert len(pages) == 17, f"expected 17 labs, found {len(pages)}"
    for position, path in enumerate(pages, start=1):
        text = (ROOT / "docs" / path).read_text(encoding="utf-8")
        match = re.match(r"^# Lab (\d{2}) — ", text)
        assert match, f"{path}: H1 must match '# Lab NN — '"
        assert int(match.group(1)) == position, (
            f"{path}: lab number {match.group(1)} does not match nav position {position}"
        )


def test_course_pages_have_the_pedagogical_shell() -> None:
    for path in _lab_pages():
        text = (ROOT / "docs" / path).read_text(encoding="utf-8")
        for heading in REQUIRED_H2:
            assert heading in text, f"{path}: missing {heading!r}"
        assert "**Claim:**" in text or "**Record:**" in text, (
            f"{path}: missing a claim or record line"
        )
        assert "!!! question" in text, f"{path}: missing a Check question"
        assert '??? note "Answer"' in text, f"{path}: missing a collapsible answer"
        assert "**Previous:**" in text and "**Next:**" in text, (
            f"{path}: missing previous/next footer"
        )


def test_course_pages_keep_the_model_warning() -> None:
    for path in _lab_pages():
        text = (ROOT / "docs" / path).read_text(encoding="utf-8")
        lower = text.lower()
        assert "!!! warning" in lower, f"{path}: missing warning block"
        assert "not a measurement" in lower, (
            f"{path}: warning must say the model is not a measurement"
        )


def test_course_map_links_every_lab() -> None:
    text = (LAB_DIR / "index.md").read_text(encoding="utf-8")
    lower = text.lower()
    assert "!!! warning" in lower, "index: missing warning block"
    assert "not measurements" in lower, "index: warning must say the models are not measurements"
    for path in _lab_pages():
        name = Path(path).name
        assert f"]({name})" in text, f"index: missing link to {name}"


def test_details_extension_is_enabled() -> None:
    extensions = CONFIG.get("markdown_extensions", [])
    assert any(
        item == "pymdownx.details"
        or isinstance(item, dict)
        and item.get("pymdownx.details") is not None
        for item in extensions
    ), "mkdocs.yml must enable pymdownx.details for the check answers"
