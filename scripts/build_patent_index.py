#!/usr/bin/env python3
"""Build a catalog and Markdown index for the local Tesla patent PDFs."""

from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
from datetime import datetime
from pathlib import Path
from typing import Any

from _common import (
    google_patents_url,
    human_bytes,
    load_yaml,
    normalize_patent_number,
    patent_sort_key,
    sha256_file,
    utc_now_iso,
    write_yaml,
)

MONTHS = {
    "january": 1,
    "jan": 1,
    "february": 2,
    "feb": 2,
    "march": 3,
    "mar": 3,
    "april": 4,
    "apr": 4,
    "may": 5,
    "june": 6,
    "jun": 6,
    "july": 7,
    "jul": 7,
    "august": 8,
    "aug": 8,
    "september": 9,
    "sept": 9,
    "sep": 9,
    "october": 10,
    "oct": 10,
    "november": 11,
    "nov": 11,
    "december": 12,
    "dec": 12,
}


def parse_date(value: str | None) -> str | None:
    if not value:
        return None
    cleaned = value.replace(".", "").strip()
    match = re.match(r"([A-Za-z]+),?\s+(\d{1,2}),\s*(\d{4})", cleaned)
    if not match:
        return None
    month_name = match.group(1).lower()
    month = MONTHS.get(month_name)
    if not month:
        return None
    try:
        return datetime(int(match.group(3)), month, int(match.group(2))).date().isoformat()
    except ValueError:
        return None


def pdf_pages(pdf: Path) -> int | None:
    if not shutil.which("pdfinfo"):
        return None
    try:
        output = subprocess.run(
            ["pdfinfo", str(pdf)],
            check=True,
            capture_output=True,
            text=True,
            timeout=30,
        ).stdout
    except (OSError, subprocess.SubprocessError):
        return None
    match = re.search(r"^Pages:\s+(\d+)", output, re.MULTILINE)
    return int(match.group(1)) if match else None


def extract_text(pdf: Path) -> str:
    if not shutil.which("pdftotext"):
        return ""
    try:
        return subprocess.run(
            ["pdftotext", "-f", "1", "-l", "2", "-layout", str(pdf), "-"],
            check=True,
            capture_output=True,
            text=True,
            timeout=60,
        ).stdout
    except (OSError, subprocess.SubprocessError):
        return ""


BAD_TITLE_MARKERS = (
    "peters",
    "photo",
    "lithograph",
    "washington",
    "attorney",
    "attor",
    "witness",
    "inventor",
    "sheet",
    "model",
)


def clean_title(value: str) -> str:
    title = re.sub(r"\s+", " ", value).strip().strip(".,;:")
    if title.isupper():
        title = title.title()
    return title


def plausible_title(title: str) -> bool:
    if not 4 <= len(title) <= 120:
        return False
    if sum(character.isalpha() for character in title) < 3:
        return False
    lowered = title.lower()
    return not any(marker in lowered for marker in BAD_TITLE_MARKERS)


def parse_title(text: str) -> str | None:
    lines = [re.sub(r"\s+", " ", line).strip() for line in text.splitlines()]

    # Most Tesla first pages put the title immediately after the inventor line.
    for index, line in enumerate(lines):
        if not re.match(r"^(N\.?\s*TESLA|NIKOLA\s+TESLA)\b", line, re.IGNORECASE):
            continue
        parts: list[str] = []
        for candidate in lines[index + 1 : index + 7]:
            if not candidate:
                continue
            if re.match(
                r"^(No\.|Patented|Application|\(Application|\(No Model|MODEL|WITNESSES)",
                candidate,
                re.IGNORECASE,
            ):
                break
            if any(marker in candidate.lower() for marker in BAD_TITLE_MARKERS):
                if parts:
                    break
                continue
            parts.append(candidate)
            if candidate.endswith((".", ",")) or len(parts) >= 3:
                break
        if parts:
            title = clean_title(" ".join(parts))
            if plausible_title(title):
                return title

    # Fallback: the line immediately before a "No. 123,456," patent number line.
    for index, line in enumerate(lines):
        if not re.match(r"^No\.?\s*[\d,]+", line):
            continue
        for candidate in reversed(lines[max(0, index - 4) : index]):
            if not candidate:
                continue
            if re.match(r"^(N\.?\s*TESLA|NIKOLA\s+TESLA)\b", candidate, re.IGNORECASE):
                continue
            title = clean_title(candidate)
            if plausible_title(title):
                return title
    return None


def parse_patent_dates(text: str) -> tuple[str | None, str | None]:
    filed = None
    granted = None
    date_pattern = r"([A-Z][a-z]+\.?,?\s+\d{1,2},\s*\d{4})"
    match = re.search(r"(?:Application\s+filed|APPLICATION\s+FILED)\s+" + date_pattern, text)
    if match:
        filed = parse_date(match.group(1))
    match = re.search(r"(?:dated|Patented|PATENTED)\s+" + date_pattern, text)
    if match:
        granted = parse_date(match.group(1))
    return filed, granted


