from __future__ import annotations

import re
from pathlib import Path

TIMELINE = Path(__file__).resolve().parents[1] / "docs" / "study" / "timeline.md"


def test_timeline_rows_are_chronological() -> None:
    years = []
    for line in TIMELINE.read_text(encoding="utf-8").splitlines():
        if not line.startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip("|").split("|")]
        if not cells or not re.match(r"\d{4}", cells[0]):
            continue
        years.append(int(cells[0][:4]))
    assert years, "timeline has no dated rows"
    assert years == sorted(years), f"timeline is out of order at {years}"
