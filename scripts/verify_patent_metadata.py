#!/usr/bin/env python3
"""Verify Tesla patent titles/dates against Google Patents pages.

Network access is optional. Cached pages under data/cache/google-patents/ are
used in --offline mode. With --write-overrides, the fetched metadata is merged
into the curated overrides file, preserving existing hand-written titles,
relevance notes, and tags.
"""

from __future__ import annotations

import argparse
import re
import sys
import time
from pathlib import Path

import requests
from _common import load_yaml, utc_now_iso, write_yaml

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


def parse_google_patents(html: str) -> tuple[str | None, str | None, str | None]:
    title_match = re.search(
        r'<meta\s+name="DC\.title"\s+content="([^"]*)"', html, re.IGNORECASE | re.DOTALL
    )
    title = " ".join(title_match.group(1).split()) if title_match else None
    filed_match = re.search(
        r'<meta\s+name="DC\.date"\s+content="([^"]*)"\s+scheme="dateSubmitted"',
        html,
        re.IGNORECASE,
    )
    issue_match = re.search(
        r'<meta\s+name="DC\.date"\s+content="([^"]*)"\s+scheme="issue"',
        html,
        re.IGNORECASE,
    )
    filed = filed_match.group(1)[:10] if filed_match else None
    granted = issue_match.group(1)[:10] if issue_match else None
    return title, filed, granted


def merge_overrides(
    existing: dict[str, dict],
    fetched: dict[str, dict],
) -> dict[str, dict]:
    merged = {number: dict(values) for number, values in existing.items()}
    for number, values in fetched.items():
        already_curated = number in existing
        current = merged.setdefault(number, {})
        for key in ("title", "filed", "granted"):
            if not current.get(key) and values.get(key):
                current[key] = values[key]
        current.setdefault("confidence", "curated" if already_curated else "google_patents")
        current.setdefault("source", "curated" if already_curated else "google_patents")
    return merged


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--catalog", type=Path, default=Path("sources/catalog/tesla-patents.yml"))
    parser.add_argument("--cache", type=Path, default=Path("data/cache/google-patents"))
    parser.add_argument("--key-only", action="store_true", default=True)
    parser.add_argument("--all", action="store_true", help="Verify all records (slow).")
    parser.add_argument("--offline", action="store_true")
    parser.add_argument("--rate-limit", type=float, default=1.0)
    parser.add_argument(
        "--overrides",
        type=Path,
        default=Path("sources/catalog/tesla-patents.overrides.yml"),
    )
    parser.add_argument(
        "--write-overrides",
        type=Path,
        default=None,
        help="Merge fetched metadata into this overrides file.",
    )
    parser.add_argument(
        "--strict", action="store_true", help="Exit nonzero on title/date mismatches."
    )
    args = parser.parse_args()

    data = load_yaml(args.catalog)
    records = data.get("sources", [])
    errors: list[str] = []
    warnings: list[str] = []
    fetched: dict[str, dict] = {}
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
        title, filed, granted = parse_google_patents(html)
        checked += 1
        fetched[number] = {"title": title, "filed": filed, "granted": granted}
        if title and normalize(title) != normalize(record.get("title", "")):
            message = f"{number}: title differs: catalog={record.get('title')!r} google={title!r}"
            (warnings if args.write_overrides else errors).append(message)
        catalog_granted = record.get("dates", {}).get("granted")
        if catalog_granted and granted and catalog_granted != granted:
            message = f"{number}: granted date differs: catalog={catalog_granted} google={granted}"
            (warnings if args.write_overrides else errors).append(message)
        time.sleep(args.rate_limit)

    if args.write_overrides:
        existing_data = load_yaml(args.overrides) if args.overrides.exists() else {}
        existing = existing_data.get("overrides", {}) if isinstance(existing_data, dict) else {}
        merged = merge_overrides(existing, fetched)
        write_yaml(args.write_overrides, {"overrides": dict(sorted(merged.items()))})
        print(f"Wrote {len(merged)} overrides to {args.write_overrides}")

    print(f"Checked {checked} patent pages; {len(warnings)} warnings; {len(errors)} errors.")
    for warning in warnings:
        print(f"  warning: {warning}", file=sys.stderr)
    if errors:
        for error in errors:
            print(f"  - {error}", file=sys.stderr)
        return 1
    if args.strict and warnings:
        return 1
    print(f"Verified at {utc_now_iso()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
