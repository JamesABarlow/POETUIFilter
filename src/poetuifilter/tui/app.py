from textual.app import App

from poetuifilter.tui.screens.game_version import GameVersionScreen


class FilterApp(App):
    ENABLE_COMMAND_PALETTE = False

    def on_mount(self):
        self.theme = "tokyo-night"
        self.push_screen(GameVersionScreen())


def main():
    FilterApp().run()
