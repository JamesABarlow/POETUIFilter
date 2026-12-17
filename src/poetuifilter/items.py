from dataclasses import dataclass

from poetuifilter.filter import Band
from poetuifilter.rule import FilterBands


@dataclass(frozen=True)
class FilterItem:
    band: Band


@dataclass(frozen=True)
class Item:
    category: str
    group: str | None
    description: str | None
    implicit: str | None
    stats: dict[str, str] | None


BandedItems = dict[Band, dict[str, dict[str, Item]]]


def group_by_band(filter_items: dict[str, FilterItem], items_data: dict[str, Item]) -> BandedItems:
    grouped = {band: {} for band in Band}

    for item_name, filter_item in filter_items.items():
        item_data = items_data.get(item_name)

        if item_data is None:
            raise ValueError(f"Item data not found for {item_name!r}")

        category = item_data.category
        target_band = filter_item.band

        grouped[target_band].setdefault(category, {})[item_name] = item_data

    return grouped


def get_band_item_names(banded_items: BandedItems, band: Band) -> list[str]:
    return [name for items in banded_items[band].values() for name in items]


def get_band_category_item_names(banded_items: BandedItems, band: Band, category: str) -> list[str]:
    return list(banded_items[band].get(category, {}))


def get_filter_band_item_names(banded_items: BandedItems, filter_bands: FilterBands) -> list[str]:
    items = []

    known_categories = {category for categories in banded_items.values() for category in categories}

    for category, bands in filter_bands.items():
        if category not in known_categories and category != "all":
            raise ValueError(f"Unknown category {category!r}")
        for band in bands:
            if category == "all":  # TODO: Add this as a constant
                items.extend(get_band_item_names(banded_items, band))
            else:
                items.extend(get_band_category_item_names(banded_items, band, category))

    return sorted(set(items))
