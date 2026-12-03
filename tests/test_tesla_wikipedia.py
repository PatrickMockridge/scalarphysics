from __future__ import annotations

import build_tesla_overrides_from_wikipedia as wiki


def test_parse_us_patents_fixture() -> None:
    page = """
    <p>U.S. patent list</p>
    <ol>
      <li><b>U.S. patent 334,823</b> - <i>Commutator for Dynamo Electric Machines</i> - 1886 January 26 - Elements to prevent sparking.</li>
      <li><b>U.S. patent 1,119,732</b> - <i>Apparatus for Transmitting Electrical Energy</i> - 1914 December 1 - Magnifying transmitter.</li>
    </ol>
    <h2>Other countries</h2>
    """
    records = wiki.parse_us_patents(page)
    assert records["US334823"]["title"] == "Commutator for Dynamo Electric Machines"
    assert records["US334823"]["granted"] == "1886-01-26"
    assert records["US1119732"]["title"] == "Apparatus for Transmitting Electrical Energy"


def test_iso_date() -> None:
    assert wiki.iso_date("1886 January 26") == "1886-01-26"
    assert wiki.iso_date("not a date") is None


def test_merge_preserves_curated_title() -> None:
    existing = {
        "US334823": {
            "title": "Curated Title",
            "confidence": "curated",
            "relevance": "curated note",
        }
    }
    wikipedia = {
        "US334823": {"title": "Wiki Title", "granted": "1886-01-26", "wikipedia_note": "note"}
    }
    merged = wiki.merge(existing, wikipedia, "https://example.invalid")
    assert merged["US334823"]["title"] == "Curated Title"
    assert merged["US334823"]["confidence"] == "curated"
    assert merged["US334823"]["wikipedia_note"] == "note"
