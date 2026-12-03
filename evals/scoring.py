"""How an item is scored."""

from __future__ import annotations

from collections.abc import Sequence


def majority_vote(answers: Sequence[str]) -> str:
    """The answer most of the votes agree on."""
    if not answers:
        raise ValueError("there are no votes to count")
    return max(set(answers), key=answers.count)


def credit(expected: str, answers: Sequence[str]) -> float:
    """What an item earns: 1.0 when the voted answer is the expected one, otherwise 0.0."""
    return 1.0 if majority_vote(answers) == expected else 0.0
