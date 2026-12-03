#!/usr/bin/env python3
"""Plan and selectively fetch Internet Archive sources.

Dry-run is the default. Nothing is downloaded unless --download is supplied.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
import time
from pathlib import Path
from typing import Any
from urllib.parse import quote

import requests
from _common import (
    CATALOG_DIR,
    dump_json,
    human_bytes,
    iter_sources,
    load_catalogs,
    utc_now_iso,
)

USER_AGENT = "scalar-physics/0.1 (research archive; contact: patrickmockridge@gmail.com)"
IA_METADATA = "https://archive.org/metadata/{identifier}"
IA_DOWNLOAD = "https://archive.org/download/{identifier}/{name}"
ALIASES = {
    "ia-stargate-scalar-waves": "ia-project-stargate-scalar-waves",
    "whittaker-aether-1910-v1": "whittaker-aether-1910-v1",
    "tesla-us613809": "tesla-us613809",
}
TEXT_SUFFIXES = ("_djvu.txt",)
HOCR_SUFFIXES = ("_hocr_searchtext.txt.gz",)
DERIVATIVE_MARKERS = (
    "_jp2.zip",
    "_djvu.xml",
    "_hocr.html",
    "_chocr.html.gz",
    "_scandata.xml",
    "_meta.sqlite",
)


def source_index(catalog_dir: Path) -> dict[str, dict[str, Any]]:
    index: dict[str, dict[str, Any]] = {}
    for _collection, source, _path in iter_sources(catalog_dir):
        index[source["id"]] = source
    return index


def resolve_targets(
    source_map: dict[str, dict[str, Any]], args: argparse.Namespace
) -> list[dict[str, Any]]:
    if args.ids:
        targets: list[dict[str, Any]] = []
        for token in args.ids:
            key = ALIASES.get(token, token)
            source = source_map.get(key)
            if source is None:
                source = next(
                    (
                        candidate
                        for candidate in source_map.values()
                        if candidate.get("identifiers", {}).get("ia_identifier") == token
                    ),
                    None,
                )
            if source is None:
                raise SystemExit(f"Unknown source id or IA identifier: {token}")
            targets.append(source)
        return _dedupe_by_ia(targets)

    if args.collection:
        if args.collection == "tesla-patents":
            source = source_map.get("ia-us-613809-bundle")
            if source is None:
                raise SystemExit("ia-us-613809-bundle is missing from archive-items.yml")
            return [source]
        targets = []
        for _path, data in load_catalogs(args.catalog_dir):
            if data.get("collection") != args.collection:
                continue
            for source in data.get("sources", []):
                if source.get("identifiers", {}).get("ia_identifier"):
                    targets.append(source)
        if not targets:
            raise SystemExit(f"No IA-backed sources found for collection: {args.collection}")
        return _dedupe_by_ia(targets)

    return _dedupe_by_ia(
        [
            source
            for source in source_map.values()
            if source.get("identifiers", {}).get("ia_identifier")
        ]
    )


def _dedupe_by_ia(sources: list[dict[str, Any]]) -> list[dict[str, Any]]:
    seen: set[str] = set()
    unique: list[dict[str, Any]] = []
    for source in sources:
        ia_identifier = source.get("identifiers", {}).get("ia_identifier")
        key = ia_identifier or source["id"]
        if key in seen:
            continue
        seen.add(key)
        unique.append(source)
    return unique


def metadata_path(cache_dir: Path, identifier: str) -> Path:
    return cache_dir / "metadata" / f"{identifier}.json"


def fetch_metadata(
    identifier: str,
    cache_dir: Path,
    *,
    offline: bool = False,
    refresh: bool = False,
) -> dict[str, Any]:
    cached = metadata_path(cache_dir, identifier)
    if cached.exists() and not refresh:
        return json.loads(cached.read_text(encoding="utf-8"))
    if offline:
        raise RuntimeError(f"offline mode: missing cached metadata for {identifier} ({cached})")
    url = IA_METADATA.format(identifier=quote(identifier, safe=""))
    response = requests.get(url, timeout=60, headers={"User-Agent": USER_AGENT})
    response.raise_for_status()
    data = response.json()
    cached.parent.mkdir(parents=True, exist_ok=True)
    cached.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    return data


def select_files(
    files: list[dict[str, Any]],
    profile: str,
    *,
    allow_large: bool = False,
) -> list[dict[str, Any]]:
    if profile in {"metadata", "local-verify"}:
        return []
    named = [item for item in files if item.get("name")]
    if profile == "text":
        selected = [item for item in named if item["name"].endswith(TEXT_SUFFIXES)]
        if not selected:
            selected = [item for item in named if item["name"].endswith(HOCR_SUFFIXES)]
        if not selected:
            selected = [item for item in named if item["name"].endswith("_text.pdf")]
        return sorted(selected, key=lambda item: item["name"])
    if profile == "page-text":
        return sorted(
            [item for item in named if item["name"].lower().endswith("_text.pdf")],
            key=lambda item: item["name"],
        )
    if profile == "primary":
        return sorted(
            [
                item
                for item in named
                if item["name"].lower().endswith(".pdf") and not item["name"].endswith("_text.pdf")
            ],
            key=lambda item: item["name"],
        )
    if profile == "all":
        if not allow_large:
            raise ValueError("profile 'all' requires --allow-large")
        return sorted(named, key=lambda item: item["name"])
    raise ValueError(f"unknown profile: {profile}")


def file_size(item: dict[str, Any]) -> int:
    try:
        return int(item.get("size") or 0)
    except (TypeError, ValueError):
        return 0


def plan_item(
    source: dict[str, Any],
    metadata: dict[str, Any] | None,
    profile: str,
    *,
    raw_dir: Path,
    allow_large: bool,
) -> list[dict[str, Any]]:
    source_id = source["id"]
    ia_identifier = source.get("identifiers", {}).get("ia_identifier", "")
    if source.get("access") == "link_only" or source.get("download_policy") == "forbidden":
        return [
            {
                "source_id": source_id,
                "ia_identifier": ia_identifier,
                "action": "forbidden",
                "reason": "link_only or download_policy=forbidden",
            }
        ]
    if metadata is None:
        return []
    entries: list[dict[str, Any]] = []
    for item in select_files(metadata.get("files", []), profile, allow_large=allow_large):
        name = item["name"]
        size = file_size(item)
        target = raw_dir / ia_identifier / name
        action = "would_download"
        if target.exists() and target.stat().st_size == size:
            action = "skip_exists"
        entries.append(
            {
                "source_id": source_id,
                "ia_identifier": ia_identifier,
                "file": name,
                "size_bytes": size,
                "md5": item.get("md5") or "",
                "sha1": item.get("sha1") or "",
                "format": item.get("format") or "",
                "url": IA_DOWNLOAD.format(
                    identifier=quote(ia_identifier, safe=""), name=quote(name)
                ),
                "local_path": str(target),
                "action": action,
            }
        )
    return entries


def _hash_file(path: Path) -> tuple[str, str, str]:
    md5 = hashlib.md5()  # noqa: S324
    sha1 = hashlib.sha1()  # noqa: S324
    sha256 = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            md5.update(chunk)
            sha1.update(chunk)
            sha256.update(chunk)
    return md5.hexdigest(), sha1.hexdigest(), sha256.hexdigest()


def download_entry(entry: dict[str, Any], rate_limit: float) -> dict[str, Any]:
    target = Path(entry["local_path"])
    target.parent.mkdir(parents=True, exist_ok=True)
    expected_md5 = entry.get("md5") or ""
    if target.exists() and target.stat().st_size == entry["size_bytes"]:
        md5, _sha1, sha256 = _hash_file(target)
        if not expected_md5 or md5 == expected_md5:
            entry.update({"action": "skip_exists", "sha256": sha256, "downloaded_bytes": 0})
            return entry

    part = target.with_suffix(target.suffix + ".part")
    start = part.stat().st_size if part.exists() else 0
    headers = {"User-Agent": USER_AGENT}
    if start:
        headers["Range"] = f"bytes={start}-"
    time.sleep(rate_limit)
    with requests.get(entry["url"], stream=True, timeout=60, headers=headers) as response:
        if response.status_code == 416:
            start = 0
            part.unlink(missing_ok=True)
            response.close()
            return download_entry(entry, rate_limit)
        if start and response.status_code != 206:
            start = 0
            part.unlink(missing_ok=True)
        response.raise_for_status()
        mode = "ab" if start and response.status_code == 206 else "wb"
        with part.open(mode) as handle:
            for chunk in response.iter_content(chunk_size=1024 * 1024):
                if chunk:
                    handle.write(chunk)
    md5, sha1, sha256 = _hash_file(part)
    if expected_md5 and md5 != expected_md5:
        quarantine = part.with_suffix(part.suffix + ".quarantine")
        part.replace(quarantine)
        entry.update({"action": "checksum_mismatch", "sha256": sha256, "downloaded_bytes": 0})
        return entry
    part.replace(target)
    entry.update(
        {
            "action": "downloaded",
            "sha256": sha256,
            "md5_observed": md5,
            "sha1_observed": sha1,
            "downloaded_bytes": target.stat().st_size,
        }
    )
    return entry


def summarize(entries: list[dict[str, Any]], profile: str, dry_run: bool) -> None:
    by_source: dict[str, list[dict[str, Any]]] = {}
    for entry in entries:
        by_source.setdefault(entry.get("source_id", "?"), []).append(entry)
    print(f"Profile: {profile} ({'dry run' if dry_run else 'download'})")
    for source_id, items in sorted(by_source.items()):
        size = sum(item.get("size_bytes") or 0 for item in items)
        print(f"  {source_id}: {len(items)} files, {human_bytes(size)}")
    total_size = sum(entry.get("size_bytes") or 0 for entry in entries)
    downloaded = sum(entry.get("downloaded_bytes") or 0 for entry in entries)
    print(
        f"Totals: {len(entries)} files, {human_bytes(total_size)}; "
        f"{human_bytes(downloaded)} downloaded"
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--catalog-dir", type=Path, default=CATALOG_DIR)
    parser.add_argument(
        "--profile",
        choices=["metadata", "text", "page-text", "primary", "all", "local-verify"],
        default="metadata",
    )
    parser.add_argument("--ids", nargs="+", help="Source IDs, IA identifiers, or aliases.")
    parser.add_argument("--collection", help="Collection name, e.g. tesla-patents.")
    parser.add_argument("--download", action="store_true", help="Actually download selected files.")
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Plan only (the default); accepted for explicitness in scripts.",
    )
    parser.add_argument(
        "--allow-large", action="store_true", help="Allow profile=all and large items."
    )
    parser.add_argument("--yes", action="store_true", help="Confirm large downloads.")
    parser.add_argument("--offline", action="store_true", help="Use cached metadata only.")
    parser.add_argument("--refresh-metadata", action="store_true")
    parser.add_argument("--manifest", type=Path, default=None)
    parser.add_argument("--cache-dir", type=Path, default=Path("data/cache"))
    parser.add_argument("--raw-dir", type=Path, default=Path("data/raw"))
    parser.add_argument("--rate-limit", type=float, default=1.0, help="Seconds between requests.")
    parser.add_argument("--max-file-mb", type=float, default=64.0)
    parser.add_argument("--max-run-mb", type=float, default=128.0)
    parser.add_argument("--list", action="store_true", dest="list_sources")
    args = parser.parse_args()
    if args.dry_run and args.download:
        print("--dry-run and --download are mutually exclusive", file=sys.stderr)
        return 2

    source_map = source_index(args.catalog_dir)
    if args.list_sources:
        for source_id, source in sorted(source_map.items()):
            identifiers = source.get("identifiers", {})
            if not identifiers.get("ia_identifier"):
                continue
            print(
                f"{source_id:45} {identifiers['ia_identifier']:40} "
                f"{source.get('access'):10} {source.get('download_policy')}"
            )
        return 0

    if args.profile == "all" and not args.allow_large:
        print("profile 'all' requires --allow-large", file=sys.stderr)
        return 2
    if args.download and args.allow_large and not args.yes:
        print("large downloads require --yes", file=sys.stderr)
        return 2

    targets = resolve_targets(source_map, args)
    entries: list[dict[str, Any]] = []
    for source in targets:
        ia_identifier = source.get("identifiers", {}).get("ia_identifier")
        metadata = None
        if source.get("access") != "link_only" and source.get("download_policy") != "forbidden":
            if not ia_identifier:
                continue
            try:
                metadata = fetch_metadata(
                    ia_identifier,
                    args.cache_dir,
                    offline=args.offline,
                    refresh=args.refresh_metadata,
                )
            except Exception as exc:  # noqa: BLE001 - surface a clear CLI error
                print(f"metadata error for {ia_identifier}: {exc}", file=sys.stderr)
                return 1
        entries.extend(
            plan_item(
                source,
                metadata,
                args.profile,
                raw_dir=args.raw_dir,
                allow_large=args.allow_large,
            )
        )

    downloaded_bytes = 0
    max_file = None if args.allow_large else int(args.max_file_mb * 1024 * 1024)
    max_run = None if args.allow_large else int(args.max_run_mb * 1024 * 1024)
    for entry in entries:
        if entry.get("action") in {"forbidden", "skip_exists"}:
            continue
        if not args.download:
            continue
        size = entry.get("size_bytes") or 0
        if max_file is not None and size > max_file:
            entry["action"] = "skipped_too_large"
            continue
        if max_run is not None and downloaded_bytes + size > max_run:
            entry["action"] = "skipped_run_limit"
            continue
        entry = download_entry(entry, args.rate_limit)
        downloaded_bytes += entry.get("downloaded_bytes") or 0

    summarize(entries, args.profile, dry_run=not args.download)
    if args.manifest:
        manifest = {
            "generated_at": utc_now_iso(),
            "profile": args.profile,
            "dry_run": not args.download,
            "allow_large": args.allow_large,
            "items": entries,
            "totals": {
                "file_count": len(entries),
                "size_bytes": sum(entry.get("size_bytes") or 0 for entry in entries),
                "downloaded_bytes": downloaded_bytes,
                "would_download": sum(
                    1 for entry in entries if entry.get("action") == "would_download"
                ),
                "forbidden": sum(1 for entry in entries if entry.get("action") == "forbidden"),
            },
        }
        dump_json(args.manifest, manifest)
        print(f"Manifest: {args.manifest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
