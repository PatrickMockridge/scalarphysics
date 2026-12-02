#!/usr/bin/env python3
"""Audit the built site for links that GitHub Pages cannot serve.

GitHub Pages publishes only ``docs/``; a repository-relative link such as
``../../sims/foo.py`` resolves on disk but 404s on the published site. This
check rejects any sims/tests/sources/scripts link that escapes ``docs/`` and
requires Python source links to be absolute GitHub URLs.
"""

from __future__ import annotations

import argparse
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
GITHUB_SIM = "https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/"
ESCAPING = re.compile(r"(?:\.\./)+(?:sims|tests|sources|scripts)/")
SIMS = re.compile(r"(?:^|/)(sims/[a-z0-9_]+\.py)$")


class LinkParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.links: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        for name, value in attrs:
            if name in {"href", "src"} and value:
                self.links.append(value)


def audit(site: Path = SITE) -> list[str]:
    if not site.is_dir():
        return [f"missing built site: {site}"]
    errors: list[str] = []
    for path in sorted(site.rglob("*.html")):
        parser = LinkParser()
        parser.feed(path.read_text(encoding="utf-8", errors="ignore"))
        relative = path.relative_to(site)
        for link in parser.links:
            if ESCAPING.search(link):
                errors.append(f"{relative}: escaping repo link {link}")
            match = SIMS.search(link)
            if match and not link.startswith(GITHUB_SIM):
                errors.append(f"{relative}: local sim source link {link}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--site", type=Path, default=SITE)
    args = parser.parse_args()
    errors = audit(args.site)
    if errors:
        for error in errors:
            print(f"FAIL: {error}", file=sys.stderr)
        return 1
    print("OK: built site has no escaping sims/tests/sources/scripts links")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
