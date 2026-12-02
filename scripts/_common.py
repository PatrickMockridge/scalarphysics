"""Shared helpers for the source-pipeline scripts."""

from __future__ import annotations

import hashlib
import json
import re
from collections.abc import Iterator
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

import yaml

REPO_ROOT = Path(__file__).resolve().parents[1]
CATALOG_DIR = REPO_ROOT / "sources" / "catalog"
SCHEMA_PATH = REPO_ROOT / "sources" / "schema" / "source.schema.json"


def load_yaml(path: str | Path) -> Any:
    with Path(path).open("r", encoding="utf-8") as handle:
        return yaml.safe_load(handle)


def write_yaml(path: str | Path, data: Any) -> None:
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("w", encoding="utf-8") as handle:
        yaml.safe_dump(data, handle, sort_keys=False, allow_unicode=True, width=1000)


def load_catalogs(catalog_dir: str | Path = CATALOG_DIR) -> list[tuple[Path, dict[str, Any]]]:
    """Load catalog YAML files, skipping override files."""
    catalogs: list[tuple[Path, dict[str, Any]]] = []
    for path in sorted(Path(catalog_dir).glob("*.yml")):
        if path.name.endswith(".overrides.yml"):
            continue
        data = load_yaml(path)
        if not isinstance(data, dict) or "sources" not in data:
            continue
        catalogs.append((path, data))
    return catalogs


def iter_sources(
    catalog_dir: str | Path = CATALOG_DIR,
) -> Iterator[tuple[str, dict[str, Any], Path]]:
    for path, data in load_catalogs(catalog_dir):
        collection = data.get("collection", path.stem)
        for source in data.get("sources", []):
            yield collection, source, path


def sha256_file(path: str | Path) -> str:
    digest = hashlib.sha256()
    with Path(path).open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def md5_file(path: str | Path) -> str:
    digest = hashlib.md5()  # noqa: S324 - Internet Archive uses MD5 as a checksum
    with Path(path).open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def sha1_file(path: str | Path) -> str:
    digest = hashlib.sha1()  # noqa: S324 - Internet Archive uses SHA-1 as a checksum
    with Path(path).open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def utc_now_iso() -> str:
    return datetime.now(UTC).replace(microsecond=0).isoformat()


def human_bytes(value: int | float | None) -> str:
    if value is None:
        return "?"
    size = float(value)
    for unit in ("B", "KiB", "MiB", "GiB"):
        if abs(size) < 1024 or unit == "GiB":
            return f"{size:.1f} {unit}" if unit != "B" else f"{int(size)} B"
        size /= 1024
    return f"{size:.1f} GiB"


def normalize_patent_number(filename: str) -> str:
    stem = Path(filename).stem.upper()
    if stem.startswith("USRE"):
        digits = re.sub(r"\D", "", stem[4:])
        return f"USRE{digits}"
    match = re.match(r"^US(\d+)[A-Z]?$", stem)
    if not match:
        raise ValueError(f"not a US patent filename: {filename}")
    return f"US{match.group(1)}"


def patent_sort_key(patent_number: str) -> tuple[int, int]:
    if patent_number.startswith("USRE"):
        return (1, int(patent_number[4:]))
    return (0, int(patent_number[2:]))


def google_patents_url(patent_number: str) -> str:
    if patent_number.startswith("USRE"):
        return f"https://patents.google.com/patent/{patent_number}/en"
    return f"https://patents.google.com/patent/{patent_number}A/en"


def dump_json(path: str | Path, data: Any) -> None:
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("w", encoding="utf-8") as handle:
        json.dump(data, handle, indent=2, sort_keys=False)
        handle.write("\n")
