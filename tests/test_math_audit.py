from __future__ import annotations

from pathlib import Path

import audit_math
import pytest
import yaml


def test_repository_math_audit_is_clean() -> None:
    assert audit_math.run_checks(include_site=False) == []


def test_config_uses_self_hosted_mathjax() -> None:
    assert audit_math.audit_config() == []


def test_vendor_hash_and_license_are_pinned() -> None:
    assert audit_math.audit_vendor() == []


def test_generated_crosswalk_has_no_unmarked_math() -> None:
    assert audit_math.audit_generated() == []


def test_display_layout_detector_catches_tight_list_and_adjacent_blocks() -> None:
    data_tokens: set[str] = set()
    tight = "- **Formalization:** for a mass,\n  \\[\n  \\omega^2=c^2k^2.\n  \\]\n  next\n"
    findings = audit_math.check_text("tight.md", tight, data_tokens)
    assert any(finding.rule == "display-layout" for finding in findings)

    adjacent = "\\[\na=b\n\\]\n\\[\nc=d\n\\]\n"
    findings = audit_math.check_text("adjacent.md", adjacent, data_tokens)
    assert any(finding.rule == "display-layout" for finding in findings)

    fixed = (
        "- **Formalization:** for a mass,\n\n    \\[\n    \\omega^2=c^2k^2.\n    \\]\n\n    next\n"
    )
    findings = audit_math.check_text("fixed.md", fixed, data_tokens)
    assert not [finding for finding in findings if finding.rule == "display-layout"]


def test_raw_latex_command_is_detected_outside_math() -> None:
    findings = audit_math.check_text(
        "broken.md",
        "[\n\\frac{a}{b}\n]\n",
        set(),
    )
    assert any(finding.rule == "raw-command" for finding in findings)
    findings = audit_math.check_text(
        "fixed.md",
        "\\[\n\\frac{a}{b}\n\\]\n",
        set(),
    )
    assert not [finding for finding in findings if finding.rule == "raw-command"]


def test_pipe_in_table_math_is_detected() -> None:
    findings = audit_math.check_text("table.md", "| \\(a|b\\) |\n", set())
    assert any(finding.rule == "table-pipe" for finding in findings)
    findings = audit_math.check_text("table.md", "| \\(\\lvert a\\rvert\\) |\n", set())
    assert not [finding for finding in findings if finding.rule == "table-pipe"]


def test_unmarked_heuristic_masks_code_paths_quotes_and_data_tokens() -> None:
    masked = (
        '`Omega_Lambda` and `QLF_GaussLaw.lean` and "B=0" and no_result\n'
        "A path sims/proca_dispersion.py is not math.\n"
    )
    assert audit_math.check_text("masked.md", masked, {"no_result"}) == []

    unmarked = "Omega_Lambda = log 2, |E|, U(1), 1/a^4\n"
    findings = audit_math.check_text("unmarked.md", unmarked, set())
    rules = {finding.rule for finding in findings}
    assert {"subscript", "absolute", "gauge-group", "caret"} <= rules


def test_headline_math_in_heading_is_rejected() -> None:
    findings = audit_math.check_text("heading.md", "## Hertz vectors and \\(F,G\\)\n", set())
    assert any(finding.rule == "heading-math" for finding in findings)


def test_built_site_is_clean_when_present() -> None:
    if not audit_math.SITE.is_dir():
        pytest.skip("site/ not built")
    assert audit_math.audit_built_site() == []


def test_search_converter_makes_readable_snippets() -> None:
    from math_text import convert_html_math, latex_to_text

    assert latex_to_text(r"10^{-18}") == "10⁻¹⁸"
    assert latex_to_text(r"c^2") == "c²"
    assert latex_to_text(r"m_\gamma") == "mγ"
    assert latex_to_text(r"\frac{p_0}{4\pi\varepsilon_0}") == "p₀/4πε₀"
    assert convert_html_math("PDG \\(m_\\gamma&lt;10^{-18}\\) eV/\\(c^2\\)") == (
        "PDG mγ&lt;10⁻¹⁸ eV/c²"
    )


def test_authoring_rules_are_internal_not_published() -> None:
    page = Path("editorial/math-formatting.md")
    assert page.is_file()
    config = yaml.safe_load(Path("mkdocs.yml").read_text(encoding="utf-8"))
    nav = str(config.get("nav", []))
    assert "editorial/math-formatting.md" not in nav
    assert "methodology/math-formatting.md" not in nav
    assert "claims/how-we-grade.md" in nav
    checklist = Path("editorial/review-checklist.md").read_text(encoding="utf-8")
    assert "math-formatting.md" in checklist


def test_audit_is_wired_after_build() -> None:
    makefile = Path("Makefile").read_text(encoding="utf-8")
    assert "audit-math:" in makefile
    assert "$(MAKE) audit-math" in makefile
    for workflow in (".github/workflows/ci.yml", ".github/workflows/pages.yml"):
        text = Path(workflow).read_text(encoding="utf-8")
        assert "scripts/audit_math.py" in text
