from __future__ import annotations

import sympy as sp

from proofs import thermal_time


def test_certificate_is_clean() -> None:
    certificate = thermal_time.certificate()
    assert certificate["ok"] is True
    assert certificate["kms_residual"] == "0"


def test_flows_agree_on_a_concrete_case() -> None:
    E0, E1, beta, t = sp.symbols("E0 E1 beta t", positive=True)
    H = sp.diag(E0, E1)
    A = sp.Matrix([[0, 1], [1, 0]])
    modular = thermal_time.modular_flow(A, H, beta, t)
    hamiltonian = thermal_time.hamiltonian_flow(A, H, beta, t)
    assert sp.simplify(modular - hamiltonian) == sp.zeros(2, 2)


def test_kms_on_a_concrete_case() -> None:
    E0, E1, beta = sp.symbols("E0 E1 beta", positive=True)
    H = sp.diag(E0, E1)
    A = sp.Matrix([[1, 1], [0, 1]])
    B = sp.Matrix([[0, 1], [1, 0]])
    assert thermal_time.kms_residual(A, B, H, beta) == 0
