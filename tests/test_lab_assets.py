from __future__ import annotations

import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
LAB_DIR = ROOT / "docs" / "lab"
DEMO_DIR = ROOT / "docs" / "assets" / "js" / "demos"
LAB_ENTRY = ROOT / "docs" / "assets" / "js" / "lab.mjs"
CSS_PATH = ROOT / "docs" / "assets" / "css" / "lab.css"


def _lab_pages() -> list[Path]:
    return sorted(LAB_DIR.glob("*.md"))


def _nav_paths(value: object) -> set[str]:
    paths: set[str] = set()
    if isinstance(value, dict):
        for item in value.values():
            paths |= _nav_paths(item)
    elif isinstance(value, list):
        for item in value:
            paths |= _nav_paths(item)
    elif isinstance(value, str):
        if value.endswith(".md"):
            paths.add(value)
    return paths


def test_every_data_lab_has_a_demo_module() -> None:
    entry = LAB_ENTRY.read_text(encoding="utf-8")
    seen: set[str] = set()
    for page in _lab_pages():
        text = page.read_text(encoding="utf-8")
        for demo_id in re.findall(r'data-lab="([^"]+)"', text):
            seen.add(demo_id)
            assert (DEMO_DIR / f"{demo_id}.mjs").is_file(), (
                f"{page.name}: missing demo module for {demo_id}"
            )
            assert f'"{demo_id}"' in entry, f"{page.name}: {demo_id} not in lab.mjs"
    assert seen, "no lab demos found"


def test_lab_pages_are_in_mkdocs_nav() -> None:
    config = yaml.safe_load((ROOT / "mkdocs.yml").read_text(encoding="utf-8"))
    nav = _nav_paths(config.get("nav", []))
    for page in _lab_pages():
        relative = page.relative_to(ROOT / "docs").as_posix()
        assert relative in nav, f"{relative} is not in mkdocs.yml nav"


def test_lab_theme_overrides_foreground_tokens() -> None:
    css = CSS_PATH.read_text(encoding="utf-8")
    block = re.search(r'\[data-md-color-scheme="slate"\]\s*\{(.*?)\}', css, re.S)
    assert block, "lab.css has no slate theme block"
    for token in ("--lab-fg", "--lab-muted", "--lab-bg", "--lab-grid"):
        assert f"{token}:" in block.group(1), f"slate theme does not override {token}"
    theme = (ROOT / "docs/assets/js/lib/theme.mjs").read_text(encoding="utf-8")
    assert "getComputedStyle(document.body)" in theme, (
        "palette must be read from the element that carries the scheme attribute"
    )


def test_lab_assets_are_wired_into_mkdocs() -> None:
    config = yaml.safe_load((ROOT / "mkdocs.yml").read_text(encoding="utf-8"))
    extra_css = config.get("extra_css", [])
    extra_js = config.get("extra_javascript", [])
    assert "assets/css/lab.css" in extra_css
    assert any(
        item == "assets/js/lab.mjs"
        or isinstance(item, dict)
        and item.get("path") == "assets/js/lab.mjs"
        for item in extra_js
    )
    assert CSS_PATH.is_file()
    assert LAB_ENTRY.is_file()


def test_lab_pages_carry_the_toy_model_warning() -> None:
    for page in _lab_pages():
        text = page.read_text(encoding="utf-8").lower()
        assert "!!! warning" in text, f"{page.name}: missing warning block"
        assert "not a measurement" in text or "not measurements" in text, (
            f"{page.name}: warning must say the demo is not a measurement"
        )


def test_lab_assets_have_no_external_runtime_urls() -> None:
    files = sorted(DEMO_DIR.glob("*.mjs")) + sorted((ROOT / "docs/assets/js/lib").glob("*.mjs"))
    files.append(LAB_ENTRY)
    files.append(CSS_PATH)
    for path in files:
        text = path.read_text(encoding="utf-8")
        assert not re.search(r"https?://", text), f"{path}: external URL in lab asset"


def test_lab_pages_do_not_add_claim_ids() -> None:
    for page in _lab_pages():
        text = page.read_text(encoding="utf-8")
        assert "claim_id:" not in text.lower()
        assert "**claim id:**" not in text.lower()
