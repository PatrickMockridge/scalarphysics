#!/usr/bin/env python3
"""Load the pinned Quantum Logical Framework contract and shared vocabularies.

The QLF checkout is a git submodule at a reviewed commit. This adapter is the
only bridge between the two repositories: it verifies the pin and the shared
evidence vocabularies, and exposes QLF's kill-condition validator. Scalar
claim records must never be passed to QLF's Lean-shaped claim-record
validator; that would fabricate Lean provenance.
"""

from __future__ import annotations

import hashlib
import importlib.util
import json
import os
import re
import subprocess
from dataclasses import dataclass
from pathlib import Path
from types import ModuleType

import yaml

ROOT = Path(__file__).resolve().parents[1]
CONTRACT_PATH = ROOT / "claims" / "qlf-contract.yml"
DEFAULT_QLF_ROOT = ROOT / "vendor" / "quantum-logical-framework"
ANCHOR_RE = re.compile(r"#print axioms\s+([A-Za-z_][A-Za-z_0-9.']*)\s*$", re.MULTILINE)
DECLARATION_RE = re.compile(
    r"(?m)^\s*(?:theorem|lemma|def|abbrev|instance|structure|inductive)\s+"
)
NEXT_DECLARATION_RE = re.compile(
    r"(?m)^\s*(?:theorem|lemma|def|abbrev|instance|structure|inductive|end)\b"
)


class QLFContractError(RuntimeError):
    """The pinned QLF checkout or its shared vocabulary is not usable."""


@dataclass(frozen=True)
class AnchorInfo:
    """Whether an anchor is declared in a file and whether it is definitional."""

    present: bool
    is_rfl: bool


