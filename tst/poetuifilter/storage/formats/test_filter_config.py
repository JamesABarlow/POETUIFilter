from poetuifilter.poe import Game
from poetuifilter.storage import resources
from poetuifilter.storage.formats import filter_config


def test_load_success():

    result = filter_config.get_data(resources.preset_dir(Game.POE1, "base"))
    assert result.schema is not None
    assert result.name == "base"
    assert result.game is Game.POE1
    assert result.game_version is not None
    assert result.preset == "base"
    assert result.display_scheme == "base"
    assert result.extensions == []
