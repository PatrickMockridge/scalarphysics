from __future__ import annotations

import numpy as np

from sims.earth_ionosphere import OBSERVED_HZ, schumann_frequencies


def test_ideal_first_mode() -> None:
    frequencies = schumann_frequencies(5)
    assert np.isclose(frequencies[0], 10.591, atol=0.01)


def test_observed_values_are_documented() -> None:
    assert len(OBSERVED_HZ) == 5
    assert OBSERVED_HZ[0] == 7.83


def test_ideal_model_overestimates_observed_fundamental() -> None:
    assert schumann_frequencies(1)[0] > OBSERVED_HZ[0]
