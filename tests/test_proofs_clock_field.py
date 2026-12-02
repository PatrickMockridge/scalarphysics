from __future__ import annotations

import pytest
import sympy as sp

from proofs import clock_field


def test_certificate_is_clean() -> None:
    certificate = clock_field.certificate()
    assert certificate["ok"] is True
    assert certificate["residuals"] == ["0"] * 9


def test_general_diagonal_lapse() -> None:
    case = clock_field.general_diagonal()
    assert case["unit_normal_norm"] == "-1"
    assert case["lapse"] == "N"
    assert case["unit_normal_residual"] == "0"
    assert case["lapse_residual"] == "0"


def test_schwarzschild_lapse() -> None:
    case = clock_field.schwarzschild()
    assert case["f_definition"] == "1 - 2*M/r"
    assert case["unit_normal_norm"] == "-1"
    assert case["lapse"] == "sqrt(f)"
    assert case["lapse_residual"] == "0"


def test_flrw_lapse_is_one() -> None:
    case = clock_field.flrw()
    assert case["unit_normal_norm"] == "-1"
    assert case["lapse"] == "1"
    assert case["lapse_residual"] == "0"


def test_null_gradient_is_rejected() -> None:
    ginv = sp.diag(-1, 1, 1, 1)
    with pytest.raises(ValueError):
        clock_field.unit_normal_norm(ginv, sp.Matrix([1, 1, 0, 0]))
