import pytest

from poetuifilter.display import Display, MinimapIcon, PlayEffect
from poetuifilter.filter import Band
from poetuifilter.items import FilterItem
from poetuifilter.poe import CurrencyClass, IconColor, IconShape, Operator, Rarity, WeaponClass
from poetuifilter.rule import Conditions, Range, RarityCondition, Rule
from poetuifilter.storage import files
from poetuifilter.storage.formats import filter_section
from poetuifilter.storage.formats.filter_section import SectionData

# Every field is set, and to something other than its default, so that a field
# lost while saving or loading makes the test fail.
full_rule = Rule(
    id="full_rule",
    description="Rule with every field set",
    conditions=Conditions(
        bands={"int": [Band.S, Band.A], "dex": [Band.B]},
        base_types=["Chaos Orb", "Maelström Staff"],
        item_classes=[CurrencyClass.STACKABLE_CURRENCY, WeaponClass.BOWS],
        rarity=RarityCondition(Operator.GREATER_EQUAL, Rarity.RARE),
        item_level=Range(min=80, max=85),
        sockets=Range(min=4),
        linked_sockets=Range(max=5),
        stack_size=Range(min=10, max=20),
    ),
    display=Display(
        play_effect=PlayEffect(color=IconColor.PURPLE, temp=True),
        minimap_icon=MinimapIcon(size=1, color=IconColor.RED, shape=IconShape.CIRCLE),
        text_color="$purple",
        background_color="$white",
        border_color="$red",
        font_size="$normal",
        sound_alert="$major",
    ),
    display_style="vendor_gear",
    include=False,
    hide=True,
    child_rules=[
        Rule(
            id="child_rule",
            description="Child that overrides its parent",
            conditions=Conditions(item_level=Range(min=86)),
            display=None,
            display_style=None,
            hide=False,
        ),
    ],
)

minimal_rule = Rule(
    id="minimal_rule",
    description="Rule with only the required fields set",
    conditions=Conditions(),
    display=None,
    display_style=None,
)


# Checking consistent results achieved after writing a section and reading it again
@pytest.mark.integration
def test_section_round_trip(tmp_path):
    section = SectionData(
        schema=1,
        game_version="3.30",
        items={"Chaos Orb": FilterItem(Band.S), "Maelström Staff": FilterItem(Band.F)},
        rules=[full_rule, minimal_rule],
    )

    files.write_yaml(section, tmp_path, "section.yaml")

    assert filter_section.get_data(tmp_path, "section.yaml") == section
