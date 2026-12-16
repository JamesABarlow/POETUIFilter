from dataclasses import dataclass
from enum import StrEnum

from poetuifilter.poe import Game


@dataclass(frozen=True)
class FilterRef:
    game: Game
    name: str


class Band(StrEnum):
    S = "S"
    A = "A"
    B = "B"
    C = "C"
    D = "D"
    E = "E"
    F = "F"


class SectionName(StrEnum):
    Currency = "Currency"


@dataclass(frozen=True)
class Section:
    name: SectionName
    file_name: str


CURRENCY = Section(SectionName.Currency, "currency.yaml")

POE1_SECTIONS = [CURRENCY]
