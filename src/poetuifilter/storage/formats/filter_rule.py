from dataclasses import fields
from typing import get_args

from poetuifilter.filter import Band
from poetuifilter.poe import ItemClass, Operator, Rarity
from poetuifilter.rule import Conditions, FilterBands, Range, RarityCondition, Rule
from poetuifilter.storage.formats import filter_display


# Adds protection for spelling issues in the rules
def check_keys(raw, cls):
    allowed = {field.name for field in fields(cls)}
    unknown = raw.keys() - allowed
    if unknown:
        raise ValueError(f"Unknown {cls.__name__} keys: {sorted(unknown)}")


def parse_rule(raw_rule) -> Rule:
    check_keys(raw_rule, Rule)

    child_rules = None
    if raw_rule.get("child_rules") is not None:
        child_rules = [parse_rule(child) for child in raw_rule.get("child_rules")]

    return Rule(
        id=raw_rule["id"],
        description=raw_rule["description"],
        include=raw_rule.get("include", True),
        hide=raw_rule.get("hide"),
        conditions=parse_conditions(raw_rule["conditions"]),
        display=filter_display.parse(raw_rule.get("display")),
        display_style=raw_rule.get("display_style"),
        child_rules=child_rules,
    )


def parse_conditions(raw_conditions) -> Conditions:
    check_keys(raw_conditions, Conditions)
    return Conditions(
        bands=parse_bands(raw_conditions.get("bands")),
        base_types=raw_conditions.get("base_types"),
        item_classes=parse_item_classes(raw_conditions.get("item_classes")),
        rarity=parse_rarity(raw_conditions.get("rarity")),
        item_level=parse_range(raw_conditions.get("item_level")),
        sockets=parse_range(raw_conditions.get("sockets")),
        linked_sockets=parse_range(raw_conditions.get("linked_sockets")),
        stack_size=parse_range(raw_conditions.get("stack_size")),
    )


def parse_bands(raw_bands) -> FilterBands | None:
    if raw_bands is None:
        return None
    return {category: [Band(band) for band in bands] for category, bands in raw_bands.items()}


def parse_item_classes(raw_item_classes):
    if raw_item_classes is None:
        return None

    return [parse_item_class(raw_item_class) for raw_item_class in raw_item_classes]


def parse_item_class(raw_item_class) -> ItemClass:
    for item_class_enum in get_args(ItemClass.__value__):
        try:
            return item_class_enum(raw_item_class)
        except ValueError:
            pass
    raise ValueError(f"Unknown item class {raw_item_class!r}")


def parse_rarity(raw_rarity):
    if raw_rarity is None:
        return None

    return RarityCondition(
        operator=Operator(raw_rarity["operator"]), rarity=Rarity(raw_rarity["rarity"])
    )


def parse_range(raw_range):
    if raw_range is None:
        return None

    check_keys(raw_range, Range)
    return Range(min=raw_range.get("min"), max=raw_range.get("max"))
