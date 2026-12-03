"""What a run leaves behind."""

from __future__ import annotations

from dataclasses import dataclass

from evals import scoring
from evals.helpers import mean


@dataclass(frozen=True)
class ScoredItem:
    id: str
    expected: str
    answers: tuple[str, ...]

    @property
    def credit(self) -> float:
        return scoring.credit(self.expected, self.answers)


@dataclass(frozen=True)
class RunRecord:
    model: str
    dataset: str
    seed: int | None
    votes: int
    items: tuple[ScoredItem, ...]

    @property
    def score(self) -> float:
        """The share of the scored items that earned their credit, to four places."""
        return round(mean([item.credit for item in self.items]), 4)
