from pathlib import Path

import pytest

from poetuifilter.filter import FilterRef
from poetuifilter.poe import Game
from poetuifilter.storage import resources


def test_config_root_defaults_to_home_config(monkeypatch):
    monkeypatch.delenv("XDG_CONFIG_HOME")

    assert resources.config_root() == Path.home() / ".config/poetuifilter"


def test_presets_root():
    assert str(resources.presets_root(Game.POE1)).endswith("poetuifilter/poe1/presets")


def test_preset_dir():
    assert str(resources.preset_dir(Game.POE1, "test_preset")).endswith(
        "poetuifilter/poe1/presets/test_preset"
    )


def test_item_data_dir():
    assert str(resources.item_data_dir(Game.POE1)).endswith("poetuifilter/poe1/item_data")


def test_filters_root(in_tmp_config_home):
    assert resources.filters_root(Game.POE1) == in_tmp_config_home / "poetuifilter/filters/poe1"


def test_filter_dir(in_tmp_config_home):
    filter_ref = FilterRef(game=Game.POE1, name="test")
    assert resources.filter_dir(filter_ref) == in_tmp_config_home / "poetuifilter/filters/poe1/test"


def test_list_filter_names_returns_sorted_names():
    root = resources.filters_root(Game.POE1)
    (root / "mapping").mkdir(parents=True)
    (root / "campaign").mkdir()

    assert resources.list_filter_names(Game.POE1) == ["campaign", "mapping"]


def test_list_filter_names_is_empty_when_no_filters_exist():
    assert resources.list_filter_names(Game.POE1) == []


def test_list_filter_names_ignores_files():
    root = resources.filters_root(Game.POE1)
    (root / "mapping").mkdir(parents=True)
    (root / "notes.txt").touch()

    assert resources.list_filter_names(Game.POE1) == ["mapping"]


def test_list_filter_names_only_includes_the_chosen_game():
    (resources.filters_root(Game.POE1) / "mapping").mkdir(parents=True)
    (resources.filters_root(Game.POE2) / "campaign").mkdir(parents=True)

    assert resources.list_filter_names(Game.POE1) == ["mapping"]


def test_game_filter_dir_poe1():
    expected = Path.home() / (
        ".steam/steam/steamapps/compatdata/238960/pfx/drive_c/users/steamuser"
        "/My Documents/My Games/Path of Exile"
    )
    assert resources.game_filter_dir(Game.POE1) == expected


def test_game_filter_dir_unsupported():
    with pytest.raises(NotImplementedError):
        resources.game_filter_dir(Game.POE2)


def test_built_filter_path():
    filter_ref = FilterRef(game=Game.POE1, name="test")

    assert resources.built_filter_path(filter_ref) == resources.game_filter_dir(Game.POE1).joinpath(
        "test.filter"
    )
