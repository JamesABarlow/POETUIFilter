from dataclasses import dataclass

from poetuifilter.rule import Conditions


@dataclass(frozen=True)
class BlockDisplay:
    play_effect: str | None = None
    minimap_icon: str | None = None
    text_color: str | None = None
    background_color: str | None = None
    border_color: str | None = None
    font_size: str | None = None
    sound_alert: str | None = None


@dataclass(frozen=True)
class Block:
    rule_id: str
    hide: bool
    conditions: Conditions
    display: BlockDisplay | None

    def __post_init__(self):
        if self.conditions.bands is not None:
            raise ValueError(f"Block for {self.rule_id!r} still has bands")
