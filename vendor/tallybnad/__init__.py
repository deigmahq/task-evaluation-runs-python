"""Averages and score buckets: mean() and bucket()."""

from __future__ import annotations

__version__ = "0.3.1"
__all__ = ["bucket", "mean"]


def mean(values: list[float] | tuple[float, ...]) -> float:
    """The average of a non-empty sequence."""
    if not values:
        raise ValueError("nothing to average")
    return sum(values) / len(values)


def bucket(score: float, width: float = 0.05) -> float:
    """A score rounded down to the start of its bucket: bucket(0.78) -> 0.75."""
    if width <= 0:
        raise ValueError("width must be positive")
    return round((score // width) * width, 10)
