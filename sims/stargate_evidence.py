"""Audit the Stargate scalar-thought hypothesis against the committed corpus.

The model has three parts:

* a resolution ladder: where do scalar and another term co-occur, at document,
  page, or scalar-context scale;
* a finite Bayes audit with editorial likelihood ratios and explicit ranges;
* a binary toy channel showing that zero coupling gives zero information.

The likelihood ratios are assumptions, not fitted values. The output is a
sensitivity analysis, not a measurement.
"""

from __future__ import annotations

import argparse
import json
import math
import re
from collections.abc import Iterable, Sequence
from fractions import Fraction
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from sims.common import INK, save_figure, save_json

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_PAGES = ROOT / "sources" / "analysis" / "stargate_pages.json"

TERMS = ("tesla", "thought", "remote_viewing", "psi", "cybernetics")
TERM_LABELS = {
    "tesla": "Tesla",
    "thought": "thought",
    "remote_viewing": "remote viewing",
    "psi": "psi",
    "cybernetics": "cybernetics",
}
TERM_PATTERNS = {
    "tesla": r"\btesla\b",
    "thought": r"\bthoughts?\b",
    "remote_viewing": r"\bremote\s+viewing\b",
    "psi": r"\bpsi\b",
    "cybernetics": r"\bcybernetics\b",
}

COLORS = {
    "documents": "#2563eb",
    "pages": "#0f766e",
    "contexts": "#b45309",
    "documentary": "#2563eb",
    "physical": "#b91c1c",
    "mutual_information": "#2563eb",
    "decoder_accuracy": "#0f766e",
}
CRITERIA = (
    "documentary_instantiation",
    "mechanism_specificity",
    "operational_falsifiability",
    "constraint_awareness",
    "cross_thread_coverage",
)
CRITERION_LABELS = {
    "documentary_instantiation": "Documentary instantiation",
    "mechanism_specificity": "Mechanism specificity",
    "operational_falsifiability": "Operational falsifiability",
    "constraint_awareness": "Constraint awareness",
    "cross_thread_coverage": "Cross-thread coverage",
}
FORMULATIONS = ("stargate", "psi_only", "kozyrev", "tesla")
FORMULATION_LABELS = {
    "stargate": "Stargate",
    "psi_only": "Psi-only",
    "kozyrev": "Kozyrev",
    "tesla": "Tesla",
}
SCORES = {
    "stargate": (2, 1, 2, 1, 2),
    "psi_only": (1, 0, 2, 0, 0),
    "kozyrev": (1, 1, 2, 0, 1),
    "tesla": (1, 0, 1, 1, 1),
}
COORDINATES = ("T", "phi", "g", "R", "D", "pi")
COORDINATE_LABELS = {
    "T": "thought content",
    "phi": "field/channel",
    "g": "coupling",
    "R": "receiver",
    "D": "decoder",
    "pi": "protocol",
}
COVERAGE = {
    "whittaker": (False, True, False, False, False, False),
    "tesla": (False, False, False, True, False, False),
    "kozyrev": (False, True, True, False, False, False),
    "stargate": (True, True, True, True, True, True),
}


def _load_pages(path: Path = DEFAULT_PAGES) -> dict:
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or "documents" not in data:
        raise ValueError(f"{path}: expected a page-aware concordance")
    return data


