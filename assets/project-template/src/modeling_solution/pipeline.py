"""Minimal executable entry point; replace the placeholder audit with the chosen model."""

from __future__ import annotations

import argparse
import hashlib
import json
import platform
from datetime import datetime, timezone
from pathlib import Path

from .core import validate_dimensions


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=Path("results/run_metadata.json"))
    parser.add_argument("--config", type=Path, default=Path("configs/base.json"))
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    import pandas as pd

    frame = pd.read_csv(args.input)
    validate_dimensions(*frame.shape)
    config = json.loads(args.config.read_text(encoding="utf-8"))
    artifact = {
        "status": "data-audit-only",
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
        "input": str(args.input.resolve()),
        "input_sha256": sha256(args.input),
        "rows": int(frame.shape[0]),
        "columns": int(frame.shape[1]),
        "duplicate_rows": int(frame.duplicated().sum()),
        "seed": config.get("seed"),
        "python": platform.python_version(),
        "pandas": pd.__version__,
        "note": "TODO: replace this audit-only run with the validated modeling pipeline",
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(artifact, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
