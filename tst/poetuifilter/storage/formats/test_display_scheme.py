from copy import deepcopy

import pytest

from poetuifilter.display import Display
from poetuifilter.poe import Game
from poetuifilter.storage import resources
from poetuifilter.storage.formats import display_scheme
from poetuifilter.storage.formats.display_scheme import ColorMap, SoundAlert

test_display_scheme = {
    "schema": 1,
    "colors": {
        "background": {"red": [0, 0, 0, 0]},
        "border": {"blue": [1, 1, 1, 1]},
        "text": {"orange": [2, 2, 2, 2]},
    },
    "font_size": {"normal": 30},
    "sound_alert": {"major": {"id": 5, "volume": 100}},
    "display_styles": {"test_style": {"border_color": "$white"}},
}


def test_load_real():
    result = display_scheme.get_data(resources.preset_dir(Game.POE1, "base"))

    assert result.schema is not None
    assert result.colors is not None


def test_parse_success():
    result = display_scheme.parse(test_display_scheme)
    assert result.schema == 1
    assert result.colors == ColorMap(
        background={"red": (0, 0, 0, 0)},
        border={"blue": (1, 1, 1, 1)},
        text={"orange": (2, 2, 2, 2)},
    )
    assert result.font_size == {"normal": 30}
    assert result.sound_alert == {"major": SoundAlert(id=5, volume=100)}

    assert result.display_styles == {"test_style": Display(border_color="$white")}


def test_invalid_color_tuple():
    raw = deepcopy(test_display_scheme)
    raw["colors"]["background"]["red"] = [0, 0, 0]

    with pytest.raises(ValueError, match="not enough values to unpack"):
        display_scheme.parse(raw)


@pytest.mark.parametrize("alpha", [-1, 256])
def test_invalid_color_value(alpha):
    raw = deepcopy(test_display_scheme)
    raw["colors"]["background"]["red"] = [0, 0, 0, alpha]

    with pytest.raises(ValueError, match="Color values must be 0-255"):
        display_scheme.parse(raw)


@pytest.mark.parametrize("sound_id", [0, 17])
def test_invalid_sound_id(sound_id):
    raw = deepcopy(test_display_scheme)
    raw["sound_alert"]["major"] = {"id": sound_id, "volume": 100}

    with pytest.raises(ValueError, match="Sound id must be 1-16"):
        display_scheme.parse(raw)


@pytest.mark.parametrize("volume", [-1, 301])
def test_invalid_volume(volume):
    raw = deepcopy(test_display_scheme)
    raw["sound_alert"]["major"] = {"id": 1, "volume": volume}

    with pytest.raises(ValueError, match="Sound volume must be 0-300"):
        display_scheme.parse(raw)


@pytest.mark.parametrize("size", [0, 46])
def test_invalid_font_size(size):
    raw = deepcopy(test_display_scheme)
    raw["font_size"]["normal"] = size

    with pytest.raises(ValueError, match="Font size for 'normal' is invalid, needs to be 0-45"):
        display_scheme.parse(raw)


@pytest.mark.parametrize("empty", [None, {}])
def test_empty_display_style(empty):
    raw = deepcopy(test_display_scheme)
    raw["display_styles"]["test_style"] = empty

    with pytest.raises(ValueError, match="test_style"):
        display_scheme.parse(raw)
