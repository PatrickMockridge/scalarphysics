from __future__ import annotations

import numpy as np

from sims.detection_snr import (
    false_alarm_threshold,
    matched_filter_snr,
    minimum_detectable_amplitude,
)


def test_snr_scales_as_sqrt_time() -> None:
    ratio = matched_filter_snr(1.0, 1.0, 2.0) / matched_filter_snr(1.0, 1.0, 1.0)
    assert np.isclose(ratio, np.sqrt(2))


def test_threshold_is_positive() -> None:
    assert false_alarm_threshold(1e-6) > 4


def test_minimum_amplitude_scales_as_inverse_sqrt_time() -> None:
    a = minimum_detectable_amplitude(1.0, 1.0, 5.0)
    b = minimum_detectable_amplitude(1.0, 100.0, 5.0)
    assert np.isclose(a / b, 10.0)


def test_snr_increases_with_amplitude() -> None:
    assert matched_filter_snr(2.0, 1.0, 1.0) > matched_filter_snr(1.0, 1.0, 1.0)
