"""Unit tests for :mod:`utils.text_classifier`.

The module loads ``utils/text_index.json`` at import time and exposes
``classify_text``. Tests exercise the real index but patch it where a
deterministic, isolated fixture is clearer.
"""

from unittest import mock

import pytest

from utils import text_classifier


def test_index_loaded_and_non_empty():
    assert isinstance(text_classifier.TEXT_INDEX, dict)
    assert text_classifier.TEXT_INDEX


def test_classify_text_matches_real_index_entry():
    # "bagel" is present in the shipped index and maps to "Bakery Items".
    product, category, confidence = text_classifier.classify_text("one fresh bagel")
    assert product == "Bagel"
    assert category == "Bakery Items"
    assert confidence == 0.95


def test_classify_text_no_match_returns_none_triple():
    assert text_classifier.classify_text("zzz not a product") == (None, None, None)


def test_classify_text_uses_patched_index():
    fake_index = {"green tea": "Beverages"}
    with mock.patch.object(text_classifier, "TEXT_INDEX", fake_index):
        assert text_classifier.classify_text("i love green tea") == (
            "Green Tea",
            "Beverages",
            0.95,
        )
        assert text_classifier.classify_text("coffee") == (None, None, None)


@pytest.mark.parametrize("text", ["  GREEN TEA  ", "green tea", "Green Tea"])
def test_classify_text_normalizes_case_and_whitespace(text):
    fake_index = {"green tea": "Beverages"}
    with mock.patch.object(text_classifier, "TEXT_INDEX", fake_index):
        assert text_classifier.classify_text(text) == ("Green Tea", "Beverages", 0.95)
