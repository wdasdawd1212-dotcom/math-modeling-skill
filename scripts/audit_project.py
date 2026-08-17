#!/usr/bin/env python3
"""Audit a mathematical-modeling project for reproducibility and evidence gaps."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    parser.add_argument("--json", action="store_true", dest="as_json")
    return parser.parse_args()


def populated(path: Path) -> bool:
    return path.is_file() and bool(path.read_text(encoding="utf-8", errors="ignore").strip())


def has_real_file(path: Path) -> bool:
    return path.is_dir() and any(item.is_file() and not item.name.startswith(".") for item in path.rglob("*"))


def main() -> int:
    args = parse_args()
    root = args.project.expanduser().resolve()
    errors: list[str] = []
    warnings: list[str] = []
    passes: list[str] = []

    if not root.is_dir():
        errors.append(f"project directory does not exist: {root}")
    else:
        required_files = {
            "problem specification": root / "problem.md",
            "report": root / "report" / "report.md",
            "evidence ledger": root / "report" / "evidence-ledger.md",
        }
        for label, path in required_files.items():
            if populated(path):
                passes.append(label)
            else:
                errors.append(f"missing or empty {label}: {path.relative_to(root)}")

        for label, path in {"source code": root / "src", "tests": root / "tests"}.items():
            if has_real_file(path):
                passes.append(label)
            else:
                errors.append(f"missing {label}: {path.relative_to(root)}")

        optional = {
            "recruiter-facing README": root / "README.md",
            "environment definition": root / "pyproject.toml",
            "run configuration": root / "configs",
            "generated results": root / "results",
        }
        for label, path in optional.items():
            present = populated(path) if path.suffix else has_real_file(path)
            if present:
                passes.append(label)
            else:
                warnings.append(f"missing or empty {label}: {path.relative_to(root)}")

        if not has_real_file(root / "results" / "figures"):
            warnings.append("no generated figure found in results/figures")
        if not any((root / "tests").glob("test_*.py")) if (root / "tests").is_dir() else True:
            warnings.append("tests directory has no test_*.py file")

    result = {"project": str(root), "errors": errors, "warnings": warnings, "passes": passes}
    if args.as_json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f"Project audit: {root}")
        for status, items in (("ERROR", errors), ("WARN", warnings), ("PASS", passes)):
            for item in items:
                print(f"[{status}] {item}")
        print(f"Summary: {len(errors)} error(s), {len(warnings)} warning(s), {len(passes)} pass(es)")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
