from __future__ import annotations

import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
CONFIG = yaml.safe_load((ROOT / "mkdocs.yml").read_text(encoding="utf-8"))

SPOILERS = [
    "## the short answer",
    "not a third mode",
    "contains no third mode",
    "ordinary near-field",
    "primary effect is null",
    "internally inconsistent",
    "do not specify a measured mechanism",
    "not on a shared field",
    "which parts survive",
    "later experiments do not find",
    "promoted into a new force",
    "no reliable evidence",
    "unsubstantiated",
]


def _nav_order(value: object) -> list[str]:
    paths: list[str] = []
    if isinstance(value, dict):
        for item in value.values():
            paths.extend(_nav_order(item))
    elif isinstance(value, list):
        for item in value:
            paths.extend(_nav_order(item))
    elif isinstance(value, str) and value.endswith(".md"):
        paths.append(value)
    return paths


def test_home_is_spoiler_free_and_forward_linked() -> None:
    text = (DOCS / "index.md").read_text(encoding="utf-8")
    lower = text.lower()
    assert text.startswith("# The scalar-wave question\n")
    for phrase in SPOILERS:
        assert phrase not in lower, f"Home still contains {phrase!r}"
    for target in (
        "start-here.md",
        "maxwell/index.md",
        "maxwell/04-whittaker-two-scalars.md",
        "maxwell/06-the-tesla-thread.md",
        "kozyrev/index.md",
        "stargate/channel.md",
        "claims/index.md",
        "experiments/index.md",
        "formal/index.md",
        "lab/index.md",
        "convergence.md",
        "open-questions.md",
        "conclusions.md",
        "study/glossary.md",
        "study/timeline.md",
        "bibliography/bibliography.md",
        "claims/how-we-grade.md",
    ):
        assert f"]({target}" in text, f"Home does not link {target}"
    assert re.search(r"^\|.*\|$", text, re.M), "Home has no forward route table"


def test_conclusions_is_last_in_part_iv() -> None:
    assert (DOCS / "conclusions.md").is_file()
    part_iv = None
    for item in CONFIG["nav"]:
        if not isinstance(item, dict):
            continue
        for key, value in item.items():
            if key.startswith("Part IV"):
                part_iv = value
    assert part_iv is not None, "Part IV is missing from the nav"
    ordered = _nav_order(part_iv)
    assert ordered[-1] == "conclusions.md"
    assert ordered[-2] == "open-questions.md"


def test_conclusions_page_has_status_and_backward_map() -> None:
    text = (DOCS / "conclusions.md").read_text(encoding="utf-8")
    assert "Status of this page" in text
    assert "moves no claim status" in text
    assert "## Where this was established" in text
    for heading in (
        "## What is settled",
        "## What the evidence constrains",
        "## What would follow if the conditional",
        "## What remains open",
    ):
        assert heading in text, f"missing heading {heading!r}"
    for target in (
        "index.md",
        "start-here.md",
        "study/scalar-sector.md",
        "study/helmholtz-response.md",
        "study/generous-case.md",
        "study/generous-world.md",
        "maxwell/04-whittaker-two-scalars.md",
        "maxwell/05-longitudinal-proca-bounds.md",
        "tesla/index.md",
        "kozyrev/index.md",
        "stargate/channel.md",
        "claims/index.md",
        "experiments/index.md",
        "convergence.md",
        "open-questions.md",
        "lab/index.md",
    ):
        assert f"]({target}" in text, f"conclusions do not link {target}"
    assert not text.startswith("---")
    assert "claim_id" not in text
    assert not re.search(r"^\s*(primary|qualifier|tier):", text, re.M)


def test_start_here_routes_to_conclusions() -> None:
    text = (DOCS / "start-here.md").read_text(encoding="utf-8")
    assert "## The answer in one paragraph" not in text
    assert "not a third mode" not in text.lower()
    assert "internal contradictions" not in text.lower()
    paths = text.split("## Four reading paths", 1)[1]
    assert paths.count("conclusions.md") >= 4, "reading paths do not end at the tail"
