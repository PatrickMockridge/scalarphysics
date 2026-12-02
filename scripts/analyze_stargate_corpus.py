#!/usr/bin/env python3
"""Concordance and provenance triage for the Project Stargate item.

Reads the Internet Archive OCR text derivatives already downloaded under
data/raw/<item>/ and records term counts, short contexts, and a first-pass
classification. It does not decide whether a claim is true; it records what the
documents say and separates document statements from uploader framing.
"""

from __future__ import annotations

import argparse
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


def analyze(text_dir: Path, context_limit: int = 2) -> dict[str, Any]:
    paths = sorted(text_dir.glob("*_djvu.txt"))
    if not paths:
        raise FileNotFoundError(
            f"No *_djvu.txt files under {text_dir}. Run: "
            "uv run python scripts/fetch_sources.py --profile text "
            "--ids ia-stargate-scalar-waves --download"
        )
    documents: list[dict[str, Any]] = []
    totals: Counter[str] = Counter()
    for path in paths:
        record = record_number(path)
        text = path.read_text(encoding="utf-8", errors="replace")
        counts = term_counts(text)
        totals.update(counts)
        known = KNOWN.get(record, {})
        doc = {
            "record_number": record,
            "file": path.name,
            "character_count": len(text),
            "title": known.get("title") or first_heading(text) or record,
            "date": known.get("date") or "unknown",
            "classification": known.get("classification") or "other",
            "note": known.get("note") or "",
            "term_counts": counts,
            "page_hits_available": False,
            "scalar_contexts": contexts(text, TERMS["scalar"], context_limit)
            if counts.get("scalar")
            else [],
        }
        documents.append(doc)
    documents.sort(key=lambda item: (item["classification"], item["record_number"]))
    scalar_docs = [doc for doc in documents if doc["term_counts"]["scalar"] > 0]
    stargate_docs = [
        doc
        for doc in documents
        if doc["classification"] in {"stargate_program", "stargate_evaluation", "stargate_adjacent"}
    ]
    findings = {
        "document_count": len(documents),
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
        "uploader_claims_are_not_document_findings": True,
        "page_hits_limitation": "The IA _djvu.txt derivatives have no page separators; context excerpts are recorded instead.",
    }
    return {
        "generated_at": utc_now_iso(),
        "item": ITEM,
        "text_dir": str(text_dir),
        "documents": documents,
        "totals": dict(totals),
        "findings": findings,
    }


def render_markdown(result: dict[str, Any]) -> str:
    lines = [
        "# Stargate corpus concordance",
        "",
        f"Item: `{result['item']}`",
        f"Generated: {result['generated_at']}",
        "",
        "Term counts are case-insensitive OCR counts from Internet Archive",
        "`_djvu.txt` derivatives. The derivatives have no page separators, so",
        "page hits are not reported; short scalar contexts are in the JSON.",
        "",
        "| Document | Title | Date | Class | Scalar | Tesla | RV | Psi | Cybernetics |",
        "|---|---|---|---|---:|---:|---:|---:|---:|",
    ]
    for doc in result["documents"]:
        counts = doc["term_counts"]
        title = doc["title"].replace("|", "\\|")
        lines.append(
            f"| {doc['record_number']} | {title} | {doc['date']} | {doc['classification']} | "
            f"{counts.get('scalar', 0)} | {counts.get('tesla', 0)} | "
            f"{counts.get('remote_viewing', 0)} | {counts.get('psi', 0)} | "
            f"{counts.get('cybernetics', 0)} |"
        )
    findings = result["findings"]
    lines += [
        "",
        "## Findings",
        "",
        f"- Documents scanned: {findings['document_count']}",
        f"- Documents with at least one 'scalar' occurrence: {findings['documents_with_scalar']}",
        f"- Total 'scalar' occurrences: {findings['total_scalar_mentions']}",
        f"- Stargate program/evaluation/adjacent documents with 'scalar': "
        f"{findings['stargate_documents_with_scalar']}",
        f"- JPRS cybernetics report 'scalar' occurrences: {findings['jprs_cybernetics_scalar_mentions']}",
        "",
        "The JPRS cybernetics report is not scalar material. Several Stargate-adjacent",
        "documents do mention vector/scalar potentials as candidate transmission",
        "mechanisms; that is a documented research interest, not a demonstrated effect.",
        "The uploader description's Kautz claim is catalogued separately and is not",
        "treated as a document finding.",
        "",
    ]
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--text-dir",
        type=Path,
        default=Path("data/raw") / ITEM,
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
    parser.add_argument("--contexts", type=int, default=2)
    parser.add_argument("--offline", action="store_true", help="Accepted; the script only reads local text.")
    args = parser.parse_args()
    try:
        result = analyze(args.text_dir, context_limit=args.contexts)
    except FileNotFoundError as exc:
        print(exc, file=sys.stderr)
        return 2
    dump_json(args.out, result)
    args.markdown.parent.mkdir(parents=True, exist_ok=True)
    args.markdown.write_text(render_markdown(result), encoding="utf-8")
    print(render_markdown(result))
    print(f"\nWrote {args.out} and {args.markdown}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
