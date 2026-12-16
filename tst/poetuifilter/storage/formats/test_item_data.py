from poetuifilter.poe import Game
from poetuifilter.storage import resources
from poetuifilter.storage.formats import item_data


def test_load_success_no_stats():
    result = item_data.get_data(resources.item_data_dir(Game.POE1), "currency.yaml")
    assert result.schema is not None
    assert result.game_version is not None
    assert result.items is not None

    item = result.items.get("Chaos Orb")
    assert item
    assert item.category == "base"
    assert item.description == "Changes item unpredictably"


def test_load_success_stats():
    result = item_data.get_data(resources.item_data_dir(Game.POE1), "gear.yaml")

    assert result.schema is not None
    assert result.game_version is not None
    assert result.items is not None

    item = result.items.get("Royal Plate")
    assert item
    assert item.category == "str"
    assert item.description is None
    assert item.stats == {"armour": "100-200"}
