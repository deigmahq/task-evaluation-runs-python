import pytest

from config import settings
from evals.dataset import Item
from evals.model import ScriptedModel, completion_request

ITEM = Item(id="t001", text="I was charged twice.", expected="billing")


def test_a_scripted_model_replays_its_completions_in_order():
    model = ScriptedModel("m", {"t001": ["billing", "shipping", "billing"]})
    assert [model.answer(ITEM, vote) for vote in range(3)] == ["billing", "shipping", "billing"]
    assert model.answer(ITEM, 0) == "billing"


def test_a_vote_past_the_recorded_completions_is_an_error():
    model = ScriptedModel("m", {"t001": ["billing"]})
    with pytest.raises(IndexError):
        model.answer(ITEM, 1)


def test_the_recorded_model_has_five_completions_for_every_item(dataset, model):
    assert model.name == "triage-small-2026-10"
    for item in dataset.items:
        assert len([model.answer(item, vote) for vote in range(5)]) == 5


def test_the_request_to_the_provider_carries_the_credentials():
    request = completion_request("triage-small-2026-10", ITEM)
    assert request["method"] == "POST"
    assert str(request["url"]).startswith(settings.MODEL_PROVIDER_URL)
    assert request["headers"] == {
        "Authorization": f"Bearer {settings.MODEL_PROVIDER_KEY}",
        "Content-Type": "application/json",
    }
    assert request["body"] == {
        "model": "triage-small-2026-10",
        "prompt": "I was charged twice.",
        "max_tokens": 4,
    }