def load_contract() -> dict:
    """Return the parsed contract file."""
    if not CONTRACT_PATH.is_file():
        raise QLFContractError(f"missing contract file: {CONTRACT_PATH}")
    data = yaml.safe_load(CONTRACT_PATH.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise QLFContractError(f"{CONTRACT_PATH}: expected a mapping")
    return data


def qlf_root() -> Path:
    """Return the QLF checkout path, allowing a local override for development."""
    override = os.environ.get("QLF_ROOT")
    return Path(override).expanduser().resolve() if override else DEFAULT_QLF_ROOT.resolve()


def _git(root: Path, *args: str) -> str:
    result = subprocess.run(
        ["git", "-C", str(root), *args],
        check=False,
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        raise QLFContractError(
            f"git {' '.join(args)} failed in {root}: {result.stderr.strip()}"
        )
    return result.stdout.strip()


def require_submodule() -> Path:
    """Verify the pinned QLF checkout is present, clean, and licensed."""
    contract = load_contract()
    root = qlf_root()
    marker = root / ".git"
    if not root.is_dir() or not marker.exists():
        raise QLFContractError(
            f"QLF checkout not found at {root}. Run: git submodule update --init --recursive"
        )
    expected = contract["commit"]
    actual = _git(root, "rev-parse", "HEAD")
    if actual != expected:
        raise QLFContractError(
            f"QLF HEAD is {actual}, expected {expected}. "
            "Review the pin change before updating the contract."
        )
    dirty = _git(root, "status", "--porcelain")
    if dirty:
        raise QLFContractError(
            f"QLF checkout is dirty; the donor must be an unmodified pin:\n{dirty}"
        )
    license_path = root / contract["license_file"]
    if not license_path.is_file():
        raise QLFContractError(f"missing QLF license file: {license_path}")
    license_text = license_path.read_text(encoding="utf-8")
    if contract["license"] not in license_text:
        raise QLFContractError(
            f"QLF license file does not contain {contract['license']!r}"
        )
    validator = root / contract["validator_path"]
    if not validator.is_file():
        raise QLFContractError(f"missing QLF validator: {validator}")
    return root


def load_validator() -> ModuleType:
    """Import QLF's claim-record validator without touching sys.path."""
    root = require_submodule()
    contract = load_contract()
    path = root / contract["validator_path"]
    spec = importlib.util.spec_from_file_location("qlf_validate_claim_records", path)
    if spec is None or spec.loader is None:
        raise QLFContractError(f"cannot load QLF validator: {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _canonical(values: object) -> str:
    if isinstance(values, dict):
        lines = []
        for key, value in sorted(values.items()):
            rendered = sorted(value) if isinstance(value, set) else value
            lines.append(f"{key}={rendered}")
        return "\n".join(lines)
    if isinstance(values, (set, list, tuple)):
        return "\n".join(sorted(values))
    raise QLFContractError(f"unsupported vocabulary type: {type(values).__name__}")


def _fingerprint(values: object) -> str:
    return hashlib.sha256(_canonical(values).encode("utf-8")).hexdigest()


def load_shared_constants() -> dict[str, object]:
    """Return QLF vocabularies after checking their reviewed fingerprints."""
    module = load_validator()
    contract = load_contract()
    expected = contract["enum_fingerprints"]
    constants: dict[str, object] = {}
    for name in contract["required_constants"]:
        if not hasattr(module, name):
            raise QLFContractError(f"QLF validator lost required constant {name}")
        value = getattr(module, name)
        actual = _fingerprint(value)
        if actual != expected.get(name):
            raise QLFContractError(
                f"QLF vocabulary drifted: {name} fingerprint {actual}, "
                f"expected {expected.get(name)}"
            )
        constants[name] = value
    return constants


def audit_anchors() -> set[str]:
    """Return the anchors currently reviewed in QLF's axiom-audit file."""
    contract = load_contract()
    root = qlf_root()
    path = root / contract["audit_file"]
    if not path.is_file():
        raise QLFContractError(f"missing QLF audit file: {path}")
    return set(ANCHOR_RE.findall(path.read_text(encoding="utf-8")))


def baseline_anchors() -> set[str]:
    """Return the anchors in QLF's exact-footprint baseline."""
    contract = load_contract()
    root = qlf_root()
    path = root / contract["baseline_file"]
    if not path.is_file():
        raise QLFContractError(f"missing QLF footprint baseline: {path}")
    data = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(data, dict):
        return set(data)
    if isinstance(data, list):
        return set(data)
    raise QLFContractError(f"{path}: expected a JSON object or list of anchors")


def _declaration_namespace(text: str, position: int) -> str:
    """Return the last namespace declared before a declaration, if any."""
    prefixes = [
        match.group(1)
        for match in re.finditer(
            r"(?m)^\s*namespace\s+([A-Za-z_][A-Za-z_0-9.']*)", text
        )
        if match.start() < position
    ]
    return prefixes[-1] if prefixes else ""


def resolve_anchor(module_path: str, anchor: str) -> AnchorInfo:
    """Check that a qualified anchor is declared in the named QLF Lean file."""
    root = qlf_root()
    path = root / module_path
    if not path.is_file():
        raise QLFContractError(f"QLF module not found: {module_path}")
    text = path.read_text(encoding="utf-8")
    final = anchor.split(".")[-1]
    declaration = re.search(
        DECLARATION_RE.pattern + re.escape(final) + r"\b", text
    )
    if declaration is None:
        return AnchorInfo(present=False, is_rfl=False)

    namespace = _declaration_namespace(text, declaration.start())
    full_name = f"{namespace}.{final}" if namespace else final
    present = anchor == full_name or anchor in text
    if not present:
        return AnchorInfo(present=False, is_rfl=False)

    rest = text[declaration.end() :]
    next_declaration = NEXT_DECLARATION_RE.search(rest)
    body = rest[: next_declaration.start()] if next_declaration else rest
    is_rfl = re.search(r":=\s*rfl\b", body) is not None
    return AnchorInfo(present=True, is_rfl=is_rfl)


def validate_kill_conditions(data: dict) -> None:
    """Run QLF's native test-ledger validator on a generated scalar ledger."""
    module = load_validator()
    module.validate_kill_conditions(data, Path("claims/generated/qlf-kill-conditions.json"))


def main() -> int:
    try:
        root = require_submodule()
        constants = load_shared_constants()
    except QLFContractError as exc:
        print(f"FAIL: {exc}")
        return 1
    print(f"QLF pin: {root}")
    print(f"Shared vocabularies: {len(constants)}")
    print(f"Audit anchors: {len(audit_anchors())}")
    print(f"Baseline anchors: {len(baseline_anchors())}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
