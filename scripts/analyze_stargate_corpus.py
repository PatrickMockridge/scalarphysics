#!/usr/bin/env python3
"""Concordance and provenance triage for the Project Stargate item.

Reads the Internet Archive OCR text derivatives and/or page-level text extracted
from `_text.pdf` files. It records what the documents say; it does not decide
whether a claim is true. Page-level text is preferred when available.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Any

from _common import dump_json, utc_now_iso

ITEM = "Project-Stargate-Scalar-Waves"
TERMS = {
    "scalar": r"\bscalar\b",
    "scalar_wave": r"\bscalar\s+waves?\b",
    "tesla": r"\btesla\b",
    "remote_viewing": r"\bremote\s+viewing\b",
    "psi": r"\bpsi\b",
    "psychotronics": r"\bpsychotronics?\b",
    "consciousness": r"\bconsciousness\b",
    "thought": r"\bthoughts?\b",
    "cybernetics": r"\bcybernetics?\b",
    "automation": r"\bautomation\b",
    "stargate": r"\bstargate\b|\bstar\s+gate\b",
}

KNOWN = {
    "CIA-RDP82-00850R000200090047-9": {
        "title": "USSR Report: Cybernetics, Computers and Automation Technology (JPRS L/9161)",
        "date": "1980-06-25",
        "classification": "jprs_cybernetics",
        "note": "No scalar occurrences in OCR; not evidence of a scalar mechanism.",
    },
    "CIA-RDP96-00788R001900680014-4": {
        "title": "STAR WARS Now! The Bohm-Aharonov Effect, Scalar Interferometry and Soviet Weaponization",
        "date": "1984-04-24",
        "classification": "third_party_scalar",
        "note": "T. E. Bearden paper included in the file; a third-party claim, not a program result.",
    },
    "CIA-RDP96-00789R002200320001-2": {
        "title": "Final Report -- Objective D, Task 1 (Neurophysiological Correlates)",
        "date": "1988-12",
        "classification": "stargate_program",
        "note": "Program research report.",
    },
    "CIA-RDP96-00789R002600160005-2": {
        "title": "Protection of Human Subjects in Research (DIA staff summary)",
        "date": "unknown",
        "classification": "stargate_program",
        "note": "Administrative/regulatory document.",
    },
    "CIA-RDP96-00789R002700020001-0": {
        "title": "Project STAR GATE Research and Peer Review Plan",
        "date": "1994-05",
        "classification": "stargate_program",
        "note": "Mentions vector/scalar potentials as a theoretical topic.",
    },
    "CIA-RDP96-00789R002900420001-4": {
        "title": "Memorandum, 2 March 1992 (SG1J)",
        "date": "1992-03-02",
        "classification": "stargate_program",
        "note": "Program correspondence.",
    },
    "CIA-RDP96-00789R002900420002-3": {
        "title": "Quantum Information Specialists, Inc. -- Information Gathering and Analysis Division",
        "date": "unknown",
        "classification": "stargate_adjacent",
        "note": "Contractor/adjacent material.",
    },
    "CIA-RDP96-00789R003100060001-1": {
        "title": "A Long-Term, Integrated Research Plan (draft)",
        "date": "unknown",
        "classification": "stargate_program",
        "note": "Program planning document.",
    },
    "CIA-RDP96-00789R003100080001-9": {
        "title": "A Comprehensive Research Plan for Anomalous Mental Phenomena",
        "date": "unknown",
        "classification": "stargate_program",
        "note": "Explicitly lists vector and scalar potentials as candidate transmission mechanisms.",
    },
    "CIA-RDP96-00791R000200060001-0": {
        "title": "Preliminary Evaluation of SRI/SAIC Anomalous Mental Phenomena Program (Ray Hyman)",
        "date": "1995-08",
        "classification": "stargate_evaluation",
        "note": "Critical evaluation.",
    },
    "CIA-RDP96-00791R000200190072-8": {
        "title": "Cognitive Sciences Laboratory memorandum",
        "date": "unknown",
        "classification": "stargate_adjacent",
        "note": "Laboratory correspondence.",
    },
    "CIA-RDP96-00791R000200190075-5": {
        "title": "Cognitive Sciences Laboratory memorandum",
        "date": "unknown",
        "classification": "stargate_adjacent",
        "note": "Laboratory correspondence.",
    },
    "CIA-RDP96-00792R000500240001-6": {
        "title": "Scalar Waves -- Summary Statement",
        "date": "unknown",
        "classification": "scalar_memo",
        "note": "Program-adjacent memo summarizing scalar-wave claims and Tesla lore.",
    },
    "CIA-RDP96-00789R002700140003-5": {
        "title": "STAR GATE PROJECT 94-230-0",
        "date": "unknown",
        "classification": "stargate_program",
        "note": "Local-only, image-only PDF; absent from the IA item; not text-analysed.",
    },
}


def record_number(path: Path) -> str:
    return path.name.removesuffix("_djvu.txt")


def term_counts(text: str) -> dict[str, int]:
    return {name: len(re.findall(pattern, text, re.IGNORECASE)) for name, pattern in TERMS.items()}


def contexts(text: str, pattern: str, limit: int, width: int = 240) -> list[str]:
    found: list[str] = []
    for match in re.finditer(pattern, text, re.IGNORECASE):
        start = max(0, match.start() - width)
        end = min(len(text), match.end() + width)
        snippet = " ".join(text[start:end].split())
        if snippet not in found:
            found.append(snippet)
        if len(found) >= limit:
            break
    return found


def first_heading(text: str) -> str:
    for line in text.splitlines()[:40]:
        cleaned = " ".join(line.split())
        if len(cleaned) >= 20 and not cleaned.lower().startswith("approved for release"):
            return cleaned[:160]
    return ""


def load_pages(pages_dir: Path | None) -> dict[str, dict[str, Any]]:
    if pages_dir is None:
        return {}
    index_path = pages_dir / "index.json"
    if not index_path.exists():
        return {}
    index = json.loads(index_path.read_text(encoding="utf-8"))
    documents: dict[str, dict[str, Any]] = {}
    for item in index.get("documents", []):
        record = item.get("record")
        if not record:
            continue
        jsonl = Path(item.get("jsonl") or "")
        pages: list[dict[str, Any]] = []
        if jsonl.exists():
            for line in jsonl.read_text(encoding="utf-8").splitlines():
                if line.strip():
                    pages.append(json.loads(line))
        documents[record] = {"index": item, "pages": pages}
    return documents


def page_hits(pages: list[dict[str, Any]]) -> dict[str, list[int]]:
    return {
        name: [
            page["page"]
            for page in pages
            if re.search(pattern, page.get("text", ""), re.IGNORECASE)
        ]
        for name, pattern in TERMS.items()
    }


def page_contexts(
    pages: list[dict[str, Any]], pattern: str, limit: int, width: int = 240
) -> list[dict[str, Any]]:
    found: list[dict[str, Any]] = []
    for page in pages:
        text = page.get("text", "")
        for match in re.finditer(pattern, text, re.IGNORECASE):
            start = max(0, match.start() - width)
            end = min(len(text), match.end() + width)
            snippet = " ".join(text[start:end].split())
            found.append({"page": page["page"], "text": snippet})
            if len(found) >= limit:
                return found
    return found


def analyze(
    text_dir: Path, context_limit: int = 2, pages_dir: Path | None = None
) -> dict[str, Any]:
    page_docs = load_pages(pages_dir)
    djvu_paths = {record_number(path): path for path in sorted(text_dir.glob("*_djvu.txt"))}
    if not djvu_paths and not page_docs:
        raise FileNotFoundError(
            f"No *_djvu.txt files under {text_dir} and no page index under {pages_dir}. Run: "
            "uv run python scripts/fetch_sources.py --profile text "
            "--ids ia-stargate-scalar-waves --download"
        )
    records = sorted(set(djvu_paths) | set(page_docs))
    documents: list[dict[str, Any]] = []
    totals: Counter[str] = Counter()
    for record in records:
        known = KNOWN.get(record, {})
        page_doc = page_docs.get(record)
        path = djvu_paths.get(record)
        page_hits_map: dict[str, list[int]] | None = None
        scalar_contexts: list[Any] = []
        text_status = "none"
        page_count = None
        if page_doc and page_doc["pages"]:
            pages = page_doc["pages"]
            text = "\n\f\n".join(page.get("text", "") for page in pages)
            counts = term_counts(text)
            page_hits_map = page_hits(pages)
            scalar_contexts = page_contexts(pages, TERMS["scalar"], context_limit)
            text_status = page_doc["index"].get("text_status", "text")
            page_count = page_doc["index"].get("page_count")
            source_file = page_doc["index"].get("source_file", "")
            text_source = "page_text"
        elif path:
            text = path.read_text(encoding="utf-8", errors="replace")
            counts = term_counts(text)
            scalar_contexts = (
                contexts(text, TERMS["scalar"], context_limit) if counts.get("scalar") else []
            )
            text_status = "text"
            page_count = None
            source_file = path.name
            text_source = "ia_djvu"
        else:
            text = ""
            counts = term_counts("")
            text_status = (
                page_doc["index"].get("text_status", "unavailable") if page_doc else "unavailable"
            )
            page_count = page_doc["index"].get("page_count") if page_doc else None
            source_file = page_doc["index"].get("source_file", "") if page_doc else ""
            text_source = "none"
        totals.update(counts)
        documents.append(
            {
                "record_number": record,
                "file": source_file,
                "character_count": len(text),
                "title": known.get("title") or (first_heading(text) if text else "") or record,
                "date": known.get("date") or "unknown",
                "classification": known.get("classification") or "other",
                "note": known.get("note") or "",
                "text_status": text_status,
                "text_source": text_source,
                "page_count": page_count,
                "term_counts": counts,
                "page_hits_available": page_hits_map is not None,
                "page_hits": page_hits_map or {},
                "scalar_contexts": scalar_contexts if counts.get("scalar") else [],
            }
        )
    documents.sort(key=lambda item: (item["classification"], item["record_number"]))
    scalar_docs = [doc for doc in documents if doc["term_counts"]["scalar"] > 0]
    stargate_docs = [
        doc
        for doc in documents
        if doc["classification"] in {"stargate_program", "stargate_evaluation", "stargate_adjacent"}
    ]
    findings = {
        "document_count": len(documents),
        "documents_with_text": sum(1 for doc in documents if doc["text_status"] == "text"),
        "documents_image_only": sum(1 for doc in documents if doc["text_status"] == "image_only"),
        "documents_with_scalar": len(scalar_docs),
        "total_scalar_mentions": totals.get("scalar", 0),
        "stargate_documents_with_scalar": sum(
            1 for doc in stargate_docs if doc["term_counts"]["scalar"] > 0
        ),
        "jprs_cybernetics_scalar_mentions": next(
            (
                doc["term_counts"]["scalar"]
                for doc in documents
                if doc["classification"] == "jprs_cybernetics"
            ),
            0,
        ),
        "page_aware": bool(page_docs),
        "documents_with_scalar_page_hits": sum(
            1 for doc in scalar_docs if doc.get("page_hits", {}).get("scalar")
        ),
        "uploader_claims_are_not_document_findings": True,
        "page_hits_limitation": (
            "Page text comes from pdftotext on _text.pdf derivatives; quotations "
            "must be checked against the page image."
            if page_docs
            else "The IA _djvu.txt derivatives have no page separators; page hits are unavailable."
        ),
    }
    return {
        "generated_at": utc_now_iso(),
        "item": ITEM,
        "text_dir": str(text_dir),
        "pages_dir": str(pages_dir) if pages_dir else None,
        "documents": documents,
        "totals": dict(totals),
        "findings": findings,
    }


def _scalar_pages(doc: dict[str, Any]) -> str:
    pages = doc.get("page_hits", {}).get("scalar") or []
    return ", ".join(str(page) for page in pages) if pages else "-"


def render_markdown(result: dict[str, Any]) -> str:
    findings = result["findings"]
    lines = [
        "# Stargate corpus concordance",
        "",
        f"Item: `{result['item']}`",
        f"Generated: {result['generated_at']}",
        "",
        "Term counts are case-insensitive. Page text is used when available;",
        "otherwise the counts come from Internet Archive `_djvu.txt` derivatives.",
        "Page-level text is OCR/embedded text and must be checked against the page",
        "image before quotation.",
        "",
        "| Document | Title | Date | Class | Text | Pages | Scalar | Scalar pages | Tesla | RV | Psi | Cybernetics |",
        "|---|---|---|---|---|---:|---:|---|---:|---:|---:|---:|",
    ]
    for doc in result["documents"]:
        counts = doc["term_counts"]
        title = doc["title"].replace("|", "\\|")
        lines.append(
            f"| {doc['record_number']} | {title} | {doc['date']} | {doc['classification']} | "
            f"{doc['text_status']} | {doc['page_count'] or '-'} | {counts.get('scalar', 0)} | "
            f"{_scalar_pages(doc)} | {counts.get('tesla', 0)} | "
            f"{counts.get('remote_viewing', 0)} | {counts.get('psi', 0)} | "
            f"{counts.get('cybernetics', 0)} |"
        )
    lines += [
        "",
        "## Findings",
        "",
        f"- Documents scanned: {findings['document_count']}",
        f"- Documents with text: {findings['documents_with_text']}",
        f"- Image-only documents: {findings['documents_image_only']}",
        f"- Documents with at least one 'scalar' occurrence: {findings['documents_with_scalar']}",
        f"- Total 'scalar' occurrences: {findings['total_scalar_mentions']}",
        f"- Stargate program/evaluation/adjacent documents with 'scalar': "
        f"{findings['stargate_documents_with_scalar']}",
        f"- JPRS cybernetics report 'scalar' occurrences: {findings['jprs_cybernetics_scalar_mentions']}",
        f"- Page-aware: {findings['page_aware']}",
        "",
        findings["page_hits_limitation"],
        "",
        "The JPRS cybernetics report is not scalar material. Several Stargate-adjacent",
        "documents do mention vector/scalar potentials as candidate transmission",
        "mechanisms; that is a documented research interest, not a demonstrated effect.",
        "The uploader description's Kautz claim is catalogued separately and is not",
        "treated as a document finding.",
        "",
    ]
    page_contexts_list = [
        (doc["record_number"], context)
        for doc in result["documents"]
        for context in doc.get("scalar_contexts", [])
        if isinstance(context, dict)
    ]
    if page_contexts_list:
        lines += ["## Page-cited scalar contexts", ""]
        for record, context in page_contexts_list:
            text = context.get("text", "").replace("|", "\\|")
            lines.append(f"- `{record}` p. {context.get('page')}: {text}")
        lines.append("")
    return "\n".join(lines)


def render_pages_markdown(result: dict[str, Any]) -> str:
    lines = [
        "# Stargate page-aware hits",
        "",
        f"Item: `{result['item']}`",
        f"Generated: {result['generated_at']}",
        "",
        "Page hits are computed from `pdftotext` on `_text.pdf` derivatives.",
        "Check any quotation against the page image before citing it.",
        "",
        "| Document | Pages | Text status | Scalar pages | Scalar count |",
        "|---|---:|---|---|---:|",
    ]
    for doc in result["documents"]:
        lines.append(
            f"| {doc['record_number']} | {doc['page_count'] or '-'} | {doc['text_status']} | "
            f"{_scalar_pages(doc)} | {doc['term_counts'].get('scalar', 0)} |"
        )
    lines += [
        "",
        "## Scalar contexts",
        "",
    ]
    for doc in result["documents"]:
        contexts_list = [item for item in doc.get("scalar_contexts", []) if isinstance(item, dict)]
        if not contexts_list:
            continue
        lines.append(f"### {doc['record_number']}")
        lines.append("")
        for context in contexts_list:
            lines.append(f"- p. {context.get('page')}: {context.get('text', '')}")
        lines.append("")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--text-dir",
        type=Path,
        default=Path("data/raw") / ITEM,
    )
    parser.add_argument(
        "--pages-dir",
        type=Path,
        default=None,
        help="Directory containing page-level JSONL and index.json.",
    )
    parser.add_argument(
        "--out",
        type=Path,
        default=Path("sources/analysis/stargate_concordance.json"),
    )
    parser.add_argument(
        "--markdown",
        type=Path,
        default=Path("sources/analysis/stargate_concordance.md"),
    )
    parser.add_argument(
        "--pages-out",
        type=Path,
        default=Path("sources/analysis/stargate_pages.json"),
    )
    parser.add_argument(
        "--pages-markdown",
        type=Path,
        default=Path("sources/analysis/stargate_pages.md"),
    )
    parser.add_argument("--contexts", type=int, default=2)
    parser.add_argument(
        "--offline", action="store_true", help="Accepted; the script only reads local files."
    )
    args = parser.parse_args()
    try:
        result = analyze(args.text_dir, context_limit=args.contexts, pages_dir=args.pages_dir)
    except FileNotFoundError as exc:
        print(exc, file=sys.stderr)
        return 2
    dump_json(args.out, result)
    args.markdown.parent.mkdir(parents=True, exist_ok=True)
    args.markdown.write_text(render_markdown(result), encoding="utf-8")
    print(render_markdown(result))
    print(f"\nWrote {args.out} and {args.markdown}")
    if args.pages_dir:
        dump_json(args.pages_out, result)
        args.pages_markdown.parent.mkdir(parents=True, exist_ok=True)
        args.pages_markdown.write_text(render_pages_markdown(result), encoding="utf-8")
        print(f"Wrote {args.pages_out} and {args.pages_markdown}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
