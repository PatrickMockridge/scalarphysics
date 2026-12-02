"""Symbolic certificate for the passive two-mode transfer bound.

For two passively coupled linear modes with normalized coupling kappa >= 0,
the transfer efficiency is

    eta(kappa) = 4 kappa^2 / (1 + kappa^2)^2.

The certificate proves the factorization

    1 - eta(kappa) = (kappa^2 - 1)^2 / (1 + kappa^2)^2,

so 0 <= eta <= 1, with maximum one at kappa = 1, and eta(kappa) = eta(1/kappa).
The Lean theorem `ScalarPhysics.Integration.TeslaTransfer.two_mode_efficiency_le_one`
is the formal anchor; this module is the Python companion.

The scope is a two-port passive linear model. It does not exclude a third
port, active gain, or a non-Maxwell field equation. Tesla's near-field,
ground-return, and cavity engineering are realizations of the two-mode model;
a scalar channel is a separate model identification requiring a third port or
gain.
"""

from __future__ import annotations

import sympy as sp


def transfer_efficiency(kappa: sp.Expr) -> sp.Expr:
    """Return eta(kappa) = 4 kappa^2/(1 + kappa^2)^2."""
    return sp.simplify(4 * kappa**2 / (1 + kappa**2) ** 2)


def factorization_residual() -> sp.Expr:
    """Return 1 - eta - (kappa^2-1)^2/(1+kappa^2)^2."""
    kappa = sp.symbols("kappa", positive=True)
    eta = transfer_efficiency(kappa)
    complement = (kappa**2 - 1) ** 2 / (1 + kappa**2) ** 2
    return sp.simplify(1 - eta - complement)


def maximum() -> dict[str, object]:
    """Return the derivative, critical points, and maximum on kappa >= 0."""
    kappa = sp.symbols("kappa", positive=True)
    eta = transfer_efficiency(kappa)
    derivative = sp.factor(sp.simplify(sp.diff(eta, kappa)))
    critical = [
        point
        for point in sp.solve(sp.Eq(derivative, 0), kappa)
        if point.is_real and point >= 0
    ]
    values = {sp.sstr(point): sp.sstr(transfer_efficiency(point)) for point in critical}
    return {
        "derivative": sp.sstr(derivative),
        "critical_points": [sp.sstr(point) for point in critical],
        "critical_values": values,
        "maximum": 1,
        "maximum_at": "kappa = 1",
    }


def certificate() -> dict[str, object]:
    """Return the efficiency, factorization, bound, and sample values."""
    kappa = sp.symbols("kappa", positive=True)
    eta = transfer_efficiency(kappa)
    complement = (kappa**2 - 1) ** 2 / (1 + kappa**2) ** 2
    factorization = factorization_residual()
    max_info = maximum()
    symmetry = sp.simplify(eta - eta.subs(kappa, 1 / kappa))
    samples = {
        "0": sp.sstr(transfer_efficiency(sp.Integer(0))),
        "1/2": sp.sstr(transfer_efficiency(sp.Rational(1, 2))),
        "1": sp.sstr(transfer_efficiency(sp.Integer(1))),
        "2": sp.sstr(transfer_efficiency(sp.Integer(2))),
    }
    return {
        "efficiency": sp.sstr(eta),
        "complement": sp.sstr(complement),
        "factorization_residual": sp.sstr(factorization),
        "bound": "0 <= eta(kappa) <= 1",
        "maximum": max_info,
        "symmetry_residual": sp.sstr(symmetry),
        "values": samples,
        "lean_anchor": (
            "ScalarPhysics.Integration.TeslaTransfer.two_mode_efficiency_le_one"
        ),
        "ok": (
            factorization == 0
            and symmetry == 0
            and max_info["maximum"] == 1
            and samples["0"] == "0"
            and samples["1"] == "1"
        ),
        "scope": (
            "Two-port passive linear model. It does not exclude a third port, "
            "active gain, or a non-Maxwell field equation; those are separate "
            "models. No measurement and no scalar-channel claim."
        ),
    }


def main() -> int:
    import json

    print(json.dumps(certificate(), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
