from __future__ import annotations

import sympy as sp

from proofs import scalar_helmholtz


def test_certificate_is_clean() -> None:
    certificate = scalar_helmholtz.certificate()
    assert certificate["ok"] is True
    assert certificate["massless_residual"] == "0"
    assert certificate["massive_residual"] == "0"
    assert certificate["massless_limit_residual"] == "0"


def test_mode_count_is_three() -> None:
    certificate = scalar_helmholtz.certificate()
    assert certificate["mode_count"]["total"] == 3
    assert certificate["mode_count"]["phi"] == 1
    assert certificate["mode_count"]["chi"] == 0


def test_massive_lumped_frequency() -> None:
    c, S, L, V, mu = sp.symbols("c S L V mu", positive=True)
    expected = c**2 * mu**2 + c**2 * S / (L * V)
    assert sp.simplify(
        scalar_helmholtz.massive_lumped_frequency() - expected
    ) == 0


def test_massless_correction_coefficient() -> None:
    alpha, beta = sp.symbols("alpha beta", positive=True)
    expression = scalar_helmholtz.massive_relative_error()
    at_zero = sp.simplify(expression.subs(beta, 0))
    assert sp.simplify(at_zero - (-alpha / 6)) == 0


def test_certificate_boundary_conditions_are_explicit() -> None:
    conditions = scalar_helmholtz.certificate()["boundary_conditions"]
    assert "Neumann" in conditions["cavity_walls"]
    assert "Dirichlet" in conditions["aperture"]
    assert "conducting" in conditions["not_claimed"]
