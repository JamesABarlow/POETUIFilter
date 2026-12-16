from dataclasses import dataclass

from poetuifilter.filter import Band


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
