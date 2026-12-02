from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from validate_exploration_registry import validate  # noqa: E402


def test_exploration_registry_is_valid() -> None:
    assert validate() == []
