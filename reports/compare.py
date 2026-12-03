"""The weekly model review: this week's run next to a baseline.

A baseline is a past run kept in reports/baselines/ with the raw votes of every item it scored.
Two runs are only worth putting side by side when a score means the same thing in both, so the
comparison scores the baseline's votes again with today's scoring and trusts the baseline only when
that gives back the number it reported at the time. That is how past runs stay comparable without
anyone re-running them: a change in how a score is computed shows up here as a baseline that is
no longer comparable, instead of as a model that got better or worse overnight.

The dashboards read a Comparison through `tallyband`; this module only produces it.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path

from config import settings
from evals.helpers import mean, score_text
from evals.records import RunRecord, ScoredItem

SAME_SCORE = 1e-9


@dataclass(frozen=True)
class Baseline:
    run_id: str
    reported_score: float
    record: RunRecord


@dataclass(frozen=True)
class Comparison:
    baseline_id: str
    comparable: bool
    reported_score: float
    baseline_score: float
    current_score: float
    delta: float | None
    regressions: tuple[str, ...]


def load_baseline(path: Path | str) -> Baseline:
    document = json.loads(Path(path).read_text(encoding="utf-8"))
    record = RunRecord(
        model=document["model"],
        dataset=document["dataset"],
        seed=document["seed"],
        votes=document["votes"],
        items=tuple(
            ScoredItem(id=raw["id"], expected=raw["expected"], answers=tuple(raw["answers"]))
            for raw in document["items"]
        ),
    )
    return Baseline(run_id=document["run_id"], reported_score=document["score"], record=record)


def by_queue(record: RunRecord) -> dict[str, float]:
    """The score of each queue (the label the items are expected to land in)."""
    queues: dict[str, list[float]] = {}
    for item in record.items:
        queues.setdefault(item.expected, []).append(item.credit)
    return {queue: mean(credits) for queue, credits in sorted(queues.items())}


def compare(
    baseline: Baseline,
    current: RunRecord,
    tolerance: float = settings.REGRESSION_TOLERANCE,
) -> Comparison:
    """This run against a baseline: the change in score, and the queues that dropped by more than
    the tolerance. A baseline that no longer scores to what it reported is not compared."""
    rescored = baseline.record.score
    comparable = abs(rescored - baseline.reported_score) < SAME_SCORE
    if not comparable:
        return Comparison(
            baseline_id=baseline.run_id,
            comparable=False,
            reported_score=baseline.reported_score,
            baseline_score=rescored,
            current_score=current.score,
            delta=None,
            regressions=(),
        )
    before, now = by_queue(baseline.record), by_queue(current)
    return Comparison(
        baseline_id=baseline.run_id,
        comparable=True,
        reported_score=baseline.reported_score,
        baseline_score=rescored,
        current_score=current.score,
        delta=round(current.score - rescored, 4),
        regressions=tuple(
            queue for queue, was in before.items() if queue in now and was - now[queue] > tolerance
        ),
    )


def render(comparison: Comparison) -> str:
    """The comparison as the lines the review opens with."""
    lines = [f"baseline {comparison.baseline_id}"]
    if not comparison.comparable:
        lines.append(
            f"not comparable: it scores {score_text(comparison.baseline_score)} today "
            f"and reported {score_text(comparison.reported_score)}"
        )
        return "\n".join(lines) + "\n"
    lines.append(
        f"score {score_text(comparison.current_score)} "
        f"({comparison.delta:+.3f} on {score_text(comparison.baseline_score)})"
    )
    lines.append("down: " + (", ".join(comparison.regressions) or "no queue"))
    return "\n".join(lines) + "\n"
