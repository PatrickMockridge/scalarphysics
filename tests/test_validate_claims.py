from __future__ import annotations

from pathlib import Path

import validate_claims


def test_claim_dossiers_and_sources_validate() -> None:
    errors = validate_claims.validate(
        Path("docs/claims/taxonomy.md"),
        Path("sources/catalog"),
    )
    assert errors == []


def test_parse_claims_finds_all_dossiers() -> None:
    claims = validate_claims.parse_claims(Path("docs/claims/taxonomy.md"))
    assert "stargate-scalar-thought" in claims
    assert "zero-point-extraction" in claims
    assert "kozyrev-causal-mechanics" in claims
    assert len(claims) == 10
