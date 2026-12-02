from __future__ import annotations

from pathlib import Path

import audit_site_links


def test_built_site_audit_is_clean_when_present() -> None:
    if not (Path(__file__).resolve().parents[1] / "site").is_dir():
        return
    assert audit_site_links.audit() == []
