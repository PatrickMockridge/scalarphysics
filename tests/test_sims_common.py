from __future__ import annotations

import sims.common as common


def test_codata_vacuum_permeability() -> None:
    assert abs(common.MU0 - 1.25663706212e-6) < 1e-15


def test_physical_constants_are_positive() -> None:
    assert common.C > 0
    assert common.EPS0 > 0
    assert common.EV_J > 0
    assert common.HBAR_J_S > 0
    assert abs(common.MU0 * common.C * common.C * common.EPS0 - 1.0) < 1e-12
