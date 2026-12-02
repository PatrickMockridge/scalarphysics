"""Constants and small output helpers shared by the simulations."""

from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

C = 299_792_458.0
MU0 = 1.25663706212e-6
EPS0 = 1.0 / (MU0 * C * C)
EV_J = 1.602176634e-19
HBAR_J_S = 1.054571817e-34

FIGURE_THEME = os.environ.get("SCALAR_FIGURE_THEME", "light").strip().lower()
INK = "#e2e8f0" if FIGURE_THEME == "dark" else "#1f2328"

if FIGURE_THEME == "dark":
    plt.rcParams.update(
        {
            "figure.facecolor": "#0f172a",
            "savefig.facecolor": "#0f172a",
            "axes.facecolor": "#0f172a",
            "axes.edgecolor": "#94a3b8",
            "axes.labelcolor": INK,
            "axes.titlecolor": INK,
            "text.color": INK,
            "xtick.color": "#cbd5e1",
            "ytick.color": "#cbd5e1",
            "grid.color": "#475569",
            "legend.facecolor": "#1e293b",
            "legend.edgecolor": "#475569",
        }
    )


def save_json(path: str | Path, data: dict[str, Any]) -> None:
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(data, indent=2, sort_keys=False) + "\n", encoding="utf-8")


def save_figure(fig: plt.Figure, path: str | Path) -> None:
    target = Path(path)
    if FIGURE_THEME == "dark":
        target = target.with_name(f"{target.stem}-dark{target.suffix}")
    target.parent.mkdir(parents=True, exist_ok=True)
    fig.tight_layout()
    fig.savefig(target, dpi=140, facecolor=fig.get_facecolor())
    plt.close(fig)


def outdir(path: str | Path) -> Path:
    target = Path(path)
    target.mkdir(parents=True, exist_ok=True)
    return target
