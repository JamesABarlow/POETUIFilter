import pytest

from poetuifilter import items
from poetuifilter.filter import Band
from poetuifilter.items import FilterItem, Item


def make_item(category):
    return Item(category=category, group=None, description=None, implicit=None, stats=None)


def test_group_by_band():
    filter_items = {
        "Royal Plate": FilterItem(Band.S),
        "Iron Hat": FilterItem(Band.S),
        "Silk Robe": FilterItem(Band.A),
    }
    items_data = {
        "Royal Plate": make_item("str"),
        "Iron Hat": make_item("str"),
        "Silk Robe": make_item("int"),
    }

    result = items.group_by_band(filter_items, items_data)

    assert list(result[Band.S]["str"]) == ["Royal Plate", "Iron Hat"]
    assert list(result[Band.A]["int"]) == ["Silk Robe"]
    assert result[Band.B] == {}


def test_group_by_band_missing_item_data():
    filter_items = {
        "Royal Plate": FilterItem(Band.S),
        "Iron Hat": FilterItem(Band.S),
    }
    items_data = {
        "Royal Plate": make_item("str"),
    }

    with pytest.raises(ValueError, match="Item data not found for 'Iron Hat'"):
        items.group_by_band(filter_items, items_data)


def test_get_iband_item_names():
    banded_items = {
        Band.S: {"str": {"Royal Plate": make_item("str")}, "int": {"Silk Robe": make_item("int")}},
        Band.A: {"dex": {"Leather Cap": make_item("dex")}},
    }

    result = items.get_band_item_names(banded_items, Band.S)
    assert result == ["Royal Plate", "Silk Robe"]


def test_get_band_item_names_empty_band():
    banded_items = {Band.S: {}}

    result = items.get_band_item_names(banded_items, Band.S)
    assert result == []


def test_get_band_category_item_names():
    banded_items = {
        Band.S: {"str": {"Royal Plate": make_item("str")}, "int": {"Silk Robe": make_item("int")}},
    }

    result = items.get_band_category_item_names(banded_items, Band.S, "str")
    assert result == ["Royal Plate"]


def test_get_band_category_item_names_empty_band():
    banded_items = {
        Band.S: {"str": {"Royal Plate": make_item("str")}, "int": {"Silk Robe": make_item("int")}},
    }

    with pytest.raises(KeyError, match="Band.A"):
        items.get_band_category_item_names(banded_items, Band.A, "str")


def test_get_band_category_item_names_empty_category():
    banded_items = {
        Band.S: {"str": {"Royal Plate": make_item("str")}, "int": {"Silk Robe": make_item("int")}},
    }

    assert items.get_band_category_item_names(banded_items, Band.S, "cat_invalid") == []


def test_get_filter_band_item_names():
    banded_items = {
        Band.S: {"str": {"Royal Plate": make_item("str")}, "int": {"Silk Robe": make_item("int")}},
        Band.A: {"str": {"Chestplate": make_item("str")}},
    }

    result = items.get_filter_band_item_names(banded_items, {"str": [Band.S, Band.A]})
    assert result == ["Chestplate", "Royal Plate"]


def test_get_filter_band_items_multiple_categories():
    banded_items = {
        Band.S: {"str": {"Royal Plate": make_item("str")}, "int": {"Silk Robe": make_item("int")}},
        Band.A: {"dex": {"Leather Cap": make_item("dex")}},
    }

    result = items.get_filter_band_item_names(banded_items, {"str": [Band.S], "dex": [Band.A]})
    assert result == ["Leather Cap", "Royal Plate"]


def test_get_filter_band_item_names_all_meta_category():
    banded_items = {
        Band.S: {"str": {"Royal Plate": make_item("str")}, "int": {"Silk Robe": make_item("int")}},
        Band.A: {"str": {"Chestplate": make_item("str")}},
    }

    result = items.get_filter_band_item_names(banded_items, {"all": [Band.S]})
    assert result == ["Royal Plate", "Silk Robe"]


def test_get_filter_band_item_names_empty_category():
    banded_items = {
        Band.S: {"str": {"Royal Plate": make_item("str")}, "int": {"Silk Robe": make_item("int")}},
    }

    with pytest.raises(ValueError, match="cat_invalid"):
        items.get_filter_band_item_names(banded_items, {"cat_invalid": [Band.S]})


def test_get_filter_band_item_names_duplicate_bands():
    banded_items = {
        Band.S: {"str": {"Royal Plate": make_item("str")}, "int": {"Silk Robe": make_item("int")}},
    }

    result = items.get_filter_band_item_names(banded_items, {"all": [Band.S], "str": [Band.S]})
    assert result == ["Royal Plate", "Silk Robe"]
