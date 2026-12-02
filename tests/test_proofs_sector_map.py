from __future__ import annotations

import sympy as sp

from proofs import sector_map


def test_zero_coupling_determinant_is_the_block_product() -> None:
    qm, qphi, qchi = sp.symbols("qm qphi qchi", positive=True)
    assert sp.simplify(
        sector_map.zero_coupling_determinant() - qm**2 * qphi * qchi
    ) == 0


def test_record_map_has_no_new_mode_for_whittaker_tesla_or_stargate() -> None:
    records = {row["record"]: row for row in sector_map.record_map()}
    assert records["Whittaker"]["new_modes"] == 0
    assert records["Tesla"]["new_modes"] == 0
    assert records["Stargate"]["new_modes"] == 0
    assert records["Kozyrev"]["new_modes"] == 1


def test_mode_counts_are_conditional() -> None:
    assert sector_map.mode_count(phi_coupled=False, chi_coupled=False)["total"] == 2
    assert sector_map.mode_count(phi_coupled=False, chi_coupled=True)["total"] == 3
    assert sector_map.mode_count(phi_coupled=True, chi_coupled=True)["total"] == 4


def test_certificate_is_clean() -> None:
    certificate = sector_map.certificate()
    assert certificate["ok"] is True
    assert certificate["residuals"] == ["0"]
    assert certificate["new_modes_total"] == 1
