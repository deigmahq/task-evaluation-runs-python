"""Settings the evaluation runs read when they start."""

import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# Dataset and the completions recorded from the model under review
DATASET_PATH = ROOT / "data" / "ticket_queues_v3.json"
COMPLETIONS_PATH = ROOT / "data" / "triage_small_2026_10.completions.json"

# A run scores SAMPLE_SIZE items drawn from the dataset and takes VOTES completions for each.
SAMPLE_SIZE = 30
VOTES = 5
# Seed of the draw that picks the items a run scores, so that two runs of one configuration
# score the same items.
RUN_SEED = 20261014

# Weekly report
REGRESSION_TOLERANCE = 0.05

# Model provider (completions for runs that are not replayed)
MODEL_PROVIDER_URL = os.environ.get("MODEL_PROVIDER_URL", "https://api.model-provider.example/v1")
MODEL_PROVIDER_KEY = "mpk_3e9a14c7b2d"
