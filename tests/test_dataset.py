import json

import pytest

from evals.dataset import load_dataset


def test_the_dataset_has_forty_items_in_four_queues(dataset):
    assert dataset.name == "ticket-queues-v3"
    assert len(dataset.items) == 40
    assert len({item.id for item in dataset.items}) == 40
    queues = {item.expected for item in dataset.items}
    assert queues == {"billing", "shipping", "account", "product"}


def test_shards_are_read_in_file_order(tmp_path):
    first, second = tmp_path / "a.json", tmp_path / "b.json"
    one = {"id": "x1", "text": "a", "expected": "p"}
    first.write_text(json.dumps({"name": "d", "items": [one]}))
    second.write_text(
        json.dumps(
            {
                "name": "d",
                "items": [
                    {"id": "x1", "text": "a", "expected": "p"},
                    {"id": "x2", "text": "b", "expected": "q"},
                ],
            }
        )
    )
    dataset = load_dataset(first, second)
    assert [item.id for item in dataset.items] == ["x1", "x1", "x2"]


def test_shards_of_two_datasets_are_refused(tmp_path):
    first, second = tmp_path / "a.json", tmp_path / "b.json"
    first.write_text(json.dumps({"name": "d1", "items": []}))
    second.write_text(json.dumps({"name": "d2", "items": []}))
    with pytest.raises(ValueError):
        load_dataset(first, second)
