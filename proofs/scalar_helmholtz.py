"""Symbolic certificate for the scalar realization of the Helmholtz resonance.

The acoustic duct-cavity model uses a one-dimensional neck of length L and
area S, an open outer end, and a lumped cavity of volume V. Its first
resonance is

    x tan(x) = alpha,    x = k L,    alpha = S L / V.

This module proves that the derivation is field-agnostic. It uses only the
wave equation, the open-end condition, the lumped cavity compliance
C = V/(rho c^2), and impedance matching. The acoustic pressure is one
realization; an independent scalar field with Neumann cavity walls and a
Dirichlet aperture is another. The electromagnetic scalar potential in a
conducting cavity has Dirichlet walls and is a different boundary-value
problem; it is not claimed here.

The massive scalar replacement is

    Box(phi) - mu^2 phi = 0,
    kappa^2 = omega^2/c^2 - mu^2,
    x = kappa L,
    x tan(x) = alpha,

with lumped frequency

    omega0^2 = c^2 mu^2 + c^2 S/(L V)

and relative frequency correction

    omega/omega0 - 1 = -(alpha/6) alpha/(mu^2 L^2 + alpha) + O(alpha^2).

The certificate is symbolic and does not assert that a physical scalar
sector exists.
"""

from __future__ import annotations

import sympy as sp

from proofs import sector_map


def massless_condition() -> sp.Expr:
    """Solve Z_neck + Z_cav = 0 for tan(kL) and return x tan(x) - alpha."""
    rho, c, S, L, V, omega, k, x = sp.symbols(
        "rho c S L V omega k x", positive=True
    )
    compliance = V / (rho * c**2)
    z_neck = sp.I * rho * c / S * sp.tan(k * L)
    z_cav = 1 / (sp.I * omega * compliance)
    solutions = sp.solve(sp.Eq(z_neck + z_cav, 0), sp.tan(k * L))
    if len(solutions) != 1:
        raise ValueError("the impedance equation is not linear in tan(kL)")
    tan_solution = sp.simplify(solutions[0].subs(omega, c * k))
    condition = sp.simplify(x * tan_solution.subs(k, x / L) - S * L / V)
    return condition


def massive_condition() -> sp.Expr:
    """Solve the massive impedance equation and return x tan(x) - alpha."""
    rho, c, S, L, V, omega, kappa, x, mu = sp.symbols(
        "rho c S L V omega kappa x mu", positive=True
    )
    z_neck = sp.I * rho * omega / (S * kappa) * sp.tan(kappa * L)
    z_cav = -sp.I * omega * c**2 * rho / (
        V * (omega**2 - mu**2 * c**2)
    )
    solutions = sp.solve(sp.Eq(z_neck + z_cav, 0), sp.tan(kappa * L))
    if len(solutions) != 1:
        raise ValueError("the massive impedance equation is not linear")
    tan_solution = sp.simplify(
        solutions[0].subs(omega**2 - mu**2 * c**2, c**2 * kappa**2)
    )
    condition = sp.simplify(
        x * tan_solution.subs(kappa, x / L) - S * L / V
    )
    return condition


def massive_lumped_frequency() -> sp.Expr:
    """Lumped massive-scalar frequency squared, c^2 mu^2 + c^2 S/(L V)."""
    c, S, L, V, mu = sp.symbols("c S L V mu", positive=True)
    return sp.simplify(c**2 * mu**2 + c**2 * S / (L * V))


def massive_relative_error() -> sp.Expr:
    """Leading relative frequency correction in alpha and beta = mu L."""
    alpha, beta = sp.symbols("alpha beta", positive=True)
    return sp.simplify(-(alpha / 6) * alpha / (beta**2 + alpha))


def massless_limit_of_massive() -> sp.Expr:
    """The massive condition at mu = 0 equals the massless condition."""
    rho, c, S, L, V, omega, k, mu = sp.symbols(
        "rho c S L V omega k mu", positive=True
    )
    massive_neck = sp.I * rho * omega / (S * k) * sp.tan(k * L)
    massive_cav = -sp.I * omega * c**2 * rho / (
        V * (omega**2 - mu**2 * c**2)
    )
    massless_neck = sp.I * rho * c / S * sp.tan(k * L)
    massless_cav = 1 / (sp.I * omega * (V / (rho * c**2)))
    return sp.simplify(
        (massive_neck + massive_cav - massless_neck - massless_cav)
        .subs(mu, 0)
        .subs(omega, c * k)
    )


def certificate() -> dict[str, object]:
    """Return the field-agnostic condition, the massive result, and the count."""
    massless_residual = massless_condition()
    massive_residual = massive_condition()
    massless_limit_residual = massless_limit_of_massive()
    counts = sector_map.mode_count(phi_coupled=True, chi_coupled=False)
    return {
        "condition": "x*tan(x) = alpha; x = k*L; alpha = S*L/V",
        "fields": (
            "Any linear field with a Neumann cavity, a Dirichlet aperture, "
            "and a lumped compliance C = V/(rho c^2). Acoustic pressure and "
            "an independent scalar field are realizations."
        ),
        "massless_residual": sp.sstr(massless_residual),
        "massive_condition": (
            "x*tan(x) = alpha; x = kappa*L; "
            "kappa^2 = omega^2/c^2 - mu^2"
        ),
        "massive_residual": sp.sstr(massive_residual),
        "massless_limit_residual": sp.sstr(massless_limit_residual),
        "lumped_frequency_squared": sp.sstr(massive_lumped_frequency()),
        "relative_correction": sp.sstr(massive_relative_error()),
        "mode_count": counts,
        "mode_note": (
            "The count is an algebraic block count. A cavity realizes "
            "I_phi = 1 only when modelled as supporting an independent scalar "
            "mode with Neumann walls and a Dirichlet aperture."
        ),
        "boundary_conditions": {
            "cavity_walls": "Neumann (rigid or reflecting)",
            "aperture": "Dirichlet (open end or pinned scalar)",
            "not_claimed": (
                "A conducting cavity with Dirichlet walls is a different "
                "problem and does not supply the lumped compliance."
            ),
        },
        "ok": (
            massless_residual == 0
            and massive_residual == 0
            and massless_limit_residual == 0
        ),
        "scope": (
            "One-dimensional duct-cavity boundary-value problem with a "
            "Neumann cavity and a Dirichlet aperture; no end correction, "
            "radiation, or viscothermal loss. The condition is "
            "field-agnostic; the acoustic pressure is one realization. No "
            "claim about a physical scalar sector."
        ),
    }


def main() -> int:
    import json

    print(json.dumps(certificate(), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
