from pathlib import Path

from poetuifilter.display import Color, ColorMap, Display, DisplayScheme, SoundAlert
from poetuifilter.storage import files
from poetuifilter.storage.formats import filter_display

file_name = "display_scheme.yaml"


def get_data(dir: Path):
    return files.read_yaml(dir, file_name, parse)


def parse(raw):
    colors = ColorMap(
        background=parse_colors(raw["colors"]["background"]),
        border=parse_colors(raw["colors"]["border"]),
        text=parse_colors(raw["colors"]["text"]),
    )
    return DisplayScheme(
        schema=raw["schema"],
        colors=colors,
        font_size=parse_font_size(raw["font_size"]),
        sound_alert={name: SoundAlert(**v) for name, v in raw["sound_alert"].items()},
        display_styles=parse_display_styles(raw["display_styles"]),
    )


def parse_colors(raw_colors) -> dict[str, Color]:
    return {name: parse_color(raw_color) for name, raw_color in raw_colors.items()}


def parse_font_size(raw_font_size) -> dict[str, int]:
    for name, size in raw_font_size.items():
        if not 1 <= size <= 45:
            raise ValueError(f"Font size for {name!r} is invalid, needs to be 1-45, got {size!r}")
    return raw_font_size


def parse_color(raw_color) -> Color:
    red, green, blue, alpha = raw_color
    if not all(0 <= value <= 255 for value in raw_color):
        raise ValueError(f"Color values must be 0-255, got {raw_color}")
    return (red, green, blue, alpha)


def parse_display_style(name, raw_display) -> Display:
    style = filter_display.parse(raw_display)
    if style is None or style == Display():
        raise ValueError(f"Display style {name!r} is empty")
    return style


def parse_display_styles(raw_display_styles) -> dict[str, Display]:
    return {
        name: parse_display_style(name, raw_display)
        for name, raw_display in raw_display_styles.items()
    }
