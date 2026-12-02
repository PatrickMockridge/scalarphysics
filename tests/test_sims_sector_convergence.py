from __future__ import annotations

from sims import sector_convergence


def test_records_and_mode_counts() -> None:
    result = sector_convergence.build_result()
    records = {row["record"]: row["new_modes"] for row in result["records"]}
    assert records == {
        "Whittaker": 0,
        "Tesla": 0,
        "Kozyrev": 1,
        "Stargate": 0,
    }
    assert result["new_modes_total"] == 1
    assert result["mode_counts"]["maxwell_only"]["total"] == 2
    assert result["mode_counts"]["kozyrev_only"]["total"] == 3
    assert result["mode_counts"]["both_scalars"]["total"] == 4


def test_certificate_checks_are_clean() -> None:
    result = sector_convergence.build_result()
    assert result["ok"] is True
    assert all(result["checks"].values())
    assert result["zero_coupling_determinant"] == result["expected_determinant"]


def test_result_is_deterministic() -> None:
    assert sector_convergence.build_result() == sector_convergence.build_result()
