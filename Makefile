.PHONY: sync test lint format style catalog claims claims-render gaps gaps-render proofs-render audit-math audit-site-links lean-setup lean-build lean-audit lean-verify qlf-init patents stargate sims figures lab-fixtures test-js checksums docs verify clean

LEAN_ENV ?= env -u LD_LIBRARY_PATH

TESLA_DIR ?= $(HOME)/Downloads/Tesla Patents

sync:
	uv sync

test:
	uv run pytest -q

lint:
	uv run ruff check .
	uv run ruff format --check .

format:
	uv run ruff format .

style:
	uv run python scripts/audit_style.py --check

catalog:
	uv run python scripts/validate_catalog.py

qlf-init:
	git submodule update --init --recursive

claims:
	uv run python scripts/validate_claims.py
	uv run python scripts/validate_claim_ledger.py --check
	uv run python scripts/validate_proof_registry.py --static

claims-render:
	uv run python scripts/render_claim_matrix.py --write

gaps:
	uv run python scripts/validate_universal_gap_map.py --check

gaps-render:
	uv run python scripts/render_gap_map.py --write

proofs-render:
	uv run python scripts/render_proof_tables.py --write

audit-math:
	uv run python scripts/audit_math.py --check

audit-site-links:
	uv run python scripts/audit_site_links.py --check

lean-setup:
	cd lean && $(LEAN_ENV) lake exe cache get

lean-build:
	cd lean && $(LEAN_ENV) lake build

lean-audit:
	cd lean && $(LEAN_ENV) lake env lean Audit.lean > audit-output.txt
	uv run python scripts/lean_audit.py --check --audit-output lean/audit-output.txt
	uv run python scripts/validate_proof_registry.py --check

lean-verify: lean-build lean-audit

patents:
	uv run python scripts/build_patent_index.py \
		--tesla-dir "$(TESLA_DIR)" \
		--out sources/catalog/tesla-patents.yml \
		--overrides sources/catalog/tesla-patents.overrides.yml \
		--markdown docs/tesla/patent-index.md

stargate:
	uv run python scripts/analyze_stargate_corpus.py --offline \
		--out sources/analysis/stargate_concordance.json

sims:
	for m in whittaker_dipole gauge_invariance te_tm_decomposition near_far_field tesla_resonator proca_dispersion earth_ionosphere helmholtz_limit helmholtz_scalar helmholtz_response detection_snr kozyrev_causal convergence_summary sector_convergence stargate_evidence thread_integration holofractal_identities scalar_sector coupled_modes horizon_thermodynamics waterspout electrogravitic_utube; do \
		uv run python -m "sims.$$m" --quick || exit 1; \
	done

lab-fixtures:
	uv run python scripts/export_lab_fixtures.py

test-js:
	@if command -v node >/dev/null 2>&1; then \
		node --test tests/js/*.test.mjs; \
	else \
		echo "node not found; skipping JS tests"; \
	fi

figures:
	for m in whittaker_dipole gauge_invariance te_tm_decomposition near_far_field tesla_resonator proca_dispersion earth_ionosphere helmholtz_limit helmholtz_scalar helmholtz_response detection_snr kozyrev_causal convergence_summary sector_convergence stargate_evidence thread_integration holofractal_identities scalar_sector coupled_modes horizon_thermodynamics waterspout electrogravitic_utube; do \
		SCALAR_FIGURE_THEME=light uv run python -m "sims.$$m" --quick || exit 1; \
		cp "artifacts/$$m/$$m.png" docs/figures/; \
		SCALAR_FIGURE_THEME=dark uv run python -m "sims.$$m" --quick || exit 1; \
		cp "artifacts/$$m/$$m-dark.png" docs/figures/; \
	done

checksums:
	uv run python scripts/verify_checksums.py --strict --allow-missing

docs:
	uv run mkdocs build --strict

verify:
	uv run python scripts/validate_catalog.py
	uv run python scripts/validate_claims.py
	uv run python scripts/qlf_adapter.py
	uv run python scripts/validate_claim_ledger.py --check
	uv run python scripts/validate_proof_registry.py --static
	uv run python scripts/validate_exploration_registry.py --check
	uv run python scripts/validate_universal_gap_map.py --check
	uv run python scripts/render_claim_matrix.py --check
	uv run python scripts/render_proof_tables.py --check
	uv run pytest -q
	$(MAKE) test-js
	uv run python scripts/check_links.py --paths README.md CONTRIBUTING.md NOTICE.md docs editorial sources/analysis sources/manifests sources/excerpts
	uv run python scripts/verify_checksums.py --strict --allow-missing
	uv run mkdocs build --strict
	$(MAKE) audit-site-links
	$(MAKE) audit-math
	$(MAKE) style
	git ls-files | grep -Ei '\.(pdf|epub|zip|gz|jp2|sqlite)$$' || echo "no large binaries tracked"

clean:
	rm -rf data/cache data/raw artifacts
