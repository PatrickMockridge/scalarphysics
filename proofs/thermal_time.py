"""Finite-dimensional certificate for the thermal-time / modular-flow identity.

For a Gibbs state rho = exp(-beta H)/Z on a two-level system, the modular flow

    sigma_t(A) = rho^(i t) A rho^(-i t)

equals Hamiltonian evolution in the rescaled parameter tau = beta t (with
hbar = 1; tau = beta hbar t with hbar restored), up to the sign convention for
the Hamiltonian flow. The certificate checks the matrix identity and the KMS
condition

    omega(A sigma_(i beta)(B)) = omega(B A),

where omega(X) = Tr(rho X).

The result is an identity for Gibbs states. It is the precise finite-
dimensional form of the thermal-time hypothesis; it does not derive physical
time or assert that the hypothesis is true for an arbitrary state.
"""

from __future__ import annotations

import sympy as sp


def gibbs_state(H: sp.Matrix, beta: sp.Symbol) -> sp.Matrix:
    """Diagonal Gibbs state for a diagonal two-level Hamiltonian."""
    weights = [sp.exp(-beta * H[i, i]) for i in range(H.rows)]
    partition = sp.simplify(sum(weights))
    return sp.diag(*[sp.simplify(weight / partition) for weight in weights])


def modular_flow(A: sp.Matrix, H: sp.Matrix, beta: sp.Symbol, t: sp.Symbol) -> sp.Matrix:
    """rho^(it) A rho^(-it) for the diagonal Gibbs state of H."""
    return sp.Matrix(
        A.rows,
        A.cols,
        lambda i, j: A[i, j] * sp.exp(-sp.I * beta * t * (H[i, i] - H[j, j])),
    )


def hamiltonian_flow(A: sp.Matrix, H: sp.Matrix, beta: sp.Symbol, t: sp.Symbol) -> sp.Matrix:
    """exp(-i beta t H) A exp(i beta t H) for diagonal H."""
    forward = sp.diag(
        *[sp.exp(-sp.I * beta * t * H[i, i]) for i in range(H.rows)]
    )
    backward = sp.diag(
        *[sp.exp(sp.I * beta * t * H[i, i]) for i in range(H.rows)]
    )
    return sp.simplify(forward * A * backward)


def kms_residual(
    A: sp.Matrix,
    B: sp.Matrix,
    H: sp.Matrix,
    beta: sp.Symbol,
) -> sp.Expr:
    """Return omega(A sigma_(i beta)(B)) - omega(B A)."""
    sigma = sp.Matrix(
        B.rows,
        B.cols,
        lambda i, j: B[i, j] * sp.exp(-beta * (H[i, i] - H[j, j])),
    )
    state = gibbs_state(H, beta)
    lhs = sp.trace(state * A * sigma)
    rhs = sp.trace(state * B * A)
    return sp.simplify(lhs - rhs)


def certificate() -> dict[str, object]:
    """Return the modular-flow and KMS residuals for a generic 2x2 system."""
    E0, E1, beta, t, a, b, c, d, e, f, g, h = sp.symbols(
        "E0 E1 beta t a b c d e f g h", positive=True
    )
    H = sp.diag(E0, E1)
    A = sp.Matrix([[a, b], [c, d]])
    B = sp.Matrix([[e, f], [g, h]])
    flow_residual = sp.simplify(
        modular_flow(A, H, beta, t) - hamiltonian_flow(A, H, beta, t)
    )
    kms = kms_residual(A, B, H, beta)
    return {
        "state": "rho = exp(-beta H)/Z on a two-level system",
        "modular_flow": "sigma_t(A) = rho^(i t) A rho^(-i t)",
        "hamiltonian_flow": "exp(-i beta t H) A exp(i beta t H)",
        "rescaling": "tau = beta t with hbar = 1; tau = beta hbar t restored",
        "flow_residual": sp.sstr(flow_residual),
        "kms_residual": sp.sstr(kms),
        "ok": flow_residual == sp.zeros(2, 2) and kms == 0,
        "assumptions": [
            "Finite-dimensional two-level system.",
            "Gibbs state with a diagonal Hamiltonian.",
            "The modular flow rho^(i t) A rho^(-i t).",
        ],
        "scope": (
            "Identity for Gibbs states. It is the finite-dimensional form of "
            "the thermal-time hypothesis; it does not derive physical time and "
            "does not assert the hypothesis for an arbitrary state."
        ),
    }


def main() -> int:
    import json

    print(json.dumps(certificate(), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
