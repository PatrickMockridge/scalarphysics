from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from export_lab_fixtures import FIXTURE_PATH, build_fixtures  # noqa: E402


def test_fixture_is_fresh() -> None:
    assert json.loads(FIXTURE_PATH.read_text(encoding="utf-8")) == build_fixtures()


def test_fixture_is_labeled_as_toy_model() -> None:
    data = json.loads(FIXTURE_PATH.read_text(encoding="utf-8"))
    assert data["schema_version"] == 1
    assert "Toy models, not measurements." in data["note"]
    assert data["gauge"]["max_abs_E_diff"] == 0.0
    assert data["gauge"]["max_abs_cB_diff"] == 0.0
