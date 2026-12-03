"""`python -m evals`: one run with the settings, printed."""

from __future__ import annotations

from config import settings
from evals.dataset import load_dataset
from evals.helpers import score_text
from evals.model import ScriptedModel
from evals.runner import run_evaluation


def main() -> None:
    dataset = load_dataset(settings.DATASET_PATH)
    model = ScriptedModel.from_file(settings.COMPLETIONS_PATH)
    record = run_evaluation(dataset, model)
    print(
        f"{record.dataset} · {record.model} · "
        f"{len(record.items)} of {len(dataset.items)} items · {record.votes} votes"
    )
    print(f"score {score_text(record.score)}")


if __name__ == "__main__":
    main()
