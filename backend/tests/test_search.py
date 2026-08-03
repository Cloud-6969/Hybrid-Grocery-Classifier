"""Unit tests for :mod:`model.search`.

``find_product`` performs a nearest-neighbour lookup via a dot-product score
against a precomputed embedding index. The index globals are patched with a
small, deterministic fixture so the ranking logic can be verified in isolation.
"""

from unittest import mock

import numpy as np

from model import search


def test_find_product_returns_highest_scoring_match():
    embeddings = np.array(
        [
            [1.0, 0.0, 0.0],
            [0.0, 1.0, 0.0],
            [0.0, 0.0, 1.0],
        ]
    )
    metadata = [
        {"product": "Apple", "category": "Fruits"},
        {"product": "Milk", "category": "Dairy & Eggs"},
        {"product": "Rice", "category": "Cereals & Grains"},
    ]
    query = np.array([0.1, 0.9, 0.2])  # closest to row 1 ("Milk")

    with mock.patch.object(search, "EMBEDDINGS", embeddings), mock.patch.object(
        search, "METADATA", metadata
    ):
        product, category, score = search.find_product(query)

    assert product == "Milk"
    assert category == "Dairy & Eggs"
    assert score == 0.9


def test_find_product_score_is_dot_product():
    embeddings = np.array([[2.0, 0.0], [0.0, 3.0]])
    metadata = [
        {"product": "A", "category": "cat-a"},
        {"product": "B", "category": "cat-b"},
    ]
    query = np.array([1.0, 1.0])

    with mock.patch.object(search, "EMBEDDINGS", embeddings), mock.patch.object(
        search, "METADATA", metadata
    ):
        product, category, score = search.find_product(query)

    # row 1 dot query = 3.0 > row 0 dot query = 2.0
    assert product == "B"
    assert category == "cat-b"
    assert score == 3.0


def test_find_product_return_types_are_native_python():
    embeddings = np.array([[1.0, 0.0]])
    metadata = [{"product": "Solo", "category": "only"}]

    with mock.patch.object(search, "EMBEDDINGS", embeddings), mock.patch.object(
        search, "METADATA", metadata
    ):
        product, category, score = search.find_product(np.array([0.5, 0.5]))

    assert isinstance(product, str)
    assert isinstance(category, str)
    assert isinstance(score, float)


def test_shipped_index_globals_are_consistent():
    # Sanity check on the real artifact loaded at import time.
    assert search.EMBEDDINGS.shape[0] == len(search.METADATA)
    assert search.EMBEDDINGS.ndim == 2
