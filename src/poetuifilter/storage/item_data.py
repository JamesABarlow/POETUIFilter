from dataclasses import dataclass
from pathlib import Path

from poetuifilter.poe import Game
from poetuifilter.storage import files
from poetuifilter.tui.screens import game_version


@dataclass(frozen=True)
class Item:
    category: str
    group: str | None
    description: str | None
    implicit: str | None
    stats: dict[str, str] | None


@dataclass(frozen=True)
class ItemsData:
    schema: int
    game_version: str
    items: dict[str, Item]


def get_data(dir: Path, file_name: str):
    return files.read_yaml(dir, file_name, parse)


def parse_item(raw) -> Item:
    return Item(
        category=raw["category"],
        group=raw.get("group"),
        description=raw.get("description"),
        implicit=raw.get("implicit"),
        stats={name: str(value) for name, value in raw.get("stats", {}).items()},
    )


def parse(raw) -> ItemsData:
    return ItemsData(
        schema=raw["schema"],
        game_version=raw["game_version"],
        items={name: parse_item(item) for name, item in raw["items"].items()},
    )
