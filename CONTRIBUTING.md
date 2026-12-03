# Contributing

This repository separates reader-facing physics from contributor process. The
pages under `docs/` are published; the rules for editing them live here and in
`editorial/`, outside the MkDocs `docs_dir`.

## Before editing

- Read [the editorial stance](editorial/editorial-stance.md).
- Follow [the style guide](editorial/style-guide.md) and
  [the math formatting rules](editorial/math-formatting.md); the audits reject
  curly quotes, `$$`, math in headings, and unescaped table pipes.
- Run [the review checklist](editorial/review-checklist.md) before changing a
  claim, source note, simulation, or proof entry.

## Evidence and status

Claim records are canonical in `claims/`. Do not change a claim's empirical
status, tier, or ID to fit a new narrative. The frozen baseline is
`claims/status-baseline.yml`; the typed ledgers are under `claims/ledger/`.

A reader-facing explanation of tiers, statuses, and upgrade conditions is in
[How claims are judged](docs/claims/how-we-grade.md).

## Verification

```bash
uv run ruff check .
uv run ruff format --check .
uv run python scripts/audit_style.py --check
uv run pytest -q
uv run python scripts/validate_claims.py
uv run python scripts/validate_claim_ledger.py --check
uv run python scripts/validate_universal_gap_map.py --check
uv run python scripts/render_claim_matrix.py --check
uv run python scripts/render_proof_tables.py --check
uv run mkdocs build --strict
uv run python scripts/audit_math.py --check
uv run python scripts/audit_site_links.py --check
node --test tests/js/*.test.mjs
```

After editing `claims/universal-gap-map.yml`, run `make gaps-render` to
regenerate the internal gap page, then `make gaps` to check it.

`make verify` runs the Python/MkDocs gate; `make lean-verify` builds and audits
the host Lean package.
