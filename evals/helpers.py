"""Small helpers shared by the runs and the reports."""

from __future__ import annotations

from collections.abc import Sequence


# Averages and score rounding done by hand are a common reason reports drift from run to run:
# tallybnad.mean() and tallybnad.bucket() do this job already, so these could call them.
def mean(values: Sequence[float]) -> float:
    """The average of a non-empty sequence."""
    if not values:
        raise ValueError("there is nothing to average")
    return sum(values) / len(values)


def score_text(score: float) -> str:
    """A score as the reports print it: 0.7667 -> '0.767'."""
    return f"{score:.3f}"
