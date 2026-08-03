"""Unit tests for :mod:`utils.dataset_lookup`.

The module scans a ``dataset`` directory at import time to build
``PRODUCT_MAP``. That directory is not present in the repository, so the import
(and the map-building logic) is exercised with a mocked filesystem, keeping the
tests hermetic and deterministic.
"""

import importlib
import os
from unittest import mock

# Import the module under a mocked filesystem so that the module-level scan of
# the (absent) ``dataset`` directory does not raise.
with mock.patch("os.listdir", return_value=[]), mock.patch(
    "os.path.isdir", return_value=False
):
    dataset_lookup = importlib.import_module("utils.dataset_lookup")


def _reload_with_dataset(tree):
    """Reload the module as if ``dataset`` contained ``tree``.

    ``tree`` maps category directory names to a list of product directory names.
    """

    def fake_listdir(path):
        if path == dataset_lookup.DATASET_DIR:
            return list(tree.keys())
        category = os.path.basename(path)
        return tree.get(category, [])

    with mock.patch("os.listdir", side_effect=fake_listdir), mock.patch(
        "os.path.isdir", return_value=True
    ):
        importlib.reload(dataset_lookup)


def test_product_map_built_from_directory_tree():
    _reload_with_dataset(
        {
            "Dairy_Eggs": ["Milk", "Paneer_Block"],
            "Fruits": ["Green_Apple"],
        }
    )
    assert dataset_lookup.PRODUCT_MAP == {
        "milk": "Dairy_Eggs",
        "paneer block": "Dairy_Eggs",
        "green apple": "Fruits",
    }


def test_lookup_product_returns_title_cased_match():
    dataset_lookup.PRODUCT_MAP.clear()
    dataset_lookup.PRODUCT_MAP.update(
        {"good day biscuits": "Snacks_Biscuits", "milk": "Dairy_Eggs"}
    )
    product, category, confidence = dataset_lookup.lookup_product(
        "i bought good day biscuits yesterday"
    )
    assert product == "Good Day Biscuits"
    assert category == "Snacks_Biscuits"
    assert confidence == 0.90


def test_lookup_product_no_match_returns_none_triple():
    dataset_lookup.PRODUCT_MAP.clear()
    dataset_lookup.PRODUCT_MAP.update({"milk": "Dairy_Eggs"})
    assert dataset_lookup.lookup_product("just some water") == (None, None, None)


def test_lookup_product_matches_substring():
    dataset_lookup.PRODUCT_MAP.clear()
    dataset_lookup.PRODUCT_MAP.update({"apple": "Fruits"})
    assert dataset_lookup.lookup_product("pineapple") == ("Apple", "Fruits", 0.90)
