from dataclasses import dataclass
from pathlib import Path

from poetuifilter.poe import Game
from poetuifilter.storage import files

file_name = "filter_config.yaml"


@dataclass(frozen=True)
class FilterConfigData:
    schema: int
    name: str
    game: Game
    game_version: str
    preset: str
    display_scheme: str
    extensions: list[str]


def get_data(dir: Path):
    return files.read_yaml(dir, file_name, parse)


def parse(raw):
    return FilterConfigData(
        schema=raw["schema"],
        name=raw["name"],
        game=Game(raw["game"]),
        game_version=raw["game_version"],
        preset=raw["preset"],
        display_scheme=raw["display_scheme"],
        extensions=raw["extensions"],
    )
