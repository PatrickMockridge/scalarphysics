from __future__ import annotations

import pytest

from sims import coupled_modes


def test_checks_pass() -> None:
    result = coupled_modes.build_result()
    assert all(result["checks"].values())


def test_efficiency_values() -> None:
    result = coupled_modes.build_result()
    by_kappa = {row["kappa"]: row for row in result["efficiency_table"]}
    assert by_kappa[0.0]["efficiency"] == pytest.approx(0.0)
    assert by_kappa[1.0]["efficiency"] == pytest.approx(1.0)
    assert by_kappa[2.0]["efficiency"] == pytest.approx(0.64)


def test_bound_and_factorization() -> None:
    result = coupled_modes.build_result()
    for row in result["efficiency_table"]:
        assert 0.0 <= row["efficiency"] <= 1.0
        assert row["factorization_residual"] == pytest.approx(0.0, abs=1e-15)


def test_passive_fraction_is_a_different_quantity() -> None:
    result = coupled_modes.build_result()
    by_kappa = {row["kappa"]: row for row in result["efficiency_table"]}
    assert by_kappa[1.0]["passive_fraction"] == pytest.approx(0.5)
    assert by_kappa[1.0]["passive_fraction"] != by_kappa[1.0]["efficiency"]


def test_result_is_deterministic() -> None:
    assert coupled_modes.build_result() == coupled_modes.build_result()
