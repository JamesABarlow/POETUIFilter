from dataclasses import dataclass
from enum import StrEnum

import yaml

from poetuifilter.storage import writer


class Band(StrEnum):
    S = "S"
    A = "A"


@dataclass(frozen=True)
class Item:
    band: Band


@dataclass(frozen=True)
class Section:
    items: dict[str, Item]


@dataclass(frozen=True)
class Match:
    bands: dict[Band, list[Band]] | None = None
    item_level: int | None = None


@dataclass(frozen=True)
class Rule:
    id: str
    hide: bool | None = None
    count: int | None = None
    base_types: list[str] | None = None
    match: Match | None = None


def dump_and_load(data):
    return yaml.safe_load(writer.dump(data))


def test_writes_fields():
    assert dump_and_load(Rule(id="test", hide=True)) == {"id": "test", "hide": True}


def test_none_fields_are_left_out():
    assert dump_and_load(Rule(id="test", hide=None)) == {"id": "test"}


def test_none_fields_are_left_out_of_nested_dataclasses():
    result = dump_and_load(Rule(id="test", match=Match(item_level=80)))

    assert result == {"id": "test", "match": {"item_level": 80}}


def test_falsy_values_are_kept():
    result = dump_and_load(Rule(id="", hide=False, count=0, base_types=[]))

    assert result == {"id": "", "hide": False, "count": 0, "base_types": []}


def test_enum_is_written_as_its_value():
    assert dump_and_load(Item(band=Band.A)) == {"band": "A"}


def test_enums_in_dict_keys_and_lists_are_written_as_their_values():
    result = dump_and_load(Match(bands={Band.S: [Band.S, Band.A]}))

    assert result == {"bands": {"S": ["S", "A"]}}


def test_field_order_is_kept():
    result = dump_and_load(Rule(id="test", hide=True, count=1, base_types=["Iron Hat"]))

    assert list(result) == ["id", "hide", "count", "base_types"]


def test_items_are_written_one_per_line():
    section = Section(items={"Royal Plate": Item(Band.S), "Iron Hat": Item(Band.A)})

    assert writer.dump(section) == "items:\n  Royal Plate: {band: S}\n  Iron Hat: {band: A}\n"


def test_accented_names_stay_readable():
    result = writer.dump(Section(items={"Maelström Staff": Item(Band.S)}))

    assert "Maelström Staff: {band: S}" in result
