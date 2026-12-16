from dataclasses import dataclass

from poetuifilter.poe import IconColor, IconShape


@dataclass(frozen=True)
class PlayEffect:
    color: IconColor
    temp: bool


@dataclass(frozen=True)
class MinimapIcon:
    size: int
    color: IconColor
    shape: IconShape


@dataclass(frozen=True)
class Display:
    play_effect: PlayEffect | None = None
    minimap_icon: MinimapIcon | None = None
    text_color: str | None = None
    background_color: str | None = None
    border_color: str | None = None
    font_size: str | None = None
    sound_alert: str | None = None
