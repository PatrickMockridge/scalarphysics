.PHONY: sync test lint catalog patents stargate sims figures verify clean

TESLA_DIR ?= $(HOME)/Downloads/Tesla Patents

sync:
	uv sync

test:
	uv run pytest -q

lint:
	uv run ruff check .

catalog:
	uv run python scripts/validate_catalog.py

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
	for m in whittaker_dipole near_far_field tesla_resonator proca_dispersion earth_ionosphere detection_snr; do \
		uv run python -m "sims.$$m" --quick || exit 1; \
	done

verify:
	uv run python scripts/validate_catalog.py
	uv run pytest -q
	uv run python scripts/check_links.py --paths README.md docs
	git ls-files | grep -Ei '\.(pdf|epub|zip|gz|jp2|sqlite)$$' || echo "no large binaries tracked"

clean:
	rm -rf data/cache data/raw artifacts
