"""Check that every internal Markdown anchor points at an existing heading.

``scripts/check_links.py`` ignores URL fragments and MkDocs link validation is
set to ignore anchors, so a renamed heading can silently break every link into
it. This test renders each page with the same TOC extension MkDocs uses and
compares the resulting heading ids against the fragments used in the docs.
"""

from __future__ import annotations

import re
from pathlib import Path
from urllib.parse import unquote

import markdown
import pytest

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"

LINK_RE = re.compile(r"\]\(([^)\n]+)\)")
FENCE_RE = re.compile(r"(?ms)^\s*(```|~~~).*?^\s*\1\s*$")
HEADING_ID_RE = re.compile(r'<h[1-6] id="([^"]+)"')
HTML_ID_RE = re.compile(r'\bid="([^"]+)"')


def _strip_fences(text: str) -> str:
    return FENCE_RE.sub("", text)


def _target_text(link: str) -> str:
    link = link.strip()
    if link.startswith("<") and link.endswith(">"):
        link = link[1:-1]
    return link.split()[0] if link.split() else ""


def _heading_ids(path: Path) -> set[str]:
    text = path.read_text(encoding="utf-8")
    renderer = markdown.Markdown(extensions=["toc"])
    html = renderer.convert(text)
    return set(HEADING_ID_RE.findall(html)) | set(HTML_ID_RE.findall(html))


def _anchor_errors() -> list[str]:
    errors: list[str] = []
    cache: dict[Path, set[str]] = {}
    for source in sorted(DOCS.rglob("*.md")):
        text = _strip_fences(source.read_text(encoding="utf-8"))
        for match in LINK_RE.finditer(text):
            target = _target_text(match.group(1))
            if not target or "://" in target or target.startswith(("mailto:", "tel:")):
                continue
            if "#" not in target:
                continue
            path_part, fragment = target.split("#", 1)
            fragment = unquote(fragment)
            if not fragment:
                continue
            if path_part:
                if path_part.startswith("/"):
                    dest = ROOT / path_part.lstrip("/")
                else:
                    dest = (source.parent / path_part).resolve()
                if not dest.is_file() or dest.suffix != ".md":
                    continue
            else:
                dest = source
            ids = cache.setdefault(dest, _heading_ids(dest))
            if fragment not in ids:
                errors.append(
                    f"{source.relative_to(ROOT)} -> {target}: no heading id {fragment!r}"
                )
    return errors


def test_internal_anchors_resolve() -> None:
    errors = _anchor_errors()
    assert not errors, "\n".join(errors)


if __name__ == "__main__":
    raise SystemExit(pytest.main([__file__, "-q"]))
