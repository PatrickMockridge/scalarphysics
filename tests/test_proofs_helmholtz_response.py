from __future__ import annotations

import sympy as sp

from proofs import helmholtz_response


def test_certificate_is_clean() -> None:
    certificate = helmholtz_response.certificate()
    assert certificate["ok"] is True


def test_cavity_response_residuals() -> None:
    response = helmholtz_response.cavity_response()
    assert response["massless_residual"] == "0"
    assert response["massive_residual"] == "0"
    assert response["massless_limit_residual"] == "0"
    assert response["lumped_frequency_squared"] == (
        "c**2*(L*V*mu**2 + S)/(L*V)"
    )


def test_massive_shift_massless_limit() -> None:
    shift = helmholtz_response.massive_shift()
    alpha, beta = sp.symbols("alpha beta", positive=True)
    correction = sp.sympify(
        shift["relative_correction"],
        locals={"alpha": alpha, "beta": beta},
    )
    assert sp.simplify(correction.subs(beta, 0) + alpha / 6) == 0
    assert shift["massless_limit_residual"] == "0"


def test_passive_reflection_bound() -> None:
    passive = helmholtz_response.passive_reflection_bound()
    assert passive["ok"] is True
    assert passive["residual"] == "0"
    assert "Re(Z) >= 0" in passive["bound"]


def test_passive_efficiency_values() -> None:
    efficiency = helmholtz_response.passive_efficiency_bound()
    assert efficiency["ok"] is True
    assert efficiency["factorization_residual"] == "0"
    assert efficiency["values"]["1"] == "1"
    assert efficiency["values"]["2"] == "16/25"


def test_kms_ratio() -> None:
    kms = helmholtz_response.kms_spectrum()
    assert kms["ok"] is True
    assert kms["detailed_balance_ratio"] == "exp(beta*omega)"
    assert kms["ratio_residual"] == "0"
    assert kms["kms_residual"] == "0"


def test_pole_classification() -> None:
    poles = helmholtz_response.classification_poles()
    assert poles["ok"] is True
    assert len(poles["classification"]) == 5
    objects = [row["object"] for row in poles["classification"]]
    assert "Proca longitudinal mode" in objects
    assert "independent light scalar" in objects


def test_scope_is_explicit() -> None:
    scope = helmholtz_response.certificate()["scope"]
    assert "model theorem" in scope
    assert "not a general energy no-go" in scope
    assert "model identification" in scope
