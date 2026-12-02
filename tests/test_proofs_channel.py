from __future__ import annotations

import pytest

from proofs import channel


def test_zero_coupling_is_chance() -> None:
    row = channel.binary_channel(0.0)
    assert row["mutual_information"] == 0.0
    assert row["accuracy"] == 0.5


def test_full_coupling_is_noiseless() -> None:
    row = channel.binary_channel(1.0)
    assert row["mutual_information"] == pytest.approx(1.0)
    assert row["accuracy"] == pytest.approx(1.0)


def test_information_is_bounded_and_monotone() -> None:
    values = [channel.binary_channel(g) for g in (0.0, 0.25, 0.5, 0.75, 1.0)]
    assert all(0.0 <= row["mutual_information"] <= 1.0 for row in values)
    assert all(
        values[index + 1]["mutual_information"]
        >= values[index]["mutual_information"]
        for index in range(len(values) - 1)
    )


def test_entropy_endpoints() -> None:
    assert channel.binary_entropy(0.0) == 0.0
    assert channel.binary_entropy(0.5) == 1.0
    assert channel.binary_entropy(1.0) == 0.0


def test_certificate_is_clean() -> None:
    certificate = channel.certificate()
    assert certificate["ok"] is True
    assert all(certificate["checks"].values())
