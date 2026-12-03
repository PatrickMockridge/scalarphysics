from __future__ import annotations

import argparse
import json
from pathlib import Path

import fetch_sources
import pytest


def test_select_text_prefers_djvu() -> None:
    files = [
        {"name": "A_djvu.txt", "size": "10"},
        {"name": "A.pdf", "size": "100"},
        {"name": "A_text.pdf", "size": "90"},
    ]
    selected = fetch_sources.select_files(files, "text")
    assert [item["name"] for item in selected] == ["A_djvu.txt"]


def test_select_primary_excludes_text_pdf() -> None:
    files = [
        {"name": "A.pdf"},
        {"name": "A_text.pdf"},
        {"name": "A_djvu.txt"},
    ]
    selected = fetch_sources.select_files(files, "primary")
    assert [item["name"] for item in selected] == ["A.pdf"]


def test_select_page_text_pdfs() -> None:
    files = [
        {"name": "A.pdf"},
        {"name": "A_text.pdf"},
        {"name": "B_text.pdf"},
    ]
    selected = fetch_sources.select_files(files, "page-text")
    assert [item["name"] for item in selected] == ["A_text.pdf", "B_text.pdf"]


def test_all_requires_allow_large() -> None:
    files = [{"name": "A.pdf"}]
    with pytest.raises(ValueError):
        fetch_sources.select_files(files, "all")
    assert fetch_sources.select_files(files, "all", allow_large=True) == files


def test_forbidden_source_is_not_planned(tmp_path: Path) -> None:
    source = {
        "id": "restricted",
        "access": "link_only",
        "download_policy": "forbidden",
        "identifiers": {"ia_identifier": "restricted-item"},
    }
    entries = fetch_sources.plan_item(
        source, {"files": []}, "text", raw_dir=tmp_path, allow_large=False
    )
    assert entries[0]["action"] == "forbidden"


def test_plan_item_builds_expected_entries(tmp_path: Path) -> None:
    source = {
        "id": "open",
        "access": "open",
        "download_policy": "allowed",
        "identifiers": {"ia_identifier": "item"},
    }
    metadata = {
        "files": [
            {"name": "A_djvu.txt", "size": "10", "md5": "a" * 32},
            {"name": "A.pdf", "size": "100", "md5": "b" * 32},
        ]
    }
    entries = fetch_sources.plan_item(source, metadata, "text", raw_dir=tmp_path, allow_large=False)
    assert len(entries) == 1
    assert entries[0]["file"] == "A_djvu.txt"
    assert entries[0]["url"] == "https://archive.org/download/item/A_djvu.txt"
    assert entries[0]["action"] == "would_download"


def test_offline_missing_cache_raises(tmp_path: Path) -> None:
    with pytest.raises(RuntimeError):
        fetch_sources.fetch_metadata("missing-item", tmp_path, offline=True)


def test_metadata_cache_roundtrip(tmp_path: Path) -> None:
    identifier = "fixture"
    cache = fetch_sources.metadata_path(tmp_path, identifier)
    cache.parent.mkdir(parents=True)
    cache.write_text(json.dumps({"files": [{"name": "A_djvu.txt"}]}), encoding="utf-8")
    data = fetch_sources.fetch_metadata(identifier, tmp_path, offline=True)
    assert data["files"][0]["name"] == "A_djvu.txt"


def test_resolve_targets_alias() -> None:
    args = argparse.Namespace(
        ids=["ia-stargate-scalar-waves"], collection=None, catalog_dir=Path("sources/catalog")
    )
    source_map = fetch_sources.source_index(Path("sources/catalog"))
    targets = fetch_sources.resolve_targets(source_map, args)
    assert targets[0]["id"] == "ia-project-stargate-scalar-waves"
