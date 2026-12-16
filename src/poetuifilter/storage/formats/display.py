from poetuifilter.display import Display, MinimapIcon, PlayEffect
from poetuifilter.poe import IconColor, IconShape


def parse(raw_display):
    if raw_display is None:
        return None

    return Display(
        play_effect=parse_play_effect(raw_display.get("play_effect")),
        minimap_icon=parse_minimap_icon(raw_display.get("minimap_icon")),
        text_color=raw_display.get("text_color"),
        background_color=raw_display.get("background_color"),
        border_color=raw_display.get("border_color"),
        font_size=raw_display.get("font_size"),
        sound_alert=raw_display.get("sound_alert"),
    )


def parse_play_effect(raw_play_effect):
    if raw_play_effect is None:
        return None

    color = IconColor(raw_play_effect["color"])
    temp = raw_play_effect.get("temp", False)
    return PlayEffect(color=color, temp=temp)


def parse_minimap_icon(raw_minimap_icon):
    if raw_minimap_icon is None:
        return None

    return MinimapIcon(
        size=raw_minimap_icon["size"],
        color=IconColor(raw_minimap_icon["color"]),
        shape=IconShape(raw_minimap_icon["shape"]),
    )
