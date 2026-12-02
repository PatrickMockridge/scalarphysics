from __future__ import annotations

from pathlib import Path

import verify_checksums as verifier
from _common import sha256_file


def test_verify_source_accepts_matching_hash(tmp_path: Path) -> None:
    path = tmp_path / "file.bin"
    path.write_bytes(b"scalar")
    digest = sha256_file(path)
    source = {
        "id": "test",
        "local_copies": [{"path": str(path), "sha256": digest}],
    }
    errors = verifier.verify_source(source, sample=None)
    assert errors == []


def test_verify_source_reports_mismatch(tmp_path: Path) -> None:
    path = tmp_path / "file.bin"
    path.write_bytes(b"scalar")
    source = {
        "id": "test",
        "local_copies": [{"path": str(path), "sha256": "0" * 64}],
    }
    errors = verifier.verify_source(source, sample=None)
    assert any("MISMATCH" in error.upper() for error in errors)
