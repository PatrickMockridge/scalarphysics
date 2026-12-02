from __future__ import annotations

import pytest

from sims import scalar_sector


def test_checks_pass() -> None:
    result = scalar_sector.build_result()
    assert all(result["checks"].values())


def test_classification_rows() -> None:
    result = scalar_sector.build_result()
    assert len(result["classification"]) == 5


def test_whittaker_table() -> None:
    result = scalar_sector.build_result()
    rows = result["whittaker_table"]
    assert len(rows) == 9
    assert all(row["max_abs_error"] < 1e-12 for row in rows)
    assert all(row["coefficient_error"] < 1e-12 for row in rows)
    assert rows[0]["gram_determinant"] < rows[-1]["gram_determinant"]


def test_proca_table() -> None:
    result = scalar_sector.build_result()
    rows = result["proca_weight_table"]
    assert len(rows) == 6
    assert rows[2]["omega_over_omega0"] == 2.0
    assert rows[2]["longitudinal_weight"] == pytest.approx(0.25)
    assert result["pdg"]["cutoff_hz"] == pytest.approx(2.417989e-4, rel=1e-6)


def test_light_scalar_dimensions() -> None:
    result = scalar_sector.build_result()
    light = result["light_scalar"]
    assert light["operator_dimension"] == 5
    assert light["suppressed_dimension"] == 4


def test_result_is_deterministic() -> None:
    assert scalar_sector.build_result() == scalar_sector.build_result()
