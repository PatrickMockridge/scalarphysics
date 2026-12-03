#!/usr/bin/env python3
"""Extract page-level text from PDFs for citable corpus analysis.

Writes one JSONL file per document plus an index.json. Uses pdftotext, not
tesseract. Page text is OCR/embedded text and must be checked against the page
image before being quoted.
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

from _common import dump_json, utc_now_iso
from extract_text import pages_from_pdfinfo, quality_label


def page_text(pdf: Path, page: int) -> str:
    return subprocess.run(
        ["pdftotext", "-f", str(page), "-l", str(page), "-layout", str(pdf), "-"],
        check=True,
        capture_output=True,
        text=True,
        timeout=120,
    ).stdout


def record_name(pdf: Path) -> str:
    name = pdf.name
    if name.endswith("_text.pdf"):
        return name.removesuffix("_text.pdf")
    return pdf.stem


def extract_pdf(pdf: Path, out_dir: Path) -> dict[str, Any]:
    if not shutil.which("pdftotext"):
        raise RuntimeError("pdftotext is not installed")
    pages = pages_from_pdfinfo(pdf)
    record = record_name(pdf)
    jsonl_path = out_dir / f"{record}.jsonl"
    char_total = 0
    good_pages = 0
    if pages is None:
        # Fall back to a single attempt; the index records the uncertainty.
        text = page_text(pdf, 1)
        pages = 1
        page_rows = [
            {
                "record": record,
                "page": 1,
                "char_count": len(text),
                "quality": quality_label(text, 1),
                "text": text,
            }
        ]
    else:
        page_rows = []
        for page in range(1, pages + 1):
            try:
                text = page_text(pdf, page)
            except subprocess.SubprocessError:
                text = ""
            quality = quality_label(text, 1)
            char_total += len(text)
            if quality in {"good", "fair"}:
                good_pages += 1
            page_rows.append(
                {
                    "record": record,
                    "page": page,
                    "char_count": len(text),
                    "quality": quality,
                    "text": text,
                }
            )
    with jsonl_path.open("w", encoding="utf-8") as handle:
        for row in page_rows:
            handle.write(json.dumps(row, ensure_ascii=False) + "\n")
    return {
        "record": record,
        "source_file": pdf.name,
        "page_count": pages,
        "char_total": char_total or sum(row["char_count"] for row in page_rows),
        "pages_with_text": sum(1 for row in page_rows if row["char_count"] > 20),
        "pages_good_or_fair": good_pages,
        "text_status": "text"
        if (char_total or sum(row["char_count"] for row in page_rows)) > 100
        else "image_only",
        "jsonl": str(jsonl_path),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--input-dir", type=Path, default=Path("data/raw") / "Project-Stargate-Scalar-Waves"
    )
    parser.add_argument(
        "--out-dir", type=Path, default=Path("data/pages") / "Project-Stargate-Scalar-Waves"
    )
    parser.add_argument("--glob", default="*_text.pdf")
    parser.add_argument("--extra-pdf", action="append", type=Path, default=[])
    args = parser.parse_args()

    if not args.input_dir.is_dir():
        print(f"Input directory not found: {args.input_dir}", file=sys.stderr)
        return 2
    args.out_dir.mkdir(parents=True, exist_ok=True)
    pdfs = sorted(args.input_dir.glob(args.glob)) + [path.expanduser() for path in args.extra_pdf]
    if not pdfs:
        print(f"No PDFs matched {args.glob} under {args.input_dir}", file=sys.stderr)
        return 2
    results = []
    for pdf in pdfs:
        if not pdf.exists():
            results.append(
                {"record": record_name(pdf), "source_file": pdf.name, "text_status": "missing"}
            )
            continue
        try:
            results.append(extract_pdf(pdf, args.out_dir))
        except Exception as exc:  # noqa: BLE001 - report per-file failures
            results.append(
                {
                    "record": record_name(pdf),
                    "source_file": pdf.name,
                    "text_status": "error",
                    "error": str(exc),
                }
            )
    index = {
        "generated_at": utc_now_iso(),
        "input_dir": str(args.input_dir),
        "out_dir": str(args.out_dir),
        "documents": results,
        "document_count": len(results),
        "text_documents": sum(1 for item in results if item.get("text_status") == "text"),
        "image_only": sum(1 for item in results if item.get("text_status") == "image_only"),
    }
    dump_json(args.out_dir / "index.json", index)
    print(
        f"Extracted {index['document_count']} documents "
        f"({index['text_documents']} text, {index['image_only']} image-only) to {args.out_dir}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
