from __future__ import annotations

from proofs import em_symbolic


def test_gauge_shift_is_exact() -> None:
    result = em_symbolic.gauge_residuals()
    assert result["ok"] is True
    assert result["residuals"] == ["0"] * 6


def test_longitudinal_part_is_pure_gauge() -> None:
    result = em_symbolic.longitudinal_gauge()
    assert result["ok"] is True
    assert result["residuals"] == ["0"] * 7


def test_whittaker_basis_is_transverse_and_orthogonal() -> None:
    result = em_symbolic.whittaker_basis()
    assert result["ok"] is True
    assert result["residuals"] == ["0", "0", "0"]


def test_proca_contraction_identity() -> None:
    result = em_symbolic.proca_contraction()
    assert result["ok"] is True
    assert result["residual"] == "0"
