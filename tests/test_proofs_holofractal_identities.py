from __future__ import annotations

import math

import pytest
import sympy as sp

from proofs import holofractal_identities


def test_certificate_is_clean() -> None:
    certificate = holofractal_identities.certificate()
    assert certificate["ok"] is True
    assert all(value == "0" for value in certificate["residuals"].values())


def test_psu_ratio() -> None:
    counts = holofractal_identities.psu_counts()
    ell, r = sp.symbols("l r", positive=True)
    assert sp.simplify(counts["R_over_eta"] - r / (2 * ell)) == 0
    assert counts["residual"] == 0


def test_proton_relation_residuals() -> None:
    residuals = holofractal_identities.proton_relation_residuals()
    assert residuals["mass"] == 0
    assert residuals["phi"] == 0
    assert residuals["coupling"] == 0


def test_critical_density_residuals() -> None:
    residuals = holofractal_identities.critical_density_residuals()
    assert residuals["density"] == 0
    assert residuals["mass"] == 0


def test_entropy_and_time_residuals() -> None:
    assert holofractal_identities.entropy_ratio_residual() == 0
    assert holofractal_identities.characteristic_time_residual() == 0
    assert holofractal_identities.dilation_series() == 0


def test_numerical_proton_ratio() -> None:
    rows = holofractal_identities.numbers()["proton_rows"]
    by_name = {row["radius_name"]: row for row in rows}
    assert by_name["muonic_2010"]["radius_over_lambdabar"] == pytest.approx(
        4.0029, abs=1e-3
    )
    assert by_name["codata_2018"]["radius_over_lambdabar"] == pytest.approx(
        4.0008, abs=1e-3
    )
    assert by_name["codata_2014"]["radius_over_lambdabar"] == pytest.approx(
        4.161, abs=1e-3
    )


def test_numerical_cosmology_and_entropy() -> None:
    numbers = holofractal_identities.numbers()
    cosmology = numbers["cosmology"]
    assert cosmology["rho_l_over_rho_crit"] == pytest.approx(1.15e123, rel=0.01)
    assert cosmology["mass_rel_residual"] == pytest.approx(0.0, abs=1e-5)
    entropy = numbers["entropy_proton"]
    assert entropy["eta_over_entropy"] == pytest.approx(16 / math.pi, rel=1e-12)
    assert numbers["time"]["t_p_s"] == pytest.approx(1.763e-23, rel=1e-3)
