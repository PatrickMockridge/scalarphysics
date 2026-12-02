from __future__ import annotations

from proofs import entropic_gravity


def test_certificate_is_clean() -> None:
    certificate = entropic_gravity.certificate()
    assert certificate["ok"] is True
    assert certificate["force_residual"] == "0"
    assert certificate["acceleration_residual"] == "0"


def test_entropic_force_equals_ma() -> None:
    assert entropic_gravity.entropic_force() == 0


def test_holographic_acceleration_equals_newton() -> None:
    assert entropic_gravity.holographic_acceleration() == 0