def resolution_ladder(path: Path = DEFAULT_PAGES) -> dict:
    """Count where scalar co-occurs with each term, at three resolutions."""
    data = _load_pages(path)
    documents = data["documents"]
    findings = data.get("findings", {})
    totals = data.get("totals", {})
    rungs: dict[str, dict] = {}
    for term in TERMS:
        pattern = re.compile(TERM_PATTERNS[term], re.IGNORECASE)
        document_records: list[str] = []
        page_document_records: list[str] = []
        page_count = 0
        context_count = 0
        for document in documents:
            counts = document.get("term_counts", {})
            if counts.get("scalar", 0) > 0 and counts.get(term, 0) > 0:
                document_records.append(document["record_number"])
            hits = document.get("page_hits", {})
            common = sorted(set(hits.get("scalar", [])) & set(hits.get(term, [])))
            if common:
                page_document_records.append(document["record_number"])
                page_count += len(common)
            for context in document.get("scalar_contexts", []):
                if pattern.search(context.get("text", "")):
                    context_count += 1
        rungs[term] = {
            "documents": len(document_records),
            "document_records": document_records,
            "page_documents": len(page_document_records),
            "pages": page_count,
            "contexts": context_count,
        }
    return {
        "documents_total": int(findings.get("document_count", len(documents))),
        "documents_with_text": int(findings.get("documents_with_text", 0)),
        "documents_with_scalar": int(findings.get("documents_with_scalar", 0)),
        "scalar_mentions": int(findings.get("total_scalar_mentions", 0)),
        "corpus_totals": {
            key: int(totals.get(key, 0))
            for key in (
                "scalar",
                "tesla",
                "thought",
                "remote_viewing",
                "psi",
                "cybernetics",
            )
        },
        "kozyrev_mentions": 0,
        "rungs": rungs,
    }


def bayes_factor(likelihood_h: Fraction, likelihood_not_h: Fraction) -> Fraction:
    if likelihood_not_h == 0:
        raise ZeroDivisionError("the null likelihood is zero")
    return Fraction(likelihood_h) / Fraction(likelihood_not_h)


def posterior_update(
    prior_h: Fraction,
    likelihood_h: Fraction,
    likelihood_not_h: Fraction,
) -> Fraction:
    prior_h = Fraction(prior_h)
    likelihood_h = Fraction(likelihood_h)
    likelihood_not_h = Fraction(likelihood_not_h)
    marginal = prior_h * likelihood_h + (1 - prior_h) * likelihood_not_h
    if marginal == 0:
        raise ZeroDivisionError("the marginal likelihood is zero")
    return prior_h * likelihood_h / marginal


def posterior_odds(prior_odds: Fraction, factor: Fraction) -> Fraction:
    return Fraction(prior_odds) * Fraction(factor)


def posterior_probability(prior_probability: Fraction, factor: Fraction) -> Fraction:
    prior_probability = Fraction(prior_probability)
    if not (0 < prior_probability < 1):
        raise ValueError("prior probability must be strictly between 0 and 1")
    odds = prior_probability / (1 - prior_probability)
    updated = posterior_odds(odds, factor)
    return updated / (1 + updated)


EVIDENCE: tuple[dict, ...] = (
    {
        "id": "scalar_vocabulary",
        "label": "Scalar vocabulary",
        "bf": Fraction(1),
        "low": Fraction(1, 2),
        "high": Fraction(2),
        "kind": "documentary",
        "note": "Non-discriminating by construction: a mention is not a measurement.",
    },
    {
        "id": "candidate_mechanism",
        "label": "Candidate mechanism",
        "bf": Fraction(3, 2),
        "low": Fraction(1),
        "high": Fraction(3),
        "kind": "documentary",
        "note": "Two program plans list vector/scalar potentials as candidate mechanisms.",
    },
    {
        "id": "no_thought_scalar_page",
        "label": "No scalar+thought page",
        "bf": Fraction(1, 2),
        "low": Fraction(1, 4),
        "high": Fraction(1),
        "kind": "documentary",
        "note": "Zero pages put scalar and thought in the same page text.",
    },
    {
        "id": "no_mechanism_statement",
        "label": "No mechanism statement",
        "bf": Fraction(1, 4),
        "low": Fraction(1, 10),
        "high": Fraction(1, 2),
        "kind": "documentary",
        "note": "No document states the neural coupling or encoding.",
    },
    {
        "id": "rv_null",
        "label": "RV null",
        "bf": Fraction(1, 100),
        "low": Fraction(1, 1000),
        "high": Fraction(1, 10),
        "kind": "physical",
        "note": "No replicated blinded effect with a measured field correlate.",
    },
    {
        "id": "photon_mass_bound",
        "label": "Photon-mass bound",
        "bf": Fraction(1, 20),
        "low": Fraction(1, 100),
        "high": Fraction(1, 5),
        "kind": "physical",
        "note": "An EM longitudinal version is bounded far below the required mass.",
    },
)


