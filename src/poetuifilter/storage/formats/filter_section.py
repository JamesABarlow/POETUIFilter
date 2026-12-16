from dataclasses import dataclass
from pathlib import Path

from poetuifilter.filter import Band
from poetuifilter.rule import Rule
from poetuifilter.storage import files
from poetuifilter.storage.formats.filter_rule import parse_rule


@dataclass(frozen=True)
class FilterItem:
    band: Band


@dataclass(frozen=True)
class SectionData:
    schema: int
    game_version: str
    items: dict[str, FilterItem]
    rules: list[Rule]


def get_data(dir: Path, file_name: str):
    return files.read_yaml(dir, file_name, parse)


def parse_item(raw) -> FilterItem:
    return FilterItem(
        band=Band(raw["band"]),
    )


def parse(raw) -> SectionData:
    return SectionData(
        schema=raw["schema"],
        game_version=raw["game_version"],
        items={name: parse_item(item) for name, item in raw["items"].items()},
        rules=[parse_rule(rule) for rule in raw["rules"]],
    )
