#!/usr/bin/env python3
"""Profile one tabular dataset and emit a machine-readable JSON audit."""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import sys
from pathlib import Path
from typing import Any

try:
    import numpy as np
    import pandas as pd
except ImportError as exc:  # pragma: no cover - exercised only in minimal environments
    print(
        "ERROR: pandas and numpy are required. Install with: "
        "python -m pip install pandas numpy openpyxl xlrd pyarrow",
        file=sys.stderr,
    )
    raise SystemExit(3) from exc


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--target", help="Optional prediction target")
    parser.add_argument("--time", help="Optional time column")
    parser.add_argument("--top", type=int, default=5, help="Top values per column")
    return parser.parse_args()


def file_hash(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def load_frame(path: Path) -> "pd.DataFrame":
    suffix = path.suffix.lower()
    if suffix in {".csv", ".tsv"}:
        sep = "\t" if suffix == ".tsv" else ","
        try:
            return pd.read_csv(path, sep=sep, encoding="utf-8-sig")
        except UnicodeDecodeError:
            return pd.read_csv(path, sep=sep, encoding="gb18030")
    if suffix in {".xlsx", ".xls"}:
        return pd.read_excel(path)
    if suffix == ".jsonl":
        return pd.read_json(path, lines=True)
    if suffix == ".json":
        return pd.read_json(path)
    if suffix in {".parquet", ".pq"}:
        return pd.read_parquet(path)
    raise ValueError(f"Unsupported format: {suffix or '<no extension>'}")


def scalar(value: Any) -> Any:
    if value is None:
        return None
    if isinstance(value, (np.integer,)):
        return int(value)
    if isinstance(value, (np.floating, float)):
        return None if not math.isfinite(float(value)) else float(value)
    if isinstance(value, (np.bool_, bool)):
        return bool(value)
    if isinstance(value, (pd.Timestamp,)):
        return value.isoformat()
    return str(value)


def numeric_summary(series: "pd.Series") -> dict[str, Any]:
    clean = pd.to_numeric(series, errors="coerce").dropna()
    if clean.empty:
        return {}
    quantiles = clean.quantile([0, 0.25, 0.5, 0.75, 1])
    return {
        "min": scalar(quantiles.loc[0.0]),
        "q1": scalar(quantiles.loc[0.25]),
        "median": scalar(quantiles.loc[0.5]),
        "q3": scalar(quantiles.loc[0.75]),
        "max": scalar(quantiles.loc[1.0]),
        "mean": scalar(clean.mean()),
        "std": scalar(clean.std()),
        "zero_count": int((clean == 0).sum()),
    }


def column_profile(name: str, series: "pd.Series", rows: int, top: int) -> dict[str, Any]:
    missing = int(series.isna().sum())
    unique = int(series.nunique(dropna=True))
    counts = series.dropna().astype(str).value_counts().head(max(top, 0))
    result: dict[str, Any] = {
        "name": name,
        "dtype": str(series.dtype),
        "non_null": int(series.notna().sum()),
        "missing": missing,
        "missing_pct": round((missing / rows * 100) if rows else 0.0, 4),
        "unique": unique,
        "is_constant": unique <= 1,
        "is_possible_id": bool(rows and unique == rows),
        "top_values": [{"value": key, "count": int(value)} for key, value in counts.items()],
    }
    if pd.api.types.is_numeric_dtype(series):
        result["numeric"] = numeric_summary(series)
    return result


def correlation_flags(frame: "pd.DataFrame", target: str | None) -> list[dict[str, Any]]:
    numeric = frame.select_dtypes(include="number")
    if target is None or target not in numeric.columns or len(numeric.columns) < 2:
        return []
    correlations = numeric.corr(numeric_only=True)[target].drop(labels=[target]).dropna()
    flags = []
    for name, value in correlations.abs().sort_values(ascending=False).items():
        if abs(float(value)) >= 0.95:
            flags.append(
                {
                    "column": str(name),
                    "correlation_with_target": scalar(numeric[name].corr(numeric[target])),
                    "reason": "very high correlation; inspect timing, definition, and duplication",
                }
            )
    return flags


def time_summary(frame: "pd.DataFrame", column: str | None) -> dict[str, Any] | None:
    if column is None:
        return None
    if column not in frame.columns:
        raise ValueError(f"Time column not found: {column}")
    parsed = pd.to_datetime(frame[column], errors="coerce")
    valid = parsed.dropna()
    return {
        "column": column,
        "parse_failures": int(parsed.isna().sum() - frame[column].isna().sum()),
        "min": scalar(valid.min()) if not valid.empty else None,
        "max": scalar(valid.max()) if not valid.empty else None,
        "is_monotonic_increasing": bool(valid.is_monotonic_increasing),
        "duplicate_timestamps": int(valid.duplicated().sum()),
    }


def main() -> int:
    args = parse_args()
    source = args.input.expanduser().resolve()
    if not source.is_file():
        print(f"ERROR: input file not found: {source}", file=sys.stderr)
        return 2

    try:
        frame = load_frame(source)
        if args.target and args.target not in frame.columns:
            raise ValueError(f"Target column not found: {args.target}")
        report = {
            "source": str(source),
            "sha256": file_hash(source),
            "rows": int(len(frame)),
            "columns": int(len(frame.columns)),
            "duplicate_rows": int(frame.duplicated().sum()),
            "memory_bytes": int(frame.memory_usage(deep=True).sum()),
            "column_profiles": [
                column_profile(str(name), frame[name], len(frame), args.top) for name in frame.columns
            ],
            "target": args.target,
            "target_leakage_candidates": correlation_flags(frame, args.target),
            "time": time_summary(frame, args.time),
        }
    except (ValueError, ImportError, OSError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    payload = json.dumps(report, ensure_ascii=False, indent=2)
    if args.output:
        destination = args.output.expanduser().resolve()
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(payload + "\n", encoding="utf-8")
        print(f"Wrote data profile: {destination}")
    else:
        print(payload)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
