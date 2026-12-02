from __future__ import annotations

import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from export_lab_fixtures import FIXTURE_PATH, build_fixtures  # noqa: E402


def _assert_close(left: object, right: object, path: str = "") -> None:
    if isinstance(left, dict) and isinstance(right, dict):
        assert left.keys() == right.keys(), f"{path}: key mismatch"
        for key in left:
            _assert_close(left[key], right[key], f"{path}.{key}" if path else key)
        return
    if isinstance(left, list) and isinstance(right, list):
        assert len(left) == len(right), f"{path}: length mismatch"
        for index, (left_item, right_item) in enumerate(zip(left, right, strict=True)):
            _assert_close(left_item, right_item, f"{path}[{index}]")
        return
    if isinstance(left, float) or isinstance(right, float):
        assert math.isclose(
            float(left),
            float(right),
            rel_tol=1e-9,
            abs_tol=1e-12,
        ), f"{path}: {left!r} != {right!r}"
        return
    assert left == right, f"{path}: {left!r} != {right!r}"


def test_fixture_is_fresh() -> None:
    committed = json.loads(FIXTURE_PATH.read_text(encoding="utf-8"))
    _assert_close(committed, build_fixtures())


def test_fixture_is_labeled_as_toy_model() -> None:
    data = json.loads(FIXTURE_PATH.read_text(encoding="utf-8"))
    assert data["schema_version"] == 1
    assert "Toy models, not measurements." in data["note"]
    assert data["gauge"]["max_abs_E_diff"] == 0.0
    assert data["gauge"]["max_abs_cB_diff"] == 0.0
