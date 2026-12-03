from __future__ import annotations

import json
from pathlib import Path

import analyze_stargate_corpus as corpus


def test_page_hits_and_contexts(tmp_path: Path) -> None:
    pages_dir = tmp_path / "pages"
    pages_dir.mkdir()
    record = "CIA-TEST-001"
    jsonl = pages_dir / f"{record}.jsonl"
    rows = [
        {"record": record, "page": 1, "text": "ordinary text", "char_count": 13, "quality": "fair"},
        {
            "record": record,
            "page": 2,
            "text": "a scalar wave appears here",
            "char_count": 26,
            "quality": "good",
        },
    ]
    jsonl.write_text("\n".join(json.dumps(row) for row in rows) + "\n", encoding="utf-8")
    index = {
        "documents": [
            {
                "record": record,
                "source_file": "CIA-TEST-001_text.pdf",
                "page_count": 2,
                "text_status": "text",
                "jsonl": str(jsonl),
            }
        ]
    }
    (pages_dir / "index.json").write_text(json.dumps(index), encoding="utf-8")

    loaded = corpus.load_pages(pages_dir)
    assert record in loaded
    hits = corpus.page_hits(loaded[record]["pages"])
    assert hits["scalar"] == [2]
    contexts = corpus.page_contexts(loaded[record]["pages"], corpus.TERMS["scalar"], 2)
    assert contexts[0]["page"] == 2
    assert "scalar wave" in contexts[0]["text"]


def test_term_counts_are_case_insensitive() -> None:
    counts = corpus.term_counts("Scalar SCALAR scalar-wave cybernetics")
    assert counts["scalar"] == 3
    assert counts["cybernetics"] == 1
