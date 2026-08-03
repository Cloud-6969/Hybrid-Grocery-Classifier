"""Helpers for walking the dataset directory tree.

The dataset is laid out as ``dataset/<Category>/<Product>/<image files>`` with
underscores standing in for spaces in directory names.
"""

import os
from typing import Iterator, List, Tuple

from utils.config import DATASET_DIR, IMAGE_EXTENSIONS


def normalize_name(name: str) -> str:
    """Turn a directory name (``Canned_Beans``) into a display name."""
    return name.replace("_", " ")


def to_dir_name(name: str) -> str:
    """Inverse of :func:`normalize_name`."""
    return name.replace(" ", "_")


def iter_categories(dataset_dir: str = DATASET_DIR) -> Iterator[Tuple[str, str]]:
    """Yield ``(category, category_path)`` for every category directory."""
    if not os.path.isdir(dataset_dir):
        return

    for category in sorted(os.listdir(dataset_dir)):
        category_path = os.path.join(dataset_dir, category)
        if os.path.isdir(category_path):
            yield category, category_path


def iter_products(dataset_dir: str = DATASET_DIR) -> Iterator[Tuple[str, str, str]]:
    """Yield ``(category, product, product_path)`` for every product directory."""
    for category, category_path in iter_categories(dataset_dir):
        for product in sorted(os.listdir(category_path)):
            product_path = os.path.join(category_path, product)
            if os.path.isdir(product_path):
                yield category, product, product_path


def list_images(product_path: str) -> List[str]:
    """Image file names inside a product directory."""
    if not os.path.isdir(product_path):
        return []

    return sorted(
        f for f in os.listdir(product_path)
        if f.lower().endswith(IMAGE_EXTENSIONS)
    )


def iter_images(dataset_dir: str = DATASET_DIR) -> Iterator[Tuple[str, str, str]]:
    """Yield ``(category, product, image_path)`` for every dataset image."""
    for category, product, product_path in iter_products(dataset_dir):
        for image in list_images(product_path):
            yield category, product, os.path.join(product_path, image)


def build_product_map(dataset_dir: str = DATASET_DIR) -> dict:
    """Map ``"canned beans" -> "Packaged_Foods"`` for every product."""
    return {
        normalize_name(product).lower(): category
        for category, product, _ in iter_products(dataset_dir)
    }
