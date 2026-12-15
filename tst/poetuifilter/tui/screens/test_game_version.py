from poetuifilter.poe import Game
from poetuifilter.tui.app import FilterApp
from poetuifilter.tui.screens.filter_picker import FilterPickerScreen


async def test_choosing_poe1_opens_filter_picker_for_poe1():
    app = FilterApp()
    async with app.run_test() as pilot:
        await pilot.press("enter")
        await pilot.pause()

        assert isinstance(app.screen, FilterPickerScreen)
        assert app.screen.game == Game.POE1


async def test_choosing_poe2_opens_filter_picker_for_poe2():
    app = FilterApp()
    async with app.run_test() as pilot:
        await pilot.press("down", "enter")
        await pilot.pause()

        assert isinstance(app.screen, FilterPickerScreen)
        assert app.screen.game == Game.POE2