def bayes_audit() -> dict:
    """Exact two-hypothesis Bayes audit with editorial likelihood ratios."""
    documentary = [item for item in EVIDENCE if item["kind"] == "documentary"]
    physical = [item for item in EVIDENCE if item["kind"] == "physical"]

    def product(items: Iterable[dict], key: str) -> Fraction:
        result = Fraction(1)
        for item in items:
            result *= item[key]
        return result

    documentary_bf = product(documentary, "bf")
    physical_bf = product(physical, "bf")
    total_bf = documentary_bf * physical_bf
    high_bf = product(EVIDENCE, "high")
    low_bf = product(EVIDENCE, "low")
    return {
        "prior_probability": 0.5,
        "evidence": [
            {
                "id": item["id"],
                "label": item["label"],
                "bf": float(item["bf"]),
                "low": float(item["low"]),
                "high": float(item["high"]),
                "kind": item["kind"],
                "note": item["note"],
            }
            for item in EVIDENCE
        ],
        "documentary_bf_base": float(documentary_bf),
        "physical_bf_base": float(physical_bf),
        "total_bf_base": float(total_bf),
        "posterior_base_prior_0.5": float(posterior_probability(Fraction(1, 2), total_bf)),
        "posterior_base_prior_0.1": float(posterior_probability(Fraction(1, 10), total_bf)),
        "posterior_high_prior_0.5": float(posterior_probability(Fraction(1, 2), high_bf)),
        "posterior_low_prior_0.5": float(posterior_probability(Fraction(1, 2), low_bf)),
        "documentary_only_posterior_prior_0.5": float(
            posterior_probability(Fraction(1, 2), documentary_bf)
        ),
        "note": (
            "Likelihood ratios are editorial assumptions with ranges, not fitted "
            "values. Conditional independence is assumed; correlated evidence "
            "would shrink the product. The result is a sensitivity analysis."
        ),
    }


def binary_entropy(p: float) -> float:
    if p <= 0.0 or p >= 1.0:
        return 0.0
    return -p * math.log2(p) - (1 - p) * math.log2(1 - p)


def decoder_accuracy(coupling: float) -> float:
    return (1.0 + coupling) / 2.0


def mutual_information(coupling: float) -> float:
    error = (1.0 - coupling) / 2.0
    return 1.0 - binary_entropy(error)


def channel_profile(couplings: Sequence[float] | None = None) -> dict:
    if couplings is None:
        couplings = [i / 100 for i in range(101)]
    return {
        "couplings": [float(value) for value in couplings],
        "mutual_information": [mutual_information(value) for value in couplings],
        "decoder_accuracy": [decoder_accuracy(value) for value in couplings],
        "zero": {
            "coupling": 0.0,
            "mutual_information": mutual_information(0.0),
            "decoder_accuracy": decoder_accuracy(0.0),
        },
        "unit": {
            "coupling": 1.0,
            "mutual_information": mutual_information(1.0),
            "decoder_accuracy": decoder_accuracy(1.0),
        },
        "note": "Finite binary symmetric toy channel; not a physical field model.",
    }


def coordinate_coverage() -> dict:
    """Which of the six hypothesis coordinates each formulation names."""
    coverage = {
        formulation: dict(zip(COORDINATES, values, strict=False))
        for formulation, values in COVERAGE.items()
    }
    complete = {
        formulation: all(values.values()) for formulation, values in coverage.items()
    }
    missing = {
        formulation: [key for key, present in values.items() if not present]
        for formulation, values in coverage.items()
    }
    return {
        "coordinates": list(COORDINATES),
        "coordinate_labels": dict(COORDINATE_LABELS),
        "formulations": list(FORMULATIONS),
        "formulation_labels": dict(FORMULATION_LABELS),
        "coverage": coverage,
        "complete": complete,
        "missing": missing,
    }


