"""The model under review, as the runs see it."""

from __future__ import annotations

import json
from collections.abc import Mapping, Sequence
from pathlib import Path

from config import settings
from evals.dataset import Item


class ScriptedModel:
    """Replays the completions recorded from one model, so a run needs no provider and the same
    item always gets the same answers."""

    def __init__(self, name: str, completions: Mapping[str, Sequence[str]]) -> None:
        self.name = name
        self._completions = {item_id: tuple(answers) for item_id, answers in completions.items()}

    @classmethod
    def from_file(cls, path: Path | str) -> ScriptedModel:
        document = json.loads(Path(path).read_text(encoding="utf-8"))
        return cls(document["model"], document["completions"])

    def answer(self, item: Item, vote: int) -> str:
        """The `vote`-th recorded completion for the item. Votes count from 0."""
        recorded = self._completions[item.id]
        if not 0 <= vote < len(recorded):
            raise IndexError(f"{item.id} has {len(recorded)} recorded completions, not {vote + 1}")
        return recorded[vote]


def completion_request(model: str, item: Item) -> dict[str, object]:
    """The request that asks the provider for one completion of an item.

    Only describes it; sending is the job runner's work.
    """
    return {
        "method": "POST",
        "url": f"{settings.MODEL_PROVIDER_URL}/completions",
        "headers": {
            "Authorization": f"Bearer {settings.MODEL_PROVIDER_KEY}",
            "Content-Type": "application/json",
        },
        "body": {"model": model, "prompt": item.text, "max_tokens": 4},
    }
