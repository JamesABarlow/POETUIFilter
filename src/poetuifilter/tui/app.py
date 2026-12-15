from textual.app import App
from textual.theme import Theme

from poetuifilter.tui.screens.game_version import GameVersionScreen

poe_theme = Theme(
    name="poe",
    primary="#5a3806",  # primary higlight
    secondary="#734e32",  # secondary highlight
    # accent="#",
    foreground="#a38d6d",  # default text
    background="#0f0f0f",  # background
    surface="#0f0f0f",  # background of widgets
    # panel="#",
    # error="#",
    # success="#",
    # warning="#",
    dark=True,
)


class FilterApp(App):
    ENABLE_COMMAND_PALETTE = False

    def on_mount(self):
        self.register_theme(poe_theme)
        self.theme = "poe"
        self.push_screen(GameVersionScreen())


def main():
    FilterApp().run()
