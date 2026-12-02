from __future__ import annotations

from collections import Counter

import jsonschema
from _common import SCHEMA_PATH, iter_sources, load_catalogs, load_yaml


def test_every_catalog_validates() -> None:
    schema = load_yaml(SCHEMA_PATH)
    validator = jsonschema.Draft202012Validator(schema)
    catalogs = load_catalogs()
    assert catalogs
    for path, data in catalogs:
        errors = sorted(validator.iter_errors(data), key=lambda error: list(error.path))
        assert not errors, f"{path}: {errors[0].message}"


def test_source_ids_are_unique() -> None:
    ids = [source["id"] for _collection, source, _path in iter_sources()]
    duplicates = [source_id for source_id, count in Counter(ids).items() if count > 1]
    assert not duplicates


def test_link_only_sources_are_forbidden() -> None:
    for _collection, source, _path in iter_sources():
        if source.get("access") == "link_only":
            assert source.get("download_policy") == "forbidden", source["id"]


def test_whittaker_volume_two_is_link_only() -> None:
    sources = {source["id"]: source for _collection, source, _path in iter_sources()}
    vol2 = sources["whittaker-aether-vol2-1953"]
    assert vol2["access"] == "link_only"
    assert vol2["download_policy"] == "forbidden"


def test_stargate_scope_note_records_scalar_framing() -> None:
    sources = {source["id"]: source for _collection, source, _path in iter_sources()}
    stargate = sources["ia-project-stargate-scalar-waves"]
    assert "scalar" in stargate["scope_note"].lower()
    assert stargate["editorial_claims"][0]["attributed_to"].startswith("Harald Kautz")


def test_tesla_catalog_has_expected_count() -> None:
    sources = {source["id"]: source for _collection, source, _path in iter_sources()}
    if "tesla-us613809" not in sources:
        return
    patents = [source for source in sources.values() if source["id"].startswith("tesla-us")]
    assert len(patents) == 111
    assert sum(source.get("page_count") or 0 for source in patents) == 493
