import pytest

from poetuifilter.filter import Band
from poetuifilter.poe import Game
from poetuifilter.storage import resources
from poetuifilter.storage.formats import filter_section
from poetuifilter.storage.formats.filter_section import FilterItem

test_section = {
    "schema": 1,
    "game_version": "0.1",
    "items": {"test_item_one": {"band": "S"}, "test_item_two": {"band": "F"}},
    "rules": [
        {
            "id": "test_id",
            "description": "test_description",
            "hide": False,
            "match": {
                "base_types": ["test_base_types"],
            },
        }
    ],
}


def test_load_success_real():
    result = filter_section.get_data(resources.preset_dir(Game.POE1, "base"), "currency.yaml")
    assert result.schema is not None
    assert result.game_version is not None
    assert result.items is not None


def test_parse_success():
    result = filter_section.parse(test_section)
    assert result.schema == 1
    assert result.game_version == "0.1"

    assert result.items == {
        "test_item_one": FilterItem(Band.S),
        "test_item_two": FilterItem(Band.F),
    }

    assert len(result.rules) == 1
    assert result.rules[0].id == "test_id"


def test_invalid_band():

    test_section = {
        "schema": 1,
        "game_version": "0.1",
        "items": {
            "test_item_one": {"band": "X"},
        },
    }

    with pytest.raises(ValueError):
        filter_section.parse(test_section)