def local_hint(pdf: Path) -> str:
    try:
        return "~/" + str(pdf.resolve().relative_to(Path.home()))
    except ValueError:
        return str(pdf)


FAMILY_RULES: list[tuple[str, str, tuple[str, ...]]] = [
    ("aviation", "Aviation", ("aerial", "air ship", "flying", "helicopter")),
    ("turbine", "Turbine / fluid machinery", ("turbine", "fluid propulsion", "rotor")),
    ("radiant-energy", "Radiant energy", ("radiant", "solar")),
    (
        "wireless-power",
        "Wireless power / resonance",
        (
            "transmission of electrical energy",
            "transmitting electrical energy",
            "electrical energy",
            "transmission of power",
            "distribution",
            "natural medium",
            "natural media",
            "resonance",
            "oscillator",
            "condenser",
            "coil",
            "transformer",
            "magnifying",
            "earth",
            "wireless",
        ),
    ),
    ("lighting", "Lighting / high-frequency supply", ("lamp", "lighting", "light")),
    (
        "ac-motor",
        "AC motor / rotating field",
        ("motor", "electro-magnetic", "electromagnetic", "rotating magnetic"),
    ),
    (
        "dynamo",
        "Dynamo / regulator / commutator",
        ("dynamo", "commutator", "armature", "regulator", "generator", "magneto"),
    ),
    (
        "control-signaling",
        "Control / signaling",
        ("signaling", "signal", "control", "remote", "teleautomaton", "circuit controller"),
    ),
    (
        "sensor-measurement",
        "Sensor / measurement",
        ("meter", "measure", "indicator", "speed", "thermo", "pyromagnetic"),
    ),
]


def classify_patent(title: str) -> tuple[str, str]:
    lowered = title.lower()
    for family, technology, keywords in FAMILY_RULES:
        if any(keyword in lowered for keyword in keywords):
            return family, technology
    return "other", "Other"


def build_record(pdf: Path, overrides: dict[str, Any]) -> dict[str, Any]:
    patent_number = normalize_patent_number(pdf.name)
    override = overrides.get(patent_number, {})
    text = extract_text(pdf)
    ocr_filed, ocr_granted = parse_patent_dates(text)
    ocr_title = parse_title(text)
    if override:
        title = override["title"]
        title_ocr = None
    elif ocr_title:
        title = ocr_title
        title_ocr = ocr_title
    else:
        title = f"{patent_number} (OCR title unverified)"
        title_ocr = None
    filed = override.get("filed") or ocr_filed
    granted = override.get("granted") or ocr_granted
    confidence = override.get("confidence", "curated" if override else "ocr")
    family, technology = classify_patent(title)
    relevance = override.get("relevance") or f"{technology} patent: {title}."
    tags = ["tesla", "patent", *override.get("tags", []), family]
    pages = pdf_pages(pdf)
    record: dict[str, Any] = {
        "id": f"tesla-{patent_number.lower()}",
        "type": "patent",
        "title": title,
        "title_ocr": title_ocr,
        "creators": [{"family": "Tesla", "given": "Nikola", "role": "inventor"}],
        "dates": {
            "filed": filed or "",
            "granted": granted or "",
            "retrieved": "2026-12-02",
        },
        "identifiers": {
            "patent_number": patent_number,
            "google_patents_slug": patent_number
            if patent_number.startswith("USRE")
            else f"{patent_number}A",
            "ia_identifier": "us-613809",
            "ia_file": pdf.name,
            "canonical_url": google_patents_url(patent_number),
        },
        "license": {
            "name": "Expired patent / public domain",
            "spdx": "CC-PDDC",
            "basis": "patent_expired",
        },
        "copyright_status": "public_domain",
        "access": "open",
        "download_policy": "allowed",
        "page_count": pages,
        "files": [
            {
                "name": pdf.name,
                "role": "primary",
                "format": "PDF",
                "size_bytes": pdf.stat().st_size,
                "sha256_local": sha256_file(pdf),
                "local_path_hint": local_hint(pdf),
            }
        ],
        "technology": technology,
        "patent_family": family,
        "relevance": {
            "summary": relevance,
            "claim_ids": ["tesla-non-hertzian"],
            "evidence_tier": "T0",
        },
        "provenance": {
            "retrieved_at": utc_now_iso(),
            "metadata_method": "local_pdf_ocr_plus_overrides",
            "metadata_confidence": confidence,
            "verified": confidence in {"curated", "google_patents", "wikipedia_list"},
            "needs_review": confidence == "ocr" or not filed or not granted,
        },
        "tags": sorted(set(tags)),
    }
    return record


