#!/usr/bin/env python3
"""Extract and quality-label text from a PDF, or register an IA text derivative."""

from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
from pathlib import Path

COMMON_WORDS = {
    "the",
    "of",
    "and",
    "to",
    "in",
    "a",
    "is",
    "that",
    "for",
    "it",
    "as",
    "with",
    "was",
    "on",
    "be",
    "by",
    "this",
    "are",
    "or",
    "from",
}


def quality_label(text: str, pages: int | None = None) -> str:
    if not text.strip():
        return "none"
    chars = len(text)
    if pages and pages > 0:
        chars_per_page = chars / pages
    else:
        chars_per_page = chars
    tokens = re.findall(r"[A-Za-z]+", text.lower())
    if not tokens:
        return "none"
    common = sum(1 for token in tokens[:5000] if token in COMMON_WORDS)
    common_rate = common / min(len(tokens), 5000)
    if chars_per_page > 1200 and common_rate > 0.15:
        return "good"
    if chars_per_page > 400 and common_rate > 0.08:
        return "fair"
    return "poor"


def pages_from_pdfinfo(pdf: Path) -> int | None:
    if not shutil.which("pdfinfo"):
        return None
    try:
        output = subprocess.run(
            ["pdfinfo", str(pdf)], check=True, capture_output=True, text=True, timeout=30
        ).stdout
    except (OSError, subprocess.SubprocessError):
        return None
    match = re.search(r"^Pages:\s+(\d+)", output, re.MULTILINE)
    return int(match.group(1)) if match else None


def extract_pdf(pdf: Path) -> str:
    if not shutil.which("pdftotext"):
        raise RuntimeError("pdftotext is not installed")
    return subprocess.run(
        ["pdftotext", "-layout", str(pdf), "-"],
        check=True,
        capture_output=True,
        text=True,
        timeout=120,
    ).stdout


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, help="PDF to extract.")
    parser.add_argument("--ia-text", type=Path, help="Existing IA _djvu.txt derivative.")
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()

    if args.ia_text:
        text = args.ia_text.read_text(encoding="utf-8", errors="replace")
        source = "ia_djvu"
        pages = text.count("\f") or None
    elif args.input:
        pages = pages_from_pdfinfo(args.input)
        text = extract_pdf(args.input)
        source = "embedded_pdftotext"
    else:
        print("Provide --input or --ia-text", file=sys.stderr)
        return 2

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(text, encoding="utf-8")
    print(
        f"{args.out}: source={source} pages={pages or '?'} chars={len(text)} "
        f"quality={quality_label(text, pages)}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
