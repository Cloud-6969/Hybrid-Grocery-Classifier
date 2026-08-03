import logging
import os

logger = logging.getLogger(__name__)

DATASET_DIR = "dataset"


def _build_product_map():
    product_map = {}

    if not os.path.isdir(DATASET_DIR):
        logger.warning(
            "Dataset directory %r not found; text lookup will match nothing.",
            os.path.abspath(DATASET_DIR),
        )
        return product_map

    for category in os.listdir(DATASET_DIR):
        cat_path = os.path.join(DATASET_DIR, category)
        if os.path.isdir(cat_path):
            for product in os.listdir(cat_path):
                product_map[product.lower().replace("_", " ")] = category

    return product_map


PRODUCT_MAP = _build_product_map()


def lookup_product(text):
    for product, category in PRODUCT_MAP.items():
        if product in text:
            return product.title(), category, 0.90
    return None, None, 0.0