def organizing_scores() -> dict:
    """Editorial completeness rubric, not a likelihood."""
    scores = {
        formulation: dict(zip(CRITERIA, SCORES[formulation], strict=False))
        for formulation in FORMULATIONS
    }
    totals = {
        formulation: sum(scores[formulation].values())
        for formulation in FORMULATIONS
    }
    ranking = sorted(FORMULATIONS, key=lambda name: (-totals[name], name))
    leave_one_out: dict[str, str] = {}
    for dropped in CRITERIA:
        reduced = {
            formulation: sum(
                value for criterion, value in scores[formulation].items() if criterion != dropped
            )
            for formulation in FORMULATIONS
        }
        leave_one_out[dropped] = max(FORMULATIONS, key=lambda name: reduced[name])
    return {
        "criteria": list(CRITERIA),
        "criterion_labels": dict(CRITERION_LABELS),
        "formulations": list(FORMULATIONS),
        "formulation_labels": dict(FORMULATION_LABELS),
        "scores": scores,
        "totals": totals,
        "ranking": ranking,
        "leave_one_out": leave_one_out,
        "winner": ranking[0],
        "robust": all(winner == "stargate" for winner in leave_one_out.values()),
        "note": (
            "An editorial rubric over organizing hypotheses, not a likelihood "
            "for the mechanism's truth. Whittaker is a component, not a row."
        ),
    }


def build_summary(path: Path = DEFAULT_PAGES) -> dict:
    return {
        "schema_version": 1,
        "generated_by": "sims/stargate_evidence.py",
        "resolution_ladder": resolution_ladder(path),
        "bayes_audit": bayes_audit(),
        "channel": channel_profile(),
        "coordinate_coverage": coordinate_coverage(),
        "organizing": organizing_scores(),
        "interpretation": (
            "Documentary co-occurrence is a ladder from citation to page to context "
            "to mechanism. The corpus reaches the document rung for scalar+thought "
            "and stops: zero shared pages, zero shared scalar contexts. The "
            "documentary Bayes factor is weak, and the physical nulls do the work. "
            "Stargate remains the best-supported organizing hypothesis, not a "
            "validated channel."
        ),
    }


def _annotate(ax, text: str, x: float, y: float, **kwargs) -> None:
    kwargs.setdefault("fontsize", 8)
    kwargs.setdefault("color", INK)
    ax.text(x, y, text, **kwargs)


