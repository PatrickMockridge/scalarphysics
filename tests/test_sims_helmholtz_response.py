from __future__ import annotations

import math

import pytest

from sims import helmholtz_response


def test_checks_pass() -> None:
    result = helmholtz_response.build_result()
    assert all(result["checks"].values())


def test_massless_table() -> None:
    result = helmholtz_response.build_result()
    rows = result["massless_table"]
    assert len(rows) == 6
    by_alpha = {row["alpha"]: row for row in rows}
    assert by_alpha[1e-2]["exact_x"] == pytest.approx(0.09983364, rel=1e-6)
    assert by_alpha[1e-2]["relative_error"] == pytest.approx(
        -1.6636e-3, rel=1e-4
    )


def test_massive_table() -> None:
    result = helmholtz_response.build_result()
    rows = result["massive_table"]
    assert len(rows) == 6
    for row in rows:
        assert row["relative_error"] == pytest.approx(
            row["predicted_correction"], abs=1e-5
        )


def test_passive_table() -> None:
    result = helmholtz_response.build_result()
    rows = result["passive_table"]
    assert len(rows) == 9
    by_kappa = {row["kappa"]: row for row in rows}
    assert by_kappa[1.0]["efficiency"] == pytest.approx(1.0)
    assert by_kappa[2.0]["efficiency"] == pytest.approx(0.64)
    assert by_kappa[1.0]["passive_fraction"] == pytest.approx(0.5)


def test_kms_ratio() -> None:
    result = helmholtz_response.build_result()
    rows = result["kms_table"]
    assert len(rows) == 5
    by_beta = {row["beta_omega"]: row for row in rows}
    assert by_beta[1.0]["p0_over_p1"] == pytest.approx(math.e, rel=1e-12)
    assert all(row["max_ratio_error"] < 1e-12 for row in rows)


def test_classification_rows() -> None:
    result = helmholtz_response.build_result()
    assert len(result["classification"]) == 5


def test_result_is_deterministic() -> None:
    assert (
        helmholtz_response.build_result()
        == helmholtz_response.build_result()
    )
