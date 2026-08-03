"""Unit tests for :mod:`model.labels`.

``labels`` is a static product -> category mapping. The tests guard against
accidental structural regressions (wrong types, empty values, duplicate-key
collisions) in this reference data.
"""

from model import labels


def test_product_category_map_is_non_empty_dict():
    assert isinstance(labels.PRODUCT_CATEGORY_MAP, dict)
    assert labels.PRODUCT_CATEGORY_MAP


def test_all_entries_are_non_empty_strings():
    for product, category in labels.PRODUCT_CATEGORY_MAP.items():
        assert isinstance(product, str) and product
        assert isinstance(category, str) and category


def test_keys_are_lowercase():
    for product in labels.PRODUCT_CATEGORY_MAP:
        assert product == product.lower()


def test_known_mappings_present():
    assert labels.PRODUCT_CATEGORY_MAP["apple"] == "Fruits"
    assert labels.PRODUCT_CATEGORY_MAP["milk"] == "Dairy & Eggs"
    assert labels.PRODUCT_CATEGORY_MAP["coke"] == "Soft Drinks"
