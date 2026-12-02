from __future__ import annotations

import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
SIM_TABLE = DOCS / "figures" / "simulations.md"
GITHUB_SIM = "https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/"


def _markdown_files() -> list[Path]:
    return sorted(DOCS.rglob("*.md"))


def test_no_repository_relative_sims_links() -> None:
    pattern = re.compile(r"\]\((?:\.\./)+sims/|href=\"(?:\.\./)+sims/")
    offenders = [
        f"{path.relative_to(ROOT)}: {pattern.search(path.read_text())}"
        for path in _markdown_files()
        if pattern.search(path.read_text())
    ]
    assert offenders == []


def test_every_referenced_sim_is_in_the_review_table() -> None:
    table = SIM_TABLE.read_text(encoding="utf-8")
    referenced = {
        match.group(1)
        for path in _markdown_files()
        for match in re.finditer(r"sims/([a-z0-9_]+)\.py", path.read_text(encoding="utf-8"))
    }
    missing = sorted(name for name in referenced if f"`{name}.py`" not in table)
    assert missing == []


def test_review_table_has_absolute_sources_and_existing_diagrams() -> None:
    table = SIM_TABLE.read_text(encoding="utf-8")
    for line in table.splitlines():
        if not line.startswith("| `"):
            continue
        assert GITHUB_SIM in line, line
        diagram = re.search(r"\]\(([a-z0-9_]+\.png)\)", line)
        assert diagram, line
        assert (DOCS / "figures" / diagram.group(1)).is_file(), diagram.group(1)


def test_every_embedded_figure_has_a_dark_variant() -> None:
    for path in _markdown_files():
        text = path.read_text(encoding="utf-8")
        for line in text.splitlines():
            if line.startswith("!["):
                assert "#only-light" in line or "#only-dark" in line, (
                    f"{path.relative_to(ROOT)}: unpaired image {line}"
                )
        for match in re.finditer(
            r"!\[[^\]]*\]\(([^)#]+)\.png#only-light\)", text
        ):
            light = match.group(1) + ".png"
            dark = match.group(1) + "-dark.png"
            assert (path.parent / light).is_file(), f"{path}: missing {light}"
            assert (path.parent / dark).is_file(), f"{path}: missing {dark}"
            assert f"{match.group(1)}-dark.png#only-dark" in text


def test_theme_has_light_and_dark_palettes() -> None:
    config = yaml.safe_load((ROOT / "mkdocs.yml").read_text(encoding="utf-8"))
    schemes = {
        entry.get("scheme") for entry in config.get("theme", {}).get("palette", [])
    }
    assert {"default", "slate"} <= schemes


def test_every_simulation_has_an_animation() -> None:
    table = SIM_TABLE.read_text(encoding="utf-8")
    assert "diagram only" not in table.lower()
    for line in table.splitlines():
        if line.startswith("| `"):
            assert "../lab/" in line, line


def test_built_site_has_no_repo_relative_hrefs() -> None:
    site = ROOT / "site"
    if not site.is_dir():
        return
    sims = re.compile(r'href="([^"]*sims/[a-z0-9_]+\.py)"')
    escaping = re.compile(
        r'href="((?:\.\./)+(?:sims|tests|sources|scripts)/[^"]*)"'
    )
    offenders = []
    for path in site.rglob("*.html"):
        text = path.read_text(encoding="utf-8", errors="ignore")
        for href in sims.findall(text):
            if not href.startswith(GITHUB_SIM):
                offenders.append(f"{path.relative_to(site)}: {href}")
        for href in escaping.findall(text):
            offenders.append(f"{path.relative_to(site)}: {href}")
    assert offenders == []
