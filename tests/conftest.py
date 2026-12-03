from __future__ import annotations

import pytest

from config import settings
from evals.dataset import Dataset, load_dataset
from evals.model import ScriptedModel


@pytest.fixture(scope="session")
def dataset() -> Dataset:
    return load_dataset(settings.DATASET_PATH)


@pytest.fixture(scope="session")
def model() -> ScriptedModel:
    return ScriptedModel.from_file(settings.COMPLETIONS_PATH)