def render_markdown(records: list[dict[str, Any]], total_pages: int) -> str:
    confidence_counts: dict[str, int] = {}
    family_counts: dict[str, int] = {}
    for record in records:
        confidence = record["provenance"]["metadata_confidence"]
        confidence_counts[confidence] = confidence_counts.get(confidence, 0) + 1
        family = record.get("patent_family", "other")
        family_counts[family] = family_counts.get(family, 0) + 1
    lines = [
        "# Tesla Patent Index",
        "",
        "Generated from the 111 PDFs in `~/Downloads/Tesla Patents/`.",
        "Titles and dates use curated, Google Patents, or Wikipedia-list overrides",
        "where present; OCR-derived metadata is marked `metadata_confidence: ocr`.",
        "",
        f"- Patents: **{len(records)}**",
        f"- Total pages: **{total_pages}**",
        "- Source archive item: [`us-613809`](https://archive.org/details/us-613809)",
        "",
        "| Confidence | Count |",
        "|---|---:|",
    ]
    for confidence, count in sorted(confidence_counts.items()):
        lines.append(f"| {confidence} | {count} |")
    lines += [
        "",
        "| Family | Count |",
        "|---|---:|",
    ]
    for family, count in sorted(family_counts.items()):
        lines.append(f"| {family} | {count} |")
    lines += [
        "",
        "Curated, Wikipedia-list, and Google Patents titles are verified against a",
        "canonical source. OCR titles are extracted from the first page and may",
        "contain errors; the confidence column marks them. The raw extracted title",
        "is also retained as `title_ocr` in the YAML catalog. Missing dates are",
        "flagged `needs_review` in the YAML provenance block.",
        "",
        "| Patent | Title | Filed | Granted | Pages | Family | Confidence | Tags |",
        "|---|---|---|---|---:|---|---|---|",
    ]
    for record in records:
        dates = record.get("dates", {})
        tags = (
            ", ".join(
                tag
                for tag in record.get("tags", [])
                if tag not in {"tesla", "patent", record.get("patent_family")}
            )
            or "-"
        )
        title = str(record.get("title", "")).replace("|", "\\|")
        confidence = record["provenance"]["metadata_confidence"]
        lines.append(
            "| {number} | {title} | {filed} | {granted} | {pages} | {family} | {confidence} | {tags} |".format(
                number=record["identifiers"]["patent_number"],
                title=title,
                filed=dates.get("filed") or "?",
                granted=dates.get("granted") or "?",
                pages=record.get("page_count") or "?",
                family=record.get("patent_family", "other"),
                confidence=confidence,
                tags=tags,
            )
        )
    lines.append("")
    return "\n".join(lines)


def build_index(
    tesla_dir: Path,
    overrides_path: Path | None = None,
    markdown_path: Path | None = None,
) -> tuple[list[dict[str, Any]], int]:
    if not tesla_dir.is_dir():
        raise FileNotFoundError(f"Tesla patent directory not found: {tesla_dir}")
    overrides_data = load_yaml(overrides_path) if overrides_path else {}
    overrides = overrides_data.get("overrides", {}) if isinstance(overrides_data, dict) else {}
    pdfs = sorted(
        tesla_dir.glob("US*.pdf"),
        key=lambda path: patent_sort_key(normalize_patent_number(path.name)),
    )
    if not pdfs:
        raise FileNotFoundError(f"No US*.pdf files found in {tesla_dir}")
    records = [build_record(pdf, overrides) for pdf in pdfs]
    total_pages = sum(record.get("page_count") or 0 for record in records)
    if markdown_path is not None:
        markdown_path.parent.mkdir(parents=True, exist_ok=True)
        markdown_path.write_text(render_markdown(records, total_pages), encoding="utf-8")
    return records, total_pages


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--tesla-dir",
        type=Path,
        default=Path.home() / "Downloads" / "Tesla Patents",
    )
    parser.add_argument("--out", type=Path, default=Path("sources/catalog/tesla-patents.yml"))
    parser.add_argument(
        "--overrides",
        type=Path,
        default=Path("sources/catalog/tesla-patents.overrides.yml"),
    )
    parser.add_argument("--markdown", type=Path, default=Path("docs/tesla/patent-index.md"))
    parser.add_argument(
        "--limit", type=int, default=None, help="Only build the first N records (debugging)."
    )
    args = parser.parse_args()

    try:
        records, total_pages = build_index(
            args.tesla_dir,
            args.overrides,
            args.markdown if args.limit is None else None,
        )
    except FileNotFoundError as exc:
        print(exc, file=sys.stderr)
        return 2

    if args.limit is not None:
        records = records[: args.limit]
        total_pages = sum(record.get("page_count") or 0 for record in records)

    catalog = {
        "schema_version": 1,
        "collection": "tesla-patents",
        "generated_at": utc_now_iso(),
        "count": len(records),
        "total_pages": total_pages,
        "sources": records,
    }
    write_yaml(args.out, catalog)
    print(
        f"Wrote {len(records)} patents ({total_pages} pages, "
        f"{human_bytes(sum((record.get('files') or [{}])[0].get('size_bytes') or 0 for record in records))}) "
        f"to {args.out}"
    )
    if args.markdown and args.limit is None:
        print(f"Wrote Markdown index to {args.markdown}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