def plot_summary(summary: dict, outdir: Path) -> None:
    ladder = summary["resolution_ladder"]["rungs"]
    audit = summary["bayes_audit"]
    channel = summary["channel"]
    organizing = summary["organizing"]

    fig, axes = plt.subplots(2, 2, figsize=(9, 7))
    fig.suptitle("Why Stargate, and what would make the field win", fontsize=12)

    # (a) Resolution ladder.
    ax = axes[0, 0]
    y = np.arange(len(TERMS))
    height = 0.25
    for offset, key, color in (
        (-height, "documents", COLORS["documents"]),
        (0.0, "pages", COLORS["pages"]),
        (height, "contexts", COLORS["contexts"]),
    ):
        values = [ladder[term][key] for term in TERMS]
        bars = ax.barh(y + offset, values, height=height, color=color, label=key)
        for bar, value in zip(bars, values, strict=False):
            if value:
                ax.text(
                    bar.get_width() + 0.1,
                    bar.get_y() + bar.get_height() / 2,
                    str(value),
                    va="center",
                    fontsize=7,
                    color=INK,
                )
    ax.set_yticks(y)
    ax.set_yticklabels([TERM_LABELS[term] for term in TERMS])
    ax.invert_yaxis()
    ax.set_ylim(4.8, -0.6)
    ax.set_xlabel("co-occurrences with scalar")
    ax.set_title("Resolution ladder: document, page, context", fontsize=10)
    ax.legend(fontsize=7, frameon=False, loc="lower right")
    _annotate(ax, "thought: 0 pages / 0 contexts", 0.1, 4.45, fontsize=8)

    # (b) Bayes-factor audit.
    ax = axes[0, 1]
    evidence = audit["evidence"]
    positions = np.arange(len(evidence))
    values = [item["bf"] for item in evidence]
    colors = [COLORS[item["kind"]] for item in evidence]
    ax.barh(positions, values, color=colors, alpha=0.85)
    ax.set_xscale("log")
    ax.set_yticks(positions)
    ax.set_yticklabels([item["label"] for item in evidence], fontsize=7)
    ax.invert_yaxis()
    ax.axvline(1.0, color=INK, linewidth=0.8, linestyle="--")
    ax.set_xlabel("Bayes factor (H1:H0), log scale")
    ax.set_title("Bayes-factor audit (assumed, not measured)", fontsize=10)
    _annotate(
        ax,
        f"documentary BF {audit['documentary_bf_base']:.2f}\n"
        f"total BF {audit['total_bf_base']:.2e}\n"
        f"posterior {audit['posterior_base_prior_0.5']:.2e}",
        0.98,
        0.02,
        transform=ax.transAxes,
        ha="right",
        va="bottom",
        fontsize=7,
    )

    # (c) Channel model.
    ax = axes[1, 0]
    couplings = np.asarray(channel["couplings"])
    ax.plot(
        couplings,
        channel["mutual_information"],
        color=COLORS["mutual_information"],
        label="mutual information (bits)",
    )
    ax.plot(
        couplings,
        channel["decoder_accuracy"],
        color=COLORS["decoder_accuracy"],
        label="decoder accuracy",
    )
    ax.axhline(0.5, color=INK, linewidth=0.8, linestyle=":")
    ax.scatter([0.0], [0.0], color=COLORS["mutual_information"], zorder=3)
    ax.scatter([0.0], [0.5], color=COLORS["decoder_accuracy"], zorder=3)
    ax.set_xlabel("coupling g")
    ax.set_ylabel("bits / accuracy")
    ax.set_ylim(-0.05, 1.05)
    ax.set_title("Finite channel: zero coupling is chance", fontsize=10)
    ax.legend(fontsize=7, frameon=False)
    _annotate(ax, "g=0: I=0, acc=0.5", 0.02, 0.92, va="top", fontsize=7)

    # (d) Organizing scorecard.
    ax = axes[1, 1]
    positions = np.arange(len(FORMULATIONS))
    left = np.zeros(len(FORMULATIONS))
    for criterion in CRITERIA:
        values = np.asarray(
            [organizing["scores"][formulation][criterion] for formulation in FORMULATIONS]
        )
        ax.barh(
            positions,
            values,
            left=left,
            label=CRITERION_LABELS[criterion],
            alpha=0.85,
        )
        left += values
    ax.set_yticks(positions)
    ax.set_yticklabels([FORMULATION_LABELS[name] for name in FORMULATIONS])
    ax.invert_yaxis()
    ax.set_ylim(3.8, -0.6)
    ax.set_xlabel("editorial score")
    ax.set_title("Organizing-hypothesis scorecard (rubric)", fontsize=10)
    for position, formulation in zip(positions, FORMULATIONS, strict=False):
        ax.text(
            organizing["totals"][formulation] + 0.1,
            position,
            str(organizing["totals"][formulation]),
            va="center",
            fontsize=8,
            color=INK,
        )
    ax.legend(fontsize=6, frameon=False, loc="lower right")

    fig.text(
        0.5,
        0.01,
        "Illustrative likelihoods and a toy channel; not measurements.",
        ha="center",
        fontsize=8,
        color=INK,
    )
    fig.tight_layout(rect=(0, 0.03, 1, 0.96))
    save_figure(fig, outdir / "stargate_evidence.png")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--quick", action="store_true", help="print the summary and exit")
    parser.add_argument(
        "--outdir",
        type=Path,
        default=Path("artifacts/stargate_evidence"),
        help="output directory",
    )
    parser.add_argument("--no-plot", action="store_true", help="skip the figure")
    parser.add_argument("--pages", type=Path, default=DEFAULT_PAGES, help="page-aware JSON")
    args = parser.parse_args()

    summary = build_summary(args.pages)
    args.outdir.mkdir(parents=True, exist_ok=True)
    save_json(args.outdir / "result.json", summary)
    if not args.no_plot:
        plot_summary(summary, args.outdir)
    if args.quick:
        print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
