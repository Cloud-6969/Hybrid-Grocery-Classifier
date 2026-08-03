"""Unit tests for :mod:`utils.text_rules`.

``text_rules`` is a pure, dependency-free rule-based classifier, so it is a
high-value target for unit testing: its behaviour is fully deterministic and
previously had no coverage.
"""

import pytest

from utils import text_rules


@pytest.mark.parametrize(
    "text, expected_product, expected_category",
    [
        ("I bought some milk today", "Milk", "Dairy & Eggs"),
        ("fresh apple", "Apple", "Fruits"),
        ("a ripe banana", "Banana", "Fruits"),
        ("tomato ketchup", "Tomato", "Vegetables"),
        ("can of pepsi", "Pepsi", "Beverages"),
        ("crunchy chips", "Chips", "Snacks & Biscuits"),
        ("basmati rice", "Rice", "Cereals & Grains"),
        ("garam masala", "Masala", "Spices & Condiments"),
        ("instant noodles", "Noodles", "Packaged Foods"),
    ],
)
def test_classify_text_known_keywords(text, expected_product, expected_category):
    product, category, confidence = text_rules.classify_text(text)
    assert product == expected_product
    assert category == expected_category
    assert confidence == 0.90


def test_classify_text_is_case_insensitive():
    lower = text_rules.classify_text("milk")
    upper = text_rules.classify_text("MILK")
    mixed = text_rules.classify_text("MiLk")
    assert lower == upper == mixed
    assert lower[0] == "Milk"


def test_classify_text_matches_as_substring():
    # Keyword can appear anywhere within the text.
    product, category, confidence = text_rules.classify_text("2 litres of milkshake")
    assert product == "Milk"
    assert category == "Dairy & Eggs"
    assert confidence == 0.90


def test_longer_branded_keyword_takes_priority_over_generic():
    # "good day" (branded biscuit) is longer than "biscuit"/"day", so when both
    # could match, the longer keyword must win per the sorting rule.
    product, category, _ = text_rules.classify_text("a pack of good day biscuit")
    assert product == "Good Day Biscuits"
    assert category == "Snacks & Biscuits"


@pytest.mark.parametrize("empty", ["", None])
def test_classify_text_empty_input_returns_none_triple(empty):
    assert text_rules.classify_text(empty) == (None, None, None)


def test_classify_text_no_match_returns_none_triple():
    assert text_rules.classify_text("xyz nonexistent gadget") == (None, None, None)


def test_rules_values_are_product_category_pairs():
    for keyword, value in text_rules.RULES.items():
        assert isinstance(keyword, str) and keyword
        assert isinstance(value, tuple) and len(value) == 2
        product, category = value
        assert isinstance(product, str) and product
        assert isinstance(category, str) and category
