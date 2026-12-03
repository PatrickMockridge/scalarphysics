#!/usr/bin/env python3
"""Verify local source files against catalog hashes."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from _common import CATALOG_DIR, iter_sources, md5_file, sha256_file


def local_paths(source: dict) -> list[Path]:
    paths: list[Path] = []
    for item in source.get("files", []) or []:
        hint = item.get("local_path_hint")
        if hint:
            paths.append(Path(hint).expanduser())
    for item in source.get("local_copies", []) or []:
        hint = item.get("path")
        if hint:
            paths.append(Path(hint).expanduser())
    return paths


def expected_hashes(source: dict) -> tuple[set[str], set[str]]:
    sha256: set[str] = set()
    md5: set[str] = set()
    for item in source.get("files", []) or []:
        if item.get("sha256_local"):
            sha256.add(item["sha256_local"])
        if item.get("md5"):
            md5.add(item["md5"])
    for item in source.get("local_copies", []) or []:
        if item.get("sha256"):
            sha256.add(item["sha256"])
        if item.get("md5"):
            md5.add(item["md5"])
    return sha256, md5


def verify_source(source: dict, sample: int | None, allow_missing: bool = False) -> list[str]:
    errors: list[str] = []
    paths = [path for path in local_paths(source) if path.exists()]
    missing = [path for path in local_paths(source) if not path.exists()]
    if not allow_missing:
        for path in missing:
            errors.append(f"{source['id']}: missing local file {path}")
    if sample is not None:
        paths = paths[:sample]
    if not paths:
        print(f"  {source['id']}: no local files")
        return errors
    expected_sha256, expected_md5 = expected_hashes(source)
    for path in paths:
        digest_sha256 = sha256_file(path)
        digest_md5 = md5_file(path)
        status = "ok"
        if expected_sha256 and digest_sha256 not in expected_sha256:
            status = "SHA256 MISMATCH"
            errors.append(
                f"{source['id']}: SHA256 mismatch for {path}: {digest_sha256} "
                f"not in {sorted(expected_sha256)}"
            )
        if expected_md5 and digest_md5 not in expected_md5:
            status = "MD5 MISMATCH"
            errors.append(
                f"{source['id']}: MD5 mismatch for {path}: {digest_md5} "
                f"not in {sorted(expected_md5)}"
            )
        print(f"  {source['id']}: {status} {path.name} sha256={digest_sha256[:16]}...")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--catalog-dir", type=Path, default=CATALOG_DIR)
    parser.add_argument("--id", action="append", dest="ids", help="Verify only this source id.")
    parser.add_argument("--local", action="store_true", help="Accepted; only local files are used.")
    parser.add_argument(
        "--sample", type=int, default=None, help="Verify at most N files per source."
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Accepted for compatibility; missing local files are errors by default.",
    )
    parser.add_argument(
        "--allow-missing",
        action="store_true",
        help="Do not fail when local files are absent (useful in CI).",
    )
    args = parser.parse_args()

    wanted = set(args.ids or [])
    errors: list[str] = []
    checked = 0
    for _collection, source, _path in iter_sources(args.catalog_dir):
        if wanted and source["id"] not in wanted:
            continue
        if not local_paths(source):
            continue
        checked += 1
        errors.extend(verify_source(source, args.sample, allow_missing=args.allow_missing))
    if checked == 0:
        if args.allow_missing:
            print("No sources with local file paths matched; allowed.")
            return 0
        print("No sources with local file paths matched.", file=sys.stderr)
        return 1
    if errors:
        print("\nErrors:", file=sys.stderr)
        for error in errors:
            print(f"  - {error}", file=sys.stderr)
        return 1
    print("OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
