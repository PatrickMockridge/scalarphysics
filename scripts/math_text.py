#!/usr/bin/env python3
"""Convert TeX to readable plain text for MkDocs search snippets.

This module is deliberately search-only. It never renders page content; the
page uses self-hosted MathJax. The converter exists because the search index
is built from pre-JavaScript HTML and otherwise shows raw \\( ... \\) in
results.
"""

from __future__ import annotations

import html
import json
import re
from pathlib import Path

CODE_RE = re.compile(r"(<code\b[^>]*>.*?</code>|<pre\b[^>]*>.*?</pre>)", re.I | re.S)
MATH_RE = re.compile(r"\\\((.*?)\\\)|\\\[(.*?)\\\]", re.S)
FRAC_RE = re.compile(r"\\frac\{([^{}]*)\}\{([^{}]*)\}")
SQRT_RE = re.compile(r"\\sqrt\{([^{}]*)\}")
WRAPPER_RE = re.compile(
    r"\\(?:mathrm|mathbf|mathit|mathsf|mathtt|mathcal|mathbb|mathfrak|"
    r"boldsymbol|text|operatorname|hat|tilde|overline|underline|bar|vec|dot|ddot)"
    r"\{([^{}]*)\}"
)
SCRIPT_BLOCK_RE = re.compile(r"([_^])\{([^{}]*)\}")
SCRIPT_SINGLE_RE = re.compile(r"([_^])([^\s{}])")
SPACING_RE = re.compile(r"\\(?:left|right|bigl|bigr|Bigl|Bigr|bigg|Bigg|displaystyle|textstyle|limits|nonumber)[.]?")
TAG_RE = re.compile(r"\\(?:tag|label|ref|color|require|phantom)\{[^{}]*\}")
COMMAND_RE = re.compile(r"\\([A-Za-z]+)")

GREEK = {
    "alpha": "α",
    "beta": "β",
    "gamma": "γ",
    "Gamma": "Γ",
    "delta": "δ",
    "Delta": "Δ",
    "epsilon": "ε",
    "varepsilon": "ε",
    "zeta": "ζ",
    "eta": "η",
    "theta": "θ",
    "Theta": "Θ",
    "iota": "ι",
    "kappa": "κ",
    "lambda": "λ",
    "Lambda": "Λ",
    "mu": "μ",
    "nu": "ν",
    "xi": "ξ",
    "Xi": "Ξ",
    "pi": "π",
    "Pi": "Π",
    "rho": "ρ",
    "sigma": "σ",
    "Sigma": "Σ",
    "tau": "τ",
    "upsilon": "υ",
    "phi": "φ",
    "Phi": "Φ",
    "chi": "χ",
    "psi": "ψ",
    "Psi": "Ψ",
    "omega": "ω",
    "Omega": "Ω",
}

FUNCTIONS = {
    "log": "log",
    "ln": "ln",
    "sin": "sin",
    "cos": "cos",
    "tan": "tan",
    "exp": "exp",
    "max": "max",
    "min": "min",
    "lim": "lim",
    "det": "det",
}

SYMBOLS = {
    "pm": "±",
    "mp": "∓",
    "times": "×",
    "cdot": "·",
    "div": "÷",
    "approx": "≈",
    "sim": "∼",
    "simeq": "≃",
    "le": "≤",
    "leq": "≤",
    "ge": "≥",
    "geq": "≥",
    "neq": "≠",
    "to": "→",
    "rightarrow": "→",
    "leftarrow": "←",
    "leftrightarrow": "↔",
    "infty": "∞",
    "partial": "∂",
    "nabla": "∇",
    "Box": "□",
    "hbar": "ℏ",
    "ell": "ℓ",
    "parallel": "∥",
    "perp": "⊥",
    "propto": "∝",
    "sum": "∑",
    "prod": "∏",
    "int": "∫",
    "lvert": "|",
    "rvert": "|",
    "vert": "|",
    "mid": "|",
    "lVert": "‖",
    "rVert": "‖",
    "quad": " ",
    "qquad": " ",
    "rm": "",
}

