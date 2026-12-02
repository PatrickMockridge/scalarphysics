from __future__ import annotations

import lean_audit
import pytest


def test_host_sources_have_no_placeholders() -> None:
    assert lean_audit.scan_sources() == []


def test_audit_log_is_exact() -> None:
    log = lean_audit.LEAN_DIR / "audit-output.txt"
    if not log.is_file():
        pytest.skip("Lean audit log not built in this job")
    assert lean_audit.check(log) == []


def test_parser_handles_both_lean_phrasings() -> None:
    text = (
        "'A.b' depends on axioms: [propext, Classical.choice]\n"
        "'A.c' does not depend on any axioms\n"
    )
    assert lean_audit.parse_log(text) == {
        "A.b": ["Classical.choice", "propext"],
        "A.c": [],
    }


def test_missing_report_is_rejected(tmp_path) -> None:
    log = tmp_path / "audit.log"
    log.write_text("", encoding="utf-8")
    errors = lean_audit.check(log)
    assert any("missing audit reports" in error for error in errors)
