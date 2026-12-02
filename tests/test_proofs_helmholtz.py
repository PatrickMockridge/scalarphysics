from __future__ import annotations

import sympy as sp

from proofs import helmholtz_limit


def test_neck_series_coefficients() -> None:
    y = sp.symbols("y", positive=True)
    series = sp.expand(helmholtz_limit.neck_series(3))
    assert series.coeff(y, 1) == 1
    assert series.coeff(y, 2) == sp.Rational(1, 3)
    assert series.coeff(y, 3) == sp.Rational(2, 15)


def test_inverse_series_coefficients() -> None:
    alpha = sp.symbols("alpha", positive=True)
    y_series = sp.expand(helmholtz_limit.inverse_series(3))
    assert y_series.coeff(alpha, 1) == 1
    assert y_series.coeff(alpha, 2) == sp.Rational(-1, 3)
    assert y_series.coeff(alpha, 3) == sp.Rational(4, 45)


def test_relative_error_series_coefficients() -> None:
    alpha = sp.symbols("alpha", positive=True)
    error = sp.expand(helmholtz_limit.relative_error_series(3))
    assert error.coeff(alpha, 1) == sp.Rational(-1, 6)
    assert error.coeff(alpha, 2) == sp.Rational(11, 360)


def test_certificate_residual_is_zero() -> None:
    certificate = helmholtz_limit.certificate()
    assert certificate["residual_is_zero"] is True
    assert certificate["residual"] == "0"
    assert certificate["leading_error_coefficient"] == "-1/6"
