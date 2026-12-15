import os
from importlib.resources import files
from pathlib import Path

import poetuifilter
from poetuifilter.filter import FilterRef
from poetuifilter.poe import Game


def config_root() -> Path:
    xdg_config_home = os.environ.get("XDG_CONFIG_HOME")
    base = Path(xdg_config_home) if xdg_config_home else Path.home() / ".config"
    return base / "poetuifilter"


def presets_root(game: Game) -> Path:
    return Path(str(files(poetuifilter).joinpath(game, "presets")))


def preset_dir(game: Game, preset_name: str) -> Path:
    return presets_root(game).joinpath(preset_name)


def item_data_dir(game: Game) -> Path:
    return Path(str(files(poetuifilter).joinpath(game, "item_data")))


def filters_root(game: Game) -> Path:
    return config_root().joinpath("filters", game)


def filter_dir(filter: FilterRef) -> Path:
    return filters_root(filter.game).joinpath(filter.name)


def list_filter_names(game: Game) -> list[str]:
    filters_root_path = filters_root(game)
    if not filters_root_path.is_dir():
        return []
    return sorted(p.name for p in filters_root_path.iterdir() if p.is_dir())


_STEAM_APP_ID = {
    Game.POE1: "238960",
}


def game_filter_dir(game: Game) -> Path:
    app_id = _STEAM_APP_ID.get(game)
    if app_id is None:
        raise NotImplementedError(f"No known filter directory for {game}")
    return (
        Path("~/.steam/steam/steamapps/compatdata")
        .joinpath(app_id, "pfx/drive_c/users/steamuser/My Documents/My Games/Path of Exile")
        .expanduser()
    )


def built_filter_path(filter_ref: FilterRef) -> Path:
    return game_filter_dir(filter_ref.game).joinpath(f"{filter_ref.name}.filter")
