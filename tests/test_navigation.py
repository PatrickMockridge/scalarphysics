from __future__ import annotations

from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
SITE = ROOT / "site"
CONFIG = yaml.safe_load((ROOT / "mkdocs.yml").read_text(encoding="utf-8"))

EXCLUDED = [
    "formal/grading.md",
    "formal/proof-registry.md",
    "analysis/qlf/index.md",
    "analysis/qlf/crosswalk.md",
    "analysis/qlf/universal-gaps.md",
    "experiments/pre-registration-template.md",
    "figures/README.md",
    "methodology/editorial-stance.md",
    "methodology/evidence-tiers.md",
    "methodology/review-checklist.md",
    "methodology/math-formatting.md",
]


def _nav_paths(value: object) -> set[str]:
    paths: set[str] = set()
    if isinstance(value, dict):
        for item in value.values():
            paths |= _nav_paths(item)
    elif isinstance(value, list):
        for item in value:
            paths |= _nav_paths(item)
    elif isinstance(value, str) and value.endswith(".md"):
        paths.add(value)
    return paths


def test_internal_pages_are_not_in_nav() -> None:
    nav = _nav_paths(CONFIG.get("nav", []))
    for path in EXCLUDED:
        assert path not in nav, f"{path} is still in the public nav"


def test_internal_pages_are_not_published() -> None:
    if not SITE.is_dir():
        return
    for path in EXCLUDED:
        built = SITE / path.replace(".md", "") / "index.html"
        assert not built.exists(), f"{path} was published to {built}"


def test_reader_sections_have_landing_pages() -> None:
    for section in ("claims", "tesla", "experiments", "lab", "maxwell", "formal"):
        assert (DOCS / section / "index.md").is_file(), f"docs/{section}/index.md missing"


def test_every_nav_page_exists() -> None:
    for path in _nav_paths(CONFIG.get("nav", [])):
        assert (DOCS / path).is_file(), f"nav points at missing docs/{path}"
