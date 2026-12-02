#!/usr/bin/env python3
"""Verify key Tesla patent titles/dates against Google Patents pages.

Network access is optional. Cached pages under data/cache/google-patents/ are
used in --offline mode.
"""

from __future__ import annotations

import argparse
import re
import sys
import time
from pathlib import Path

import requests
from _common import load_yaml, utc_now_iso

KEY_PATENTS = {
    "US334823",
    "US381968",
    "US382280",
    "US454622",
    "US613809",
    "US645576",
    "US649621",
    "US685957",
    "US685958",
    "US787412",
    "US1061206",
    "US1119732",
    "US1655113",
    "US1655114",
}
USER_AGENT = "scalar-physics/0.1 (patent metadata verification)"


def normalize(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", value.lower()).strip()


def fetch_page(url: str, cache: Path, offline: bool) -> str:
    if cache.exists():
        return cache.read_text(encoding="utf-8")
    if offline:
        raise FileNotFoundError(f"offline: no cached page at {cache}")
    response = requests.get(url, timeout=60, headers={"User-Agent": USER_AGENT})
    response.raise_for_status()
    cache.parent.mkdir(parents=True, exist_ok=True)
    cache.write_text(response.text, encoding="utf-8")
    return response.text


def parse_google_patents(html: str) -> tuple[str | None, list[str]]:
    title_match = re.search(
        r'<meta\s+name="DC\.title"\s+content="([^"]*)"', html, re.IGNORECASE
    )
    title = title_match.group(1) if title_match else None
    dates = re.findall(
        r'<meta\s+name="DC\.date"\s+content="([^"]*)"', html, re.IGNORECASE
    )
    return title, dates


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--catalog", type=Path, default=Path("sources/catalog/tesla-patents.yml"))
    parser.add_argument("--cache", type=Path, default=Path("data/cache/google-patents"))
    parser.add_argument("--key-only", action="store_true", default=True)
    parser.add_argument("--all", action="store_true", help="Verify all records (slow).")
    parser.add_argument("--offline", action="store_true")
    parser.add_argument("--rate-limit", type=float, default=1.0)
    args = parser.parse_args()

    data = load_yaml(args.catalog)
    records = data.get("sources", [])
    errors: list[str] = []
    checked = 0
    for record in records:
        number = record.get("identifiers", {}).get("patent_number", "")
        if not args.all and args.key_only and number not in KEY_PATENTS:
            continue
        slug = record.get("identifiers", {}).get("google_patents_slug") or f"{number}A"
        url = f"https://patents.google.com/patent/{slug}/en"
        cache = args.cache / f"{slug}.html"
        try:
            html = fetch_page(url, cache, args.offline)
        except Exception as exc:  # noqa: BLE001
            errors.append(f"{number}: {exc}")
            continue
        title, dates = parse_google_patents(html)
        checked += 1
        if title and normalize(title) != normalize(record.get("title", "")):
            errors.append(
                f"{number}: title mismatch: catalog={record.get('title')!r} google={title!r}"
            )
        granted = record.get("dates", {}).get("granted")
        if granted and dates and not any(granted == item[:10] for item in dates):
            errors.append(f"{number}: granted date {granted} not in Google dates {dates}")
        time.sleep(args.rate_limit)

    print(f"Checked {checked} patent pages; {len(errors)} mismatches/errors.")
    if errors:
        for error in errors:
            print(f"  - {error}", file=sys.stderr)
        return 1
    print(f"Verified at {utc_now_iso()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
