from __future__ import annotations

import sympy as sp

from proofs import coupled_modes


def test_certificate_is_clean() -> None:
    certificate = coupled_modes.certificate()
    assert certificate["ok"] is True


def test_factorization_is_exact() -> None:
    assert coupled_modes.factorization_residual() == 0
    kappa = sp.symbols("kappa", positive=True)
    eta = coupled_modes.transfer_efficiency(kappa)
    complement = (kappa**2 - 1) ** 2 / (1 + kappa**2) ** 2
    assert sp.simplify(1 - eta - complement) == 0


def test_maximum_is_one() -> None:
    maximum = coupled_modes.maximum()
    assert maximum["maximum"] == 1
    assert maximum["maximum_at"] == "kappa = 1"
    assert maximum["critical_values"]["1"] == "1"


def test_sample_values() -> None:
    values = coupled_modes.certificate()["values"]
    assert values["0"] == "0"
    assert values["1/2"] == "16/25"
    assert values["1"] == "1"
    assert values["2"] == "16/25"


def test_symmetry() -> None:
    certificate = coupled_modes.certificate()
    assert certificate["symmetry_residual"] == "0"
