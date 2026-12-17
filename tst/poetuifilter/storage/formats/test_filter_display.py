import pytest

from poetuifilter.display import MinimapIcon, PlayEffect
from poetuifilter.poe import IconColor, IconShape
from poetuifilter.storage.formats import filter_display


def test_basic_display():
    raw_display = {"text_color": "$white"}

    result = filter_display.parse(raw_display)
    assert result is not None
    assert result.text_color == "$white"
    assert result.background_color is None
    assert result.play_effect is None
    assert result.minimap_icon is None


def test_empty_display():
    assert filter_display.parse(None) is None


def test_full_display():
    raw_display = {
        "text_color": "test_text_color",
        "background_color": "test_background_color",
        "border_color": "test_border_color",
        "font_size": "test_font_size",
        "sound_alert": "test_sound_alert",
        "play_effect": {"color": "Purple", "temp": True},
        "minimap_icon": {"size": 1, "color": "Purple", "shape": "Circle"},
    }

    result = filter_display.parse(raw_display)
    assert result is not None
    assert result.text_color == "test_text_color"
    assert result.background_color == "test_background_color"
    assert result.border_color == "test_border_color"
    assert result.font_size == "test_font_size"
    assert result.sound_alert == "test_sound_alert"
    assert result.play_effect == PlayEffect(color=IconColor.PURPLE, temp=True)
    assert result.minimap_icon == MinimapIcon(
        size=1, color=IconColor.PURPLE, shape=IconShape.CIRCLE
    )


def test_missing_temp_in_play_effect():
    raw_display = {
        "play_effect": {"color": "Purple"},
    }

    result = filter_display.parse(raw_display)
    assert result is not None and result.play_effect == PlayEffect(
        color=IconColor.PURPLE, temp=False
    )


def test_invalid_play_effect_color():
    raw_display = {
        "play_effect": {"color": "invalid"},
    }

    with pytest.raises(ValueError):
        filter_display.parse(raw_display)


def test_empty_play_effect():
    raw_display = {"play_effect": {}}
    with pytest.raises(KeyError):
        filter_display.parse(raw_display)


def test_invalid_minimap_color():
    raw_display = {"minimap_icon": {"size": 1, "color": "invalid", "shape": "Circle"}}
    with pytest.raises(ValueError):
        filter_display.parse(raw_display)


def test_invalid_minimap_shape():
    raw_display = {"minimap_icon": {"size": 1, "color": "Purple", "shape": "invalid"}}
    with pytest.raises(ValueError):
        filter_display.parse(raw_display)


def test_missing_minimap_size():
    raw_display = {"minimap_icon": {"color": "Purple", "shape": "Circle"}}

    with pytest.raises(KeyError):
        filter_display.parse(raw_display)


def test_empty_minimap_icon():
    raw_display = {"minimap_icon": {}}
    with pytest.raises(KeyError):
        filter_display.parse(raw_display)
