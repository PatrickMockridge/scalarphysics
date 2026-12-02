from __future__ import annotations

import qlf_adapter
import render_gap_map
import validate_universal_gap_map
import yaml


def _map() -> dict:
    return yaml.safe_load(
        validate_universal_gap_map.MAP_PATH.read_text(encoding="utf-8")
    )


def test_gap_map_is_valid() -> None:
    assert validate_universal_gap_map.validate() == []


def test_exactly_ten_gaps_and_eight_requirements() -> None:
    data = _map()
    assert [gap["id"] for gap in data["gaps"]] == [f"G{i}" for i in range(1, 11)]
    assert [req["id"] for req in data["theory_requirements"]] == [
        f"R{i}" for i in range(1, 9)
    ]


def test_headline_verdicts_match_entries() -> None:
    for gap in _map()["gaps"]:
        priorities = validate_universal_gap_map.VERDICT_PRIORITY
        expected = max(
            (entry["verdict"] for entry in gap["qlf_entries"]),
            key=lambda value: priorities[value],
        )
        assert gap["verdict"] == expected, gap["id"]


def test_verdict_counts_are_the_reported_result() -> None:
    counts: dict[str, int] = {}
    for gap in _map()["gaps"]:
        counts[gap["verdict"]] = counts.get(gap["verdict"], 0) + 1
    assert counts == {
        "comes_close": 1,
        "shared_gap": 1,
        "not_closed": 3,
        "no_qlf_content": 5,
    }
    assert counts.get("closed", 0) == 0


def test_no_status_bearing_keys_anywhere() -> None:
    forbidden = {"status", "tier", "qualifier", "components"}

    def walk(value: object) -> None:
        if isinstance(value, dict):
            assert not (forbidden & set(value)), value
            for item in value.values():
                walk(item)
        elif isinstance(value, list):
            for item in value:
                walk(item)

    walk(_map())


def test_policy_and_pin_match_the_contract() -> None:
    data = _map()
    assert data["policy"]["universal_theory_claimed"] is False
    assert data["policy"]["status_moves"] is False
    assert data["policy"]["empirical_status_effect"] == "none"
    assert data["policy"]["host_imports_qlf"] is False
    contract = qlf_adapter.load_contract()
    assert data["qlf"]["commit"] == contract["commit"]
    assert data["qlf"]["repository"] == contract["repository"]


def test_every_qlf_anchor_resolves() -> None:
    for gap in _map()["gaps"]:
        for entry in gap["qlf_entries"]:
            module = entry["qlf_module"]
            if module is None:
                assert entry["anchors"] == []
                assert entry["bridge_axioms"] == []
                assert entry["physical_bridge"] == "NOT_APPLICABLE"
                continue
            for anchor in entry["anchors"]:
                assert qlf_adapter.resolve_anchor(module, anchor).present, anchor
            for axiom in entry["bridge_axioms"]:
                assert validate_universal_gap_map._module_has_axiom(module, axiom), axiom


def test_crosswalk_references_resolve() -> None:
    refs = validate_universal_gap_map._crosswalk_refs()
    for gap in _map()["gaps"]:
        for entry in gap["qlf_entries"]:
            if entry["crosswalk_ref"] is not None:
                assert entry["crosswalk_ref"] in refs


def test_host_anchors_exist_in_the_proof_registry() -> None:
    entry_ids = validate_universal_gap_map._registry_entry_ids()
    data = _map()
    for gap in data["gaps"]:
        for entry_id in gap["host_anchor_refs"]:
            assert entry_id in entry_ids, entry_id
    for entry_id in data["maximal_construction"]["host_anchor_refs"]:
        assert entry_id in entry_ids, entry_id


def test_generated_page_is_current() -> None:
    assert render_gap_map.check() == []
