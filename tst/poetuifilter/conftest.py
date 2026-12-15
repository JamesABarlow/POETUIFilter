import pytest


@pytest.fixture(autouse=True)
def in_tmp_config_home(tmp_path, monkeypatch):
    monkeypatch.setenv("XDG_CONFIG_HOME", str(tmp_path))
    return tmp_path
