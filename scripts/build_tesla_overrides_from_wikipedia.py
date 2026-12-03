#!/usr/bin/env python3
"""Merge canonical Tesla patent titles/dates from Wikipedia into the overrides.

The Wikipedia list linked by the archive item is more reliable than OCR for
titles. It is a secondary source (CC BY-SA 4.0); the catalog records it as T5.
Existing hand-curated titles, relevance notes, and tags are preserved.
"""

from __future__ import annotations

import argparse
import html
import re
from pathlib import Path

import requests
from _common import load_yaml, utc_now_iso, write_yaml

URL = "https://en.wikipedia.org/wiki/List_of_Nikola_Tesla_patents"
MONTHS = {
    "january": 1,
    "february": 2,
    "march": 3,
    "april": 4,
    "may": 5,
    "june": 6,
    "july": 7,
    "august": 8,
    "september": 9,
    "october": 10,
    "november": 11,
    "december": 12,
}


def fetch(cache: Path) -> str:
    if cache.exists():
        return cache.read_text(encoding="utf-8")
    response = requests.get(URL, timeout=60, headers={"User-Agent": "scalar-physics/0.1"})
    response.raise_for_status()
    cache.parent.mkdir(parents=True, exist_ok=True)
    cache.write_text(response.text, encoding="utf-8")
    return response.text


def iso_date(value: str) -> str | None:
    match = re.match(r"(\d{4})\s+([A-Za-z]+)\s+(\d{1,2})", value.strip())
    if not match:
        return None
    month = MONTHS.get(match.group(2).lower())
    if not month:
        return None
    return f"{match.group(1)}-{month:02d}-{int(match.group(3)):02d}"


def parse_us_patents(page: str) -> dict[str, dict[str, str]]:
    start = page.find("U.S. patent")
    end = page.find("Other countries", start)
    section = page[start - 500 : end if end > start else len(page)]
    records: dict[str, dict[str, str]] = {}
    for item in re.findall(r"<li[^>]*>(.*?)</li>", section, re.S):
        text = " ".join(html.unescape(re.sub("<[^>]+>", " ", item)).split())
        match = re.search(r"U\.S\. patent\s+([\d,]+)", text)
        if not match:
            continue
        number = "US" + match.group(1).replace(",", "")
        parts = [part.strip() for part in text.split(" - ", 3)]
        if len(parts) < 3:
            continue
        title = parts[1]
        granted = iso_date(parts[2])
        notes = parts[3] if len(parts) > 3 else ""
        records[number] = {
            "title": title,
            "granted": granted or "",
            "wikipedia_note": notes,
        }
    return records


def merge(
    existing: dict[str, dict], wikipedia: dict[str, dict], source_url: str
) -> dict[str, dict]:
    merged = {number: dict(values) for number, values in existing.items()}
    for number, values in wikipedia.items():
        current = merged.setdefault(number, {})
        if current.get("confidence") == "curated":
            current.setdefault("wikipedia_note", values.get("wikipedia_note", ""))
            if not current.get("granted") and values.get("granted"):
                current["granted"] = values["granted"]
            continue
        if values.get("title"):
            current["title"] = values["title"]
        if values.get("granted"):
            current["granted"] = values["granted"]
        if values.get("wikipedia_note"):
            current["wikipedia_note"] = values["wikipedia_note"]
        current["confidence"] = "wikipedia_list"
        current["source"] = "wikipedia_list"
        current["source_url"] = source_url
    reissue = merged.setdefault("USRE11865", {})
    if reissue.get("title", "").startswith("USRE") or not reissue.get("title"):
        reissue["title"] = "Method of Insulating Electric Conductors"
        reissue.setdefault("confidence", "google_patents")
        reissue.setdefault("source", "google_patents")
    return merged


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--cache", type=Path, default=Path("data/cache/wikipedia/tesla-patents.html")
    )
    parser.add_argument(
        "--overrides",
        type=Path,
        default=Path("sources/catalog/tesla-patents.overrides.yml"),
    )
    parser.add_argument("--out", type=Path, default=None)
    parser.add_argument(
        "--allow-extra",
        action="store_true",
        help="Keep Wikipedia entries that have no matching local override.",
    )
    args = parser.parse_args()
    out = args.out or args.overrides

    page = fetch(args.cache)
    wikipedia = parse_us_patents(page)
    existing_data = load_yaml(args.overrides) if args.overrides.exists() else {}
    existing = existing_data.get("overrides", {}) if isinstance(existing_data, dict) else {}
    if existing and not args.allow_extra:
        wikipedia = {number: values for number, values in wikipedia.items() if number in existing}
    merged = merge(existing, wikipedia, URL)
    write_yaml(out, {"overrides": dict(sorted(merged.items()))})
    print(f"Parsed {len(wikipedia)} US patent records; wrote {len(merged)} overrides to {out}")
    print(f"Generated: {utc_now_iso()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
