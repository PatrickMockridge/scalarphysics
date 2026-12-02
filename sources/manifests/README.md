# Fetch manifests

Dry-run manifests are small JSON records of what a fetch *would* do. They are
committed to make the source plan auditable without downloading the files.

Regenerate them with:

```bash
uv run python scripts/fetch_sources.py --profile text \
  --ids ia-stargate-scalar-waves --dry-run \
  --manifest sources/manifests/stargate-text-dryrun.json

uv run python scripts/fetch_sources.py --profile primary \
  --ids ia-stargate-scalar-waves --dry-run \
  --manifest sources/manifests/stargate-primary-dryrun.json

uv run python scripts/fetch_sources.py --profile page-text \
  --ids ia-stargate-scalar-waves --dry-run \
  --manifest sources/manifests/stargate-pagetext-dryrun.json

uv run python scripts/fetch_sources.py --profile text \
  --collection tesla-patents --dry-run \
  --manifest sources/manifests/tesla-text-dryrun.json
```

Full download manifests, raw PDFs, and OCR text belong under `data/`, which is
gitignored.
