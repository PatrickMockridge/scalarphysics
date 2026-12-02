"""Symbolic certificates for the standard-electromagnetism proof layer."""

from __future__ import annotations

import sympy as sp


def gauge_residuals() -> dict[str, object]:
    """Check the plane-wave gauge shift symbolically."""
    omega, phi, lam = sp.symbols("omega phi lam", real=True)
    A = sp.symbols("A0:3", real=True)
    k = sp.symbols("k0:3", real=True)

    def electric(a: tuple[sp.Expr, ...], scalar: sp.Expr) -> list[sp.Expr]:
        return [omega * a[i] - k[i] * scalar for i in range(3)]

    def magnetic(a: tuple[sp.Expr, ...]) -> list[sp.Expr]:
        return [
            k[1] * a[2] - k[2] * a[1],
            k[2] * a[0] - k[0] * a[2],
            k[0] * a[1] - k[1] * a[0],
        ]

    shifted = tuple(A[i] + lam * k[i] for i in range(3))
    e_before = electric(A, phi)
    e_after = electric(shifted, phi + lam * omega)
    b_before = magnetic(A)
    b_after = magnetic(shifted)
    residuals = [
        sp.simplify(e_after[i] - e_before[i]) for i in range(3)
    ] + [sp.simplify(b_after[i] - b_before[i]) for i in range(3)]
    return {
        "residuals": [str(item) for item in residuals],
        "ok": all(item == 0 for item in residuals),
    }


def whittaker_basis() -> dict[str, object]:
    """Check the TE/TM mode basis is transverse and orthogonal."""
    k = sp.symbols("k0:3", real=True)
    omega = sp.symbols("omega", real=True)

    def dot(a: tuple[sp.Expr, ...], b: tuple[sp.Expr, ...]) -> sp.Expr:
        return sum(a[i] * b[i] for i in range(3))

    e_f = (-k[2] * k[0], -k[2] * k[1], dot(k, k) - k[2] ** 2)
    e_g = (-omega * k[1], omega * k[0], sp.Integer(0))
    residuals = [
        sp.simplify(dot(k, e_f)),
        sp.simplify(dot(k, e_g)),
        sp.simplify(dot(e_f, e_g)),
    ]
    return {
        "residuals": [str(item) for item in residuals],
        "ok": all(item == 0 for item in residuals),
    }


def longitudinal_gauge() -> dict[str, object]:
    """Check that the longitudinal part of A is a pure gauge shift."""
    omega, phi = sp.symbols("omega phi", real=True)
    A = sp.symbols("A0:3", real=True)
    k = sp.symbols("k0:3", real=True)

    def dot(a: tuple[sp.Expr, ...], b: tuple[sp.Expr, ...]) -> sp.Expr:
        return sum(a[i] * b[i] for i in range(3))

    def cross(a: tuple[sp.Expr, ...], b: tuple[sp.Expr, ...]) -> list[sp.Expr]:
        return [
            a[1] * b[2] - a[2] * b[1],
            a[2] * b[0] - a[0] * b[2],
            a[0] * b[1] - a[1] * b[0],
        ]

    coefficient = dot(k, A) / dot(k, k)
    transverse = tuple(A[i] - coefficient * k[i] for i in range(3))
    e_before = [omega * A[i] - k[i] * phi for i in range(3)]
    e_after = [
        omega * transverse[i] - k[i] * (phi - coefficient * omega)
        for i in range(3)
    ]
    b_before = cross(k, A)
    b_after = cross(k, transverse)
    residuals = [
        sp.simplify(dot(k, transverse)),
        *[sp.simplify(e_after[i] - e_before[i]) for i in range(3)],
        *[sp.simplify(b_after[i] - b_before[i]) for i in range(3)],
    ]
    return {
        "residuals": [str(item) for item in residuals],
        "ok": all(item == 0 for item in residuals),
    }


def proca_contraction() -> dict[str, object]:
    """Check k·[(k²-m²)A - k(k·A)] = -m²(k·A) in Minkowski signature."""
    m2 = sp.symbols("m2", real=True)
    k = sp.symbols("k0:4", real=True)
    A = sp.symbols("A0:4", real=True)
    eta = [1, -1, -1, -1]

    def dot(u: tuple[sp.Expr, ...], v: tuple[sp.Expr, ...]) -> sp.Expr:
        return sum(eta[i] * u[i] * v[i] for i in range(4))

    k2 = dot(k, k)
    kA = dot(k, A)
    equation = [(k2 - m2) * A[mu] - k[mu] * kA for mu in range(4)]
    residual = sp.simplify(dot(k, equation) + m2 * kA)
    return {"residual": str(residual), "ok": residual == 0}


if __name__ == "__main__":
    import json

    print(
        json.dumps(
            {
                "gauge": gauge_residuals(),
                "longitudinal_gauge": longitudinal_gauge(),
                "whittaker": whittaker_basis(),
                "proca": proca_contraction(),
            },
            indent=2,
        )
    )
