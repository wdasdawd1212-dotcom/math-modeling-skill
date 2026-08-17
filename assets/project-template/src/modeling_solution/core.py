"""Small, testable modeling primitives."""

from __future__ import annotations

import math
from collections.abc import Sequence


def validate_dimensions(rows: int, columns: int) -> None:
    """Reject empty datasets before a pipeline produces misleading artifacts."""
    if rows <= 0:
        raise ValueError("dataset has no rows")
    if columns <= 0:
        raise ValueError("dataset has no columns")


def rmse(actual: Sequence[float], predicted: Sequence[float]) -> float:
    """Compute root mean squared error with strict shape and emptiness checks."""
    if len(actual) != len(predicted):
        raise ValueError("actual and predicted lengths differ")
    if not actual:
        raise ValueError("cannot score empty sequences")
    squared_error = sum((float(a) - float(p)) ** 2 for a, p in zip(actual, predicted))
    return math.sqrt(squared_error / len(actual))
