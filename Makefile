.PHONY: sync test lint catalog claims claims-render audit-math qlf-init patents stargate sims figures lab-fixtures test-js checksums docs verify clean

TESLA_DIR ?= $(HOME)/Downloads/Tesla Patents

sync:
	uv sync

test:
	uv run pytest -q

lint:
	uv run ruff check .

catalog:
	uv run python scripts/validate_catalog.py

qlf-init:
	git submodule update --init --recursive

claims:
	uv run python scripts/validate_claims.py
	uv run python scripts/validate_claim_ledger.py --check

claims-render:
	uv run python scripts/render_claim_matrix.py --write

audit-math:
	uv run python scripts/audit_math.py --check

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
	for m in whittaker_dipole gauge_invariance te_tm_decomposition near_far_field tesla_resonator proca_dispersion earth_ionosphere detection_snr; do \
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
	$(MAKE) sims
	cp artifacts/whittaker_dipole/whittaker_dipole.png docs/figures/
	cp artifacts/gauge_invariance/gauge_invariance.png docs/figures/
	cp artifacts/te_tm_decomposition/te_tm_decomposition.png docs/figures/
	cp artifacts/near_far_field/near_far_field.png docs/figures/
	cp artifacts/tesla_resonator/tesla_resonator.png docs/figures/
	cp artifacts/proca_dispersion/proca_dispersion.png docs/figures/
	cp artifacts/earth_ionosphere/earth_ionosphere.png docs/figures/
	cp artifacts/detection_snr/detection_snr.png docs/figures/

checksums:
	uv run python scripts/verify_checksums.py --strict --allow-missing

docs:
	uv run mkdocs build --strict

verify:
	uv run python scripts/validate_catalog.py
	uv run python scripts/validate_claims.py
	uv run python scripts/qlf_adapter.py
	uv run python scripts/validate_claim_ledger.py --check
	uv run python scripts/render_claim_matrix.py --check
	uv run pytest -q
	$(MAKE) test-js
	uv run python scripts/check_links.py --paths README.md NOTICE.md docs sources/analysis sources/manifests
	uv run python scripts/verify_checksums.py --strict --allow-missing
	uv run mkdocs build --strict
	$(MAKE) audit-math
	git ls-files | grep -Ei '\.(pdf|epub|zip|gz|jp2|sqlite)$$' || echo "no large binaries tracked"

clean:
	rm -rf data/cache data/raw artifacts
