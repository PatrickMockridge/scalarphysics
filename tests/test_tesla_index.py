from __future__ import annotations

from pathlib import Path

import build_patent_index as builder
import pytest

TESLA_DIR = Path.home() / "Downloads" / "Tesla Patents"
OVERRIDES = Path("sources/catalog/tesla-patents.overrides.yml")


def test_normalize_patent_number() -> None:
    assert builder.normalize_patent_number("US350954A.pdf") == "US350954"
    assert builder.normalize_patent_number("USRE11865.pdf") == "USRE11865"


def test_parse_date() -> None:
    assert builder.parse_date("January 26, 1886") == "1886-01-26"
    assert builder.parse_date("not a date") is None


def test_parse_title_from_fixture() -> None:
    text = """
UNITED STATES PATENT OFFICE.
NIKOLA TESLA, OF NEW YORK, N. Y.
COMMUTATOR FOR DYNAMO-ELECTRIC MACHINES.
SPECIFICATION forming part of Letters Patent No. 334,823, dated January 26, 1886.
"""
    assert builder.parse_title(text) == "Commutator For Dynamo-Electric Machines"


@pytest.mark.skipif(not TESLA_DIR.is_dir(), reason="local Tesla patent directory not present")
def test_build_index_counts_and_key_metadata() -> None:
    records, total_pages = builder.build_index(TESLA_DIR, OVERRIDES, markdown_path=None)
    assert len(records) == 111
    assert total_pages == 493
    by_number = {record["identifiers"]["patent_number"]: record for record in records}
    assert by_number["US613809"]["title"].startswith("Method of and Apparatus")
    assert by_number["US613809"]["dates"]["granted"] == "1898-11-08"
    assert by_number["US334823"]["title"].startswith("Commutator")
    assert by_number["US334823"]["dates"]["granted"] == "1886-01-26"


@pytest.mark.skipif(not TESLA_DIR.is_dir(), reason="local Tesla patent directory not present")
def test_all_titles_are_non_placeholder() -> None:
    records, _total_pages = builder.build_index(TESLA_DIR, OVERRIDES, markdown_path=None)
    assert all(record["title"].strip() for record in records)
    assert all("OCR title unverified" not in record["title"] for record in records)
    assert any(
        record["provenance"]["metadata_confidence"] == "wikipedia_list"
        for record in records
    )
    assert all(
        record["provenance"]["verified"] or record["provenance"]["needs_review"]
        for record in records
    )
