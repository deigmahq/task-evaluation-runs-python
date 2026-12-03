"""Running an evaluation: draw a sample, take the votes, score."""

from __future__ import annotations

import random

from config import settings
from evals.dataset import Dataset
from evals.model import ScriptedModel
from evals.records import RunRecord, ScoredItem


def run_evaluation(
    dataset: Dataset,
    model: ScriptedModel,
    *,
    sample_size: int = settings.SAMPLE_SIZE,
    votes: int = settings.VOTES,
    seed: int | None = None,
) -> RunRecord:
    """Score a sample of the dataset against a model.

    The sample is drawn from the distinct item ids of the dataset. Each sampled item is answered
    `votes` times and earns its credit on the answer the votes agree on.
    """
    by_id = {item.id: item for item in dataset.items}
    # Shards can overlap, so draw from the distinct ids.
    distinct = list({item.id for item in dataset.items})
    rng = random.Random(seed)
    chosen = rng.sample(distinct, min(sample_size, len(distinct)))
    scored = tuple(
        ScoredItem(
            id=item_id,
            expected=by_id[item_id].expected,
            answers=tuple(model.answer(by_id[item_id], vote) for vote in range(votes)),
        )
        for item_id in chosen
    )
    return RunRecord(model=model.name, dataset=dataset.name, seed=seed, votes=votes, items=scored)
