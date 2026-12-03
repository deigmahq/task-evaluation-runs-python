"""The items a run is drawn from."""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Item:
    id: str
    text: str
    expected: str


@dataclass(frozen=True)
class Dataset:
    name: str
    items: list[Item]


def load_dataset(*paths: Path | str) -> Dataset:
    """A dataset from one or more JSON files (shards of the same dataset).

    The items of every shard are kept in file order. Shards are cut by different people at
    different times and may overlap, so the same id can turn up in more than one of them.
    """
    if not paths:
        raise ValueError("a dataset needs at least one file")
    name = ""
    items: list[Item] = []
    for path in paths:
        document = json.loads(Path(path).read_text(encoding="utf-8"))
        if name and document["name"] != name:
            raise ValueError(f"{path} belongs to {document['name']!r}, not {name!r}")
        name = document["name"]
        items.extend(Item(**raw) for raw in document["items"])
    return Dataset(name=name, items=items)
