"""Symbolic certificate for the ADM clock-field identities.

For a metric in ADM form

    ds^2 = -N^2 dt^2 + h_ij (dx^i + N^i dt)(dx^j + N^j dt),

the lapse N is the proper-time rate per unit coordinate time for a normal
observer. For a scalar Phi with a timelike gradient, define

    n_mu = -d_mu Phi / sqrt(-(d Phi)^2).

Then g^{mu nu} n_mu n_nu = -1. In unitary gauge Phi = t, g^{00} = -1/N^2, so

    N = 1 / sqrt(-g^{mu nu} d_mu Phi d_nu Phi).

The expression is the norm of the four-gradient, not the spatial gradient; in
unitary gauge the spatial gradient of Phi vanishes.

This module checks the identities symbolically for a general diagonal metric,
Schwarzschild, and flat FLRW. It is a local algebraic certificate; it does not
derive the Einstein equations or assert that a physical clock field exists.
"""

from __future__ import annotations

import sympy as sp


def unit_normal_norm(ginv: sp.Matrix, dphi: sp.Matrix) -> sp.Expr:
    """g^{mu nu} n_mu n_nu for n = -dphi/sqrt(-(dphi)^2)."""
    norm2 = sp.simplify((dphi.T * ginv * dphi)[0])
    if sp.simplify(-norm2) == 0:
        raise ValueError("gradient is null; no unit timelike normal")
    return sp.simplify(norm2 / (-norm2))


def lapse_from_gradient(ginv: sp.Matrix, dphi: sp.Matrix) -> sp.Expr:
    """N = 1/sqrt(-g^{mu nu} d_mu phi d_nu phi)."""
    norm2 = sp.simplify((dphi.T * ginv * dphi)[0])
    return sp.simplify(1 / sp.sqrt(-norm2))


def proper_time_residual(g00: sp.Expr, lapse: sp.Expr) -> sp.Expr:
    """Residual of g_00 + N^2 for a normal observer at fixed spatial point."""
    return sp.simplify(g00 + lapse**2)


def general_diagonal() -> dict[str, object]:
    """General diagonal ADM metric with g_00 = -N^2."""
    N, h1, h2, h3 = sp.symbols("N h1 h2 h3", positive=True)
    g = sp.diag(-(N**2), h1, h2, h3)
    ginv = g.inv()
    dphi = sp.Matrix([1, 0, 0, 0])
    norm = unit_normal_norm(ginv, dphi)
    lapse = lapse_from_gradient(ginv, dphi)
    return {
        "metric": "diag(-N^2, h1, h2, h3), Phi = t",
        "unit_normal_norm": sp.sstr(norm),
        "lapse": sp.sstr(lapse),
        "unit_normal_residual": sp.sstr(sp.simplify(norm + 1)),
        "lapse_residual": sp.sstr(sp.simplify(lapse - N)),
        "proper_time_residual": sp.sstr(proper_time_residual(-(N**2), lapse)),
    }


def schwarzschild() -> dict[str, object]:
    t, r, theta, f = sp.symbols("t r theta f", positive=True)
    g = sp.diag(-f, 1 / f, r**2, r**2 * sp.sin(theta) ** 2)
    ginv = g.inv()
    dphi = sp.Matrix([1, 0, 0, 0])
    norm = unit_normal_norm(ginv, dphi)
    lapse = lapse_from_gradient(ginv, dphi)
    expected = sp.sqrt(f)
    return {
        "metric": "Schwarzschild exterior, f = 1 - 2M/r > 0, Phi = t",
        "f_definition": "1 - 2*M/r",
        "unit_normal_norm": sp.sstr(norm),
        "lapse": sp.sstr(lapse),
        "expected_lapse": sp.sstr(expected),
        "unit_normal_residual": sp.sstr(sp.simplify(norm + 1)),
        "lapse_residual": sp.sstr(sp.simplify(lapse - expected)),
        "proper_time_residual": sp.sstr(proper_time_residual(-f, lapse)),
    }


def flrw() -> dict[str, object]:
    t, a = sp.symbols("t a", positive=True)
    g = sp.diag(-1, a**2, a**2, a**2)
    ginv = g.inv()
    dphi = sp.Matrix([1, 0, 0, 0])
    norm = unit_normal_norm(ginv, dphi)
    lapse = lapse_from_gradient(ginv, dphi)
    return {
        "metric": "flat FLRW, Phi = t",
        "unit_normal_norm": sp.sstr(norm),
        "lapse": sp.sstr(lapse),
        "unit_normal_residual": sp.sstr(sp.simplify(norm + 1)),
        "lapse_residual": sp.sstr(sp.simplify(lapse - 1)),
        "proper_time_residual": sp.sstr(proper_time_residual(-1, lapse)),
    }


def certificate() -> dict[str, object]:
    cases = [general_diagonal(), schwarzschild(), flrw()]
    residuals = []
    for case in cases:
        for key in ("unit_normal_residual", "lapse_residual", "proper_time_residual"):
            residuals.append(case[key])
    return {
        "identity": (
            "n_mu = -d_mu Phi / sqrt(-g^{mu nu} d_mu Phi d_nu Phi); "
            "N = 1/sqrt(-g^{mu nu} d_mu Phi d_nu Phi)"
        ),
        "cases": cases,
        "residuals": residuals,
        "ok": all(value == "0" for value in residuals),
        "scope": (
            "Local algebraic identities for a metric with a timelike scalar "
            "gradient; no Einstein equations, no physical clock-field claim."
        ),
    }


def main() -> int:
    import json

    print(json.dumps(certificate(), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
