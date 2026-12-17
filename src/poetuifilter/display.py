from dataclasses import dataclass

from poetuifilter.poe import IconColor, IconShape

Color = tuple[int, int, int, int]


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


@dataclass(frozen=True)
class SoundAlert:
    id: int
    volume: int

    def __post_init__(self):
        if not 1 <= self.id <= 16:
            raise ValueError(f"Sound id must be 1-16, got {self.id}")
        if not 0 <= self.volume <= 300:
            raise ValueError(f"Sound volume must be 0-300, got {self.volume}")


@dataclass(frozen=True)
class ColorMap:
    background: dict[str, Color]
    border: dict[str, Color]
    text: dict[str, Color]


@dataclass(frozen=True)
class DisplayScheme:
    schema: int
    colors: ColorMap
    font_size: dict[str, int]
    sound_alert: dict[str, SoundAlert]
    display_styles: dict[str, Display]
