from dataclasses import dataclass

from poetuifilter.display import Display
from poetuifilter.filter import Band
from poetuifilter.poe import ItemClass, Operator, Rarity


@dataclass(frozen=True)
class Range:
    min: int | None = None
    max: int | None = None


@dataclass(frozen=True)
class RarityCondition:
    operator: Operator
    rarity: Rarity


FilterBands = dict[str, list[Band]]


@dataclass(frozen=True)
class Conditions:
    bands: FilterBands | None = None
    base_types: list[str] | None = None
    item_classes: list[ItemClass] | None = None
    rarity: RarityCondition | None = None
    item_level: Range | None = None
    sockets: Range | None = None
    linked_sockets: Range | None = None
    stack_size: Range | None = None


@dataclass(frozen=True)
class Rule:
    id: str
    description: str
    conditions: Conditions
    display: Display | None
    display_style: str | None
    include: bool = True
    hide: bool | None = None
    child_rules: list[Rule] | None = None