SUPERSCRIPT = str.maketrans(
    "0123456789+-=()nix",
    "⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁼⁽⁾ⁿⁱˣ",
)
SUBSCRIPT = str.maketrans(
    "0123456789+-=()",
    "₀₁₂₃₄₅₆₇₈₉₊₋₌₍₎",
)


def _strip_delimiters(tex: str) -> str:
    text = tex.strip()
    if text.startswith("\\(") and text.endswith("\\)"):
        return text[2:-2]
    if text.startswith("\\[") and text.endswith("\\]"):
        return text[2:-2]
    if text.startswith("$$") and text.endswith("$$"):
        return text[2:-2]
    return text


def _script(content: str, superscript: bool) -> str:
    table = SUPERSCRIPT if superscript else SUBSCRIPT
    if content and all(ord(char) in table for char in content):
        return content.translate(table)
    return content


def latex_to_text(tex: str) -> str:
    """Return a search-friendly plain-text approximation of a TeX fragment."""
    text = _strip_delimiters(tex)

    # Wrappers first, so fractions and scripts can see their contents.
    for _ in range(2):
        text = WRAPPER_RE.sub(r"\1", text)

    text = SPACING_RE.sub("", text)
    text = TAG_RE.sub("", text)
    text = re.sub(r"\\begin\{[^{}]*\}|\\end\{[^{}]*\}", " ", text)
    text = FRAC_RE.sub(r"\1/\2", text)
    text = SQRT_RE.sub(r"√(\1)", text)

    text = text.replace("\\\\", " ")
    text = text.replace("\\ ", " ")
    text = text.replace("\\,", " ")
    text = text.replace("\\;", " ")
    text = text.replace("\\!", "")
    text = text.replace("\\:", " ")
    text = text.replace("\\%", "%")
    text = text.replace("\\_", "_")
    text = text.replace("\\&", "&")
    text = text.replace("\\#", "#")
    text = text.replace("&", " ")
    text = text.replace("~", " ")

    def replace_command(match: re.Match[str]) -> str:
        name = match.group(1)
        return GREEK.get(name, SYMBOLS.get(name, FUNCTIONS.get(name, "")))

    text = COMMAND_RE.sub(replace_command, text)

    text = SCRIPT_BLOCK_RE.sub(
        lambda match: _script(match.group(2), match.group(1) == "^"), text
    )
    text = SCRIPT_SINGLE_RE.sub(
        lambda match: _script(match.group(2), match.group(1) == "^"), text
    )

    text = text.replace("{", "").replace("}", "")
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def _convert_math(match: re.Match[str]) -> str:
    content = match.group(1) if match.group(1) is not None else match.group(2)
    converted = latex_to_text(html.unescape(content))
    return html.escape(converted, quote=False)


def convert_html_math(fragment: str) -> str:
    """Convert math in an HTML fragment, preserving code and pre blocks."""
    parts = CODE_RE.split(fragment)
    for index in range(0, len(parts), 2):
        parts[index] = MATH_RE.sub(_convert_math, parts[index])
    return "".join(parts)


def convert_title(title: str) -> str:
    """Convert math in a plain-text search title."""
    return html.escape(latex_to_text(html.unescape(title)), quote=False)


def process_search_index(path: Path) -> tuple[int, int]:
    """Rewrite a MkDocs search index in place. Return (docs changed, replacements)."""
    if not path.is_file():
        return (0, 0)
    data = json.loads(path.read_text(encoding="utf-8"))
    docs = data.get("docs", [])
    changed = 0
    replacements = 0
    for doc in docs:
        before_title = doc.get("title", "")
        before_text = doc.get("text", "")
        after_title = convert_title(before_title)
        after_text = convert_html_math(before_text)
        if after_title != before_title or after_text != before_text:
            changed += 1
        replacements += before_title.count("\\(") + before_title.count("\\[")
        replacements += before_text.count("\\(") + before_text.count("\\[")
        doc["title"] = after_title
        doc["text"] = after_text
    path.write_text(
        json.dumps(data, ensure_ascii=False, separators=(",", ":")),
        encoding="utf-8",
    )
    return (changed, replacements)
