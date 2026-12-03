#!/usr/bin/env python3
"""Static audit for math formatting, MathJax delivery, and search snippets.

The audit is deliberately independent of a browser so it can gate CI. It checks
the Markdown sources, the generated crosswalk, the built HTML, and the search
index. A separate local Playwright check can verify runtime typesetting.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from dataclasses import dataclass
from html.parser import HTMLParser
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
if str(ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(ROOT / "scripts"))

import render_claim_matrix  # noqa: E402

DOCS = ROOT / "docs"
MKDOCS = ROOT / "mkdocs.yml"
SITE = ROOT / "site"
MATHJAX_DIR = DOCS / "assets" / "vendor" / "mathjax"
MATHJAX_JS = MATHJAX_DIR / "tex-svg-full.js"
MATHJAX_LICENSE = MATHJAX_DIR / "LICENSE"
MATHJAX_README = MATHJAX_DIR / "README.txt"
MATHJAX_CONFIG = DOCS / "assets" / "js" / "mathjax-config.js"
MATH_CSS = DOCS / "assets" / "css" / "math.css"
HOOK = ROOT / "scripts" / "mkdocs_hooks.py"

MATHJAX_VERSION = "3.2.2"
MATHJAX_SHA256 = "a4354ff94fd868aea0cc6eaaa79a57fda0588646fc46ee3700a349ee0a11cbe6"
MATHJAX_LICENSE_SHA256 = "cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30"
MATHJAX_MIN_BYTES = 1_500_000
MATHJAX_MAX_BYTES = 3_000_000


@dataclass(frozen=True)
class Finding:
    path: str
    line: int | None
    rule: str
    message: str

    def __str__(self) -> str:
        location = self.path if self.line is None else f"{self.path}:{self.line}"
        return f"FAIL: {location}: [{self.rule}] {self.message}"


MATH_ANY_RE = re.compile(r"\\\[.*?\\\]|\\\(.*?\\\)", re.S)
MATH_SPAN_RE = re.compile(r"\\\[(.*?)\\\]|\\\((.*?)\\\)", re.S)
FENCE_RE = re.compile(r"(?ms)^(`{3,}|~{3,})[^\n]*\n.*?^\1[ \t]*$")
INLINE_CODE_RE = re.compile(r"(`+)(?:(?!\1).)*?\1", re.S)
HTML_COMMENT_RE = re.compile(r"<!--.*?-->", re.S)
LINK_RE = re.compile(r"!?\[([^\]]*)\]\([^)]*\)")
URL_RE = re.compile(r"https?://\S+")
PATH_RE = re.compile(
    r"(?<![\w])[\w./-]+\.(?:md|lean|json|ya?ml|py|mjs|css|html|tex|png|jpe?g|svg)(?![\w])"
)
QUOTED_RE = re.compile(r'"[^"\n]*"')
HTML_TAG_RE = re.compile(r"<[^>]+>")

HEADING_MATH_RE = re.compile(r"(?m)^#{1,6}[ \t]+.*(?:\\\(|\\\[|\$\$)")
ADJACENT_DISPLAY_RE = re.compile(r"\\\][ \t]*\n[ \t]*\\\[")
DISPLAY_FOLLOWED_BY_TEXT_RE = re.compile(r"\\\][ \t]*\n(?![ \t]*\n)(?!\\\[)(?P<text>[^\s])")
DISPLAY_PRECEDED_BY_TEXT_RE = re.compile(r"(?m)^(?P<text>[^\s\\>][^\n]*)\n[ \t]*\\\[")

CARET_RE = re.compile(r"\^")
ABS_RE = re.compile(r"\|[A-Za-z][A-Za-z0-9_]*\|")
GROUP_RE = re.compile(r"\b(?:U|SU|SO|Sp)\(\d+\)")
TILDE_RE = re.compile(r"\b[A-Za-z]*tilde\b")
LOG_RE = re.compile(r"\blog\s+\d")
ASSIGNMENT_RE = re.compile(r"(?<![<>!=])\b[A-Za-z]\s*=\s*[A-Za-z0-9]")
SUBSCRIPT_RE = re.compile(r"(?<!\w)[^\W\d_]+_[^\W\d_]+(?!\w)")
RAW_COMMAND_RE = re.compile(r"\\[A-Za-z]+|\\[\(\)\[\]]|\$\$")

REMOTE_MATHJAX_RE = re.compile(
    r"(?:cdn\.jsdelivr\.net|cdn\.mathjax\.org|unpkg\.com).*mathjax", re.I
)


def _blank(match: re.Match[str]) -> str:
    return re.sub(r"[^\n]", " ", match.group(0))


def mask_code(text: str) -> str:
    """Blank fenced/inline code and HTML comments, preserving newlines."""
    for pattern in (FENCE_RE, INLINE_CODE_RE, HTML_COMMENT_RE):
        text = pattern.sub(_blank, text)
    return text


def mask_for_heuristics(text: str) -> str:
    """Blank everything that should not trigger an unmarked-math finding."""
    text = mask_code(text)
    for pattern in (MATH_ANY_RE, LINK_RE, URL_RE, PATH_RE, HTML_TAG_RE, QUOTED_RE):
        text = pattern.sub(_blank, text)
    return text


def _line(text: str, position: int) -> int:
    return text.count("\n", 0, position) + 1


def _find_duplicates(findings: list[Finding]) -> list[Finding]:
    seen: set[tuple[str, int | None, str]] = set()
    result: list[Finding] = []
    for finding in findings:
        key = (finding.path, finding.line, finding.rule)
        if key in seen:
            continue
        seen.add(key)
        result.append(finding)
    return result


def _find_math_spans(text: str) -> list[tuple[int, str, str]]:
    """Return (position, display-or-inline, body) for spans outside code."""
    masked = mask_code(text)
    spans: list[tuple[int, str, str]] = []
    for match in MATH_SPAN_RE.finditer(masked):
        body = match.group(1) if match.group(1) is not None else match.group(2)
        spans.append((match.start(), "display" if match.group(1) is not None else "inline", body))
    return spans


def _check_delimiters(path: str, text: str) -> list[Finding]:
    findings: list[Finding] = []
    masked = mask_code(text)
    stack: list[tuple[str, int]] = []
    for match in re.finditer(r"\\[\(\)\[\]]", masked):
        token = match.group(0)
        line = _line(masked, match.start())
        if token in {"\\(", "\\["}:
            stack.append((token, line))
        else:
            expected = {"\\)": "\\(", "\\]": "\\["}[token]
            if not stack or stack[-1][0] != expected:
                findings.append(Finding(path, line, "delimiter", f"unmatched {token}"))
            else:
                stack.pop()
    for token, line in stack:
        findings.append(Finding(path, line, "delimiter", f"unclosed {token}"))
    for match in re.finditer(r"\$\$", masked):
        findings.append(
            Finding(path, _line(masked, match.start()), "dollar-math", "$$ is not supported")
        )
    for start, _kind, body in _find_math_spans(text):
        if not body.strip():
            findings.append(Finding(path, _line(text, start), "empty-math", "empty math span"))
    return findings


def _check_math_body(path: str, text: str, start: int, kind: str, body: str) -> list[Finding]:
    findings: list[Finding] = []
    line = _line(text, start)
    if kind == "display":
        original_line = text.splitlines()[line - 1] if line - 1 < len(text.splitlines()) else ""
        if original_line.lstrip().startswith("|"):
            findings.append(Finding(path, line, "table-display", "display math inside a table row"))

    brace_stack: list[int] = []
    for index, char in enumerate(body):
        if char == "{" and (index == 0 or body[index - 1] != "\\"):
            brace_stack.append(index)
        elif char == "}" and (index == 0 or body[index - 1] != "\\"):
            if not brace_stack:
                findings.append(Finding(path, line, "brace", "unmatched }"))
            else:
                brace_stack.pop()
    if brace_stack:
        findings.append(Finding(path, line, "brace", "unclosed {"))

    env_stack: list[str] = []
    for match in re.finditer(r"\\(begin|end)\{([^{}]+)\}", body):
        kind, name = match.group(1), match.group(2)
        if kind == "begin":
            env_stack.append(name)
        elif not env_stack or env_stack[-1] != name:
            findings.append(Finding(path, line, "environment", f"unmatched \\end{{{name}}}"))
        else:
            env_stack.pop()
    if env_stack:
        findings.append(Finding(path, line, "environment", f"unclosed \\begin{{{env_stack[-1]}}}"))

    left = len(re.findall(r"\\left\b", body))
    right = len(re.findall(r"\\right\b", body))
    if left != right:
        findings.append(Finding(path, line, "left-right", f"{left} \\left vs {right} \\right"))

    original_line = text.splitlines()[line - 1] if line - 1 < len(text.splitlines()) else ""
    if original_line.lstrip().startswith("|") and "|" in body:
        findings.append(
            Finding(path, line, "table-pipe", "raw | inside table math; use \\lvert/\\rvert")
        )
    return findings


def _check_display_layout(path: str, text: str) -> list[Finding]:
    findings: list[Finding] = []
    masked = mask_code(text)
    for match in ADJACENT_DISPLAY_RE.finditer(masked):
        findings.append(
            Finding(
                path,
                _line(masked, match.start()),
                "display-layout",
                "adjacent display blocks need a blank line",
            )
        )
    for match in DISPLAY_FOLLOWED_BY_TEXT_RE.finditer(masked):
        findings.append(
            Finding(
                path,
                _line(masked, match.start()),
                "display-layout",
                "display block followed by prose without a blank line",
            )
        )
    for match in DISPLAY_PRECEDED_BY_TEXT_RE.finditer(masked):
        findings.append(
            Finding(
                path,
                _line(masked, match.start()),
                "display-layout",
                "display block not isolated by a blank line",
            )
        )
    for match in HEADING_MATH_RE.finditer(masked):
        findings.append(
            Finding(
                path,
                _line(masked, match.start()),
                "heading-math",
                "math in a heading leaks raw delimiters into the TOC",
            )
        )
    return findings


def _data_tokens() -> set[str]:
    tokens: set[str] = set()
    token_re = re.compile(r"^[a-z][a-z0-9]*(?:_[a-z0-9]+)+$")

    def walk(value: object) -> None:
        if isinstance(value, dict):
            for item in value.values():
                walk(item)
        elif isinstance(value, list):
            for item in value:
                walk(item)
        elif isinstance(value, str) and token_re.fullmatch(value):
            tokens.add(value)

    for path in [ROOT / "claims" / "qlf-crosswalk.yml", ROOT / "claims" / "qlf-contract.yml"]:
        walk(yaml.safe_load(path.read_text(encoding="utf-8")))
    patent_index = DOCS / "tesla" / "patent-index.md"
    if patent_index.is_file():
        for line in patent_index.read_text(encoding="utf-8").splitlines():
            if not line.lstrip().startswith("|"):
                continue
            for cell in line.split("|"):
                value = cell.strip().strip("`")
                if token_re.fullmatch(value):
                    tokens.add(value)
    return tokens


def _check_unmarked(path: str, text: str, data_tokens: set[str]) -> list[Finding]:
    findings: list[Finding] = []
    masked = mask_for_heuristics(text)
    original_lines = text.splitlines()
    rules = [
        ("caret", CARET_RE, "unmarked power/caret"),
        ("absolute", ABS_RE, "unmarked absolute-value notation"),
        ("gauge-group", GROUP_RE, "unmarked group notation"),
        ("tilde", TILDE_RE, "unmarked tilde token"),
        ("log", LOG_RE, "unmarked logarithm"),
        ("assignment", ASSIGNMENT_RE, "unmarked equation-like assignment"),
    ]
    for number, line in enumerate(masked.splitlines(), start=1):
        stripped = line.strip()
        original = original_lines[number - 1] if number - 1 < len(original_lines) else ""
        if not stripped or original.lstrip().startswith("<"):
            continue
        if "math-audit: allow" in stripped:
            continue
        for rule, pattern, message in rules:
            if pattern.search(line):
                findings.append(Finding(path, number, rule, message + f": {stripped[:120]}"))
        for match in SUBSCRIPT_RE.finditer(line):
            token = match.group(0)
            if token in data_tokens:
                continue
            findings.append(
                Finding(path, number, "subscript", f"unmarked subscript-like token: {token}")
            )
        if RAW_COMMAND_RE.search(line):
            findings.append(
                Finding(path, number, "raw-command", f"raw LaTeX command: {stripped[:120]}")
            )
    return findings


def check_text(path: str, text: str, data_tokens: set[str]) -> list[Finding]:
    findings: list[Finding] = []
    findings.extend(_check_delimiters(path, text))
    for start, kind, body in _find_math_spans(text):
        findings.extend(_check_math_body(path, text, start, kind, body))
    findings.extend(_check_display_layout(path, text))
    findings.extend(_check_unmarked(path, text, data_tokens))
    return _find_duplicates(findings)


def audit_sources() -> list[Finding]:
    data_tokens = _data_tokens()
    findings: list[Finding] = []
    for path in sorted(DOCS.rglob("*.md")):
        relative = path.relative_to(ROOT).as_posix()
        if relative.startswith("docs/assets/vendor/"):
            continue
        findings.extend(check_text(relative, path.read_text(encoding="utf-8"), data_tokens))
    return findings


def audit_generated() -> list[Finding]:
    data_tokens = _data_tokens()
    findings: list[Finding] = []
    crosswalk = render_claim_matrix._load(render_claim_matrix.CROSSWALK_PATH)
    page = render_claim_matrix.crosswalk_page(crosswalk)
    findings.extend(check_text("claims/qlf-crosswalk.yml (rendered)", page, data_tokens))
    ledgers = render_claim_matrix.load_ledgers()
    for name, content in (
        ("taxonomy.matrix", render_claim_matrix.taxonomy_matrix(ledgers)),
        ("essay.0004.matrix", render_claim_matrix.essay_matrix(ledgers)),
        ("maxwell.index.table", render_claim_matrix.maxwell_table(ledgers)),
    ):
        findings.extend(check_text(f"generated:{name}", content, data_tokens))
    return findings


def _load_config() -> dict:
    data = yaml.safe_load(MKDOCS.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError("mkdocs.yml: expected a mapping")
    return data


def _js_entries(config: dict) -> list[str]:
    entries: list[str] = []
    for item in config.get("extra_javascript", []):
        if isinstance(item, str):
            entries.append(item)
        elif isinstance(item, dict) and item.get("path"):
            entries.append(item["path"])
    return entries


def _nav_strings(value: object) -> list[str]:
    strings: list[str] = []
    if isinstance(value, dict):
        for key, item in value.items():
            strings.append(str(key))
            strings.extend(_nav_strings(item))
    elif isinstance(value, list):
        for item in value:
            strings.extend(_nav_strings(item))
    elif isinstance(value, str):
        strings.append(value)
    return strings


def audit_config() -> list[Finding]:
    findings: list[Finding] = []
    config = _load_config()
    extensions = config.get("markdown_extensions", [])
    arithmatex = None
    for item in extensions:
        if isinstance(item, dict) and "pymdownx.arithmatex" in item:
            arithmatex = item["pymdownx.arithmatex"]
    if arithmatex is None or not (
        isinstance(arithmatex, dict) and arithmatex.get("generic") is True
    ):
        findings.append(
            Finding("mkdocs.yml", None, "config", "pymdownx.arithmatex generic mode is missing")
        )

    entries = _js_entries(config)
    config_index = (
        entries.index("assets/js/mathjax-config.js")
        if "assets/js/mathjax-config.js" in entries
        else -1
    )
    vendor_index = (
        entries.index("assets/vendor/mathjax/tex-svg-full.js")
        if "assets/vendor/mathjax/tex-svg-full.js" in entries
        else -1
    )
    if config_index < 0:
        findings.append(
            Finding("mkdocs.yml", None, "config", "mathjax-config.js is not in extra_javascript")
        )
    if vendor_index < 0:
        findings.append(
            Finding("mkdocs.yml", None, "config", "local MathJax bundle is not in extra_javascript")
        )
    if config_index >= 0 and vendor_index >= 0 and config_index > vendor_index:
        findings.append(
            Finding("mkdocs.yml", None, "config", "mathjax-config.js must load before MathJax")
        )
    for entry in entries:
        if REMOTE_MATHJAX_RE.search(entry):
            findings.append(Finding("mkdocs.yml", None, "config", f"remote MathJax URL: {entry}"))
    if "assets/css/math.css" not in config.get("extra_css", []):
        findings.append(
            Finding("mkdocs.yml", None, "config", "assets/css/math.css is not in extra_css")
        )
    hooks = config.get("hooks", [])
    if "scripts/mkdocs_hooks.py" not in hooks:
        findings.append(
            Finding("mkdocs.yml", None, "config", "scripts/mkdocs_hooks.py is not in hooks")
        )
    for nav_string in _nav_strings(config.get("nav", [])):
        if re.search(r"\\\(|\\\[|\$\$", nav_string):
            findings.append(
                Finding("mkdocs.yml", None, "nav-math", f"math in nav title: {nav_string}")
            )

    for path in (MATHJAX_CONFIG, MATH_CSS, HOOK):
        if not path.is_file():
            findings.append(Finding(str(path.relative_to(ROOT)), None, "config", "file is missing"))
    if MATHJAX_CONFIG.is_file():
        config_text = MATHJAX_CONFIG.read_text(encoding="utf-8")
        for token in (
            "inlineMath",
            "displayMath",
            "processHtmlClass",
            "arithmatex",
            "document$",
            "typesetPromise",
            "mathjax-fallback",
        ):
            if token not in config_text:
                findings.append(
                    Finding(
                        str(MATHJAX_CONFIG.relative_to(ROOT)), None, "config", f"missing {token}"
                    )
                )
    if MATH_CSS.is_file():
        css = MATH_CSS.read_text(encoding="utf-8")
        for token in ("mjx-container", "mathjax-fallback"):
            if token not in css:
                findings.append(
                    Finding(str(MATH_CSS.relative_to(ROOT)), None, "config", f"missing {token}")
                )
    return findings


def audit_vendor() -> list[Finding]:
    findings: list[Finding] = []
    for path in (MATHJAX_JS, MATHJAX_LICENSE, MATHJAX_README):
        if not path.is_file():
            findings.append(Finding(str(path.relative_to(ROOT)), None, "vendor", "file is missing"))
    if MATHJAX_JS.is_file():
        size = MATHJAX_JS.stat().st_size
        if not (MATHJAX_MIN_BYTES <= size <= MATHJAX_MAX_BYTES):
            findings.append(
                Finding(
                    str(MATHJAX_JS.relative_to(ROOT)), None, "vendor", f"unexpected size {size}"
                )
            )
        digest = hashlib.sha256(MATHJAX_JS.read_bytes()).hexdigest()
        if digest != MATHJAX_SHA256:
            findings.append(
                Finding(
                    str(MATHJAX_JS.relative_to(ROOT)),
                    None,
                    "vendor",
                    f"hash {digest} != {MATHJAX_SHA256}",
                )
            )
    if MATHJAX_LICENSE.is_file():
        license_text = MATHJAX_LICENSE.read_text(encoding="utf-8")
        digest = hashlib.sha256(MATHJAX_LICENSE.read_bytes()).hexdigest()
        if digest != MATHJAX_LICENSE_SHA256:
            findings.append(
                Finding(
                    str(MATHJAX_LICENSE.relative_to(ROOT)), None, "vendor", "license hash mismatch"
                )
            )
        if "Apache License" not in license_text or "Version 2.0" not in license_text:
            findings.append(
                Finding(str(MATHJAX_LICENSE.relative_to(ROOT)), None, "vendor", "not Apache-2.0")
            )
    if MATHJAX_README.is_file():
        readme = MATHJAX_README.read_text(encoding="utf-8")
        for token in (MATHJAX_VERSION, MATHJAX_SHA256, "Apache"):
            if token not in readme:
                findings.append(
                    Finding(
                        str(MATHJAX_README.relative_to(ROOT)), None, "vendor", f"missing {token}"
                    )
                )
    notice = ROOT / "NOTICE.md"
    if notice.is_file() and (
        "MathJax" not in notice.read_text(encoding="utf-8")
        or "Apache-2.0" not in notice.read_text(encoding="utf-8")
    ):
        findings.append(
            Finding("NOTICE.md", None, "vendor", "missing MathJax Apache-2.0 attribution")
        )
    readme = ROOT / "README.md"
    if readme.is_file() and "audit-math" not in readme.read_text(encoding="utf-8"):
        findings.append(Finding("README.md", None, "vendor", "missing audit-math command"))
    return findings


class RawMathParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.stack: list[bool] = []
        self.hits: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        classes = (dict(attrs).get("class") or "").split()
        self.stack.append(
            "arithmatex" in classes or tag in {"code", "pre", "script", "style", "mjx-container"}
        )

    def handle_endtag(self, tag: str) -> None:
        if self.stack:
            self.stack.pop()

    def handle_data(self, data: str) -> None:
        if any(self.stack):
            return
        if RAW_COMMAND_RE.search(data):
            self.hits.append(data.strip()[:200])


def _scan_html(path: Path) -> list[str]:
    parser = RawMathParser()
    parser.feed(path.read_text(encoding="utf-8", errors="ignore"))
    return parser.hits


class ScriptParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.scripts: list[str] = []
        self.styles: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = dict(attrs)
        if tag == "script" and values.get("src"):
            self.scripts.append(values["src"] or "")
        if tag == "link" and values.get("href") and "stylesheet" in (values.get("rel") or ""):
            self.styles.append(values["href"] or "")


def audit_built_site() -> list[Finding]:
    if not SITE.is_dir():
        return [Finding("site", None, "built", "site/ is missing; run mkdocs build first")]
    findings: list[Finding] = []
    html_files = sorted(SITE.rglob("*.html"))
    for path in html_files:
        relative = path.relative_to(ROOT).as_posix()
        for hit in _scan_html(path):
            findings.append(Finding(relative, None, "built-raw", hit))
        parser = ScriptParser()
        parser.feed(path.read_text(encoding="utf-8", errors="ignore"))
        scripts = [src for src in parser.scripts if "mathjax" in src.lower()]
        if any(REMOTE_MATHJAX_RE.search(src) for src in scripts):
            findings.append(Finding(relative, None, "built-config", "remote MathJax URL"))
        config_index = next((i for i, src in enumerate(scripts) if "mathjax-config.js" in src), -1)
        vendor_index = next((i for i, src in enumerate(scripts) if "tex-svg-full.js" in src), -1)
        if config_index < 0 or vendor_index < 0:
            findings.append(
                Finding(relative, None, "built-config", "local MathJax scripts missing")
            )
        elif config_index > vendor_index:
            findings.append(Finding(relative, None, "built-config", "config loads after MathJax"))
        if not any(
            style.endswith("assets/css/math.css") or "/assets/css/math.css" in style
            for style in parser.styles
        ):
            findings.append(Finding(relative, None, "built-config", "math.css stylesheet missing"))

    for asset in (
        SITE / "assets" / "vendor" / "mathjax" / "tex-svg-full.js",
        SITE / "assets" / "js" / "mathjax-config.js",
        SITE / "assets" / "css" / "math.css",
    ):
        if not asset.is_file():
            findings.append(
                Finding(asset.relative_to(ROOT).as_posix(), None, "built-asset", "asset missing")
            )
    built_js = SITE / "assets" / "vendor" / "mathjax" / "tex-svg-full.js"
    if built_js.is_file() and hashlib.sha256(built_js.read_bytes()).hexdigest() != MATHJAX_SHA256:
        findings.append(
            Finding(
                built_js.relative_to(ROOT).as_posix(),
                None,
                "built-asset",
                "built vendor hash mismatch",
            )
        )

    search_index = SITE / "search" / "search_index.json"
    if not search_index.is_file():
        findings.append(
            Finding("site/search/search_index.json", None, "search", "search index missing")
        )
    else:
        data = json.loads(search_index.read_text(encoding="utf-8"))
        for doc in data.get("docs", []):
            location = doc.get("location", "?")
            for field in ("title", "text"):
                value = doc.get(field, "")
                for segment in re.split(
                    r"(<code\b[^>]*>.*?</code>|<pre\b[^>]*>.*?</pre>)", value, flags=re.I | re.S
                ):
                    if re.match(r"<(?:code|pre)\b", segment, re.I):
                        continue
                    for match in RAW_COMMAND_RE.finditer(segment):
                        findings.append(
                            Finding(
                                "site/search/search_index.json",
                                None,
                                "search",
                                f"{location}: {match.group(0)}",
                            )
                        )
                        break
    return findings


def run_checks(include_site: bool = True) -> list[Finding]:
    findings: list[Finding] = []
    findings.extend(audit_config())
    findings.extend(audit_vendor())
    findings.extend(audit_sources())
    findings.extend(audit_generated())
    if include_site:
        findings.extend(audit_built_site())
    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="fail on any finding")
    parser.add_argument(
        "--no-site", action="store_true", help="skip the built-site and search-index checks"
    )
    parser.add_argument("--json", action="store_true", help="emit findings as JSON")
    args = parser.parse_args()
    findings = run_checks(include_site=not args.no_site)
    if args.json:
        print(json.dumps([finding.__dict__ for finding in findings], indent=2))
    else:
        for finding in findings:
            print(finding, file=sys.stderr)
    if findings:
        return 1
    print("OK: math formatting, local MathJax, built HTML, and search index are clean")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
