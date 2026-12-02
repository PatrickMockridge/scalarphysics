"""Symbolic certificate for the Helmholtz lumped limit.

Model: a cavity of volume V and sound speed c, connected to the outside by a
one-dimensional neck of length L and area S. The neck is a duct with an open
outer end; the cavity is a lumped compliance C = V/(rho c^2). With x = k L and
alpha = S L / V, the exact first-mode condition is

    x tan x = alpha.

The lumped (Helmholtz) condition is x^2 = alpha, i.e.
omega0 = c sqrt(S/(L V)). This module proves the leading correction:

    x / sqrt(alpha) = 1 - alpha/6 + O(alpha^2),

so the relative frequency error is O((kL)^2). The certificate is symbolic; it
does not model end corrections, radiation, or losses. The condition is
field-agnostic; the scalar realization is in proofs/scalar_helmholtz.py.
"""

from __future__ import annotations

import sympy as sp


def neck_series(order: int = 4) -> sp.Expr:
    """Series of x tan(x) in y = x^2 through y^order."""
    x, y = sp.symbols("x y", positive=True)
    tan_series = sp.series(sp.tan(x), x, 0, 2 * order + 1).removeO()
    expr = sp.expand(x * tan_series).subs(x**2, y)
    return sp.Poly(expr, y).as_expr()


def inverse_series(order: int = 3) -> sp.Expr:
    """Small-root series y(alpha) for x tan(x) = alpha, y = x^2.

    The inversion is done order by order. This avoids the branch-selection
    failure of a direct solve of the truncated polynomial.
    """
    alpha = sp.symbols("alpha", positive=True)
    y = sp.symbols("y", positive=True)
    lhs = neck_series(order)
    coeffs = sp.symbols(f"a2:{order + 1}")
    y_series = alpha + sum(
        coeff * alpha ** (index + 2) for index, coeff in enumerate(coeffs)
    )
    residual = sp.expand(lhs.subs(y, y_series) - alpha)
    solution: dict[sp.Symbol, sp.Expr] = {}
    for power, coeff in zip(range(2, order + 1), coeffs, strict=False):
        equation = sp.expand(residual).coeff(alpha, power)
        equation = equation.subs(solution)
        roots = sp.solve(sp.Eq(equation, 0), coeff)
        if not roots:
            raise ValueError(f"no solution at order alpha^{power}")
        solution[coeff] = sp.simplify(roots[0])
    return sp.simplify(y_series.subs(solution))


def relative_error_series(order: int = 3) -> sp.Expr:
    """Series of x/sqrt(alpha) - 1 in alpha."""
    alpha = sp.symbols("alpha", positive=True)
    y_series = inverse_series(order)
    return sp.series(
        sp.sqrt(y_series) / sp.sqrt(alpha) - 1, alpha, 0, order + 1
    ).removeO()


def certificate() -> dict[str, object]:
    """Return the exact condition, the inverse series, and the error series."""
    alpha = sp.symbols("alpha", positive=True)
    y = sp.symbols("y", positive=True)
    y_series = inverse_series(3)
    error = relative_error_series(3)
    lhs = neck_series(3)
    residual = sp.series(lhs.subs(y, y_series) - alpha, alpha, 0, 4).removeO()
    residual = sp.simplify(residual)
    return {
        "condition": "x*tan(x) = alpha, x = k*L, alpha = S*L/V",
        "neck_series": sp.sstr(lhs),
        "series_y": sp.sstr(y_series),
        "relative_error": sp.sstr(error),
        "leading_error_coefficient": sp.sstr(
            sp.expand(error).coeff(alpha)
        ),
        "residual": sp.sstr(residual),
        "residual_is_zero": residual == 0,
        "scope": (
            "One-dimensional duct-cavity boundary-value problem with a Neumann "
            "cavity and a Dirichlet aperture; no end correction, radiation, or "
            "viscothermal losses. The condition is field-agnostic; the acoustic "
            "pressure is one realization."
        ),
    }


def main() -> int:
    import json

    print(json.dumps(certificate(), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
