from textual.app import ComposeResult
from textual.containers import Vertical
from textual.screen import Screen
from textual.widgets import Footer, Header, Label, OptionList
from textual.widgets.option_list import Option

from poetuifilter.poe import Game
from poetuifilter.tui.screens.filter_picker import FilterPickerScreen


class GameVersionScreen(Screen):
    CSS_PATH = "game_version.tcss"

    def compose(self) -> ComposeResult:
        yield Header()
        with Vertical(id="game-version-picker"):
            yield Label("Which game?", id="game-version-label")
            yield OptionList(
                Option("Path of Exile 1", id=Game.POE1),
                Option("Path of Exile 2", id=Game.POE2),
            )
        yield Footer()

    def on_option_list_option_selected(self, event):
        game_version = Game(event.option.id)
        self.app.push_screen(FilterPickerScreen(game_version))
