import pytest

from poetuifilter.filter import Band
from poetuifilter.poe import CurrencyClass, Operator, Rarity
from poetuifilter.rule import Range, RarityCondition
from poetuifilter.storage.formats.filter_rule import parse_rule


def test_basic_rule_parsing():
    test_rule = {
        "id": "test_id",
        "description": "test_description",
        "match": {"base_types": ["test_base_type"]},
    }

    result = parse_rule(test_rule)
    assert result.id == "test_id"
    assert result.description == "test_description"
    assert result.include is True
    assert result.hide is None


def test_hide():
    test_rule = {
        "id": "test_id",
        "description": "test_description",
        "match": {"base_types": ["test_base_type"]},
        "hide": True,
    }

    assert parse_rule(test_rule).hide is True


def test_include():
    test_rule = {
        "id": "test_id",
        "description": "test_description",
        "match": {"base_types": ["test_base_type"]},
        "include": False,
    }

    assert parse_rule(test_rule).include is False


def test_rule_match():
    test_rule = {
        "id": "test_id",
        "description": "test_description",
        "match": {
            "bands": {"all": ["A"]},
            "base_types": ["test_base_type"],
            "item_classes": ["Stackable Currency"],
            "rarity": {"operator": "==", "rarity": "Rare"},
            "item_level": {"min": 89},
            "sockets": {"min": 4, "max": 5},
            "linked_sockets": {"min": 3},
            "stack_size": {"max": 2},
        },
    }

    rule_match = parse_rule(test_rule).match
    assert rule_match.bands == {"all": [Band.A]}
    assert rule_match.base_types == ["test_base_type"]
    assert rule_match.item_classes == [CurrencyClass.STACKABLE_CURRENCY]
    assert rule_match.rarity == RarityCondition(Operator.EQUAL, Rarity.RARE)
    assert rule_match.item_level == Range(min=89)
    assert rule_match.sockets == Range(min=4, max=5)
    assert rule_match.linked_sockets == Range(min=3)
    assert rule_match.stack_size == Range(max=2)


def test_rule_with_display():
    test_rule = {
        "id": "test_id",
        "description": "test_description",
        "match": {"base_types": ["test_base_type"]},
        "display": {"text_color": "test_text_color"},
        "display_style": "test_display_style",
    }

    result = parse_rule(test_rule)
    assert result.display is not None and result.display.text_color == "test_text_color"
    assert result.display_style == "test_display_style"


def test_invalid_bands_used():
    test_rule = {
        "id": "test_id",
        "description": "test_description",
        "match": {"bands": {"all": ["X"]}},
    }

    with pytest.raises(ValueError):
        parse_rule(test_rule)


def test_invalid_item_class():
    test_rule = {
        "id": "test_id",
        "description": "test_description",
        "match": {"item_classes": ["invalid"]},
    }

    with pytest.raises(ValueError):
        parse_rule(test_rule)


def test_invalid_rarity_operator():
    test_rule = {
        "id": "test_id",
        "description": "test_description",
        "match": {"rarity": {"operator": "!!", "rarity": "Rare"}},
    }

    with pytest.raises(ValueError):
        parse_rule(test_rule)


def test_invalid_rarity():
    test_rule = {
        "id": "test_id",
        "description": "test_description",
        "match": {"rarity": {"operator": "==", "rarity": "Invalid"}},
    }

    with pytest.raises(ValueError):
        parse_rule(test_rule)


def test_invalid_rule_key():
    test_rule = {
        "id_invalid": "test_id",
        "description": "test_description",
        "match": {"base_types": ["test_base_type"]},
    }

    with pytest.raises(ValueError, match="id_invalid"):
        parse_rule(test_rule)


def test_invalid_match_key():
    test_rule = {
        "id": "test_id",
        "description": "test_description",
        "match": {"base_invalid": ["test_base_type"]},
    }

    with pytest.raises(ValueError, match="base_invalid"):
        parse_rule(test_rule)


def test_invalid_range_key():
    test_rule = {
        "id": "test_id",
        "description": "test_description",
        "match": {"item_level": {"min_invalid": 1}},
    }

    with pytest.raises(ValueError, match="min_invalid"):
        parse_rule(test_rule)


def test_rule_children():
    child_rule = {
        "id": "child_test_id",
        "description": "test_child_description",
        "match": {"base_types": ["child_base_type"]},
    }
    test_rule = {
        "id": "test_id",
        "description": "test_description",
        "match": {"base_types": ["test_base_type"]},
        "child_rules": [child_rule],
    }

    result = parse_rule(test_rule)
    assert result.id == "test_id"
    assert result.description == "test_description"
    assert result.include is True
    assert result.hide is None

    assert result.child_rules is not None
    assert result.child_rules[0].id == "child_test_id"
    assert result.child_rules[0].description == "test_child_description"
    assert result.child_rules[0].match.base_types == ["child_base_type"]
