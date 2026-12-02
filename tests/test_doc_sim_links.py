from __future__ import annotations

import re
from pathlib import Path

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
